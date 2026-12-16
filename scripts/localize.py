#!/usr/bin/env python3
"""Build static localized pages from reviewed translation catalogs (stdlib only)."""
from pathlib import Path
from html.parser import HTMLParser
from html import escape, unescape
from urllib.parse import urlsplit, urlunsplit, urljoin
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'content/i18n'
ORIGIN = 'https://blurts.app'
LANGUAGES = {'en':'English','es':'Español','de':'Deutsch','ko':'한국어','ja':'日本語','ru':'Русский','fr':'Français','pt-BR':'Português (Brasil)'}
VOID = set('area base br col embed hr img input link meta param source track wbr'.split())
INLINE = set('a strong b em i span br code small time u mark sup sub wbr'.split())
GROUP = set('title p h1 h2 h3 h4 h5 h6 li td th figcaption caption label button summary span a div b strong em small time option'.split())
ATTRS = {'alt','title','aria-label','placeholder'}
META = {'description','og:title','og:description','twitter:title','twitter:description','og:image:alt','twitter:image:alt'}
SCHEMA_TEXT = {'headline','description','text','name','articleSection'}
UNCHANGED = {'Blurts','blurts','Notion','Google Tasks','Microsoft Planner','Microsoft To Do','Todoist','TickTick','Otter','Apple','iPhone','Android','iOS','App Store','Google Play','English','German','Spanish','Russian','Hello','Привет','Pro','Business','Health','Work','Family','Task','Routine','Waiting On','Appointment','Errand','Captured','Lens','USD','support@blurts.app','your@email.com'}
RUNTIME = [
    'Get Blurts for {platform}', 'Also on {platform}.', 'Session ID: {id}',
    'Authorization Failed', 'Something went wrong during authorization.', 'Need help?',
    'Please close this page and try signing in to Blurts again.', 'Missing Authorization Code',
    "We didn't receive an authorization code from Notion.", 'What to do:',
    'Close this page and try signing in to Blurts again. If the problem persists, please restart the Blurts app.',
    'Authorization Successful!', 'Opening Blurts app...', "App didn't open?",
    "If the Blurts app didn't open automatically, please open it manually. You can close this page now.",
    'Network error. Please try again or email us directly at support@blurts.app',
    'Language', 'Choose your language', 'App screenshots are shown in their original language.',
]

def norm(s): return re.sub(r'\s+', ' ', s).strip()
def key(s): return hashlib.sha256(norm(s).encode()).hexdigest()[:12]
def eligible(s):
    t=unescape(norm(s))
    return bool(t and any(c.isalpha() for c in t) and t not in UNCHANGED and not re.fullmatch(r'(?:https?://|mailto:|blurts://)\S+',t))

class Node:
    def __init__(self, tag='', attrs=None, raw='', parent=None):
        self.tag=tag; self.attrs=dict(attrs or []); self.raw=raw; self.children=[]; self.parent=parent
    def inner(self): return ''.join(c.html() if isinstance(c,Node) else c for c in self.children)
    def html(self):
        if not self.tag: return self.inner()
        attrs=''.join(' '+k+(('="'+escape(v,quote=True)+'"') if v is not None else '') for k,v in self.attrs.items())
        return '<'+self.tag+attrs+'>'+('' if self.tag in VOID else self.inner()+'</'+self.tag+'>')

class Parser(HTMLParser):
    def __init__(self, text):
        super().__init__(convert_charrefs=False); self.root=Node(); self.stack=[self.root]; self.feed(text)
    def handle_starttag(self,tag,attrs):
        n=Node(tag,attrs,parent=self.stack[-1]); self.stack[-1].children.append(n)
        if tag not in VOID: self.stack.append(n)
    def handle_startendtag(self,tag,attrs): self.handle_starttag(tag,attrs); self.handle_endtag(tag) if tag not in VOID else None
    def handle_endtag(self,tag):
        for i in range(len(self.stack)-1,0,-1):
            if self.stack[i].tag==tag: self.stack=self.stack[:i]; break
    def handle_data(self,data): self.stack[-1].children.append(data)
    def handle_entityref(self,name): self.handle_data('&'+name+';')
    def handle_charref(self,name): self.handle_data('&#'+name+';')
    def handle_comment(self,data): self.handle_data('<!--'+data+'-->')
    def handle_decl(self,decl): self.handle_data('<!'+decl+'>')

def inline(n): return all(not isinstance(c,Node) or (c.tag in INLINE and inline(c)) for c in n.children)
def source_files():
    excluded=set(LANGUAGES)|{'.git','node_modules','translation-work','scripts','content','docs'}
    return sorted(p for p in ROOT.rglob('*.html') if not set(p.relative_to(ROOT).parts)&excluded)
def clean_source(text):
    return re.sub(r'<!-- i18n-(head|bar):start -->.*?<!-- i18n-\1:end -->','',text,flags=re.S)
def path_of(p):
    s='/'+p.relative_to(ROOT).as_posix()
    return s[:-10] if s.endswith('index.html') else s
def localized(path,lang): return path if lang=='en' else '/'+lang+path

def transform_schema(obj,visit):
    if isinstance(obj,list): return [transform_schema(v,visit) for v in obj]
    if isinstance(obj,dict):
        return {k:visit(v,'text') if k in SCHEMA_TEXT and isinstance(v,str) else transform_schema(v,visit) for k,v in obj.items()}
    return obj

def walk(n,visit):
    if n.tag=='script':
        if n.attrs.get('type')=='application/ld+json':
            value=transform_schema(json.loads(n.inner()),visit)
            n.children=[json.dumps(value,ensure_ascii=False).replace('</','<\\/')]
        return
    if n.tag in {'style','svg','code'}: return
    for attr,value in list(n.attrs.items()):
        if attr in ATTRS and value: n.attrs[attr]=visit(value,'text')
    if n.tag=='meta' and (n.attrs.get('name') or n.attrs.get('property')) in META:
        n.attrs['content']=visit(n.attrs.get('content',''),'text')
    if n.tag in GROUP and inline(n):
        original=n.inner()
        if eligible(re.sub(r'<[^>]+>','',original)):
            translated=visit(norm(original),'html')
            if translated!=norm(original): n.children=Parser(translated).root.children
        # Whole paragraphs keep their inline markup, but nested accessible labels
        # still need translation. Do this after looking up the original block.
        for child in nodes(n):
            if child is n: continue
            for attr,value in list(child.attrs.items()):
                if attr in ATTRS and value: child.attrs[attr]=visit(value,'text')
        return
    for i,c in enumerate(n.children):
        if isinstance(c,Node): walk(c,visit)
        elif not c.lstrip().startswith(('<!--','<!')) and eligible(c):
            value=visit(norm(c),'html')
            if value!=norm(c):
                lead=c[:len(c)-len(c.lstrip())]; tail=c[len(c.rstrip()):]
                n.children[i]=lead+value+tail

def collect_units():
    catalog={}
    for p in source_files():
        page=path_of(p)
        def visit(value,kind):
            value=norm(value)
            if eligible(re.sub(r'<[^>]+>','',value)):
                k=key(value)
                item=catalog.setdefault(k,{'id':k,'kind':kind,'text':value,'pages':[]})
                if page not in item['pages']: item['pages'].append(page)
            return value
        walk(Parser(clean_source(p.read_text())).root,visit)
    for s in RUNTIME:
        catalog.setdefault(key(s),{'id':key(s),'kind':'text','text':s,'pages':['@runtime']})
    return sorted(catalog.values(),key=lambda x:(x['pages'][0],x['id']))

def extract():
    DATA.mkdir(parents=True,exist_ok=True)
    values=collect_units()
    (DATA/'source.json').write_text(json.dumps(values,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'pages':len(source_files()),'units':len(values),'words':sum(len(x['text'].split()) for x in values)}))

def nodes(n):
    yield n
    for c in n.children:
        if isinstance(c,Node): yield from nodes(c)

def translate(value,catalog):
    return catalog.get(key(value),norm(value))

def translated_url(value,page,lang,paths,asset=False):
    if not value or value.startswith(('#','mailto:','tel:','data:','javascript:','blurts:')): return value
    parsed=urlsplit(urljoin(ORIGIN+page,value))
    if parsed.netloc!=urlsplit(ORIGIN).netloc: return value
    path=parsed.path
    if path.endswith('/index.html'): path=path[:-10]
    if path in paths and not asset: path=localized(path,lang)
    if path=='/': path=localized('/',lang)
    # Root-relative resources remain shared; language pages must not look in /es/assets.
    return urlunsplit(('', '',path,parsed.query,parsed.fragment))

def patch_schema(obj,page,lang,paths):
    if isinstance(obj,list): return [patch_schema(v,page,lang,paths) for v in obj]
    if isinstance(obj,dict):
        return {k:(lang if k=='inLanguage' else patch_schema(v,page,lang,paths)) for k,v in obj.items()}
    if isinstance(obj,str) and obj.startswith(ORIGIN+'/'):
        u=translated_url(obj,page,lang,paths)
        return ORIGIN+u if u.startswith('/') else u
    return obj

def runtime_script(lang,catalog,page):
    strings={s:translate(s,catalog) for s in RUNTIME}
    data=json.dumps(strings,ensure_ascii=False).replace('<','\\u003c')
    return '<script>window.BLURTS_LANGUAGE='+json.dumps(lang)+';window.BLURTS_STRINGS='+data+''';
function blurtsT(key,values){var text=window.BLURTS_STRINGS[key]||key;Object.keys(values||{}).forEach(function(k){text=text.split('{'+k+'}').join(values[k]);});return text;}
</script>'''

def patch_runtime(text,lang,catalog):
    text=text.replace("a.querySelector('.lbl').textContent='Get Blurts for '+name;", "a.querySelector('.lbl').textContent=blurtsT('Get Blurts for {platform}',{platform:name});")
    text=text.replace("p.innerHTML='Also on <a href=\"'+ohref+'\">'+other+'</a>.';", "p.innerHTML=blurtsT('Also on {platform}.',{platform:'<a href=\"'+ohref+'\">'+other+'</a>'});")
    text=text.replace('`Session ID: ${sessionId}`',"blurtsT('Session ID: {id}',{id:sessionId})")
    text=text.replace("alert('Network error. Please try again or email us directly at support@blurts.app');", "alert(blurtsT('Network error. Please try again or email us directly at support@blurts.app'));")
    # OAuth callback messages live in JS templates; escape text, never change protocol/parameters.
    for s in RUNTIME[3:15]:
        if s=='Something went wrong during authorization.':
            text=text.replace("${errorDescription || 'Something went wrong during authorization.'}", "${escapeCallbackText(errorDescription || blurtsT('Something went wrong during authorization.'))}")
        else:
            rendered=escape(translate(s,catalog),quote=False).replace('`','\\`').replace('${','\\${')
            text=text.replace(s,rendered)
    if 'const contentDiv = document.getElementById(\'content\');' in text and 'function escapeCallbackText(' not in text:
        text=text.replace("const contentDiv = document.getElementById('content');", "function escapeCallbackText(value){return String(value).replace(/[&<>\"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','\"':'&quot;',\"'\":'&#39;'}[c];});}\n        const contentDiv = document.getElementById('content');")
    return text

def language_bar(page,lang,catalog):
    links=''.join('<a href="'+escape(localized(page,k))+'" lang="'+k+'" hreflang="'+k+'"'+(' aria-current="true"' if k==lang else '')+'>'+escape(v)+'</a>' for k,v in LANGUAGES.items())
    globe='<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c-5 5-5 13 0 18M12 3c5 5 5 13 0 18"/></svg>'
    return '<!-- i18n-bar:start --><div class="locale-bar"><details class="language-menu"><summary aria-label="'+escape(translate('Choose your language',catalog),quote=True)+'">'+globe+'<span>'+LANGUAGES[lang]+'</span><svg class="language-chevron" width="12" height="12" viewBox="0 0 12 12" aria-hidden="true"><path d="m3 4.5 3 3 3-3"/></svg></summary><div class="language-options" aria-label="'+escape(translate('Language',catalog),quote=True)+'">'+links+'</div></details></div><!-- i18n-bar:end -->'

def build(languages=None):
    languages=languages or list(LANGUAGES)
    files=source_files(); paths={path_of(p) for p in files}
    sources={path_of(p):clean_source(p.read_text()) for p in files}
    units=json.loads((DATA/'source.json').read_text()); expected={v['id'] for v in units}
    current={v['id'] for v in collect_units()}
    if current!=expected:
        raise SystemExit(f'Source catalog is stale ({len(current-expected)} new, {len(expected-current)} removed units). Run extract, translate new units, then build.')
    catalogs={'en':{v['id']:v['text'] for v in units}}
    for lang in languages:
        if lang=='en': continue
        catalogs[lang]=json.loads((DATA/(lang+'.json')).read_text())
        missing=[k for k in expected if not isinstance(catalogs[lang].get(k),str) or not catalogs[lang][k].strip()]
        if missing: raise SystemExit(f'{lang}: {len(missing)} translations missing; refusing English fallback publication.')
    style_version=hashlib.sha256((ROOT/'css/i18n.css').read_bytes()).hexdigest()[:10]
    script_version=hashlib.sha256((ROOT/'js/i18n.js').read_bytes()).hexdigest()[:10]
    for lang in languages:
        catalog=catalogs[lang]
        for page,source in sources.items():
            tree=Parser(source).root
            if lang!='en': walk(tree,lambda s,kind:translate(s,catalog))
            for n in nodes(tree):
                if n.tag=='html': n.attrs['lang']=lang
                for attr in ('href','src','poster','action'):
                    if n.attrs.get(attr):
                        n.attrs[attr]=translated_url(n.attrs[attr],page,lang,paths,asset=n.tag in {'img','script','source','video'} or n.attrs.get('rel') in {'stylesheet','icon'})
                if n.tag=='link' and n.attrs.get('rel')=='canonical': n.attrs['href']=ORIGIN+localized(page,lang)
                if n.tag=='meta' and n.attrs.get('property')=='og:url': n.attrs['content']=ORIGIN+localized(page,lang)
                if n.tag=='script' and n.attrs.get('type')=='application/ld+json':
                    n.children=[json.dumps(patch_schema(json.loads(n.inner()),page,lang,paths),ensure_ascii=False).replace('</','<\\/')]
                elif n.tag=='script' and not n.attrs.get('src'):
                    n.children=[patch_runtime(n.inner(),lang,catalog)]
            text=tree.html() if lang!='en' else patch_runtime(source,lang,catalog)
            # Keep genuine screenshots unchanged, explain their language in the translated caption.
            if lang!='en' and '/assets/screenshots/' in text:
                note='<p class="screenshot-language-note">'+escape(translate('App screenshots are shown in their original language.',catalog))+'</p>'
                text=text.replace('</figcaption>',note+'</figcaption>')
            alternates=''.join('<link rel="alternate" hreflang="'+k+'" href="'+ORIGIN+localized(page,k)+'">' for k in LANGUAGES)
            alternates+='<link rel="alternate" hreflang="x-default" href="'+ORIGIN+page+'">'
            canonical='' if 'rel="canonical"' in text else '<link rel="canonical" href="'+ORIGIN+localized(page,lang)+'">'
            noindex='<meta name="robots" content="noindex,follow">' if page in {'/payment-success.html','/payment-cancel.html'} and 'name="robots"' not in text else ''
            head='<!-- i18n-head:start -->'+canonical+noindex+alternates+'<meta property="og:locale" content="'+{'en':'en_US','es':'es_ES','de':'de_DE','ko':'ko_KR','ja':'ja_JP','ru':'ru_RU','fr':'fr_FR','pt-BR':'pt_BR'}[lang]+'"><link rel="stylesheet" href="/css/i18n.css?v='+style_version+'">'+runtime_script(lang,catalog,page)+'<script defer src="/js/i18n.js?v='+script_version+'"></script><!-- i18n-head:end -->'
            text=text.replace('</head>',head+'</head>')
            text=re.sub(r'(<body\b[^>]*>)',lambda m:m[1]+language_bar(page,lang,catalog),text,count=1)
            target=ROOT/localized(page,lang).lstrip('/')
            if page.endswith('/'): target=target/'index.html'
            target.parent.mkdir(parents=True,exist_ok=True); target.write_text(text)
    # Generate sitemap from English records; no callback/payment URLs enter search.
    ns='http://www.sitemaps.org/schemas/sitemap/0.9'; ET.register_namespace('',ns)
    tree=ET.parse(ROOT/'sitemap.xml'); old={}
    for el in tree.getroot():
        url=el.find('{'+ns+'}loc').text
        if urlsplit(url).path.split('/')[1] not in set(LANGUAGES)-{'en'}: old[url]=el
    root=ET.Element('{'+ns+'}urlset')
    for url,el in old.items():
        for lang in LANGUAGES:
            if lang!='en' and urlsplit(url).path not in paths: continue
            copy=ET.fromstring(ET.tostring(el))
            copy.find('{'+ns+'}loc').text=ORIGIN+localized(urlsplit(url).path,lang)
            if lang!='en':
                mod=copy.find('{'+ns+'}lastmod')
                if mod is None: mod=ET.SubElement(copy,'{'+ns+'}lastmod')
                mod.text='2026-12-12'
            root.append(copy)
    tree=ET.ElementTree(root); ET.indent(tree,space='  '); tree.write(ROOT/'sitemap.xml',encoding='utf-8',xml_declaration=True)
    (DATA/'pages.json').write_text(json.dumps(sorted(paths),indent=2)+'\n')
    print(f'Built {len(files)*len(languages)} pages in {len(languages)} languages.')

if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='extract': extract()
    elif len(sys.argv)>1 and sys.argv[1]=='build': build(sys.argv[2:] or None)
