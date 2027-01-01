import math,random
random.seed(7)
O='#3b1d0e'
def lock(x,y,l,w,a,f):
    # tapered hair lock hanging from x,y
    return f'<path transform="translate({x} {y}) rotate({a})" d="M{-w} 0 C{-w*1.15} {l*.5} {-w*.5} {l*.8} {w*.15} {l} C{w*.7} {l*.75} {w*1.15} {l*.45} {w} 0Z" fill="{f}" stroke="{O}" stroke-width="5" stroke-linejoin="round"/>'
def star(cx,cy,r,f):
    p=' '.join(f'{cx+(r if i%2==0 else r*.45)*math.sin(i*math.pi/5):.1f},{cy-(r if i%2==0 else r*.45)*math.cos(i*math.pi/5):.1f}' for i in range(10))
    return f'<polygon points="{p}" fill="{f}" stroke-linejoin="round"/>'
def card(a,c):
    return f'''<g transform="rotate({a}) translate(0 -118)"><rect x="-50" y="-70" width="100" height="140" rx="10" fill="#fffaf0" stroke="{O}" stroke-width="6"/><rect x="-38" y="-58" width="76" height="116" rx="6" fill="{c}"/><path d="M-22 20 V-8 L0 -28 L22 -8 V20Z" fill="#fffaf0"/><path d="M-9 20 V2 H9 V20Z M-9 2 L9 20 M9 2 L-9 20" fill="{c}" stroke="#fffaf0" stroke-width="3"/>{star(0,40,9,'#ffd24a')}{star(0,-43,9,'#ffd24a')}</g>'''
def mascot(cards=True):
    s='<g stroke-linecap="round">'
    # body
    s+=f'<path d="M-150 330 C-165 200 -110 130 0 130 C110 130 165 200 150 330Z" fill="#c8652b" stroke="{O}" stroke-width="8"/>'
    s+=f'<path d="M-62 330 C-70 245 -40 215 0 215 C40 215 70 245 62 330Z" fill="#f3c48f"/>'
    # horns
    for d in(-1,1):
        s+=f'<g transform="scale({d} 1)"><path d="M88 -88 C150 -84 196 -106 204 -176 C232 -112 190 -38 96 -44Z" fill="#f6e6c4" stroke="{O}" stroke-width="8" stroke-linejoin="round"/><path d="M204 -176 C219 -142 210 -112 193 -92 C196 -120 203 -145 204 -176Z" fill="#b98d5a"/>'
        s+=f'<path d="M104 -34 C150 -62 212 -46 226 -10 C196 26 140 24 104 8Z" fill="#c8652b" stroke="{O}" stroke-width="8" stroke-linejoin="round"/><path d="M130 -22 C160 -34 190 -26 202 -10 C180 6 150 6 130 -2Z" fill="#f2a58c"/></g>'
    # head
    s+=f'<path d="M-122 -30 C-122 -125 -70 -150 0 -150 C70 -150 122 -125 122 -30 C122 50 98 130 0 130 C-98 130 -122 50 -122 -30Z" fill="#de7c38" stroke="{O}" stroke-width="8"/>'
    # muzzle
    s+=f'<path d="M-88 66 C-88 22 -48 14 0 14 C48 14 88 22 88 66 C88 116 46 138 0 138 C-46 138 -88 116 -88 66Z" fill="#f8d9ae" stroke="{O}" stroke-width="7"/>'
    s+='<ellipse cx="-34" cy="50" rx="11" ry="15" fill="#8a4a33"/><ellipse cx="34" cy="50" rx="11" ry="15" fill="#8a4a33"/>'
    s+=f'<path d="M-40 84 Q0 122 40 84" fill="none" stroke="{O}" stroke-width="8"/><path d="M-22 97 Q0 130 22 97 Q0 110 -22 97Z" fill="#e8705f"/>'
    for d in(-1,1):
        s+=f'<ellipse cx="{d*56}" cy="-16" rx="25" ry="30" fill="#2a1510"/><circle cx="{d*56+8}" cy="-27" r="9" fill="#fff"/><circle cx="{d*56-9}" cy="-4" r="5" fill="#fff" opacity=".8"/><ellipse cx="{d*96}" cy="26" rx="16" ry="10" fill="#f2937a" opacity=".75"/>'
    # hair
    H=[(-96,-128,92,24,24,'#c8652b'),(96,-128,92,24,-24,'#c8652b'),(-66,-146,98,25,13,'#e98b45'),(66,-146,98,25,-13,'#e98b45'),(-34,-154,104,25,7,'#f29b54'),(34,-154,104,25,-7,'#f29b54'),(0,-160,122,27,0,'#f7ad68')]
    s+=f'<path d="M-122 -110 C-112 -172 -60 -196 -30 -184 C-34 -212 -4 -226 6 -200 C22 -226 52 -210 40 -186 C78 -190 112 -166 122 -110 C70 -96 -70 -96 -122 -110Z" fill="#f29b54" stroke="{O}" stroke-width="8" stroke-linejoin="round"/>'
    for h in H:
        x,y,l,w,an,f=h
        s+=lock(x,y-6,l+6,w+3,an,f)
    s+='<path d="M-112 -118 C-104 -164 -60 -186 -24 -178 C0 -192 20 -190 36 -178 C76 -182 104 -160 112 -118 C90 -134 70 -126 62 -140 C48 -128 36 -142 26 -134 C14 -126 -10 -126 -26 -136 C-40 -142 -50 -128 -62 -140 C-72 -126 -92 -134 -112 -118Z" fill="#f29b54"/>'
    for p in("M-70 -150 Q-50 -172 -20 -168","M10 -172 Q50 -176 78 -146","M-10 -150 Q6 -166 30 -152"):s+=f'<path d="{p}" fill="none" stroke="#c8652b" stroke-width="5"/>'
    # bandana
    s+=f'<path d="M-112 142 C-60 176 60 176 112 142 L122 172 C80 196 40 206 26 210 L0 262 L-26 210 C-40 206 -80 196 -122 172Z" fill="#c62f2b" stroke="{O}" stroke-width="8" stroke-linejoin="round"/>'
    for x,y in[(-84,172),(-46,188),(0,196),(46,188),(84,172),(0,228)]:s+=f'<circle cx="{x}" cy="{y}" r="6" fill="#fff"/>'
    if cards:
        s+='<g transform="translate(150 268) scale(.86)">'+card(-28,'#24507a')+card(0,'#2f7d4f')+card(28,'#c62f2b')+f'<path d="M-46 -42 C-46 -74 46 -74 46 -42 L40 26 L-40 26Z" fill="#5a3322" stroke="{O}" stroke-width="8" stroke-linejoin="round"/><path d="M0 -62 V-28" stroke="{O}" stroke-width="6"/></g>'
        s+=f'<path d="M108 330 C104 270 118 232 128 262" fill="none"/>'
    return s+'</g>'
def barn(x,y,k):
    return f'<g transform="translate({x} {y}) scale({k})"><path d="M-90 0 V-80 L-58 -128 L0 -156 L58 -128 L90 -80 V0Z" fill="#b5322c" stroke="{O}" stroke-width="6" stroke-linejoin="round"/><path d="M-102 -74 L-64 -134 L0 -166 L64 -134 L102 -74" fill="none" stroke="#fff4dc" stroke-width="10" stroke-linejoin="round"/><path d="M-34 0 V-62 H34 V0Z M-34 0 L34 -62 M-34 -62 L34 0" fill="#8d241f" stroke="#fff4dc" stroke-width="6"/><rect x="-16" y="-116" width="32" height="26" fill="#3b1d0e" stroke="#fff4dc" stroke-width="5"/></g>'
F="font-family:'Lilita One','Luckiest Guy',sans-serif"
def rays(cx,cy,n,r):
    return ''.join(f'<path d="M{cx} {cy} L{cx+r*math.cos(a):.0f} {cy+r*math.sin(a):.0f} L{cx+r*math.cos(a+math.pi/n):.0f} {cy+r*math.sin(a+math.pi/n):.0f}Z" fill="#fff" opacity=".16"/>' for a in[2*math.pi*i/n for i in range(n)])
prof=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000"><rect width="1000" height="1000" fill="#ffc94d"/>{rays(500,480,14,900)}<path d="M0 800 Q500 690 1000 800 V1000 H0Z" fill="#6fae4a"/><g transform="translate(500 540) scale(1.62)">{mascot(False)}</g></svg>'
ban=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 2560 580"><defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5bb6e6"/><stop offset=".75" stop-color="#ffe2a0"/></linearGradient></defs><rect width="2560" height="580" fill="url(#g)"/>{rays(1280,420,26,1700)}
<path d="M0 430 Q640 330 1280 430 T2560 410 V580 H0Z" fill="#8cc25b"/>{barn(330,424,1.35)}{barn(2330,420,1.0)}<path d="M0 500 Q700 420 1400 500 T2560 480 V580 H0Z" fill="#5f9c40"/>
{''.join(f'<path d="M{x} 470 h16 v86 h-16Z" fill="#fff4dc" stroke="{O}" stroke-width="4"/>' for x in list(range(20,560,76))+list(range(2210,2560,76)))}<path d="M0 490 H540 v14 H0Z M0 524 H540 v14 H0Z M2190 490 H2560 v14 H2190Z M2190 524 H2560 v14 H2190Z" fill="#fff4dc" stroke="{O}" stroke-width="4"/>
<g transform="translate(760 300) scale(1.1)">{mascot()}</g>
<g style="{F}" text-anchor="middle" stroke-linejoin="round" paint-order="stroke"><text x="1610" y="270" font-size="190" fill="#fffaf0" stroke="{O}" stroke-width="30" paint-order="stroke">Cards by</text><text x="1610" y="440" font-size="210" fill="#ffc43a" stroke="{O}" stroke-width="32" paint-order="stroke">Matthew</text><text x="1610" y="525" font-size="48" fill="#fffaf0" stroke="{O}" stroke-width="14" paint-order="stroke">Fresh from the barnyard · Saint Clair, Michigan</text></g></svg>'''
open('profile.svg','w').write(prof);open('banner.svg','w').write(ban)
