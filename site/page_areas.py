"""Local area pages: one per area we work in, plus an 'Areas we cover' hub."""
from html import escape
from pages_content import _crumbs, _faqs
from areas_data import AREAS, GROUPS

TRADES = [
    ('Kitchen fitting', 'kitchen-fitting-fulham'), ('Bathroom fitting', 'bathroom-fitting-fulham'),
    ('En-suites', 'en-suite-fitting-fulham'), ('Doors & joinery', 'doors-joinery'),
    ('Plumbing & fittings', 'plumbing-fittings'), ('Boiling & sparkling taps', 'plumbing-fittings/boiling-water-taps'),
    ('Electrics', 'electrics'), ('EV chargers', 'electrics/ev-chargers'), ('Floors, walls & tiling', 'floors-walls-tiling'),
    ('Loft windows', 'loft-windows'), ('Outside', 'outside'), ('Bike & bin stores', 'bike-and-bin-stores'),
]

_BY = {a['slug']: a for a in AREAS}
_TNAME = {s: n for n, s in TRADES}
_TNAME.update({'plumbing-fittings/boiling-water-taps': 'Boiling & sparkling taps', 'doors-joinery/fitted-wardrobes': 'Fitted wardrobes',
               'outside/sheds-summer-houses': 'Sheds & garden rooms', 'electrics/ev-chargers': 'EV chargers'})


def _area_page(a):
    name = a['name']
    pop = ''.join(f'<a class="cat-chip" href="{{{{link:{s}}}}}">{escape(_TNAME[s])}</a>' for s in a['popular'])
    allt = ''.join(f'<a class="chip" href="{{{{link:{s}}}}}">{escape(n)}</a>' for n, s in TRADES)
    plan = ''.join(f'<li>{escape(p)}</li>' for p in a['plan'])
    local = ''.join(f'<li>{escape(p)}</li>' for p in a['local'])
    faqs = _faqs(a['faqs'])
    near = ''.join(f'<a class="chip" href="{{{{link:areas/{s}}}}}">{escape(_BY[s]["name"])}</a>' for s in a['near'])
    body = _crumbs([('Areas we cover', 'areas'), (name, 'areas/' + a['slug'])]) + f'''
<section class="wrap" style="padding-top:28px">
<div class="stack" style="gap:18px;max-width:860px">
<p class="kicker">{escape(a['borough'])} · from our shop in Fulham</p>
<h1 class="h-xl">Kitchen, bathroom and fitting work in {escape(name)}</h1>
<p class="lead">{escape(a['lead'])} Bought it already, or need it supplied? One team fits the lot, from a new kitchen to a single tap.</p>
<div class="row"><button class="btn btn-go" data-picker="">Talk to us on WhatsApp</button><a class="btn btn-line" href="tel:{{{{TEL}}}}">Call {{{{PHONE}}}}</a></div>
</div>
</section>
<section class="wrap band">
<div class="area-grid">
<div class="stack" style="gap:14px">
<h2 class="h-l">Homes in {escape(name)}</h2>
<p>{escape(a['homes'])}</p>
<h3 style="margin-top:10px">Worth knowing about {escape(name)}</h3>
<ul class="ticks">{local}</ul>
<h3 style="margin-top:10px">What we plan for in {escape(name)}</h3>
<ul class="ticks">{plan}</ul>
</div>
<div class="stack area-pop" style="gap:12px">
<h2 class="h-m">Popular in {escape(name)}</h2>
<div class="cat-chips">{pop}</div>
</div>
</div>
</section>
<section class="wrap band" style="padding-top:0">
<h2 class="h-l">Everything we fit in {escape(name)}</h2>
<p class="lead" style="margin:10px 0 18px">The same team from our shop at 287 Munster Road, Fulham.</p>
<div class="wf-chips">{allt}</div>
</section>
<section class="wrap band" style="padding-top:0">
<h2 class="h-l">Questions from {escape(name)}</h2>
{faqs}
</section>
<section class="wrap band" style="padding-top:0">
<h2 class="h-m">Nearby areas we cover</h2>
<div class="wf-chips" style="margin-top:12px">{near}<a class="chip" href="{{{{link:areas}}}}">All areas</a></div>
</section>'''
    return {
        'slug': 'areas/' + a['slug'],
        'title': f'Kitchen, Bathroom & Fitting Work in {name} | We Fitt',
        'description': f'Kitchens, bathrooms, en-suites, doors, plumbing, electrics and garden work fitted in {name}, from our shop at 287 Munster Road, Fulham. Bought it already? We fit it.',
        'crumbs': [('Areas we cover', 'areas'), (name, 'areas/' + a['slug'])],
        'faqs': a['faqs'],
        'body': body,
    }


def _hub():
    groups = []
    for g in GROUPS:
        items = ''.join(f'<a class="area-card" href="{{{{link:areas/{a["slug"]}}}}}"><b>{escape(a["name"])}</b><span>{escape(a["borough"])}</span></a>' for a in AREAS if a['group'] == g)
        extra = '<a class="area-card" href="{{link:}}"><b>Fulham</b><span>Our shop is here</span></a>' if g == 'Hammersmith & Fulham' else ''
        groups.append(f'<h2 class="h-m" style="margin-top:26px">{escape(g)}</h2><div class="area-cards">{extra}{items}</div>')
    body = _crumbs([('Areas we cover', 'areas')]) + f'''
<section class="wrap" style="padding-top:28px">
<div class="stack" style="gap:18px;max-width:820px">
<p class="kicker">Areas we cover</p>
<h1 class="h-xl">Where we work</h1>
<p class="lead">Our shop is at 287 Munster Road in Fulham. From there we fit kitchens, bathrooms and everything in between across Hammersmith &amp; Fulham, Kensington &amp; Chelsea, Wandsworth, Lambeth, Richmond upon Thames and parts of Surrey. Pick your area to see what homes there are like and what we plan for.</p>
</div>
</section>
<section class="wrap band" style="padding-top:10px">{''.join(groups)}
<p class="lead" style="margin-top:28px">Just outside these areas? Send us a message on WhatsApp and ask. If it is near a job we already have, we can often fit it in.</p>
</section>'''
    return {'slug': 'areas', 'title': 'Areas We Cover – Fulham, London & Surrey | We Fitt',
            'description': 'We Fitt fits kitchens, bathrooms and more across Fulham, Hammersmith, Kensington, Chelsea, Wandsworth, Clapham, Chiswick, Wimbledon, Richmond and Surrey, from our shop on Munster Road.',
            'crumbs': [('Areas we cover', 'areas')], 'body': body}


AREA_PAGES = [_hub()] + [_area_page(a) for a in AREAS]
AREA_NAMES = [a['name'] for a in AREAS]
