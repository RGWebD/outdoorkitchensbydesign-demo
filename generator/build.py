import os, json, shutil, html, re
from PIL import Image
from data import *
from photos import PH
ROOT='/workspace/site9/sitegen'; OUT='/workspace/site9/site'
E=html.escape
DIM={}
def dim(pid):
    if pid not in DIM: DIM[pid]=Image.open(f'{ROOT}/assets/img/{pid}.webp').size
    return DIM[pid]
def img(pid,cls='',sizes='100vw',eager=False,alt=None):
    w,h=dim(pid); a=alt if alt is not None else PH[pid][3]
    return (f'<img class="{cls}" src="assets/img/{pid}.webp" srcset="assets/img/{pid}-s.webp 760w, assets/img/{pid}.webp {w}w" sizes="{sizes}" '
            f'width="{w}" height="{h}" alt="{E(a)}" {"fetchpriority=high" if eager else "loading=lazy"} decoding="async">')
NAV=[('index.html','Home'),('outdoor-kitchens.html','Outdoor Kitchens'),('fireplaces.html','Fire Features'),('backyards.html','Backyards'),('brands.html','Brands'),('gallery.html','Gallery'),('design-process.html','Process'),('about.html','About'),('reviews.html','Reviews'),('specials.html','Specials'),('contact.html','Contact')]
STAR='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.6l2.9 6 6.6.9-4.8 4.6 1.2 6.5L12 17.5l-5.9 3.1 1.2-6.5L2.5 9.5l6.6-.9z"/></svg>'
def stars(r,cls='stars'):
    row=STAR*5
    return f'<span class="{cls}" role="img" aria-label="{r} out of 5 stars"><span class="st-bg">{row}</span><span class="st-fg" style="width:{float(r)/5*100:.1f}%">{row}</span></span>'
I={
 'phone':'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 006.6 6.6l2.2-2.2a1 1 0 011-.25 11.4 11.4 0 003.6.57 1 1 0 011 1V20a1 1 0 01-1 1A17 17 0 013 4a1 1 0 011-1h3.5a1 1 0 011 1c0 1.25.2 2.45.57 3.6a1 1 0 01-.25 1z"/></svg>',
 'pin':'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a7 7 0 00-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 00-7-7zm0 9.5A2.5 2.5 0 1112 6.5a2.5 2.5 0 010 5z"/></svg>',
 'mail':'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 4H4a2 2 0 00-2 2v12a2 2 0 002 2h16a2 2 0 002-2V6a2 2 0 00-2-2zm0 4l-8 5-8-5V6l8 5 8-5z"/></svg>',
 'clock':'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 100 20 10 10 0 000-20zm1 10.4l3.5 2.1-.8 1.3L11 13V7h2z"/></svg>',
 'arrow':'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M13.2 5.3l6.7 6.7-6.7 6.7-1.4-1.4 4.3-4.3H4v-2h12.1l-4.3-4.3z"/></svg>',
 'flame':'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2s5 4.6 5 10a5 5 0 01-10 0c0-2.3 1.2-4.2 2.3-5.4-.1 1.8.6 3.2 1.9 3.9C11 8 12 5 12 2z"/></svg>',
}
def btn_call(cls='',label=None): return f'<a class="btn call mag {cls}" href="tel:{TEL}">{I["phone"]}<span>{label or "Call "+PHONE}</span></a>'
def chip(t,cls=''): return f'<span class="chip {cls}">{t}</span>'
def jsonld(o): return '<script type="application/ld+json">'+json.dumps(o,ensure_ascii=False)+'</script>'
def biz_ld():
    return {"@context":"https://schema.org","@type":["HomeAndConstructionBusiness","Store"],"@id":BASE+"#business","name":NAME,"legalName":LEGAL,
     "url":BASE,"telephone":"+1-904-264-2270","email":EMAIL,"image":[BASE+"assets/img/001.webp",BASE+"assets/img/022.webp"],"logo":BASE+"assets/logo/okbd-emblem-dark.png",
     "description":"Custom outdoor kitchens designed and built on-site, outdoor fireplaces, fire pits and fire tables, pergolas, paver patios, pool cabanas, screened rooms and complete backyard designs, plus professional grills and outdoor appliances. Showroom in Orange Park, Florida.",
     "address":{"@type":"PostalAddress","streetAddress":"688 Kingsley Ave, Suite B","addressLocality":"Orange Park","addressRegion":"FL","postalCode":"32073","addressCountry":"US"},
     "geo":{"@type":"GeoCoordinates","latitude":LAT,"longitude":LNG},"hasMap":GMAPS,
     "openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday"],"opens":"09:00","closes":"17:30"},{"@type":"OpeningHoursSpecification","dayOfWeek":"Saturday","opens":"10:00","closes":"14:00"}],
     "areaServed":[{"@type":"City","name":c+", FL"} for c in AREA],
     "founder":{"@type":"Person","name":"Mark Allen","jobTitle":"President/Designer"},
     "sameAs":[FB,GMAPS],"paymentAccepted":"Credit card, debit card",
     "brand":[{"@type":"Brand","name":b[1]} for b in BRANDS],
     "aggregateRating":{"@type":"AggregateRating","ratingValue":RATING,"reviewCount":RCOUNT,"bestRating":"5"},
     "review":[{"@type":"Review","author":{"@type":"Person","name":r['name']},"reviewRating":{"@type":"Rating","ratingValue":r['stars'],"bestRating":5},"reviewBody":r['text'],"publisher":{"@type":"Organization","name":"Google"}} for r in REVIEWS if r['stars']>=4 and len(r['text'])>60][:8],
     "makesOffer":[{"@type":"Offer","itemOffered":{"@type":"Service","name":s}} for s in ["Custom outdoor kitchen design and construction","Pre-fab outdoor kitchens","Outdoor fireplaces (wood-burning Isokern and gas)","Electric fireplace walls","Fire pits and fire tables","Pergolas","Paver patios","Pool cabanas","Screened room enclosures","Complete backyard design","Grill and appliance delivery and installation"]]}
def crumbs_ld(path,title):
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":BASE},{"@type":"ListItem","position":2,"name":title,"item":BASE+path}]}

def head(path,title,desc,og='001',extra_ld=()):
    url=BASE+('' if path=='index.html' else path)
    lds=[biz_ld()] if path in('index.html','contact.html','about.html','reviews.html') else [{"@context":"https://schema.org","@type":"WebPage","name":title,"url":url,"about":{"@id":BASE+"#business"},"isPartOf":{"@type":"WebSite","name":NAME,"url":BASE}}]
    if path!='index.html': lds.append(crumbs_ld(path,title.split(' | ')[0]))
    lds+=list(extra_ld)
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="{NAME}"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}assets/og/og-{og}.jpg">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{E(title)}"><meta name="twitter:description" content="{E(desc)}"><meta name="twitter:image" content="{BASE}assets/og/og-{og}.jpg">
<meta name="theme-color" content="#16130F"><link rel="icon" href="favicon.ico" sizes="any"><link rel="icon" type="image/svg+xml" href="assets/logo/okbd-favicon.svg"><link rel="apple-touch-icon" href="assets/logo/favicon-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wdth,wght@12..96,75..100,400..800&family=Instrument+Serif:ital@0;1&family=Jost:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/site.css?v={VER}">{"".join(jsonld(x) for x in lds)}</head>'''

def header(path):
    links=''.join(f'<a href="{h}"{" aria-current=page" if h==path else ""}>{t}</a>' for h,t in NAV[1:])
    return f'''<a class="skip" href="#main">Skip to content</a><div class="progress" aria-hidden="true"></div>
<header class="hdr"><div class="hdr-in"><a class="brand" href="index.html" aria-label="{NAME} home"><img src="assets/logo/okbd-horizontal-dark.svg" alt="{NAME}" width="180" height="76"></a>
<nav class="nav" id="nav" aria-label="Main">{links}<div class="nav-cta">{btn_call('sm')}</div></nav>
<a class="btn call sm mag hdr-call" href="tel:{TEL}">{I["phone"]}<span>{PHONE}</span></a>
<button class="menu" aria-expanded="false" aria-controls="nav" aria-label="Open menu"><span></span><span></span><span></span></button></div></header>'''

def footer():
    hrs=''.join(f'<li><span>{d[:3]}</span><span>{(o+" – "+c) if o else "Closed"}</span></li>' for d,o,c in HOURS)
    links=''.join(f'<li><a href="{h}">{t}</a></li>' for h,t in NAV)
    return f'''<footer class="ftr"><div class="wrap ftr-grid">
<div><img src="assets/logo/okbd-stacked-dark.svg" alt="{NAME}" width="170" height="191" loading="lazy" class="ftr-logo"><p class="ftr-tag">Your dream backyard begins with a professional design.</p></div>
<div><h2 class="ftr-h">Visit the showroom</h2><p><a href="{GMAPS}" target="_blank" rel="noopener">{I["pin"]} {ADDR}</a></p><p><a href="tel:{TEL}">{I["phone"]} {PHONE}</a></p><p class="status-line"><span class="status" data-status>Checking hours…</span></p></div>
<div><h2 class="ftr-h">Hours</h2><ul class="ftr-hrs">{hrs}</ul></div>
<div><h2 class="ftr-h">Explore</h2><ul class="ftr-links">{links}</ul></div></div>
<div class="wrap ftr-base"><p>© 2026 {LEGAL} · Serving {", ".join(AREA[:-1])} &amp; {AREA[-1]}</p><p><a href="{FB}" target="_blank" rel="noopener">Facebook</a> · <a href="llms.txt">llms.txt</a> · <a href="sitemap.xml">Sitemap</a></p></div></footer>
<div class="mbar"><a href="tel:{TEL}" class="mb-call">{I["phone"]} Call</a><a href="contact.html#visit">{I["pin"]} Showroom</a><a href="outdoor-kitchens.html#studio">{I["flame"]} Design</a></div>
<div class="demo" role="note"><span>Design preview by <b>RGWebD</b></span><button aria-label="Dismiss preview note">×</button></div>
<script>window.OKBD={{hours:{HOURS_JS}}};</script><script src="assets/site.js?v={VER}" defer></script></body></html>'''

def phero(pid,eyebrow,h1,lead,crumb,extra=''):
    return f'''<section class="phero"><div class="phero-bg">{img(pid,"phero-img",eager=True)}</div><div class="phero-shade"></div><canvas class="embers" data-n="40" aria-hidden="true"></canvas>
<div class="wrap phero-in"><nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span><span aria-current="page">{crumb}</span></nav>
<p class="eyebrow">{eyebrow}</p><h1 class="h1 split">{h1}</h1><p class="lead">{lead}</p><div class="ctas">{btn_call()}{extra}</div></div></section>'''

def cta_band(title='Your dream backyard begins with a professional design.',sub='Call to speak with one of our outdoor design experts and get started designing your outdoor dream.'):
    return f'''<section class="cta-band"><canvas class="embers" data-n="60" aria-hidden="true"></canvas><div class="cta-glow" aria-hidden="true"></div><div class="wrap cta-in" data-r>
<p class="eyebrow">Let’s design it together</p><h2 class="h2">{title}</h2><p class="lead">{sub}</p>
<div class="ctas center">{btn_call("xl")}<a class="btn ghost mag" href="contact.html#visit">{I["pin"]}<span>Visit the showroom</span></a></div></div></section>'''

def page(path,title,desc,body,og='001',extra_ld=(),cls=''):
    return head(path,title,desc,og,extra_ld)+f'<body class="{cls}">'+header(path)+'<main id="main">'+body+'</main>'+footer()

def sec(inner,cls='',id_=''):
    return f'<section class="sec {cls}"{f" id={id_}" if id_ else ""}><div class="wrap">{inner}</div></section>'
def head2(eyebrow,title,sub='',center=False):
    return f'<div class="sh{" center" if center else ""}" data-r><p class="eyebrow">{eyebrow}</p><h2 class="h2">{title}</h2>{f"<p class=lead>{sub}</p>" if sub else ""}</div>'

def tile(pid,cap=True,cls='',sizes='(max-width:700px) 100vw, 33vw'):
    p=PH[pid]
    return f'<figure class="tile {cls}" data-cat="{p[2]}{" google" if pid.startswith("g") else ""}"><button class="tile-btn" data-full="assets/img/{pid}.webp" aria-label="View larger: {E(p[3])}">{img(pid,"",sizes)}</button>{f"<figcaption>{E(p[3])}</figcaption>" if cap else ""}</figure>'

def mosaic(pids,cls=''):
    return f'<div class="mosaic {cls}" data-lb>'+''.join(tile(p,cap=False) for p in pids)+'</div>'

VER='1'
def short(t,n=230):
    if len(t)<=n: return t
    cut=t[:n].rsplit(' ',1)[0]; return cut+'…'

# ---------------- HOME ----------------
def home():
    rv=[r for r in REVIEWS if r['name'] in ('Ellee','Michelle','Brielle','Will','Dan','Deb')]
    revs=''.join(f'<figure class="rv-slide"><div class="rv-top">{stars(r["stars"],"stars sm")}<span class="rv-src">Google review · {r["age"]}</span></div><blockquote class="rq">“{E(short(r["text"],260))}”</blockquote><figcaption>— {E(r["name"])}</figcaption></figure>' for r in rv)
    marq=''.join(f'<span>{E(b[1])}</span><i aria-hidden="true">{I["flame"]}</i>' for b in BRANDS)
    cards=[('outdoor-kitchens.html','022','Outdoor Kitchens','Let us create your perfect outdoor kitchen design.','Thoughtfully and functionally designed and built on-site to match your home’s décor.'),
           ('fireplaces.html','273','Fireplaces & Fire Features','A lifetime of great memories around the fire.','A beautifully designed outdoor fireplace becomes the focal point of your new backyard living space.'),
           ('backyards.html','297','Complete Backyards','Pavilions, pergolas, patios and screened rooms.','A successful backyard starts with a professional design from an experienced designer who listens.')]
    cardh=''.join(f'<a class="tcard tilt" href="{h}" data-r>{img(p,"tcard-img","(max-width:900px) 100vw, 33vw")}<span class="tcard-shade"></span><span class="tcard-tx"><span class="tcard-n">0{i+1}</span><span class="h3">{t}</span><span class="tcard-q">{q}</span><span class="tcard-p">{s}</span><span class="tcard-go">Explore {I["arrow"]}</span></span></a>' for i,(h,p,t,q,s) in enumerate(cards))
    body=f'''
<div class="intro" aria-hidden="true"><div class="intro-in"><svg class="intro-flame" viewBox="0 0 256 256"><use href="#fl"/></svg><div class="intro-word">Outdoor Kitchens <em>by design</em></div><div class="intro-line"></div></div></div>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>{FLAME_SYMBOL}</defs></svg>
<section class="hero"><div class="hero-bg">{img("001","hero-img",eager=True,alt=PH["001"][3])}</div><div class="hero-shade"></div><canvas class="embers" data-n="90" aria-hidden="true"></canvas>
<div class="wrap hero-in"><p class="eyebrow">Custom outdoor kitchens · Orange Park, Florida</p>
<h1 class="hero-h"><span class="split">What is your dream?</span><em class="hero-em">We can make it a reality.</em></h1>
<p class="lead hero-lead">Custom outdoor kitchens, fireplaces and complete backyards, designed with you and built on-site by our craftsmen for homes across Northeast Florida.</p>
<div class="ctas">{btn_call("xl")}<a class="btn ghost mag xl" href="outdoor-kitchens.html#studio">{I["flame"]}<span>Start your design</span></a></div>
<div class="trust"><a class="trust-r" href="reviews.html">{stars(RATING)}<b>{RATING}</b><span>{RCOUNT} Google reviews</span></a><span class="status" data-status>Checking hours…</span></div></div>
<a class="hero-scroll" href="#ways" aria-label="Scroll to content"><span></span></a></section>
<div class="marq" aria-label="Brands we carry"><div class="marq-track">{marq}{marq}</div></div>
<section class="sec ways" id="ways"><div class="wrap">{head2("What we build","Three ways to live outside.","Every project is designed to fit your unique space and custom built with an eye for detail.")}<div class="tcards">{cardh}</div></div></section>
<section class="sec stats granite"><div class="wrap"><div class="stat-grid">
<div class="stat" data-r><span class="num" data-count="20" data-suffix="+">20+</span><span class="lbl">years designing outdoor living spaces</span></div>
<div class="stat" data-r><span class="num" data-count="1000" data-suffix="+" data-comma>1,000+</span><span class="lbl">projects to our credit</span></div>
<div class="stat" data-r><span class="num" data-count="4.6" data-dec="1">4.6</span><span class="lbl">star rating from {RCOUNT} Google reviews</span></div>
<div class="stat" data-r><span class="num" data-count="13">13</span><span class="lbl">grill &amp; appliance brands carried</span></div></div>
<p class="stat-note" data-r>“With over 1,000 projects to our credit, you can feel confident in getting a beautiful finished product with 100% complete satisfaction and that ever important WOW factor!”</p></div></section>
<section class="sec collage-sec"><div class="wrap collage-grid"><div class="collage-tx" data-r><p class="eyebrow">The pictures tell the story</p><h2 class="h2">The results are incredibly beautiful. Just ask our clients.</h2><p>Whether you love to entertain family and friends or just want a personal backyard retreat, we have the knowledge, experience and design skills to turn your desires into reality.</p><a class="btn ember mag" href="gallery.html">{I["arrow"]}<span>See the gallery</span></a></div>
<div class="collage" aria-hidden="false">
<div class="cl cl1" data-speed="-0.06">{img("g09","","(max-width:900px) 60vw, 26vw")}</div><div class="cl cl2" data-speed="0.08">{img("131","","(max-width:900px) 50vw, 22vw")}</div>
<div class="cl cl3" data-speed="-0.12">{img("095","","(max-width:900px) 55vw, 24vw")}</div><div class="cl cl4" data-speed="0.05">{img("012","","(max-width:900px) 50vw, 20vw")}</div><div class="cl cl5" data-speed="-0.03">{img("281","","(max-width:900px) 45vw, 18vw")}</div></div></div></section>
<section class="sec reviews-band"><div class="wrap">{head2("Rated "+RATING+" on Google","Homeowners say it best.","",True)}
<div class="rv-car" data-car><div class="rv-track">{revs}</div><div class="rv-ctl"><button class="rv-prev" aria-label="Previous review">‹</button><div class="rv-dots"></div><button class="rv-next" aria-label="Next review">›</button></div></div>
<p class="center"><a class="link-arrow" href="reviews.html">Read all reviews {I["arrow"]}</a></p></div></section>
{cta_band()}'''
    faq_ld={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}
    return page('index.html','Outdoor Kitchens by Design | Custom Outdoor Kitchens in Orange Park & Jacksonville, FL',
      'Custom outdoor kitchens, fireplaces, fire tables, pergolas and complete backyards designed and built on-site. Showroom in Orange Park, FL. Rated 4.6 on Google. Call (904) 264-2270.',body,'001',[faq_ld],'home')

FLAME_SYMBOL=''
def load_flame():
    global FLAME_SYMBOL
    import re as _re
    s=open('/workspace/site9/logo/flame_y.svg').read()
    d=_re.search(r' d="([^"]+)"',s).group(1); t=_re.search(r'translate\(([\d.]+),([\d.]+)\)',s).groups()
    sc=200/884; tx=128-502*sc; ty=236-940*sc
    FLAME_SYMBOL=f'<symbol id="fl" viewBox="0 0 256 256"><g transform="translate({tx:.2f} {ty:.2f}) scale({sc:.5f})"><path transform="translate({t[0]} {t[1]})" d="{d}"/></g></symbol>'

# ---------------- OUTDOOR KITCHENS ----------------
def kitchens():
    tabs=''.join(f'<button role="tab" id="st-{k}" aria-controls="studio-panel" aria-selected="{"true" if i==0 else "false"}" tabindex="{0 if i==0 else -1}" data-style="{k}" data-counter="{d["counter"]}" data-finish="{d["finish"]}" data-img="assets/img/{p}.webp" data-alt="{E(PH[p][3])}" data-desc="{E(desc)}"><span class="st-n">0{i+1}</span>{n}</button>' for i,(k,n,desc,p,d) in enumerate(STYLES))
    k0,n0,d0,p0,_=STYLES[0]
    counters=['Level 1 Granite','Polished Granite','Leathered Granite','Sandstone']
    finishes=['Hardie Trim Board & Lap Siding','Stucco','Stacked Stone','Panel Stone','Travertine / Porcelain','Hardie Shiplap']
    addons=['LED Under Counter Lighting','Custom Wall Mounted Hood System','Matching Fire Pit / Fire Table','Isokern Wood Burning or Gas Fireplace','Electric Fireplace Wall']
    sel=lambda name,opts: f'<div class="chips-pick" role="radiogroup" aria-label="{name}" data-group="{name}">'+''.join(f'<button type="button" role="radio" aria-checked="{"true" if j==0 else "false"}" data-v="{E(o)}">{E(o)}</button>' for j,o in enumerate(opts))+'</div>'
    adds=''.join(f'<label class="chk"><input type="checkbox" value="{E(a)}"><span>{E(a)}</span></label>' for a in addons)
    sig=''.join(f'<li>{I["flame"]}<span>{E(s)}</span></li>' for s in SIGNATURE)
    opts=''.join(f'<li><span class="opt-n">{i+1:02d}</span>{E(o)}</li>' for i,o in enumerate(OPTIONS))
    body=phero('010','Custom built on-site','Outdoor kitchens, <em>designed around you.</em>','From a simple grill station to a full covered kitchen with bar, TV wall and fireplace: every kitchen is designed for your space and built on-site by our craftsmen.','Outdoor Kitchens',f'<a class="btn ghost mag" href="#studio">{I["flame"]}<span>Try the design studio</span></a>')+f'''
<section class="sec"><div class="wrap split2"><div data-r><p class="eyebrow">Custom built on-site by our master craftsmen</p><h2 class="h2">From grill cabinet to <em>extraordinary.</em></h2>
<p>Since its inception, the outdoor cooking experience has evolved from simple grill cabinet enclosures to stylish designs that create an extraordinary outdoor kitchen and accentuate your unique backyard theme.</p>
<p>Outdoor Kitchens by Design has over 20 years of experience in the industry, and we offer a full spectrum of designs to meet our clients’ lifestyles and project budgets. Our custom outdoor kitchens are thoughtfully and functionally designed and built on-site to match your desired home décor.</p>
<p>Building a new home, remodeling or adding a pool? We work with many top custom builders and pool designers, so ask for us by name.</p></div>
<div class="stack-pics" data-r>{img("022","sp1","(max-width:900px) 90vw, 40vw")}{img("g09","sp2","(max-width:900px) 60vw, 22vw")}</div></div></section>
<section class="sec studio granite" id="studio"><div class="wrap">{head2("Kitchen planning","The design studio.","We offer a variety of design styles and features that will enhance the beauty of your home. Pick a style, choose your finishes and send your wish list straight to Mark.")}
<div class="studio-grid"><div class="studio-l"><div class="st-tabs" role="tablist" aria-label="Design styles">{tabs}</div>
<div class="st-panel" id="studio-panel" role="tabpanel" aria-labelledby="st-{k0}"><figure class="st-fig"><img class="st-img" src="assets/img/{p0}.webp" alt="{E(PH[p0][3])}" width="{dim(p0)[0]}" height="{dim(p0)[1]}" loading="lazy"><figcaption><b class="st-name">{n0}</b><span class="st-desc">{d0}</span><span class="st-note">Style inspiration from one of our own projects</span></figcaption></figure>
<div class="elev" aria-hidden="true"><svg viewBox="0 0 600 260" class="elev-svg"><defs><pattern id="pt-stone" width="40" height="20" patternUnits="userSpaceOnUse"><rect width="40" height="20" fill="#7d7266"/><rect x="1" y="1" width="22" height="8" fill="#8f8477"/><rect x="25" y="1" width="14" height="8" fill="#6f655a"/><rect x="1" y="11" width="12" height="8" fill="#6a6056"/><rect x="15" y="11" width="24" height="8" fill="#94897b"/></pattern>
<pattern id="pt-siding" width="20" height="16" patternUnits="userSpaceOnUse"><rect width="20" height="16" fill="#e8e4dc"/><rect y="13" width="20" height="3" fill="#cfc9be"/></pattern><pattern id="pt-shiplap" width="20" height="22" patternUnits="userSpaceOnUse"><rect width="20" height="22" fill="#f2efe8"/><rect y="20" width="20" height="2" fill="#bdb6aa"/></pattern>
<pattern id="pt-panel" width="60" height="30" patternUnits="userSpaceOnUse"><rect width="60" height="30" fill="#5d5a57"/><rect x="1" y="1" width="58" height="13" fill="#6b6865"/><rect x="1" y="16" width="28" height="13" fill="#545150"/><rect x="31" y="16" width="28" height="13" fill="#726f6b"/></pattern>
<pattern id="pt-trav" width="50" height="50" patternUnits="userSpaceOnUse"><rect width="50" height="50" fill="#d8c8ae"/><rect x="1" y="1" width="48" height="48" fill="#e2d3ba"/></pattern>
<linearGradient id="gr-ctr" x1="0" x2="1"><stop offset="0" stop-color="#2b2724"/><stop offset=".5" stop-color="#4a4440"/><stop offset="1" stop-color="#2b2724"/></linearGradient></defs>
<rect x="0" y="236" width="600" height="24" fill="#2a241e"/>
<rect class="e-back" x="40" y="40" width="520" height="90" fill="#2f2a25"/><rect class="e-tile" x="40" y="104" width="520" height="22" fill="#3d6f7a" opacity=".85"/>
<g class="e-hood-g"><path class="e-hood" d="M250 20h100l-16 52h-68z" fill="#b8bcc0"/></g>
<rect class="e-base" x="40" y="138" width="520" height="98" fill="url(#pt-siding)"/>
<rect class="e-ctr" x="30" y="126" width="540" height="14" rx="2" fill="url(#gr-ctr)"/>
<rect x="232" y="146" width="136" height="80" rx="4" fill="#c9ced2"/><rect x="242" y="156" width="116" height="12" rx="2" fill="#9aa0a6"/><rect x="242" y="176" width="116" height="40" rx="3" fill="#b3b8bd"/>
<rect x="232" y="102" width="136" height="24" rx="3" fill="#d4d8dc"/><circle cx="256" cy="114" r="4" fill="#555"/><circle cx="276" cy="114" r="4" fill="#555"/><circle cx="296" cy="114" r="4" fill="#555"/>
<rect x="80" y="150" width="100" height="74" rx="4" fill="#b3b8bd"/><rect x="420" y="150" width="96" height="74" rx="4" fill="#1d1d1f" stroke="#9aa0a6"/><rect x="424" y="154" width="88" height="66" fill="#2a3640"/>
<rect class="e-led" x="40" y="140" width="520" height="4" fill="#ffd28a" opacity="0"/>
<g class="e-fire" opacity="0"><rect x="470" y="40" width="80" height="58" rx="3" fill="#121010"/><path d="M480 92c8-14 6-20 14-30 0 10 6 12 8 6 6 8 10 14 6 24z" fill="#ff8a2a"/><path d="M500 92c6-10 6-16 12-24 0 8 6 8 8 4 4 8 6 12 2 20z" fill="#ffc34a"/></g>
<g class="e-pit" opacity="0"><rect x="560" y="200" width="40" height="36" fill="#6b6158"/></g></svg>
<p class="elev-cap">Live sketch: an illustration of your choices, not a final design</p></div></div></div>
<form class="studio-r" id="studio-form"><fieldset><legend>Countertop</legend>{sel("Countertop",counters)}</fieldset><fieldset><legend>Exterior cabinet finish</legend>{sel("Exterior finish",finishes)}</fieldset>
<fieldset><legend>Add-ons</legend><div class="chks">{adds}</div></fieldset>
<div class="brief"><p class="brief-h">Your wish list</p><p class="brief-tx" aria-live="polite"></p></div>
<div class="ctas"><a class="btn ember mag studio-send" href="mailto:{EMAIL}">{I["mail"]}<span>Email my wish list</span></a>{btn_call("","Call to talk it through")}</div>
<p class="fine">Opens your email app with your choices filled in. Nothing is sent until you press send.</p></form></div></div></section>
<section class="sec"><div class="wrap sig-grid"><div class="sig-card" data-r><p class="eyebrow">Included as standard</p><h2 class="h2">Our Signature Design Package</h2><ul class="sig">{sig}</ul></div>
<div class="opt-card" data-r><p class="eyebrow">Options include</p><h3 class="h3">The options are endless.</h3><ol class="opts">{opts}</ol></div></div></section>
<section class="sec prefab granite" id="prefab"><div class="wrap split2 rev"><div data-r><p class="eyebrow">Pre-fab kitchens</p><h2 class="h2">Prefer a ready-made kitchen?</h2><p>Alongside our custom builds, we also offer pre-fab outdoor kitchens. Visit the showroom or call to see the current pre-fab options and what fits your patio.</p>{btn_call("","Ask about pre-fab kitchens")}</div>
<div class="duo" data-r data-lb>{tile("302",False)}{tile("077",False)}</div></div></section>
<section class="sec"><div class="wrap">{head2("Recent outdoor kitchens","A few favorites.")}{mosaic(["060","113","037","103","125","g01","014","144","099"])}<p class="center"><a class="link-arrow" href="gallery.html">See every project {I["arrow"]}</a></p></div></section>
{cta_band("Let us create your perfect outdoor kitchen design.")}'''
    return page('outdoor-kitchens.html','Custom Outdoor Kitchens & Kitchen Planning | Outdoor Kitchens by Design',
      'Custom outdoor kitchens built on-site in Northeast Florida: 5 design styles, the Signature Design Package, 10 upgrade options and pre-fab kitchens. Try the design studio.',body,'022')

# ---------------- FIREPLACES ----------------
def fireplaces():
    types=[('287','Wood-burning Isokern fireplaces','Custom built, wood-burning Isokern fireplaces that anchor a lanai or pavilion.'),
           ('295','Gas fireplaces','Custom built gas fireplaces in stacked stone, stucco or panel stone.'),
           ('024','Electric fireplace walls','Custom built electric fireplace walls for covered lanais, often paired with a TV and shelving.'),
           ('273','Fire pits & fire tables','Matching outdoor gas or wood burning fire pits and fire tables, sized for conversation.')]
    th=''.join(f'<article class="ftype" data-r>{img(p,"ftype-img","(max-width:900px) 100vw, 25vw")}<div class="ftype-tx"><h3 class="h3">{t}</h3><p>{d}</p></div></article>' for p,t,d in types)
    body=phero('279','Outdoor fireplaces &amp; fire features','Gather around <em>the glow.</em>','Let us create a lifetime of great memories around the fire for you and your family.','Fireplaces &amp; Fire Features')+f'''
<section class="sec"><div class="wrap">{head2("The focal point","A majestic fireplace changes everything.","A beautifully designed outdoor fireplace will become the focal point of your new backyard living space, and a fire table turns any patio into the place everyone ends up.")}<div class="ftypes">{th}</div></div></section>
<section class="sec granite heat"><div class="wrap">{head2("Fire features we’ve built","Stone, stucco, gas and glow.")}{mosaic(["012","274","276","278","281","282","284","303","143","090","285","289","293"],"m-fire")}</div></section>
{cta_band("Let’s plan your fireplace or fire table.")}'''
    return page('fireplaces.html','Outdoor Fireplaces, Fire Pits & Fire Tables | Outdoor Kitchens by Design',
      'Custom wood-burning Isokern and gas fireplaces, electric fireplace walls for covered lanais, and matching fire pits and fire tables. Orange Park showroom, (904) 264-2270.',body,'279')

# ---------------- BACKYARDS ----------------
def backyards():
    svc=[('117','Pergolas','Shade and structure over a patio, kitchen or lounge.'),('g03','Paver patios','The perfect extended space for dining, lounging and cooking.'),
         ('298','Pool cabanas & pavilions','Custom-built cabanas and pavilions that protect you from the elements.'),('044','Screened room enclosures','Enjoy the outdoors without the bugs, with room for a kitchen inside.'),
         ('061','Covered roof structures','Gabled and open pavilions with lighting, fans and TV walls.'),('g13','Complete backyard design','Kitchen, fire, shade and patio planned together as one space.')]
    sh=''.join(f'<article class="svc" data-r>{img(p,"svc-img","(max-width:700px) 100vw, 33vw")}<div class="svc-tx"><h3 class="h3">{t}</h3><p>{d}</p></div></article>' for p,t,d in svc)
    body=phero('297','Complete backyard designs','The backyard is your <em>next room.</em>','Let our 20 years of experience designing beautiful and functional outdoor living spaces work for you.','Backyards &amp; Structures')+f'''
<section class="sec"><div class="wrap split2"><div data-r><p class="eyebrow">An extension of your living space</p><h2 class="h2">Start with a professional design.</h2>
<p>In today’s homes, the backyard has truly become an extension of your living space, and Outdoor Kitchens by Design has been at the forefront of helping clients create unique outdoor living spaces for over 20 years.</p>
<p>We are your complete source for custom designed outdoor kitchens, outdoor fireplaces, fire pits and pergolas. We can also create that perfect extended space with paver patios and protect you from the elements with a custom built pool cabana or screened room enclosure.</p>
<p>Creating a successful backyard living space starts with a professional design from an experienced designer who listens to you, the client. We enjoy working on projects of all sizes and are experts at working within your budget.</p></div>
<div class="stack-pics" data-r>{img("299","sp1","(max-width:900px) 90vw, 40vw")}{img("g14","sp2","(max-width:900px) 60vw, 22vw")}</div></div></section>
<section class="sec granite"><div class="wrap">{head2("What we build","Shade, shelter and space to spread out.")}<div class="svcs">{sh}</div></div></section>
<section class="sec"><div class="wrap">{head2("Backyards we’ve built","Whole-yard transformations.")}{mosaic(["043","119","296","300","057","g05","g15","015","092"])}</div></section>
{cta_band("Ready to plan the whole backyard?")}'''
    return page('backyards.html','Pergolas, Pavilions, Screen Rooms & Complete Backyards | Outdoor Kitchens by Design',
      'Complete backyard designs in Northeast Florida: pergolas, paver patios, pool cabanas, pavilions and screened room enclosures, designed together with your outdoor kitchen.',body,'297')

# ---------------- BRANDS ----------------
def brands():
    cards=''
    for k,n,logo,prod,lines in BRANDS:
        lg=f'<img class="b-logo" src="assets/brand/{logo}" alt="{E(n)} logo" loading="lazy">' if logo else f'<span class="b-word">{E(n)}</span>'
        pr=f'<figure class="b-prod"><img src="assets/brand/{prod}" alt="{E(n)} product (manufacturer image)" loading="lazy"><figcaption>Manufacturer image</figcaption></figure>' if prod else ''
        li=''.join(f'<li>{E(x)}</li>' for x in lines) if lines else '<li>Ask us about current AOG grills and components.</li>'
        cards+=f'<article class="bcard" data-r data-text="{E((n+" "+" ".join(lines)).lower())}"><div class="b-plate">{lg}</div>{pr}<h3 class="h3">{E(n)}</h3><details{" open" if k in ("lion","blaze") else ""}><summary>Product line <span>({len(lines) or "ask"})</span></summary><ul class="b-lines">{li}</ul></details></article>'
    body=phero('144','Grills, smokers &amp; outdoor appliances','The best brands, <em>built in.</em>','We offer a full range of professional grills and accessories from the best major brands, delivered, installed and built into your kitchen.','Brands')+f'''
<section class="sec"><div class="wrap">{head2("13 brands under one roof","Find your grill.","Search the product lines below, then come see and touch the equipment in our Orange Park showroom.")}
<div class="b-search"><label for="bq">Search products</label><input id="bq" type="search" placeholder="Try “pizza oven”, “griddle” or “kegerator”" autocomplete="off"><span class="b-count" aria-live="polite"></span></div>
<div class="bcards">{cards}</div><p class="b-empty" hidden>No match. Call {PHONE} and we’ll track it down.</p>
<p class="fine center">Product lines as listed on our previous website. Models change often, so call to confirm current availability. Brand names and logos belong to their manufacturers.</p></div></section>
<section class="sec granite"><div class="wrap split2"><div data-r><p class="eyebrow">Installed by us</p><h2 class="h2">Everdure Kiln pizza oven, built right in.</h2><p>One of our own installs: an Everdure Kiln countertop gas pizza oven set into a granite outdoor-kitchen counter. Ask about adding a pizza oven, flat top, smoker or power burner to your design.</p>{btn_call()}</div><div data-r data-lb>{tile("kiln")}</div></div></section>
{cta_band("See the grills in person.","Visit the Orange Park showroom to see and touch outdoor kitchens and view all the equipment options.")}'''
    return page('brands.html','Grill & Outdoor Appliance Brands | Lion, Blaze, Summerset, Fire Magic, Hestan & more',
      'Lion, Blaze, Summerset, Evo, Fire Magic, Delta Heat, Hestan, Twin Eagles, Broilmaster, Saffire, Primo, Everdure Kiln and AOG grills, smokers and outdoor appliances, sold and installed in Orange Park, FL.',body,'144')

# ---------------- GALLERY ----------------
def gallery():
    order=[p for p in PH if p not in ('kiln',)]
    strip=['g09','022','149','081','131','095','287','g19','010','298']
    sh=''.join(f'<button class="fs-item" data-full="assets/img/{p}.webp" aria-label="View larger: {E(PH[p][3])}">{img(p,"","(max-width:700px) 80vw, 40vw")}</button>' for p in strip)
    grid=''.join(tile(p,cap=False,sizes='(max-width:700px) 50vw, 25vw') for p in order if p not in strip)
    cats=[('all','All'),('kitchens','Outdoor kitchens'),('fire','Fire features'),('structures','Backyards & structures'),('google','From Google')]
    chips=''.join(f'<button class="fchip" aria-pressed="{"true" if k=="all" else "false"}" data-f="{k}">{t}</button>' for k,t in cats)
    body=f'''<section class="ghero"><canvas class="embers" data-n="50" aria-hidden="true"></canvas><div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span><span aria-current="page">Gallery</span></nav>
<p class="eyebrow">Our own projects</p><h1 class="h1 giant split">The gallery.</h1><p class="lead">Every photo here is a real Outdoor Kitchens by Design project. Drag the reel, filter the wall, tap any photo to open it.</p></div>
<div class="fstrip" data-lb aria-label="Featured projects, drag to scroll"><div class="fs-track">{sh}</div></div></section>
<section class="sec"><div class="wrap"><div class="fchips" role="group" aria-label="Filter photos">{chips}</div><div class="gwall" data-lb>{grid}</div></div></section>
{cta_band("Like what you see?","Call to start designing your own outdoor kitchen, fireplace or backyard.")}'''
    return page('gallery.html','Project Gallery: Outdoor Kitchens, Fireplaces & Backyards | Outdoor Kitchens by Design',
      'Photos of real outdoor kitchens, fireplaces, fire tables, pavilions, pergolas and screened rooms built by Outdoor Kitchens by Design across Northeast Florida.',body,'131')

# ---------------- PROCESS ----------------
def process():
    steps=[('In-home consultation','We meet with you at your home and take the time to look at your space, soak it in and ask the right questions: what features you want, how you’ll use it, and the all-important budget.','From our design process'),
           ('Showroom &amp; design center visit','Your second appointment is a visit to our showroom and design center in Orange Park, so you can see and touch a variety of beautiful outdoor kitchens and view all the endless equipment options.','From our design process'),
           ('Design &amp; finishes','Mark helps develop the design and select finishes: countertops, exterior walls, backsplash, appliances and add-ons, matched to your style.','As clients describe it'),
           ('Plans, permits &amp; drainage','The details handled for you, from the kitchen and patio design to plans, permits and drainage.','As clients describe it'),
           ('Built on-site','Your kitchen is custom built on-site by our crew, with the owner involved throughout and inspecting the work at key milestones.','As clients describe it'),
           ('Fire it up','The finished space, on the timeline and budget discussed. Then the best part: living out there most of the year.','As clients describe it')]
    tl=''.join(f'<li class="tl-step"><span class="tl-dot" aria-hidden="true">{I["flame"]}</span><div class="tl-card"><span class="tl-n">Step {i+1:02d}</span><h3 class="h3">{t}</h3><p>{d}</p>{chip(c,"src")}</div></li>' for i,(t,d,c) in enumerate(steps))
    body=phero('g09','Design services','Don’t rush it. <em>Design it.</em>','This two-stage appointment process is the key to a successful project.','Design Process')+f'''
<section class="sec"><div class="wrap split2"><div data-r><p class="eyebrow">A word from Mark Allen, President/Designer</p><h2 class="h2">The biggest mistake? Rushing.</h2>
<blockquote class="pull">“The biggest mistake that I see most couples make when starting the process of creating a new backyard living space is being in too much of a rush to just get it done. Many inexperienced backyard design companies are OK with this, but the end result is a less than impressive backyard design and a very disappointed client!”</blockquote>
<p>That’s why we meet with you at your home first, take the time to understand the space and the budget, and keep the design in the range that makes your pocketbook happy.</p></div>
<div class="stack-pics" data-r>{img("040","sp1","(max-width:900px) 90vw, 40vw")}{img("016","sp2","(max-width:900px) 60vw, 22vw")}</div></div></section>
<section class="sec granite tl-sec"><div class="wrap">{head2("From first visit to first cookout","How your project comes together.","Steps 1 and 2 are our two-stage design process. Steps 3 to 6 are how our clients describe the rest in their reviews.")}
<ol class="tl"><svg class="tl-line" aria-hidden="true" preserveAspectRatio="none" viewBox="0 0 10 1000"><path d="M5 0V1000" pathLength="1"/></svg>{tl}</ol></div></section>
{cta_band("Book your in-home design consultation.")}'''
    return page('design-process.html','Our Design Process: In-Home Consultation & Showroom Visit | Outdoor Kitchens by Design',
      'How an outdoor kitchen project works with Outdoor Kitchens by Design: an in-home consultation, a showroom and design center visit, then design, permits and an on-site build.',body,'g09')

# ---------------- ABOUT ----------------
def about():
    body=phero('095','About us','Deal directly <em>with the owner.</em>','Outdoor Kitchens by Design is led by Mark Allen, President and Designer, with over 20 years of experience and more than 1,000 projects.','About')+f'''
<section class="sec"><div class="wrap split2"><div data-r><p class="eyebrow">Meet Mark Allen</p><h2 class="h2">The designer is the one who shows up.</h2>
<p>Mark Allen designs every project and stays involved from the first conversation to the final walkthrough. As one longtime client put it: “You will deal directly with the owner, not some salesman, and he will be involved throughout the project.”</p>
<p>Whether you love to entertain family and friends or just want a personal backyard retreat, we have the knowledge, experience and professional design skills to turn your desires into reality.</p>
<p>Are you building a new home, remodeling your current house or adding a pool? We work with many top custom builders and pool designers in the industry, so remember to ask for us by name. We enjoy projects of all sizes and are experts at working within your budget, creating unique outdoor living spaces that can be a challenge for the inexperienced builder.</p>
<div class="mark-card"><p class="mk-n">Mark Allen</p><p class="mk-t">President / Designer</p><p><a href="tel:{MARK_TEL}">{I["phone"]} Direct: {MARK_PHONE}</a></p><p><a href="mailto:{EMAIL}">{I["mail"]} {EMAIL}</a></p></div></div>
<div class="stack-pics" data-r>{img("131","sp1","(max-width:900px) 90vw, 40vw")}{img("g07","sp2","(max-width:900px) 60vw, 22vw")}</div></div></section>
<section class="sec stats granite"><div class="wrap"><div class="stat-grid">
<div class="stat" data-r><span class="num" data-count="20" data-suffix="+">20+</span><span class="lbl">years of experience</span></div>
<div class="stat" data-r><span class="num" data-count="1000" data-suffix="+" data-comma>1,000+</span><span class="lbl">projects completed</span></div>
<div class="stat" data-r><span class="num" data-count="6">6</span><span class="lbl">communities served</span></div>
<div class="stat" data-r><span class="num" data-count="4.6" data-dec="1">4.6</span><span class="lbl">Google rating</span></div></div></div></section>
<section class="sec"><div class="wrap">{head2("The showroom","Come see it, touch it, sit at the bar.")}
<div class="split2"><div data-r><p>Our Orange Park showroom and design center lets you see and touch a variety of outdoor kitchens and compare grills, smokers, pizza ovens and finishes before you decide.</p>
<ul class="facts"><li>{I["pin"]}<span>{ADDR}</span></li><li>{I["clock"]}<span>Mon–Fri 9:00 AM–5:30 PM · Sat 10:00 AM–2:00 PM · Sun closed</span></li><li>{I["flame"]}<span>Wheelchair accessible entrance and parking</span></li><li>{I["flame"]}<span>Delivery, assembly and installation · credit and debit cards accepted</span></li></ul>
<div class="area">{"".join(chip(a) for a in AREA)}</div></div><div data-r data-lb>{tile("g02")}</div></div></div></section>
{cta_band()}'''
    return page('about.html','About Mark Allen & Outdoor Kitchens by Design | Orange Park, FL',
      'Meet Mark Allen, President/Designer of Outdoor Kitchens by Design: 20+ years and 1,000+ outdoor kitchens, fireplaces and backyards across Northeast Florida.',body,'095')

# ---------------- REVIEWS ----------------
def TT(r): return f'<p class="grv-t">{E(r["title"])}</p>' if r['title'] else ''
def reviews():
    dist=[(5,20),(4,2),(3,2),(2,1),(1,0)]
    bars=''.join(f'<li><span>{s}★</span><span class="bar"><i style="--w:{c/RCOUNT*100:.0f}%"></i></span><span>{c}</span></li>' for s,c in dist)
    tes=''.join(f'<figure class="tes" data-r><h3 class="h3">“{E(t)}”</h3><blockquote class="rq">{E(x)}</blockquote><figcaption>— {E(n)}</figcaption></figure>' for t,x,n in TESTIMONIALS)
    g=[r for r in REVIEWS if r['stars']>=4 and r['name'] not in DUP_ON_SITE]
    gr=''.join(f'<figure class="grv" data-r><div class="rv-top">{stars(r["stars"],"stars sm")}<span class="rv-src">{r["age"]}</span></div>{TT(r)}<blockquote class="rq">{E(r["text"])}</blockquote><figcaption>— {E(r["name"])}, Google</figcaption></figure>' for r in g)
    body=phero('149','Reviews &amp; testimonials','Just ask <em>our clients.</em>',f'Rated {RATING} out of 5 from {RCOUNT} Google reviews.','Reviews',f'<a class="btn ghost mag" href="{GMAPS}" target="_blank" rel="noopener">{I["arrow"]}<span>See us on Google</span></a>')+f'''
<section class="sec"><div class="wrap rsum" data-r><div class="rsum-big"><span class="rsum-n">{RATING}</span>{stars(RATING)}<span>{RCOUNT} Google reviews</span></div><ul class="rbars">{bars}</ul></div></section>
<section class="sec granite"><div class="wrap">{head2("Testimonials","In their own words.")}<div class="tes-grid">{tes}</div></div></section>
<section class="sec"><div class="wrap">{head2("On Google","More from homeowners.","Reviews shown as posted on our Google Business Profile (ages as of November 2026).")}<div class="grv-wall">{gr}</div>
<p class="center"><a class="btn ember mag" href="{GMAPS}" target="_blank" rel="noopener">{I["arrow"]}<span>Read every review on Google</span></a></p></div></section>
{cta_band("Become our next five-star backyard.")}'''
    return page('reviews.html','Reviews & Testimonials | Outdoor Kitchens by Design (4.6 on Google)',
      f'Read testimonials and Google reviews for Outdoor Kitchens by Design in Orange Park, FL. Rated {RATING} from {RCOUNT} reviews for custom outdoor kitchens, fireplaces and backyards.',body,'149')

# ---------------- SPECIALS ----------------
def specials():
    body=f'''<section class="ghero sp-hero"><canvas class="embers" data-n="70" aria-hidden="true"></canvas><div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span><span aria-current="page">Specials</span></nav>
<p class="eyebrow">Special offers</p><h1 class="h1 giant split">Hot deals.</h1><p class="lead">Offers change, so always call to confirm what’s running right now.</p></div></section>
<section class="sec"><div class="wrap"><article class="offer" data-r><div class="offer-badge">{I["flame"]}<span>Monthly special</span></div>
<p class="notice">{I["clock"]} Call to confirm current offer</p>
<h2 class="h2">Special discounted pricing on a 30” Evo built-in flat top gas hibachi-style grill</h2>
<p class="lead">With the purchase of a custom outdoor kitchen. Call Mark or Matt for more details.</p>
<div class="ctas">{btn_call("xl")}<a class="btn ghost mag" href="brands.html#bq">{I["arrow"]}<span>See Evo flat tops</span></a></div>
<p class="fine">Offer details, eligibility and availability must be confirmed by phone before purchase.</p></article>
<div class="offer2" data-r><h3 class="h3">Planning a kitchen anyway?</h3><p>Every custom kitchen starts with our Signature Design Package: Level 1 granite, Hardie or stucco cabinet finish, 6” glass tile backsplash and gas safety vents.</p><a class="link-arrow" href="outdoor-kitchens.html#studio">Build your wish list {I["arrow"]}</a></div></div></section>
{cta_band("Ask what’s on special this month.")}'''
    return page('specials.html','Special Offers | Outdoor Kitchens by Design, Orange Park FL',
      'Current special offers on grills with a custom outdoor kitchen from Outdoor Kitchens by Design. Call (904) 264-2270 to confirm the current offer.',body,'g19')

# ---------------- CONTACT ----------------
def contact():
    hrs=''.join(f'<tr data-day="{i}"><th scope="row">{d}</th><td>{(o+" – "+c) if o else "Closed"}</td></tr>' for i,(d,o,c) in enumerate(HOURS))
    faq=''.join(f'<details class="faq"><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q,a in FAQ)
    town=''.join(f'<option>{a}</option>' for a in AREA)+'<option>Other</option>'
    faq_ld={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}
    body=phero('g19','Contact &amp; showroom','Let’s light <em>the first fire.</em>',f'Call {PHONE}, stop by the Orange Park showroom, or send your project details below.','Contact',f'<a class="btn ghost mag" href="{GMAPS}" target="_blank" rel="noopener">{I["pin"]}<span>Get directions</span></a>')+f'''
<section class="sec" id="visit"><div class="wrap ct-grid">
<div class="ct-card big" data-r><p class="eyebrow">Call the showroom</p><a class="bigphone" href="tel:{TEL}">{PHONE}</a><p><span class="status" data-status>Checking hours…</span></p>
<p class="ct-addr">{I["pin"]} <a href="{GMAPS}" target="_blank" rel="noopener">{ADDR}</a></p>
<div class="mark-card"><p class="mk-n">Mark Allen</p><p class="mk-t">President / Designer</p><p><a href="tel:{MARK_TEL}">{I["phone"]} Direct: {MARK_PHONE}</a></p><p><a href="mailto:{EMAIL}">{I["mail"]} {EMAIL}</a></p></div></div>
<div class="ct-card" data-r><p class="eyebrow">Showroom hours</p><table class="hrs">{hrs}</table><p class="fine">Hours as listed on Google. Holiday hours may vary, so call ahead.</p><div class="area">{"".join(chip(a) for a in AREA)}</div></div>
<div class="ct-map" data-r><iframe title="Map to Outdoor Kitchens by Design, {ADDR}" src="https://maps.google.com/maps?q={LAT},{LNG}&z=16&output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div></div></section>
<section class="sec granite"><div class="wrap split2"><div data-r>{head2("Tell us about your project","Start the conversation.")}<p>Fill this in and your email app opens with everything ready to send to Mark. Prefer to talk? Call {PHONE}.</p></div>
<form class="cform" id="cform" data-r><div class="frow"><label>Name<input name="name" required autocomplete="name"></label><label>Phone<input name="phone" type="tel" autocomplete="tel"></label></div>
<div class="frow"><label>Town<select name="town">{town}</select></label><label>Project<select name="project"><option>Outdoor kitchen</option><option>Fireplace / fire table</option><option>Pergola / pavilion / screen room</option><option>Complete backyard</option><option>Grill or appliance</option></select></label></div>
<label>Tell us about your space<textarea name="details" rows="4"></textarea></label><button class="btn ember mag" type="submit">{I["mail"]}<span>Open email to send</span></button><p class="fine">Nothing is sent until you press send in your email app.</p></form></div></section>
<section class="sec"><div class="wrap narrow">{head2("Questions","Frequently asked.","",True)}{faq}</div></section>'''
    return page('contact.html','Contact & Showroom Hours | Outdoor Kitchens by Design, Orange Park FL',
      f'Visit the Outdoor Kitchens by Design showroom at {ADDR}. Mon–Fri 9–5:30, Sat 10–2. Call {PHONE} for an in-home design consultation.',body,'g19',[faq_ld])

def notfound():
    b=f'''<section class="ghero nf"><canvas class="embers" data-n="50" aria-hidden="true"></canvas><div class="wrap"><p class="eyebrow">404</p><h1 class="h1 giant">This page went up in smoke.</h1><p class="lead">Let’s get you back to the fire.</p><div class="ctas"><a class="btn ember mag" href="/outdoorkitchensbydesign-demo/">{I["arrow"]}<span>Home</span></a>{btn_call()}</div></div></section>'''
    s=page('404.html','Page not found | Outdoor Kitchens by Design','Page not found.',b,'001')
    return s.replace('href="assets/','href="/outdoorkitchensbydesign-demo/assets/').replace('src="assets/','src="/outdoorkitchensbydesign-demo/assets/').replace('href="favicon','href="/outdoorkitchensbydesign-demo/favicon').replace('<a href="index.html','<a href="/outdoorkitchensbydesign-demo/index.html')

def extras():
    pages=[h for h,_ in NAV]
    sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{BASE}{"" if p=="index.html" else p}</loc><lastmod>2026-11-30</lastmod></url>' for p in pages)+'</urlset>\n'
    open(OUT+'/sitemap.xml','w').write(sm)
    open(OUT+'/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n')
    open(OUT+'/.nojekyll','w').write('')
    br='\n'.join(f'- {b[1]}: '+('; '.join(b[4]) if b[4] else 'shown on their brand strip; ask about current models') for b in BRANDS)
    rv='\n'.join([f'- {r["name"]} ({r["stars"]}/5, {r["age"]} as of Nov 2026): "{short(r["text"],300)}"' for r in REVIEWS if r['stars']>=4 and len(r['text'])>60][:10])
    llm=f'''# {LEGAL}

> Custom outdoor kitchens designed and built on-site, outdoor fireplaces, fire pits and fire tables, pergolas, paver patios, pool cabanas, screened room enclosures and complete backyard designs, plus professional grills and outdoor appliances. Showroom and design center in Orange Park, Florida (Northeast Florida / Jacksonville area).

## Contact
- Address: {ADDR} (showroom / design center)
- Main phone: {PHONE}
- Mark Allen, President/Designer: direct {MARK_PHONE}, {EMAIL}
- Hours (from Google): Monday–Friday 9:00 AM–5:30 PM; Saturday 10:00 AM–2:00 PM; Sunday closed
- Google rating: {RATING}/5 from {RCOUNT} reviews ({GMAPS})
- Facebook: {FB}
- Service area: {", ".join(AREA)}
- Wheelchair accessible entrance and parking. Delivery, assembly and installation. Credit and debit cards.

## Key facts
- Owner: Mark Allen, President/Designer. Over 20 years of experience; over 1,000 projects.
- Kitchens are custom designed and built on-site; pre-fab outdoor kitchens also offered.
- Two-stage design process: (1) in-home consultation, (2) showroom/design center visit.
- Design styles: Key West Coastal, Rustic, Contemporary, Mediterranean, Modern.
- Signature Design Package: {"; ".join(SIGNATURE)}.
- Options: {"; ".join(OPTIONS)}.
- Works with custom home builders and pool designers.

## Brands carried
{br}

## Pages
''' + '\n'.join(f'- [{t}]({BASE}{"" if h=="index.html" else h})' for h,t in NAV) + f'''

## Selected Google reviews
{rv}

## Special offer
- Special discounted pricing on a 30" Evo built-in flat top gas hibachi-style grill with the purchase of a custom outdoor kitchen. Call to confirm the current offer.
'''
    open(OUT+'/llms.txt','w').write(llm)

def og_images():
    os.makedirs(OUT+'/assets/og',exist_ok=True)
    logo=Image.open('/workspace/site9/logo/png/okbd-horizontal-dark.png').convert('RGBA'); logo.thumbnail((520,220))
    for pid in ('001','022','279','297','144','131','g09','095','149','g19'):
        im=Image.open(f'{ROOT}/assets/img/{pid}.webp').convert('RGB')
        r=max(1200/im.width,630/im.height); im=im.resize((round(im.width*r),round(im.height*r)),Image.LANCZOS)
        l=(im.width-1200)//2; t=(im.height-630)//2; im=im.crop((l,t,l+1200,t+630)).convert('RGBA')
        sh=Image.new('RGBA',(1200,630),(0,0,0,0)); 
        from PIL import ImageDraw
        d=ImageDraw.Draw(sh)
        for y in range(630): d.line([(0,y),(1200,y)],fill=(22,19,15,int(200*max(0,(y-250)/380))))
        im.alpha_composite(sh); im.alpha_composite(logo,(40,630-logo.height-30))
        im.convert('RGB').save(f'{OUT}/assets/og/og-{pid}.jpg',quality=82)

def main():
    load_flame()
    if os.path.exists(OUT):
        for f in os.listdir(OUT):
            if f=='.git': continue
            p=os.path.join(OUT,f); shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
    os.makedirs(OUT+'/assets/logo',exist_ok=True)
    shutil.copytree(ROOT+'/assets/img',OUT+'/assets/img'); shutil.copytree(ROOT+'/assets/brand',OUT+'/assets/brand')
    for f in ['okbd-horizontal-dark.svg','okbd-stacked-dark.svg','okbd-favicon.svg','okbd-emblem-dark.svg']: shutil.copy(f'/workspace/site9/logo/svg/{f}',OUT+'/assets/logo/')
    for f in ['favicon-180.png','favicon-192.png','favicon-512.png','okbd-emblem-dark.png']: shutil.copy(f'/workspace/site9/logo/png/{f}',OUT+'/assets/logo/')
    shutil.copy('/workspace/site9/logo/png/favicon.ico',OUT+'/favicon.ico')
    shutil.copy(ROOT+'/site.css',OUT+'/assets/site.css'); shutil.copy(ROOT+'/site.js',OUT+'/assets/site.js')
    for fn,f in [('index.html',home),('outdoor-kitchens.html',kitchens),('fireplaces.html',fireplaces),('backyards.html',backyards),('brands.html',brands),('gallery.html',gallery),('design-process.html',process),('about.html',about),('reviews.html',reviews),('specials.html',specials),('contact.html',contact),('404.html',notfound)]:
        s=f(); assert not re.search(r'\{[A-Z_]+\}',re.sub(r'<script.*?</script>','',s,flags=re.S)), fn
        open(f'{OUT}/{fn}','w').write(s)
    extras(); og_images()
    # copy generator for transparency/backups
    os.makedirs(OUT+'/generator',exist_ok=True)
    for f in ['build.py','data.py','photos.py','process.py','logo.py','site.css','site.js']: shutil.copy(f'{ROOT}/{f}',OUT+'/generator/')
    print('built')
if __name__=='__main__': main()
