"""Generate HWMID signature banners, including all drawn assets.
Requires Python 3, Inkscape 1.4, and Inter / Noto Sans Arabic / Noto Naskh Arabic fonts.
Outputs SVG source and static PNG previews in signature-build/ for review.
Only the SVGs are published in assets/; this script does not overwrite them.
"""
from pathlib import Path
from math import sin,cos,pi
from xml.sax.saxutils import escape
import random, subprocess, re
OUT=Path('signature-build'); OUT.mkdir(exist_ok=True)
W,H=1200,440
rng=random.Random(2026)

def star(n,r1,r2,phase=-pi/2):
    return " ".join(f"{cos(phase+i*pi/n)*(r1 if i%2==0 else r2):.2f},{sin(phase+i*pi/n)*(r1 if i%2==0 else r2):.2f}" for i in range(n*2))

def floral_art():
    b='<g>'
    for i in range(8):
        b+=f'<g transform="rotate({i*45})"><path d="M0 -5C-6 -12 -6 -24 0 -30C6 -24 6 -12 0 -5Z" fill="#9c5449" stroke="#d3ac78" stroke-width=".7"/><path d="M0 -7Q-14 -14 -18 -24Q-8 -27 0 -15Q8 -27 18 -24Q14 -14 0 -7" fill="#235c58" stroke="#b8a369" stroke-width=".65"/></g>'
    return b+'<circle r="7" fill="#c9a574"/><circle r="3" fill="#702e36"/></g>'

def floral():
    return '<use href="#rosette" xlink:href="#rosette"/>'

def petalring(n,r):
    return ''.join(f'<g transform="rotate({i*360/n})"><path d="M0 {-r+7} Q-18 {-r-7} 0 {-r-19} Q18 {-r-7} 0 {-r+7}Z" fill="#a15b50" stroke="#d0b07b" stroke-width="1"/><path d="M0 {-r+4}V{-r-12}" stroke="#dfbd88" stroke-width=".8"/></g>' for i in range(n))

def text(x,y,s,size,fill,weight=400,anchor='start',font='Inter',extra=''):
    return f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" {extra}>{escape(s)}</text>'

defs='''<defs>
<linearGradient id="bg" x2="1" y2="1"><stop stop-color="#090c12"/><stop offset=".55" stop-color="#111921"/><stop offset="1" stop-color="#101719"/></linearGradient>
<radialGradient id="ambient"><stop stop-color="#126c8e" stop-opacity=".36"/><stop offset=".56" stop-color="#12445e" stop-opacity=".16"/><stop offset="1" stop-color="#0a1119" stop-opacity="0"/></radialGradient>
<radialGradient id="warm"><stop stop-color="#c19d66" stop-opacity=".18"/><stop offset="1" stop-color="#c19d66" stop-opacity="0"/></radialGradient>
<linearGradient id="rule"><stop stop-color="#d9f116" stop-opacity="0"/><stop offset=".24" stop-color="#d9f116"/><stop offset="1" stop-color="#1b3038" stop-opacity=".1"/></linearGradient>
<linearGradient id="rugBase" x2="0" y2="1"><stop stop-color="#6c2935"/><stop offset=".5" stop-color="#481e2d"/><stop offset="1" stop-color="#261725"/></linearGradient>
<radialGradient id="rugMed"><stop stop-color="#173e4c"/><stop offset=".8" stop-color="#123140"/><stop offset="1" stop-color="#0a2735"/></radialGradient>
<linearGradient id="paperL" x2="1" y2=".08"><stop stop-color="#ac9168"/><stop offset=".12" stop-color="#e4d0ab"/><stop offset=".48" stop-color="#f0dfb8"/><stop offset=".86" stop-color="#cfb98e"/><stop offset="1" stop-color="#786347"/></linearGradient>
<linearGradient id="paperR" x2="1" y2=".08"><stop stop-color="#796346"/><stop offset=".12" stop-color="#d1b78b"/><stop offset=".55" stop-color="#f2dfb7"/><stop offset=".88" stop-color="#d5bc90"/><stop offset="1" stop-color="#aa8c60"/></linearGradient>
<linearGradient id="edges" x2="0" y2="1"><stop stop-color="#e0cb9c"/><stop offset=".5" stop-color="#b39769"/><stop offset="1" stop-color="#705134"/></linearGradient>
<linearGradient id="leather" x2="1" y2="1"><stop stop-color="#80503d"/><stop offset=".35" stop-color="#402b28"/><stop offset="1" stop-color="#241b1c"/></linearGradient>
<linearGradient id="wing" x1=".05" y1=".1" x2=".88" y2=".9"><stop stop-color="#c3f8ff"/><stop offset=".18" stop-color="#62d8ff"/><stop offset=".4" stop-color="#1d95d3"/><stop offset=".72" stop-color="#2346ad"/><stop offset="1" stop-color="#0c1b49"/></linearGradient>
<radialGradient id="wingGlow" cx=".34" cy=".23" r=".8"><stop stop-color="#b7fffa" stop-opacity=".64"/><stop offset=".55" stop-color="#22b8f0" stop-opacity=".1"/><stop offset="1" stop-color="#0d225b" stop-opacity=".5"/></radialGradient>
<linearGradient id="ribbon" x2="1" y2=".2"><stop stop-color="#42212c"/><stop offset=".45" stop-color="#af5866"/><stop offset=".7" stop-color="#7d3445"/><stop offset="1" stop-color="#391f2b"/></linearGradient>
<filter id="shadow" x="-55%" y="-80%" width="210%" height="260%"><feGaussianBlur stdDeviation="9"/></filter>
<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".42" numOctaves="3" seed="33" stitchTiles="stitch"/><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncA type="linear" slope=".22"/></feComponentTransfer></filter>
<pattern id="thread" width="5" height="5" patternUnits="userSpaceOnUse"><path d="M0 0V5 M0 0H5" stroke="#d6bf92" stroke-opacity=".11" stroke-width=".6"/></pattern>
<pattern id="paperFiber" width="13" height="11" patternUnits="userSpaceOnUse"><path d="M1 3l3 -.7M8 8l2 .4M3 10l1 -.5" stroke="#785739" stroke-opacity=".15" stroke-width=".5"/><circle cx="9" cy="2" r=".6" fill="#ac8757" opacity=".2"/></pattern>
</defs>'''
defs=defs.replace('</defs>', '<g id="rosette">'+floral_art()+'</g></defs>')
# Woven carpet: flat artwork transformed into foreshortened floor plane.
rug='<g transform="translate(275 300) matrix(.99 .09 -.31 .55 0 0)"><ellipse cy="12" rx="277" ry="172" fill="#000" opacity=".5" filter="url(#shadow)"/>'
for xx in [-224,224]:
    for i in range(25):
        y=-108+i*9
        d=-1 if xx<0 else 1
        rug+=f'<path d="M{xx} {y}q{d*10} {rng.uniform(-3,3):.1f} {d*20+rng.uniform(-3,3):.1f} {rng.uniform(-4,4):.1f}" fill="none" stroke="#cfb990" stroke-width="1.3" opacity=".72"/>'
rug+='<rect x="-224" y="-114" width="448" height="228" rx="4" fill="url(#rugBase)" stroke="#d7b788" stroke-width="2"/>'
for offs,col,sw in [(5,'#211b29',4),(12,'#c69b68',1.5),(19,'#1c4c51',9),(27,'#c7a576',1.5),(33,'#3d2431',4)]:
    rug+=f'<rect x="{-224+offs}" y="{-114+offs}" width="{448-2*offs}" height="{228-2*offs}" rx="2" fill="none" stroke="{col}" stroke-width="{sw}"/>'
for i in range(17):
    x=-192+i*24
    for y in [-94,94]:
        rug+=f'<g transform="translate({x} {y}) scale(.28)">{floral()}</g>'
for i in range(6):
    y=-62+i*24
    for x in [-204,204]:
        rug+=f'<g transform="translate({x} {y}) scale(.27)">{floral()}</g>'
for x in [-155,-108,108,155]:
    for y in [-46,46]:
        rug+=f'<g transform="translate({x} {y}) scale(.48)">{floral()}</g>'
for x in [-166,-124,-82,115,160]:
    for y in [-54,54]:
        rug+=f'<g transform="translate({x} {y}) rotate({180 if y<0 else 0})"><path d="M-17 12Q-10 -14 0 0Q10 -14 17 12M0 0V14" fill="none" stroke="#c09b6b" stroke-width=".75"/><path d="M-11 7Q-18 -7 -6 -8Q1 -4 -11 7M11 7Q18 -7 6 -8Q-1 -4 11 7" fill="#276467" stroke="#bea46c" stroke-width=".65"/><circle cx="0" cy="14" r="2" fill="#c6a775"/></g>'
rug+='<g transform="translate(64 16) scale(1.12 .79)"><polygon points="'+star(8,92,66)+'" fill="#b08c5b" stroke="#e1c08a" stroke-width="2"/><polygon points="'+star(8,86,61)+'" fill="url(#rugMed)" stroke="#5c3238" stroke-width="3"/>'
rug+=petalring(8,44)+'<polygon points="'+star(8,37,24)+'" fill="#713444" stroke="#d7b781" stroke-width="2"/><g transform="scale(.68)">'+floral()+'</g></g>'
rug+='<rect x="-224" y="-114" width="448" height="228" rx="4" fill="url(#thread)"/></g>'
# Book: covers, individual layered edges, folio curves, illumination and silk bookmark.
L='M0 -43C-53 -66 -116 -77 -184 -55L-165 79C-100 65 -50 77 0 100Z'
R='M0 -43C53 -66 116 -77 184 -55L165 79C100 65 50 77 0 100Z'
book='<g transform="translate(259 207) rotate(-8) scale(.83)"><ellipse cx="3" cy="97" rx="204" ry="27" fill="#000" filter="url(#shadow)" opacity=".74"/>'
book+='<path d="M0 -43Q-90 -98 -193 -59L-176 106Q-89 83 0 127Q89 83 176 106L193 -59Q90 -98 0 -43Z" fill="url(#leather)" stroke="#b38d5a" stroke-width="2.4"/><path d="M-182 -47L-166 97Q-86 79 -5 117M182 -47L166 97Q86 79 5 117" fill="none" stroke="#e1ae6d" stroke-opacity=".52" stroke-width="1.5"/>'
book+='<path d="M-184 -54L-165 95C-104 80 -52 93 0 117C52 93 104 80 165 95L184 -54L0 -38Z" fill="url(#edges)" stroke="#755635" stroke-width="1.2"/>'
for i in range(1,13):
    yy=80+i*1.35
    book+=f'<path d="M-165 {yy:.2f}C-100 {yy-14:.2f} -50 {yy-2:.2f} 0 {yy+21:.2f}C50 {yy-2:.2f} 100 {yy-14:.2f} 165 {yy:.2f}" fill="none" stroke="#604831" stroke-opacity="{.18+(i%4)*.08}" stroke-width=".65"/>'
book+='<path d="M-3 97Q8 109 19 132L33 154L23 146L17 156Q9 135 -7 113Z" fill="url(#ribbon)" stroke="#c48688" stroke-opacity=".45"/>'
book+=f'<path d="{L}" fill="url(#paperL)" stroke="#b0956c"/><path d="{R}" fill="url(#paperR)" stroke="#b0956c"/>'
book+='<path d="M0 -43C-4 -10 -5 53 0 100" stroke="#6e5137" stroke-opacity=".75" stroke-width="1.8" fill="none"/>'
for s in [-1,1]:
    book+=f'<g transform="scale({s} 1)"><path d="M12 -34C58 -51 117 -67 171 -47L154 66C95 56 50 70 12 85Z" fill="none" stroke="#967c50" stroke-width=".9"/><path d="M17 -29C63 -44 118 -57 166 -42L150 61C90 52 54 65 17 78Z" fill="none" stroke="#aa9265" stroke-width=".6"/>'
    for x,y in [(24,-23),(153,-38),(24,68),(145,56)]:
        book+=f'<g transform="translate({x} {y}) scale(.14)">{floral()}</g>'
    book+='</g>'
book+='<path d="M6 -43Q45 -60 80 -62Q46 -52 10 -35Z" fill="#fff5d4" opacity=".22"/><path d="M-172 -50Q-96 -67 -10 -42" fill="none" stroke="#fff0cb" stroke-opacity=".45" stroke-width="1.1"/>'
book+=f'<path d="{L}" fill="url(#paperFiber)"/><path d="{R}" fill="url(#paperFiber)"/>'
# Genuine public-domain Hafez couplets, typeset as shaped glyph outlines for
# consistent presentation in SVG images on GitHub.
import xml.etree.ElementTree as ET
ET.register_namespace('', 'http://www.w3.org/2000/svg')
def outline_text(tags, name):
    src=OUT/(name+'.svg'); dst=OUT/(name+'-out.svg')
    src.write_text('<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="440" viewBox="0 0 1200 440">'+tags+'</svg>',encoding='utf8')
    subprocess.run(['inkscape',str(src),'--export-text-to-path','--export-plain-svg',f'--export-filename={dst}'],check=True,capture_output=True)
    root=ET.parse(dst).getroot()
    shapes=''.join(ET.tostring(node,encoding='unicode') for node in root if node.tag.endswith(('g','path')))
    shapes=re.sub(r'\s+id="[^"]+"','',shapes)
    return re.sub(r'-?\d+\.\d{4,}', lambda m: f'{float(m.group()):.3f}'.rstrip('0').rstrip('.'), shapes)
# Position line groups in the foreshortened local page plane.
p=''
for cx,rot,lines in [
    (91,-5,['دیوان حافظ','دوش دیدم که ملائک در میخانه زدند','گل آدم بسرشتند و به پیمانه زدند','ساکنان حرم ستر و عفاف ملکوت','با من راه‌نشین باده مستانه زدند']),
    (-91,5,['غزلیات','آسمان بار امانت نتوانست کشید','قرعه فال به نام من دیوانه زدند','جنگ هفتاد و دو ملت همه را عذر بنه','چون ندیدند حقیقت ره افسانه زدند'])
]:
    for j,line in enumerate(lines):
        y=-12 if j==0 else 7+(j-1)*12
        p+=text(cx,y,line,10.5 if j==0 else 7.6,'#78513a' if j==0 else '#493b30',700 if j==0 else 400,'middle','Noto Naskh Arabic',f'transform="rotate({rot} {cx} {y})"')
book+=outline_text(p,'manuscript')+'</g>'
# Butterfly: separate upper/lower lobes with rim, cells, scales and antennae.
wing='<path d="M0 4C-18 -46 -56 -80 -89 -74C-107 -70 -108 -44 -93 -20C-77 5 -36 13 0 4Z" fill="#09142f" stroke="#3c76bc" stroke-width="1.1"/><path d="M-4 2C-25 -43 -58 -70 -87 -68C-99 -65 -98 -43 -84 -22C-65 -1 -34 10 -4 2Z" fill="url(#wing)"/><path d="M-3 5C-33 -1 -83 4 -91 29C-98 53 -74 67 -53 54C-29 42 -10 20 -3 5Z" fill="#0b1532" stroke="#466fa1"/><path d="M-6 8C-34 4 -75 11 -83 31C-88 47 -72 58 -54 48C-28 35 -12 20 -6 8Z" fill="url(#wing)"/><path d="M-4 2C-25 -43 -58 -70 -87 -68C-99 -65 -98 -43 -84 -22C-65 -1 -34 10 -4 2Z M-6 8C-34 4 -75 11 -83 31C-88 47 -72 58 -54 48C-28 35 -12 20 -6 8Z" fill="url(#wingGlow)"/>'
for d in ["M-2 3Q-42 -40 -90 -66","M-5 4Q-48 -10 -95 -43","M-5 4Q-46 9 -87 -21","M-33 -23Q-55 -51 -64 -65","M-49 -13Q-65 -26 -84 -28","M-9 8Q-45 18 -80 29","M-7 9Q-31 36 -65 52","M-31 22Q-61 25 -76 43"]:
    wing+=f'<path d="{d}" stroke="#102347" stroke-width="1.35" stroke-opacity=".84" fill="none"/>'
for i in range(11):
    x=-88+i*6.7;y=-64+i*1.6+sin(i*.6)*-3
    if i<5: wing+=f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="1.9" ry="1.3" fill="#c1f1f5" opacity=".8"/>'
for i in range(10):
    x=-92+cos(i*.25)*-1;y=-50+i*5
    wing+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{1.2+(i%2)*.6}" fill="#d6f8ff" opacity=".7"/>'
for i in range(45):
    x=rng.uniform(-80,-15); y=rng.uniform(-32,-8)
    wing+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r=".55" fill="#d8f7ff" opacity=".19"/>'
wing+='<path d="M-78 -61Q-42 -52 -14 -15" fill="none" stroke="#cffbff" stroke-opacity=".5" stroke-width="1.2"/>'
butter='<g transform="translate(377 98) rotate(-15) scale(.78)"><g class="float"><ellipse cx="7" cy="5" rx="75" ry="50" fill="#159bd9" opacity=".12" filter="url(#shadow)"/>'
butter+='<g class="leftWing">'+wing+'</g><g transform="scale(-.94 1)"><g class="rightWing">'+wing+'</g></g>'
butter+='<ellipse cy="10" rx="3.7" ry="18" fill="#111a2b" stroke="#6c99a4" stroke-width=".7"/><ellipse cy="-6" rx="5" ry="8" fill="#202b39" stroke="#9caabe" stroke-width=".8"/><circle cy="-15" r="4" fill="#111c2e"/><path d="M-2 -16Q-11 -29 -18 -32M2 -16Q11 -29 18 -32" fill="none" stroke="#9ec6cf" stroke-width="1.25" stroke-linecap="round"/><circle cx="-18" cy="-32" r="1.5" fill="#b6e5f4"/><circle cx="18" cy="-32" r="1.5" fill="#b6e5f4"/></g></g>'
# CSS animation supports reduced-motion; static geometry is complete.
style='''<style>
.float{animation:float 8s ease-in-out infinite}
.leftWing{animation:flap 4.2s ease-in-out infinite;transform-origin:0px 0px}
.rightWing{animation:flap 4.2s ease-in-out infinite;transform-origin:0px 0px}
.dust{animation:dust 7s ease-in-out infinite}
@keyframes float{0%,100%{transform:translate(0,0) rotate(0)}50%{transform:translate(-7px,-14px) rotate(4deg)}}
@keyframes flap{0%,100%{transform:scaleX(1)}35%{transform:scaleX(.62)}62%{transform:scaleX(.96)}}
@keyframes dust{0%,100%{opacity:.22}50%{opacity:.75}}
@media(prefers-reduced-motion:reduce){.float,.leftWing,.rightWing,.dust{animation:none}}
</style>'''
scene='<ellipse cx="275" cy="196" rx="262" ry="204" fill="url(#ambient)"/><ellipse cx="253" cy="261" rx="228" ry="127" fill="url(#warm)"/>'
# Delicate Persian architectural arch behind book, depth separated from carpet.
scene+='<path d="M79 275V156Q79 63 274 23Q469 63 469 156V275" fill="none" stroke="#46737a" opacity=".3" stroke-width="1.3"/><path d="M91 271V158Q91 73 274 34Q457 73 457 158V271" fill="none" stroke="#b3a575" stroke-opacity=".16"/>'
for i in range(25):
    x=rng.uniform(63,495); y=rng.uniform(39,255)
    scene+=f'<circle class="dust" style="animation-delay:-{i%7}s" cx="{x:.1f}" cy="{y:.1f}" r="{rng.uniform(.65,1.65):.2f}" fill="{["#d5e7db","#6bc7f2","#d4bf85"][i%3]}" opacity=".3"/>'
scene+=rug+book+butter
for fa in (False,True):
    x=1141 if fa else 58; a='end' if fa else 'start'; f='Noto Sans Arabic' if fa else 'Inter'
    offset=25 if fa else 626
    title='حمیدرضا قیصری' if fa else 'Hamidreza Qeisary'
    b=f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="title desc"><title id="title">{title}</title><desc id="desc">An original illustration of a Persian divan resting on a woven carpet, with a hovering blue butterfly.</desc>{defs}{style}<rect x=".5" y=".5" width="1199" height="439" rx="18" fill="url(#bg)" stroke="#344149"/><g transform="translate({offset} 17)">{scene}</g>'
    b+=f'<path d="M{x} 66h{(-38 if fa else 38)}" stroke="#d9f116" stroke-width="3" stroke-linecap="round"/>'
    # Using shaped text contours for Persian consistently across devices.
    if fa:
        b+=text(x,106,'HWMID  /  مهندسی نرم‌افزار',18,'#d9f116',700,a,f)
        b+=text(x,188,title,49,'#f3f5f4',700,a,f)
        b+=text(x,238,'بنیان‌گذار فنی و مهندس نرم‌افزار',24,'#d8e1e7',400,a,f)
        b+=text(x,302,'دقت در مهندسی، اصالت در طراحی',23,'#d9f116',700,a,f)
        b+=text(x,371,'توسعه نرم‌افزار  •  معماری  •  محصولات دیجیتال',17,'#a1b0be',400,a,f)
    else:
        b+=text(x,106,'HWMID / SOFTWARE ENGINEERING',17,'#d9f116',700,a)
        b+=text(x,183,title,49,'#f3f5f4',700,a)
        b+=text(x,231,'Technical Founder & Software Engineer',23,'#d8e1e7',400,a)
        b+=text(x,297,'Precision in code. Heritage in design.',23,'#d9f116',700,a)
        b+=text(x,367,'Architecture  •  Development  •  Digital products',16,'#a1b0be',400,a)
    b+=f'<path d="M{(640 if fa else 58)} 325H{(1141 if fa else 559)}" stroke="#35434b" stroke-width="1"/>'
    b+='</svg>'
    path=OUT/('identity-fa.svg' if fa else 'identity.svg')
    path.write_text(b,encoding='utf8')
    # Convert title typography only to shapes, leaving motion and other SVG source unchanged.
    text_tags=re.findall(r'<text\b[^>]*>.*?</text>',b,flags=re.S)
    overlay=f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}">' + ''.join(text_tags) + '</svg>'
    if fa:
        # Inkscape shapes Arabic RTL text through its font layout engine.
        src=OUT/'type-fa.svg'; dst=OUT/'type-fa-out.svg'
        src.write_text(overlay,encoding='utf8')
        subprocess.run(['inkscape',str(src),'--export-text-to-path','--export-plain-svg',f'--export-filename={dst}'],check=True,capture_output=True)
        out=dst.read_text()
        import xml.etree.ElementTree as ET
        xml=ET.fromstring(out)
        ET.register_namespace('', 'http://www.w3.org/2000/svg')
        shapes=''.join(ET.tostring(node,encoding='unicode') for node in xml if node.tag.endswith(('g','path')))
        if shapes:
            shapes=re.sub(r'\s+id="[^"]+"','',shapes)
            shapes=re.sub(r'-?\d+\.\d{4,}', lambda m: f'{float(m.group()):.3f}'.rstrip('0').rstrip('.'), shapes)
            for tag in text_tags: b=b.replace(tag,'')
            b=b.replace('</svg>',shapes+'</svg>')
            path.write_text(b,encoding='utf8')
    subprocess.run(['inkscape',str(path),f'--export-filename={path.with_suffix(".png")}','--export-width=1200'],check=True,capture_output=True)
    print(path, path.stat().st_size)
