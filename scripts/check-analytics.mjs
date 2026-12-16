// Run the real tracker with a captured tag queue. No network or live events.
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { runInNewContext } from 'node:vm';

const source = readFileSync(new URL('../js/analytics.js', import.meta.url), 'utf8');
function load(origin) {
  const listeners = {}, scripts = [];
  const window = {};
  const document = {
    documentElement: {lang: 'ja'},
    head: {appendChild(s) { scripts.push(s.src); }},
    createElement() {return {};},
    querySelector() {return {href: origin + '/ja/blog/voice-to-tasks.html'};},
    addEventListener(name, fn) {listeners[name] = fn;}
  };
  runInNewContext(source, {window,document,location:{origin, href:origin+'/'},URL});
  return {listeners, scripts, window};
}

for (const origin of ['http://127.0.0.1:8934','http://localhost','null','https://preview.blurts.app','https://blurts.app.example.org']) {
  const {listeners,scripts,window} = load(origin);
  window.gtag('event','purchase');
  assert.equal(scripts.length,0);
  assert.equal(window.dataLayer,undefined);
  assert.deepEqual(listeners,{});
}

const {listeners,scripts,window} = load('https://blurts.app');
assert.deepEqual(scripts,['https://www.googletagmanager.com/gtag/js?id=G-9QP1NHP4F2']);
const queue = window.dataLayer;
assert.deepEqual(Array.from(queue,x=>x[0]),['js','config']);
function simulate(href,expected,options={}) {
  const n=queue.length;
  const link = {href, dataset:{productLink:'shared-grocery-list'}, closest:s=>s==='[data-product-link]'||s.includes(options.region||'.article-cta')?link:null};
  const type=options.type||'click';
  listeners[type]({target:{closest:()=>link},type,button:options.button||0,defaultPrevented:options.cancel});
  assert.equal(queue.length, n+(expected?1:0), href);
  if (!expected) return;
  const [kind,name,params]=queue[n];
  assert.equal(kind,'event');
  assert.equal(name,expected);
  assert.equal(params.article_slug,'voice-to-tasks');
  assert.equal(params.page_language,'ja');
  assert.equal(params.placement,options.position||'article_end');
  assert.equal(params.store_platform,options.platform);
  if (options.guide) assert.equal(params.product_guide,options.guide);
  assert.ok(!JSON.stringify(params).includes('private'));
}
const apple='https://apps.apple.com/us/app/blurts-voice-to-any-task-app/id6759391044?ref=private';
const play='https://play.google.com/store/apps/details?id=com.blurts.app';
simulate(apple,'app_store_click',{platform:'ios'});
simulate(play,'google_play_click',{platform:'android',region:'.hero',position:'hero'});
simulate(play,'google_play_click',{platform:'android',type:'auxclick',button:1});
simulate(apple,null,{cancel:true});
simulate(play,null,{type:'auxclick',button:2});
simulate(apple.replace('6759391044','123'),null);
simulate(play+'.other',null);
simulate('/ja/#start','get_blurts_click');
simulate('/ja/blog/shared-grocery-list.html','article_product_click');
simulate('/ja/blog/google-tasks-integration.html','article_product_click',{region:'.related',position:'related',guide:'google-tasks-integration'});
simulate('/pt-BR/','article_product_click',{region:'.voice-more',position:'content',guide:'homepage'});
simulate('/pt-BR/blog/',null,{region:'.voice-more'});
simulate('/ja/blog/#voice',null);
simulate('/ja/blog/unrelated.html',null);
simulate('https://other.example/',null);

// The homepage substitutes store links on mobile after it has loaded.
for (const lang of ['', 'es/', 'de/', 'ko/', 'ja/', 'ru/', 'fr/', 'pt-BR/']) {
  const html = readFileSync(new URL('../' + lang + 'index.html', import.meta.url), 'utf8');
  const mobile = html.match(/<script>\s*(var IOS=[\s\S]*?)<\/script>/)[1];
  for (const [ua, expected] of [['iPhone', apple.split('?')[0]], ['Android',play], ['Desktop','#start']]) {
    const links = [0,1].map(() => ({href:'#start', querySelector() {return {};}}));
    runInNewContext(mobile, {
      navigator: {userAgent:ua},
      document: {querySelectorAll:selector=>selector==='a.store'?links:[]},
      blurtsT: key => key
    });
    for (const link of links) assert.equal(link.href,expected);
  }
}
console.log('Passed preview isolation, store, mobile redirect, placement, article and internal link checks.');
