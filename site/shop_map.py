"""Live street map around the shop (real street layout from OpenStreetMap),
drawn in the site's style with little people and cars moving about."""
import json
import math
import os

_DATA = json.load(open(os.path.join(os.path.dirname(__file__), 'data', 'shop_area.json')))

O = '#FF7900'
CREAM = '#F4EFE6'
BG = '#1E1C1A'
X0, Y0, W, H = 330, 190, 400, 288          # crop of the 1000 x 724 data canvas
DUR = 30                                     # one full loop, seconds
DOOR = (522, 352)                            # shop door on Munster Road


def _pts(p):
    return ' '.join(f'{x:.1f},{y:.1f}' for x, y in p)


def _d(p):
    return 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in p)


def _len(p):
    return sum(math.dist(p[i], p[i + 1]) for i in range(len(p) - 1))


def _at(p, frac):
    """Point a fraction of the way along a polyline."""
    goal, run = _len(p) * frac, 0
    for a, b in zip(p, p[1:]):
        s = math.dist(a, b)
        if run + s >= goal:
            t = (goal - run) / s if s else 0
            return a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
        run += s
    return p[-1]


def _offset(p, d):
    """Shift a polyline sideways (positive = left of travel on screen) for pavements / lanes."""
    out = []
    for i, pt in enumerate(p):
        a, b = p[max(i - 1, 0)], p[min(i + 1, len(p) - 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        n = math.hypot(dx, dy) or 1
        out.append((pt[0] + dy / n * d, pt[1] - dx / n * d))
    return out


def _frac(p, pt):
    """Fraction along polyline p of the vertex nearest pt."""
    best = min(range(len(p)), key=lambda i: math.dist(p[i], pt))
    return _len(p[:best + 1]) / _len(p)


def _road(name, typ=None):
    segs = [r[2] for r in _DATA['roads'] if r[1] == name and (typ is None or r[0] == typ)]
    return segs


def _in_view(poly, pad=40):
    return any(X0 - pad < x < X0 + W + pad and Y0 - pad < y < Y0 + H + pad for x, y in poly)


# ---------- base map ----------

def _base():
    b = f'<rect x="{X0}" y="{Y0}" width="{W}" height="{H}" fill="{BG}"/>'
    b += ''.join(f'<polygon points="{_pts(g[1])}" fill="#26352A"/>' for g in _DATA['greens'] if _in_view(g[1], 200))
    width = {'P': 13, 't': 12, 'r': 9, 's': 6, 'f': 2.5}
    col = {'P': '#4A453F', 't': '#4A453F', 'r': '#3D3934', 's': '#35312D', 'f': '#3A3530'}
    order = 'fsrtP'
    roads = sorted((r for r in _DATA['roads'] if _in_view(r[2])), key=lambda r: order.index(r[0]))
    for t, n, p in roads:
        dash = ' stroke-dasharray="3 4"' if t == 'f' else ''
        b += f'<path d="{_d(p)}" stroke="{col[t]}" stroke-width="{width[t]}" fill="none" stroke-linecap="round" stroke-linejoin="round"{dash}/>'
    # Munster Road picked out with a soft orange centre line
    for p in _road('Munster Road'):
        b += f'<path d="{_d(p)}" stroke="{O}" stroke-opacity=".55" stroke-width="1.6" fill="none" stroke-dasharray="7 7" class="il-flow"/>'
    shop = None
    for poly in _DATA['blds']:
        if not _in_view(poly):
            continue
        if _inside(DOOR[0] - 4, DOOR[1] + 2, poly):
            shop = poly
            continue
        b += f'<polygon points="{_pts(poly)}" fill="#2E2A25" stroke="#24211E" stroke-width="1"/>'
    if shop:
        b += f'<polygon points="{_pts(shop)}" fill="#2E2A25" stroke="#24211E" stroke-width="1"/>'
    # the shop itself: a small unit on the Munster Road frontage
    b += (f'<g transform="translate({DOOR[0]} {DOOR[1]}) rotate(-25)"><rect x="-22" y="-7" width="22" height="16" rx="1.5" '
          f'fill="#5A3A1E" stroke="{O}" stroke-width="1.5"/></g>')
    b += f'<rect x="{DOOR[0] - 5}" y="{DOOR[1] - 6}" width="9" height="10" rx="2" fill="{O}" transform="rotate(-23 {DOOR[0]} {DOOR[1]})"/>'
    return b


def _inside(x, y, poly):
    c = False
    for i in range(len(poly)):
        (x1, y1), (x2, y2) = poly[i], poly[i - 1]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            c = not c
    return c


def _labels():
    out = ''
    names = [
        ('Lillie Road', [(330, 158), (398, 192), (460, 218)], 0),
        ('Lillie Road', [(560, 198), (645, 178), (767, 123)], 0),
        ('Munster Road', [(558, 400), (563, 427), (587, 481), (630, 575)], 0),
        ('Munster Road', [(462, 222), (493, 273), (511, 307)], 0),
        ('Dawes Road', [(600, 406), (721, 431), (820, 452)], 0),
        ('Chaldon Road', [(560, 363), (760, 268)], 0),
        ('Strode Road', [(338, 362), (480, 304)], 0),
    ]
    for i, (n, p, _) in enumerate(names):
        pid = f'sm-l{i}'
        out += f'<path id="{pid}" d="{_d(_offset(p, 9))}" fill="none"/>'
        out += (f'<text font-family="sans-serif" font-size="10" font-weight="700" letter-spacing="1" fill="{CREAM}" fill-opacity=".75" '
                f'stroke="{BG}" stroke-width="3" paint-order="stroke"><textPath xlink:href="#{pid}" startOffset="8">{n.upper()}</textPath></text>')
    shops = [("Terry's Barber", 568, 380), ('Mill Kitchen', 506, 257), ('Tesco Express', 632, 516),
             ('Surgery', 581, 425), ('Convenience', 529, 303)]
    for n, x, y in shops:
        out += (f'<circle cx="{x}" cy="{y}" r="2.6" fill="#8C857C"/><text x="{x + 5}" y="{y + 4}" font-family="sans-serif" font-size="9" '
                f'fill="#B7AFA4" stroke="{BG}" stroke-width="3" paint-order="stroke">{n}</text>')
    return out


# ---------- little people ----------

PEOPLE_COL = ['#4F8FD8', '#C77DA0', '#8BBF5A', '#E8C547', '#9C7BD3', '#E07856', '#5CC3B8']


def _figure(c, flip=False):
    s = -1 if flip else 1
    return (f'<g transform="scale(1.35)"><ellipse cx="0" cy="0.5" rx="4.5" ry="1.6" fill="#000" opacity=".35"/>'
            f'<g><animateTransform attributeName="transform" type="translate" values="0 0;0 -1.2;0 0" dur=".45s" repeatCount="indefinite"/>'
            f'<line x1="-1.6" y1="-5" x2="-2.2" y2="0" stroke="#1A1816" stroke-width="2" stroke-linecap="round"/>'
            f'<line x1="1.6" y1="-5" x2="2.2" y2="0" stroke="#1A1816" stroke-width="2" stroke-linecap="round"/>'
            f'<rect x="-3.6" y="-12" width="7.2" height="8" rx="3" fill="{c}"/>'
            f'<circle cx="{0.3 * s}" cy="-15" r="3.2" fill="#E9C6A0"/></g></g>')


def _bubble(text, side=0, q=False):
    """Speech bubble sitting above a figure. side: -1 bubble to the left, 1 to the right, 0 centred."""
    w = len(text) * 7.4 + 16
    x = {-1: -w + 14, 0: -w / 2, 1: -14}[side]
    tail = 0 if side == 0 else (-6 if side == -1 else 6)
    fill = O if q else CREAM
    ink = '#141414'
    return (f'<g transform="translate(0 -28)"><rect x="{x:.1f}" y="-21" width="{w:.1f}" height="21" rx="10.5" fill="{fill}"/>'
            f'<path d="M{tail - 4} -1 L{tail + 4} -1 L{tail} 6 Z" fill="{fill}"/>'
            f'<text x="{x + w / 2:.1f}" y="-6" text-anchor="middle" font-family="sans-serif" font-size="13" font-weight="700" fill="{ink}">{text}</text></g>')


def _show(times, dur=DUR):
    """Opacity animation: visible between each (start, end) pair (seconds)."""
    keys, vals = [0], [0]
    for a, b in times:
        keys += [a - .25, a, b, b + .25]
        vals += [0, 1, 1, 0]
    keys.append(dur)
    vals.append(0)
    keys = [max(0, min(dur, k)) / dur for k in keys]
    return (f'<animate attributeName="opacity" values="{";".join(map(str, vals))}" '
            f'keyTimes="{";".join(f"{k:.4f}" for k in keys)}" dur="{dur}s" repeatCount="indefinite"/>')


def _mover(path, stops, body, bubbles=(), rotate=False, dur=DUR, hide=()):
    """Something moving along `path`. stops = [(time_s, fraction_along_path), ...] covering 0..dur.
    bubbles = [(text, start_s, end_s, side, question)]; hide = [(start_s, end_s)] for being inside the shop."""
    kt = ';'.join(f'{t / dur:.4f}' for t, _ in stops)
    kp = ';'.join(f'{f:.4f}' for _, f in stops)
    rot = ' rotate="auto"' if rotate else ''
    vis = ''
    if hide:
        keys, vals = [0], [1]
        for a, b in hide:
            keys += [a, a + .3, b - .3, b]
            vals += [1, 0, 0, 1]
        keys.append(dur)
        vals.append(1)
        vis = (f'<animate attributeName="opacity" values="{";".join(map(str, vals))}" '
               f'keyTimes="{";".join(f"{max(0, min(dur, k)) / dur:.4f}" for k in keys)}" dur="{dur}s" repeatCount="indefinite"/>')
    bub = ''.join(f'<g opacity="0">{_show([(a, b)], dur)}{_bubble(t, s, q)}</g>' for t, a, b, s, q in bubbles)
    return (f'<g><animateMotion path="{_d(path)}" keyPoints="{kp}" keyTimes="{kt}" calcMode="linear" '
            f'dur="{dur}s" repeatCount="indefinite"{rot}/><g>{vis}{body}</g>{bub}</g>')


def _car(c):
    return (f'<rect x="-8" y="-4.2" width="16" height="8.4" rx="2.5" fill="{c}"/>'
            f'<rect x="-1" y="-3.4" width="5" height="6.8" rx="1.2" fill="#1A1816" opacity=".75"/>'
            f'<rect x="7" y="-3.6" width="1.4" height="2" fill="#FFF3C4"/><rect x="7" y="1.6" width="1.4" height="2" fill="#FFF3C4"/>')


def _scene():
    s = ''
    lil_n = [(165, 69), (211, 92), (319, 153), (398, 192), (460, 218)]
    mun_n = [(460, 218), (468, 236), (493, 273), (511, 307), (537, 361)]
    mun_s = [(537, 361), (540, 373), (558, 400), (563, 427), (587, 481), (648, 615)]
    lil_e = [(460, 218), (486, 217), (532, 204), (645, 178), (767, 123), (831, 106), (906, 106)]
    dawes = [(558, 400), (569, 399), (721, 431), (879, 465), (1007, 502)]
    strode = [(192, 421), (505, 294)]
    chaldon = [(540, 373), (941, 181)]

    # --- cars (drive on the left: offset to the left of travel) ---
    route = lil_n + lil_e[1:]
    s += _mover(_offset(route, 3.5), [(0, 0), (DUR, 1)], _car('#4F8FD8'), rotate=True)
    route = list(reversed(lil_e)) + list(reversed(lil_n))[1:]
    s += _mover(_offset(route, 3.5), [(0, 0), (11, .5), (22, 1), (DUR, 1)], _car('#E8C547'), rotate=True)
    # van turns off Lillie Road down Munster Road, pulls up outside the shop, then heads off along Dawes Road
    route = lil_n[:-1] + mun_n + [(540, 373), (558, 400)] + dawes[1:]
    r = _offset(route, 3.5)
    shop_f = _frac(route, (537, 361)) - .012
    s += _mover(r, [(0, 0), (8, shop_f), (15, shop_f), (DUR - 4, 1), (DUR, 1)],
                _car(O) + '<text x="-5" y="2.6" font-family="sans-serif" font-size="6" font-weight="900" fill="#141414">WF</text>', rotate=True)
    # car up Munster Road from the south and off up past Lillie Road
    route = list(reversed(mun_s)) + list(reversed(mun_n))[1:] + [(452, 200), (437, 150)]
    s += _mover(_offset(route, 3.5), [(0, 0), (5, 0), (19, 1), (DUR, 1)], _car('#C9C2B8'), rotate=True)
    # car along Dawes Road heading west then up Chaldon? (Chaldon joins Munster) - drives in from the east and off up Chaldon
    route = list(reversed(dawes)) + [(540, 373)] + chaldon[1:]
    s += _mover(_offset(route, 3.5), [(0, 0), (14, .5), (26, 1), (DUR, 1)], _car('#9C7BD3'), rotate=True)

    # --- people ---
    pave_w = _offset(mun_n, -9)                     # west pavement of Munster Road (shop side)
    door_in = [(DOOR[0] + 2, DOOR[1] - 2), (DOOR[0] - 4, DOOR[1] + 1)]
    # 1: walks down from Lillie Road, goes into the shop, comes back out and heads off
    p = _offset(lil_n[2:], -9) + pave_w[1:-1] + door_in
    s += _mover(p, [(0, 0), (11, 1), (17, 1), (28, 0), (DUR, 0)], _figure(PEOPLE_COL[0]),
                bubbles=[('Who fits taps round here?', 5, 9, 1, True), ('Sorted! Thursday', 18.5, 22, 1, False)],
                hide=[(11, 17)])
    # 2: comes up Strode Road, into the shop, out and away
    p = _offset(strode, 7) + [(507, 301), (514, 318), (521, 336), (525, 348)] + door_in[1:]
    s += _mover(p, [(0, 0), (4, 0), (14, 1), (22, 1), (DUR, 0)], _figure(PEOPLE_COL[1]),
                bubbles=[('Do they fit EV chargers?', 4.5, 8, 1, True), ('They do!', 23, 26, 1, False)],
                hide=[(14, 22)])
    # 3: comes up Munster Road from the south, crosses, goes in
    p = _offset(list(reversed(mun_s)), -9)[:-1] + [(531, 360), (DOOR[0] + 3, DOOR[1] + 1)] + door_in[1:]
    s += _mover(p, [(0, 0), (9, 0), (19, 1), (26, 1), (DUR, 1)], _figure(PEOPLE_COL[3]),
                bubbles=[('Need a kitchen fitted', 12, 16, -1, True)],
                hide=[(19, 30)])
    # 4: commuter walking along Dawes Road, straight past and off the map
    p = _offset(dawes, 9)
    s += _mover(list(reversed(p)), [(0, 0), (DUR, 1)], _figure(PEOPLE_COL[4]),
                bubbles=[('Wait, they come to Wimbledon?', 18, 23, -1, True)])
    # 5: someone up Chaldon Road heading to the shop
    p = _offset(list(reversed(chaldon)), 8)[:-1] + [(546, 366), (531, 356), (DOOR[0] + 2, DOOR[1] - 2)] + door_in[1:]
    s += _mover(p, [(0, 0), (16, 1), (24, 1), (DUR, 0)], _figure(PEOPLE_COL[5]),
                bubbles=[('Can you hang doors?', 12.5, 15.5, 1, True)], hide=[(16, 24)])
    # 6: dog walker on Lillie Road
    p = _offset(lil_e, 9)
    s += _mover(p, [(0, 0), (DUR, 1)], _figure(PEOPLE_COL[6]))

    # --- two people chatting on the pavement by the shop ---
    a, b = (505, 312), (498, 299)
    talk = [('Did We Fitt do yours?', 1, 5, a), ('Yeah, new bathroom', 5.5, 9.5, b), ('Any good?', 10, 13, a),
            ('Brilliant. Tidy too', 13.5, 17.5, b), ('I’ll pop in now', 21, 25, a)]
    for (x, y), col, flip in ((a, PEOPLE_COL[2], True), (b, '#D9A066', False)):
        fig = _figure(col, flip).replace('dur=".45s"', 'dur="2.2s"')
        s += f'<g transform="translate({x} {y})">{fig}</g>'
    for t, st, en, (x, y) in talk:
        side = 1 if (x, y) == a else -1
        s += f'<g transform="translate({x} {y})" opacity="0">{_show([(st, en)])}{_bubble(t, side, False)}</g>'
    return s


def _pin():
    x, y = DOOR
    return (f'<circle class="il-ring" cx="{x}" cy="{y}" r="18" fill="{O}" opacity=".22"/>'
            f'<path d="M{x} {y - 4} C {x - 9} {y - 15}, {x - 13} {y - 21}, {x - 13} {y - 28} A13 13 0 0 1 {x + 13} {y - 28} C {x + 13} {y - 21}, {x + 9} {y - 15}, {x} {y - 4} Z" fill="{O}" stroke="#141414" stroke-width="1.5"/>'
            f'<circle cx="{x}" cy="{y - 28}" r="5" fill="#141414"/>'
            f'<g transform="translate({X0 + 8} {Y0 + H - 46})"><rect width="152" height="38" rx="8" fill="{CREAM}"/>'
            f'<rect width="6" height="38" rx="3" fill="{O}"/>'
            f'<text x="14" y="17" font-family="sans-serif" font-size="13" font-weight="800" fill="#141414">We Fitt…</text>'
            f'<text x="14" y="31" font-family="sans-serif" font-size="9.5" fill="#3A3530">287 Munster Road, SW6 6BW</text></g>'
            f'<text x="{X0 + W - 6}" y="{Y0 + H - 6}" text-anchor="end" font-family="sans-serif" font-size="7" fill="#8C857C">'
            f'Street layout © OpenStreetMap contributors</text>')


def shop_map():
    svg = (f'<svg viewBox="{X0} {Y0} {W} {H}" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" class="shop-map">'
           f'<defs><clipPath id="sm-clip"><rect x="{X0}" y="{Y0}" width="{W}" height="{H}"/></clipPath></defs>'
           f'<g clip-path="url(#sm-clip)">{_base()}{_labels()}{_scene()}{_pin()}</g></svg>')
    return (f'<div class="illus" role="img" aria-label="Map of the streets around the We Fitt shop at 287 Munster Road, '
            f'Fulham, with people walking in and out and cars driving by">{svg}</div>')
