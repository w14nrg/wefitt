"""The rest of the drawn pictures, built from a small kit of parts so they all share one look."""
from illus import O, CREAM, OAK, OAK_D, WALL, FLOOR, UNIT, UNIT_L, STEEL, _wrap

WHITE = '#DDD6CC'
TILE = '#2C2824'
GLASS = '#9CC9E8'
NAVY = '#2C3B52'
LEAF = '#5E8C5A'
LEAF2 = '#6FA368'
SKY1, SKY2 = '#2B3A4A', '#5B6E7E'
_n = [0]


def _id(p):
    _n[0] += 1
    return f'{p}{_n[0]}'


def svg(body, bg=WALL):
    return f'<svg viewBox="0 0 584 420" xmlns="http://www.w3.org/2000/svg"><rect width="584" height="420" fill="{bg}"/>{body}</svg>'


def floorboards(y=340, color=FLOOR, line='#36312B'):
    return (f'<rect y="{y}" width="584" height="{420 - y}" fill="{color}"/>'
            + ''.join(f'<line x1="{x}" y1="{y}" x2="{x - 60}" y2="420" stroke="{line}" stroke-width="2"/>' for x in range(40, 700, 70)))


def skirting(y=340):
    return f'<rect y="{y - 12}" width="584" height="12" fill="{WHITE}"/>'


def tiles(x, y, w, h, tw=32, th=16, fill=TILE, line='#3A3530', bond=False):
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"/>'
    out += ''.join(f'<line x1="{x}" y1="{yy}" x2="{x + w}" y2="{yy}" stroke="{line}" stroke-width="1.2"/>' for yy in range(y + th, y + h, th))
    if bond:
        for r, yy in enumerate(range(y, y + h, th)):
            off = 0 if r % 2 else tw // 2
            out += ''.join(f'<line x1="{xx}" y1="{yy}" x2="{xx}" y2="{min(yy + th, y + h)}" stroke="{line}" stroke-width="1.2"/>' for xx in range(x + off, x + w, tw) if xx > x)
    else:
        out += ''.join(f'<line x1="{xx}" y1="{y}" x2="{xx}" y2="{y + h}" stroke="{line}" stroke-width="1.2"/>' for xx in range(x + tw, x + w, tw))
    return out


def bricks(x, y, w, h):
    cid = _id('bk')
    out = f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath><g clip-path="url(#{cid})"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#5E3A2C"/>'
    for r in range((h // 24) + 2):
        off = 0 if r % 2 else 26
        for c in range(-1, w // 52 + 2):
            out += f'<rect x="{x + c * 52 + off}" y="{y + r * 24}" width="48" height="20" rx="2" fill="#8E5640" opacity="{.72 + (r * 7 + c * 3) % 5 * .06:.2f}"/>'
    return out + '</g>'


def sky(h=420, c1=SKY1, c2=SKY2, clouds=True):
    gid = _id('sk')
    out = f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs><rect width="584" height="{h}" fill="url(#{gid})"/>'
    if clouds:
        for i, (cy, d) in enumerate([(60, 0), (110, -9)]):
            out += f'<g class="il-drift" style="animation-delay:{d}s"><ellipse cx="60" cy="{cy}" rx="46" ry="14" fill="{CREAM}" opacity=".18"/><ellipse cx="88" cy="{cy - 8}" rx="30" ry="12" fill="{CREAM}" opacity=".18"/></g>'
    return out


def grass(y=330):
    return f'<rect y="{y}" width="584" height="{420 - y}" fill="#2F4A33"/><rect y="{y}" width="584" height="6" fill="#3B5C3E"/>'


def plant(x, y, s=1.0):
    return (f'<rect x="{x - 12 * s}" y="{y - 22 * s}" width="{24 * s}" height="{22 * s}" rx="3" fill="{O}"/>'
            f'<circle cx="{x - 6 * s}" cy="{y - 30 * s}" r="{10 * s}" fill="{LEAF}"/><circle cx="{x + 7 * s}" cy="{y - 34 * s}" r="{11 * s}" fill="{LEAF2}"/><circle cx="{x}" cy="{y - 44 * s}" r="{9 * s}" fill="{LEAF}"/>')


def panel_door(x, y, w, h, color, handle_left=False, cls='', style=''):
    hx = x + 10 if handle_left else x + w - 18
    return (f'<g class="{cls}" style="{style}"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{color}"/>'
            f'<rect x="{x + 14}" y="{y + 16}" width="{w - 28}" height="{h * .38:.0f}" rx="2" fill="none" stroke="#000" stroke-opacity=".25" stroke-width="3"/>'
            f'<rect x="{x + 14}" y="{y + h * .52:.0f}" width="{w - 28}" height="{h * .4:.0f}" rx="2" fill="none" stroke="#000" stroke-opacity=".25" stroke-width="3"/>'
            f'<rect x="{hx}" y="{y + h * .5:.0f}" width="8" height="18" rx="3" fill="{O}"/></g>')


def rain(x0, x1, y, n, dist=110, color=GLASS):
    out = ''
    for i in range(n):
        x = x0 + (x1 - x0) * ((i * 37) % n) / max(1, n - 1)
        out += f'<line class="il-rain" style="--d:{dist}px;animation-delay:{(i * .13) % 1.1:.2f}s" x1="{x:.0f}" y1="{y}" x2="{x:.0f}" y2="{y + 10}" stroke="{color}" stroke-width="2.5" stroke-linecap="round"/>'
    return out


def steam(xs, y, color=CREAM):
    return ''.join(f'<path class="il-steam" style="animation-delay:{i * .7:.1f}s" d="M{x} {y} q-6 -10 0 -20 q6 -10 0 -20" fill="none" stroke="{color}" stroke-width="3" stroke-linecap="round"/>' for i, x in enumerate(xs))


def sheen(clip_path_d):
    cid = _id('sh')
    return (f'<clipPath id="{cid}"><path d="{clip_path_d}"/></clipPath><g clip-path="url(#{cid})">'
            f'<rect class="il-sheen" x="-120" y="0" width="60" height="420" fill="#fff" opacity=".18" transform="skewX(-20)"/></g>')


# ------------------------------------------------------------------ doors & joinery
def internal_doors():
    b = floorboards() + skirting()
    b += f'<rect x="84" y="112" width="152" height="228" fill="{WHITE}"/><rect x="92" y="120" width="136" height="220" fill="#1A1816"/>'
    b += panel_door(92, 120, 136, 220, NAVY)
    b += f'<rect x="344" y="112" width="152" height="228" fill="{WHITE}"/><rect x="352" y="120" width="136" height="220" fill="#F6C27A" opacity=".55" class="il-glow"/>'
    b += f'<rect x="352" y="300" width="136" height="40" fill="{OAK}" opacity=".35"/>'
    b += panel_door(352, 120, 136, 220, '#A87444', cls='il-swing')
    b += f'<rect x="262" y="150" width="56" height="70" rx="3" fill="#3A3530"/><rect x="268" y="156" width="44" height="58" fill="{O}" opacity=".8"/>'
    b += f'<circle cx="290" cy="40" r="10" fill="{CREAM}" class="il-glow"/>'
    return _wrap('Drawing of internal doors, one opening', svg(b))


def external_doors():
    b = bricks(0, 0, 584, 370)
    b += f'<rect x="206" y="70" width="172" height="300" fill="{WHITE}"/><path d="M222 150 A70 70 0 0 1 362 150 Z" fill="#F6C27A" class="il-glow"/>'
    b += f'<line x1="292" y1="80" x2="292" y2="150" stroke="{WHITE}" stroke-width="4"/><line x1="240" y1="110" x2="344" y2="110" stroke="{WHITE}" stroke-width="3"/>'
    b += panel_door(222, 152, 140, 208, '#23395B', handle_left=True)
    b += f'<rect x="282" y="300" width="22" height="6" rx="2" fill="{O}"/><circle cx="292" cy="236" r="7" fill="none" stroke="{O}" stroke-width="3"/>'
    b += f'<rect x="318" y="180" width="26" height="18" rx="2" fill="{CREAM}"/><text x="331" y="194" text-anchor="middle" font-family="sans-serif" font-size="12" font-weight="700" fill="#23395B">28</text>'
    b += f'<rect x="190" y="360" width="204" height="14" fill="#B9B1A5"/><rect y="372" width="584" height="48" fill="#4A453F"/>'
    b += f'<rect x="420" y="150" width="20" height="34" rx="4" fill="#1E1C1A"/><rect x="424" y="156" width="12" height="20" rx="3" fill="#F6C27A" class="il-glow"/>'
    b += plant(160, 372, 1.6) + plant(424, 372, 1.6)
    return _wrap('Drawing of a new front door', svg(b))


def skirting_arch():
    b = floorboards(352)
    for i, (h, c) in enumerate([(56, WHITE), (8, '#C9C1B4'), (6, '#EEE8DF')]):
        pass
    b += f'<rect y="290" width="420" height="62" fill="{WHITE}"/><rect y="290" width="420" height="8" fill="#EEE8DF"/><rect y="300" width="420" height="4" fill="#B9B1A5"/><rect y="312" width="420" height="3" fill="#C9C1B4"/>'
    b += f'<rect x="420" y="40" width="34" height="312" fill="{WHITE}"/><rect x="426" y="40" width="4" height="312" fill="#B9B1A5"/><rect x="436" y="40" width="3" height="312" fill="#C9C1B4"/>'
    b += f'<rect x="454" y="40" width="130" height="312" fill="#1A1816"/><rect x="420" y="30" width="164" height="14" fill="#EEE8DF"/>'
    b += f'<line class="il-flow" x1="420" y1="290" x2="454" y2="352" stroke="{O}" stroke-width="4"/>'
    b += f'<g transform="translate(150 200)"><rect width="120" height="26" rx="4" fill="{O}"/><rect x="10" y="8" width="100" height="10" rx="2" fill="#1E1C1A"/><circle class="il-glow" cx="60" cy="13" r="4" fill="#7CE0A0"/></g>'
    return _wrap('Drawing of new skirting boards and architraves', svg(b))


def wardrobes():
    b = floorboards(352, '#3A3530', '#443E37') + skirting(352)
    b += f'<rect x="70" y="40" width="444" height="300" fill="#2A2622"/>'
    for i in range(3):
        x = 76 + i * 108
        b += f'<rect x="{x}" y="46" width="104" height="290" fill="{CREAM}"/><rect x="{x + 10}" y="56" width="84" height="270" fill="none" stroke="#C9C1B4" stroke-width="3"/><rect x="{x + (88 if i % 2 == 0 else 8)}" y="180" width="6" height="30" rx="3" fill="{O}"/>'
    b += f'<rect x="400" y="46" width="108" height="290" fill="#1E1C1A"/><rect x="404" y="52" width="100" height="6" fill="#F6C27A" class="il-glow"/>'
    b += f'<line x1="406" y1="90" x2="502" y2="90" stroke="{STEEL}" stroke-width="4"/>'
    for j, c in enumerate([O, '#5B6E7E', CREAM, '#8E6338', '#3B5C3E']):
        b += f'<path d="M{414 + j * 18} 92 l-8 10 l0 {110 + (j % 2) * 30} l16 0 l0 -{110 + (j % 2) * 30} z" fill="{c}"/>'
    b += f'<path d="M508 46 L560 30 L560 352 L508 336 Z" fill="{CREAM}"/><rect x="514" y="180" width="6" height="30" rx="3" fill="{O}"/>'
    return _wrap('Drawing of fitted wardrobes with one door open', svg(b))


def worktops():
    b = tiles(40, 90, 504, 120, 36, 18, bond=True)
    top = 'M40 210 L544 210 L584 250 L0 250 Z'
    b += f'<path d="{top}" fill="{OAK}"/><rect y="250" width="584" height="10" fill="{OAK_D}"/>'
    b += sheen(top)
    b += f'<rect y="260" width="584" height="100" fill="{UNIT}"/>' + ''.join(f'<line x1="{x}" y1="260" x2="{x}" y2="360" stroke="#1B1916" stroke-width="3"/><rect x="{x - 50}" y="270" width="22" height="4" rx="2" fill="{O}"/>' for x in range(98, 584, 97))
    b += f'<path d="M330 218 L430 218 L440 240 L320 240 Z" fill="#141311"/><path d="M400 214 L400 186 Q400 176 390 176 L382 176" fill="none" stroke="{STEEL}" stroke-width="5" stroke-linecap="round"/>'
    b += f'<line class="il-flow" x1="250" y1="210" x2="236" y2="250" stroke="{O}" stroke-width="3"/>'
    b += f'<rect y="360" width="584" height="60" fill="{FLOOR}"/>'
    return _wrap('Drawing of a new kitchen worktop', svg(b))


# ------------------------------------------------------------------ loft & roof
def roof_windows():
    cid = _id('rw')
    b = f'<path d="M0 0 L292 0 L292 70 L0 300 Z" fill="#3A3530"/><path d="M584 0 L292 0 L292 70 L584 300 Z" fill="#332F2A"/>'
    b += f'<rect y="300" width="584" height="120" fill="#3A3530"/><rect y="300" width="584" height="10" fill="{WHITE}"/>'
    for x0 in (70, 170):
        y0 = 300 - (x0 / 292) * 230
        poly = f'M{x0} {y0 - 40} L{x0 + 70} {y0 - 95} L{x0 + 70} {y0 - 15} L{x0} {y0 + 40} Z'
        b += f'<clipPath id="{cid}{x0}"><path d="{poly}"/></clipPath><path d="{poly}" fill="{SKY2}"/><g clip-path="url(#{cid}{x0})"><g class="il-drift"><ellipse cx="40" cy="{y0 - 40}" rx="40" ry="12" fill="{CREAM}" opacity=".5"/></g></g>'
        b += f'<path d="{poly}" fill="none" stroke="{WHITE}" stroke-width="6"/>'
        b += f'<path class="il-glow" d="M{x0} {y0 + 40} L{x0 + 70} {y0 - 15} L{x0 + 160} 400 L{x0 + 30} 420 Z" fill="#F6C27A" opacity=".12"/>'
    b += f'<rect x="360" y="250" width="170" height="60" rx="6" fill="{CREAM}"/><rect x="360" y="236" width="40" height="22" rx="6" fill="#C9C1B4"/><rect x="360" y="270" width="170" height="40" fill="#5B6E7E"/>'
    b += plant(330, 310)
    return _wrap('Drawing of roof windows in a loft room', svg(b, '#2A2622'))


def skylights():
    cid = _id('sl')
    b = f'<rect width="584" height="70" fill="#3A3530"/><path d="M170 70 L414 70 L384 20 L200 20 Z" fill="{WHITE}"/>'
    b += f'<clipPath id="{cid}"><path d="M186 66 L398 66 L374 26 L210 26 Z"/></clipPath><path d="M186 66 L398 66 L374 26 L210 26 Z" fill="{SKY2}"/><g clip-path="url(#{cid})"><g class="il-drift"><ellipse cx="60" cy="40" rx="40" ry="10" fill="{CREAM}" opacity=".5"/></g></g>'
    b += f'<path class="il-glow" d="M186 70 L398 70 L470 340 L114 340 Z" fill="#F6C27A" opacity=".12"/>'
    b += floorboards(340, '#3A3530', '#443E37')
    b += f'<rect x="200" y="250" width="184" height="12" rx="3" fill="{OAK}"/><rect x="214" y="262" width="8" height="78" fill="{OAK_D}"/><rect x="362" y="262" width="8" height="78" fill="{OAK_D}"/>'
    b += ''.join(f'<path d="M{x} 230 L{x} 340 M{x} 280 L{x + 26} 280 L{x + 26} 340" stroke="{CREAM}" stroke-width="5" fill="none"/>' for x in (160, 400))
    b += f'<rect x="20" y="110" width="120" height="218" fill="#1E2A33"/><rect x="24" y="114" width="56" height="210" fill="{SKY2}" opacity=".7"/><rect x="84" y="114" width="52" height="210" fill="{SKY2}" opacity=".7"/>'
    b += plant(500, 340, 1.4)
    return _wrap('Drawing of a skylight over a dining table', svg(b))


# ------------------------------------------------------------------ outside
def fencing():
    b = sky(330) + grass(330)
    for i, x in enumerate(range(0, 584, 116)):
        b += f'<rect x="{x}" y="150" width="12" height="190" fill="#3A3530"/>'
        if 230 < x < 350:
            continue
        b += ''.join(f'<rect x="{x + 12}" y="{y}" width="104" height="18" fill="{OAK if (y // 22) % 2 else "#B07C4A"}"/>' for y in range(160, 330, 22))
    b += ''.join(f'<rect x="244" y="{y}" width="104" height="18" fill="#A87444"/>' for y in range(170, 330, 22))
    b += f'<rect x="244" y="166" width="104" height="166" fill="none" stroke="#3A3530" stroke-width="4"/><rect x="330" y="236" width="14" height="10" rx="2" fill="{O}"/>'
    b += f'<path d="M260 420 L300 340 L320 340 L360 420 Z" fill="#8C857C"/>'
    b += plant(90, 350, 1.2) + plant(500, 350, 1.2)
    return _wrap('Drawing of a new garden fence and gate', svg(b))


def decking():
    b = sky(300, '#1E2433', '#5A3A1E', clouds=False)
    b += f'<rect y="240" width="584" height="60" fill="#2F4A33"/>'
    b += f'<path d="M0 300 L584 300 L584 420 L0 420 Z" fill="#8E6338"/>' + ''.join(f'<line x1="0" y1="{y}" x2="584" y2="{y}" stroke="#6E4C2A" stroke-width="3"/>' for y in range(312, 420, 14))
    b += f'<path d="M20 120 Q292 200 564 120" fill="none" stroke="#1E1C1A" stroke-width="2"/>'
    for i in range(11):
        t = i / 10; x = 20 + 544 * t; y = 120 + 4 * 80 * t * (1 - t) * 1.0
        b += f'<circle class="il-glow" style="animation-delay:{i * .25:.2f}s" cx="{x:.0f}" cy="{y + 6:.0f}" r="6" fill="#FFC870"/>'
    b += f'<rect x="200" y="250" width="180" height="14" rx="4" fill="{OAK}"/><rect x="210" y="264" width="10" height="40" fill="{OAK_D}"/><rect x="360" y="264" width="10" height="40" fill="{OAK_D}"/>'
    b += plant(80, 304, 1.5) + plant(510, 304, 1.5)
    return _wrap('Drawing of garden decking with lights', svg(b))


def sheds():
    b = sky(320) + grass(320)
    b += f'<rect x="130" y="130" width="324" height="200" fill="#2A2622"/>' + ''.join(f'<line x1="{x}" y1="130" x2="{x}" y2="330" stroke="#1E1C1A" stroke-width="3"/>' for x in range(142, 454, 14))
    b += f'<rect x="120" y="116" width="344" height="16" fill="#1E1C1A"/><rect x="124" y="104" width="336" height="14" rx="4" fill="{LEAF}"/>'
    b += f'<rect x="200" y="170" width="184" height="160" fill="#1E1C1A"/><rect x="206" y="176" width="84" height="154" fill="#F6C27A" opacity=".65" class="il-glow"/><rect x="294" y="176" width="84" height="154" fill="#F6C27A" opacity=".65" class="il-glow"/>'
    b += f'<rect x="230" y="270" width="60" height="30" rx="4" fill="{O}"/><rect x="310" y="240" width="40" height="60" fill="#5B6E7E"/>'
    b += f'<rect x="110" y="330" width="364" height="14" fill="{OAK}"/>' + plant(470, 344, 1.3)
    return _wrap('Drawing of a garden room with glass doors', svg(b))


def patios():
    b = sky(250, '#3F6E9A', '#A9C8DE', clouds=True)
    b += f'<circle class="il-glow" cx="490" cy="70" r="30" fill="#FFD27A"/>'
    b += f'<rect y="220" width="584" height="40" fill="#2F4A33"/>'
    b += f'<path d="M0 260 L584 260 L584 420 L0 420 Z" fill="#B9B1A5"/>'
    b += ''.join(f'<line x1="{292 + (x - 292) * .35:.0f}" y1="260" x2="{x}" y2="420" stroke="#9C9489" stroke-width="2"/>' for x in range(-300, 900, 120))
    b += ''.join(f'<line x1="0" y1="{y}" x2="584" y2="{y}" stroke="#9C9489" stroke-width="2"/>' for y in (284, 316, 360))
    b += f'<ellipse cx="292" cy="316" rx="60" ry="12" fill="#1E1C1A"/><rect x="288" y="316" width="8" height="60" fill="#1E1C1A"/><ellipse cx="292" cy="376" rx="30" ry="6" fill="#1E1C1A"/>'
    b += ''.join(f'<path d="M{x} 300 L{x} 380 M{x} 340 L{x + d} 340 L{x + d} 380" stroke="{O}" stroke-width="6" fill="none"/>' for x, d in ((200, -26), (384, 26)))
    b += plant(70, 300, 1.4) + plant(520, 300, 1.4)
    return _wrap('Drawing of a new patio with a table and chairs', svg(b))


def guttering():
    b = sky(420, '#3A4654', '#5B6E7E', clouds=False)
    b += f'<path d="M0 0 L584 0 L584 56 L0 56 Z" fill="#3A3530"/>' + ''.join(f'<line x1="0" y1="{y}" x2="584" y2="{y}" stroke="#2A2622" stroke-width="2"/>' for y in range(10, 56, 12))
    b += ''.join(f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y + 12}" stroke="#2A2622" stroke-width="2"/>' for y in range(0, 56, 12) for x in range((y // 12) % 2 * 20, 584, 40))
    b += bricks(0, 92, 584, 328)
    b += f'<rect x="0" y="62" width="584" height="30" rx="6" fill="{STEEL}"/><rect x="0" y="62" width="584" height="8" fill="#ADA69C"/>'
    b += f'<rect x="446" y="80" width="28" height="340" rx="6" fill="{STEEL}"/><rect x="446" y="140" width="28" height="8" fill="#6F6961"/><rect x="446" y="280" width="28" height="8" fill="#6F6961"/>'
    b += f'<line class="il-flow" x1="460" y1="90" x2="460" y2="420" stroke="{GLASS}" stroke-width="5" opacity=".7"/>'
    b += rain(20, 560, -10, 22, 80)
    return _wrap('Drawing of new guttering and a downpipe in the rain', svg(b))


# ------------------------------------------------------------------ plumbing & bathroom
def taps():
    b = tiles(0, 0, 584, 260, 40, 20, bond=True)
    b += f'<rect y="260" width="584" height="20" fill="{CREAM}"/><rect y="280" width="584" height="140" fill="{UNIT}"/>'
    b += f'<path d="M150 262 Q150 330 292 330 Q434 330 434 262 Z" fill="#ECE6DD"/><ellipse cx="292" cy="262" rx="142" ry="14" fill="#C9C1B4"/>'
    b += f'<rect x="280" y="140" width="24" height="122" rx="10" fill="#1E1C1A"/><path d="M292 150 Q292 110 252 110 L238 110" fill="none" stroke="#1E1C1A" stroke-width="20" stroke-linecap="round"/>'
    b += f'<rect x="300" y="170" width="40" height="10" rx="5" fill="#1E1C1A"/>'
    b += f'<line class="il-flow" x1="236" y1="120" x2="236" y2="262" stroke="{GLASS}" stroke-width="8" stroke-linecap="round"/><ellipse class="il-glow" cx="236" cy="266" rx="22" ry="5" fill="{GLASS}" opacity=".6"/>'
    return _wrap('Drawing of a new mixer tap running', svg(b))


def boiling_tap():
    b = tiles(0, 0, 584, 230, 40, 20, fill='#2F3B44', line='#3A4852', bond=True)
    b += f'<rect y="222" width="584" height="20" fill="{OAK}"/><rect y="242" width="584" height="178" fill="{UNIT}"/>'
    # sink
    b += f'<path d="M150 222 L150 250 Q150 262 162 262 L330 262 Q342 262 342 250 L342 222 Z" fill="#B9C0C6"/><rect x="146" y="218" width="200" height="6" rx="3" fill="#D7DCE0"/>'
    # tap with steam
    b += f'<rect x="300" y="110" width="16" height="110" rx="7" fill="{STEEL}"/><path d="M308 118 Q308 78 266 78 L250 78" fill="none" stroke="{STEEL}" stroke-width="14" stroke-linecap="round"/>'
    b += f'<rect x="316" y="150" width="30" height="10" rx="5" fill="{O}"/><rect x="316" y="182" width="24" height="9" rx="4.5" fill="{STEEL}"/>'
    b += f'<line class="il-flow" x1="250" y1="88" x2="250" y2="236" stroke="#E9F3FA" stroke-width="6" stroke-linecap="round" opacity=".85"/>'
    b += steam([230, 250, 270], 150) + steam([240, 262], 110)
    # cupboard cut away
    b += f'<rect x="120" y="262" width="300" height="146" rx="6" fill="#141311"/>'
    b += f'<rect x="150" y="290" width="70" height="106" rx="18" fill="#3A3530"/><rect class="il-glow" x="160" y="318" width="50" height="8" rx="4" fill="{O}"/><text x="185" y="356" text-anchor="middle" font-family="sans-serif" font-size="13" font-weight="800" fill="#F4EFE6">100°</text>'
    b += f'<rect x="250" y="300" width="34" height="96" rx="12" fill="{GLASS}"/><rect x="250" y="300" width="34" height="18" rx="8" fill="#6E9FC2"/>'
    b += f'<path d="M185 290 L185 272 L300 272 L300 262 M267 300 L267 280 L292 280 L292 262" fill="none" stroke="#C9A86A" stroke-width="5" stroke-linejoin="round"/>'
    b += f'<rect x="340" y="300" width="50" height="34" rx="5" fill="#E6E0D7"/><rect x="362" y="305" width="6" height="10" rx="1.5" fill="#1E1C1A"/><rect x="350" y="320" width="11" height="6" rx="1.5" fill="#1E1C1A"/><rect x="369" y="320" width="11" height="6" rx="1.5" fill="#1E1C1A"/>'
    b += f'<path d="M365 334 Q365 380 220 380" fill="none" stroke="#1E1C1A" stroke-width="4"/>'
    # mug
    b += f'<rect x="420" y="176" width="44" height="46" rx="6" fill="{CREAM}"/><path d="M464 186 q18 0 18 14 q0 14 -18 14" fill="none" stroke="{CREAM}" stroke-width="6"/>' + steam([432, 450], 170)
    # sparkling glass and CO2 bottle
    b += f'<path d="M490 168 L530 168 L525 222 L495 222 Z" fill="{GLASS}" opacity=".55"/><path d="M490 168 L530 168" stroke="#E9F3FA" stroke-width="2"/>'
    b += ''.join(f'<circle class="il-fizz" style="animation-delay:{d}s" cx="{x}" cy="{y}" r="2.4" fill="#fff"/>' for x, y, d in ((500, 210, 0), (510, 196, .5), (518, 206, 1), (506, 184, 1.5), (515, 178, 2)))
    b += f'<rect x="300" y="330" width="22" height="66" rx="10" fill="#5B6670"/><rect x="304" y="322" width="14" height="10" rx="3" fill="#3A4148"/><text x="311" y="370" text-anchor="middle" font-family="sans-serif" font-size="9" font-weight="800" fill="#E9F3FA" transform="rotate(-90 311 366)">CO2</text>'
    return _wrap('Drawing of a boiling and sparkling water tap, with its tank, filter and CO2 bottle in the cupboard under the sink', svg(b))


def shop_front():
    b = sky(150, clouds=True)
    b += bricks(0, 40, 584, 300)
    b += f'<rect x="40" y="70" width="504" height="64" rx="4" fill="#141414"/><rect x="40" y="128" width="504" height="6" fill="{O}"/>'
    b += f'<text x="292" y="114" text-anchor="middle" font-family="sans-serif" font-size="34" font-weight="800" fill="{CREAM}">We Fitt<tspan fill="{O}">…</tspan></text>'
    b += f'<rect x="40" y="134" width="504" height="206" fill="#141414"/>'
    # window with things we fit
    b += f'<rect x="56" y="150" width="300" height="176" rx="3" fill="#2A3A44"/><line x1="206" y1="150" x2="206" y2="326" stroke="#141414" stroke-width="6"/>'
    b += f'<rect x="80" y="200" width="16" height="70" rx="7" fill="{STEEL}"/><path d="M88 206 Q88 180 112 180 L120 180" fill="none" stroke="{STEEL}" stroke-width="10" stroke-linecap="round"/><rect x="66" y="270" width="80" height="8" fill="{OAK}"/>'
    b += f'<rect x="146" y="186" width="44" height="92" rx="2" fill="{OAK}"/><circle cx="182" cy="234" r="3" fill="{O}"/>'
    b += f'<path d="M230 300 L230 240 Q230 222 250 222 L300 222 Q320 222 320 240 L320 300 Z" fill="#F4F0EA"/><rect x="222" y="296" width="106" height="12" rx="4" fill="#E6E0D7"/>'
    b += f'<rect x="252" y="170" width="46" height="40" rx="4" fill="{O}" class="il-glow"/><text x="275" y="196" text-anchor="middle" font-family="sans-serif" font-size="13" font-weight="800" fill="#141414">OPEN</text>'
    b += sheen('M56 150 L356 150 L356 326 L56 326 Z')
    # door
    b += f'<rect x="380" y="150" width="148" height="190" fill="#1E1C1A"/><rect x="394" y="162" width="120" height="178" fill="{O}"/><rect x="408" y="176" width="92" height="96" rx="3" fill="#2A3A44"/><circle cx="500" cy="300" r="5" fill="#141414"/>'
    b += f'<text x="454" y="232" text-anchor="middle" font-family="sans-serif" font-size="15" font-weight="800" fill="{CREAM}">287</text>'
    b += f'<rect y="340" width="584" height="80" fill="#4A453F"/><rect y="340" width="584" height="8" fill="#5A544D"/>'
    b += plant(30, 344, 1.1) + plant(556, 344, 1.1)
    return _wrap('Drawing of the We Fitt shop front at 287 Munster Road', svg(b))


def toilets():
    b = tiles(0, 0, 584, 340, 40, 20, fill='#3A4A42', line='#2E3B34', bond=True)
    b += f'<rect x="170" y="60" width="244" height="190" fill="{CREAM}"/>'
    b += f'<rect x="252" y="100" width="80" height="54" rx="6" fill="#ECE6DD" stroke="#C9C1B4" stroke-width="2"/><rect class="il-ring" x="262" y="112" width="28" height="30" rx="4" fill="{O}"/><rect x="294" y="112" width="28" height="30" rx="4" fill="#C9C1B4"/>'
    b += f'<path d="M210 250 L374 250 L374 286 Q374 330 292 330 Q210 330 210 286 Z" fill="#F4F0EA"/><rect x="204" y="244" width="176" height="12" rx="6" fill="#E6E0D7"/>'
    b += floorboards(340, '#2A2622', '#34302B')
    b += f'<rect x="470" y="200" width="10" height="40" fill="{STEEL}"/><rect x="460" y="230" width="34" height="34" rx="16" fill="{CREAM}"/>' + plant(110, 340, 1.4)
    return _wrap('Drawing of a wall-hung toilet', svg(b))


def showers():
    b = tiles(0, 0, 584, 340, 40, 20, fill='#33302C', line='#423E39', bond=True)
    b += f'<line x1="300" y1="0" x2="300" y2="40" stroke="{STEEL}" stroke-width="6"/><rect x="250" y="40" width="100" height="10" rx="5" fill="{STEEL}"/>'
    b += rain(258, 342, 54, 16, 270)
    b += f'<rect x="200" y="320" width="200" height="20" fill="{CREAM}"/>'
    b += f'<rect x="410" y="60" width="10" height="280" fill="{STEEL}"/><rect x="420" y="60" width="150" height="280" fill="{GLASS}" opacity=".18"/><line x1="440" y1="80" x2="470" y2="200" stroke="#fff" stroke-opacity=".3" stroke-width="6"/>'
    b += f'<rect x="60" y="150" width="90" height="60" fill="#1E1C1A"/><rect x="70" y="170" width="16" height="40" rx="3" fill="{O}"/><rect x="92" y="180" width="14" height="30" rx="3" fill="{CREAM}"/><rect x="112" y="166" width="16" height="44" rx="3" fill="#5B6E7E"/>'
    b += floorboards(340, '#2A2622', '#34302B') + steam([250, 300, 350], 120)
    return _wrap('Drawing of a walk-in shower running', svg(b))


def basins():
    b = tiles(0, 0, 584, 330, 40, 20, fill='#3A4A42', line='#2E3B34', bond=True)
    b += f'<circle cx="292" cy="110" r="70" fill="#5B6E7E"/><circle cx="292" cy="110" r="64" fill="#7D93A3"/><line x1="250" y1="70" x2="300" y2="150" stroke="#fff" stroke-opacity=".25" stroke-width="8"/>'
    b += f'<rect x="170" y="220" width="244" height="16" fill="{CREAM}"/><path d="M230 220 Q230 206 292 206 Q354 206 354 220 Z" fill="#F4F0EA"/>'
    b += f'<rect x="286" y="180" width="10" height="40" rx="4" fill="#1E1C1A"/><path d="M291 186 L270 186" stroke="#1E1C1A" stroke-width="8" stroke-linecap="round"/><circle class="il-drip" cx="268" cy="196" r="3" fill="{GLASS}"/>'
    b += f'<rect x="176" y="236" width="232" height="104" fill="{OAK}"/><line x1="176" y1="288" x2="408" y2="288" stroke="{OAK_D}" stroke-width="3"/><rect x="272" y="256" width="40" height="5" rx="2" fill="{O}"/><rect x="272" y="306" width="40" height="5" rx="2" fill="{O}"/>'
    b += floorboards(340, '#2A2622', '#34302B') + plant(470, 340, 1.4)
    return _wrap('Drawing of a basin on a vanity unit', svg(b))


def radiators():
    b = f'<rect x="200" y="30" width="184" height="150" fill="#3A3530"/><rect x="208" y="38" width="168" height="134" fill="{SKY2}" opacity=".7"/><line x1="292" y1="38" x2="292" y2="172" stroke="#3A3530" stroke-width="6"/><rect x="194" y="178" width="196" height="10" fill="{WHITE}"/>'
    b += f'<rect x="180" y="220" width="224" height="100" rx="6" fill="#2C2A28"/>' + ''.join(f'<rect x="{x}" y="222" width="12" height="96" rx="6" fill="#4A453F"/>' for x in range(186, 400, 16))
    b += steam([210, 250, 290, 330, 370], 214, O)
    b += f'<rect x="470" y="150" width="8" height="180" fill="{STEEL}"/><rect x="540" y="150" width="8" height="180" fill="{STEEL}"/>' + ''.join(f'<rect x="470" y="{y}" width="78" height="6" rx="3" fill="{STEEL}"/>' for y in range(160, 330, 22))
    b += f'<rect x="480" y="168" width="58" height="80" rx="4" fill="{O}" opacity=".9"/>'
    b += floorboards() + skirting()
    return _wrap('Drawing of a column radiator and a towel rail', svg(b))


def mirrors():
    cid = _id('mr')
    b = tiles(0, 0, 584, 330, 40, 20, fill='#33302C', line='#423E39', bond=True)
    b += f'<rect class="il-glow" x="152" y="36" width="280" height="200" rx="14" fill="#FFC870" opacity=".55"/>'
    b += f'<rect x="164" y="46" width="256" height="180" rx="8" fill="#7D93A3"/><line x1="292" y1="46" x2="292" y2="226" stroke="#5B6E7E" stroke-width="3"/>'
    b += sheen('M164 46 L420 46 L420 226 L164 226 Z')
    b += f'<rect x="170" y="250" width="244" height="16" fill="{CREAM}"/><path d="M230 250 Q230 236 292 236 Q354 236 354 250 Z" fill="#F4F0EA"/><rect x="176" y="266" width="232" height="74" fill="{UNIT}"/>'
    b += floorboards(340, '#2A2622', '#34302B')
    return _wrap('Drawing of a lit mirror cabinet', svg(b))


def appliances():
    b = tiles(0, 60, 584, 150, 36, 18, bond=True)
    b += f'<rect y="210" width="584" height="12" fill="{OAK}"/><rect y="222" width="584" height="118" fill="{UNIT}"/>'
    b += ''.join(f'<line x1="{x}" y1="222" x2="{x}" y2="340" stroke="#1B1916" stroke-width="3"/>' for x in (116, 232, 348, 464))
    b += f'<rect x="120" y="226" width="108" height="112" rx="4" fill="#ECE6DD"/><circle cx="174" cy="286" r="36" fill="#5B6E7E" stroke="#C9C1B4" stroke-width="6"/>'
    b += f'<g class="il-spin"><circle cx="174" cy="286" r="26" fill="#3A4A56"/><circle cx="160" cy="278" r="8" fill="{O}"/><circle cx="186" cy="296" r="9" fill="{CREAM}"/><circle cx="182" cy="272" r="6" fill="#8E6338"/></g>'
    b += f'<rect x="130" y="232" width="40" height="8" rx="2" fill="#1E1C1A"/><circle class="il-glow" cx="214" cy="236" r="3" fill="{O}"/>'
    b += f'<rect x="236" y="226" width="108" height="112" rx="4" fill="#9C958B"/><rect x="246" y="234" width="88" height="6" rx="2" fill="#1E1C1A"/><circle class="il-glow" cx="326" cy="237" r="2.5" fill="#7CE0A0"/>'
    b += f'<rect x="480" y="20" width="96" height="320" rx="4" fill="#ADA69C"/><line x1="480" y1="140" x2="576" y2="140" stroke="#8C857C" stroke-width="3"/><rect x="488" y="60" width="5" height="50" rx="2" fill="#6F6961"/><rect x="488" y="160" width="5" height="60" rx="2" fill="#6F6961"/>'
    b += f'<rect y="340" width="584" height="80" fill="{FLOOR}"/>'
    return _wrap('Drawing of a washing machine and dishwasher fitted in a kitchen', svg(b))


# ------------------------------------------------------------------ floors, walls, tiling
def tiling():
    b = f'<rect width="584" height="420" fill="#4A453F"/>' + ''.join(f'<path d="M{x} 0 q8 10 0 20 q-8 10 0 20" stroke="#5A544C" fill="none"/>' for x in range(320, 584, 18))
    i = 0
    for r in range(10):
        off = 0 if r % 2 else 30
        for c in range(-1, 6):
            x = c * 60 + off; y = 380 - r * 32
            if x > 330 - r * 8:
                continue
            b += f'<rect class="il-pop" style="animation-delay:{i * .03:.2f}s" x="{x + 2}" y="{y + 2}" width="56" height="28" rx="2" fill="{CREAM if (r + c) % 5 else "#E8DCCB"}"/>'
            i += 1
    b += f'<g transform="translate(400 260) rotate(-25)"><rect width="120" height="50" rx="4" fill="{STEEL}"/><path d="M0 50 l10 10 l10 -10 l10 10 l10 -10 l10 10 l10 -10 l10 10 l10 -10 l10 10 l10 -10 l10 10 l10 -10" stroke="{STEEL}" stroke-width="4" fill="none"/><rect x="40" y="-40" width="40" height="44" rx="6" fill="{O}"/></g>'
    return _wrap('Drawing of wall tiles being laid', svg(b))


def flooring():
    b = f'<rect width="584" height="230" fill="{WALL}"/><rect y="218" width="584" height="12" fill="{WHITE}"/>'
    b += f'<path d="M0 230 L584 230 L584 420 L0 420 Z" fill="#5B6E7E"/>'
    i = 0
    for r, y in enumerate(range(230, 420, 24)):
        w = 24 + r * 3
        for c in range(0, 20):
            x = c * 90 - (r % 3) * 30
            if c > 3 + r:
                break
            b += f'<rect class="il-pop" style="animation-delay:{i * .04:.2f}s" x="{x}" y="{y}" width="88" height="22" fill="{OAK if (r + c) % 3 else "#B07C4A"}"/>'
            i += 1
    b += plant(520, 228, 1.3)
    return _wrap('Drawing of a wooden floor being laid', svg(b))


def stud_walls():
    b = floorboards(352, '#3A3530', '#443E37')
    b += f'<rect x="40" y="40" width="504" height="14" fill="{OAK}"/><rect x="40" y="338" width="504" height="14" fill="{OAK}"/>'
    for x in range(40, 545, 60):
        b += f'<rect x="{x}" y="40" width="12" height="312" fill="{OAK}"/>'
    for x in range(52, 520, 60):
        b += f'<rect x="{x}" y="190" width="48" height="10" fill="{OAK_D}"/>'
    for x in (292, 352, 412):
        b += f'<rect x="{x + 12}" y="54" width="48" height="284" fill="#E8C07A" opacity=".55"/>' + ''.join(f'<path d="M{x + 14} {y} q11 8 22 0 t22 0" stroke="#C99A5A" fill="none"/>' for y in range(64, 330, 16))
    b += ''.join(f'<rect class="il-pop" style="animation-delay:{k * .25}s" x="{40 + k * 60}" y="40" width="{72 if k < 3 else 60}" height="312" fill="#D9D4CC"/>' for k in range(4))
    b += f'<rect x="472" y="140" width="60" height="212" fill="#1A1816"/><rect x="472" y="130" width="72" height="12" fill="{OAK_D}"/>'
    return _wrap('Drawing of a stud wall being built and boarded', svg(b))


def plastering():
    b = f'<rect width="584" height="420" fill="#6B6259"/>' + ''.join(f'<circle cx="{(i * 97) % 584}" cy="{(i * 53) % 330}" r="{8 + i % 12}" fill="#5A524A"/>' for i in range(30))
    fresh = 'M0 0 L360 0 Q330 160 380 330 L0 330 Z'
    b += f'<path d="{fresh}" fill="#C99A86"/>' + sheen(fresh)
    b += floorboards(330, '#3A3530', '#443E37')
    b += f'<g transform="translate(330 150) rotate(-15)"><rect width="140" height="40" rx="6" fill="{STEEL}"/><rect x="50" y="-36" width="40" height="40" rx="6" fill="{O}"/></g>'
    b += f'<rect x="440" y="280" width="80" height="70" rx="8" fill="{O}"/><rect x="440" y="280" width="80" height="12" fill="#C25A00"/>'
    return _wrap('Drawing of a wall being re-plastered', svg(b))


# ------------------------------------------------------------------ electrics
def sockets():
    b = floorboards() + skirting()
    b += f'<rect x="200" y="200" width="184" height="96" rx="10" fill="{CREAM}"/>' + ''.join(
        f'<rect x="{x}" y="226" width="40" height="44" rx="6" fill="#E6E0D7"/><rect x="{x + 17}" y="232" width="6" height="12" fill="#1E1C1A"/><rect x="{x + 6}" y="252" width="8" height="10" fill="#1E1C1A"/><rect x="{x + 26}" y="252" width="8" height="10" fill="#1E1C1A"/>' for x in (216, 328))
    b += f'<rect x="274" y="226" width="36" height="10" rx="3" fill="#1E1C1A"/><rect x="274" y="244" width="36" height="10" rx="3" fill="{O}"/><circle class="il-glow" cx="292" cy="266" r="4" fill="{O}"/>'
    b += f'<path d="M348 270 C 348 330, 430 330, 460 300 L460 180" fill="none" stroke="#1E1C1A" stroke-width="5"/>'
    b += f'<path d="M430 150 L490 150 L470 110 L450 110 Z" fill="{O}"/><rect x="456" y="150" width="8" height="40" fill="#1E1C1A"/><ellipse class="il-glow" cx="460" cy="160" rx="70" ry="30" fill="#FFC870" opacity=".25"/>'
    b += f'<rect x="90" y="150" width="50" height="76" rx="8" fill="{CREAM}"/><rect x="104" y="170" width="22" height="34" rx="4" fill="#E6E0D7"/>'
    return _wrap('Drawing of a new double socket with USB', svg(b))


def downlights():
    b = f'<rect width="584" height="40" fill="#3A3530"/>'
    for i, x in enumerate((90, 230, 370, 510)):
        b += f'<ellipse cx="{x}" cy="40" rx="18" ry="5" fill="#FFF2D0"/><path class="il-glow" style="animation-delay:{i * .5}s" d="M{x - 16} 42 L{x + 16} 42 L{x + 80} 340 L{x - 80} 340 Z" fill="#FFC870" opacity=".14"/>'
    b += floorboards() + skirting()
    b += f'<rect x="150" y="250" width="280" height="70" rx="12" fill="#5B6E7E"/><rect x="150" y="220" width="280" height="44" rx="12" fill="#6E8292"/><rect x="140" y="250" width="24" height="70" rx="8" fill="#4E606E"/><rect x="416" y="250" width="24" height="70" rx="8" fill="#4E606E"/>'
    b += f'<rect x="230" y="236" width="44" height="30" rx="6" fill="{O}"/>' + plant(520, 340, 1.4)
    return _wrap('Drawing of LED downlights in a living room', svg(b))


def extractor_fans():
    b = tiles(0, 0, 584, 340, 40, 20, fill='#33302C', line='#423E39', bond=True)
    b += f'<circle cx="400" cy="110" r="66" fill="{CREAM}"/><circle cx="400" cy="110" r="52" fill="#E6E0D7"/>'
    b += f'<g class="il-spin">' + ''.join(f'<ellipse cx="400" cy="84" rx="10" ry="24" fill="#B9B1A5" transform="rotate({a} 400 110)"/>' for a in (0, 72, 144, 216, 288)) + '</g>'
    b += f'<circle cx="400" cy="110" r="8" fill="{O}"/>'
    b += ''.join(f'<path class="il-suck" style="animation-delay:{i * .6:.1f}s" d="M{120 + i * 40} 300 q20 -40 60 -60 q40 -20 90 -50" fill="none" stroke="{CREAM}" stroke-width="3" stroke-linecap="round" stroke-dasharray="12 10"/>' for i in range(3))
    b += f'<rect x="60" y="300" width="200" height="40" fill="{CREAM}"/>' + floorboards(340, '#2A2622', '#34302B')
    return _wrap('Drawing of a bathroom extractor fan clearing steam', svg(b))


# ------------------------------------------------------------------ the big jobs + others
def bathroom():
    b = tiles(0, 0, 584, 330, 40, 20, fill='#3A4A42', line='#2E3B34', bond=True)
    b += f'<rect x="30" y="230" width="300" height="100" rx="10" fill="#F4F0EA"/><rect x="30" y="226" width="300" height="14" rx="7" fill="#E6E0D7"/>'
    b += f'<path d="M80 226 L80 180 Q80 168 92 168 L100 168" fill="none" stroke="#1E1C1A" stroke-width="7" stroke-linecap="round"/>'
    b += steam([140, 190, 240], 220)
    b += f'<rect x="250" y="60" width="8" height="166" fill="{STEEL}"/><rect x="258" y="60" width="70" height="166" fill="{GLASS}" opacity=".16"/>'
    b += f'<rect x="380" y="200" width="150" height="14" fill="{CREAM}"/><rect x="386" y="214" width="138" height="80" fill="{OAK}"/><rect x="440" y="240" width="30" height="5" rx="2" fill="{O}"/><rect x="451" y="168" width="8" height="32" rx="3" fill="#1E1C1A"/>'
    b += f'<rect class="il-glow" x="394" y="40" width="122" height="110" rx="55" fill="#FFC870" opacity=".4"/><rect x="400" y="46" width="110" height="98" rx="49" fill="#7D93A3"/>'
    b += floorboards(330, '#2A2622', '#34302B') + plant(555, 330, 1.2)
    return _wrap('Drawing of a new bathroom', svg(b))


def ensuite():
    b = f'<rect width="300" height="340" fill="{WALL}"/>' + tiles(300, 0, 284, 340, 36, 18, fill='#33302C', line='#423E39', bond=True)
    b += f'<rect x="292" y="0" width="16" height="340" fill="{WHITE}"/>'
    b += f'<rect x="20" y="250" width="200" height="60" rx="8" fill="{CREAM}"/><rect x="20" y="236" width="200" height="22" rx="8" fill="#E6E0D7"/><rect x="20" y="268" width="200" height="40" fill="#5B6E7E"/><rect x="10" y="170" width="20" height="140" rx="6" fill="{OAK}"/>'
    b += f'<rect x="232" y="250" width="44" height="50" fill="{OAK}"/><path d="M240 220 L268 220 L262 200 L246 200 Z" fill="{O}"/><ellipse class="il-glow" cx="254" cy="214" rx="40" ry="20" fill="#FFC870" opacity=".25"/>'
    b += f'<line x1="440" y1="0" x2="440" y2="40" stroke="{STEEL}" stroke-width="6"/><rect x="400" y="40" width="80" height="9" rx="4" fill="{STEEL}"/>' + rain(406, 474, 52, 12, 260)
    b += f'<rect x="316" y="50" width="8" height="290" fill="{STEEL}"/><rect x="324" y="50" width="70" height="290" fill="{GLASS}" opacity=".16"/>'
    b += floorboards(340, '#2A2622', '#34302B')
    return _wrap('Drawing of a bedroom with an en-suite shower room', svg(b))


def bin_store():
    b = sky(330) + grass(330)
    b += f'<rect x="60" y="150" width="464" height="190" fill="#2A2622"/>'
    b += f'<rect x="50" y="132" width="484" height="20" fill="#1E1C1A"/><rect x="56" y="118" width="472" height="16" rx="6" fill="{LEAF}"/>'
    b += ''.join(f'<circle class="il-pop" style="animation-delay:{i * .05:.2f}s" cx="{70 + i * 17}" cy="{116 - (i % 3) * 3}" r="{6 + i % 3}" fill="{[LEAF2, "#A3C96B", "#C77DA0"][i % 3]}"/>' for i in range(27))
    b += f'<rect x="70" y="160" width="200" height="176" fill="#141311"/>'
    for cx in (120, 220):
        b += f'<circle cx="{cx}" cy="290" r="34" fill="none" stroke="#1E1C1A" stroke-width="6"/><circle cx="{cx}" cy="290" r="34" fill="none" stroke="#3A3530" stroke-width="2"/>'
    b += f'<path d="M120 290 L160 250 L210 250 L220 290 M160 250 L170 290 L120 290 M210 250 L205 230 M155 245 L150 232" stroke="{O}" stroke-width="5" fill="none" stroke-linejoin="round"/>'
    for x in (280, 400):
        b += f'<rect x="{x}" y="160" width="114" height="176" fill="{OAK}"/>' + ''.join(f'<line x1="{x + 4}" y1="{y}" x2="{x + 110}" y2="{y}" stroke="{OAK_D}" stroke-width="3"/>' for y in range(172, 336, 14)) + f'<rect x="{x + 96}" y="240" width="6" height="22" rx="3" fill="{O}"/>'
    b += f'<rect x="56" y="336" width="472" height="10" fill="#8C857C"/>'
    return _wrap('Drawing of a bike and bin store with a living sedum roof', svg(b))


def shop_map():
    b = f'<rect width="584" height="420" fill="#1E1C1A"/>'
    for i in range(9):
        y = 20 + i * 48
        b += f'<line x1="0" y1="{y}" x2="584" y2="{y + 30}" stroke="#2E2A25" stroke-width="10"/>'
    for x in (90, 440, 540):
        b += f'<line x1="{x}" y1="0" x2="{x - 30}" y2="420" stroke="#2E2A25" stroke-width="10"/>'
    b += f'<path d="M300 -10 C 290 120, 320 260, 300 430" stroke="#4A453F" stroke-width="22" fill="none"/><path d="M300 -10 C 290 120, 320 260, 300 430" stroke="{O}" stroke-width="3" fill="none" stroke-dasharray="14 12" class="il-flow"/>'
    b += f'<text x="318" y="96" font-family="sans-serif" font-size="15" font-weight="700" fill="{CREAM}" transform="rotate(84 318 96)">MUNSTER ROAD</text>'
    b += f'<circle class="il-ring" cx="306" cy="232" r="26" fill="{O}" opacity=".25"/><path d="M306 250 C 294 236, 288 228, 288 218 A18 18 0 0 1 324 218 C 324 228, 318 236, 306 250 Z" fill="{O}"/><circle cx="306" cy="218" r="7" fill="#1E1C1A"/>'
    b += f'<g transform="translate(340 196)"><rect width="200" height="58" rx="10" fill="{CREAM}"/><text x="14" y="25" font-family="sans-serif" font-size="16" font-weight="800" fill="#1E1C1A">We Fitt…</text><text x="14" y="45" font-family="sans-serif" font-size="13" fill="#3A3530">287 Munster Road, SW6 6BW</text></g>'
    return _wrap('Drawn map showing the We Fitt shop on Munster Road', svg(b))


MORE = {
    'doors-joinery/internal-door-fitting': internal_doors,
    'doors-joinery/external-door-fitting': external_doors,
    'doors-joinery/skirting-architraves': skirting_arch,
    'doors-joinery/fitted-wardrobes': wardrobes,
    'doors-joinery/worktop-fitting': worktops,
    'loft-windows/roof-window-fitting': roof_windows,
    'loft-windows/skylights': skylights,
    'outside/fencing-gates': fencing,
    'outside/decking': decking,
    'outside/sheds-summer-houses': sheds,
    'outside/patios': patios,
    'outside/guttering': guttering,
    'plumbing-fittings/tap-fitting': taps,
    'plumbing-fittings/boiling-water-taps': boiling_tap,
    'shop': shop_front,
    'plumbing-fittings/toilet-fitting': toilets,
    'plumbing-fittings/shower-fitting': showers,
    'plumbing-fittings/basins-sinks': basins,
    'plumbing-fittings/radiators-towel-rails': radiators,
    'plumbing-fittings/mirrors-cabinets': mirrors,
    'plumbing-fittings/appliance-fitting': appliances,
    'floors-walls-tiling/tiling': tiling,
    'floors-walls-tiling/flooring': flooring,
    'floors-walls-tiling/stud-walls': stud_walls,
    'floors-walls-tiling/plastering': plastering,
    'electrics/sockets': sockets,
    'electrics/downlights': downlights,
    'electrics/extractor-fans': extractor_fans,
    'bathroom': bathroom,
    'ensuite': ensuite,
    'bin-store': bin_store,
    'map': __import__('shop_map').shop_map,
}

# one picture for each category page (different from the pages under it where possible)
CATS = {
    'doors-joinery': external_doors,
    'loft-windows': roof_windows,
    'outside': decking,
    'plumbing-fittings': taps,
    'floors-walls-tiling': tiling,
    'electrics': downlights,
}

CSS_MORE = '''
.il-drift{animation:ildrift 22s linear infinite}
@keyframes ildrift{from{transform:translateX(-140px)}to{transform:translateX(640px)}}
.il-spin{transform-box:fill-box;transform-origin:center;animation:ilspin 1.4s linear infinite}
@keyframes ilspin{to{transform:rotate(360deg)}}
.il-rain{animation:ilrain 1.1s linear infinite;opacity:0}
@keyframes ilrain{0%{transform:translateY(0);opacity:0}15%{opacity:.9}100%{transform:translateY(var(--d,120px));opacity:0}}
.il-swing{transform-box:fill-box;transform-origin:left center;animation:ilswing 5s ease-in-out infinite}
@keyframes ilswing{0%,25%{transform:scaleX(1)}50%,75%{transform:scaleX(.3)}100%{transform:scaleX(1)}}
.il-sheen{animation:ilsheen 4s ease-in-out infinite}
@keyframes ilsheen{0%{transform:skewX(-20deg) translateX(0)}100%{transform:skewX(-20deg) translateX(820px)}}
.il-suck{animation:ilflow 1.2s linear infinite;opacity:.6}
@media(prefers-reduced-motion:reduce){.il-drift,.il-spin,.il-rain,.il-swing,.il-sheen,.il-suck{animation:none}.il-rain{opacity:.6}}
'''
