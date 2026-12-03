import random
P = {
 "a": dict(bg1="#2b1055",bg2="#d53369",bg3="#ff8a6c",sun1="#ffe27a",sun2="#ff6f91",
   hair="#6e2438",hshade="#40101f",hhi="#c25a70",eye1="#3a1b5e",eye2="#9b6fd1",cloth="#2a9d8f",cloth2="#1d6f66",extra="sun"),
 "b": dict(bg1="#070a24",bg2="#1f2a63",bg3="#6b4c9a",sun1="#fff7d6",sun2="#c9b8ff",
   hair="#1d2250",hshade="#0b0d2b",hhi="#6273c4",eye1="#0f4c5c",eye2="#3fd0e0",cloth="#e2557b",cloth2="#a8345a",extra="moon"),
}
skin, sshade, line = "#fbe0cc", "#eab3a0", "#4a2228"
H=1067
def sky(k,p):
    if p["extra"]=="sun":
        stripes = "".join(f'<rect x="0" y="{y}" width="600" height="{h}" fill="{p["bg2"]}"/>' for y,h in [(410,6),(434,9),(460,12),(488,15),(518,18)])
        vl = "".join(f'<line x1="{300+(x-300)*0.12:.1f}" y1="720" x2="{x}" y2="{H}"/>' for x in range(-900,1501,100))
        hl = "".join(f'<line class="{k}_hl" x1="0" x2="600" y1="720" y2="720"/>' for _ in range(9))
        return f'''<g id="{k}_sun"><circle cx="300" cy="430" r="205" fill="url(#{k}_sung)"/>{stripes}</g>
        <rect x="0" y="720" width="600" height="{H-720}" fill="url(#{k}_ground)"/>
        <rect x="0" y="716" width="600" height="5" fill="#ffb3e6" opacity=".8"/>
        <g stroke="#ff4fd8" stroke-width="1.6" opacity=".75">{vl}{hl}</g>'''
    random.seed(3)
    stars = "".join(f'<circle class="{k}_star" cx="{random.randint(0,600)}" cy="{random.randint(0,760)}" r="{random.choice([0.9,1.3,1.9])}" fill="#fff"/>' for _ in range(140))
    win = "".join(f'<rect class="{k}_win" x="{x}" y="{y+267}" width="4" height="5" fill="#ffd36e"/>' for x,y in [(50,580),(60,600),(110,530),(120,560),(150,630),(520,560),(540,590),(480,520),(500,610),(470,640),(30,650),(560,650)])
    return f'''{stars}<g id="{k}_sun"><circle cx="300" cy="420" r="185" fill="url(#{k}_sung)"/><circle cx="362" cy="378" r="160" fill="{p["bg2"]}" opacity=".28"/></g>
    <path transform="translate(0 267)" d="M0 800 V620 h40 v-60 h30 v40 h25 v-90 h45 v120 h20 v-50 h35 v-30 h30 v80 h60 V800 Z M600 800 V600 h-35 v-70 h-40 v50 h-25 v-110 h-40 v130 h-30 v-40 h-30 v60 h-40 V800Z" fill="#0a0d2c"/>{win}'''
def eye(k,p,side):
    c=f"{k}_ec{side}"
    return f'''<g transform="translate(257 300) scale(1.2) translate(-257 -300)">
      <path d="M226 300 Q252 280 284 293 Q284 322 258 326 Q234 322 226 300Z" fill="#fff"/>
      <clipPath id="{c}"><path d="M226 300 Q252 280 284 293 Q284 322 258 326 Q234 322 226 300Z"/></clipPath>
      <g clip-path="url(#{c})">
        <ellipse cx="259" cy="306" rx="15" ry="20" fill="url(#{k}_iris)"/>
        <ellipse cx="259" cy="309" rx="7" ry="10" fill="{p["eye1"]}"/>
        <path d="M226 290 Q252 276 290 292 L290 300 Q252 288 226 302Z" fill="#000" opacity=".25"/>
        <circle cx="252" cy="299" r="5" fill="#fff"/><circle cx="265" cy="316" r="2.5" fill="#fff"/>
      </g>
      <path d="M222 302 Q232 286 252 282 Q272 280 287 291 L288 292 L286 297 Q270 286 252 288 Q234 291 225 304Z" fill="{line}"/>
      <path d="M224 302 L212 296 L226 296Z" fill="{line}"/>
      <path d="M236 323 Q258 330 280 318" stroke="{line}" stroke-width="1.6" fill="none" opacity=".7"/>
      <path d="M230 268 Q254 256 282 263" stroke="{line}" stroke-width="2.4" fill="none" stroke-linecap="round"/>
      <g stroke="#ff7a9c" stroke-width="2" stroke-linecap="round" opacity=".75"><line x1="236" y1="345" x2="242" y2="337"/><line x1="245" y1="346" x2="251" y2="338"/><line x1="254" y1="347" x2="260" y2="339"/></g>
      <g class="{k}_blink" opacity="0"><path d="M220 290 Q252 272 292 286 L292 331 L220 331Z" fill="{skin}"/>
        <path d="M222 306 Q256 322 288 304" stroke="{line}" stroke-width="3.2" fill="none" stroke-linecap="round"/><path d="M224 307 L212 302" stroke="{line}" stroke-width="2.5" stroke-linecap="round"/></g>
    </g>'''
def scene(k,p):
    return f'''<svg id="{k}_svg" class="scene" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 {H}" preserveAspectRatio="xMidYMid slice">
<defs>
 <linearGradient id="{k}_bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{p["bg1"]}"/><stop offset=".6" stop-color="{p["bg2"]}"/><stop offset="1" stop-color="{p["bg3"]}"/></linearGradient>
 <linearGradient id="{k}_sung" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{p["sun1"]}"/><stop offset="1" stop-color="{p["sun2"]}"/></linearGradient>
 <linearGradient id="{k}_ground" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a0d5c"/><stop offset="1" stop-color="#0e0220"/></linearGradient>
 <linearGradient id="{k}_iris" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{p["eye1"]}"/><stop offset=".55" stop-color="{p["eye2"]}"/><stop offset="1" stop-color="#fff" stop-opacity=".9"/></linearGradient>
 <linearGradient id="{k}_hairg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{p["hair"]}"/><stop offset="1" stop-color="{p["hshade"]}"/></linearGradient>
 <linearGradient id="{k}_shine" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
 <clipPath id="{k}_hairclip"><path d="M300 108 C175 108 145 210 148 330 L452 330 C455 210 425 108 300 108Z"/></clipPath>
</defs>
<rect width="600" height="{H}" fill="url(#{k}_bg)"/>
<g id="{k}_sky">{sky(k,p)}</g>
<g id="{k}_char"><g transform="translate(0 170)">
<path d="M300 108 C175 108 145 210 148 330 C150 470 140 640 120 900 L480 900 C460 640 450 470 452 330 C455 210 425 108 300 108Z" fill="url(#{k}_hairg)"/>
<g stroke="{p["hshade"]}" stroke-width="3" fill="none" opacity=".7"><path d="M170 330 C168 500 160 650 150 900"/><path d="M432 330 C434 500 440 650 452 900"/><path d="M190 420 C185 560 182 700 178 900"/><path d="M412 420 C416 560 420 700 424 900"/></g>
<path d="M275 380 L275 485 Q300 500 325 485 L325 380Z" fill="{skin}"/>
<path d="M275 410 Q300 445 325 410 L325 440 Q300 465 275 440Z" fill="{sshade}"/>
<path d="M150 900 C155 620 205 545 275 520 L300 560 L325 520 C395 545 445 620 450 900Z" fill="{p["cloth"]}"/>
<path d="M275 520 L300 560 L325 520 L338 526 L300 590 L262 526Z" fill="#fff"/>
<path d="M210 600 C225 660 228 760 222 900 M390 600 C375 660 372 760 378 900" stroke="{p["cloth2"]}" stroke-width="5" fill="none"/>
<path d="M150 900 C155 640 195 565 250 532 C215 600 205 720 210 900Z" fill="{p["cloth2"]}" opacity=".6"/>
<path d="M212 255 C212 340 240 392 300 432 C360 392 388 340 388 255 C388 170 212 170 212 255Z" fill="{skin}"/>
<path d="M300 432 C340 405 372 365 384 315 C370 380 340 410 300 432Z" fill="{sshade}"/>
<path d="M212 262 Q300 300 388 262 L388 285 Q300 312 212 285Z" fill="{sshade}" opacity=".55"/>
{eye(k,p,"L")}
<g transform="translate(600 0) scale(-1 1)">{eye(k,p,"R")}</g>
<path d="M303 330 L297 352 L305 354" stroke="{line}" stroke-width="1.6" fill="none" stroke-linecap="round" opacity=".7"/>
<path d="M286 382 Q300 387 314 380" stroke="{line}" stroke-width="2" fill="none" stroke-linecap="round"/>
<path d="M294 391 Q300 393 306 391" stroke="#d98a8a" stroke-width="1.6" fill="none" stroke-linecap="round"/>
<g id="{k}_lockL"><path d="M214 240 C198 360 192 470 178 660 L200 630 L212 650 C220 480 226 360 226 270Z" fill="{p["hair"]}"/><path d="M196 400 L203 400 L200 560Z" fill="{p["hhi"]}" opacity=".8"/></g>
<g id="{k}_lockR"><path d="M386 240 C402 360 408 470 422 660 L400 630 L388 650 C380 480 374 360 374 270Z" fill="{p["hair"]}"/><path d="M404 400 L397 400 L400 560Z" fill="{p["hhi"]}" opacity=".8"/></g>
<path d="M204 280 C196 170 238 116 300 114 C362 116 404 170 396 280 L382 248 L372 282 L354 236 L338 272 L320 232 L302 266 L284 232 L266 272 L248 236 L230 282 L220 248Z" fill="{p["hair"]}"/>
<g stroke="{p["hshade"]}" stroke-width="2.5" fill="none" opacity=".8"><path d="M300 150 L284 232"/><path d="M300 150 L320 232"/><path d="M270 160 L248 236"/><path d="M332 160 L354 236"/></g>
<path d="M238 158 Q300 132 362 158 L356 166 L344 161 L330 170 L316 162 L300 172 L284 162 L270 170 L256 161 L244 166Z" fill="{p["hhi"]}"/>
<g clip-path="url(#{k}_hairclip)"><rect id="{k}_shine" x="-80" y="100" width="70" height="240" fill="url(#{k}_shine)" transform="skewX(-20)"/></g>
</g></g>
</svg>'''
html = open("template.html").read().replace("%%SCENES%%", scene("a",P["a"])+scene("b",P["b"]))
open("reel.html","w").write(html)
