#!/usr/bin/env python3
"""Regression checks for the shared grocery discovery path (stdlib only)."""
import json
import struct
from pathlib import Path
from urllib.parse import urlsplit
import xml.etree.ElementTree as ET

import localize as L

ROOT = Path(__file__).resolve().parents[1]
GUIDE = '/blog/shared-grocery-list.html'
ANCHORS = [
    'one-shopping-trip-one-list-you-can-both-use',
    'speak-the-items-then-check-the-result',
    'invite-someone-to-the-current-trip',
    'check-things-off-while-you-shop',
    'understand-what-happens-after-the-trip',
    'try-one-small-trip-before-relying-on-it',
    'questions',
]
STORE_LINKS = {
    'grocery_guide_app_store_click': 'apps.apple.com',
    'grocery_guide_google_play_click': 'play.google.com',
}
SOCIAL = '/assets/shared-grocery-list-social.png'
SITEMAP = {e.text for e in ET.parse(ROOT / 'sitemap.xml').getroot().iter('{http://www.sitemaps.org/schemas/sitemap/0.9}loc')}
def nodes(route):
    file = ROOT / route.lstrip('/')
    if route.endswith('/'):
        file = file / 'index.html'
    return list(L.nodes(L.Parser(file.read_text()).root))
def links(ns):
    return [n for n in ns if n.tag == 'a']
def under(n, *, tag=None, id=None, cls=None):
    while n is not None:
        if (tag is None or n.tag == tag) and (id is None or n.attrs.get('id') == id) and (cls is None or cls in n.attrs.get('class','').split()):
            return True
        n = n.parent
    return False

for locale in L.LANGUAGES:
    route = L.localized(GUIDE,locale)
    assert L.ORIGIN + route in SITEMAP, route
    ns = nodes(route)
    assert [n.attrs.get('href') for n in ns if n.tag=='link' and n.attrs.get('rel')=='canonical'] == [L.ORIGIN+route], route
    assert len([n for n in ns if n.tag=='link' and n.attrs.get('hreflang')])==9, route
    assert set(ANCHORS)<= {n.attrs.get('id') for n in ns}, route
    meta = {n.attrs.get('property') or n.attrs.get('name'):n.attrs.get('content') for n in ns if n.tag=='meta'}
    assert meta['og:image']==L.ORIGIN+SOCIAL and meta['twitter:image']==L.ORIGIN+SOCIAL, route
    assert meta['twitter:card']=='summary_large_image' and meta['og:image:alt'], route
    schemas = [json.loads(n.inner()) for n in ns if n.tag=='script' and n.attrs.get('type')=='application/ld+json']
    article = next(s for s in schemas if s['@type']=='BlogPosting')
    faq = next(s for s in schemas if s['@type']=='FAQPage')
    assert article['mainEntityOfPage']==L.ORIGIN+route and article['image']==L.ORIGIN+SOCIAL and len(faq['mainEntity'])>=8, route
    for event,host in STORE_LINKS.items():
        found=[a for a in links(ns) if event in a.attrs.get('onclick','') and urlsplit(a.attrs['href']).netloc==host]
        assert len(found)==2, (route,event)
        assert any(under(a,tag='header',cls='article-head') for a in found), route
        assert any(under(a,cls='article-cta') for a in found), route
    for path in ['/','/features/','/blog/','/use-cases/','/blog/voice-to-tasks.html','/blog/blurts-vs-apple-reminders.html']:
        origin = L.localized(path,locale)
        a = [a for a in links(nodes(origin)) if a.attrs.get('href') == route]
        assert a, (origin,route)
        assert any(under(x,tag='footer') for x in a), origin
        if path=='/':
            assert any(under(x,id='shared-grocery-list') and 'homepage_grocery_feature_click' in x.attrs.get('onclick','') for x in a),origin
        elif path.startswith('/blog/') and path!='/blog/':
            assert any(under(x,cls='article-body') for x in a), origin
        elif path=='/features/':
            coll=next(json.loads(n.inner()) for n in nodes(origin) if n.tag=='script' and n.attrs.get('type')=='application/ld+json')
            assert coll['mainEntity']['itemListElement'][1]['url']==L.ORIGIN+route, origin
    print(locale+': homepage, guide, feature index, blog, use case, contextual links and store events verified')

with (ROOT / SOCIAL.lstrip('/')).open('rb') as f:
    sig = f.read(24)
assert sig[:8]==b'\x89PNG\r\n\x1a\n' and struct.unpack('>II',sig[16:24])==(1200,630)
print('All eight locales and social image passed.')
