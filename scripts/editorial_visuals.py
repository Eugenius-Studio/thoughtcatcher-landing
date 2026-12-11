"""Accessible, translatable editorial diagrams; no client-side rendering required."""
from html import escape as E

ICONS = {
    'bell': '<path d="M8 18h16l-2-4V11a6 6 0 0 0-12 0v3l-2 4ZM13 23a3 3 0 0 0 6 0"/>',
    'chat': '<path d="M6 6h20v15H15l-6 5v-5H6V6Z"/><path d="M11 11h10M11 16h6"/>',
    'target': '<circle cx="16" cy="16" r="11"/><circle cx="16" cy="16" r="6"/><circle cx="16" cy="16" r="1"/>',
    'check': '<circle cx="16" cy="16" r="11"/><path d="m10 16 4 4 8-9"/>',
    'note': '<path d="M8 4h12l5 5v19H8V4ZM20 4v6h5M12 15h9M12 20h7"/>',
    'clock': '<circle cx="16" cy="16" r="11"/><path d="M16 9v8l5 3"/>',
    'search': '<circle cx="14" cy="14" r="8"/><path d="m20 20 7 7"/>',
    'pause': '<circle cx="16" cy="16" r="11"/><path d="M12 11v10M20 11v10"/>',
    'question': '<circle cx="16" cy="16" r="11"/><path d="M12 12a4 4 0 0 1 8 0c0 4-4 3-4 6M16 22v.1"/>',
    'phone': '<rect x="9" y="3" width="14" height="26" rx="3"/><path d="M14 7h4M15 25h2"/>',
    'computer': '<rect x="4" y="5" width="24" height="17" rx="2"/><path d="M16 22v5M10 27h12"/>',
    'watch': '<rect x="8" y="9" width="16" height="14" rx="4"/><path d="m11 9 1-6h8l1 6M11 23l1 6h8l1-6M16 12v5l3 2"/>',
}

def icon(name):
    return '<svg class="visual-icon" viewBox="0 0 32 32" width="32" height="32" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">'+ICONS[name]+'</svg>'

def arrow():
    return '<svg class="visual-arrow" viewBox="0 0 32 24" width="32" height="24" aria-hidden="true" focusable="false"><path d="M2 12h26m-8-7 8 7-8 7" fill="none" stroke="currentColor" stroke-width="1.5"/></svg>'

def text_pair(item):
    return '<strong>'+E(item['label'])+'</strong><p>'+E(item['text'])+'</p>'

def graphic(v):
    kind=v['type']; identity=E(v['id'],quote=True)
    out='<figure class="editorial-visual visual-kind-'+kind+'" aria-labelledby="'+identity+'-title">'
    out+='<figcaption><span class="visual-kicker">'+E(v.get('kicker','Visual guide'))+'</span><h3 id="'+identity+'-title">'+E(v['title'])+'</h3><p>'+E(v['caption'])+'</p></figcaption>'
    if kind=='routes':
        out+='<div class="visual-routes">'
        for item in v['items']:
            out+='<div class="visual-route"><div class="visual-source">'+icon(item['icon'])+'<strong>'+E(item['label'])+'</strong></div>'+arrow()+'<div class="visual-response">'+text_pair(item['response'])+'</div></div>'
        out+='</div><div class="visual-destination">'+icon('target')+'<strong>'+E(v['result'])+'</strong></div>'
    elif kind=='steps':
        out+='<ol class="visual-steps">'
        for item in v['items']:
            out+='<li>'+icon(item['icon'])+'<div>'+text_pair(item)+'</div>'+arrow()+'</li>'
        out+='</ol><p class="visual-footnote">'+E(v['note'])+'</p>'
    elif kind=='note':
        out+='<div class="visual-paper"><div class="visual-paper-top">'+icon('note')+'<strong>'+E(v['label'])+'</strong></div><dl>'
        for item in v['items']: out+='<div><dt>'+E(item['label'])+'</dt><dd>'+E(item['text'])+'</dd></div>'
        out+='</dl></div>'
    elif kind=='loop':
        out+='<div class="visual-loop"><div class="visual-loop-track">'
        for item in v['items']: out+='<span>'+E(item)+'</span>'+arrow()
        out+='</div><div class="visual-loop-return" aria-hidden="true"><svg viewBox="0 0 480 30" preserveAspectRatio="none" aria-hidden="true" focusable="false"><path d="M468 0v14H12V3m-6 7 6-7 6 7" fill="none" stroke="currentColor" stroke-width="1.5" stroke-dasharray="5 5"/></svg></div><p>'+E(v['loopLabel'])+'</p></div><div class="visual-exit">'+icon('check')+'<div>'+text_pair(v['exit'])+'</div></div>'
    elif kind in ('brief','matrix'):
        out+='<div class="visual-grid">'
        for item in v['items']:
            out+='<div class="visual-tile">'+icon(item['icon'])+text_pair(item)+'</div>'
        out+='</div>'
    elif kind=='decision':
        out+='<div class="visual-question">'+icon('question')+'<strong>'+E(v['question'])+'</strong></div><ul class="visual-branches">'
        for item in v['items']:
            out+='<li><span class="visual-branch-label">'+E(item['label'])+'</span>'+arrow()+'<p>'+E(item['text'])+'</p></li>'
        out+='</ul>'
    elif kind=='devices':
        out+='<div class="visual-message">'+icon('bell')+'<strong>'+E(v['label'])+'</strong></div><div class="visual-device-grid">'
        for item in v['items']:
            out+='<div>'+icon(item['icon'])+'<strong>'+E(item['label'])+'</strong><p>'+E(item['text'])+'</p></div>'
        out+='</div><p class="visual-footnote">'+E(v['note'])+'</p>'
    elif kind=='test':
        out+='<div class="visual-tests">'
        for item in v['items']:
            out+='<div class="visual-test"><div>'+icon(item['icon'])+'<strong>'+E(item['label'])+'</strong></div>'+arrow()+'<p>'+E(item['text'])+'</p></div>'
        out+='</div><div class="visual-test-note">'+icon('clock')+'<p>'+E(v['note'])+'</p></div>'
    else: raise ValueError('Unknown editorial graphic: '+kind)
    return out+'</figure>'
