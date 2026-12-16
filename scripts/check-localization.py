#!/usr/bin/env python3
"""Validate full translation coverage and the generated multilingual website."""
import json
import re
import sys
from collections import Counter
from html import unescape
from pathlib import Path
from urllib.parse import urljoin, urlsplit, unquote
import xml.etree.ElementTree as ET
import localize as L

errors=[]; warnings=[]
source=json.loads((L.DATA/'source.json').read_text())
by_id={u['id']:u for u in source}
review_file=L.DATA/'release-review.json'
if review_file.exists():
    review=json.loads(review_file.read_text())
    if not review.get('releaseReady',False):
        message='Privacy/account guarantees await owner confirmation; see content/i18n/release-review.json.'
        (errors if '--release' in sys.argv else warnings).append(message)

def signature(text):
    tree=L.Parser(text).root
    return Counter((n.tag,tuple(sorted(n.attrs.items()))) for n in L.nodes(tree) if n.tag)

for lang in L.LANGUAGES:
    if lang=='en': continue
    file=L.DATA/(lang+'.json')
    if not file.exists(): errors.append(f'{lang}: missing catalog'); continue
    catalog=json.loads(file.read_text())
    missing=set(by_id)-set(catalog)
    if missing: errors.append(f'{lang}: {len(missing)} missing units')
    for k,v in catalog.items():
        if k not in by_id: continue # obsolete keys can survive source revisions harmlessly
        unit=by_id[k]; src=unit['text']
        if not isinstance(v,str) or not v.strip(): errors.append(f'{lang}:{k}: empty translation'); continue
        if unit['kind']=='html' and signature(src)!=signature(v): errors.append(f'{lang}:{k}: inline markup or attributes changed')
        if Counter(re.findall(r'\{\w+\}',src))!=Counter(re.findall(r'\{\w+\}',v)): errors.append(f'{lang}:{k}: placeholder mismatch')
        plain=unescape(re.sub(r'<[^>]+>','',src))
        if v==src and len(plain.split())>=7 and 'Sag es einfach so' not in src:
            warnings.append(f'{lang}:{k}: unchanged long source: {plain[:90]}')
    print(f'{lang}: {len(set(catalog)&set(by_id))}/{len(by_id)} units')

if '--catalogs' in sys.argv:
    print(json.dumps({'errors':errors,'warnings':warnings},ensure_ascii=False,indent=2)); sys.exit(bool(errors))

paths=json.loads((L.DATA/'pages.json').read_text())
all_pages={}
article_citations={}
for lang in L.LANGUAGES:
    for path in paths:
        route=L.localized(path,lang)
        file=L.ROOT/route.lstrip('/')
        if path.endswith('/'): file=file/'index.html'
        if not file.exists(): errors.append(f'Missing page: {route}'); continue
        raw=file.read_text(); tree=L.Parser(raw).root; ns=list(L.nodes(tree)); all_pages[route]=(tree,ns)
        trackers=[n for n in ns if n.tag=='script' and n.attrs.get('src')=='/js/analytics.js']
        if len(trackers)!=(0 if path=='/connection/notion.html' else 1) or 'googletagmanager.com' in raw:
            errors.append(f'{route}: incorrect production analytics loader')
        if path.startswith('/blog/') and path.endswith('.html') and 'id6759391044' in raw:
            if 'com.blurts.app' not in raw or "Blog Post - Download iOS" in raw:
                errors.append(f'{route}: missing or duplicate store tracking')
        html=next((n for n in ns if n.tag=='html'),None)
        if not html or html.attrs.get('lang')!=lang: errors.append(f'{route}: wrong document language')
        ids=[n.attrs['id'] for n in ns if n.attrs.get('id')]
        if len(ids)!=len(set(ids)): errors.append(f'{route}: duplicate element IDs')
        canon=[n.attrs.get('href') for n in ns if n.tag=='link' and n.attrs.get('rel')=='canonical']
        if canon!=[L.ORIGIN+route]: errors.append(f'{route}: wrong canonical {canon}')
        alternate_nodes=[n for n in ns if n.tag=='link' and n.attrs.get('rel')=='alternate']
        alternates={n.attrs.get('hreflang'):n.attrs.get('href') for n in alternate_nodes}
        expect={k:L.ORIGIN+L.localized(path,k) for k in L.LANGUAGES};expect['x-default']=L.ORIGIN+path
        if alternates!=expect: errors.append(f'{route}: incomplete alternate languages')
        if len(alternate_nodes)!=len(expect): errors.append(f'{route}: duplicate alternate language links')
        if not any(n.tag=='title' and n.inner().strip() for n in ns): errors.append(f'{route}: missing title')
        if path!='/connection/notion.html' and len([n for n in ns if n.tag=='h1'])!=1: errors.append(f'{route}: expected one H1')
        if path in {'/payment-success.html','/payment-cancel.html','/connection/notion.html'}:
            robots=[n.attrs.get('content','') for n in ns if n.tag=='meta' and n.attrs.get('name')=='robots']
            if not any('noindex' in value for value in robots): errors.append(f'{route}: utility page must be noindex')
        for n in ns:
            if n.tag=='script' and n.attrs.get('type')=='application/ld+json':
                try: schema=json.loads(n.inner())
                except ValueError: errors.append(f'{route}: invalid structured data'); continue
                if schema.get('inLanguage') and schema['inLanguage']!=lang: errors.append(f'{route}: wrong schema language')
                if schema.get('@type')=='BlogPosting': article_citations[route]=schema.get('citation')
        if 'YOUR_SCRIPT_ID' in raw: errors.append(f'{route}: account deletion endpoint is a placeholder')

def check_voice_guides():
    """Keep the localized exercises, references and collection in sync."""
    groups=json.loads((L.ROOT/'content/seo/voice.json').read_text())
    posts=[post for group in groups for post in group['posts']]
    for lang in L.LANGUAGES:
        index=L.localized('/blog/',lang)
        if index not in all_pages:
            errors.append(f'{index}: missing blog index')
            continue
        hub=next((n for n in all_pages[index][1] if n.attrs.get('id')=='voice'),None)
        if hub is None:
            errors.append(f'{index}: missing voice collection')
            continue
        links={n.attrs.get('href') for n in L.nodes(hub) if n.tag=='a'}
        for post in posts:
            route=L.localized('/blog/'+post['slug']+'.html',lang)
            if route not in links or route not in all_pages:
                errors.append(f'{index}: missing voice guide or link to {route}')
                continue
            ns=all_pages[route][1]
            article=next((n for n in ns if n.tag=='article'),None)
            if article is None:
                errors.append(f'{route}: missing article')
                continue
            nodes=list(L.nodes(article))
            inputs=Counter(n.attrs.get('type') for n in nodes if n.tag=='input')
            if inputs['checkbox']!=len(post['checklist']['lines']) or inputs['number']!=3*len(post.get('trialApps',[])):
                errors.append(f'{route}: incomplete checklist or comparison worksheet')
            sources=[s['url'] for s in post['sources']]
            anchors={n.attrs.get('href') for n in nodes if n.tag=='a'}
            expected={*sources,index+'#voice',L.localized('/',lang),L.localized('/blog/'+post['guide']+'.html',lang)}
            if expected-anchors:
                errors.append(f'{route}: missing article links {sorted(expected-anchors)}')
            if article_citations.get(route)!=sources:
                errors.append(f'{route}: missing or incorrect article citations')

check_voice_guides()
checked=0
for route,(tree,ns) in all_pages.items():
    for n in ns:
        for attr in ('href','src','action','poster'):
            value=n.attrs.get(attr,'')
            if not value or value.startswith(('mailto:','tel:','data:','javascript:','blurts:')): continue
            url=urlsplit(urljoin(L.ORIGIN+route,value))
            if url.netloc!='blurts.app': continue
            dest=unquote(url.path); file=L.ROOT/dest.lstrip('/')
            if dest.endswith('/'): file=file/'index.html'
            checked+=1
            if not file.exists(): errors.append(f'{route}: missing target {value}'); continue
            if url.fragment and dest in all_pages:
                if unquote(url.fragment) not in {node.attrs.get('id') for node in all_pages[dest][1]}: errors.append(f'{route}: missing fragment {value}')
            # Content links stay in the current locale, except the explicit language menu.
            locale=route.split('/')[1]
            if locale in set(L.LANGUAGES)-{'en'} and n.tag=='a' and not n.attrs.get('hreflang') and dest in paths and not value.startswith('#'):
                errors.append(f'{route}: content link leaves locale: {value}')

tree=ET.parse(L.ROOT/'sitemap.xml'); urls=[n.text for n in tree.getroot().iter('{http://www.sitemaps.org/schemas/sitemap/0.9}loc')]
if len(urls)!=len(set(urls)): errors.append('Duplicate sitemap entries')
for route in all_pages:
    utility=any(route.endswith(p) for p in ('/payment-success.html','/payment-cancel.html','/connection/notion.html'))
    if utility and L.ORIGIN+route in urls: errors.append(f'{route}: utility page in sitemap')
    if not utility and L.ORIGIN+route not in urls: errors.append(f'{route}: missing from sitemap')
print(json.dumps({'pages':len(all_pages),'links_and_assets':checked,'sitemap_urls':len(urls),'errors':errors,'warnings':warnings},ensure_ascii=False,indent=2))
sys.exit(bool(errors))
