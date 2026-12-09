"""The 'What we fit' page: every trade in one place, each with a drawing you slide across to reveal a real job."""
from html import escape
from pages_content import CATEGORIES, _crumbs
from illus import ILLUS, _more

_more()
from pages_items import CAT_ILLUS  # noqa: E402

# trade -> (photo file or None, caption, photo focus)
TRADES = [
    {'id': 'kitchens', 'name': 'Kitchens', 'link': 'kitchen-fitting-fulham', 'draw': lambda: ILLUS['kitchen'](),
     'photo': ('kitchen.jpg', 'A kitchen we fitted in a full renovation', '50% 60%'),
     'lead': 'Flat-pack, showroom or designed from scratch. We build the units, fit the worktops and connect the sink, hob and appliances.',
     'parts': [('Kitchen fitting', 'kitchen-fitting-fulham'), ('Worktops', 'doors-joinery/worktop-fitting'),
               ('Appliance fitting', 'plumbing-fittings/appliance-fitting'), ('Boiling & sparkling taps', 'plumbing-fittings/boiling-water-taps')]},
    {'id': 'bathrooms', 'name': 'Bathrooms', 'link': 'bathroom-fitting-fulham', 'draw': lambda: ILLUS['bathroom'](),
     'photo': ('bathroom.jpg', 'A bathroom we fitted on Lillie Road, Fulham', '50% 55%'),
     'lead': 'Full bathrooms, shower rooms and bath-to-shower swaps, with the plumbing, tiling and electrics done by our own team.',
     'parts': [('Bathroom fitting', 'bathroom-fitting-fulham'), ('Showers', 'plumbing-fittings/shower-fitting'),
               ('Toilets', 'plumbing-fittings/toilet-fitting'), ('Tiling', 'floors-walls-tiling/tiling')]},
    {'id': 'en-suites', 'name': 'En-suites', 'link': 'en-suite-fitting-fulham', 'draw': lambda: ILLUS['ensuite'](),
     'photo': ('ensuite.jpg', 'A new en-suite we built into a bedroom', '50% 55%'),
     'lead': 'A shower room squeezed into a bedroom or a box room: new walls, drainage, the fit-out and the decorating.',
     'parts': [('En-suite fitting', 'en-suite-fitting-fulham'), ('Stud walls', 'floors-walls-tiling/stud-walls'),
               ('Extractor fans', 'electrics/extractor-fans')]},
]
_PHOTOS = {
    'doors-joinery': ('doors.jpg', 'Our team hanging an oak glazed door', '50% 45%'),
    'plumbing-fittings': ('plumbing.jpg', 'Our team fitting a walk-in shower where an old steam cabin used to be', '50% 40%'),
    'electrics': ('electrics.jpg', 'New lighting wired in a renovated room, ready for the fittings', '50% 35%'),
    'floors-walls-tiling': ('tiling.jpg', 'Marble-effect tiles going down in a shower room on Rosaline Road, Fulham', '50% 55%'),
    'loft-windows': ('loft.jpg', 'A roof extension we built, with a roof window fitted', '35% 30%'),
    'outside': ('outside.jpg', 'A decked path and summer house we built', '50% 60%'),
}
_LEADS = {
    'doors-joinery': 'Internal and front doors hung, staircases, skirting, wardrobes and worktops, measured and fitted properly.',
    'plumbing-fittings': 'Taps, toilets, showers, basins, radiators and appliances, including boiling and sparkling water taps.',
    'electrics': 'Sockets, downlights, extractor fans and EV chargers, wired and tested by our electrician.',
    'floors-walls-tiling': 'Tiling, flooring, stud walls and plastering, the parts that make a room look finished.',
    'loft-windows': 'Roof windows and skylights fitted and made watertight, to bring light into lofts and dark rooms.',
    'outside': 'Bike and bin stores, fencing, gates, decking, sheds, summer houses, patios and guttering.',
}
_ORDER = ['doors-joinery', 'plumbing-fittings', 'electrics', 'floors-walls-tiling', 'loft-windows', 'outside']
_SHORT = {'doors-joinery': 'Doors', 'plumbing-fittings': 'Plumbing', 'electrics': 'Electrics',
          'floors-walls-tiling': 'Floors & tiling', 'loft-windows': 'Loft windows', 'outside': 'Outside'}

for slug in _ORDER:
    c = next(x for x in CATEGORIES if x['slug'] == slug)
    TRADES.append({'id': slug, 'name': c['name'], 'short': _SHORT[slug], 'link': slug,
                   'draw': (lambda s=slug: CAT_ILLUS[s]() if s in CAT_ILLUS else ''),
                   'photo': _PHOTOS.get(slug), 'lead': _LEADS[slug], 'parts': c['parts']})


def _slider(t):
    draw = t['draw']().replace('<svg ', '<svg preserveAspectRatio="xMidYMid slice" ', 1)
    if not t['photo']:
        return f'<div class="ws ws-draw-only">{draw}</div>'
    f, cap, pos = t['photo']
    return f'''<div class="ws" data-ws style="--p:0%">
<div class="ws-draw" aria-hidden="true">{draw}</div>
<img class="ws-photo" src="{{{{asset:work/{f}}}}}" alt="{escape(cap)}" loading="lazy" decoding="async" style="object-position:{pos}">
<button class="ws-handle" type="button" role="slider" aria-label="Slide to see the real job" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0"><span class="ws-grip" aria-hidden="true">⇆</span></button>
<span class="ws-hint" aria-hidden="true">Slide to see the real job →</span>
<span class="ws-cap">{escape(cap)}</span>
</div>'''


def _section(i, t):
    chips = ''.join(f'<a class="chip" href="{{{{link:{s}}}}}">{escape(l)}</a>' for l, s in t['parts'])
    flip = ' wf-flip' if i % 2 else ''
    return f'''<section class="wrap band wf-trade{flip}" id="{t['id']}" aria-labelledby="wf-{t['id']}">
{_slider(t)}
<div class="stack wf-text" style="gap:14px">
<h2 id="wf-{t['id']}" class="h-l">{escape(t['name'])}</h2>
<p class="lead">{escape(t['lead'])}</p>
<div class="wf-chips">{chips}</div>
<a class="go wf-go" href="{{{{link:{t['link']}}}}}">All about {escape(t['name'].lower())} →</a>
</div>
</section>'''


_jump = ''.join(f'<a href="#{t["id"]}">{escape(t.get("short", t["name"]))}</a>' for t in TRADES)

WHATWEFIT = {
    'slug': 'what-we-fit',
    'title': 'What We Fit – Kitchens, Bathrooms, Doors, Plumbing, Electrics & More | We Fitt',
    'description': 'Everything We Fitt fits, from kitchens, bathrooms and en-suites to doors, taps, tiling, electrics, loft windows and garden work. One team from the shop on Munster Road, Fulham.',
    'crumbs': [('What we fit', 'what-we-fit')],
    'body': _crumbs([('What we fit', 'what-we-fit')]) + f'''
<section class="wrap" style="padding-top:28px">
<div class="stack" style="gap:18px;max-width:820px">
<p class="kicker">What we fit · Fulham, London &amp; Surrey</p>
<h1 class="h-xl">We fit…</h1>
<p class="lead">Bought it already or need it supplied, one team does the lot. Pick a trade, or slide across a drawing to see a real job we've done.</p>
<div class="row"><button class="btn btn-go" data-picker="">Talk to us on WhatsApp</button><a class="btn btn-line" href="tel:{{{{TEL}}}}">Call {{{{PHONE}}}}</a></div>
</div>
</section>
<nav class="wf-jump" aria-label="Jump to a trade"><div class="wrap">{_jump}</div></nav>
''' + ''.join(_section(i, t) for i, t in enumerate(TRADES)) + '''
<section class="wrap band" style="padding-top:0">
<div class="mini-note" style="max-width:none"><span class="mn-tag">Not listed?</span><span><strong>Ask us.</strong> If it goes in a home or a garden, chances are we fit it.</span><button class="btn btn-go" data-picker="" style="margin-left:auto">Talk to us on WhatsApp</button></div>
</section>'''}
