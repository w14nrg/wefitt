"""Drawn pictures for pages that don't have a photo yet.
Same look as the little house: dark background, warm neutrals, orange highlights, small animations."""

O = '#FF7900'      # brand orange
CREAM = '#F2EEE8'
OAK = '#C08A55'
OAK_D = '#8E6338'
WALL = '#24211D'
FLOOR = '#2E2A25'
UNIT = '#3A3530'
UNIT_L = '#48423B'
STEEL = '#8C857C'


def _wrap(label, svg):
    return f'<div class="illus" role="img" aria-label="{label}">{svg}</div>'


def kitchen():
    doors = ''
    for i, x in enumerate([62, 124, 186, 342, 404, 466]):
        doors += f'<rect x="{x}" y="270" width="56" height="70" rx="3" fill="{UNIT}" stroke="#1B1916" stroke-width="2"/>'
        doors += f'<rect x="{x + 18}" y="278" width="20" height="4" rx="2" fill="{O}"/>'
    wall_units = ''
    for x in [62, 124, 186, 342, 404, 466]:
        wall_units += f'<rect x="{x}" y="70" width="56" height="84" rx="3" fill="{UNIT_L}" stroke="#1B1916" stroke-width="2"/>'
        wall_units += f'<rect x="{x + 18}" y="142" width="20" height="4" rx="2" fill="{O}"/>'
    tiles = ''.join(f'<line x1="56" y1="{y}" x2="528" y2="{y}" stroke="#3A3530" stroke-width="1"/>' for y in range(184, 250, 16))
    tiles += ''.join(f'<line x1="{x}" y1="176" x2="{x}" y2="252" stroke="#3A3530" stroke-width="1"/>' for x in range(72, 528, 32))
    lights = ''
    for i, x in enumerate([180, 300, 420]):
        lights += (f'<line x1="{x}" y1="0" x2="{x}" y2="34" stroke="#6B6259" stroke-width="2"/>'
                   f'<path d="M{x - 16} 50 L{x - 9} 34 L{x + 9} 34 L{x + 16} 50 Z" fill="{UNIT_L}"/>'
                   f'<ellipse class="il-glow" style="animation-delay:{i * .4}s" cx="{x}" cy="56" rx="26" ry="10" fill="{O}" opacity=".7"/>')
    steam = ''.join(f'<path class="il-steam" style="animation-delay:{d}s" d="M{x} 236 q-6 -10 0 -20 q6 -10 0 -20" fill="none" stroke="{CREAM}" stroke-width="3" stroke-linecap="round"/>'
                    for x, d in [(282, 0), (296, .7), (310, 1.4)])
    svg = f'''<svg viewBox="0 0 584 420" xmlns="http://www.w3.org/2000/svg">
<rect width="584" height="420" fill="{WALL}"/>
<rect y="340" width="584" height="80" fill="{FLOOR}"/>
{''.join(f'<line x1="{x}" y1="340" x2="{x - 60}" y2="420" stroke="#36312B" stroke-width="2"/>' for x in range(40, 700, 70))}
<rect x="56" y="176" width="472" height="76" fill="#2C2824"/>{tiles}
{wall_units}
<path d="M254 70 L330 70 L344 150 L240 150 Z" fill="{STEEL}"/><rect x="236" y="150" width="112" height="8" fill="#6F6961"/>
{lights}
<rect x="48" y="252" width="488" height="14" rx="3" fill="{OAK}"/><rect x="48" y="263" width="488" height="4" fill="{OAK_D}"/>
{doors}
<rect x="250" y="270" width="84" height="70" rx="3" fill="#1E1C1A" stroke="#4A453F" stroke-width="2"/>
<rect x="258" y="290" width="68" height="40" rx="3" fill="#2A2622"/><rect class="il-glow" x="262" y="294" width="60" height="32" rx="2" fill="{O}" opacity=".35"/>
<text x="292" y="285" text-anchor="middle" font-family="monospace" font-size="9" fill="{O}">12:00</text>
<rect x="258" y="246" width="68" height="6" rx="2" fill="#1E1C1A"/>
<ellipse cx="296" cy="244" rx="24" ry="5" fill="#57514A"/><rect x="274" y="228" width="44" height="16" rx="3" fill="#6F6961"/><rect x="318" y="232" width="18" height="4" rx="2" fill="#6F6961"/>
{steam}
<ellipse cx="420" cy="254" rx="34" ry="5" fill="#141311"/>
<path d="M444 252 L444 214 Q444 202 432 202 L424 202 Q416 202 416 212 L416 218" fill="none" stroke="{STEEL}" stroke-width="5" stroke-linecap="round"/>
<circle class="il-drip" cx="416" cy="224" r="3" fill="#9CC9E8"/>
<rect x="76" y="230" width="22" height="22" rx="3" fill="{O}"/><circle cx="80" cy="222" r="9" fill="#5E8C5A"/><circle cx="92" cy="218" r="10" fill="#6FA368"/><circle cx="86" cy="210" r="8" fill="#5E8C5A"/>
</svg>'''
    return _wrap('Drawing of a fitted kitchen', svg)


def staircase():
    n, sx, sy, run, rise = 10, 70, 372, 34, 24
    steps = ''
    for i in range(n):
        x = sx + i * run; y = sy - (i + 1) * rise
        steps += f'<rect x="{x}" y="{y}" width="{run + 2}" height="{rise}" fill="{CREAM}" opacity=".92"/>'
        steps += f'<rect x="{x - 4}" y="{y - 4}" width="{run + 8}" height="6" rx="2" fill="{OAK}"/>'
        steps += f'<rect x="{x + 6}" y="{y - 2}" width="{run - 10}" height="{rise}" fill="{O}" opacity=".85"/>'
    top_x = sx + n * run; top_y = sy - n * rise
    under = f'<path d="M{sx} {sy} L{top_x} {top_y} L{top_x} {sy} Z" fill="#2F2B27"/>'
    string = f'<path d="M{sx - 6} {sy + 2} L{top_x} {top_y + 10} L{top_x} {top_y + 30} L{sx + 22} {sy + 2} L{sx - 6} {sy + 2} Z" fill="#DDD6CC"/>'
    rail_h = 96
    spindles = ''
    for i in range(n):
        for j in (0, 1):
            x = sx + i * run + 9 + j * 16
            ty = sy - (i + 1) * rise - 4
            ry = sy - rail_h - (x - sx) * rise / run + 4
            spindles += f'<rect class="il-pop" style="animation-delay:{(i * 2 + j) * .06:.2f}s" x="{x}" y="{ry}" width="5" height="{ty - ry}" fill="{CREAM}"/>'
    rail = f'<line x1="{sx - 6}" y1="{sy - rail_h + 6}" x2="{top_x + 6}" y2="{top_y - rail_h - 6}" stroke="{OAK}" stroke-width="10" stroke-linecap="round"/>'
    newel = f'<rect x="{sx - 22}" y="{sy - rail_h - 6}" width="22" height="{rail_h + 8}" rx="2" fill="{OAK}"/><rect x="{sx - 26}" y="{sy - rail_h - 14}" width="30" height="10" rx="3" fill="{OAK_D}"/>'
    landing = f'<rect x="{top_x}" y="{top_y - 6}" width="{584 - top_x}" height="8" fill="{OAK}"/>'
    land_sp = ''.join(f'<rect x="{x}" y="{top_y - rail_h + 2}" width="5" height="{rail_h - 8}" fill="{CREAM}"/>' for x in range(top_x + 30, 570, 22))
    land_rail = f'<rect x="{top_x}" y="{top_y - rail_h - 4}" width="{584 - top_x}" height="9" rx="3" fill="{OAK}"/>'
    top_newel = f'<rect x="{top_x - 4}" y="{top_y - rail_h - 14}" width="22" height="{rail_h + 12}" rx="2" fill="{OAK}"/><rect x="{top_x - 8}" y="{top_y - rail_h - 22}" width="30" height="10" rx="3" fill="{OAK_D}"/>'
    svg = f'''<svg viewBox="0 0 584 420" xmlns="http://www.w3.org/2000/svg">
<rect width="584" height="420" fill="{WALL}"/>
<rect x="74" y="44" width="92" height="120" rx="4" fill="#3A3530"/><rect class="il-glow" x="82" y="52" width="76" height="104" rx="2" fill="#F6C27A" opacity=".55"/>
<line x1="120" y1="52" x2="120" y2="156" stroke="#3A3530" stroke-width="5"/><line x1="82" y1="104" x2="158" y2="104" stroke="#3A3530" stroke-width="5"/>
<path class="il-glow" d="M82 156 L158 156 L230 372 L40 372 Z" fill="#F6C27A" opacity=".08"/>
<rect x="250" y="30" width="62" height="78" rx="3" fill="#3A3530"/><rect x="258" y="38" width="46" height="62" fill="{O}" opacity=".8"/><circle cx="281" cy="62" r="12" fill="#2A2622"/>
<rect y="372" width="584" height="48" fill="{FLOOR}"/>
{under}{steps}{string}{spindles}{rail}{newel}{landing}{land_sp}{land_rail}{top_newel}
<rect x="0" y="372" width="584" height="6" fill="#DDD6CC"/>
</svg>'''
    return _wrap('Drawing of a staircase with a new balustrade', svg)


def ev_charger():
    bricks = ''
    for r in range(15):
        off = 0 if r % 2 else 26
        for c in range(-1, 7):
            bricks += f'<rect x="{c * 52 + off}" y="{r * 24}" width="48" height="20" rx="2" fill="#8E5640" opacity="{.75 + (r * 7 + c * 3) % 5 * .05:.2f}"/>'
    svg = f'''<svg viewBox="0 0 584 420" xmlns="http://www.w3.org/2000/svg">
<rect width="584" height="420" fill="{WALL}"/>
<g>{bricks}</g><rect x="300" y="0" width="284" height="360" fill="{WALL}"/>
<rect x="296" y="0" width="8" height="360" fill="#6B5A4E"/>
<rect y="356" width="584" height="64" fill="{FLOOR}"/><rect y="356" width="584" height="6" fill="#4A453F"/>
<rect x="104" y="112" width="112" height="150" rx="22" fill="{CREAM}"/>
<rect x="124" y="136" width="72" height="54" rx="8" fill="#1E1C1A"/>
<path d="M162 144 L148 166 L160 166 L154 184 L172 158 L160 158 L166 144 Z" fill="{O}"/>
<circle class="il-ring" cx="160" cy="222" r="14" fill="none" stroke="{O}" stroke-width="5"/>
<rect x="150" y="262" width="20" height="16" rx="3" fill="#2A2622"/>
<path class="il-flow" d="M160 278 C 160 330, 230 344, 300 330 S 390 300, 404 262" fill="none" stroke="{O}" stroke-width="7" stroke-linecap="round"/>
<path d="M160 278 C 160 330, 230 344, 300 330 S 390 300, 404 262" fill="none" stroke="#1E1C1A" stroke-width="3" stroke-linecap="round" opacity=".35"/>
<path d="M380 360 L380 236 Q380 196 420 182 L520 150 Q560 140 584 140 L584 360 Z" fill="#1D3550"/>
<path d="M432 196 L520 168 Q552 160 584 160 L584 214 L432 222 Z" fill="#0F1A26"/>
<rect x="396" y="246" width="26" height="30" rx="5" fill="#13212F"/><rect x="400" y="250" width="18" height="22" rx="3" fill="{O}" class="il-glow"/>
<circle cx="520" cy="356" r="44" fill="#141311"/><circle cx="520" cy="356" r="22" fill="#8C857C"/>
<rect x="382" y="300" width="202" height="6" fill="#16283C"/>
<g transform="translate(424 60)"><rect width="96" height="42" rx="9" fill="none" stroke="{CREAM}" stroke-width="4"/><rect x="96" y="13" width="8" height="16" rx="2" fill="{CREAM}"/><rect class="il-fill" x="7" y="7" width="82" height="28" rx="5" fill="{O}"/></g>
</svg>'''
    return _wrap('Drawing of a home EV charger plugged into a car', svg)


ILLUS = {
    'kitchen': kitchen,
    'doors-joinery/staircases': staircase,
    'electrics/ev-chargers': ev_charger,
}

CSS = '''
/* drawn pictures (until photos) */
.illus{border-radius:var(--r);overflow:hidden;background:#1B1916;border:1px solid var(--line);box-shadow:0 24px 50px rgba(0,0,0,.35)}
.illus svg{display:block;width:100%;height:auto}
.il-glow{animation:ilglow 3s ease-in-out infinite}
@keyframes ilglow{50%{opacity:.25}}
.il-steam{opacity:0;animation:ilsteam 2.4s ease-in-out infinite}
@keyframes ilsteam{0%{opacity:0;transform:translateY(0)}40%{opacity:.6}100%{opacity:0;transform:translateY(-26px)}}
.il-drip{animation:ildrip 2.2s ease-in infinite}
@keyframes ildrip{0%,40%{opacity:0;transform:translateY(0)}50%{opacity:1}90%{opacity:1;transform:translateY(26px)}100%{opacity:0;transform:translateY(28px)}}
.il-pop{opacity:0;animation:ilpop .5s ease-out forwards}
@keyframes ilpop{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
.il-ring{transform-box:fill-box;transform-origin:center;animation:ilring 1.8s ease-in-out infinite}
@keyframes ilring{50%{opacity:.35;transform:scale(.85)}}
.il-flow{stroke-dasharray:14 10;animation:ilflow 1s linear infinite}
@keyframes ilflow{to{stroke-dashoffset:-48}}
.il-fill{transform-box:fill-box;transform-origin:left center;animation:ilfill 3.4s ease-in-out infinite}
@keyframes ilfill{0%{transform:scaleX(.12)}80%,100%{transform:scaleX(1)}}
.item-hero{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);gap:48px;align-items:center}
@media(max-width:900px){.item-hero{grid-template-columns:1fr;gap:28px}}
@media(prefers-reduced-motion:reduce){.il-glow,.il-steam,.il-drip,.il-ring,.il-flow,.il-fill{animation:none}.il-pop{animation:none;opacity:1}}
'''


def _more():
    import illus_more
    ILLUS.update(illus_more.MORE)
    return illus_more
