"""Small, hand-drawn market illustrations with adjacent localized text."""
from html import escape

# Paths share a 120 by 112 coordinate system and a dark ink outline.
def path(d, color='none', width=2.8):
    return f'<path d="{d}" fill="{color}" stroke-width="{width}"/>'

green='#459768'
leaf='#A6CF64'
gold='#FFC657'
paper='#FFF8EB'
red='#FA6542'
blue='#94C6E2'
ink='#253348'
brown='#C47740'
cream='#F8DD9C'

def carton(color, mark):
    return (path('M32 32 45 14H81L92 33V99H32Z',paper)
            +path('M45 14V8H81V14ZM32 32H70L81 14H45Z',color)
            +path('M70 32 81 14 92 33V99H70Z',color)
            +path('M32 48H70V87H32Z',color)
            +path(mark,paper,2.1)+path('M78 43V69M42 93H59', 'none',2))

def jar(lid, filling):
    return (path('M38 25H82V34Q94 40 92 53V87Q92 100 78 100H42Q28 100 28 87V53Q26 40 38 34Z',paper)
            +path('M30 51H90V87Q90 98 77 98H43Q30 98 30 87Z',filling,1.8)
            +path('M30 56Q58 61 90 56V86Q60 91 30 86Z',cream,1.8)
            +path('M34 14Q60 10 86 14V27Q60 31 34 27Z',lid)
            +path('M42 19V23M51 18V23M60 18V23M69 18V23M78 18V23M39 42H54','none',2)
            +path('M58 78C43 73 47 65 47 65Q59 64 59 76Q64 62 74 65Q73 75 58 78Z',green,1.8))

def bag(color, mark):
    return (path('M31 11Q60 15 89 11L85 26Q102 60 91 88L95 101Q61 96 25 101L29 88Q18 59 35 26Z',color)
            +path('M36 20H83M35 91H85M31 77Q27 68 32 53','none',2)
            +path('M36 44Q60 36 84 44V76Q61 84 36 76Z',paper,2)
            +path(mark,cream,2))

ART = {
    'apple':path('M58 35C33 16 12 41 19 65Q30 104 47 99Q59 94 72 98C93 107 111 50 96 35Q82 21 58 35Z',leaf)
            +path('M57 39Q63 21 55 10M51 38Q59 43 68 36','none',3.7)
            +path('M60 26Q69 5 92 11Q85 28 60 26Z',green)
            +path('M34 46Q28 53 30 62','none',4)+path('M81 77 78 82M87 70 85 73','none',2),
    'tomato':path('M58 28C98 14 111 57 97 78Q87 98 58 98C13 101 3 54 25 34Q40 20 58 28Z',red)
            +path('M59 46 44 57 46 42 26 38 47 34 40 20 58 29 73 20 70 34 93 39 73 43 77 55Z',green)
            +path('M59 37Q55 20 65 10M32 57Q28 65 34 74','none',3.6)+path('M83 75 81 80M89 69 87 73','none',2),
    'bread':path('M19 88C7 76 16 56 34 39C51 22 80 8 96 22Q116 38 97 63Q84 81 52 94Q33 103 19 88Z',brown)
            +path('M18 80C5 51 70 2 94 21Q104 29 99 43Q90 69 50 86Q27 96 18 80Z',gold)
            +path('M37 40Q54 39 57 60Q50 47 33 46ZM55 26Q76 27 77 45Q67 33 49 30ZM23 58Q39 55 40 73Q34 63 20 64Z',paper,2)
            +path('M63 72 66 70M80 57 83 55M89 35 92 33','none',2.5),
    'milk':carton(blue,'M51 56C46 64 40 69 43 75Q51 84 59 75C63 70 55 62 51 56Z'),
    'carton':carton(gold,'M39 68A12 12 0 1 0 63 68A12 12 0 1 0 39 68M51 56V80M40 68H62'),
    'egg':path('M60 78C42 72 44 43 61 24C76 7 93 32 97 52C103 85 78 87 60 78Z',cream)
          +path('M40 35C25 36 11 68 18 84Q28 104 54 95Q77 86 62 56Q53 35 40 35Z',paper)
          +path('M28 66Q31 54 38 49M76 30 78 33M84 42 85 45M72 37 73 40','none',3),
    'lemon':path('M25 48C37 30 60 20 81 29Q89 31 95 28Q108 24 106 40Q101 44 101 51C96 82 66 98 40 90Q32 87 25 91Q10 93 15 79Q21 74 20 68Q19 57 25 48Z',gold)
            +path('M84 28Q64 32 51 10Q75 4 84 28Z',green)+path('M35 55Q41 43 58 40M74 73 72 75M83 65 81 67M62 80 60 81','none',3),
    'carrot':path('M21 101C23 82 37 47 55 30Q72 18 88 41Q93 51 80 65Q55 88 21 101Z','#FF9139')
             +path('M73 30Q65 15 77 7Q86 7 82 25Q96 3 103 12Q111 19 89 31Q109 23 110 34Q106 47 83 40Z',green)
             +path('M47 42 58 50M38 58 47 65M69 69 61 61M29 79 34 82','none',2.5),
    'onion':path('M55 24 52 10 63 17 69 8 68 25C78 43 104 46 99 73C95 101 31 109 21 74Q15 56 37 42Q50 35 55 24Z','#D798BD')
            +path('M53 37Q18 78 52 92M61 34Q58 55 62 93M69 37Q98 72 72 92M54 98 49 103M61 98V105M68 98 72 103','none',2.5),
    'pepper':path('M57 35C63 28 85 19 94 39Q102 55 92 85Q84 103 71 94Q58 106 46 93Q27 101 24 80C16 39 25 20 57 35Z',red)
             +path('M52 36Q54 19 42 13L51 7Q65 15 65 32L80 36 67 44 57 39 41 44 38 35Z',green)
             +path('M43 53Q38 74 46 93M74 51Q80 77 71 94M32 44 30 53'),
    'cucumber':path('M14 75Q64 5 90 18C109 22 111 41 96 55Q68 88 40 96Q12 103 14 75Z',green)
              +path('M24 74Q55 35 82 28M48 83Q78 63 94 40','none',2.4)
              +path('M40 70 42 68M74 41 76 39M57 62 59 60M79 51 81 49','none',4)
              +path('M75 89A18 18 0 1 0 111 89A18 18 0 1 0 75 89Z',leaf)
              +path('M93 79V84M84 94 89 91M101 94 97 91','none',2),
    'cheese':path('M16 58 75 18Q98 22 105 40V85L16 99Z',gold)
             +path('M16 58 75 18Q98 22 105 40Z','#FFE69B')
             +path('M35 77A6 6 0 1 0 47 77A6 6 0 1 0 35 77M61 64A8 8 0 1 0 77 64A8 8 0 1 0 61 64M84 74A5 5 0 1 0 94 74A5 5 0 1 0 84 74M68 35Q75 27 81 34Q77 39 68 35Z','#EA983D',2),
    'banana':path('M16 38Q29 68 57 60Q83 54 76 20L73 9 85 7 89 20Q110 53 89 81C68 111 19 95 12 44Z',gold)
             +path('M15 45Q29 85 69 68Q87 58 87 29M43 86Q73 96 93 58M76 19 89 16','none',2.6)
             +path('M12 45 8 37 16 33 21 42Z',brown),
    'tin':path('M28 24Q60 7 92 24V91Q60 106 28 91Z',blue)
          +path('M28 24Q57 38 92 24Q60 7 28 24Z',paper)
          +path('M28 35Q60 47 92 35V82Q60 94 28 82Z',red)
          +path('M39 59C38 44 65 41 76 53C92 76 48 85 39 59Z',paper,2)
          +path('M53 65C41 54 61 46 63 56Q61 63 53 65ZM67 71Q56 69 68 59Q80 60 67 71Z',brown,1.8),
    'jar':jar(green,'#D89241'),
    'coffee':jar(brown,'#754539')+path('M47 74C43 64 63 53 71 63C78 72 55 84 47 74Z',brown,2)
             +path('M49 76C53 67 66 71 69 61','none',2),
    'pesto':jar(green,leaf),
    'jam':jar(red,'#f99e4c')+path('M49 69Q52 60 61 64Q72 62 72 70C71 82 46 82 49 69Z','#f99e4c',2),
    'tortillas':''.join(path(f'M17 {y}a43 19 0 1 0 86 0a43 19 0 1 0 -86 0Z',color)
                         for y,color in [(72,gold),(65,cream),(58,gold),(51,cream),(44,paper)])
                +path('M36 45l3 -3M61 33l5 2M53 52l3 1M76 49l3 -2M83 39l2 1','none',3),
    'rice':bag(leaf,'M46 61Q42 50 53 50Q61 59 46 61ZM62 58Q59 47 75 49Q77 58 62 58ZM53 69Q57 58 68 67Q67 75 53 69Z'),
    'bag':bag('#EA9987','M47 72 70 48M57 61 46 57M62 57 61 48M59 62 72 62M54 67 65 70'),
    'pasta':path('M26 26 74 15 82 37 34 48ZM17 60 69 48 74 69 23 81ZM54 81 100 61 107 82 63 101Z',gold)
            +path('M74 15Q65 32 82 37Q94 32 74 15ZM67 48Q56 62 74 69Q83 59 67 48ZM100 61Q90 78 107 82Q118 73 100 61Z',brown,2)
            +path('M33 32 62 25M36 39 63 32M25 66 52 60M28 73 57 66M65 86 90 75M69 92 92 82','none',2.1),
    'phone':path('M39 7H81Q91 7 91 17V95Q91 105 81 105H39Q29 105 29 95V17Q29 7 39 7Z',ink)
            +path('M35 14H85V92H35Z',paper,1.8)
            +path('M39 22H81V40H39Z',leaf,1.6)
            +path('M41 52 45 56 51 48M56 52H77M41 68 45 72 51 64M56 68H73M42 82H49M57 82H76','none',2.7)
            +'<path d="M55 98H65" stroke="white"/>',
}
ART['tomato-tin'] = (ART['tin'] + path('M43 63C43 44 77 44 77 63C77 82 43 82 43 63Z',paper,1.6)
                     +path('M50 62Q51 55 60 57Q71 55 70 64C69 75 48 74 50 62Z',red,1.8)
                     +path('M52 55L59 56L61 51L62 56L68 55L61 61Z',green,1.6))

def art(name, tilt=0):
    return ('<svg class="market-art" aria-hidden="true" focusable="false" viewBox="0 0 120 112" '
            'stroke="#253348" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">'
            '<ellipse cx="60" cy="98" rx="38" ry="6" fill="#233642" fill-opacity=".12" stroke="none"/>'
            f'<g transform="rotate({tilt} 60 55)">{ART[name]}</g></svg>')

def market_figure(p, slip=False):
    key = p['slug'] + ('-note' if slip else '-basket')
    labels = p['slip' if slip else 'basket']
    if len(labels) != 4 or len(p['art']) != 3:
        raise ValueError(f'{key} needs a caption, three labels and three illustrations')
    cap = f'<figcaption id="{key}">{escape(labels[0])}</figcaption>'
    if slip:
        shares = p.get('shares')
        if shares and (len(shares) != 3 or min(shares) <= 0):
            raise ValueError(f'{key} needs three positive values for the chart')
        variant = 'chart' if shares else 'steps' if p.get('steps') else 'message' if p.get('message') else 'note'
        tag = 'ol' if variant == 'steps' else 'ul'
        rows = []
        for i, label in enumerate(labels[1:]):
            style = f' style="--share:{100 * shares[i] / sum(shares):.2f}%"' if shares else ''
            rows.append(f'<li{style}><span>{escape(label)}</span></li>')
        content = (f'<div class="shop-paper shop-{variant}"><{tag}>' + ''.join(rows) +
                   f'</{tag}></div><div class="shop-stamp" aria-hidden="true">'+art(p['art'][1],14)+'</div>')
    else:
        content = '<ul>'+''.join('<li>'+art(item,t)+'<span>'+escape(s)+'</span></li>'
                                 for item,s,t in zip(p['art'],labels[1:],[-9,6,-4]))+'</ul>'
    cls = 'shop-slip' if slip else 'shop-basket'
    return f'<figure class="market-figure {cls} palette-{p["palette"]}" aria-labelledby="{key}">{cap}{content}</figure>'
