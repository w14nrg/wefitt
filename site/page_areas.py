"""Local area pages: one per area we work in, plus an 'Areas we cover' hub."""
from html import escape
from pages_content import _crumbs, _faqs

TRADES = [
    ('Kitchen fitting', 'kitchen-fitting-fulham'), ('Bathroom fitting', 'bathroom-fitting-fulham'),
    ('En-suites', 'en-suite-fitting-fulham'), ('Doors & joinery', 'doors-joinery'),
    ('Plumbing & fittings', 'plumbing-fittings'), ('Boiling & sparkling taps', 'plumbing-fittings/boiling-water-taps'),
    ('Electrics', 'electrics'), ('EV chargers', 'electrics/ev-chargers'), ('Floors, walls & tiling', 'floors-walls-tiling'),
    ('Loft windows', 'loft-windows'), ('Outside', 'outside'), ('Bike & bin stores', 'bike-and-bin-stores'),
]

# slug, name, group, borough, lead, homes, plan-for list, popular trade slugs, faqs, nearby slugs
AREAS = [
    dict(slug='hammersmith', name='Hammersmith', group='Hammersmith & Fulham', borough='Hammersmith & Fulham',
         lead='Hammersmith is next door to our shop on Munster Road, so we are rarely more than a short drive away.',
         homes='Most of our Hammersmith work is in Victorian and Edwardian terraces around Brook Green, Ravenscourt Park and the streets off Fulham Palace Road, plus mansion flats and converted flats near the river. Terraced houses here often have narrow halls and tight stairs, so we plan how a kitchen, a bath or a run of worktops gets in before anything is delivered.',
         plan=['Most streets are in a controlled parking zone, so we plan parking and deliveries before the job.',
               'In converted flats, we check with you about the freeholder or managing agent before any work that touches shared pipes or walls.',
               'Narrow halls and stairs mean we measure the route in, not just the room.'],
         popular=['kitchen-fitting-fulham', 'bathroom-fitting-fulham', 'doors-joinery', 'electrics'],
         faqs=[('Do you cover all of Hammersmith?', 'Yes, from Brook Green and Ravenscourt Park down to the river and across to Shepherd’s Bush.'),
               ('Can I come and see you first?', 'Yes. The shop is at 287 Munster Road, Fulham, a few minutes from Hammersmith. Bring photos and measurements.')],
         near=['west-kensington', 'barons-court', 'chiswick', 'kensington']),
    dict(slug='parsons-green', name='Parsons Green', group='Hammersmith & Fulham', borough='Hammersmith & Fulham',
         lead='Parsons Green is just down the road from our shop, so it is one of the areas we work in most.',
         homes='The streets around the green are mostly Victorian terraced houses, many already with a loft conversion or a side-return kitchen extension. That means a lot of our work here is updating what is already there: a new kitchen in an extension, an en-suite in the loft, new internal doors, or a bathroom refitted where the old one has had its day.',
         plan=['Controlled parking zone on most streets, so we plan parking before we start.',
               'Side-return kitchens often have roof windows and underfloor heating, so we check both before fitting.',
               'Loft en-suites need the drainage route and the water pressure checked first.'],
         popular=['kitchen-fitting-fulham', 'en-suite-fitting-fulham', 'loft-windows', 'doors-joinery'],
         faqs=[('How close are you to Parsons Green?', 'Very close. The shop is on Munster Road, a short walk or drive from the green.'),
               ('Can you add an en-suite to our loft?', 'Yes. We check where the waste can run and whether the water pressure is enough, then tell you what is possible.')],
         near=['west-kensington', 'putney', 'chelsea', 'wandsworth']),
    dict(slug='barons-court', name='Barons Court', group='Hammersmith & Fulham', borough='Hammersmith & Fulham',
         lead='Barons Court sits between our shop and Hammersmith, so it is right on our doorstep.',
         homes='Around Queen’s Club and Talgarth Road there is a mix of red-brick mansion blocks, terraced houses and flats in large converted Victorian houses. Many of our jobs here are in upper-floor flats, where getting materials up the stairs and keeping shared hallways clean is as much a part of the job as the fitting itself.',
         plan=['Upper-floor flats: we protect shared stairs and hallways and take waste out as we go.',
               'Mansion blocks often have set working hours, so we plan the job around them.',
               'We check with you about any building or freeholder rules before work starts.'],
         popular=['bathroom-fitting-fulham', 'kitchen-fitting-fulham', 'plumbing-fittings', 'floors-walls-tiling'],
         faqs=[('Do you work in mansion block flats?', 'Yes, often. We plan around the building’s working hours and protect the shared areas.'),
               ('How far are you from Barons Court?', 'Our shop on Munster Road is a few minutes away.')],
         near=['west-kensington', 'hammersmith', 'earls-court', 'kensington']),
    dict(slug='west-kensington', name='West Kensington', group='Hammersmith & Fulham', borough='Hammersmith & Fulham',
         lead='West Kensington is a short hop up North End Road from our shop.',
         homes='West Kensington has Victorian terraces, purpose-built blocks and a lot of flats in converted houses. Plenty of the jobs we do here are smaller ones: a new toilet or basin, a door hung, sockets moved, a kitchen worktop replaced. These are exactly the jobs We Fitt was set up for.',
         plan=['Controlled parking on most streets, so we plan parking before the visit.',
               'Smaller jobs can often be booked in quickly, as we are close by.',
               'In flats, we check with you about shared pipes and access first.'],
         popular=['plumbing-fittings', 'doors-joinery', 'electrics', 'kitchen-fitting-fulham'],
         faqs=[('Do you do small jobs in West Kensington?', 'Yes. Toilets, taps, doors, sockets and worktops are all part of what we fit.'),
               ('Can I bring the part I have bought to the shop?', 'Yes. Bring it, or a photo of it, to 287 Munster Road and we will talk you through the fitting.')],
         near=['barons-court', 'hammersmith', 'earls-court', 'parsons-green']),
    dict(slug='kensington', name='Kensington', group='Kensington & Chelsea', borough='Kensington & Chelsea',
         lead='Kensington is a short drive from our shop in Fulham, and our founder grew up across this part of London.',
         homes='Kensington homes range from large period houses and mews to mansion blocks and flats in converted townhouses. Much of the borough is covered by conservation areas, and many buildings are listed, so the outside of a property and some original features inside can come with extra rules. Inside a flat, most of our work is kitchens, bathrooms, doors and joinery.',
         plan=['Many streets are in conservation areas, so we check what applies before changing anything visible from outside.',
               'Flats usually need the freeholder’s or managing agent’s say-so for bigger work, so we check with you first.',
               'Parking is tightly controlled, so we plan deliveries and parking in advance.'],
         popular=['kitchen-fitting-fulham', 'bathroom-fitting-fulham', 'doors-joinery', 'floors-walls-tiling'],
         faqs=[('Do you work in listed buildings?', 'We do fitting work inside many period homes. If a building is listed, we check with you what has been agreed before we touch any original features.'),
               ('Is Kensington too far for small jobs?', 'No. It is a short drive from our shop on Munster Road.')],
         near=['earls-court', 'chelsea', 'west-kensington', 'hammersmith']),
    dict(slug='chelsea', name='Chelsea', group='Kensington & Chelsea', borough='Kensington & Chelsea',
         lead='Chelsea is just across the borough line from our shop in Fulham.',
         homes='Chelsea has period townhouses, mews houses, garden squares and mansion blocks, with much of it in conservation areas. Jobs here tend to be about quality and finish: a kitchen with stone worktops, a bathroom with large-format tiles, fitted wardrobes or boiling water taps, all done with the house and the neighbours in mind.',
         plan=['Conservation areas cover much of Chelsea, so we check before changing anything outside.',
               'Mansion blocks and managed buildings often have set working hours and access rules.',
               'Parking is controlled, so deliveries and parking are planned before the job.'],
         popular=['kitchen-fitting-fulham', 'bathroom-fitting-fulham', 'plumbing-fittings/boiling-water-taps', 'doors-joinery/fitted-wardrobes'],
         faqs=[('Do you fit boiling water taps in Chelsea?', 'Yes, including Quooker and other brands you have bought yourself.'),
               ('Can you work around building rules in a mansion block?', 'Yes. We plan the job around the building’s hours and protect shared areas.')],
         near=['parsons-green', 'kensington', 'earls-court', 'wandsworth']),
    dict(slug='earls-court', name='Earl’s Court', group='Kensington & Chelsea', borough='Kensington & Chelsea',
         lead='Earl’s Court is a few minutes from our shop, between Fulham and Kensington.',
         homes='Earl’s Court is mostly flats: tall Victorian houses split into apartments, and mansion blocks around the garden squares. That means a lot of compact bathrooms and kitchens, shower rooms squeezed into small spaces, and work up several flights of stairs. Making a small room work well is a big part of what we do here.',
         plan=['Compact rooms: we plan layouts that fit, from shower trays to worktop runs.',
               'Several flights of stairs: we plan how materials get up and waste gets down.',
               'We check with you about the freeholder or managing agent before bigger work.'],
         popular=['bathroom-fitting-fulham', 'en-suite-fitting-fulham', 'kitchen-fitting-fulham', 'plumbing-fittings'],
         faqs=[('Can you fit a shower room in a small flat?', 'Yes. Small shower rooms and en-suites are a lot of what we do in Earl’s Court.'),
               ('How quickly can you get to Earl’s Court?', 'It is a few minutes from our shop on Munster Road.')],
         near=['west-kensington', 'kensington', 'chelsea', 'barons-court']),
    dict(slug='putney', name='Putney', group='South-west London', borough='Wandsworth',
         lead='Putney is just over the river from Fulham, a short drive from our shop.',
         homes='Putney has Victorian and Edwardian terraces near the river and the high street, mansion blocks and purpose-built flats, and larger 1930s houses further up towards the heath. We fit a lot of kitchens and bathrooms here, along with garden work like decking, fencing and bike and bin stores for the family houses.',
         plan=['Many streets have controlled parking, so we plan parking before we start.',
               'Larger houses up the hill often have driveways, which makes EV chargers straightforward.',
               'Gardens are bigger than in Fulham, so outside work is often part of the job.'],
         popular=['kitchen-fitting-fulham', 'bathroom-fitting-fulham', 'outside', 'electrics/ev-chargers'],
         faqs=[('Do you cross the river to Putney?', 'Yes, all the time. It is a short drive over Putney Bridge from our shop.'),
               ('Can you do garden work in Putney too?', 'Yes. Decking, fencing, sheds, patios and bike and bin stores.')],
         near=['wandsworth', 'parsons-green', 'wimbledon', 'richmond']),
    dict(slug='wandsworth', name='Wandsworth', group='South-west London', borough='Wandsworth',
         lead='Wandsworth is across the river from our shop in Fulham, an easy drive over Wandsworth Bridge.',
         homes='From the Victorian terraces around Wandsworth Common and Wandsworth Town to the newer riverside apartment buildings, Wandsworth has a real mix. Family houses here often mean kitchen and bathroom refits, loft en-suites and garden work, while the newer flats bring smaller fitting jobs like taps, toilets, doors and sockets.',
         plan=['Controlled parking on many streets, planned before the job.',
               'Newer apartment buildings often have concierge or delivery rules, so we check them first.',
               'Loft en-suites need drainage and water pressure checked before anything is ordered.'],
         popular=['kitchen-fitting-fulham', 'en-suite-fitting-fulham', 'plumbing-fittings', 'outside'],
         faqs=[('Do you cover the whole of Wandsworth?', 'Yes, from the riverside down to Wandsworth Common and across to Earlsfield and Southfields.'),
               ('Can you fit in newer apartment buildings?', 'Yes. We check the building’s delivery and working rules with you before we start.')],
         near=['putney', 'parsons-green', 'chelsea', 'wimbledon']),
    dict(slug='chiswick', name='Chiswick', group='South-west London', borough='Hounslow',
         lead='Chiswick is a short drive west from our shop, past Hammersmith.',
         homes='Chiswick has Victorian and Edwardian houses, riverside homes and the Arts and Crafts streets of Bedford Park, which is a conservation area. Many houses have been extended at the back, so we fit a lot of kitchens into extensions with roof windows, along with bathrooms, doors and garden work.',
         plan=['Bedford Park and other parts of Chiswick are conservation areas, so we check before changing anything outside.',
               'Rear extensions often have roof windows and underfloor heating, which we check before fitting a kitchen.',
               'Parking is controlled on many streets, so we plan it in advance.'],
         popular=['kitchen-fitting-fulham', 'bathroom-fitting-fulham', 'loft-windows', 'doors-joinery'],
         faqs=[('Do you work in Bedford Park?', 'Yes. We check the conservation area rules with you before any outside changes.'),
               ('How far is Chiswick from you?', 'A short drive west from our shop on Munster Road.')],
         near=['hammersmith', 'richmond', 'barons-court', 'twickenham']),
    dict(slug='wimbledon', name='Wimbledon', group='South-west London', borough='Merton',
         lead='Wimbledon is a straightforward drive south from our shop in Fulham.',
         homes='Wimbledon has Edwardian and 1930s family houses around the town and the village, with larger detached homes up the hill. Houses here usually have more space, bigger gardens and often a driveway, so our jobs tend to be full kitchens and bathrooms, EV chargers, and outside work like decking, fencing and bike and bin stores.',
         plan=['Driveways are common, which makes EV chargers simpler to fit.',
               'Bigger gardens mean outside work is often part of the job.',
               'We check parking rules near the town centre before the job.'],
         popular=['kitchen-fitting-fulham', 'bathroom-fitting-fulham', 'electrics/ev-chargers', 'outside'],
         faqs=[('Do you fit EV chargers in Wimbledon?', 'Yes. Many Wimbledon houses have a driveway, which usually makes it straightforward.'),
               ('Is Wimbledon too far for you?', 'No. It is a regular area for us, a straightforward drive from Fulham.')],
         near=['putney', 'wandsworth', 'richmond', 'epsom']),
    dict(slug='richmond', name='Richmond', group='South-west London', borough='Richmond upon Thames',
         lead='Richmond is a drive west from our shop, and one of the areas En-Suites & Bathrooms already works in.',
         homes='Richmond has Georgian and Victorian houses near the town and the hill, plenty of conservation areas, and family houses with good-sized gardens further out. Our work here ranges from period-sensitive bathrooms and kitchens to garden rooms, decking and EV chargers on driveways.',
         plan=['Much of central Richmond is in conservation areas, so outside changes are checked first.',
               'Period features inside are worked around carefully, not ripped out.',
               'Driveways in many streets make EV chargers easy to plan.'],
         popular=['bathroom-fitting-fulham', 'kitchen-fitting-fulham', 'outside/sheds-summer-houses', 'electrics/ev-chargers'],
         faqs=[('Do you work on period homes in Richmond?', 'Yes. We fit kitchens and bathrooms in period houses and work around original features.'),
               ('Can you build a garden room in Richmond?', 'Yes. Sheds, summer houses and garden rooms are part of our outside work.')],
         near=['twickenham', 'chiswick', 'putney', 'wimbledon']),
    dict(slug='twickenham', name='Twickenham', group='South-west London', borough='Richmond upon Thames',
         lead='Twickenham is a drive west from our shop, just past Richmond.',
         homes='Twickenham is mostly Victorian and Edwardian terraces near the river and the town, with 1930s semis and detached houses further out. That means a good mix of kitchens, bathrooms, loft en-suites, driveways for EV chargers and gardens for decking and fencing.',
         plan=['1930s semis often have driveways, ideal for EV chargers.',
               'Loft en-suites need the drainage route checked before anything else.',
               'We check parking near the stadium area on event days.'],
         popular=['kitchen-fitting-fulham', 'en-suite-fitting-fulham', 'electrics/ev-chargers', 'outside'],
         faqs=[('Do you cover Twickenham?', 'Yes, along with nearby Teddington and Whitton.'),
               ('Can you fit a charger on our drive?', 'Yes. Driveways make EV chargers simple to plan.')],
         near=['richmond', 'chiswick', 'wimbledon', 'cobham']),
    dict(slug='cobham', name='Cobham', group='Surrey', borough='Elmbridge, Surrey',
         lead='We cover Cobham and nearby Elmbridge towns, just as En-Suites & Bathrooms does.',
         homes='Cobham homes are mostly detached and semi-detached houses with driveways and gardens, often with larger kitchens and more bathrooms than a London terrace. Jobs here tend to be bigger: full kitchens, family bathrooms and en-suites, EV chargers on the drive and garden work.',
         plan=['Most houses have driveways, so EV chargers are straightforward.',
               'Bigger kitchens mean more planning on appliances, worktops and islands.',
               'We plan visits to make the most of each trip out to Surrey.'],
         popular=['kitchen-fitting-fulham', 'bathroom-fitting-fulham', 'electrics/ev-chargers', 'outside'],
         faqs=[('Do you really come out to Cobham?', 'Yes. We cover Cobham, Esher, Weybridge and nearby Elmbridge towns.'),
               ('Do you do small jobs in Surrey?', 'We are happy to, and often combine them with a bigger job nearby so the trip is worth it for you.')],
         near=['epsom', 'twickenham', 'wimbledon', 'richmond']),
    dict(slug='epsom', name='Epsom', group='Surrey', borough='Epsom & Ewell, Surrey',
         lead='We cover Epsom and Ewell, as En-Suites & Bathrooms already does.',
         homes='Epsom has a lot of 1930s semis and detached family houses with driveways and gardens, alongside older houses near the town centre. Our work here is mainly kitchens, bathrooms and en-suites, EV chargers and outside work like fencing, patios and bike and bin stores.',
         plan=['Driveways are common, which makes EV chargers simpler to fit.',
               '1930s houses often suit a loft or box-room en-suite.',
               'We plan visits so each trip out to Surrey covers as much as possible.'],
         popular=['kitchen-fitting-fulham', 'en-suite-fitting-fulham', 'electrics/ev-chargers', 'outside'],
         faqs=[('Do you cover Ewell as well as Epsom?', 'Yes, both.'),
               ('Can you fit an en-suite in a 1930s house?', 'Often, yes. We check where the waste can go and what space there is first.')],
         near=['cobham', 'wimbledon', 'twickenham', 'richmond']),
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
    for g in ['Hammersmith & Fulham', 'Kensington & Chelsea', 'South-west London', 'Surrey']:
        items = ''.join(f'<a class="area-card" href="{{{{link:areas/{a["slug"]}}}}}"><b>{escape(a["name"])}</b><span>{escape(a["borough"])}</span></a>' for a in AREAS if a['group'] == g)
        extra = '<a class="area-card" href="{{link:}}"><b>Fulham</b><span>Our shop is here</span></a>' if g == 'Hammersmith & Fulham' else ''
        groups.append(f'<h2 class="h-m" style="margin-top:26px">{escape(g)}</h2><div class="area-cards">{extra}{items}</div>')
    body = _crumbs([('Areas we cover', 'areas')]) + f'''
<section class="wrap" style="padding-top:28px">
<div class="stack" style="gap:18px;max-width:820px">
<p class="kicker">Areas we cover</p>
<h1 class="h-xl">Where we work</h1>
<p class="lead">Our shop is at 287 Munster Road in Fulham. From there we fit kitchens, bathrooms and everything in between across Hammersmith &amp; Fulham, Kensington &amp; Chelsea, south-west London and parts of Surrey.</p>
</div>
</section>
<section class="wrap band" style="padding-top:10px">{''.join(groups)}
<p class="lead" style="margin-top:28px">Not listed? We also take on work in Shepherd’s Bush, Sands End, South Kensington, Holland Park, Notting Hill, Battersea, Clapham, Earlsfield, Southfields, Barnes, Kew, Teddington, East Sheen, Esher, Weybridge, Leatherhead and Walton-on-Thames. Just ask.</p>
</section>'''
    return {'slug': 'areas', 'title': 'Areas We Cover – Fulham, London & Surrey | We Fitt',
            'description': 'We Fitt works across Fulham, Hammersmith, Kensington, Chelsea, Putney, Wandsworth, Chiswick, Wimbledon, Richmond, Twickenham, Cobham and Epsom, from our shop on Munster Road.',
            'crumbs': [('Areas we cover', 'areas')], 'body': body}


AREA_PAGES = [_hub()] + [_area_page(a) for a in AREAS]
AREA_NAMES = [a['name'] for a in AREAS]
