#!/usr/bin/env python3
"""Builds the Pro Choice Roofing site: every page shares one header, footer and set of sections.
Edit the content below, then run:  python3 build.py   (writes the .html files next to this script)."""
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://prochoiceroofer.ie'
GA_ID = 'G-6RHPPKLRVB'  # Google Analytics measurement ID
GREVIEWS = 'https://share.google/2w6pQN1ZPab6vp59k'  # Google Business profile (reviews)
PHONE, TEL, EMAIL = '087 438 5708', 'tel:+353874385708', 'prochoiceroofers@gmail.com'
FB = 'https://www.facebook.com/profile.php?id=61596207241788'

# ---------- icons ----------
def svg(body, cls=''):
    c = f' class="{cls}"' if cls else ''
    return f'<svg{c} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{body}</svg>'
I = {
    'arrow': svg('<path d="M5 12h14M13 6l6 6-6 6"/>', 'arr'),
    'arrowup': svg('<path d="M7 17L17 7M8 7h9v9"/>'),
    'phone': svg('<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>'),
    'mail': svg('<rect x="2" y="4" width="20" height="16" rx="2"/><path d="M22 6l-10 7L2 6"/>'),
    'pin': svg('<path d="M12 22s-8-6.6-8-12a8 8 0 0 1 16 0c0 5.4-8 12-8 12z"/><circle cx="12" cy="10" r="3"/>'),
    'check': svg('<path d="M20 6L9 17l-5-5"/>'),
    'chev': svg('<path d="M6 9l6 6 6-6"/>'),
    'x': svg('<path d="M18 6L6 18M6 6l12 12"/>'),
    'left': svg('<path d="M15 18l-6-6 6-6"/>'),
    'right': svg('<path d="M9 18l6-6-6-6"/>'),
    'bolt': svg('<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>'),
    'shield': svg('<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="M9 12l2 2 4-4"/>'),
    'quote': svg('<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M8 13h8M8 17h5"/>'),
    'star': svg('<path d="M12 2l3.1 6.3 6.9 1-5 4.9 1.2 6.8L12 17.8 5.8 21l1.2-6.8-5-4.9 6.9-1z"/>'),
    'clock': svg('<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>'),
    'house': svg('<path d="M3 11l9-8 9 8"/><path d="M5 9.5V21h14V9.5"/><path d="M10 21v-6h4v6"/>'),
    'wrench': svg('<path d="M14.7 6.3a4 4 0 0 0 5 5L22 14l-8 8-2.3-2.3a4 4 0 0 0-5-5L2 10l8-8z" transform="scale(.9) translate(1.3 1.3)"/>'),
    'layers': svg('<path d="M12 2l10 5-10 5L2 7z"/><path d="M2 17l10 5 10-5M2 12l10 5 10-5"/>'),
    'drop': svg('<path d="M12 2.7l5.7 5.6a8 8 0 1 1-11.4 0z"/>'),
    'chimney': svg('<path d="M3 12l9-8 9 8"/><path d="M15 6.5V3h3v6"/><path d="M5 10.5V21h14V10.5"/>'),
    'gutter': svg('<path d="M3 6h18v3a3 3 0 0 1-3 3H6a3 3 0 0 1-3-3z"/><path d="M17 12v9M7 15v2M11 15v4"/>'),
    'storm': svg('<path d="M19 16.9A5 5 0 0 0 18 7h-1.3A8 8 0 1 0 4 15.3"/><path d="M13 11l-4 6h6l-4 6"/>'),
    'roof': svg('<path d="M2 12L12 3l10 9"/><path d="M6 8.5V5h3"/><path d="M5 12v9h14v-9"/>'),
    'hammer': svg('<path d="M15 12l-8.5 8.5a2.1 2.1 0 0 1-3-3L12 9"/><path d="M17.6 15L22 10.6M20.9 11.7l-4.6-4.6a3 3 0 0 0-2.1-.9h-1.8L10 4l1.8-1.8h3.5a6 6 0 0 1 4.2 1.8l2.6 2.6"/>'),
    'chat': svg('<path d="M21 11.5a8.4 8.4 0 0 1-12.3 7.4L3 21l2-5.4A8.4 8.4 0 1 1 21 11.5z"/>'),
    'search': svg('<circle cx="11" cy="11" r="7"/><path d="M21 21l-4.3-4.3"/>'),
    'broom': svg('<path d="M19.4 2.6l-7.8 7.8"/><path d="M11 9l4 4-3.5 8.5L3 13z"/><path d="M7 17l-2 2"/>'),
    'fb': svg('<path d="M18 2h-3a5 5 0 0 0-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 0 1 1-1h3z"/>'),
}
WA = '<svg viewBox="0 0 32 32" fill="currentColor" aria-hidden="true"><path d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.7c-2 0-4-.5-5.7-1.6l-.4-.2-3.9 1 1-3.8-.3-.4A10.7 10.7 0 1 1 16 26.7zm5.9-8c-.3-.2-1.9-1-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7 0a8.8 8.8 0 0 1-4.4-3.8c-.3-.6.3-.5 1-1.7.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.7 3.7 0 0 0-1.1 2.7 6.4 6.4 0 0 0 1.3 3.4 14.7 14.7 0 0 0 5.7 5c2.1.9 2.9 1 4 .8a3.4 3.4 0 0 0 2.2-1.6 2.8 2.8 0 0 0 .2-1.6c0-.2-.3-.3-.6-.5z"/></svg>'
HOUSE_SVG = '<svg class="house" viewBox="0 0 400 260" fill="none" stroke="#fff" stroke-width="22" stroke-linejoin="miter"><path d="M10 250L170 40l160 210"/><path d="M215 60l45-35 130 225"/><path d="M290 70V20h34v95"/></svg>'

# ---------- content ----------
SERVICES = [
    dict(slug='new-roof-installations', name='New Roof Installations', short='New Roof Installation', icon='roof',
         card='roof-6.jpg', img='roof-installation.jpg',
         summary='Complete new roof installations for homes, extensions and commercial properties. We install slate, tile and flat roofing systems using durable materials designed to provide reliable, long-term protection in the Irish climate.',
         h1='New roof installation contractors Dublin.',
         lead='Professionally installed roofing systems for new builds, extensions and replacement projects across North Dublin and the surrounding areas.',
         eyebrow='New roof installations', h2='New roof installation contractors Dublin.',
         body=['Pro Choice Roofing provides complete new roof installation services for residential and commercial properties throughout Dublin and the surrounding areas.',
               'Whether you are building a new property, adding an extension or replacing an ageing roof, our experienced team will assess your requirements and recommend a roofing system suited to your property, budget and the Irish climate.',
               'We manage every stage of the installation, including roof coverings, underlay, battens, ventilation, flashing and roofline components. Every detail is completed carefully to prevent leaks, improve energy efficiency and deliver lasting protection.',
               'From traditional slate and tiled roofs to modern flat roofing systems, we use durable, weather-resistant materials to produce a secure and professional finish.'],
         feats_title='Every stage of your new roof, handled', feats_eyebrow='What’s included',
         feats=[('roof', 'Slate & tiled roofs', 'Traditional slate and tiled roofs installed with durable, weather-resistant materials.'),
                ('layers', 'Underlay & battens', 'New underlay and battens laid properly beneath every roof covering.'),
                ('storm', 'Ventilation & flashing', 'Ventilation and flashing completed carefully to prevent leaks and condensation.'),
                ('gutter', 'Roofline components', 'Fascia, soffits and guttering finished to match for a complete, professional result.')],
         close=('New roofs', 'Built properly, built to last.', 'New builds, extensions and complete roof replacements, managed from first inspection to the final ridge tile. You get clear advice, a written quote and a roof designed for the Irish weather.'),
         ba=2),
    dict(slug='roof-repairs', name='Roof Repairs', short='Roof Repairs', icon='hammer',
         card='roof-5.jpg', img='roof-installation-2.jpg',
         summary='Professional repairs for leaking roofs, broken or missing tiles, damaged flashing, loose ridge tiles and general wear. We identify the source of the problem and complete the necessary work to prevent further damage.',
         h1='Roof repairs Dublin.', lead='Fast, reliable and professional roof repairs for homes and businesses across Dublin and the surrounding areas.',
         eyebrow='Roof repair specialists Dublin', h2='Fast, reliable & professional.',
         body=['Pro Choice Roofing provides dependable roof repair services for residential and commercial properties across Dublin and the surrounding areas. We repair leaking roofs, damaged flashing, broken or missing tiles, loose ridge tiles, storm damage and other common roofing problems.',
               'Our experienced team will inspect your roof, identify the source of the damage and recommend the most practical repair. Whether you have a small leak or significant weather damage, we work carefully to restore your roof, prevent further water ingress and protect your property.'],
         feats_title='The repairs we carry out every week', feats_eyebrow='Roof repair services',
         feats=[('drop', 'Leaking roofs', 'We find where the water is actually getting in and repair the source, not just the stain.'),
                ('roof', 'Broken or missing tiles', 'Slipped, cracked and missing tiles and slates replaced to match your roof.'),
                ('shield', 'Damaged flashing', 'Worn or lifted flashing repaired or replaced to seal joints against the weather.'),
                ('house', 'Loose ridge tiles', 'Ridge tiles re-bedded and secured so they stay put through the next storm.')],
         close=('Roof repairs', 'Repaired right, the first time.', 'From a single slipped tile to significant weather damage, we inspect properly, explain what we find and repair it to last. Every quote is clear and written before any work starts.'),
         ba=3),
    dict(slug='flat-roofing', name='Flat Roofing', short='Flat Roofing', icon='layers',
         card='roof-4.jpg', img='flat-roofing.jpg',
         summary='Flat roof installation, repair and replacement for extensions, garages and commercial properties. We provide durable, weather-resistant systems with effective drainage and a clean, professional finish.',
         h1='Flat roofing experts Dublin.', lead='Flat roof installation, repairs and replacement for homes, extensions, garages and commercial properties.',
         eyebrow='Flat roofing installation and repairs', h2='Flat roofing installation and repairs across Dublin.',
         body=['Pro Choice Roofing provides professional flat roofing services for homes, extensions, garages and commercial properties throughout Dublin. We install, repair and replace flat roofs using durable materials designed to provide long-term protection against leaks and weather damage.',
               'Whether you need a small leak repaired or a complete flat roof replacement, our team will inspect the existing roof and recommend the most suitable solution. We focus on correct drainage, reliable waterproofing and a clean finish to keep your property protected in every season.'],
         feats_title='From minor leaks to complete flat roof replacements', feats_eyebrow='Flat roofing services',
         feats=[('layers', 'New flat roof installations', 'Professionally installed flat roofing for extensions, garages, homes and commercial properties.'),
                ('roof', 'Flat roof replacements', 'Removal and replacement of worn or damaged flat roofs with a durable, watertight new system.'),
                ('drop', 'Flat roof leak repairs', 'Accurate identification and repair of leaks, damaged joints, cracks and other vulnerable areas.'),
                ('shield', 'Waterproofing and maintenance', 'Preventative maintenance and waterproofing work to extend the life of your existing flat roof.')],
         close=('Flat roofing', 'Reliable & built to last.', 'Pro Choice Roofing provides professional flat roof installation, repair and replacement services for homes and commercial properties. From extensions and garages to larger flat roof areas, we use durable, weather-resistant systems designed to prevent leaks, improve drainage and deliver reliable long-term protection in the Irish climate.'),
         ba=1),
    dict(slug='guttering-fascia-soffit', name='Guttering, Fascia & Soffit', short='Guttering, Fascia & Soffits', icon='gutter',
         card='roof-3.jpg', img='guttering.jpg',
         summary='Installation and repair of guttering, fascia, soffits and downpipes. Our roofline solutions direct rainwater safely away from your property while protecting the roof structure and improving its appearance.',
         h1='Guttering, fascia & soffit work Dublin.', lead='Comprehensive guttering, fascia and soffit installation, repair and replacement for homes and commercial properties.',
         eyebrow='Roofline services', h2='Comprehensive guttering, fascia & soffit services in Dublin.',
         body=['Pro Choice Roofing provides professional guttering, fascia and soffit installation, repair and replacement services for homes and commercial properties. We use durable, weather-resistant materials designed to protect your roofline and direct rainwater safely away from your property.',
               'Whether you need leaking gutters repaired, damaged roofline components replaced or a complete new system installed, our experienced team delivers a clean, reliable finish built to withstand the Irish weather.'],
         feats_title='Complete protection for your roofline', feats_eyebrow='Roofline services',
         feats=[('gutter', 'Guttering installation', 'Durable guttering systems professionally installed to collect rainwater and protect your property from water damage.'),
                ('wrench', 'Gutter repairs', 'Reliable repairs for leaking, cracked, blocked or sagging gutters before they cause more serious property damage.'),
                ('house', 'Fascia and soffits', 'Weather-resistant fascia and soffit installation that protects your roof structure and creates a clean, finished appearance.'),
                ('drop', 'Downpipes and drainage', 'Properly positioned downpipes that safely direct rainwater away from your walls, foundations and surrounding ground.')],
         close=('Guttering, fascia & soffit', 'Complete roofline protection.', 'From new guttering installations and repairs to fascia, soffit and downpipe replacements, our team provides complete roofline solutions for homes and commercial properties. We use durable, weather-resistant materials to prevent leaks, improve drainage and protect your roof structure from the Irish weather. Every installation is completed carefully for a clean, long-lasting finish.'),
         ba=None),
    dict(slug='chimney-repairs', name='Chimney Repairs', short='Chimney Repairs', icon='chimney',
         card='roof-2.jpg', img='chimney-repairs.jpg',
         summary='Chimney repointing, flashing repairs, capping, brickwork repairs and partial rebuilds. We resolve common chimney problems that can allow water to enter and damage the surrounding roof structure.',
         h1='Chimney repairs Dublin.', lead='Reliable chimney repairs that keep your home protected from damp, staining and costly structural damage.',
         eyebrow='Chimney repairs', h2='Reliable repairs that keep your home protected.',
         body=['A damaged chimney can allow water into your roof and lead to damp, staining and costly structural damage. Pro Choice Roofing provides professional chimney repairs throughout Dublin for homes of every size.',
               'We repair cracked chimney stacks, damaged pointing, loose chimney pots, worn lead flashing and leaks around the chimney base. Our team will inspect the problem, explain what is required and provide a clear quote before work begins.'],
         feats_title='Common chimney problems, properly fixed', feats_eyebrow='Chimney services',
         feats=[('hammer', 'Repointing', 'Damaged and crumbling pointing raked out and repointed to keep water out of the stack.'),
                ('shield', 'Lead flashing', 'Worn lead flashing replaced to seal the joint between chimney and roof.'),
                ('chimney', 'Pots & capping', 'Loose chimney pots re-secured and stacks capped to stop rain getting in.'),
                ('house', 'Brickwork & rebuilds', 'Cracked stacks and brickwork repaired, with partial rebuilds where needed.')],
         close=('Chimney repairs', 'Stop the leak at the stack.', 'Leaks around the chimney base are one of the most common causes of damp in Irish homes. We inspect the whole stack, explain what we find and fix it properly, with a clear quote before any work begins.'),
         ba=4),
    dict(slug='emergency-roof-repairs', name='Emergency Roof Repairs', short='Emergency Roof Repairs', icon='storm',
         card='roof-1.jpg', img='before-3.jpg',
         summary='Prompt assistance for roof leaks, storm damage, missing tiles and other urgent roofing problems. We assess the damage, secure the affected area and complete repairs to protect your property.',
         h1='Emergency roof repairs Dublin.', lead='Fast response. Reliable repairs. Urgent help when your home needs protecting, 24/7.',
         eyebrow='Emergency roofing', h2='Fast response. Reliable repairs.',
         body=['Roof damage can quickly lead to serious water damage inside your property. Pro Choice Roofing provides fast and dependable emergency roof repairs throughout Dublin when your home needs urgent protection.',
               'We repair storm-damaged roofs, active leaks, missing or broken tiles, damaged flashing, loose ridge tiles and other urgent roofing problems. Our team will identify the source of the damage and secure the affected area before completing the necessary repairs.',
               'If you notice water entering your property or visible damage following severe weather, contact Pro Choice Roofing as soon as possible. We’ll assess the problem, explain the repair required and work to make your roof safe and watertight again.'],
         feats_title='Fast help when your roof is damaged', feats_eyebrow='Emergency roof repair services',
         feats=[('drop', 'Active roof leaks', 'Fast identification and repair of active leaks to help prevent further water damage inside your property.'),
                ('storm', 'Storm damage repairs', 'Repairs for roofing damage caused by strong winds, heavy rain, fallen debris and severe weather.'),
                ('roof', 'Missing tiles and slates', 'Replacement of missing, loose or broken roof tiles and slates before more serious damage develops.'),
                ('shield', 'Emergency roof protection', 'Damaged areas secured and made watertight while the necessary permanent roofing repairs are completed.')],
         close=('Emergency roofing', 'Fast, reliable roof repairs.', 'Pro Choice Roofing provides prompt emergency roof repairs for leaks, storm damage, missing tiles and other urgent roofing problems. Our experienced team assesses the damage, secures the affected area and completes the necessary repairs to prevent further water entering your property and causing more extensive damage.'),
         ba=None),
]
BA = {
    1: ('before-1.jpg', 'after-1.jpg', 'Roofing Project 01', 'Flat roof & parapet gutter'),
    2: ('before-2.jpg', 'after-2.jpg', 'Roofing Project 02', 'Complete roof replacement'),
    3: ('before-3.jpg', 'after-3.jpg', 'Roofing Project 03', 'Broken tiles replaced'),
    4: ('before-4.jpg', 'after-4.jpg', 'Roofing Project 04', 'Chimney pot & capping'),
}
REVIEWS = [
    ('Michael Mc Donagh', 'Roofing', 'I had Jordan and his team, highly recommended. They did an awesome job, couldn’t be any happier. Thanks again Jordan.'),
    ('Jennie Anne Colette Moynihan', 'Roof repair', 'I was very happy with the work Jordan and his team did on my roof. They arrived quickly, took a number of photos to show me the problem with the roof, and then promptly resolved them. They were very careful when moving through the house.'),
    ('Audrey Smith', 'Guttering, fascias & soffits', 'Had the lads putting up some new guttering, fascias and soffit, and some other bits in the house that needed doing. Couldn’t recommend them highly enough.'),
    ('Anthony Eagers', 'Roofing', 'Very professional, highly recommend. Great work done and great prices.'),
    ('Nathan Power', 'Extension roof repair', 'I have no hesitation in recommending this company. They did a great job repairing the roof of my extension. The rain has been torrential over the past few days and nights, and the roof has stood the test. Great work. Great company.'),
    ('Elaine Cumiskey', 'Roof cleaning and tiles', 'Had James out to clean my roof, replace a few tiles and wash out my gutters. All I can say is it was an amazing job, and I would highly recommend this company. Thanks for your service, James.'),
    ('Stephanie Derbyshire', 'Roof and gutter repairs', 'Very helpful and professional service. James and the team cleaned and repaired our roof and gutters quickly and had everything clean and tidy when they left.'),
    ('Scott Mulready', 'Residential roofing', 'Had Jordan and his team at my house. They did a brilliant job on my roof, arrived on time, polite men. Wouldn’t go anywhere else. Fully recommend for anyone needing anything done.'),
]
AREAS = [('North Dublin', ['Swords', 'Malahide', 'Portmarnock', 'Skerries', 'Rush', 'Balbriggan']),
         ('Dublin City & West', ['Dublin City', 'Clontarf', 'Raheny', 'Artane', 'Blanchardstown', 'Castleknock']),
         ('Kildare', ['Maynooth', 'Leixlip', 'Celbridge', 'Kilcock', 'Clane', 'Naas', 'Newbridge', 'Kildare Town', 'Sallins', 'Straffan']),
         ('Meath & Louth', ['Navan', 'Ashbourne', 'Ratoath', 'Dunboyne', 'Dunshaughlin', 'Trim', 'Drogheda', 'Laytown']),
         ('Wicklow', ['Bray', 'Greystones', 'Enniskerry', 'Delgany', 'Kilcoole', 'Wicklow Town', 'Arklow', 'Blessington'])]
STEPS = [('Inspect & Diagnose', 'We inspect your roof, identify the source of the problem and document any damage that needs attention.'),
         ('Explain & Quote', 'We explain our findings, recommend the right solution and provide a clear written quotation before work begins.'),
         ('Repair & Protect', 'Our team completes the roofing work professionally, checks the finished result and leaves your property clean and tidy.')]
SERVICE_OPTS = ['New Roof Installation', 'Roof Repairs', 'Flat Roofing', 'Chimney Repairs', 'Emergency Roofing', 'Guttering Fascia Soffit']

FAQ = [
    ('How much does a roof repair cost in Dublin?', 'Most small roof repairs in Dublin, such as replacing slipped tiles or re-sealing flashing, cost a few hundred euro. Larger repairs and replacements depend on the size and condition of the roof. We inspect for free and give you a clear written quote before any work starts.'),
    ('Do you charge for a roof inspection or quote?', 'No. Roof inspections and written quotations are free, with no call-out fee and no obligation.'),
    ('Do you do emergency roof repairs?', 'Yes. We are available 24/7 for leaks, storm damage and missing tiles across Dublin, Meath, Kildare, Wicklow and Louth. We secure the roof first to stop further water damage, then complete the permanent repair.'),
    ('Which areas do you cover?', 'All of Dublin, including Dublin 15, Blanchardstown, Castleknock, Swords, Malahide, Clontarf, Raheny and Lucan; Meath, including Navan, Ashbourne, Ratoath, Dunboyne and Trim; Kildare, including Maynooth, Leixlip, Celbridge, Naas and Newbridge; Wicklow, including Bray, Greystones, Wicklow Town and Arklow; and Drogheda in Louth.'),
    ('Are you insured?', 'Yes. Pro Choice Roofing is fully insured, and all workmanship is guaranteed.'),
    ('How long does a new roof take?', 'A typical house re-roof in Dublin takes between three days and a week, depending on size, weather and the roofing system. We give you a timeline with your quote.'),
]
WICKLOW = ['Bray', 'Greystones', 'Enniskerry', 'Delgany', 'Kilcoole', 'Newtownmountkennedy', 'Wicklow Town', 'Arklow', 'Blessington']
MEATH = ['Navan', 'Ashbourne', 'Ratoath', 'Dunboyne', 'Dunshaughlin', 'Clonee', 'Trim', 'Kells', 'Enfield', 'Laytown', 'Bettystown']
KILDARE = ['Maynooth', 'Leixlip', 'Celbridge', 'Kilcock', 'Clane', 'Naas', 'Newbridge', 'Kildare Town', 'Sallins', 'Straffan']
AREA_TOWNS = [t for _, ts in AREAS for t in ts] + ['Dublin 15', 'Lucan', 'Finglas', 'Santry', 'Howth', 'Donabate', 'Clonsilla', 'Ongar']
KW = 'roofers Dublin, roofer Dublin, roof repairs Dublin, roofing contractors Dublin, new roof Dublin, flat roofing Dublin, chimney repairs Dublin, emergency roof repairs Dublin, guttering Dublin, roofers Dublin 15, roofers Meath, roofers Louth, roofers Kildare, roof repairs Kildare, roofers Maynooth, roofers Leixlip, roofers Celbridge, roofers Naas, roofers Newbridge, roofers Meath, roof repairs Meath, roofing contractors Meath, roofers Navan, roofers Ashbourne, roofers Ratoath, roofers Dunboyne, roofers Wicklow, roof repairs Wicklow, roofing contractors Wicklow, roofers Bray, roofers Greystones, roofers Arklow, roofing contractors Kildare, flat roofing Kildare, flat roofing Meath, flat roofing Wicklow, chimney repairs Meath, chimney repairs Wicklow'

AREA_LD = ','.join(f'{{"@type":"Place","name":"{t}"}}' for t in ['Dublin', 'County Wicklow', 'County Kildare', 'County Meath', 'County Louth'] + sorted(set(AREA_TOWNS + MEATH + WICKLOW)))

# ---------- building blocks ----------
from PIL import Image
_DIMS = {}
def dims(f):
    if f not in _DIMS:
        with Image.open(os.path.join(ROOT, 'img', f)) as im: _DIMS[f] = im.size
    return _DIMS[f]

def pic(p, f, alt, chip='', cls=''):
    """A photo box shaped like the photo itself, so nothing gets cropped."""
    w, h = dims(f)
    c = f'<span class="chip">{chip}</span>' if chip else ''
    return f'<div class="ph fit{" " + cls if cls else ""}" style="aspect-ratio:{w}/{h}" data-clip><img src="{p}img/{f}" alt="{alt}" width="{w}" height="{h}" loading="lazy">{c}</div>'

def faq_ld():
    import json
    return json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ]})

def head(p, title, desc, path, kw=''):
    canon = SITE + '/' + path
    return f'''<!doctype html>
<html lang="en-IE">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="keywords" content="{kw or KW}">
<meta name="geo.region" content="IE-D"><meta name="geo.placename" content="Dublin"><meta name="geo.position" content="53.4185;-6.3920"><meta name="ICBM" content="53.4185, -6.3920">
<link rel="canonical" href="{canon}">
<meta name="theme-color" content="#061630">
<meta property="og:type" content="website"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<meta property="og:image" content="{SITE}/img/after-2.jpg"><meta property="og:url" content="{canon}"><meta property="og:locale" content="en_IE">
<link rel="icon" href="{p}img/icon-192.png"><link rel="apple-touch-icon" href="{p}img/icon-192.png">
<link rel="preload" href="{p}assets/fonts/montserrat.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="{p}assets/fonts/manrope.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preconnect" href="https://cdnjs.cloudflare.com" crossorigin><link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>
<link rel="stylesheet" href="{p}assets/style.css?v=18">
<!-- CHEQ / ClickCease click-fraud protection for paid ads -->
<script async src="https://ob.brilliantchap.com/i/c7f624dbaf6b15fe9604167292cc8590.js" class="ct_clicktrue"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}
var cc=null;try{{cc=localStorage.getItem('pcr_consent')}}catch(e){{}}var ok=cc==='yes'?'granted':'denied';
gtag('consent','default',{{ad_storage:ok,ad_user_data:ok,ad_personalization:ok,analytics_storage:ok,wait_for_update:500}});
gtag('set','ads_data_redaction',ok!=='granted');gtag('set','url_passthrough',true);gtag('js',new Date());gtag('config','{GA_ID}');</script>
<script>(function(){{var d=0;function go(){{if(d)return;d=1;var s=document.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtag/js?id={GA_ID}';document.head.appendChild(s)}}
['scroll','pointerdown','keydown','touchstart'].forEach(function(e){{addEventListener(e,go,{{once:true,passive:true}})}});addEventListener('load',function(){{setTimeout(go,2500)}})}})()</script>
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"RoofingContractor","name":"Pro Choice Roofing","url":"{SITE}/","telephone":"+353874385708","email":"{EMAIL}","image":"{SITE}/img/after-2.jpg","logo":"{SITE}/img/logo.png","address":{{"@type":"PostalAddress","streetAddress":"20 Mount Eustace Crescent","addressLocality":"Dublin 15","postalCode":"D15 RY6R","addressCountry":"IE"}},"openingHours":"Mo-Su 00:00-23:59","priceRange":"€€","geo":{{"@type":"GeoCoordinates","latitude":53.4185,"longitude":-6.3920}},"areaServed":[{AREA_LD}],"knowsAbout":["Roof repairs","New roof installation","Flat roofing","Chimney repairs","Emergency roof repairs","Guttering, fascia and soffits","Roof cleaning"],"aggregateRating":{{"@type":"AggregateRating","ratingValue":"4.9","reviewCount":"40","bestRating":"5"}},"sameAs":["{FB}"]}}</script>'''

def header(p, active):
    def on(k): return ' class="on" aria-current="page"' if k == active else ''
    menu = ''.join(f'<a href="{p}{s["slug"]}/"><i>{I[s["icon"]]}</i>{s["name"]}</a>' for s in SERVICES)
    subs = ''.join(f'<a href="{p}{s["slug"]}/">{s["name"]}</a>' for s in SERVICES)
    svc_on = ' class="on"' if active == 'services' else ''
    return f'''<header class="hdr"><div class="wrap">
<a class="brand" href="{p}" aria-label="Pro Choice Roofing home"><img src="{p}img/logo-white.png" alt="Pro Choice Roofing" width="763" height="393"></a>
<nav class="nav" aria-label="Main">
<a href="{p}"{on('home')}>Home</a>
<div class="dd"><a href="{p}services/"{svc_on}>Services {I['chev']}</a><div class="menu">{menu}</div></div>
<a href="{p}portfolio/"{on('portfolio')}>Portfolio</a>
<a href="{p}about/"{on('about')}>About</a>
<a href="{p}roofers-dublin/"{on('areas')}>Areas</a>
<a href="{p}contact/"{on('contact')}>Contact</a>
</nav>
<a class="tel" href="{TEL}">{I['phone']}<span data-cfg="phone">{PHONE}</span></a>
<a class="btn btn-blue qbtn" href="#quote" data-quote aria-expanded="false" aria-controls="qdrop"><span class="q1">Get a free quote</span><span class="q2">Free quote</span> {I['chev']}</a>
<button class="burger" aria-label="Menu" aria-expanded="false"><span></span><span></span></button>
</div>
{qdrop(p)}
</header>
<nav class="mnav" aria-label="Mobile">
<a class="ml" href="{p}">Home <small>01</small></a>
<div class="macc"><button class="ml mtog" type="button" aria-expanded="false">Services <i>{I['right']}</i></button><div class="subs"><a href="{p}services/">All services</a>{subs}</div></div>
<a class="ml" href="{p}portfolio/">Portfolio <small>02</small></a>
<a class="ml" href="{p}about/">About <small>03</small></a>
<a class="ml" href="{p}roofers-dublin/">Areas we cover <small>04</small></a>
<a class="ml" href="{p}contact/">Contact <small>05</small></a>
<a class="btn btn-blue" href="#quote" data-quote>Request a free quote</a>
<a class="btn btn-ghost" href="{TEL}" style="margin-top:12px">{I['phone']} Call {PHONE}</a>
<div class="mfoot">20 Mount Eustace Crescent, Dublin 15 · Available 24/7</div>
</nav>'''

def select(name='service'):
    return f'<select name="{name}"><option value="">Choose a service</option>' + ''.join(f'<option>{o}</option>' for o in SERVICE_OPTS) + '</select>'

def form(p, kind='quote', title='Request a free quote', sub='Free, no-obligation written quotation. We aim to respond to every enquiry within 24 hours.'):
    if kind == 'callback':
        fields = f'''<label class="f"><span>Phone *</span><span class="ptel"><span class="ccode" aria-hidden="true">+353</span><input name="phone" type="tel" autocomplete="tel-national" inputmode="numeric" required maxlength="16" placeholder="85 123 4567" aria-label="Phone number, after +353"></span></label>
<label class="f"><span>Eircode or area (optional)</span><input name="area" autocomplete="postal-code" placeholder="e.g. D15 RY6R or Lucan"></label>
<label class="f full"><span>Name *</span><input name="name" autocomplete="name" required></label>
<label class="f full"><span>Email (optional)</span><input name="email" type="email" autocomplete="email" inputmode="email" maxlength="120" placeholder="you@example.com"></label>'''
        btn = 'Request a callback'
    else:
        email = '<label class="f"><span>Email (optional)</span><input name="email" type="email" autocomplete="email"></label>' if kind == 'full' else '<label class="f full"><span>Email (optional)</span><input name="email" type="email" autocomplete="email" inputmode="email" maxlength="120" placeholder="you@example.com"></label>'
        svc_cls = 'f' if kind == 'full' else 'f full'
        fields = f'''<label class="f"><span>Phone *</span><span class="ptel"><span class="ccode" aria-hidden="true">+353</span><input name="phone" type="tel" autocomplete="tel-national" inputmode="numeric" required maxlength="16" placeholder="85 123 4567" aria-label="Phone number, after +353"></span></label>
<label class="f"><span>Eircode or area (optional)</span><input name="area" autocomplete="postal-code" placeholder="e.g. D15 RY6R or Lucan"></label>
<label class="f{'' if kind == 'full' else ' full'}"><span>Name *</span><input name="name" autocomplete="name" required></label>
{email}<label class="f full"><span>Service (optional)</span>{select()}</label>
<label class="f full"><span>Message (optional)</span><textarea name="message" placeholder="Tell us about the problem or project"></textarea></label>'''
        btn = 'Get a quote'
    return f'''<form class="formcard" data-form novalidate>
<h3>{title}</h3><p class="sub">{sub}</p>
<div class="fmsg" role="status"></div>
<div class="fgrid">{fields}</div>
<input class="hp" name="botcheck" tabindex="-1" autocomplete="off" aria-hidden="true">
<p class="ferr" role="alert" hidden></p>
<button class="btn btn-blue" type="submit">{btn} {I['arrow']}</button>
<p class="fnote">Your details are kept private. See our <a href="{p}privacy-policy/">privacy policy</a>.</p>
</form>'''

def qdrop(p):
    """Quote panel that drops down from under the header (like vantageroofing.ie)."""
    f = form(p, 'full', 'Get a free quote', 'Free, no-obligation written quote. We aim to reply within 24 hours.').replace('<form class="formcard"', '<form class="formcard" id="quote"')
    perks = '<ul class="qperks">' + ''.join(f'<li>{I["check"]}{t}</li>' for t in ['No call-out fee', 'Written quote first', 'Fully insured', '24/7 emergencies']) + '</ul>'
    f = f.replace('<div class="fmsg"', perks + '<div class="fmsg"', 1)
    return f'''<div class="qdrop" id="qdrop" aria-hidden="true" data-lenis-prevent><div class="wrap qdgrid">
<div class="qdside"><span class="eyebrow">Free quotes · no call-out fee</span><h3>Tell us about your roof.</h3>
<p>Free roof inspection and a clear, written quote before any work starts. Serving Dublin, Meath, Kildare &amp; Wicklow.</p>
<a class="qdl" href="{TEL}">{I['phone']}<span><b>Call {PHONE}</b><small>Available 24/7 for emergencies</small></span></a>
<a class="qdl wa" href="https://wa.me/353874385708" data-href="whatsapp" target="_blank" rel="noopener">{WA}<span><b>WhatsApp a photo</b><small>Quickest way to a price</small></span></a>
<a class="qdl" href="mailto:{EMAIL}">{I['mail']}<span><b>Email us</b><small>{EMAIL}</small></span></a>
<button class="qdx" type="button" data-qclose>{I['x']} Close</button></div>
{f}</div></div>'''

def footer(p):
    svc = ''.join(f'<li><a href="{p}{s["slug"]}/">{s["name"]}</a></li>' for s in SERVICES)
    return f'''<footer class="ftr"><div class="wrap">
<div class="cols">
<div><img class="fl" src="{p}img/logo-white.png" alt="Pro Choice Roofing" width="763" height="393" loading="lazy">
<p>Pro Choice Roofing provides reliable roofing services throughout Dublin and the surrounding areas. Contact our team today for a free quote.</p>
<span class="h247">{I['clock'].replace('<svg', '<svg width="14" height="14"')} AVAILABLE 24/7</span></div>
<div><h4>Useful Links</h4><ul><li><a href="{p}">Home</a></li><li><a href="{p}about/">About Us</a></li><li><a href="{p}services/">Services</a></li><li><a href="{p}portfolio/">Our Portfolio</a></li><li><a href="{p}roofers-dublin/">Roofers in Dublin</a></li><li><a href="{p}roofers-meath/">Roofers in Meath</a></li><li><a href="{p}roofers-kildare/">Roofers in Kildare</a></li><li><a href="{p}roofers-wicklow/">Roofers in Wicklow</a></li><li><a href="{p}contact/">Contact Us</a></li></ul></div>
<div><h4>Services</h4><ul>{svc}</ul></div>
<div><h4>Contact Info</h4><ul class="ci">
<li>{I['pin']}<span>20 Mount Eustace Crescent<br>Dublin 15, D15 RY6R, Ireland</span></li>
<li>{I['phone']}<a href="{TEL}" data-cfg="phone">{PHONE}</a></li>
<li>{I['mail']}<a href="mailto:{EMAIL}" data-cfg="email">{EMAIL}</a></li>
<li>{I['fb']}<a href="{FB}" target="_blank" rel="noopener" aria-label="Facebook">Facebook</a></li>
<li>{I['clock']}<span>Open 24/7 for emergencies</span></li></ul></div>
</div>
<div class="base"><span>Copyright © <span data-cfg="year">2026</span> Pro Choice Roofing, All rights reserved.</span>
<nav><a href="{p}cookie-policy/">Cookie Policy</a><a href="#" data-ccopen>Cookie settings</a><a href="{p}privacy-policy/">Privacy Policy</a></nav></div>
</div>
<div class="almlab-credit-row" style="display:flex;justify-content:center;padding:12px 16px 4px"><a class="almlab-credit" href="https://almlabmarketing.com" target="_blank" rel="noopener" aria-label="Website by AlmLab" style="display:inline-flex;align-items:center;gap:6px;color:rgba(255,255,255,.55);font-size:14px;letter-spacing:.04em;line-height:1;text-decoration:none;white-space:nowrap"><span>Website by</span><img src="https://almlabmarketing.com/almlab-credit.png" alt="AlmLab" width="138" height="52" loading="lazy" style="height:52px;width:auto;display:block"></a></div>
</footer>
<nav class="mbar" aria-label="Quick contact"><a href="{TEL}">{I['phone']}<span>Call now</span></a><a class="wa" href="https://wa.me/353874385708" data-href="whatsapp" target="_blank" rel="noopener">{WA}<span>WhatsApp</span></a><a class="q" href="#quote" data-quote-hero>{I['quote']}<span>Get a quote</span></a></nav>
<div class="fab"><a class="ph" href="{TEL}" aria-label="Call {PHONE}">{I['phone']}</a><a class="wa" href="https://wa.me/353874385708" data-href="whatsapp" target="_blank" rel="noopener" aria-label="WhatsApp us">{WA}</a></div>'''

def scripts(p):
    # GSAP, ScrollTrigger and Lenis only drive desktop effects, so phones never download them
    return f'''<script>(function(){{var L=[];if(matchMedia('(pointer:fine) and (min-width:1021px)').matches&&!matchMedia('(prefers-reduced-motion: reduce)').matches)L=['https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js','https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/ScrollTrigger.min.js','https://cdn.jsdelivr.net/npm/lenis@1.1.18/dist/lenis.min.js'];
L.push('{p}assets/site.js?v=18');L.forEach(function(u){{var s=document.createElement('script');s.src=u;s.async=false;document.body.appendChild(s)}})}})()</script>'''

def page(path, active, title, desc, body, intro=False, kw='', ld=''):
    p = '../' * path.count('/')
    head_html = head(p, title, desc, path, kw)
    if ld:
        head_html += f'\n<script type="application/ld+json">{ld}</script>'
    if intro:
        head_html += '\n<script>try{if(matchMedia("(min-width:1021px) and (pointer:fine)").matches&&(!sessionStorage.getItem("pcr_intro")||/[?&]intro/.test(location.search)))document.documentElement.classList.add("intro")}catch(e){}</script>'
    loader = ''
    if intro:
        # intro: slates are laid across the screen from the eaves up, the logo is revealed, then the tiles lift away
        loader = f'''<div id="loader" aria-hidden="true"><div class="slates"></div>
<i class="sheen"></i>
<div class="box"><div class="logo"><img src="{p}img/logo-white.png" alt=""></div><div class="lt">Roofing excellence, built to last</div></div></div>'''
    intro_js = ('<script>' + open(os.path.join(ROOT, 'assets', 'intro.js'), encoding='utf-8').read() + '</script>') if intro else ''
    html = f'''{head_html}
</head>
<body>
<noscript><iframe src="https://ob.brilliantchap.com/ns/c7f624dbaf6b15fe9604167292cc8590.html?ch=" width="0" height="0" style="display:none"></iframe></noscript>
{loader}{intro_js}
{header(p, active)}
<main>
{body(p)}
</main>
{footer(p)}
<div class="cc" id="cc" role="region" aria-label="Cookie choices" hidden><p>We use cookies for analytics &amp; ads. <a href="{p}cookie-policy/">Cookie policy</a></p><div class="ccb"><button class="ccbtn" type="button" data-cc="no">Reject</button><button class="ccbtn y" type="button" data-cc="yes">Accept</button></div></div>
{scripts(p)}
</body>
</html>
'''
    html = responsive(html)
    out = os.path.join(ROOT, path, 'index.html') if path else os.path.join(ROOT, 'index.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, 'w', encoding='utf-8') as f:
        f.write(html)
    print('wrote', os.path.relpath(out, ROOT))

# ---------- responsive images ----------
import re
def variant(f, w):
    """img/NAME.jpg -> img/NAME-{w}.webp (made once, reused on rebuilds)."""
    base, _ = os.path.splitext(f)
    out = f'{base}-{w}.webp'
    src, dst = os.path.join(ROOT, 'img', f), os.path.join(ROOT, 'img', out)
    if not os.path.exists(dst) or os.path.getmtime(dst) < os.path.getmtime(src):
        with Image.open(src) as im:
            im = im.convert('RGBA' if im.mode in ('RGBA', 'LA', 'P') else 'RGB')
            im.thumbnail((w, w * 3))
            im.save(dst, 'WEBP', quality=80, method=6)
    return out

def responsive(html):
    def fix(m):
        tag, pre, f = m.group(0), m.group(1), m.group(2)
        if 'srcset=' in tag or not os.path.exists(os.path.join(ROOT, 'img', f)):
            return tag
        w = dims(f)[0]
        sizes = [x for x in (480, 800) if x < w] + [min(w, 1200)]
        srcset = ', '.join(f'{pre}img/{variant(f, x)} {x}w' for x in sizes)
        if 'class="bg"' in tag: sz = '100vw'
        elif 'logo' in f: sz = '(max-width:760px) 160px, 440px'
        else: sz = '(max-width:760px) 100vw, 50vw'
        return tag.replace(f'src="{pre}img/{f}"', f'src="{pre}img/{f}" srcset="{srcset}" sizes="{sz}"', 1)
    return re.sub(r'<img[^>]*?src="((?:\.\./)*)img/([\w-]+\.(?:jpg|png))"[^>]*>', fix, html)

# ---------- sections ----------
WAURL = 'https://wa.me/353874385708'
def hero_form(p, src, svc=''):
    """Open quote form right under the headline (white card, like vantageroofing.ie): name and phone are required."""
    opts = ''.join(f'<option{" selected" if o == svc else ""}>{o}</option>' for o in SERVICE_OPTS)
    return f"""<form class="hform" data-form data-name="Hero form: {src}" novalidate>
<div class="fmsg" role="status"></div>
<div class="hf-grid">
<label class="f fnm"><span class="sr">Your name (required)</span><input name="name" autocomplete="name" required placeholder="Your name"></label>
<label class="f fph"><span class="sr">Phone number (required)</span><span class="ptel"><span class="ccode" aria-hidden="true">+353</span><input name="phone" type="tel" autocomplete="tel-national" inputmode="numeric" required maxlength="16" placeholder="85 123 4567" aria-label="Phone number, after +353"></span></label>
<label class="f fem"><span class="sr">Email (optional)</span><input name="email" type="email" autocomplete="email" inputmode="email" maxlength="120" placeholder="Email (optional)" aria-label="Email (optional)"></label>
<label class="f"><span class="sr">Your area</span><input name="area" placeholder="Your area"></label>
<label class="f"><span class="sr">Service (optional)</span><select name="service"><option value="">Service (optional)</option>{opts}</select></label>
<p class="ferr" role="alert" hidden></p>
<button class="btn btn-blue" type="submit">Get my free quote {I['arrow']}</button>
</div>
<input type="hidden" name="page" value="{src}">
<input class="hp" name="botcheck" tabindex="-1" autocomplete="off" aria-hidden="true">
<p class="hf-note">Free, no obligation. <a href="{p}privacy-policy/">Privacy policy</a></p>
</form>"""

def waline(p):
    return f'<a class="waoffer" href="{WAURL}" data-href="whatsapp" target="_blank" rel="noopener">{WA}<span>📸 WhatsApp a photo, get a price the same day. No call-out fee.</span></a>'

def phero(p, crumb, h1, lead, img, extra='', form=None, svc=''):
    trail = ''.join(f'<span>/</span><a href="{p}{u}">{t}</a>' for t, u in crumb[:-1])
    return f'''<section class="phero" data-rain>
<img class="bg" src="{p}img/{img}" alt="" fetchpriority="high">
<div class="wrap">
<div class="crumb"><a href="{p}">Home</a>{trail}<span>/</span><b>{crumb[-1][0]}</b></div>
<h1>{h1}</h1>
{hero_form(p, form, svc) + waline(p) if form else ''}
<p class="lead">{lead}</p>
{'' if form else extra}
</div></section>'''

def marquee():
    items = ['New roof installations', 'Roof repairs', 'Flat roofing', 'Chimney repairs', 'Emergency call-outs 24/7', 'Guttering, fascia & soffits', 'Dublin, Meath, Kildare & Wicklow', 'Free written quotes']
    s = ''.join(f'<span>{t}</span>' for t in items)
    return f'<div class="marquee" aria-hidden="true"><div class="track">{s}{s}</div></div>'

def feats():
    f = [('bolt', 'Fast Response', 'Urgent call-outs 24/7'), ('quote', 'Free Roof Quotes', 'Clear, written & fixed'),
         ('shield', 'Fully Insured', 'Roofing specialists'), ('star', '5-Star Rated', 'By Dublin homeowners')]
    cards = ''.join(f'<div class="feat"><i>{I[a]}</i><div><b>{b}</b><span>{c}</span></div></div>' for a, b, c in f)
    return f'<section class="sec tight soft"><div class="wrap"><div class="feats" data-reveal="group">{cards}</div></div></section>'

def services_grid(p, title='Expert roofing. Reliable protection. Built to last.', imgs='card', dark=False, head=True):
    cards = ''
    for i, s in enumerate(SERVICES, 1):
        cards += f'''<a class="scard" href="{p}{s['slug']}/"><img src="{p}img/{s[imgs]}" alt="{s['name']} by Pro Choice Roofing" loading="lazy">
<span class="num">0{i}</span><span class="go">{I['arrow']}</span>
<h3>{s['name']}</h3><p>{s['summary']}</p><span class="tlink">View service {I['arrow']}</span></a>'''
    hd = f'''<div class="sec-head"><div><span class="eyebrow">Our roofing services</span><h2 data-split>{title}</h2></div>
<a class="btn {'btn-ghost' if dark else 'btn-line'}" href="{p}services/">All services {I['arrow']}</a></div>''' if head else ''
    return f'<section class="sec{" dark" if dark else ""}" id="services"><div class="wrap">{hd}<div class="sgrid" data-reveal="group">{cards}</div></div></section>'

def compare(p, n):
    b, a, t, s = BA[n]
    return f'''<figure class="ba"><div class="compare"><img class="after" src="{p}img/{a}" alt="{s}: after, by Pro Choice Roofing" loading="lazy"><img class="before" src="{p}img/{b}" alt="{s}: before" loading="lazy">
<span class="tag l">Before</span><span class="tag r">After</span><span class="handle"></span>
<input type="range" min="0" max="100" value="50" aria-label="Drag to compare before and after"></div>
<figcaption>{t}<span>{s}</span></figcaption></figure>'''

def before_after(p, grid=False, soft=False):
    items = ''.join(compare(p, n) for n in BA)
    inner = f'<div class="ba-grid" data-reveal="group">{items}</div>' if grid else f'<div class="ba-scroll">{items}</div>'
    return f'''<section class="sec{' soft' if soft else ''}" id="work"><div class="wrap">
<div class="sec-head"><div><span class="eyebrow">Before &amp; After</span><h2 data-split>See the Pro Choice difference.</h2></div>
<p>Drag the slider across each project to see the difference our professional roofing work can make.</p></div>
{inner}</div></section>'''

def steps():
    s = ''.join(f'<div class="step"><div class="n">0{i}</div><h3>{a}</h3><p>{b}</p></div>' for i, (a, b) in enumerate(STEPS, 1))
    return f'''<section class="sec soft"><div class="wrap">
<div class="center" style="margin-bottom:48px"><span class="eyebrow">How we work</span><h2 data-split>From roof inspection to completed work.</h2></div>
<div class="steps" data-reveal="group">{s}</div></div></section>'''

def reviews():
    r = ''.join(f'''<div class="review"><div class="stars" aria-label="5 stars">★★★★★</div><q>{t}</q>
<div class="who"><span class="av">{n[0]}</span><div><b>{n}</b><span>Google Review</span><br><span class="job">{j}</span></div></div></div>''' for n, j, t in REVIEWS)
    return f'''<section class="sec deep" data-rain><div class="wrap" style="position:relative;z-index:2">
<div class="sec-head"><div><span class="eyebrow">Customer reviews</span><h2 data-split>Trusted roofing. Recommended by homeowners.</h2></div>
<div><p>See what our customers say about the quality, reliability and professional service delivered by our roofing team.</p>
<a class="rhead" href="{GREVIEWS}" target="_blank" rel="noopener"><span class="stars">★★★★★</span><b>4.9</b><span style="font-size:.85rem;color:rgba(255,255,255,.7)">from 40 Google reviews · Read them all</span></a></div></div>
<div class="rgrid" data-reveal="group">{r}</div>
<div class="btn-row" style="margin-top:34px"><a class="btn btn-blue" href="{GREVIEWS}" target="_blank" rel="noopener">{I['star']} Read all 40 Google reviews {I['arrowup']}</a></div></div></section>'''

def faq(dark=False):
    q = ''.join(f'<details class="qa"><summary>{a}<i>{I["chev"]}</i></summary><p>{b}</p></details>' for a, b in FAQ)
    return f'''<section class="sec{' soft' if not dark else ' deep'}" id="faq"><div class="wrap split" style="align-items:start">
<div><span class="eyebrow">FAQ</span><h2 data-split>Roofing questions, answered.</h2>
<p>The questions Dublin homeowners ask us most. Anything else, call us on <a class="blue" href="{TEL}"><b>{PHONE}</b></a>.</p></div>
<div class="faq" data-reveal>{q}</div></div></section>'''

def areas(p, more=True):
    a = ''.join(f'<div class="area"><h3>{I["pin"]}{t}</h3><div class="chips">{"".join(f"<span>{x}</span>" for x in xs)}</div></div>' for t, xs in AREAS)
    return f'''<section class="sec"><div class="wrap">
<span class="eyebrow">Areas we serve</span><h2 data-split style="max-width:20ch">Professional roofing across Dublin and surrounding areas.</h2>
<p>Pro Choice Roofing provides new roof installations, roof repairs, flat roofing and guttering services throughout Dublin, Meath, Kildare, Wicklow and Louth.</p>
<div class="areas" data-reveal="group">{a}</div>
<div class="callcard" data-reveal><div><h3>Not sure if we cover your area?</h3><p>Call our roofing team and we will be happy to help.</p></div>
<a class="btn btn-white" href="{TEL}">{I['phone']} Call {PHONE}</a></div>
{f'<p style="margin-top:22px;display:flex;gap:22px;flex-wrap:wrap"><a class="tlink" href="{p}roofers-dublin/">Roofers in Dublin {I["arrow"]}</a><a class="tlink" href="{p}roofers-meath/">Roofers in Meath {I["arrow"]}</a><a class="tlink" href="{p}roofers-kildare/">Roofers in Kildare {I["arrow"]}</a><a class="tlink" href="{p}roofers-wicklow/">Roofers in Wicklow {I["arrow"]}</a></p>' if more else ''}
</div></section>'''

def cta(p):
    return f'''<section class="cta">{HOUSE_SVG}<div class="wrap">
<div><span class="eyebrow">Contact Pro Choice Roofing</span><h2 data-split>Need a professional roofing quote?</h2>
<p>Contact our roofing team for a free written quotation. We aim to respond to every enquiry within 24 hours.</p></div>
<div class="btn-row"><a class="btn btn-white" href="{p}contact/">Get a free quote {I['arrow']}</a><a class="btn btn-ghost" href="{TEL}">{I['phone']} {PHONE}</a></div>
</div></section>'''

def talk(p):
    return f'''<section class="sec"><div class="wrap"><div class="talk">
<div class="badge" data-reveal><img src="{p}img/badge.jpg" alt="Pro Choice Roofing: reliable, dependable, experienced" width="600" height="500" loading="lazy">
<div class="in"><span class="eyebrow">Prefer to talk?</span><h3>Speak directly with our roofing team.</h3>
<p>Get honest advice and a free quote for your roofing project. No call-out fees and no pushy sales.</p>
<a class="btn btn-blue" href="{TEL}">{I['phone']} Call {PHONE}</a></div></div>
<div data-reveal>{form(p, 'callback', 'Request a callback', 'Have a member of our team reach out to you to find out more.')}</div>
</div></div></section>'''

# ---------- pages ----------
def home(p):
    trust = ''.join(f'<li>{I["check"]}{t}</li>' for t in ['Free Roof Inspections & Fixed Quotes', 'Fully Insured Roofing Specialists', 'Quality Workmanship, Fully Guaranteed'])
    return f'''<section class="hero hvid">
<video class="bg" muted loop playsinline preload="none" aria-hidden="true"><source src="{p}video/hero-m.mp4" type="video/mp4" media="(max-width:760px)"><source src="{p}video/hero-m.webm" type="video/webm" media="(max-width:760px)"><source src="{p}video/hero.webm" type="video/webm"><source src="{p}video/hero.mp4" type="video/mp4"></video><script>document.currentScript.previousElementSibling.poster="{p}video/hero"+(innerWidth<=760?"-m":"")+"-poster.jpg"</script>
<div class="wrap">
<div>
<a class="gbadge" href="{GREVIEWS}" target="_blank" rel="noopener"><span class="stars">★★★★★</span><b>4.9</b> from 40 Google reviews</a>
<span class="eyebrow">Dublin · Meath · Kildare · Wicklow</span>
<h1>Reliable roofing &amp; roof repair contractors in <span class="blue">Dublin.</span></h1>
{hero_form(p, 'Home')}
{waline(p)}
<p class="lead">Roof repairs, new roofs and 24/7 emergency call-outs, with a written quote first.</p>
<ul class="trust">{trust}</ul>
</div>
<div class="hphoto"><img src="{p}img/roofer-dublin.jpg" alt="Recent roof by Pro Choice Roofing in Dublin" width="1280" height="1454" loading="lazy">
<span class="tag"><i></i>Recent work</span>
<div class="pill"><i>{I['bolt']}</i><div><b>24/7 call-outs</b><span>Emergency roof repairs</span></div></div></div>
</div>
<div class="scroll">Scroll</div>
</section>
{marquee()}
{feats()}
<section class="sec" id="about"><div class="wrap split">
<div>
<span class="eyebrow">About us</span>
<h2 data-split>Roofing excellence, built to last.</h2>
<p class="lead" style="color:var(--ink)">Pro Choice Roofing delivers dependable roofing services for homes and businesses, combining skilled workmanship, quality materials and results built to last.</p>
<p>We provide complete roofing solutions, including new roof installations, roof repairs, flat roofing, roof maintenance and storm damage repairs. From minor leaks to complete roof replacements, every project receives the same professional attention and high standard of workmanship.</p>
<p>Our experienced roofers carefully assess each property before recommending the most effective solution. We provide clear advice, transparent quotations and dependable service, ensuring every roof is completed safely, efficiently and with long-term protection in mind.</p>
<div class="callrow"><a class="btn btn-line" href="{p}about/">More about us {I['arrow']}</a>
<div><small>Prefer to call?</small><a class="num" href="{TEL}">{PHONE}</a></div></div>
</div>
<div class="collage">
<figure data-clip><img src="{p}img/roofer-dublin.jpg" alt="Pro Choice roofer at work in Dublin" width="1280" height="1454" loading="lazy"></figure>
<figure data-clip><img src="{p}img/roof-installation.jpg" alt="New tiled roof being installed" width="600" height="450" loading="lazy"></figure>
<figure data-clip><img src="{p}img/roof-installation-2.jpg" alt="Roofers fitting a new tile roof" width="600" height="450" loading="lazy"></figure>
<figure data-clip><img src="{p}img/roof-cleaning.jpg" alt="Roof cleaning in progress" width="600" height="450" loading="lazy"></figure>
</div>
</div></section>
<section class="sec dark weather" data-rain><div class="big" aria-hidden="true">IRISH WEATHER</div><div class="wrap split rev">
<div>
<span class="eyebrow">Built for Ireland</span>
<h2 data-split>Roofs built for Irish weather.</h2>
<p class="lead">Rain, wind and everything in between, a roof in Ireland has to work harder than most. That’s why we only fit quality materials, installed properly the first time, with clear advice and a transparent quote before any work starts.</p>
<p>Whether it’s a leak that needs fixing this week or a full replacement you’re planning ahead for, you’ll get straight answers and a roof that lasts.</p>
<div class="callrow"><a class="btn btn-blue" href="#quote" data-quote>Get a quote {I['arrow']}</a>
<div><small>Prefer to call?</small><a class="num" href="{TEL}">{PHONE}</a></div></div>
</div>
<div class="vwrap"><span class="frame"></span>
<div class="vcard"><video src="{p}img/hero.mp4" poster="{p}img/hero-poster.jpg" muted loop playsinline preload="metadata" data-autoplay aria-label="Pro Choice Roofing re-roofing a house"></video></div>
<span class="tag"><i></i>On the job</span>
<div class="pill"><i>{I['bolt']}</i><div><b>24/7 call-outs</b><span>Emergency roof repairs</span></div></div>
</div>
</div></section>
{services_grid(p, imgs='card')}
{before_after(p, soft=True)}
<section class="sec"><div class="wrap split">
<div>
<span class="eyebrow">Contact us</span>
<h2 data-split>Every reliable roof begins with the right team.</h2>
<p>Whether you need a new roof installation, roof repairs, flat roofing, chimney repairs, emergency repairs, or new guttering, fascia and soffits, Pro Choice Roofing will protect your property with quality workmanship built to last.</p>
<ul class="ticks"><li>{I['mail']}<a href="mailto:{EMAIL}" data-cfg="email">{EMAIL}</a></li><li>{I['phone']}<a href="{TEL}" data-cfg="phone">{PHONE}</a></li><li>{I['pin']}20 Mount Eustace Crescent, Dublin 15</li></ul>
<a class="btn btn-line" href="{p}contact/">Get a quote {I['arrow']}</a>
</div>
{pic(p, 'roof-6.jpg', 'Pro Choice roofers fitting a Velux window on a slate roof in Dublin', I['star'] + '5-star rated on Google')}
</div></section>
{reviews()}
<section class="sec soft"><div class="wrap split">
<div>
<span class="eyebrow">About us</span>
<h2 data-split>Innovative &amp; experienced.</h2>
<p>Serving Dublin and the surrounding areas, the Pro Choice Roofing team brings extensive practical knowledge to every project. We use proven roofing techniques, dependable materials and careful inspections to deliver long-lasting protection for homes of every size.</p>
<p>Our core services include new roof installations, roof repairs, flat roofing, chimney repairs, guttering, fascias and soffits, and emergency roof repairs. From identifying difficult leaks to completing full roof replacements, our experienced team provides clear advice, professional workmanship and reliable results from start to finish.</p>
<a class="btn btn-line" href="{p}about/">Discover more {I['arrow']}</a>
</div>
<div data-reveal>{form(p, 'quote', 'Get a quote')}</div>
</div></section>
{areas(p)}
{faq()}
{steps()}
{cta(p)}'''

def services_page(p):
    details = ''
    for i, s in enumerate(SERVICES, 1):
        details += f'''<div class="sdetail">{pic(p, s['card'], s['name'] + ' by Pro Choice Roofing, Dublin')}
<div><div class="bign">0{i}</div><h2 style="font-size:clamp(1.6rem,2.6vw,2.2rem)">{s['name']}</h2><p>{s['summary']}</p>
<ul class="ticks">{''.join(f"<li>{I['check']}{f[1]}</li>" for f in s['feats'])}</ul>
<a class="btn btn-blue" href="{p}{s['slug']}/">View service {I['arrow']}</a></div></div>'''
    return f'''{phero(p, [('Services', 'services/')], 'Roofing services in Dublin.', 'New roof installations, roof repairs, flat roofing, guttering, fascia and soffits, chimney repairs and 24/7 emergency roof repairs, across Dublin, Meath, Kildare, Wicklow and Louth.', 'roof-3.jpg', f'<div class="btn-row"><a class="btn btn-blue" href="#quote" data-quote>Request a quote {I["arrow"]}</a><a class="btn btn-ghost" href="{TEL}">{I["phone"]} {PHONE}</a></div>')}
{services_grid(p, title='What we offer.', imgs='card')}
<section class="sec deep"><div class="wrap">
<div class="center" style="margin-bottom:60px"><span class="eyebrow">In detail</span><h2 data-split>Expert roofing. Reliable protection.</h2></div>
{details}</div></section>
{reviews()}
{steps()}
{cta(p)}'''

SVC_OPT = dict(zip([s['slug'] for s in SERVICES], [SERVICE_OPTS[i] for i in (0, 1, 2, 5, 3, 4)]))
def service_page(s):
    def body(p):
        feats_html = ''.join(f'<div class="card"><span class="ico">{I[a]}</span><h3>{b}</h3><p>{c}</p></div>' for a, b, c in s['feats'])
        paras = ''.join(f'<p>{x}</p>' for x in s['body'])
        ba = ''
        if s['ba']:
            ba = f'''<section class="sec soft"><div class="wrap split">
<div><span class="eyebrow">Before &amp; After</span><h2 data-split>See the Pro Choice difference.</h2><p>Drag the slider across the photo to see the difference our professional roofing work can make.</p>
<a class="btn btn-line" href="{p}portfolio/">See all our projects {I['arrow']}</a></div>
<div data-reveal>{compare(p, s['ba'])}</div></div></section>'''
        others = [o for o in SERVICES if o is not s]
        other_cards = ''.join(f'''<a class="scard" href="{p}{o['slug']}/" style="min-height:300px"><img src="{p}img/{o['card']}" alt="" loading="lazy"><span class="go">{I['arrow']}</span><h3>{o['name']}</h3><span class="tlink">View service {I['arrow']}</span></a>''' for o in others[:3])
        ce, ch, ct = s['close']
        return f'''{phero(p, [('Services', 'services/'), (s['name'], s['slug'] + '/')], s['h1'], s['lead'], s['card'], f'<div class="btn-row"><a class="btn btn-blue" href="#quote" data-quote data-svc="{SVC_OPT[s['slug']]}">Get a free quote {I["arrow"]}</a><a class="btn btn-ghost" href="{TEL}">{I["phone"]} Call {PHONE}</a></div>', form=s['name'] if s['slug'] == 'emergency-roof-repairs' else None, svc=SVC_OPT[s['slug']])}
{marquee()}
<section class="sec"><div class="wrap split">
<div><span class="eyebrow">{s['eyebrow']}</span><h2 data-split>{s['h2']}</h2>{paras}
<div class="callrow"><a class="btn btn-blue" href="#quote" data-quote data-svc="{SVC_OPT[s['slug']]}">Request a quote {I['arrow']}</a><div><small>Prefer to call?</small><a class="num" href="{TEL}">{PHONE}</a></div></div></div>
{pic(p, s['img'], s['name'] + ' in Dublin by Pro Choice Roofing', I[s['icon']] + s['name'])}
</div></section>
<section class="sec soft"><div class="wrap">
<div class="center" style="margin-bottom:48px"><span class="eyebrow">{s['feats_eyebrow']}</span><h2 data-split>{s['feats_title']}.</h2></div>
<div class="cards" data-reveal="group">{feats_html}</div></div></section>
{talk(p)}
{ba}
{reviews()}
<section class="sec"><div class="wrap split">
<div><span class="eyebrow">{ce}</span><h2 data-split>{ch}</h2><p>{ct}</p>
<ul class="ticks"><li>{I['check']}Free roof inspections &amp; fixed quotes</li><li>{I['check']}Fully insured roofing specialists</li><li>{I['check']}Quality workmanship, fully guaranteed</li></ul></div>
<div data-reveal>{form(p, 'quote', 'Get a quote')}</div></div></section>
{steps()}
<section class="sec"><div class="wrap"><div class="sec-head"><div><span class="eyebrow">More services</span><h2 data-split>Other ways we can help.</h2></div><a class="btn btn-line" href="{p}services/">All services {I['arrow']}</a></div>
<div class="sgrid" data-reveal="group">{other_cards}</div></div></section>
{cta(p)}'''
    return body

def about_page(p):
    svc = ''.join(f'<div class="card"><span class="ico">{I[s["icon"]]}</span><h3><a href="{p}{s["slug"]}/">{s["name"]}</a></h3><p>{s["summary"]}</p><a class="tlink" href="{p}{s["slug"]}/" style="margin-top:16px">Learn more {I["arrow"]}</a></div>' for s in SERVICES)
    return f'''{phero(p, [('About', 'about/')], 'We deliver top quality roofing projects throughout Dublin.', 'Reliable, experienced roofers for homeowners and commercial clients across North Dublin and the surrounding areas.', 'roof-5.jpg')}
{marquee()}
<section class="sec"><div class="wrap split">
<div><span class="eyebrow">About us</span><h2 data-split>Reliable &amp; experienced.</h2>
<p>Pro Choice Roofing provides professional roofing services for homeowners and commercial clients throughout North Dublin and the surrounding areas. Our experienced team handles projects of every size, from minor roof repairs and storm damage to complete new roof installations.</p>
<p>We take the time to assess each roof properly, explain the available options and recommend the most practical solution for the property. Our focus is always on dependable workmanship, durable materials and clear communication from the initial inspection through to completion.</p>
<p>We specialise in new roof installations, roof repairs, flat roofing, chimney repairs, emergency roofing and guttering, fascia and soffit work. Every project is approached carefully, with close attention paid to weatherproofing, drainage, ventilation and the details that protect a property over the long term.</p>
<p>Whether you have discovered a leak, need an ageing roof replaced or want professional advice before starting a project, Pro Choice Roofing is ready to help. Contact us to arrange an assessment and receive a free written quotation.</p>
<div class="btn-row" style="margin-top:26px"><a class="btn btn-blue" href="{p}portfolio/">Our projects {I['arrow']}</a><a class="btn btn-line" href="{p}contact/">Contact us</a></div></div>
{pic(p, 'roof-5.jpg', 'Newly tiled roof by Pro Choice Roofing in Dublin', I['shield'] + 'Fully insured roofing specialists')}
</div></section>
{feats()}
<section class="sec"><div class="wrap">
<div class="sec-head"><div><span class="eyebrow">Our services</span><h2 data-split>Complete roofing, start to finish.</h2></div>
<p>Pro Choice Roofing provides reliable roofing installations, repairs and maintenance across North Dublin and the surrounding areas.</p></div>
<div class="cards c3" data-reveal="group">{svc}</div></div></section>
{before_after(p, soft=True)}
{reviews()}
{steps()}
{cta(p)}'''

GALLERY = ['roof-6.jpg', 'roof-4.jpg', 'after-3.jpg', 'roof-5.jpg', 'roof-2.jpg', 'after-2.jpg', 'roof-3.jpg', 'roof-1.jpg', 'after-1.jpg', 'before-2.jpg', 'after-4.jpg', 'roof-cleaning.jpg']
def portfolio_page(p):
    g = ''.join(f'<a class="tile" href="{p}img/{x}"><img src="{p}img/{x}" alt="Roofing project in Dublin by Pro Choice Roofing" width="{dims(x)[0]}" height="{dims(x)[1]}" loading="lazy"></a>' for x in GALLERY)
    return f'''{phero(p, [('Portfolio', 'portfolio/')], 'Our portfolio.', 'Real roofs, real results. Recent roofing projects completed by the Pro Choice team across Dublin and the surrounding areas.', 'after-2.jpg')}
<section class="sec"><div class="wrap">
<div class="sec-head"><div><span class="eyebrow">Gallery</span><h2 data-split>Recent jobs.</h2></div><p>Tap any photo to see it full size.</p></div>
<div class="boxes" data-reveal="group">{g}</div></div></section>
{before_after(p, grid=True, soft=True)}
{cta(p)}'''

def contact_page(p):
    return f'''<section class="phero chero" data-rain>
<img class="bg" src="{p}img/roof-6.jpg" alt="" fetchpriority="high">
<div class="wrap chgrid">
<div class="chhead"><div class="crumb"><a href="{p}">Home</a><span>/</span><b>Contact</b></div>
<h1>Get a free roofing quote.</h1>
<p class="lead">Urgent roof repair, a new roof or a quote for planned work: tell us about it and we will get back to you within 24 hours.</p></div>
<div class="chform">{form(p, 'full', 'Send us a message', 'Free, no-obligation quotation. We aim to respond within 24 hours.')}</div>
<ul class="clist">
<li><a href="{TEL}">{I['phone']}<span><small>Call us · 24/7</small><b data-cfg="phone">{PHONE}</b></span></a></li>
<li><a href="https://wa.me/353874385708" data-href="whatsapp" target="_blank" rel="noopener">{WA}<span><small>WhatsApp</small><b>Send us a photo</b></span></a></li>
<li><a href="mailto:{EMAIL}">{I['mail']}<span><small>Email</small><b data-cfg="email">{EMAIL}</b></span></a></li>
<li><a href="{FB}" target="_blank" rel="noopener" aria-label="Facebook">{I['fb']}<span><small>Facebook</small><b>Follow us on Facebook</b></span></a></li>
<li><span class="nolink">{I['pin']}<span><small>Address</small><b>20 Mount Eustace Crescent, Dublin 15, D15 RY6R</b></span></span></li>
</ul>
</div></section>
<section class="sec"><div class="wrap">
<div class="sec-head"><div><span class="eyebrow">Find us</span><h2 data-split>Based in Dublin 15.</h2></div><p>We cover all of Dublin, Meath, Kildare, Wicklow and Louth. Not sure if we cover you? Call <a class="blue" href="{TEL}"><b>{PHONE}</b></a>.</p></div>
<div class="map"><iframe title="Pro Choice Roofing location map" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://maps.google.com/maps?q=20%20Mount%20Eustace%20Crescent%2C%20Dublin%2015%2C%20D15%20RY6R&amp;z=14&amp;output=embed"></iframe></div>
</div></section>
{cta(p)}'''

def dublin_page(p):
    towns = ''.join(f'<span>{t}</span>' for t in sorted(set(AREA_TOWNS)))
    return f'''{phero(p, [('Roofers in Dublin', 'roofers-dublin/')], 'Roofers in Dublin you can rely on.', 'Local Dublin 15 roofers covering all of Dublin. Written quote first, 24/7 call-outs.', 'roof-6.jpg', form='Roofers in Dublin')}
{marquee()}
<section class="sec"><div class="wrap split">
<div><span class="eyebrow">Local Dublin roofers</span><h2 data-split>A roofing company based in Dublin 15.</h2>
<p>We are based at Mount Eustace in Dublin 15, so we can be with you quickly anywhere in Dublin, from Blanchardstown, Castleknock and Clonsilla to Swords, Malahide, Clontarf and the city centre.</p>
<p>Dublin roofs take a beating from the Irish weather. Most of the calls we get are for slipped and broken tiles, leaks around chimneys and Velux windows, worn flat roofs on extensions and blocked or leaking gutters. We find the cause, fix it properly and give you a written quote before any work starts.</p>
<p>Whether it is a quick repair, a full re-roof or an emergency after a storm, you deal directly with an experienced, fully insured roofer.</p>
<div class="chips big">{towns}</div>
<div class="callrow"><a class="btn btn-blue" href="#quote" data-quote>Get a free quote {I['arrow']}</a><div><small>Prefer to call?</small><a class="num" href="{TEL}">{PHONE}</a></div></div></div>
{pic(p, 'roof-4.jpg', 'Pro Choice roofers re-tiling a house in Dublin', I['pin'] + 'Dublin, Meath, Kildare &amp; Wicklow')}
</div></section>
{services_grid(p, title='Roofing services across Dublin.', imgs='card')}
{areas(p, more=False)}
{reviews()}
{faq()}
{cta(p)}'''

def kildare_page(p):
    towns = ''.join(f'<span>{t}</span>' for t in KILDARE)
    return f"""{phero(p, [('Roofers in Kildare', 'roofers-kildare/')], 'Roofers in Kildare you can rely on.', 'Minutes from Leixlip and Maynooth. Written quote first, 24/7 call-outs.', 'roof-5.jpg', form='Roofers in Kildare')}
{marquee()}
<section class="sec"><div class="wrap split">
<div><span class="eyebrow">Local Kildare roofers</span><h2 data-split>Minutes from Maynooth, Leixlip and Celbridge.</h2>
<p>Our base in Dublin 15 sits right on the Kildare border, so we can be on your roof quickly anywhere in north Kildare, from Leixlip, Maynooth and Celbridge to Kilcock, Clane and Straffan, and down to Naas, Sallins, Newbridge and Kildare Town.</p>
<p>We repair leaking roofs, slipped and broken tiles, chimneys, flat roofs on extensions and worn guttering, fascias and soffits, and we fit complete new roofs on homes and commercial buildings across the county.</p>
<p>Every job starts with a free inspection and a clear written quote before any work begins, and you deal directly with an experienced, fully insured roofer.</p>
<div class="chips big">{towns}</div>
<div class="callrow"><a class="btn btn-blue" href="#quote" data-quote>Get a free quote {I['arrow']}</a><div><small>Prefer to call?</small><a class="num" href="{TEL}">{PHONE}</a></div></div></div>
{pic(p, 'roof-6.jpg', 'Pro Choice roofers working on a slate roof near Kildare', I['pin'] + 'Kildare &amp; Dublin')}
</div></section>
{services_grid(p, title='Roofing services across Kildare.', imgs='card')}
{areas(p, more=False)}
{reviews()}
{faq()}
{cta(p)}"""

def county_page(name, slug, towns, lead, h2, paras, img, alt):
    def body(p):
        chips = ''.join(f'<span>{t}</span>' for t in towns)
        ps = ''.join(f'<p>{x}</p>' for x in paras)
        return f"""{phero(p, [(f'Roofers in {name}', slug)], f'Roofers in {name} you can rely on.', lead, img, f'<div class="btn-row"><a class="btn btn-blue" href="#quote" data-quote>Get a free quote {I["arrow"]}</a><a class="btn btn-ghost" href="{TEL}">{I["phone"]} {PHONE}</a></div>')}
{marquee()}
<section class="sec"><div class="wrap split">
<div><span class="eyebrow">Local {name} roofers</span><h2 data-split>{h2}</h2>{ps}
<div class="chips big">{chips}</div>
<div class="callrow"><a class="btn btn-blue" href="#quote" data-quote>Get a free quote {I['arrow']}</a><div><small>Prefer to call?</small><a class="num" href="{TEL}">{PHONE}</a></div></div></div>
{pic(p, 'roof-6.jpg' if img != 'roof-6.jpg' else 'roof-5.jpg', alt, I['pin'] + name + ' &amp; Dublin')}
</div></section>
{services_grid(p, title=f'Roofing services across {name}.', imgs='card')}
{areas(p, more=False)}
{reviews()}
{faq()}
{cta(p)}"""
    return body

meath_page = county_page('Meath', 'roofers-meath/', MEATH,
    'Pro Choice Roofing covers all of Meath from our base in Dublin 15, minutes from Dunboyne, Clonee and Ratoath. Roof repairs, new roofs, flat roofs, chimneys, guttering and 24/7 emergency call-outs.',
    'Minutes from Dunboyne, Ratoath and Ashbourne.',
    ['Our base in Dublin 15 is right beside the Meath border, so we can be with you quickly anywhere in the county, from Dunboyne, Clonee, Ratoath and Ashbourne to Navan, Trim, Kells, Enfield and the coast at Laytown and Bettystown.',
     'We repair leaking roofs, slipped and broken tiles, chimneys, flat roofs on extensions and worn guttering, fascias and soffits, and we fit complete new roofs on homes and commercial buildings across Meath.',
     'Every job starts with a free inspection and a clear written quote before any work begins, and you deal directly with an experienced, fully insured roofer.'],
    'roof-4.jpg', 'Pro Choice roofers re-tiling a house in Meath')
wicklow_page = county_page('Wicklow', 'roofers-wicklow/', WICKLOW,
    'Pro Choice Roofing covers Wicklow from Bray and Greystones down to Wicklow Town and Arklow, and west to Blessington. Roof repairs, new roofs, flat roofs, chimneys, guttering and 24/7 emergency call-outs.',
    'From Bray and Greystones to Arklow.',
    ['We cover the whole of Wicklow, from Bray, Greystones, Enniskerry, Delgany and Kilcoole down the coast to Wicklow Town and Arklow, and inland to Newtownmountkennedy and Blessington.',
     'Coastal and hillside Wicklow roofs take the worst of the wind and rain. We repair storm damage, slipped and missing tiles, leaking chimneys and Velux windows, worn flat roofs and gutters, and we fit complete new roofs.',
     'Every job starts with a free inspection and a clear written quote before any work begins, and you deal directly with an experienced, fully insured roofer.'],
    'roof-3.jpg', 'Pro Choice roofers fitting a new roof in Wicklow')

COOKIES = [('pcr_intro', 'Session storage', 'Remembers that the opening animation has already played, so it only shows once per visit.', 'End of session'),
           ('pcr_consent', 'Local storage', 'Remembers whether you accepted or rejected cookies, so we don’t ask again.', 'Until you clear it')]
STATS = [('_ga', 'Google Analytics', 'Tells visits apart so we can count visitors and see which pages they use.', '2 years'),
         ('_ga_*', 'Google Analytics', 'Keeps track of your current visit (session).', '2 years'),
         ('_gcl_au', 'Google Ads', 'Lets us see when a visit from one of our Google ads leads to an enquiry.', '90 days')]
def cookie_page(p):
    rows = ''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td></tr>' for a, b, c, d in COOKIES)
    srows = ''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td></tr>' for a, b, c, d in STATS)
    return f'''{phero(p, [('Cookie Policy', 'cookie-policy/')], 'Cookie policy.', 'How this website uses cookies and similar technologies.', 'roof-3.jpg')}
<section class="sec"><div class="wrap article">
<p>This page explains how we use cookies and similar technologies on our website. Cookies are small text files that are stored on your device when you visit a website. They help a site work properly and can help its owner understand how visitors use it. We are committed to respecting your privacy and being transparent about the data we collect. For more information on how we handle your personal data, please see our <a class="blue" href="{p}privacy-policy/">Privacy Policy</a>.</p>
<h2>Essential</h2>
<p>Essential storage enables basic functions and is necessary for the website to work properly. It does not identify you.</p>
<table><thead><tr><th>Name</th><th>Type</th><th>Description</th><th>Duration</th></tr></thead><tbody>{rows}</tbody></table>
<h2>Statistics &amp; marketing</h2>
<p>With your consent, we use Google Analytics to understand how visitors use the site, and Google Ads to measure whether our ads lead to enquiries. These cookies are only set after you click <b>Accept</b> on the cookie banner. If you reject them, Google receives only basic, cookieless signals with no identifiers. You can change your choice at any time with the <b>Cookie settings</b> link at the bottom of every page.</p>
<table><thead><tr><th>Name</th><th>Provider</th><th>Description</th><th>Duration</th></tr></thead><tbody>{srows}</tbody></table>
<h2>Ad click protection</h2>
<p>We use a click-fraud protection service (CHEQ / ClickCease) on this website. It checks visits that arrive from our paid ads to detect bots and fake clicks, so we are not charged for them. It may read technical information about your device and visit, such as IP address and browser details, for that purpose only.</p>
<h2>Third-party content</h2>
<p>Our contact page shows an embedded Google Map. Google may set its own cookies when the map loads. See <a class="blue" href="https://policies.google.com/privacy" target="_blank" rel="noopener">Google’s privacy policy</a> for details. Fonts are served by Google Fonts.</p>
<h2>Managing cookies</h2>
<p>You can block or delete cookies and site data at any time in your browser settings. Blocking essential storage will not stop the site from working; the opening animation may simply play again.</p>
<h2>Contact</h2>
<p>Questions about this policy? Email <a class="blue" href="mailto:{EMAIL}">{EMAIL}</a> or call <a class="blue" href="{TEL}">{PHONE}</a>.</p>
</div></section>
{cta(p)}'''

def privacy_page(p):
    return f'''{phero(p, [('Privacy Policy', 'privacy-policy/')], 'Privacy policy.', 'How Pro Choice Roofing collects, uses and protects your personal information.', 'roof-4.jpg')}
<section class="sec"><div class="wrap article">
<p>Pro Choice Roofing (“we”, “us”) respects your privacy. This policy explains what personal information we collect through this website and how we use it, in line with the General Data Protection Regulation (GDPR) and Irish data protection law.</p>
<h2>Who we are</h2>
<p>Pro Choice Roofing, 20 Mount Eustace Crescent, Dublin 15, D15 RY6R, Ireland. Email <a class="blue" href="mailto:{EMAIL}">{EMAIL}</a>, phone <a class="blue" href="{TEL}">{PHONE}</a>.</p>
<h2>What we collect</h2>
<p>When you send a quote request, callback request or message, we collect the details you give us: your name, phone number, email address, the service you are interested in and your message. We do not collect any other personal information through this website.</p>
<h2>How we use it</h2>
<ul><li>To respond to your enquiry and arrange a roof inspection or quotation.</li><li>To carry out and follow up on work you have asked us to do.</li><li>To keep records required for accounting and legal purposes.</li></ul>
<p>Our legal basis is taking steps at your request before entering into a contract, and our legitimate interest in replying to enquiries. We never sell your information or use it for unrelated marketing.</p>
<h2>How long we keep it</h2>
<p>Enquiries that do not lead to work are deleted within 12 months. Records relating to completed work are kept for as long as required by law.</p>
<h2>Sharing</h2>
<p>We only share your information with service providers that help us run our business (such as our email provider), and only as needed. We do not transfer it outside the EEA except where appropriate safeguards are in place.</p>
<h2>Your rights</h2>
<p>You can ask to access, correct or delete your personal data, restrict or object to how we use it, or ask for a copy. Contact us using the details above. You also have the right to complain to the Data Protection Commission (dataprotection.ie).</p>
<h2>Cookies</h2>
<p>See our <a class="blue" href="{p}cookie-policy/">Cookie Policy</a>.</p>
</div></section>
{cta(p)}'''

if __name__ == '__main__':
    T = ' | Pro Choice Roofing'
    import json
    pages = []
    def P(path, *a, **k): pages.append(path); page(path, *a, **k)
    P('', 'home', 'Roofers Dublin, Meath, Kildare & Wicklow | Roof Repairs & New Roofs | Pro Choice Roofing',
      'Pro Choice Roofing: trusted roofers in Dublin 15 covering Dublin, Meath, Kildare and Wicklow. Roof repairs, new roofs, flat roofing, chimneys, guttering and 24/7 emergency repairs. Free quotes.', home, intro=True, ld=faq_ld())
    P('services/', 'services', 'Roofing Services Dublin' + T, 'New roof installations, roof repairs, flat roofing, guttering, fascia & soffits, chimney repairs and emergency roof repairs across Dublin.', services_page)
    for s in SERVICES:
        P(s['slug'] + '/', 'services', s['h1'].rstrip('.') + ', Meath, Kildare & Wicklow' + T, s['summary'], service_page(s),
          kw=f"{s['name'].lower()} Dublin, {s['short'].lower()} Dublin, roofers Dublin, roofing contractors Dublin, {s['name'].lower()} Kildare, {s['name'].lower()} Wicklow, {s['name'].lower()} Meath, {s['name'].lower()} Louth")
    P('roofers-dublin/', 'areas', 'Roofers in Dublin | Local Dublin 15 Roofing Company' + T, 'Local roofers in Dublin 15 covering Blanchardstown, Castleknock, Swords, Malahide, Clontarf, Lucan and all of Dublin, plus Meath, Kildare, Wicklow and Louth. Free quotes, 24/7 emergency repairs.', dublin_page, ld=faq_ld())
    P('roofers-kildare/', 'areas', 'Roofers in Kildare | Maynooth, Leixlip, Celbridge & Naas' + T, 'Roofers covering Maynooth, Leixlip, Celbridge, Kilcock, Clane, Naas, Newbridge and all of north Kildare. Roof repairs, new roofs, flat roofs and chimneys. Free quotes, 24/7 emergency repairs.', kildare_page, ld=faq_ld(),
      kw='roofers Kildare, roof repairs Kildare, roofers Maynooth, roofers Leixlip, roofers Celbridge, roofers Kilcock, roofers Naas, roofers Newbridge, flat roofing Kildare, chimney repairs Kildare')
    P('roofers-meath/', 'areas', 'Roofers in Meath | Navan, Ashbourne, Ratoath & Dunboyne' + T, 'Roofers covering Navan, Ashbourne, Ratoath, Dunboyne, Dunshaughlin, Trim and all of Meath. Roof repairs, new roofs, flat roofs and chimneys. Free quotes, 24/7 emergency repairs.', meath_page, ld=faq_ld(),
      kw='roofers Meath, roof repairs Meath, roofers Navan, roofers Ashbourne, roofers Ratoath, roofers Dunboyne, roofers Trim, flat roofing Meath, chimney repairs Meath, new roof Meath')
    P('roofers-wicklow/', 'areas', 'Roofers in Wicklow | Bray, Greystones, Wicklow Town & Arklow' + T, 'Roofers covering Bray, Greystones, Enniskerry, Wicklow Town, Arklow, Blessington and all of Wicklow. Roof repairs, new roofs, flat roofs and chimneys. Free quotes, 24/7 emergency repairs.', wicklow_page, ld=faq_ld(),
      kw='roofers Wicklow, roof repairs Wicklow, roofers Bray, roofers Greystones, roofers Wicklow Town, roofers Arklow, roofers Blessington, flat roofing Wicklow, chimney repairs Wicklow, new roof Wicklow')
    P('portfolio/', 'portfolio', 'Roofing Projects Dublin: Before & After' + T, 'Before and after roofing projects and recent jobs by Pro Choice Roofing in Dublin.', portfolio_page)
    P('about/', 'about', 'About Our Dublin Roofers' + T, 'Pro Choice Roofing: reliable, experienced roofers for homes and businesses across North Dublin, Meath, Kildare, Wicklow and Louth.', about_page)
    P('contact/', 'contact', 'Contact Us: Free Roofing Quote Dublin' + T, 'Contact Pro Choice Roofing for a free roofing quote in Dublin. Call 087 438 5708, WhatsApp or email prochoiceroofers@gmail.com.', contact_page)
    P('cookie-policy/', '', 'Cookie Policy' + T, 'How the Pro Choice Roofing website uses cookies.', cookie_page)
    P('privacy-policy/', '', 'Privacy Policy' + T, 'How Pro Choice Roofing handles your personal information.', privacy_page)
    with open(os.path.join(ROOT, 'sitemap.xml'), 'w') as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(
            f'<url><loc>{SITE}/{x}</loc><priority>{"1.0" if not x else "0.9" if x in ("roofers-dublin/", "services/") else "0.6" if "policy" in x else "0.8"}</priority></url>\n' for x in pages) + '</urlset>\n')
    with open(os.path.join(ROOT, 'robots.txt'), 'w') as f:
        f.write(f'User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n')
