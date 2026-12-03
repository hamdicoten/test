H = 1067
SKIN, SSH, LINE = "#fbe0cc", "#eab3a0", "#4a2228"
PA = dict(hair="#6e2438", hshade="#40101f", hhi="#c25a70", eye1="#3a1b5e", eye2="#9b6fd1", cloth="#2a9d8f", cloth2="#1d6f66")
PB = dict(hair="#1d2250", hshade="#0b0d2b", hhi="#6273c4", eye1="#0f4c5c", eye2="#3fd0e0", cloth="#e2557b", cloth2="#a8345a")
PC = dict(hair="#c9862f", hshade="#8a5418", hhi="#f2c06b", eye1="#1f5b2a", eye2="#4fcf6f", cloth="#f2c14e", cloth2="#c79a2c")
PM = dict(hair="#2a1a12", hshade="#140b06", hhi="#5a3a28", eye1="#3b2010", eye2="#a06a35", cloth="#ffffff", cloth2="#d9d9d9")


def eye(u, p, side, es=1.2, brow=2.4):
    c = f"{u}_ec{side}"
    shape = "M226 300 Q252 280 284 293 Q284 322 258 326 Q234 322 226 300Z"
    return f'''<g transform="translate(257 300) scale({es}) translate(-257 -300)">
  <g class="{u}_eo">
    <path d="{shape}" fill="#fff"/><clipPath id="{c}"><path d="{shape}"/></clipPath>
    <g clip-path="url(#{c})"><ellipse cx="259" cy="306" rx="15" ry="20" fill="url(#{u}_iris)"/>
      <ellipse cx="259" cy="309" rx="7" ry="10" fill="{p["eye1"]}"/>
      <path d="M226 290 Q252 276 290 292 L290 300 Q252 288 226 302Z" fill="#000" opacity=".25"/>
      <circle cx="252" cy="299" r="5" fill="#fff"/><circle cx="265" cy="316" r="2.5" fill="#fff"/></g>
    <path d="M222 302 Q232 286 252 282 Q272 280 287 291 L288 292 L286 297 Q270 286 252 288 Q234 291 225 304Z" fill="{LINE}"/>
    <path d="M224 302 L212 296 L226 296Z" fill="{LINE}"/>
    <path d="M236 323 Q258 330 280 318" stroke="{LINE}" stroke-width="1.6" fill="none" opacity=".7"/>
    <g class="{u}_bl" opacity="0"><path d="M220 290 Q252 272 292 286 L292 331 L220 331Z" fill="{SKIN}"/>
      <path d="M222 306 Q256 322 288 304" stroke="{LINE}" stroke-width="3.2" fill="none" stroke-linecap="round"/></g>
  </g>
  <g class="{u}_eh" opacity="0"><path d="M224 312 Q256 284 290 310" stroke="{LINE}" stroke-width="4.5" fill="none" stroke-linecap="round"/></g>
  <path d="M230 268 Q254 256 282 263" stroke="{LINE}" stroke-width="{brow}" fill="none" stroke-linecap="round"/>
  <g stroke="#ff7a9c" stroke-width="2" stroke-linecap="round" opacity=".75"><line x1="236" y1="345" x2="242" y2="337"/><line x1="245" y1="346" x2="251" y2="338"/><line x1="254" y1="347" x2="260" y2="339"/></g>
</g>'''


def defs(u, p):
    return f'''<defs><linearGradient id="{u}_iris" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{p["eye1"]}"/><stop offset=".55" stop-color="{p["eye2"]}"/><stop offset="1" stop-color="#fff" stop-opacity=".9"/></linearGradient>
<linearGradient id="{u}_hairg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{p["hair"]}"/><stop offset="1" stop-color="{p["hshade"]}"/></linearGradient></defs>'''


def mouth(u):
    return f'''<g class="{u}_ms"><path d="M286 382 Q300 387 314 380" stroke="{LINE}" stroke-width="2.2" fill="none" stroke-linecap="round"/></g>
<g class="{u}_mo" opacity="0"><path d="M287 379 Q300 376 313 379 Q308 398 300 398 Q292 398 287 379Z" fill="#8a2433"/><path d="M293 392 Q300 387 307 392 Q300 398 293 392Z" fill="#ff8a9a"/></g>'''


FACE = "M212 255 C212 340 240 392 300 432 C360 392 388 340 388 255 C388 170 212 170 212 255Z"


def face_parts(u, p, es=1.2, brow=2.4):
    return f'''<path d="{FACE}" fill="{SKIN}"/>
<path d="M300 432 C340 405 372 365 384 315 C370 380 340 410 300 432Z" fill="{SSH}"/>
<path d="M212 262 Q300 300 388 262 L388 285 Q300 312 212 285Z" fill="{SSH}" opacity=".55"/>
{eye(u,p,"L",es,brow)}<g transform="translate(600 0) scale(-1 1)">{eye(u,p,"R",es,brow)}</g>
<path d="M303 330 L297 352 L305 354" stroke="{LINE}" stroke-width="1.6" fill="none" stroke-linecap="round" opacity=".7"/>
{mouth(u)}'''


def girl(u, p):
    return f'''<g>{defs(u,p)}
<path d="M300 108 C175 108 145 210 148 330 C150 470 140 640 120 900 L480 900 C460 640 450 470 452 330 C455 210 425 108 300 108Z" fill="url(#{u}_hairg)"/>
<g stroke="{p["hshade"]}" stroke-width="3" fill="none" opacity=".7"><path d="M170 330 C168 500 160 650 150 900"/><path d="M432 330 C434 500 440 650 452 900"/></g>
<path d="M275 380 L275 485 Q300 500 325 485 L325 380Z" fill="{SKIN}"/>
<path d="M275 410 Q300 445 325 410 L325 440 Q300 465 275 440Z" fill="{SSH}"/>
<path d="M150 900 C155 620 205 545 275 520 L300 560 L325 520 C395 545 445 620 450 900Z" fill="{p["cloth"]}"/>
<path d="M275 520 L300 560 L325 520 L338 526 L300 590 L262 526Z" fill="#fff"/>
<path d="M150 900 C155 640 195 565 250 532 C215 600 205 720 210 900Z" fill="{p["cloth2"]}" opacity=".6"/>
{face_parts(u,p)}
<path d="M214 240 C198 360 192 470 178 660 L200 630 L212 650 C220 480 226 360 226 270Z" fill="{p["hair"]}"/>
<path d="M386 240 C402 360 408 470 422 660 L400 630 L388 650 C380 480 374 360 374 270Z" fill="{p["hair"]}"/>
<path d="M204 280 C196 170 238 116 300 114 C362 116 404 170 396 280 L382 248 L372 282 L354 236 L338 272 L320 232 L302 266 L284 232 L266 272 L248 236 L230 282 L220 248Z" fill="{p["hair"]}"/>
<g stroke="{p["hshade"]}" stroke-width="2.5" fill="none" opacity=".8"><path d="M300 150 L284 232"/><path d="M300 150 L320 232"/><path d="M270 160 L248 236"/><path d="M332 160 L354 236"/></g>
<path d="M238 158 Q300 132 362 158 L356 166 L344 161 L330 170 L316 162 L300 172 L284 162 L270 170 L256 161 L244 166Z" fill="{p["hhi"]}"/>
</g>'''


def owner(u):
    p = PM
    return f'''<g>{defs(u,p)}
<path d="M272 380 L272 490 Q300 505 328 490 L328 380Z" fill="{SKIN}"/>
<path d="M272 410 Q300 445 328 410 L328 440 Q300 465 272 440Z" fill="{SSH}"/>
<path d="M130 900 C135 620 195 540 272 515 L300 545 L328 515 C405 540 465 620 470 900Z" fill="#fff"/>
<path d="M272 515 L300 545 L328 515 L300 600Z" fill="#1d1d1d"/>
<path d="M190 900 L200 640 Q300 610 400 640 L410 900Z" fill="#6b3f24"/>
<path d="M232 640 L250 560 M368 640 L350 560" stroke="#6b3f24" stroke-width="10"/>
<text x="300" y="720" text-anchor="middle" font-family="DejaVu Serif" font-style="italic" font-weight="bold" font-size="40" fill="#f3d7a8">B&amp;S</text>
<path d="M208 255 C208 345 245 398 300 430 C355 398 392 345 392 255 C392 172 208 172 208 255Z" fill="{SKIN}"/>
<path d="M300 430 C340 405 375 365 388 315 C372 380 342 410 300 430Z" fill="{SSH}"/>
{eye(u,p,"L",1.0,6)}<g transform="translate(600 0) scale(-1 1)">{eye(u,p,"R",1.0,6)}</g>
<path d="M303 330 L297 352 L305 354" stroke="{LINE}" stroke-width="1.8" fill="none" stroke-linecap="round" opacity=".8"/>
{mouth(u)}
<path d="M274 368 Q300 354 326 368 Q314 377 300 370 Q286 377 274 368Z" fill="{p["hair"]}"/>
<path d="M204 280 C194 150 250 98 300 98 C360 98 410 150 396 280 L384 222 L366 248 L352 198 L328 232 L306 186 L286 228 L262 192 L246 240 L228 210 L216 262Z" fill="{p["hair"]}"/>
<path d="M250 140 Q300 120 350 140 L340 150 L300 140 L260 150Z" fill="{p["hhi"]}"/>
</g>'''


def place(inner, gid, x, y, s, extra=""):
    """local (300, 0) -> scene (x, y); scaled by s"""
    return f'<g id="{gid}" {extra}><g transform="translate({x} {y}) scale({s}) translate(-300 0)">{inner}</g></g>'


def car(u, head=True, color="#e0303a"):
    win = "M-72 -70 L-40 -112 Q0 -120 52 -116 L104 -70Z"
    headg = ""
    if head:
        headg = f'<g clip-path="url(#{u}_win)"><g transform="translate(34 -88) scale(0.2) translate(-300 -300)">{girl("cg", PA)}</g></g>'
    spokes = "".join(f'<line x1="0" y1="0" x2="{13*__import__("math").cos(a*1.2566):.1f}" y2="{13*__import__("math").sin(a*1.2566):.1f}"/>' for a in range(5))
    wheel = lambda i, x: f'<g transform="translate({x} 8)"><circle r="27" fill="#161616"/><circle r="15" fill="#cfcfd6"/><g id="{u}_sp{i}" stroke="#6b6b78" stroke-width="3">{spokes}</g><circle r="4" fill="#555"/></g>'
    return f'''<g><clipPath id="{u}_win"><path d="{win}"/></clipPath>
<ellipse cx="0" cy="34" rx="195" ry="10" fill="#000" opacity=".28"/>
<path d="{win}" fill="#a9dcff"/>{headg}
<path d="M-30 -112 L-55 -70 L-40 -70 L-15 -114Z" fill="#fff" opacity=".35"/>
<path d="M-72 -70 L-40 -112 Q0 -120 52 -116 L104 -70" stroke="{color}" stroke-width="8" fill="none" stroke-linejoin="round"/>
<line x1="-12" y1="-116" x2="-14" y2="-70" stroke="{color}" stroke-width="7"/>
<path d="M-186 0 Q-190 -45 -150 -62 L-75 -72 L106 -72 L172 -60 Q196 -48 192 0 Q192 14 172 14 L-170 14 Q-188 14 -186 0Z" fill="{color}"/>
<rect x="-184" y="-34" width="374" height="6" fill="#fff"/>
<text x="-150" y="-40" font-family="DejaVu Sans" font-weight="bold" font-style="italic" font-size="14" fill="#fff">TURBO</text>
<rect x="160" y="-56" width="28" height="7" rx="2" fill="#fff7c2"/><rect x="-190" y="-48" width="9" height="16" fill="#7a0d12"/>
<line x1="-14" y1="-64" x2="-14" y2="6" stroke="#000" stroke-opacity=".25" stroke-width="2"/><rect x="10" y="-58" width="16" height="4" rx="2" fill="#000" opacity=".4"/>
<path d="M-146 14 A36 36 0 0 1 -74 14Z M74 14 A36 36 0 0 1 146 14Z" fill="#2a0a0c"/>
{wheel(1,-110)}{wheel(2,110)}
</g>'''


def cup(gid, x, y, hand=False):
    h = f'<ellipse class="{gid}_hand" cx="34" cy="-26" rx="16" ry="20" fill="{SKIN}" opacity="0"/>' if hand else ""
    return f'''<g id="{gid}" transform="translate({x} {y})">
<g class="steam" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round" opacity=".6"><path d="M-12 -60 q-8 -14 0 -28 q8 -14 0 -28"/><path d="M4 -62 q-8 -14 0 -28 q8 -14 0 -28"/><path d="M18 -60 q-8 -14 0 -28 q8 -14 0 -28"/></g>
<path d="M28 -42 Q48 -38 42 -22 Q36 -12 24 -18" stroke="#fff" stroke-width="7" fill="none"/>
<path d="M-30 -52 L30 -52 L24 -8 Q0 4 -24 -8Z" fill="#fff"/><path d="M14 -52 L30 -52 L24 -8 Q16 -3 10 -3Z" fill="#000" opacity=".08"/>
<ellipse cx="0" cy="-52" rx="30" ry="7" fill="#6b3e1f"/><path d="M-6 -54 q-6 -5 0 -6 q6 1 0 6 q6 -5 6 -1 q0 3 -6 1z" fill="#f3d7a8"/>
<text x="0" y="-24" text-anchor="middle" font-family="DejaVu Serif" font-style="italic" font-weight="bold" font-size="12" fill="#6b3f24">B&amp;S</text>{h}
</g>'''


def saucer(x, y):
    return f'<ellipse cx="{x}" cy="{y}" rx="48" ry="11" fill="#e9e3da"/><ellipse cx="{x}" cy="{y-2}" rx="34" ry="7" fill="#fff"/>'


def plate(x, y, rx=88):
    return f'<ellipse cx="{x}" cy="{y+4}" rx="{rx}" ry="{rx*0.28}" fill="#000" opacity=".15"/><ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{rx*0.28}" fill="#f6f2ec"/><ellipse cx="{x}" cy="{y-2}" rx="{rx*0.72}" ry="{rx*0.19}" fill="#fff"/>'


def sausage(x, y, r):
    return f'<g transform="translate({x} {y}) rotate({r})"><rect x="-26" y="-8" width="52" height="16" rx="8" fill="#b8322b"/><rect x="-20" y="-6" width="34" height="3" rx="1.5" fill="#e8786d"/><circle cx="-26" cy="0" r="3" fill="#7a1c16"/><circle cx="26" cy="0" r="3" fill="#7a1c16"/></g>'


def longsilog(x, y):
    dots = "".join(f'<circle cx="{x-40+dx}" cy="{y-14+dy}" r="2" fill="#d9a441"/>' for dx, dy in [(-14, 0), (-4, -8), (8, -3), (14, 4), (-8, 6), (2, 2)])
    return f'''<g>{plate(x,y)}<ellipse cx="{x-38}" cy="{y-10}" rx="36" ry="17" fill="#fff8e6"/>{dots}
<path d="M{x+18} {y-6} q8 -16 26 -12 q20 -4 24 10 q2 14 -22 14 q-26 2 -28 -12z" fill="#fff"/><circle cx="{x+40}" cy="{y-6}" r="9" fill="#ffad1f"/><circle cx="{x+37}" cy="{y-9}" r="3" fill="#ffe08a"/>
{sausage(x-14,y+4,-10)}{sausage(x+12,y+12,-6)}{sausage(x-40,y+10,-14)}</g>'''


def croissant(gid, x, y, s=1):
    return f'''<g id="{gid}" transform="translate({x} {y}) scale({s})"><path d="M-48 2 Q-46 -32 0 -36 Q46 -32 48 2 Q34 -12 0 -14 Q-34 -12 -48 2Z" fill="#e0a243" stroke="#a86a1e" stroke-width="2"/>
<path d="M-24 -30 Q-18 -20 -16 -13 M0 -36 Q2 -24 0 -14 M24 -30 Q18 -20 16 -13" stroke="#a86a1e" stroke-width="2.5" fill="none"/><path d="M-30 -26 Q0 -40 30 -26" stroke="#ffd98a" stroke-width="3" fill="none" opacity=".7"/></g>'''


def pancit(x, y):
    sq = "".join(f'<path d="M{x-50+i*9} {y-6+(i%3)*4} q6 -10 12 0 q6 10 12 0" stroke="#e8c04a" stroke-width="3.5" fill="none"/>' for i in range(10))
    return f'<g>{plate(x,y,80)}<ellipse cx="{x}" cy="{y-6}" rx="56" ry="16" fill="#f0cf62"/>{sq}<circle cx="{x-20}" cy="{y-10}" r="4" fill="#3aa34a"/><circle cx="{x+16}" cy="{y-4}" r="4" fill="#3aa34a"/><rect x="{x-2}" y="{y-16}" width="14" height="4" fill="#ff8a2a"/><circle cx="{x+48}" cy="{y-2}" r="8" fill="#7cc242"/><circle cx="{x+48}" cy="{y-2}" r="5" fill="#d8f0a0"/></g>'


def ube(x, y):
    return f'<g>{plate(x,y,56)}<path d="M{x-34} {y-6} L{x+30} {y-14} L{x+30} {y-50} L{x-34} {y-42}Z" fill="#8e5bd6"/><path d="M{x-34} {y-42} L{x+30} {y-50} L{x+8} {y-62} L{x-46} {y-52}Z" fill="#c7a4f5"/><path d="M{x-34} {y-30} L{x+30} {y-38} M{x-34} {y-18} L{x+30} {y-26}" stroke="#fff" stroke-width="3"/><circle cx="{x-10}" cy="{y-58}" r="5" fill="#fff"/></g>'


def halo(x, y):
    return f'<g><ellipse cx="{x}" cy="{y}" rx="26" ry="6" fill="#000" opacity=".15"/><path d="M{x-24} {y-90} L{x+24} {y-90} L{x+18} {y} L{x-18} {y}Z" fill="#dff3ff" opacity=".85"/><path d="M{x-21} {y-30} L{x+21} {y-30} L{x+18} {y} L{x-18} {y}Z" fill="#7b3fa0"/><path d="M{x-22} {y-62} L{x+22} {y-62} L{x+21} {y-30} L{x-21} {y-30}Z" fill="#fff"/><circle cx="{x-8}" cy="{y-40}" r="4" fill="#9b2c2c"/><circle cx="{x+6}" cy="{y-48}" r="4" fill="#e6c34a"/><circle cx="{x}" cy="{y-96}" r="20" fill="#9a63d1"/><rect x="{x+8}" y="{y-140}" width="5" height="60" fill="#ff5f8f" transform="rotate(12 {x} {y-90})"/></g>'


def interior(u):
    bulbs = "".join(f'<circle class="bulb" cx="{x}" cy="{70+28*(1-((x-300)/300)**2)}" r="6" fill="#ffe08a"/>' for x in range(20, 600, 45))
    planks = "".join(f'<line x1="{x}" y1="600" x2="{x}" y2="820" stroke="#5e3722" stroke-width="2"/>' for x in range(30, 600, 60))
    stars = "".join(f'<circle cx="{40+(i*53)%170}" cy="{160+(i*37)%200}" r="1.5" fill="#fff"/>' for i in range(14))
    menu = ["Brewed Coffee", "Café Latte", "Longsilog", "Croissant", "Pancit", "Ube Cake", "Halo-Halo"]
    menu_t = "".join(f'<text x="365" y="{232+i*24}" font-family="DejaVu Sans" font-size="16" fill="#f3efe6">• {m}</text>' for i, m in enumerate(menu))
    return f'''<defs><linearGradient id="{u}_day" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fd3ff"/><stop offset="1" stop-color="#ffe7c2"/></linearGradient>
<linearGradient id="{u}_ngt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b1033"/><stop offset="1" stop-color="#3a2f6b"/></linearGradient>
<linearGradient id="{u}_eve" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff8f6b"/><stop offset="1" stop-color="#ffd08a"/></linearGradient>
<linearGradient id="{u}_tbl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a8683c"/><stop offset="1" stop-color="#5c3219"/></linearGradient></defs>
<rect width="600" height="{H}" fill="#f0dcc0"/>
<g opacity=".25" stroke="#d9bd96" stroke-width="2">{"".join(f'<line x1="0" y1="{y}" x2="600" y2="{y}"/>' for y in range(130,600,40))}</g>
<rect y="600" width="600" height="220" fill="#7b4a2e"/>{planks}<rect y="596" width="600" height="10" fill="#5e3722"/>
<rect x="25" y="140" width="190" height="260" fill="url(#{u}_day)"/>
<rect id="{u}_eve" x="25" y="140" width="190" height="260" fill="url(#{u}_eve)" opacity="0"/>
<g id="{u}_night" opacity="0"><rect x="25" y="140" width="190" height="260" fill="url(#{u}_ngt)"/>{stars}<circle cx="160" cy="190" r="22" fill="#fff4d0"/><circle cx="170" cy="184" r="20" fill="#1a1f4a"/></g>
<path d="M40 330 q20 -40 40 0 q25 -60 50 0 q20 -30 40 0 q15 -20 45 0 V400 H25 V330Z" fill="#6fb36a" opacity=".6"/>
<rect x="25" y="140" width="190" height="260" fill="none" stroke="#5a3420" stroke-width="12"/><line x1="120" y1="140" x2="120" y2="400" stroke="#5a3420" stroke-width="8"/><line x1="25" y1="270" x2="215" y2="270" stroke="#5a3420" stroke-width="8"/>
<rect x="340" y="140" width="240" height="270" rx="6" fill="#2f3b33" stroke="#8a5a36" stroke-width="10"/>
<text x="460" y="186" text-anchor="middle" font-family="DejaVu Serif" font-style="italic" font-weight="bold" font-size="24" fill="#ffd98a">Brew &amp; Savour</text>
<line x1="365" y1="200" x2="555" y2="200" stroke="#f3efe6" stroke-opacity=".5" stroke-width="2"/>{menu_t}
<g transform="translate(278 165)"><circle r="40" fill="#fffaf0" stroke="#5a3420" stroke-width="7"/>{"".join(f'<line x1="0" y1="-32" x2="0" y2="-27" stroke="#5a3420" stroke-width="3" transform="rotate({a*30})"/>' for a in range(12))}
<line id="{u}_hh" x1="0" y1="4" x2="0" y2="-18" stroke="#2a1a12" stroke-width="5" stroke-linecap="round"/><line id="{u}_mh" x1="0" y1="5" x2="0" y2="-28" stroke="#2a1a12" stroke-width="3" stroke-linecap="round"/><circle r="4" fill="#c8102e"/></g>
<path d="M0 70 Q300 125 600 70" stroke="#3b2417" stroke-width="2" fill="none"/>{bulbs}'''


def table(u):
    return f'<rect y="820" width="600" height="{H-820}" fill="url(#{u}_tbl)"/><rect y="816" width="600" height="10" fill="#c98b57"/><g stroke="#4a2814" stroke-width="2" opacity=".35"><path d="M0 900 Q300 880 600 910"/><path d="M0 990 Q300 970 600 1000"/></g>'


def svg(sid, body):
    return f'<svg id="{sid}" class="scene" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 {H}" preserveAspectRatio="xMidYMid slice">{body}</svg>'


# ---- scene 1: drive & gas station
palms = "".join(f'''<g transform="translate({x} 800)"><path d="M0 0 Q-6 -80 10 -170" stroke="#6b4a2b" stroke-width="10" fill="none"/>
<g fill="#2f8a57"><path d="M10 -170 q-50 -10 -80 30 q40 -20 80 -30z"/><path d="M10 -170 q50 -10 80 30 q-40 -20 -80 -30z"/><path d="M10 -170 q-30 -40 -70 -40 q40 10 70 40z"/><path d="M10 -170 q30 -40 70 -40 q-40 10 -70 40z"/></g></g>''' for x in range(-260, 1200, 260))
dashes = "".join(f'<rect x="{x}" y="866" width="44" height="7" fill="#fff4c2"/>' for x in range(-80, 760, 80))
W = 1000
station = f'''<g id="station">
<rect x="{W-365}" y="300" width="12" height="600" fill="#8d8d99"/>
<rect x="{W-440}" y="290" width="160" height="140" rx="8" fill="#c8102e" stroke="#fff" stroke-width="5"/>
<text x="{W-360}" y="335" text-anchor="middle" font-family="DejaVu Sans" font-weight="bold" font-style="italic" font-size="30" fill="#fff">KKK</text>
<text x="{W-360}" y="362" text-anchor="middle" font-family="DejaVu Sans" font-weight="bold" font-size="20" fill="#ffd400">TURBO</text>
<rect x="{W-428}" y="374" width="136" height="44" fill="#111"/><text x="{W-420}" y="392" font-family="JetBrains Mono" font-size="12" fill="#7CFF6B">UNLEADED 95</text><text x="{W-420}" y="410" font-family="JetBrains Mono" font-size="12" fill="#7CFF6B">TURBO 97</text>
<rect x="{W-262}" y="560" width="18" height="340" fill="#e8e8ee"/><rect x="{W+286}" y="560" width="18" height="340" fill="#e8e8ee"/>
<rect x="{W-292}" y="495" width="626" height="72" fill="#c8102e"/><rect x="{W-292}" y="555" width="626" height="12" fill="#ffd400"/>
<text x="{W+20}" y="534" text-anchor="middle" font-family="DejaVu Sans" font-weight="bold" font-style="italic" font-size="30" fill="#fff">KKK TURBO</text>
<text x="{W+20}" y="551" text-anchor="middle" font-family="DejaVu Sans" font-weight="bold" font-size="13" letter-spacing="5" fill="#fff">GASOLINE STATION</text>
<rect x="{W+210}" y="730" width="66" height="170" rx="6" fill="#c8102e"/><rect x="{W+218}" y="742" width="50" height="34" fill="#111"/>
<text id="pumpL" x="{W+243}" y="765" text-anchor="middle" font-family="JetBrains Mono" font-weight="bold" font-size="14" fill="#7CFF6B">00.00</text>
<text x="{W+243}" y="800" text-anchor="middle" font-family="DejaVu Sans" font-weight="bold" font-size="12" fill="#fff">KKK</text>
<path d="M{W+214} 820 q-40 10 -60 50" stroke="#222" stroke-width="5" fill="none"/>
</g>'''
s_drive = svg("s_drive", f'''<defs><linearGradient id="dsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7ec8ff"/><stop offset="1" stop-color="#ffe0b8"/></linearGradient></defs>
<rect width="600" height="{H}" fill="url(#dsky)"/><circle cx="470" cy="230" r="60" fill="#fff3b0"/><circle cx="470" cy="230" r="90" fill="#fff3b0" opacity=".25"/>
<g id="hills"><path d="M0 800 L0 640 Q150 560 300 640 Q450 580 600 650 Q750 570 900 640 Q1050 590 1200 650 L1200 800Z" fill="#8fc1b0"/></g>
<g id="palms">{palms}</g>
<rect y="795" width="600" height="12" fill="#d9d0c0"/><rect y="806" width="600" height="134" fill="#3b3b48"/><g id="dashes">{dashes}</g>
<rect y="940" width="600" height="{H-940}" fill="#6fb36a"/>
{station}
<g id="car1" transform="translate(300 902)">{car("c1")}</g>''')

# ---- scene 2: exterior
awn = "".join(f'<path d="M{x} 340 h40 v70 q-20 18 -40 0z" fill="{"#7a3f24" if i%2==0 else "#f6ead8"}"/>' for i, x in enumerate(range(0, 600, 40)))
def facade(u):
    return f'''<defs><linearGradient id="{u}_glow" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe2a8"/><stop offset="1" stop-color="#ffb35c"/></linearGradient>
<linearGradient id="{u}_sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6ec1ff"/><stop offset="1" stop-color="#d8f0ff"/></linearGradient></defs>
<rect width="600" height="{H}" fill="url(#{u}_sky)"/>
<rect y="150" width="600" height="760" fill="#f1e0c5"/>
<g stroke="#e0c9a6" stroke-width="2">{"".join(f'<line x1="0" y1="{y}" x2="600" y2="{y}"/>' for y in range(170,900,26))}</g>
<rect x="40" y="190" width="520" height="140" rx="10" fill="#3b2417" stroke="#c98b57" stroke-width="6"/>
<text x="300" y="268" text-anchor="middle" font-family="DejaVu Serif" font-style="italic" font-weight="bold" font-size="60" fill="#ffd98a">Brew &amp; Savour</text>
<text x="300" y="308" text-anchor="middle" font-family="DejaVu Sans" font-weight="bold" font-size="22" letter-spacing="10" fill="#f6ead8">COFFEE HOUSE</text>
{awn}
<rect x="35" y="440" width="215" height="330" fill="url(#{u}_glow)" stroke="#5a3420" stroke-width="10"/><rect x="350" y="440" width="215" height="330" fill="url(#{u}_glow)" stroke="#5a3420" stroke-width="10"/>
<g fill="#7a4a2e" opacity=".55"><rect x="60" y="680" width="165" height="10"/><path d="M90 680 v-30 h30 v30z M160 680 v-24 h24 v24z"/><rect x="375" y="680" width="165" height="10"/><path d="M400 680 v-30 h30 v30z M480 680 v-24 h24 v24z"/></g>
<text x="142" y="560" text-anchor="middle" font-family="DejaVu Serif" font-style="italic" font-size="22" fill="#7a3f24">Fresh Brew</text><text x="457" y="560" text-anchor="middle" font-family="DejaVu Serif" font-style="italic" font-size="22" fill="#7a3f24">Longsilog</text>
<rect x="258" y="455" width="84" height="455" fill="#5a3420"/><rect x="270" y="475" width="60" height="200" fill="#ffd08a" opacity=".85"/>
<g id="{u}_open"><rect x="272" y="560" width="56" height="26" rx="5" fill="#200" stroke="#ff3b5c" stroke-width="3"/><text x="300" y="579" text-anchor="middle" font-family="DejaVu Sans" font-weight="bold" font-size="15" fill="#ff3b5c">OPEN</text></g>
<circle cx="322" cy="720" r="5" fill="#ffd400"/>
<g><rect x="200" y="860" width="44" height="50" fill="#b5653a"/><circle cx="222" cy="840" r="34" fill="#3f9a5b"/><rect x="356" y="860" width="44" height="50" fill="#b5653a"/><circle cx="378" cy="840" r="34" fill="#3f9a5b"/></g>
<rect y="910" width="600" height="{H-910}" fill="#b9b5ad"/><g stroke="#a19c93" stroke-width="2">{"".join(f'<line x1="{x}" y1="910" x2="{x-40}" y2="{H}"/>' for x in range(0,700,70))}</g>'''
s_ext = svg("s_ext", f'<g id="extcam">{facade("e1")}<g transform="translate(120 1010) scale(.62)">{car("c2", head=False)}</g></g>')

# ---- scene 3/4: inside, solo + owner
s_in = svg("s_in", f'''{interior("i1")}
{place(owner("ow"), "ownerG", 470, 250, .85)}
{place(girl("g1", PA), "g1G", 300, 250, .85)}
{table("i1")}{saucer(400, 860)}{longsilog(220, 880)}{cup("cup1", 400, 858, hand=True)}
<g id="fork1" opacity="0"><line x1="0" y1="0" x2="70" y2="40" stroke="#c9c9d2" stroke-width="5" stroke-linecap="round"/><path d="M-8 -6 l-14 -6 M-6 -1 l-16 -2 M-4 4 l-15 2" stroke="#c9c9d2" stroke-width="3"/><ellipse cx="-10" cy="-2" rx="12" ry="8" fill="#b8322b"/><ellipse cx="72" cy="42" rx="16" ry="12" fill="{SKIN}"/></g>''')

# ---- scene 5: call outside
s_call = svg("s_call", f'''{facade("e2")}<rect width="600" height="{H}" fill="#ff8a3d" opacity=".18"/>
{place(girl("g4", PA), "g4G", 300, 230, 1.1)}
<g id="phone"><ellipse cx="425" cy="640" rx="24" ry="30" fill="{SKIN}"/><rect x="398" y="545" width="34" height="70" rx="7" fill="#222" transform="rotate(-12 415 580)"/><rect x="403" y="552" width="24" height="54" rx="4" fill="#5ad1ff" transform="rotate(-12 415 580)"/></g>
{place(girl("f3", PB), "f3G", 85, 595, .55)}{place(girl("f4", PC), "f4G", 515, 595, .55)}''')

# ---- scene 6: friends inside until 22:00
s_fr = svg("s_fr", f'''{interior("i2")}
{place(girl("f1", PB), "f1G", 140, 340, .6)}{place(girl("f2", PC), "f2G", 460, 340, .6)}{place(girl("g2", PA), "g2G", 300, 330, .62)}
{table("i2")}{pancit(110, 930)}{ube(500, 940)}{halo(390, 870)}{saucer(210, 850)}{cup("cup2", 210, 848)}{longsilog(300, 975)}''')

# ---- scene 7: next day croissant
s_next = svg("s_next", f'''{interior("i3")}
{place(girl("g3", PA), "g3G", 300, 250, .85)}
{table("i3")}{plate(215, 880, 70)}{croissant("cro", 215, 872)}{saucer(400, 860)}{cup("cup3", 400, 858)}
<ellipse id="crohand" cx="0" cy="0" rx="16" ry="20" fill="{SKIN}" opacity="0"/>''')

html = open("template.html").read().replace("%%SCENES%%", s_drive + s_ext + s_in + s_call + s_fr + s_next)
open("story.html", "w").write(html)
print("ok")
