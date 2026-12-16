"""Illustrations and native practice checklists for the voice capture series."""
from html import escape
from editorial_visuals import icon, ICONS
from grocery_visuals import ART, art, jar, path, red, gold, paper, blue, green, ink, leaf, brown

# Share the scale and ink colors of the site's existing grocery illustrations.
def circle(x, y, r, fill):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}"/>'

def rect(x, y, w, h, r, fill):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"/>'

def wheel(x):
    return circle(x,74,21,paper) + circle(x,74,15,blue)

def notebook(color):
    return (rect(23,16,74,82,9,color)+rect(28,14,64,78,7,paper)
            +path('M41 9V22M60 9V22M79 9V22M38 41H78M38 56H63M38 71H54'))

def calendar():
    return (rect(16,18,88,78,9,paper)+path('M16 38V26Q16 18 24 18H96Q104 18 104 26V38Z',red)
            +path('M36 10V26M84 10V26','none',5)
            +path('M32 53H40M53 53H61M74 53H82M32 72H40M53 72H61','none',4))

def clock():
    return circle(77,76,25,gold)+path('M77 60V77L88 83','none',4)

def mic():
    return (rect(42,10,36,61,18,red)+path('M42 28H53M42 38H53M42 48H53M77 28H66M77 38H66M77 48H66')
            +path('M31 51Q31 81 60 81Q89 81 89 51M60 81V96M44 96H76','none',5)
            +path('M22 23L12 17M19 35H8M98 23L108 17M101 35H112','none',3))

DRAWINGS = {
    'slides':(rect(14,15,91,65,5,paper)+rect(10,11,99,10,4,blue)
              +path('M59 80V87L45 101M59 87L73 101M27 35H49M27 46H41')
              +path('M53 66V52H65V66M71 66V33H83V66',leaf)
              +path('M76 89 79 75 100 54 110 64 89 85Z',gold)+path('M79 75 89 85M94 60 104 70')),
    'shift':(path('M44 9A32 32 0 1 0 69 56A35 35 0 0 1 44 9Z',blue)
             +path('M76 26H97L86 15M97 26 86 37M45 88H20L31 76M20 88 31 99','none',4)
             +circle(82,76,18,gold)+path('M82 48V53M82 99V104M54 76H59M105 76H110M62 56 66 60M98 92 102 96M62 96 66 92M98 60 102 56')),
    'keep':(rect(25,22,69,73,6,red)+path('M13 12H81V64L64 81H13Z',gold)
            +path('M64 81V64H81Z',paper)+path('M26 28H65M26 40H56M26 52H47')
            +circle(83,74,24,blue)+path('M70 74 79 83 96 64','none',5)),
    'board':(rect(9,17,103,78,8,paper)+path('M9 34H112M43 34V94M77 34V94')
             +rect(16,43,20,21,3,gold)+rect(16,70,20,15,3,red)+rect(50,43,20,27,3,blue)
             +circle(94,55,12,leaf)+path('M88 55 93 60 101 50')),
    'correct':(mic()+circle(86,75,24,paper)+path('M72 70H90A8 8 0 0 1 90 86H81M80 61 71 70 80 79','none',4)),
    'phones':(rect(9,13,44,83,9,blue)+rect(15,23,32,58,3,paper)+circle(31,88,2,ink)
              +rect(68,18,44,83,9,gold)+rect(74,28,32,58,3,paper)+circle(90,93,2,ink)
              +path('M32 45H88L80 37M88 45 80 53M88 65H32L40 57M32 65 40 73','none',4)),
    'speaker':(path('M22 53C22 20 98 20 98 53V73C98 107 22 107 22 73Z',blue)
               +path('M30 39C39 25 81 25 90 39C87 56 33 56 30 39Z',paper)
               +path('M50 41V37M57 44V34M64 42V36M71 40V38M39 19 32 12M59 15V6M80 19 87 12')
               +''.join(circle(x,y,1,ink) for y in (62,72,82) for x in range(40,90,10))),
    'bike':wheel(32)+wheel(88)+path('M32 74L48 42L65 74H32L46 50H79L65 74M88 74L75 32H87Q94 32 90 41M39 40H54','none',4),
    'chair':path('M30 23Q50 10 81 16L84 45Q57 40 33 54Z',gold)+path('M33 54V92M84 45V84M55 67L52 100M95 60V93','none',5)+path('M33 54 84 45 98 59 55 70Z',red),
    'calendar':calendar()+clock(),
    'cycle':rect(25,14,70,84,10,paper)+path('M38 51Q41 28 68 35L81 44M82 29V45H67M82 62Q79 85 52 78L39 69M38 84V68H53','none',6)+circle(60,56,8,leaf),
    'book':path('M20 26L86 10 101 80 35 99Q23 99 23 87Z',green)+path('M30 82 96 67 99 84 35 99Q21 95 30 82Z',paper)+path('M20 26L82 10 96 68 30 84Q21 86 23 92Z',blue)+path('M33 35 73 25 77 44 37 53Z',paper)+path('M41 90 85 79'),
    'watch':path('M42 27 44 8H76L79 27M42 85 44 104H76L79 85',blue)+rect(28,22,64,68,16,ink)+rect(34,28,52,56,11,paper)+path('M95 42V53M48 55 57 65 74 45','none',5),
    'mic':mic(),
    'train':path('M42 73 22 103M78 73 98 103M32 95H88','none',5)+rect(26,10,68,76,14,gold)+rect(32,27,56,32,6,blue)+path('M60 27V59M48 19H72')+circle(41,72,6,paper)+circle(79,72,6,paper),
    'pen':notebook(blue)+path('M56 77 62 57 94 23 107 35 75 69Z',gold)+path('M62 57 75 69M87 30 100 42M58 74 61 67 66 71Z',ink),
    'menu':path('M19 23H92V92H38L19 104Z',paper)+path('M32 38H76M32 51H54M32 64H45')+circle(80,70,25,red)+path('M68 70 76 79 92 61','none',4),
    'tape':rect(10,24,100,68,10,gold)+rect(20,35,80,37,7,paper)+circle(38,54,11,blue)+circle(82,54,11,blue)+path('M36 93 43 79H77L84 93Z',red)+path('M54 54H66'),
    'shoe':path('M15 66Q26 58 22 29Q30 19 44 38L58 31 78 56 98 64Q110 68 107 82H20Z',blue)+path('M16 76Q66 81 107 73V88Q51 94 15 89Z',paper)+path('M46 46 61 36M55 54 67 43M64 61 74 51M20 55 35 68'),
    'key':path('M53 38 100 79 90 92 80 84 73 91 62 80 68 74 40 49Z',gold)+circle(37,35,25,gold)+circle(32,30,9,paper)+path('M52 47 90 79'),
    'pear':path('M61 23C84 21 73 42 92 61C114 99 35 114 24 81C18 64 40 50 42 36Q45 21 61 23Z',leaf)+path('M57 24 62 7M58 24Q75 3 91 15Q76 29 58 24Z',green)+path('M35 76Q35 65 43 59'),
    'paste':path('M18 34H102L94 86Q60 101 26 86Z',red)+rect(14,19,92,19,6,brown)+path('M29 49H91L88 78H32Z',paper)+path('M43 68Q65 68 66 54Q90 56 61 70Q50 76 43 68Z',red),
    'capers':jar(green,leaf)+circle(52,67,5,green)+circle(66,69,6,green)+circle(60,60,5,leaf),
}

def drawing(name, tilt=-6):
    if name in ART:
        return art(name, tilt)
    return ('<svg viewBox="0 0 120 112" aria-hidden="true" focusable="false" stroke="#253348" '
            'stroke-width="3" stroke-linecap="round" stroke-linejoin="round">'
            '<ellipse cx="60" cy="99" rx="39" ry="6" fill="#253348" opacity=".11" stroke="none"/>'
            f'<g transform="rotate({tilt} 60 55)">{DRAWINGS[name]}</g></svg>')

def voice_wave():
    heights = (6,13,8,19,31,14,10,25,17,8,5,12,20,35,22,14,8,9,22,15,7,12,5)
    bars = ''.join(f'<rect x="{6*i}" y="{(38-h)/2}" width="3.6" height="{h}" rx="1.8"/>' for i,h in enumerate(heights))
    return f'<svg class="voice-wave" viewBox="0 0 136 38" aria-hidden="true" focusable="false" fill="currentColor">{bars}</svg>'

def voice_figure(p, section):
    ident = p['slug'] + ('-prompt' if section == 0 else '-practice')
    caption = 'Try saying this' if section == 0 else p['checklist']['title']
    if section == 0:
        kind = 'voice-prompt'
        content = (f'<div class="voice-bubble"><p>{escape(p["voiceExample"])}</p></div>'
                   '<div class="voice-sketch">'+drawing(p['illustration'])+'</div>'+voice_wave())
    else:
        kind = 'voice-practice'
        rows = []
        for line in p['checklist']['lines']:
            mark = line['icon']
            image = icon(mark) if mark in ICONS else drawing(mark)
            rows.append('<li><label><input type="checkbox">'+image+'<span>'+escape(line['text'])+'</span></label></li>')
        content = '<ul>'+''.join(rows)+'</ul>'
    return (f'<figure class="voice-figure {kind} voice-{p["tone"]}" aria-labelledby="{ident}">'
            f'<figcaption id="{ident}">{escape(caption)}</figcaption>{content}</figure>')

def app_trial(apps):
    """An unscored comparison worksheet. Inputs have no names or delivery endpoint."""
    fields = ['Taps to start', 'Corrections', 'Tasks found later']
    columns = ''.join(f'<span id="trial-{i}">{label}</span>' for i,label in enumerate(fields))
    rows = []
    for i,app in enumerate(apps):
        cells = []
        for j,label in enumerate(fields):
            maximum = ' max="3"' if j == 2 else ''
            cells.append(f'<label><span>{label}</span><input type="number" inputmode="numeric" min="0"{maximum} '
                         f'aria-labelledby="app-{i} trial-{j}" autocomplete="off"></label>')
        rows.append(f'<div class="trial-row"><strong id="app-{i}">{escape(app)}</strong>'+''.join(cells)+'</div>')
    return ('<section class="app-trial" aria-labelledby="trial-title">'
            '<h3 id="trial-title">Compare your own results</h3>'
            '<p>Try all three errands in each app. Use separate requests if needed. Count the taps before the first request and the corrections across all three. After lunch, count the tasks you can find. Leave untested apps blank.</p>'
            '<div class="trial-grid"><div class="trial-head">'+columns+'</div>'+''.join(rows)+'</div>'
            '<p>These figures stay on this page. Take a screenshot to keep them.</p></section>')

def voice_collection(groups):
    sections = []
    for group,mark in zip(groups,['bike','watch','pen','jar']):
        links = ''.join(f'<li><a href="/blog/{p["slug"]}.html">{escape(p["title"])}</a></li>' for p in group['posts'])
        sections.append(f'<section class="voice-section voice-{group["tone"]}"><h3>'+drawing(mark)
                        +escape(group['title'])+'</h3><ul>'+links+'</ul></section>')
    return ('<section class="voice-index" id="voice" aria-labelledby="voice-title">'
            '<div class="voice-banner"><div><h2 id="voice-title">From a spoken thought to a checked box</h2>'
            '<p>Try a phrase, see what to look for in your list and fix the part that got lost.</p>'
            '<a href="/">Explore the Blurts voice to-do list app</a></div>'
            '<div class="voice-banner-art">'+drawing('mic',-12)+voice_wave()+drawing('menu',9)+'</div></div>'
            '<div class="voice-groups">'+''.join(sections)+'</div></section>')
