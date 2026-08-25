#!/usr/bin/env python3
# Devine Self Storage — multi-page static build (Corvane Systems)
# URL structure mirrors devineselfstorage.net exactly. All rental/login
# actions link OUT to Storable Easy portals. No pricing on site.
import os, html

ROOT = "site"
PHONE = "(210) 241-5241"; PHONE_TEL = "2102415241"
DOMAIN = "https://www.devineselfstorage.net"

# ── Storable portals (placeholder = subdomain roots; swap for Unit Table links)
PORTALS = {
    1: "https://devineselfstorage.storageunitsoftware.com",
    2: "https://devineselfstorage2.storageunitsoftware.com",
    3: "https://devineselfstorage3.storageunitsoftware.com",
}

LOCS = {
    1: dict(name="Devine Self Storage #1", short="Colonial Pkwy",
            addr="126 W Colonial Parkway", path="/pages/rent",
            lat=29.152644, lng=-98.894585,
            hero="images/devine-self-storage-colonial-parkway-devine-tx.jpg",
            photos=["devine-self-storage-colonial-parkway-devine-tx.jpg",
                    "devine-self-storage-storage-unit-doors-devine-tx.jpg",
                    "devine-self-storage-lighted-units-night-devine-tx.jpg",
                    "devine-self-storage-security-cameras-devine-tx.jpg"],
            units=[("10 × 10","Fits an entire family room or two full bedrooms, plus boxes."),
                   ("10 × 15","Fits three full bedrooms and larger items like a piano, couches, or tables."),
                   ("10 × 20","Fits a multi-bedroom house, including oversized items and appliances.")],
            neighbor=None),
    2: dict(name="Devine Self Storage #2", short="State Hwy 132 N",
            addr="388 State Hwy 132 N", path="/pages/state-hwy",
            lat=29.16893, lng=-98.90630,
            hero="images/devine-self-storage-2-signage-state-hwy-132-devine-tx.jpg",
            photos=["devine-self-storage-drive-up-units-state-hwy-devine-tx.jpg",
                    "devine-self-storage-drive-aisle-state-hwy-devine-tx.jpg",
                    "devine-self-storage-lighted-units-night-devine-tx.jpg",
                    "devine-self-storage-security-cameras-devine-tx.jpg"],
            units=[("10 × 10","Fits an entire family room or two full bedrooms, plus boxes."),
                   ("10 × 15","Fits three full bedrooms and larger items like a piano, couches, or tables."),
                   ("10 × 20","Fits a multi-bedroom house, including oversized items and appliances.")],
            neighbor="Located right next to Devine Self Storage #3."),
    3: dict(name="Devine Self Storage #3", short="State Hwy 132 N",
            addr="388 State Hwy 132 N", path="/pages/state-hwy-3",
            lat=29.16901, lng=-98.90598,
            hero="images/devine-self-storage-numbered-units-devine-tx.jpg",
            photos=["devine-self-storage-wide-drive-aisles-devine-tx.jpg",
                    "devine-self-storage-unit-rows-devine-tx.jpg",
                    "devine-self-storage-gated-yard-devine-tx.jpg",
                    "devine-self-storage-fenced-facility-devine-tx.jpg"],
            units=[("10 × 10","Fits an entire family room or two full bedrooms, plus boxes."),
                   ("10 × 15","Fits three full bedrooms and larger items like a piano, couches, or tables."),
                   ("10 × 20","Fits a multi-bedroom house, including oversized items and appliances.")],
            neighbor="Located right next to Devine Self Storage #2."),
}

CSS = """
:root{--maroon:#7D2027;--maroon-dk:#5A1519;--gold:#E9B44C;--gold-ink:#3A1E08;
--ink:#1E1215;--ink-2:#4A3A3E;--ink-3:#8A777B;--line:#EADFE0;--bg:#FFFFFF;--bg-2:#F8F4F2}
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth}
body{font-family:'Barlow',sans-serif;color:var(--ink);background:var(--bg);line-height:1.55;font-weight:500}
img{max-width:100%;display:block}
.display{font-family:'Barlow Condensed',sans-serif;font-weight:800;text-transform:uppercase;line-height:.94;letter-spacing:.005em}
.kicker{font-family:'Barlow Condensed',sans-serif;font-weight:700;text-transform:uppercase;letter-spacing:.16em;font-size:14px;color:var(--maroon);margin-bottom:10px}
section{padding:88px 5vw}.container{max-width:1140px;margin:0 auto}
.btn{display:inline-flex;align-items:center;gap:9px;font-family:'Barlow Condensed',sans-serif;font-weight:700;text-transform:uppercase;letter-spacing:.07em;font-size:17px;padding:14px 28px;border-radius:8px;border:none;cursor:pointer;text-decoration:none;transition:transform .15s,filter .2s;white-space:nowrap}
.btn:hover{transform:translateY(-2px)}
.btn-gold{background:var(--gold);color:var(--gold-ink);box-shadow:0 6px 18px rgba(233,180,76,.4)}
.btn-maroon{background:var(--maroon);color:#fff}.btn-maroon:hover{background:var(--maroon-dk)}
.btn-ghost{background:rgba(255,255,255,.12);color:#fff;box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.3)}
.util{background:var(--ink);color:rgba(255,255,255,.85);font-size:13.5px;font-weight:600;padding:8px 5vw;display:flex;justify-content:space-between;gap:14px}
.util a{color:#fff;text-decoration:none;font-weight:700}.util a:hover{color:var(--gold)}
.util .dot{display:flex;align-items:center;gap:8px}
.util .dot::before{content:'';width:7px;height:7px;border-radius:50%;background:#3DDC84;box-shadow:0 0 0 3px rgba(61,220,132,.25)}
nav{position:sticky;top:0;z-index:200;background:rgba(255,255,255,.94);backdrop-filter:blur(12px);border-bottom:1px solid var(--line);padding:0 5vw;height:74px;display:flex;align-items:center;justify-content:space-between;gap:18px}
.brand{font-family:'Barlow Condensed',sans-serif;font-weight:800;text-transform:uppercase;font-size:26px;color:var(--ink);text-decoration:none;line-height:1}
.brand b{color:var(--maroon)}
.nav-links{display:flex;gap:4px;list-style:none;align-items:center}
.nav-links a,.nav-links .drop>span{display:inline-block;font-weight:600;font-size:15px;line-height:1.25;color:var(--ink-2);text-decoration:none;padding:9px 13px;border-radius:6px;vertical-align:middle}
.nav-links a:hover{color:var(--maroon);background:var(--bg-2)}
.nav-links .drop{position:relative}
.nav-links .drop>span{cursor:pointer}
.nav-links .menu{display:none;position:absolute;top:100%;left:0;background:#fff;border:1px solid var(--line);border-radius:10px;min-width:230px;box-shadow:0 14px 34px rgba(30,18,21,.12);padding:8px}
.nav-links .drop:hover .menu{display:block}
.nav-links .menu a{display:block;padding:10px 12px}
.hero{position:relative;color:#fff;min-height:72vh;display:flex;align-items:center;padding:90px 5vw;background:var(--ink)}
.hero-img{position:absolute;inset:0;object-fit:cover;width:100%;height:100%;opacity:.55}
.hero-grad{position:absolute;inset:0;background:linear-gradient(100deg,rgba(30,18,21,.92) 20%,rgba(125,32,39,.55) 70%,rgba(30,18,21,.25))}
.hero-in{position:relative;z-index:2;max-width:820px}
.hero h1{font-size:clamp(44px,7vw,84px);margin-bottom:20px}
.hero p{font-size:clamp(16px,1.6vw,19px);color:rgba(255,255,255,.9);max-width:640px;margin-bottom:30px}
.gold-mark{color:var(--gold)}
.strip{background:var(--maroon);color:#fff;padding:16px 5vw;display:flex;gap:12px;justify-content:center;align-items:center;flex-wrap:wrap;text-align:center}
.strip b{font-family:'Barlow Condensed',sans-serif;text-transform:uppercase;letter-spacing:.05em;font-size:17px}
.strip a{color:var(--gold);font-weight:700}
.cardgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
.loc-card{border:1.5px solid var(--line);border-radius:16px;overflow:hidden;background:#fff;display:flex;flex-direction:column;transition:transform .2s,box-shadow .2s}
.loc-card:hover{transform:translateY(-5px);box-shadow:0 14px 34px rgba(125,32,39,.14)}
.loc-card img{height:190px;object-fit:cover;width:100%}
.loc-card .pad{padding:22px;display:flex;flex-direction:column;gap:9px;flex:1}
.loc-card h3{font-family:'Barlow Condensed',sans-serif;font-size:24px;text-transform:uppercase}
.loc-card .addr{font-size:14.5px;color:var(--ink-3);font-weight:600}
.loc-card .actions{margin-top:auto;display:flex;flex-direction:column;gap:8px;padding-top:8px}
.unitgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.unit{border:1.5px solid var(--line);border-radius:14px;padding:26px;background:#fff}
.unit h3{font-family:'Barlow Condensed',sans-serif;font-size:30px;color:var(--maroon);text-transform:uppercase;margin-bottom:8px}
.unit p{font-size:14.5px;color:var(--ink-2);margin-bottom:18px}
.feat{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.feat .f{background:#fff;border:1.5px solid var(--line);border-radius:14px;padding:24px}
.feat h3{font-family:'Barlow Condensed',sans-serif;text-transform:uppercase;font-size:21px;margin-bottom:7px}
.feat p{font-size:14.5px;color:var(--ink-2)}
.gallery{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}
.gallery img{border-radius:12px;aspect-ratio:4/3;object-fit:cover}
.dark{background:var(--ink);color:#fff}
.dark .kicker{color:var(--gold)}
footer{background:var(--ink);color:rgba(255,255,255,.8);padding:56px 5vw 30px}
.foot-grid{max-width:1140px;margin:0 auto;display:grid;grid-template-columns:1.3fr 1fr 1fr;gap:36px;padding-bottom:32px;border-bottom:1px solid rgba(255,255,255,.12)}
footer h4{font-family:'Barlow Condensed',sans-serif;text-transform:uppercase;letter-spacing:.08em;color:var(--gold);font-size:17px;margin-bottom:12px}
footer a{color:#fff;text-decoration:none}footer a:hover{color:var(--gold)}
footer ul{list-style:none;display:flex;flex-direction:column;gap:8px;font-size:14.5px}
.foot-bottom{max-width:1140px;margin:0 auto;padding-top:22px;display:flex;justify-content:space-between;gap:12px;font-size:13px;color:rgba(255,255,255,.55);flex-wrap:wrap}
.prose{max-width:760px}.prose h2{font-family:'Barlow Condensed',sans-serif;text-transform:uppercase;font-size:32px;margin:28px 0 10px}
.prose p{margin-bottom:14px;color:var(--ink-2)}
.faq-item{border:1.5px solid var(--line);border-radius:12px;padding:20px 22px;margin-bottom:12px;background:#fff}
.faq-item h3{font-family:'Barlow Condensed',sans-serif;text-transform:uppercase;font-size:20px;margin-bottom:6px;color:var(--maroon)}
.form{display:grid;gap:14px;max-width:640px}
.form label{font-weight:700;font-size:14px;display:block;margin-bottom:5px}
.form input,.form textarea{width:100%;background:var(--bg-2);border:2px solid var(--bg-2);border-radius:8px;padding:13px 15px;font-family:'Barlow',sans-serif;font-size:15px;font-weight:600}
.form input:focus,.form textarea:focus{outline:none;border-color:var(--maroon);background:#fff}
#map{height:480px;border-radius:16px;z-index:1}
.title-band{background:var(--maroon);color:#fff;padding:72px 5vw 56px}
.title-band h1{font-size:clamp(38px,5.4vw,64px)}
.title-band p{color:rgba(255,255,255,.85);max-width:640px;margin-top:12px}
@media(max-width:960px){.cardgrid,.unitgrid,.feat{grid-template-columns:1fr 1fr}.gallery{grid-template-columns:1fr 1fr}.foot-grid{grid-template-columns:1fr}.nav-links{display:none}}
@media(max-width:600px){.cardgrid,.unitgrid,.feat{grid-template-columns:1fr}section{padding:64px 5vw}}
"""

def head(title, desc, canonical, extra=""):
    return f"""<!DOCTYPE html><html lang="en"><head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{DOMAIN}{canonical}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700;800&family=Barlow:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css">{extra}
</head><body>"""

def nav():
    return f"""<div class="util"><div class="dot">24-hour gate access, every day</div>
<div><a href="tel:{PHONE_TEL}">{PHONE}</a>&nbsp;&nbsp;·&nbsp;&nbsp;<a href="/login/">Make a Payment / Login</a></div></div>
<nav><a class="brand" href="/" style="display:flex;align-items:center"><img src="/images/devine-logo-nav.png" alt="Devine Self Storage" style="height:44px;width:auto"></a>
<ul class="nav-links">
<li><a href="/">Home</a></li>
<li class="drop"><span>Locations ▾</span><div class="menu">
<a href="/pages/rent">Colonial Pkwy — Facility #1</a>
<a href="/pages/state-hwy">State Hwy 132 N — Facility #2</a>
<a href="/pages/state-hwy-3">State Hwy 132 N — Facility #3</a></div></li>
<li><a href="/pages/map">Map</a></li>
<li><a href="/pages/faq">FAQ</a></li>
<li><a href="/pages/tenant-protection">Tenant Protection</a></li>
<li><a href="/pages/contact">Contact</a></li>
</ul>
<a class="btn btn-maroon" href="/pages/rent-clone">Rent Online</a></nav>"""

def other_loc_strip(exclude):
    links = " · ".join(f'<a href="{v["path"]}">{v["name"].replace("Devine Self Storage","Facility")}</a>'
                       for k,v in LOCS.items() if k != exclude)
    return f"""<div class="strip"><b>Don't see the size you're looking for?</b>
<span>Check our other locations for available units: {links}</span></div>"""

def footer():
    return f"""<footer><div class="foot-grid">
<div><img src="/images/devine-logo-nav.png" alt="Devine Self Storage" style="height:40px;width:auto;margin-bottom:14px">
<ul><li>126 W Colonial Parkway, Devine, TX 78016</li>
<li>388 State Hwy 132 N, Devine, TX 78016</li>
<li><a href="tel:{PHONE_TEL}">{PHONE}</a></li>
<li>24-hour gate access · Rent &amp; pay online any time</li></ul></div>
<div><h4>Locations</h4><ul>
<li><a href="/pages/rent">Facility #1 — Colonial Pkwy</a></li>
<li><a href="/pages/state-hwy">Facility #2 — State Hwy 132 N</a></li>
<li><a href="/pages/state-hwy-3">Facility #3 — State Hwy 132 N</a></li></ul></div>
<div><h4>Quick Links</h4><ul>
<li><a href="/pages/rent-clone">Rent Storage Online</a></li>
<li><a href="/login/">Make a Payment / Login</a></li>
<li><a href="/pages/faq">FAQ</a></li>
<li><a href="/pages/tenant-protection">Tenant Protection</a></li>
<li><a href="/blog/">Storage Tips Blog</a></li></ul></div></div>
<div class="foot-bottom"><span>© 2026 Devine Self Storage · Devine, Texas</span>
<span>Online rentals &amp; payments powered by Storable Easy</span></div>
</footer></body></html>"""

def write(path, content):
    full = os.path.join(ROOT, path.lstrip("/"))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w") as f: f.write(content)

def loc_schema(i):
    v = LOCS[i]
    return f"""<script type="application/ld+json">{{"@context":"https://schema.org","@type":"SelfStorage",
"name":"{v['name']}","telephone":"{PHONE}","url":"{DOMAIN}{v['path']}",
"address":{{"@type":"PostalAddress","streetAddress":"{v['addr']}","addressLocality":"Devine","addressRegion":"TX","postalCode":"78016"}},
"geo":{{"@type":"GeoCoordinates","latitude":{v['lat']},"longitude":{v['lng']}}},
"openingHours":"Mo-Su 00:00-24:00"}}</script>"""

# ── Location pages ─────────────────────────────────────────────
for i, v in LOCS.items():
    neighbor = f'<p style="font-weight:700;color:var(--maroon)">{v["neighbor"]}</p>' if v["neighbor"] else ""
    units = "".join(f"""<div class="unit"><h3>{u[0]}</h3><p>{u[1]}</p>
<a class="btn btn-gold" href="{PORTALS[i]}" target="_blank" rel="noopener">See Availability &amp; Rent</a></div>""" for u in v["units"])
    gallery = "".join(f'<img src="/images/{p}" alt="{v["name"]} storage units in Devine, TX" loading="lazy">' for p in v["photos"])
    title = {1:"Rent Storage in Devine, TX | Devine Self Storage",
             2:"Rent Secure Storage in Devine, TX | Devine Self Storage",
             3:"Rent Storage — Building 3 | Devine Self Storage"}[i]
    page = head(title, f"Rent storage at {v['name']}, {v['addr']}, Devine, TX. 24-hour access, rent and pay online any time.", v["path"], loc_schema(i)) + nav() + f"""
<div class="title-band"><span class="kicker" style="color:var(--gold)">{v['short']} · Devine, TX</span>
<h1 class="display">{v['name']}</h1>
<p>{v['addr']}, Devine, TX 78016 — 24-hour gate access, video surveillance, and drive-up units. Rent online in minutes and move in today.</p>
<div style="margin-top:22px;display:flex;gap:12px;flex-wrap:wrap">
<a class="btn btn-gold" href="{PORTALS[i]}" target="_blank" rel="noopener">Rent Storage Units Online</a>
<a class="btn btn-ghost" href="{PORTALS[i]}/login" target="_blank" rel="noopener">Make a Payment / Login</a></div>
{neighbor}</div>
<section><div class="container"><span class="kicker">Unit Options</span>
<h2 class="display" style="font-size:38px;margin-bottom:8px">Find Your Size</h2>
<p style="color:var(--ink-2);max-width:640px;margin-bottom:28px">Live availability and current rates are always shown in our secure online rental center, so what you see is exactly what you can rent right now.</p>
<div class="unitgrid">{units}</div></div></section>
{other_loc_strip(i)}
<section style="background:var(--bg-2)"><div class="container"><span class="kicker">The Facility</span>
<h2 class="display" style="font-size:38px;margin-bottom:24px">Clean, Secure &amp; Ready</h2>
<div class="gallery">{gallery}</div></div></section>
<section><div class="container"><div class="feat">
<div class="f"><h3>24-Hour Access</h3><p>Get to your unit any hour, any day, with your personal gate code.</p></div>
<div class="f"><h3>Video Surveillance</h3><p>Digital cameras watch over the property day and night.</p></div>
<div class="f"><h3>Drive-Up Units</h3><p>Pull your truck or trailer right up to your door for easy loading.</p></div>
</div></div></section>""" + footer()
    write(v["path"] + "/index.html", page)

# ── Homepage ───────────────────────────────────────────────────
CARD_FRONTS = {1:"devine-self-storage-colonial-parkway-devine-tx.jpg",
 2:"facility-2-placeholder.jpg",
 3:"devine-self-storage-numbered-units-devine-tx.jpg"}
cards = "".join(f"""<div class="loc-card"><img src="/images/{CARD_FRONTS[i]}" alt="{v['name']}" loading="lazy">
<div class="pad"><h3>{v['name']}</h3><div class="addr">{v['addr']}, Devine, TX 78016</div>
<div class="actions"><a class="btn btn-gold" href="{PORTALS[i]}" target="_blank" rel="noopener">Rent Storage Units</a>
<a class="btn btn-maroon" href="{v['path']}">View This Location</a>
<a href="{PORTALS[i]}/login" target="_blank" rel="noopener" style="font-size:14px;font-weight:700;color:var(--maroon);text-align:center">Make a Payment / Login →</a></div></div></div>""" for i, v in LOCS.items())

home = head("Self Storage Facility in Devine, TX", "Devine Self Storage offers clean, secure, affordable storage at three Devine, TX locations. 24-hour access. Rent and pay online any time.", "/", f"""
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"Organization","name":"Devine Self Storage","url":"{DOMAIN}/","telephone":"{PHONE}"}}</script>""") + nav() + f"""
<div class="hero"><img class="hero-img" src="/images/hero-night.jpg" alt="Devine Self Storage lighted units at night" fetchpriority="high">
<div class="hero-grad"></div><div class="hero-in">
<span class="kicker" style="color:var(--gold)">Three Locations in Devine, Texas</span>
<h1 class="display">Devine Self Storage</h1>
<p class="display" style="font-size:clamp(22px,3vw,34px);color:#fff;margin-bottom:18px">Three Locations <span class="gold-mark">Open 24/7</span> in Devine, TX</p>
<p>Clean, secure, well-lit storage with 24-hour gate access at every location. Pick your unit, rent it online in minutes, and move in tonight.</p>
<div style="display:flex;gap:12px;flex-wrap:wrap">
<a class="btn btn-gold" href="/pages/rent-clone">Rent Storage Units Online</a>
<a class="btn btn-ghost" href="/login/">Make a Payment / Login</a></div></div></div>
<section><div class="container"><span class="kicker">Our Locations</span>
<h2 class="display" style="font-size:42px;margin-bottom:26px">Pick Your Location</h2>
<div class="cardgrid">{cards}</div></div></section>
<div class="strip"><b>Don't see the size you're looking for?</b><span>Check our other locations for available units — every facility rents online, 24/7.</span></div>
<section style="background:var(--bg-2)"><div class="container"><div class="feat">
<div class="f"><h3>24-Hour Access</h3><p>Day, night, weekends, holidays — your schedule is our schedule.</p></div>
<div class="f"><h3>Rent 100% Online</h3><p>Reserve, sign, and pay from your phone. No office visit required.</p></div>
<div class="f"><h3>Online Bill Pay</h3><p>Set up autopay and never think about your storage bill again.</p></div>
<div class="f"><h3>Video Surveillance</h3><p>Digital cameras and bright LED lighting across every property.</p></div>
<div class="f"><h3>Drive-Up Units</h3><p>Wide concrete drive aisles built for trucks and trailers.</p></div>
<div class="f"><h3>Local &amp; Family-Run</h3><p>Real people in Devine, not a call center three states away.</p></div>
</div></div></section>
<section class="dark"><div class="container" style="display:grid;grid-template-columns:1.1fr .9fr;gap:48px;align-items:center">
<div><span class="kicker">Storage Tips</span><h2 class="display" style="font-size:38px;margin-bottom:14px">From the Devine Blog</h2>
<p style="color:rgba(255,255,255,.8);margin-bottom:20px">Guides on choosing a size, packing smart, and getting the most out of your unit.</p>
<a class="btn btn-gold" href="/blog/">Read Storage Tips</a></div>
<img src="/images/devine-self-storage-storage-unit-doors-devine-tx.jpg" alt="Storage unit doors at Devine Self Storage" style="border-radius:16px" loading="lazy"></div></section>""" + footer()
write("/index.html", home)

# ── Rent hub (rent-clone) ──────────────────────────────────────
hub = head("Rent Storage Units Online | Devine Self Storage", "Rent a storage unit online at any Devine Self Storage location. See live availability and rates, sign, and pay in minutes.", "/pages/rent-clone") + nav() + f"""
<div class="title-band"><span class="kicker" style="color:var(--gold)">Online Rentals</span>
<h1 class="display">Rent Storage Online</h1><p>Choose your location below. You'll see live unit availability and today's rates, then rent and sign in minutes — all from your phone.</p></div>
<section><div class="container"><div class="cardgrid">{cards}</div></div></section>""" + footer()
write("/pages/rent-clone/index.html", hub)

# ── Login chooser ──────────────────────────────────────────────
login = head("Make a Payment / Login | Devine Self Storage", "Log in to your Devine Self Storage account to make a payment or manage your unit.", "/login") + nav() + """
<div class="title-band"><span class="kicker" style="color:var(--gold)">Existing Tenants</span>
<h1 class="display">Make a Payment / Login</h1><p>Select your facility to log in. Your login works for the facility where your unit is located.</p></div>
<section><div class="container"><div class="cardgrid">""" + "".join(
f"""<div class="loc-card"><div class="pad"><h3>{v['name']}</h3><div class="addr">{v['addr']}</div>
<div class="actions"><a class="btn btn-maroon" href="{PORTALS[i]}/login" target="_blank" rel="noopener">Log In to Facility #{i}</a></div></div></div>""" for i,v in LOCS.items()) + """
</div></div></section>""" + footer()
write("/login/index.html", login)

# ── Map ────────────────────────────────────────────────────────
mappage = head("Map | Self Storage in Devine, TX | Devine Self Storage", "Find Devine Self Storage locations on the map and get directions.", "/pages/map",
'<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.css">') + nav() + f"""
<div class="title-band"><span class="kicker" style="color:var(--gold)">Find Us</span>
<h1 class="display">Our Locations Map</h1><p>Two properties, three facilities, all in Devine. Tap a marker for directions.</p></div>
<section><div class="container"><div id="map"></div></div></section>
<script src="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.js"></script>
<script>
const m=L.map('map').setView([29.1608,-98.9005],13);
L.tileLayer('https://{{s}}.tile.openstreetmap.org/{{z}}/{{x}}/{{y}}.png',{{attribution:'© OpenStreetMap'}}).addTo(m);
const pts=[[29.152644,-98.894585,'Devine Self Storage #1','126 W Colonial Parkway','/pages/rent'],
[29.16893,-98.90630,'Devine Self Storage #2','388 State Hwy 132 N','/pages/state-hwy'],
[29.16901,-98.90598,'Devine Self Storage #3','388 State Hwy 132 N','/pages/state-hwy-3']];
pts.forEach(p=>L.marker([p[0],p[1]]).addTo(m).bindPopup('<b>'+p[2]+'</b><br>'+p[3]+'<br><a href="'+p[4]+'">View location</a>'));
</script>""" + footer()
write("/pages/map/index.html", mappage)

# ── Contact (Netlify form → Gene + Admin via notification settings) ──
contact = head("Contact Us | Storage Devine, TX | Devine Self Storage", "Contact Devine Self Storage. Call, or send a message and we'll get back to you fast.", "/pages/contact") + nav() + f"""
<div class="title-band"><span class="kicker" style="color:var(--gold)">Get In Touch</span>
<h1 class="display">Contact Us</h1><p>Questions about a unit or your account? Call {PHONE} or send a message below.</p></div>
<section><div class="container" style="display:grid;grid-template-columns:1fr 1fr;gap:48px">
<div><form class="form" name="devine-contact" method="POST" data-netlify="true" netlify-honeypot="bot-field">
<input type="hidden" name="form-name" value="devine-contact">
<p style="display:none"><label>Skip this field: <input name="bot-field"></label></p>
<div><label>Your Name</label><input type="text" name="name" required></div>
<div><label>Phone or Email</label><input type="text" name="contact" required></div>
<div><label>Which location?</label><input type="text" name="location" placeholder="Colonial Pkwy, State Hwy #2, or #3"></div>
<div><label>Message</label><textarea name="message" rows="5"></textarea></div>
<button class="btn btn-maroon" type="submit">Send Message</button></form></div>
<div class="prose"><h2>Devine Self Storage</h2>
<p><b>New rentals by phone:</b> <a href="tel:{PHONE_TEL}" style="color:var(--maroon);font-weight:700">{PHONE}</a></p>
<p><b>Gate access:</b> 24 hours a day, every day, at all locations.</p>
<p><b>Rent or pay online:</b> any time at our <a href="/pages/rent-clone" style="color:var(--maroon);font-weight:700">online rental center</a>.</p>
<p><b>Mailing address:</b> P.O. Box 44, Hondo, TX 78861</p></div></div></section>""" + footer()
write("/pages/contact/index.html", contact)

# ── FAQ ────────────────────────────────────────────────────────
faqs = [("How do I rent a unit?","Everything is online. Pick your location, choose a size, and rent in minutes from your phone. You'll get your gate code right away and can move in the same day."),
("What are your hours?","Gate access is 24 hours a day, every day, at all three locations. You can rent or pay online any time."),
("How do I pay my bill?","Log in to your facility's payment portal from the Make a Payment / Login page. You can also set up autopay so it's handled automatically."),
("What sizes do you offer?","Each location offers a range of drive-up unit sizes. Live availability and current rates are always shown in the online rental center."),
("Is the facility secure?","Yes — fenced and gated properties, personal gate codes, digital video surveillance, and bright LED lighting throughout."),
("What if my location doesn't have the size I need?","Check our other Devine locations — with three facilities in town, the size you need is usually available nearby.")]
faq_html = "".join(f'<div class="faq-item"><h3>{q}</h3><p>{a}</p></div>' for q,a in faqs)
faq_schema = '<script type="application/ld+json">' + str({
 "@context":"https://schema.org","@type":"FAQPage",
 "mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]}).replace("'",'"') + '</script>'
faqp = head("FAQ | Devine Self Storage | Devine, TX", "Answers to common questions about renting storage at Devine Self Storage.", "/pages/faq", faq_schema) + nav() + f"""
<div class="title-band"><span class="kicker" style="color:var(--gold)">Good To Know</span>
<h1 class="display">Frequently Asked Questions</h1></div>
<section><div class="container" style="max-width:820px">{faq_html}</div></section>""" + footer()
write("/pages/faq/index.html", faqp)

# ── Tenant Protection ──────────────────────────────────────────
tp = head("Tenant Protection | Devine Self Storage", "Learn about tenant protection options for your stored belongings at Devine Self Storage.", "/pages/tenant-protection") + nav() + """
<div class="title-band"><span class="kicker" style="color:var(--gold)">Protect What Matters</span>
<h1 class="display">Tenant Protection</h1></div>
<section><div class="container prose">
<p>Your belongings matter, and protecting them while they're in storage is simple. Tenant protection options are available when you rent your unit online, so your stored items are covered from day one.</p>
<p>Details and enrollment are part of the online rental process — you'll see the available protection options when you select your unit.</p>
<p><a class="btn btn-maroon" href="/pages/rent-clone">Rent a Unit Online</a></p>
</div></section>""" + footer()
write("/pages/tenant-protection/index.html", tp)

# ── Blog index + known posts (content carried over during QA pass) ──
POSTS = [("finding-storage-unit","Finding & Renting a Storage Unit","6/2/2022"),
("packing-storage-unit","Packing Your Storage Unit","4/1/2022"),
("Categorizestorage","Categorizing Your Storage","1/6/2022"),
("choosing-storage-unit","How Do I Choose A Storage Unit?","10/20/2021")]
bi = head("Storage Tips Blog | Devine Self Storage", "Storage tips and guides from Devine Self Storage in Devine, TX.", "/blog") + nav() + """
<div class="title-band"><span class="kicker" style="color:var(--gold)">Storage Tips</span>
<h1 class="display">The Devine Blog</h1></div>
<section><div class="container" style="max-width:820px">""" + "".join(
f'<div class="faq-item"><h3><a href="/blog/{s}" style="color:var(--maroon);text-decoration:none">{t}</a></h3><p>Published {d}</p></div>' for s,t,d in POSTS) + """
</div></section>""" + footer()
write("/blog/index.html", bi)
for s,t,d in POSTS:
    bp = head(f"{t} | Devine Self Storage", t, f"/blog/{s}") + nav() + f"""
<div class="title-band"><span class="kicker" style="color:var(--gold)">Published {d}</span>
<h1 class="display" style="font-size:clamp(30px,4.5vw,52px)">{t}</h1></div>
<section><div class="container prose">
<!-- TODO: carry over full article text from live site during content QA pass -->
<p>[Article content carried over from the current site during the content pass.]</p>
<p><a class="btn btn-maroon" href="/blog/">← All Storage Tips</a></p></div></section>""" + footer()
    write(f"/blog/{s}/index.html", bp)

# ── Assets, redirects, robots, sitemap ─────────────────────────
write("/assets/style.css", CSS)
write("/_redirects", "/pages/colonial-parkway /pages/rent 301\n")
write("/robots.txt", f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")
urls = ["/","/pages/rent","/pages/state-hwy","/pages/state-hwy-3","/pages/map","/pages/contact",
        "/pages/faq","/pages/tenant-protection","/pages/rent-clone","/blog"] + [f"/blog/{s}" for s,_,_ in POSTS]
write("/sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
      + "".join(f"<url><loc>{DOMAIN}{u}</loc></url>\n" for u in urls) + "</urlset>\n")
print("Built pages:")
for r,d,files in os.walk(ROOT):
    for f in files:
        if f.endswith(".html"): print(" ", os.path.join(r,f).replace(ROOT,""))
