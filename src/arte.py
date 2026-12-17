"""Desenha os cenários e personagens do site, dos slides e do vídeo: python -m src.arte

Tudo é SVG escrito em código, sem gerador de imagem. A saída vai para docs/arte/.
"""
from __future__ import annotations

import math
import random

from .llm import ROOT

OUT = ROOT / "docs" / "arte"


# ---------------------------------------------------------------- personagens

def _eye(cx: float, side: int, mood: str, c1: str, c2: str, line: str) -> str:
    """side: -1 olho à esquerda da imagem, 1 à direita."""
    y = 270
    x = lambda d: cx + side * d  # d positivo aponta para fora do rosto
    if mood == "feliz":
        return (f'<path d="M{x(-25)} {y+8}Q{x(0)} {y-26} {x(27)} {y+6}" fill="none" stroke="{line}" stroke-width="8" stroke-linecap="round"/>'
                f'<path d="M{x(22)} {y-2}l{side*13} -5" stroke="{line}" stroke-width="5" stroke-linecap="round"/>')
    wide = mood == "surpresa"
    top, low = (y - 36, y + 29) if wide else (y - 28, y + 27)
    if mood == "triste":
        top = y - 22
    rx, ry = (14, 20) if wide else (20, 27)
    white = f"M{x(-26)} {y-4}Q{x(-16)} {top} {x(4)} {top}Q{x(27)} {top+3} {x(28)} {y+2}Q{x(24)} {low} {x(2)} {low}Q{x(-22)} {low-1} {x(-26)} {y-4}Z"
    cid = f"e{int(cx)}{mood}"
    outer = y - 2 if mood != "triste" else y + 8
    return f'''<clipPath id="{cid}"><path d="{white}"/></clipPath><linearGradient id="i{cid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset=".5" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>
<path d="{white}" fill="#fff"/><g clip-path="url(#{cid})"><ellipse cx="{cx}" cy="{y+1}" rx="{rx}" ry="{ry}" fill="url(#i{cid})"/><ellipse cx="{cx}" cy="{y-1}" rx="{rx*.42}" ry="{ry*.45}" fill="{line}"/><ellipse cx="{cx}" cy="{y+ry*.62}" rx="{rx*.6}" ry="{ry*.22}" fill="#fff" opacity=".45"/><path d="{white}" fill="none" stroke="#7d86b5" stroke-opacity=".35" stroke-width="13" transform="translate(0,-5)"/></g>
<ellipse cx="{cx-7}" cy="{y-11}" rx="6.5" ry="8" fill="#fff"/><circle cx="{cx+8}" cy="{y+11}" r="3.6" fill="#fff"/>
<path d="M{x(-28)} {y-1}Q{x(-16)} {top-4} {x(4)} {top-4}Q{x(27)} {top-1} {x(31)} {outer}L{x(38)} {outer-6}Q{x(34)} {top-10} {x(6)} {top-12}Q{x(-20)} {top-10} {x(-28)} {y-1}Z" fill="{line}"/>
<path d="M{x(8)} {low+1}Q{x(20)} {low-1} {x(26)} {y+14}" fill="none" stroke="{line}" stroke-width="3" stroke-linecap="round"/>
<path d="M{x(-14)} {top-17}Q{x(6)} {top-23} {x(24)} {top-13}" fill="none" stroke="#c98a72" stroke-width="2.5" stroke-linecap="round"/>'''


def _brows(mood: str, c: str) -> str:
    inner, outer, mid = {"feliz": (212, 214, 202), "surpresa": (203, 208, 194), "triste": (207, 224, 208), "seria": (224, 210, 211)}.get(mood, (216, 214, 206))
    return "".join(f'<path d="M{300+s*26} {inner}Q{300+s*48} {mid} {300+s*72} {outer}" fill="none" stroke="{c}" stroke-width="6" stroke-linecap="round"/>' for s in (-1, 1))


def _mouth(mood: str) -> str:
    return {
        "feliz": '<path d="M278 320Q300 327 322 320Q320 347 300 347Q280 347 278 320Z" fill="#8f2f33"/><path d="M287 339Q300 331 313 339Q308 347 300 347Q292 347 287 339Z" fill="#f08a86"/><path d="M282 322Q300 328 318 322L317 326Q300 331 283 326Z" fill="#fff"/>',
        "surpresa": '<ellipse cx="300" cy="333" rx="9" ry="12" fill="#8f2f33"/><path d="M293 339Q300 333 307 339Q304 345 300 345Q296 345 293 339Z" fill="#f08a86"/>',
        "triste": '<path d="M288 334Q300 326 312 334" fill="none" stroke="#a3483f" stroke-width="4" stroke-linecap="round"/>',
        "seria": '<path d="M289 331L311 330" fill="none" stroke="#a3483f" stroke-width="4" stroke-linecap="round"/>',
    }.get(mood, '<path d="M284 326Q300 338 316 326" fill="none" stroke="#a3483f" stroke-width="4" stroke-linecap="round"/>')


FACE = "M206 226C205 284 218 316 258 345Q300 373 342 345C382 316 395 284 394 226C392 150 350 120 300 120C250 120 208 150 206 226Z"
SKIN, SHADE, EDGE = "#ffe3d0", "#f3b79f", "#a8614f"


def _head(mood: str, iris: tuple[str, str], line: str, brow: str) -> str:
    blush = "".join(f'<ellipse cx="{300+s*68}" cy="307" rx="21" ry="10" fill="#ff8f86" opacity="{.5 if mood == "feliz" else .3}"/>'
                    f'<path d="M{300+s*68-9} 311l5-9M{300+s*68+1} 311l5-9" stroke="#e8695f" stroke-width="2.5" stroke-linecap="round" opacity=".6"/>' for s in (-1, 1))
    return (f'<path d="{FACE}" fill="{SKIN}" stroke="{EDGE}" stroke-width="3.5"/>'
            f'<clipPath id="face"><path d="{FACE}"/></clipPath><path clip-path="url(#face)" d="M190 110H410V236Q372 226 352 244Q330 216 300 240Q268 214 246 246Q226 226 190 244Z" fill="{SHADE}" opacity=".65"/>'
            f'{blush}{_eye(252, -1, mood, *iris, line)}{_eye(348, 1, mood, *iris, line)}'
            f'<path d="M302 298q5 7 -3 9" fill="none" stroke="{EDGE}" stroke-width="3" stroke-linecap="round"/>{_mouth(mood)}{_brows(mood, brow)}')


def _body(parts: str) -> str:
    """Estreita o tronco em relação à cabeça, proporção mais próxima do mangá."""
    return f'<g transform="translate(300 428) scale(.86 .9) translate(-300 -428)">{parts}</g>'


def _neck() -> str:
    return (f'<path d="M266 330V398Q262 424 214 436L300 520L386 436Q338 424 334 398V330Z" fill="{SKIN}" stroke="{EDGE}" stroke-width="3.5"/>'
            f'<path d="M267 340Q300 384 333 340V378Q300 408 267 378Z" fill="{SHADE}"/>'
            f'<path d="M240 446Q268 456 282 450M360 446Q332 456 318 450" stroke="{SHADE}" stroke-width="3.5" fill="none" stroke-linecap="round"/>')


def mio(mood: str) -> str:
    h, d, l, e = "#3d5a9e", "#293f78", "#86aee6", "#1c2b57"
    back = f'''<path d="M300 84C176 84 168 190 170 290C172 420 138 520 120 640C150 628 160 618 168 606C166 650 158 680 146 712C190 694 210 660 220 622L380 622C392 664 412 694 456 712C442 680 434 650 432 606C440 618 452 628 480 640C462 520 428 420 430 290C432 190 424 84 300 84Z" fill="{d}" stroke="{e}" stroke-width="4" stroke-linejoin="round"/>
<path d="M186 360C184 460 160 540 146 610M412 360C416 460 440 540 454 610M204 440C204 520 196 590 180 650M396 440C396 520 404 590 420 650" stroke="{e}" stroke-width="3" fill="none" opacity=".6"/>'''
    body = f'''<path d="M214 428C150 440 118 462 106 530C94 620 92 760 84 960H516C508 760 506 620 494 530C482 462 450 440 386 428L300 540Z" fill="#fff4df" stroke="#8d6b52" stroke-width="4" stroke-linejoin="round"/>
<path d="M226 426L300 560L374 426L392 440C372 520 352 640 350 960H250C248 640 228 520 208 440Z" fill="#fff" stroke="#8d6b52" stroke-width="3"/>
<path d="M300 548V960" stroke="#c9d3e6" stroke-width="3"/><g fill="#c9d3e6"><circle cx="300" cy="660" r="5"/><circle cx="300" cy="730" r="5"/><circle cx="300" cy="800" r="5"/></g>
<path d="M214 424L300 520L258 560Q216 506 200 440Z M386 424L300 520L342 560Q384 506 400 440Z" fill="#fff" stroke="#8d6b52" stroke-width="3.5" stroke-linejoin="round"/>
<path d="M300 530Q250 494 232 524Q226 560 300 544Q374 560 368 524Q350 494 300 530Z" fill="#e2483d" stroke="#8e1f22" stroke-width="3.5" stroke-linejoin="round"/><path d="M290 540L266 640L294 620L300 560L306 620L334 640L310 540Z" fill="#e2483d" stroke="#8e1f22" stroke-width="3.5" stroke-linejoin="round"/><rect x="284" y="520" width="32" height="32" rx="9" fill="#f2665a" stroke="#8e1f22" stroke-width="3.5"/>
<path d="M106 560C104 660 100 780 100 960M0 0" stroke="#e6cfa9" stroke-width="12" fill="none"/>'''
    # roteiro abraçado contra o peito
    prop = f'''<g transform="rotate(-7 330 740)"><rect x="238" y="634" width="196" height="256" rx="8" fill="#fff" stroke="#8d6b52" stroke-width="4"/><rect x="230" y="626" width="196" height="256" rx="8" fill="#e2483d" stroke="#8e1f22" stroke-width="4"/><rect x="254" y="660" width="148" height="66" rx="5" fill="#fff4df"/><text x="328" y="704" text-anchor="middle" font-family="Arial Black,Arial,sans-serif" font-weight="900" font-size="25" fill="#8e1f22">ROTEIRO</text></g>
<path d="M470 470C520 540 540 740 470 806L384 826L372 778L430 752C440 700 432 600 424 540Z" fill="#fff4df" stroke="#8d6b52" stroke-width="4" stroke-linejoin="round"/><path d="M388 776L402 822" stroke="#e6cfa9" stroke-width="7"/>
<path d="M378 776Q330 766 316 776Q308 786 322 790Q304 790 306 800Q308 808 324 806Q310 812 318 820Q326 826 342 822Q334 832 346 834Q370 834 388 824Z" fill="{SKIN}" stroke="{EDGE}" stroke-width="3.5" stroke-linejoin="round"/><path d="M322 790Q340 790 352 792M324 806Q340 806 352 806M342 822Q350 821 356 818" stroke="{EDGE}" stroke-width="2.5" fill="none"/>'''
    front = f'''<path d="M300 76C214 74 178 128 176 214C174 270 182 330 190 372C196 344 204 322 210 300C208 272 212 250 222 232C224 250 228 258 236 264C238 232 248 206 262 188C262 216 268 236 280 250C284 222 294 200 310 184C316 212 326 234 344 250C344 226 346 208 350 194C364 212 374 234 378 262C384 252 386 244 387 234C392 254 393 276 390 300C396 322 404 344 410 372C418 330 426 270 424 214C422 128 386 74 300 76Z" fill="{h}" stroke="{e}" stroke-width="4" stroke-linejoin="round"/>
<path d="M262 188C266 160 278 136 296 118M310 184C308 160 314 138 326 122M350 194C350 172 346 152 340 138M222 232C224 200 234 170 252 146" stroke="{e}" stroke-width="3" fill="none" opacity=".55" stroke-linecap="round"/>
<path d="M198 190Q206 162 224 142L230 160Q240 142 254 132L258 150Q276 134 298 130L302 146Q326 130 348 138L346 154Q366 150 380 166L376 176Q392 182 400 200Q388 188 372 186L370 176Q354 166 342 168L338 158Q318 152 302 160L296 152Q272 154 258 166L250 158Q238 164 230 178L222 170Q208 178 198 190Z" fill="{l}" opacity=".75"/>
<path d="M190 168C198 110 244 72 300 72C356 72 402 110 410 168" fill="none" stroke="#8e1f22" stroke-width="17"/><path d="M190 168C198 110 244 72 300 72C356 72 402 110 410 168" fill="none" stroke="#e2483d" stroke-width="10"/>
<path d="M394 132Q430 92 456 112Q462 142 410 146Q450 160 440 186Q412 194 396 150Z" fill="#e2483d" stroke="#8e1f22" stroke-width="3.5" stroke-linejoin="round"/><circle cx="401" cy="142" r="11" fill="#f2665a" stroke="#8e1f22" stroke-width="3.5"/>'''
    return back + _neck() + _body(body + prop) + _head(mood, ("#b8621b", "#ffd257"), "#22213f", "#293f78") + front


def marco(mood: str, ghost: bool = False) -> str:
    h, d, l, e = ("#5a3a2e", "#432821", "#a87150", "#2b1814")
    back = f'<path d="M300 92C206 92 184 160 188 250L204 330L226 300H374L396 330L412 250C416 160 394 92 300 92Z" fill="{d}" stroke="{e}" stroke-width="4"/>'
    ears = "".join(f'<path d="M{300+s*92} 256Q{300+s*120} 244 {300+s*114} 280Q{300+s*108} 306 {300+s*88} 300Z" fill="{SKIN}" stroke="{EDGE}" stroke-width="3.5"/>' for s in (-1, 1))
    body = f'''<path d="M210 428C130 442 92 470 80 550C68 650 66 780 58 960H542C534 780 532 650 520 550C508 470 470 442 390 428L300 500Z" fill="#f6f4ee" stroke="#7a5a46" stroke-width="4"/>
<path d="M222 430Q300 510 378 430" fill="none" stroke="#c9c2b4" stroke-width="10"/>
<path d="M210 426C130 440 92 470 80 550C68 650 66 780 58 960H236C240 760 238 560 210 426ZM390 426C470 440 508 470 520 550C532 650 534 780 542 960H364C360 760 362 560 390 426Z" fill="#2c9c8f" stroke="#12534f" stroke-width="4" stroke-linejoin="round"/>
<path d="M214 424C188 440 180 470 188 506L232 560C236 500 228 460 214 424ZM386 424C412 440 420 470 412 506L368 560C364 500 372 460 386 424Z" fill="#3fb9a9" stroke="#12534f" stroke-width="4" stroke-linejoin="round"/>
<path d="M122 560C124 700 124 820 116 960H50V540ZM478 560C476 700 476 820 484 960H550V540Z" fill="#12534f" opacity=".0"/><path d="M112 590C108 690 112 790 108 960M488 590C492 690 488 790 492 960" stroke="#1c6f68" stroke-width="4" fill="none"/><path d="M236 700V900M364 700V960" stroke="#f2c14b" stroke-width="5" stroke-dasharray="9 7"/>'''
    front = f'''<path d="M184 262C164 180 190 96 262 84C256 74 252 70 244 62C274 62 290 68 302 78C314 62 330 56 352 54C346 64 344 70 344 80C410 96 438 176 416 262C410 246 404 236 396 228C396 246 392 260 386 270C380 236 368 214 350 196C352 220 348 238 340 252C330 224 314 204 292 190C296 214 290 234 276 250C270 232 264 220 256 210C246 230 230 250 214 268C214 254 212 244 208 234C198 242 190 250 184 262Z" fill="{h}" stroke="{e}" stroke-width="4" stroke-linejoin="round"/>
<path d="M256 210C256 180 264 150 282 128M350 196C346 170 338 150 324 132M292 190C292 168 298 148 306 136M386 226C386 196 378 170 366 152M214 226C216 196 226 168 240 150" stroke="{e}" stroke-width="3" fill="none" opacity=".5" stroke-linecap="round"/>
<path d="M206 176Q216 148 238 132L244 146Q262 128 288 124L290 138Q318 122 344 132L344 146Q372 148 390 178Q370 164 348 164L340 154Q316 146 296 156L286 146Q264 150 250 164L240 154Q222 160 206 176Z" fill="{l}" opacity=".65"/>'''
    out = back + _neck() + _body(body) + ears + _head(mood, ("#1f7a5c", "#8fe3a0"), "#2b1814", "#432821") + front
    if ghost:
        out = ('<filter id="g" color-interpolation-filters="sRGB"><feColorMatrix values=".25 .3 .15 0 .28  .25 .4 .2 0 .36  .25 .4 .25 0 .44  0 0 0 .86 0"/></filter>'
               f'<g filter="url(#g)">{out}</g>')
    return out


def lia(mood: str) -> str:
    h, d, l, e = "#e07a45", "#b4532c", "#ffc48f", "#6e2a17"
    back = f'<path d="M300 86C180 86 162 190 166 290C168 350 160 384 148 412C190 424 220 412 236 396H364C380 412 410 424 452 412C440 384 432 350 434 290C438 190 420 86 300 86Z" fill="{d}" stroke="{e}" stroke-width="4" stroke-linejoin="round"/>'
    body = f'''<path d="M214 428C146 442 114 466 102 536C90 630 88 770 80 960H520C512 770 510 630 498 536C486 466 454 442 386 428Q300 520 214 428Z" fill="#ffd35c" stroke="#8a5a14" stroke-width="4"/>
<path d="M214 428Q300 530 386 428L398 438Q300 566 202 438Z" fill="#fff" stroke="#8a5a14" stroke-width="3.5" stroke-linejoin="round"/>
<path d="M132 590C130 690 136 790 130 960M468 590C470 690 464 790 470 960" stroke="#d99c25" stroke-width="5" fill="none"/>
<clipPath id="blusa"><path d="M214 428C146 442 114 466 102 536C90 630 88 770 80 960H520C512 770 510 630 498 536C486 466 454 442 386 428Q300 520 214 428Z"/></clipPath><g clip-path="url(#blusa)"><path d="M80 640Q300 672 520 640M80 676Q300 708 520 676" stroke="#fff" stroke-width="16" fill="none"/><path d="M146 560C150 700 150 820 140 960H60V540ZM454 560C450 700 450 820 460 960H540V540Z" fill="#d99c25" opacity=".28"/></g><path d="M214 428C146 442 114 466 102 536C90 630 88 770 80 960M520 960C512 770 510 630 498 536C486 466 454 442 386 428" fill="none" stroke="#8a5a14" stroke-width="4"/>'''
    front = f'''<path d="M300 78C210 76 172 136 172 224C172 296 174 350 160 394C196 388 214 350 212 300C212 276 216 258 226 240C262 236 306 220 336 176C344 208 364 232 388 244C390 264 390 282 388 300C386 350 404 388 440 394C426 350 428 296 428 224C428 136 390 76 300 78Z" fill="{h}" stroke="{e}" stroke-width="4" stroke-linejoin="round"/>
<path d="M336 176C338 156 336 136 328 118M226 240C226 206 244 170 276 148M260 232C274 206 292 184 312 168M190 250C188 300 190 340 184 370M410 250C412 300 410 340 416 370" stroke="{e}" stroke-width="3" fill="none" opacity=".5" stroke-linecap="round"/>
<path d="M194 196Q202 160 226 138L232 156Q250 138 276 130L278 146Q306 130 330 134L328 148Q360 138 384 158L380 168Q398 180 406 204Q392 188 374 184L368 174Q346 162 328 168L320 160Q298 158 280 170L270 160Q248 168 234 184L226 174Q208 182 194 196Z" fill="{l}" opacity=".8"/>
<g fill="#fff" stroke="#8a5a14" stroke-width="3">{"".join(f'<circle cx="{222+14*math.cos(a)}" cy="{178+14*math.sin(a)}" r="10"/>' for a in [i*math.tau/5 for i in range(5)])}</g><circle cx="222" cy="178" r="7" fill="#f2c14b"/>'''
    tear = "".join(f'<path d="M{x} 300q-7 13 0 18q7-5 0-18Z" fill="#8fd3f5" stroke="#4a9ac4" stroke-width="2"/>' for x in (226, 374)) if mood == "triste" else ""
    return back + _neck() + _body(body) + _head(mood, ("#2b6f9e", "#8fe0f5"), "#3a1a14", "#b4532c") + tear + front


# ------------------------------------------------------------------- cenários

def _cloud(r: random.Random, x: float, y: float, w: float, light="#fff", shade="#b9dcf3") -> str:
    puffs = []
    for i in range(11):
        t = i / 10
        rad = w * (.09 + .13 * math.sin(math.pi * t) * r.uniform(.8, 1.2))
        puffs.append((x + (t - .5) * w, y - rad * .75 - w * .10 * math.sin(math.pi * t) * r.random(), rad))
    cid = f"c{int(x)}{int(y)}"
    c = lambda ps, f: "".join(f'<circle cx="{a:.0f}" cy="{b:.0f}" r="{q:.0f}" fill="{f}"/>' for a, b, q in ps)
    return (f'<clipPath id="{cid}"><rect x="{x-w}" y="{y-w}" width="{2*w}" height="{w}"/></clipPath><g clip-path="url(#{cid})">'
            + c(puffs, shade) + c([(a - q * .12, b - q * .2, q * .86) for a, b, q in puffs], light) + "</g>")


def _town(r: random.Random, y: float, wall: list[str], roof: list[str], win: str, lit: float) -> str:
    out, x = [], -20.0
    while x < 1620:
        w, h = r.randint(60, 130), r.randint(46, 120)
        out.append(f'<rect x="{x:.0f}" y="{y-h}" width="{w}" height="{h}" fill="{r.choice(wall)}"/>')
        if r.random() < .7:
            out.append(f'<path d="M{x-9:.0f} {y-h}L{x+w*.22:.0f} {y-h-24}H{x+w*.78:.0f}L{x+w+9:.0f} {y-h}Z" fill="{r.choice(roof)}"/>')
        for yy in range(int(y - h + 14), int(y - 14), 26):
            for xx in range(int(x + 10), int(x + w - 18), 24):
                if r.random() < lit:
                    out.append(f'<rect x="{xx}" y="{yy}" width="12" height="13" fill="{win}"/>')
        x += w + r.randint(-4, 14)
    return "".join(out)


def _poles(c: str) -> str:
    out = []
    xs = [(-160, 150), (330, 210), (760, 262), (1100, 300), (1380, 330)]
    for x, top in xs:
        k = 1 - (top - 150) / 260
        out.append(f'<path d="M{x} {top}V620M{x-52*k:.0f} {top+22*k:.0f}H{x+52*k:.0f}M{x-40*k:.0f} {top+54*k:.0f}H{x+40*k:.0f}" stroke="{c}" stroke-width="{10*k:.1f}"/><rect x="{x+6*k:.0f}" y="{top+72*k:.0f}" width="{20*k:.0f}" height="{40*k:.0f}" rx="3" fill="{c}"/>')
    for (a, ya), (b, yb) in zip(xs, xs[1:]):
        for o in (-44, 44):
            ka, kb = 1 - (ya - 150) / 260, 1 - (yb - 150) / 260
            out.append(f'<path d="M{a+o*ka:.0f} {ya+22*ka:.0f}Q{(a+b)/2:.0f} {max(ya,yb)+64*ka:.0f} {b+o*kb:.0f} {yb+22*kb:.0f}" fill="none" stroke="{c}" stroke-width="{3.4*ka:.1f}"/>')
    return "".join(out)


def _bridge(main: str, dark: str, light: str) -> str:
    deck = lambda x: 640 - 92 * math.sin(math.pi * (x - 480) / 1240)
    pts = [480 + i * 20 for i in range(63)]
    curve = lambda dy: " ".join(f"{x},{deck(x)+dy:.0f}" for x in pts)
    out = [f'<path d="M{x} {deck(x)+20:.0f}V790" stroke="{dark}" stroke-width="24"/><path d="M{x-4} {deck(x)+20:.0f}V790" stroke="{main}" stroke-width="10"/>' for x in range(640, 1640, 190)]
    out.append(f'<polyline points="{curve(22)}" fill="none" stroke="{dark}" stroke-width="30"/><polyline points="{curve(10)}" fill="none" stroke="{main}" stroke-width="20"/>')
    out.append(f'<polyline points="{curve(-58)}" fill="none" stroke="{main}" stroke-width="13"/><polyline points="{curve(-63)}" fill="none" stroke="{light}" stroke-width="4"/><polyline points="{curve(-28)}" fill="none" stroke="{main}" stroke-width="7"/>')
    for x in range(500, 1720, 62):
        out.append(f'<path d="M{x} {deck(x)+4:.0f}V{deck(x)-72:.0f}" stroke="{main}" stroke-width="11"/><path d="M{x-8} {deck(x)-76:.0f}h16" stroke="{dark}" stroke-width="10" stroke-linecap="round"/>')
    return "".join(out)


def _torii(x: float, y: float, k: float, main: str, dark: str) -> str:
    return (f'<g transform="translate({x},{y}) scale({k})"><path d="M-62 0L-52-190M62 0L52-190" stroke="{main}" stroke-width="18"/><path d="M-84-150H84" stroke="{main}" stroke-width="14"/>'
            f'<path d="M-112-214Q0-184 112-214L106-186Q0-166-106-186Z" fill="{main}"/><path d="M-118-226Q0-194 118-226L112-210Q0-184-112-210Z" fill="{dark}"/><path d="M0-184V-150" stroke="{main}" stroke-width="14"/><path d="M-68 0h16M52 0h16" stroke="{dark}" stroke-width="20"/></g>')


def _grass(r: random.Random, y: float, cols: list[str], n=240) -> str:
    out = []
    for i in range(n):
        x, h = r.uniform(-10, 1610), r.uniform(24, 74)
        b = r.uniform(-18, 18)
        out.append(f'<path d="M{x:.0f} {y+30:.0f}Q{x+b*.3:.0f} {y-h*.4:.0f} {x+b:.0f} {y-h:.0f}Q{x+b*.5+5:.0f} {y-h*.3:.0f} {x+9:.0f} {y+30:.0f}Z" fill="{r.choice(cols)}"/>')
    return "".join(out)


def ponte(p: dict) -> str:
    r = random.Random(7)
    clouds = "".join(_cloud(r, x, y, w, p["cl"], p["cs"]) for x, y, w in [(1240, 470, 620), (520, 480, 420), (860, 250, 250), (200, 210, 190), (1480, 190, 180)])
    stars = "".join(f'<circle cx="{r.uniform(0,1600):.0f}" cy="{r.uniform(0,260):.0f}" r="{r.uniform(1,2.8):.1f}" fill="#fff" opacity="{r.uniform(.3,.9):.2f}"/>' for _ in range(p["stars"]))
    waves = "".join(f'<path d="M{x:.0f} {y:.0f}q{w/4:.0f}-6 {w/2:.0f} 0t{w/2:.0f} 0" fill="none" stroke="{p["wave"]}" stroke-width="{1.5+(y-630)/60:.1f}" opacity="{r.uniform(.35,.9):.2f}" stroke-linecap="round"/>'
                    for x, y, w in [(r.uniform(-40, 1600), 640 + 190 * (i / 70) ** 1.3, 40 + i * 2.2) for i in range(70)])
    return f'''<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">{"".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in p["sky"])}</linearGradient><linearGradient id="wat" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{p["w1"]}"/><stop offset="1" stop-color="{p["w2"]}"/></linearGradient></defs>
<rect width="1600" height="900" fill="url(#sky)"/>{stars}{p["sun"]}{clouds}
<path d="M0 520Q160 396 330 470T640 440Q800 350 980 452T1290 420Q1450 370 1600 470V640H0Z" fill="{p["m1"]}"/><path d="M0 566Q220 478 420 540T840 520T1240 538T1600 510V650H0Z" fill="{p["m2"]}"/>
{_town(r, 622, p["wall"], p["roof"], p["win"], p["lit"])}{_torii(300, 628, .62, p["t"], p["td"])}
<rect y="618" width="1600" height="26" fill="{p["bank"]}"/><rect y="640" width="1600" height="260" fill="url(#wat)"/>{waves}
{_poles(p["pole"])}{_bridge(p["b"], p["bd"], p["bl"])}
<path d="M0 792Q300 742 620 806T1600 800V900H0Z" fill="{p["g"][0]}"/>{_grass(r, 838, p["g"])}{_grass(r, 890, p["g"][1:], 200)}'''


DIA = dict(sky=[(0, "#1c78d1"), (.35, "#4fb0ee"), (.62, "#b5e6fb"), (.75, "#eafaff")], cl="#fff", cs="#b4d8f2", stars=0, sun="",
           m1="#6fb3c9", m2="#4c9c8d", wall=["#f3ead8", "#e5dccb", "#d7e3e6", "#f7f1e6"], roof=["#4a6c95", "#8a5244", "#54788a", "#3f5878"], win="#7fa9c4", lit=.8,
           bank="#5aa36a", w1="#9bdcf2", w2="#2b86bd", wave="#fff", pole="#42566e", b="#e2483d", bd="#97262a", bl="#ff9a84", t="#e2483d", td="#3a3347", g=["#3f9a52", "#2f8548", "#56b25a", "#79c95f"])
TARDE = dict(sky=[(0, "#28306f"), (.3, "#7b4d93"), (.5, "#ea7564"), (.68, "#ffc276")], cl="#ffcfa6", cs="#c96a7c", stars=70,
             sun='<circle cx="700" cy="560" r="120" fill="#fff0c2" opacity=".35"/><circle cx="700" cy="560" r="74" fill="#fff3cf"/>',
             m1="#7d4b80", m2="#553a70", wall=["#3b3060", "#453569", "#32294f"], roof=["#2a2247", "#241d3d"], win="#ffd77a", lit=.55,
             bank="#33294f", w1="#f59a72", w2="#3d3374", wave="#ffd9a0", pole="#1f1a38", b="#b8343a", bd="#571d35", bl="#ff9b6b", t="#8e2c3c", td="#241d3d", g=["#241f42", "#1c1836", "#2f2850", "#3a3060"])


def jantar() -> str:
    r = random.Random(3)
    lat = lambda x0: "".join(f'<path d="M{x0+i*73} 120V560" stroke="#7a4a2c" stroke-width="7"/>' for i in range(1, 4)) + "".join(f'<path d="M{x0} {120+i*88}H{x0+292}" stroke="#7a4a2c" stroke-width="7"/>' for i in range(1, 5))
    panel = lambda x0: f'<rect x="{x0}" y="120" width="292" height="440" fill="#fff1d2"/>{lat(x0)}<rect x="{x0}" y="120" width="292" height="440" fill="none" stroke="#5c3520" stroke-width="16"/>'
    bowl = lambda x, c: (f'<ellipse cx="{x}" cy="760" rx="66" ry="11" fill="#5b2e1c" opacity=".5"/><path d="M{x-56} 712H{x+56}Q{x+50} 760 {x} 762Q{x-50} 760 {x-56} 712Z" fill="{c}"/><ellipse cx="{x}" cy="712" rx="56" ry="13" fill="#fff"/><path d="M{x-46} 710Q{x-30} 676 {x} 678Q{x+32} 676 {x+46} 710Z" fill="#fffdf6"/>'
                         f'<path d="M{x-14} 664q-14-16 0-30t0-30M{x+16} 660q-14-16 0-30t0-30" stroke="#fff" stroke-width="6" fill="none" opacity=".4" stroke-linecap="round"/>')
    leaves = "".join(f'<circle cx="{1380+r.uniform(-60,90):.0f}" cy="{r.uniform(380,500):.0f}" r="{r.uniform(18,34):.0f}" fill="{r.choice(["#3f7d52","#55965c","#2f6546"])}"/>' for _ in range(22))
    stars = "".join(f'<circle cx="{r.uniform(650,950):.0f}" cy="{r.uniform(140,360):.0f}" r="2.4" fill="#fff"/>' for _ in range(22))
    return f'''<defs><radialGradient id="lum" cx="800" cy="250" r="900" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#fff0b8" stop-opacity=".75"/><stop offset=".45" stop-color="#ffcf7a" stop-opacity=".22"/><stop offset="1" stop-color="#2a1230" stop-opacity=".5"/></radialGradient><linearGradient id="noite" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#162052"/><stop offset="1" stop-color="#4a4d92"/></linearGradient></defs>
<rect width="1600" height="900" fill="#e0a869"/><rect width="1600" height="74" fill="#6b3f26"/><path d="M0 74H1600" stroke="#4b2a19" stroke-width="10"/>
<rect x="640" y="120" width="320" height="440" fill="url(#noite)"/>{stars}<circle cx="880" cy="200" r="34" fill="#fff6d8"/><path d="M640 470Q720 430 800 466T960 450V560H640Z" fill="#23264f"/>
<g fill="#ffd77a"><rect x="690" y="500" width="10" height="12"/><rect x="740" y="512" width="10" height="12"/><rect x="872" y="494" width="10" height="12"/><rect x="910" y="510" width="10" height="12"/></g>
{panel(60)}{panel(352)}{panel(956)}{panel(1248)}<rect x="0" y="560" width="1600" height="40" fill="#6b3f26"/>
<rect y="600" width="1600" height="300" fill="#c8b168"/>{"".join(f'<path d="M{x} 600L{800+(x-800)*1.9:.0f} 900" stroke="#57683a" stroke-width="9"/>' for x in range(-100, 1800, 270))}{"".join(f'<path d="M0 {y}H1600" stroke="#b39c55" stroke-width="2" opacity=".7"/>' for y in range(612, 700, 11))}
<path d="M1330 600L1318 480H1442L1430 600Z" fill="#3e6f9c"/><path d="M1318 480H1442L1439 506H1321Z" fill="#fff" opacity=".35"/>{leaves}
<path d="M800 0V120" stroke="#3a2016" stroke-width="7"/><path d="M690 120H910L956 226H644Z" fill="#fff3c9" stroke="#7a4a2c" stroke-width="9"/><path d="M745 120L722 226M800 120V226M855 120L878 226" stroke="#7a4a2c" stroke-width="5"/>
<g transform="translate(0 -120)"><path d="M180 690H1420L1500 800H100Z" fill="#8c4a2b"/><path d="M180 690H1420L1428 701H172Z" fill="#c47a4c"/><rect x="100" y="800" width="1400" height="34" fill="#63301c"/><path d="M190 834V900M1410 834V960" stroke="#63301c" stroke-width="46"/>
{bowl(330, "#2f6d9c")}{bowl(800, "#e2483d")}{bowl(1270, "#2c9c8f")}
<ellipse cx="565" cy="742" rx="92" ry="20" fill="#fff"/><path d="M495 738Q560 700 625 738Q560 762 495 738Z" fill="#e58f58"/><path d="M620 738l34-20v36Z" fill="#e58f58"/><path d="M540 722l8 28M566 718l8 34M592 722l6 26" stroke="#b7622f" stroke-width="4"/>
<path d="M990 700q0-30 40-30t40 30v38q0 18-40 18t-40-18Z" fill="#46405e"/><path d="M1070 706l28-14" stroke="#46405e" stroke-width="12" stroke-linecap="round"/><circle cx="1030" cy="667" r="8" fill="#2c2840"/></g>
<rect width="1600" height="900" fill="url(#lum)"/>'''


def sala() -> str:
    r = random.Random(11)
    sky = '<linearGradient id="ceu" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#48a9ec"/><stop offset="1" stop-color="#d8f3fd"/></linearGradient>'
    books, x = [], 1196
    for row in (236, 372, 508):
        x = 1196
        while x < 1512:
            w, h = r.randint(16, 34), r.randint(72, 104)
            books.append(f'<rect x="{x}" y="{row-h}" width="{w}" height="{h}" rx="2" fill="{r.choice(["#e2483d","#3d5a9e","#2c9c8f","#f2c14b","#fff4df","#86aee6","#b4532c"])}"/><rect x="{x}" y="{row-h+14}" width="{w}" height="7" fill="#fff" opacity=".5"/>')
            x += w + 3
            if r.random() < .12:
                x += 26
    win = lambda a: f'<path d="M{a+14} 96V520M{a+246} 96V520M{a+130} 96V520M{a} 96H{a+260}V520H{a}ZM{a} 300H{a+260}" fill="none" stroke="#fffaf0" stroke-width="16"/>'
    return f'''<defs>{sky}<linearGradient id="luz" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff6cf" stop-opacity=".8"/><stop offset="1" stop-color="#fff6cf" stop-opacity="0"/></linearGradient><clipPath id="jan"><rect x="80" y="96" width="820" height="424"/></clipPath></defs>
<rect width="1600" height="900" fill="#f7e6c8"/><g clip-path="url(#jan)"><rect x="80" y="96" width="820" height="424" fill="url(#ceu)"/>{_cloud(r, 330, 430, 420)}{_cloud(r, 760, 400, 360)}<path d="M80 470Q260 400 460 456T900 430V520H80Z" fill="#5aab8d"/><path d="M80 500Q300 450 560 494T900 480V520H80Z" fill="#3f8d62"/></g>
{win(80)}{win(360)}{win(640)}<rect x="60" y="520" width="860" height="26" fill="#d8a56c"/><rect x="60" y="540" width="860" height="10" fill="#a8703f"/>
<path d="M40 60Q110 80 96 300T70 560H20V60ZM960 60Q890 80 904 300T930 560H980V60Z" fill="#ffd9a8" stroke="#e0a869" stroke-width="4"/><rect x="10" y="48" width="980" height="16" rx="8" fill="#a8703f"/>
<rect x="1170" y="96" width="370" height="560" fill="#8a5430"/><rect x="1188" y="114" width="334" height="524" fill="#5c3520"/>{"".join(books)}{"".join(f'<rect x="1188" y="{y}" width="334" height="16" fill="#a8703f"/>' for y in (236, 372, 508))}<rect x="1210" y="556" width="130" height="80" fill="#f2c14b"/><rect x="1360" y="572" width="140" height="64" fill="#86aee6"/>
<rect x="1020" y="130" width="120" height="150" fill="#fff" stroke="#d8a56c" stroke-width="6"/><path d="M1036 170h88M1036 196h88M1036 222h88M1036 248h60" stroke="#b7c4d6" stroke-width="5"/><rect x="1036" y="144" width="88" height="12" fill="#e2483d"/>
<rect y="656" width="1600" height="244" fill="#d19a5f"/><path d="M0 656H1600" stroke="#a8703f" stroke-width="12"/>{"".join(f'<path d="M0 {y}H1600" stroke="#b98048" stroke-width="3"/>' for y in (700, 752, 816))}
<path d="M110 560L760 900H1180L560 560Z" fill="url(#luz)"/><path d="M80 96H900V520H80Z" fill="url(#luz)" opacity=".35"/>'''


def svg(w: int, h: int, body: str, extra: str = "") -> str:
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" {extra}>{body}</svg>'


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    files = {"ponte_dia": ponte(DIA), "ponte_tarde": ponte(TARDE), "jantar": jantar(), "sala": sala()}
    for k, v in files.items():
        (OUT / f"{k}.svg").write_text(svg(1600, 900, v, 'preserveAspectRatio="xMidYMid slice"'), encoding="utf-8")
    people = {"mio_normal": mio("normal"), "mio_feliz": mio("feliz"), "mio_surpresa": mio("surpresa"), "mio_seria": mio("seria"),
              "marco_feliz": marco("feliz"), "marco_normal": marco("normal"), "marco_fantasma": marco("feliz", True),
              "lia_normal": lia("normal"), "lia_feliz": lia("feliz"), "lia_triste": lia("triste"), "lia_surpresa": lia("surpresa")}
    for k, v in people.items():
        (OUT / f"{k}.svg").write_text(svg(600, 900, v), encoding="utf-8")
    print(len(files) + len(people), "desenhos em docs/arte")


if __name__ == "__main__":
    main()
