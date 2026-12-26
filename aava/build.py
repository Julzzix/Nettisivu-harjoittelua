"""Generate static pages. Only trusted, editor-authored HTML belongs in content.py."""
from pathlib import Path
import json, os, shutil
import content as c

root = Path(__file__).resolve().parent
out = root.parent/'docs'
out.mkdir(exist_ok=True)
shutil.copytree(root/'assets',out/'assets',dirs_exist_ok=True)
url = os.getenv('SITE_URL','https://julzzix.github.io/Nettisivu-harjoittelua/').rstrip('/')+'/'
live = os.getenv('PUBLIC_BUILD')=='yes'
if live and ('aava.example' in url or not url.startswith('https://')):
    raise ValueError('Aseta SITE_URL julkaisua varten.')
pages = []
nav = [('projektit','Projektit'),('palvelut','Palvelut'),('minusta','Minusta'),('artikkelit','Artikkelit')]
if c.products: nav.append(('tuotteet','Tuotteet'))
mark = '<svg aria-hidden="true" viewBox="0 0 56 34" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round"><path d="M1 30 19 4l18 26M14 30 30 8l19 22M30 30l10-14 14 14"/><circle cx="43" cy="6" r="3.3" fill="currentColor" stroke="none"/></svg>'
brand = f'<a class="brand" href="@/" aria-label="Aava Kelo, etusivu">{mark}Aava Kelo</a>'
arrow = '<svg class="arrow" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M4 20 20 4M5 4h15v15"/></svg>'
def btn(href,text,style=''):
    return f'<a class="btn {style}" href="{href}">{text}{arrow}</a>'
def pic(key,lazy=True):
    return f'<img src="@/assets/{key}.webp" srcset="@/assets/{key}-sm.webp 850w, @/assets/{key}.webp {1024 if key=="aava" else 1672}w" sizes="{"(min-width:800px) 48vw, 100vw" if lazy else "100vw"}" alt="{c.photos[key][1]}" {"loading=lazy" if lazy else "fetchpriority=high"}>'
def label(t): return f'<p class="label">{t}</p>'
def page(path,title,desc,body,key='hero',kind='WebPage'):
    pages.append(path)
    dest=out/path
    dest.mkdir(parents=True,exist_ok=True)
    links=''.join(f'<a href="@/#{s}">{name}</a>' for s,name in nav)
    home=not path
    meta=title+' — Aava Kelo' if path else 'Aava Kelo — Ulkoilu- ja matkailuvalokuvaaja'
    schema={'@context':'https://schema.org','@type':kind,'name':title,'description':desc,'url':url+path,'inLanguage':'fi','image':url+'assets/'+key+'.jpg'}
    if kind=='Article': schema.update(headline=title,author={'@type':'Person','name':'Aava Kelo'})
    socials=''.join(f'<a href="{u}">{n}</a>' for n,u in c.social)
    invite='' if path=='yhteys/' else f'<aside class="invite wrap">{label("Yhteydenotto")}<h2>Kuvataanko <i>yhdessä?</i></h2>{btn("@/yhteys/","Ota yhteyttä")}</aside>'
    html=f'''<!doctype html>
<html lang="fi"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{meta}</title><meta name="description" content="{desc}">
{'' if live else '<meta name="robots" content="noindex,nofollow">'}
<link rel="canonical" href="{url+path}">
<meta property="og:title" content="{meta}"><meta property="og:description" content="{desc}">
<meta property="og:type" content="{'article' if kind=='Article' else 'website'}"><meta property="og:locale" content="fi_FI">
<meta property="og:url" content="{url+path}"><meta property="og:image" content="{url}assets/{key}.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="@/assets/icon.svg"><link rel="preload" href="@/assets/instrument-serif-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="@/assets/site.css"><script defer src="@/assets/site.js"></script>
<script type="application/ld+json">{json.dumps(schema,ensure_ascii=False)}</script></head>
<body class="{'home' if home else 'inside'}" id="alku">
<a class="skip" href="#sisalto">Siirry sisältöön</a>
<header>{brand}<button id="menu" aria-label="Valikko" aria-expanded="false" aria-controls="nav"><span></span><span></span></button>
<nav id="nav" aria-label="Päävalikko">{links}{btn("@/yhteys/","Ota yhteyttä","outline")}</nav></header>
<main id="sisalto">{body}</main>{invite}
<footer class="wrap">{brand}<div>{socials}<a href="@/tietosuoja/">Tietosuoja</a><a href="#alku">Alkuun ↑</a></div>
<small>Fiktiivinen harjoitussivusto. Henkilö ja projektit ovat kuvitteellisia, kuvat on luotu tekoälyllä.</small></footer></body></html>'''
    (dest/'index.html').write_text(html.replace('@/',('../'*path.count('/') or './')))
slides=''.join(f'<div class="slide" data-place="{c.photos[k][0]}" data-path="@/projektit/{slug}/" {"" if i==0 else "hidden"}>{pic(k,i!=0)}</div>' for i,(slug,_,k,*_) in enumerate(c.projects))
hero=f'''<section class="hero" aria-label="Kuvakaruselli">{slides}
<div class="intro">{label('Valokuvaaja  ·  Rovaniemi')}
<h1>Pohjoisen<br><i>valossa.</i></h1>
<p>Olen Aava Kelo. Kuvaan luontoa ja ihmisiä pohjoisen matkailu- ja ulkoilubrändeille.</p>
{btn('#projektit','Tutustu töihini','down')}</div>
<div class="controls"><div class="switch">
<button aria-label="Edellinen kuva">{arrow}</button><button aria-label="Seuraava kuva">{arrow}</button>
<div class="count"><span id="number">01</span><div class="track"><div></div></div>{len(c.projects):02}</div></div>
<a id="place" aria-live="polite" href="@/projektit/{c.projects[0][0]}/"><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 1 1 16 0Z"/><circle cx="12" cy="10" r="3"/></svg><span>{c.photos[c.projects[0][2]][0]}</span></a></div></section>'''
works=services=posts=''
for slug,t,k,tag,idea,method,result in c.projects:
    path='projektit/'+slug+'/'
    works+=f'<a href="@/{path}"><div class="frame">{pic(k)}</div><h3>{t}{arrow}</h3>{tag} · {c.photos[k][0]}</a>'
    page(path,t,idea,f'''<article class="story wrap">{label(tag+' · '+c.photos[k][0])}<h1>{t}</h1>
    <div class="wide">{pic(k,False)}</div><div class="prose"><p class="lead">{idea}</p><h2>Toteutus</h2><p>{method}</p><h2>Kuvan käyttö</h2><p>{result}</p><a class="textlink" href="@/#projektit">Kaikki projektit {arrow}</a></div></article>''',k)
for i,(t,b,detail,price) in enumerate(c.services):
    services+=f'''<details><summary><span>0{i+1}</span><h3>{t}</h3><span>Alkaen {price}</span></summary>
    <div><p class="lead">{b}</p><p>{detail}</p>{btn('@/yhteys/?palvelu='+str(i),'Pyydä tarjous')}</div></details>'''
for i,(slug,t,cat,k,desc,sections) in enumerate(c.articles):
    path='artikkelit/'+slug+'/'
    posts+=f'<a data-category="{cat}" href="@/{path}"><div class="frame">{pic(k)}</div><span>{cat}</span><h3>{t}{arrow}</h3></a>'
    text=''.join(f'<h2>{h}</h2><p>{p}</p>' for h,p in sections)
    gift='<a class="textlink" href="@/assets/kuvauslista.txt" download>Lataa maksuton kuvauslista (.txt) ↓</a>' if slug=='kuvauslista' else ''
    page(path,t,desc,f'''<article class="story wrap">{label(cat)}<h1>{t}</h1><div class="wide">{pic(k,False)}</div>
    <div class="prose"><p class="lead">{desc}</p>{text}{gift}<p><a class="textlink" href="@/#artikkelit">Kaikki artikkelit {arrow}</a></p></div></article>''',k,'Article')
filters=''.join(f'<button aria-pressed="false">{cat}</button>' for cat in dict.fromkeys(p[2] for p in c.articles))
products=''.join(f'<h3>{t}</h3><p>{d}</p>{btn(u,p)}' for t,d,p,u in c.products)
page('','Aava Kelo','Pohjoisen maisemia ja ihmisiä matkailu- ja ulkoilubrändeille. Tutustu Aava Kelon kuvaprojekteihin, palveluihin ja kuvausoppaisiin.',hero+f'''
<section id="projektit" class="wrap">{label('Portfolio')}<h2>Valitut <i>projektit</i></h2><div class="grid">{works}</div></section>
<section id="palvelut" class="wrap">{label('Palvelut')}<h2>Mitä <i>kuvataan?</i></h2>{services}
<p class="note">Esimerkkihinnat yrityksille ilman arvonlisäveroa. Matkat, säävaraus ja kuvien käyttöehdot sovitaan ennen kuvausta.</p></section>
<section id="minusta" class="wrap bio"><div class="portrait">{pic('aava')}</div><div>{label('Minusta')}<h2>Hei, olen <i>Aava.</i></h2>
{''.join('<p>'+p+'</p>' for p in c.about)}{btn('@/yhteys/','Kerro ideastasi')}</div></section>
<section id="artikkelit" class="wrap">{label('Artikkelit')}<h2>Muistiinpanoja <i>matkalta</i></h2>
<div class="filters" role="group" aria-label="Suodata artikkeleita"><button aria-pressed="true">Kaikki</button>{filters}</div>
<div class="grid posts">{posts}</div>{btn(c.newsletter,'Tilaa uutiskirje') if c.newsletter else ''}</section>'''+(f'<section id="tuotteet" class="wrap"><h2>Tuotteet</h2>{products}</section>' if products else ''))
options=''.join(f'<option value="{i}">{s[0]}</option>' for i,s in enumerate(c.services))
page('yhteys/','Ota yhteyttä','Suunnitellaan kuvaus yhdessä. Kokeile kuvauspyynnön laatimista.',f'''
<section class="wrap contact"><div>{label('Yhteydenotto')}<h1>Kerro <i>ideastasi.</i></h1>
<p class="lead">Mitä haluaisit kuvata ja missä kuvat näkyisivät?</p><p>Voit kokeilla lomaketta keksityillä tiedoilla. Näet viestin esikatselun vain omalla laitteellasi. Viestiä ei lähetetä eikä tallenneta.</p>
{btn(c.booking,'Varaa aika') if c.booking else ''}
<div class="faq"><h2>Ennen kuvausta</h2>
<details><summary>Tarvitsenko valmiin kuvalistan?</summary><p>Alkuun riittää tieto siitä, kenelle kuvat on tarkoitettu ja missä ne julkaistaan. Voit myös käyttää <a href="@/artikkelit/kuvauslista/">maksutonta kuvauslistaa</a> suunnittelun tukena.</p></details>
<details><summary>Entä jos sää muuttuu?</summary><p>Sovitaan etukäteen, mitä voimme kuvata sateella ja milloin siirrämme kuvauksen varapäivälle. Mahdolliset lisäkulut kirjataan tarjoukseen.</p></details>
<details><summary>Voinko käyttää kuvia mainoksissa?</summary><p>Kerro, missä ja kuinka pitkään kampanja näkyy. Maksetusta mainonnasta sovitaan erikseen, jotta käyttöoikeudet ja hinta ovat selvät ennen kuvausta.</p></details></div></div>
<form autocomplete="off"><label>Nimi<input required maxlength="80" pattern=".*\\S.*"></label><label>Sähköposti<input required type="email" maxlength="160" placeholder="nimi@example.com"></label>
<label>Kiinnostuksen kohde<select><option value="">Muu kysymys</option>{options}</select></label>
<label>Viesti<textarea required rows="5" maxlength="2000"></textarea></label>
<label hidden>Jätä tyhjäksi<input tabindex="-1"></label>
<button class="btn" type="submit">Esikatsele viestiä{arrow}</button><noscript>Esikatselu vaatii JavaScriptin.</noscript>
<section id="result" tabindex="-1" hidden><h2>Viestin esikatselu</h2><p></p><strong>Testitila · Viestiä ei lähetetty.</strong></section></form></section>''','aava','ContactPage')
page('tietosuoja/','Tietosuoja','Miten harjoitussivusto käsittelee tietoja?','''<article class="wrap prose"><h1>Tietosuoja</h1>
<p>Kyseessä on kuvitteellisen valokuvaajan harjoitussivusto. Käytä lomakkeessa vain keksittyjä tietoja. Esikatselu käsittelee kentät selaimessasi. Sivusto ei lähetä lomaketta palvelimelle eikä tallenna sitä selaimen pysyvään muistiin.</p>
<p>Sivustolla ei ole analytiikkaa, mainosevästeitä eikä ulkopuolisia upotuksia. Kuvat ja kirjasimet latautuvat samasta palvelusta kuin sivu. GitHub Pages ylläpitää sivustoa. GitHub tallentaa vierailijoiden IP-osoitteita tietoturvaa varten. <a class="textlink" href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHubin tietosuojaseloste</a></p></article>''')
(out/'sitemap.xml').write_text('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{url+p}</loc></url>' for p in pages)+'</urlset>')
(out/'robots.txt').write_text('User-agent: *\n'+('Allow: /\nSitemap: '+url+'sitemap.xml\n' if live else 'Allow: /\n'))
