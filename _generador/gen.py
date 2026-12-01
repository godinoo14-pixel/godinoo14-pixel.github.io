import json, os, html, urllib.parse, datetime
TODAY = datetime.date.today().isoformat()
MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
# === CONFIGURACIÓN DE MONETIZACIÓN ===
ADSENSE_CLIENT = "ca-pub-3194168303618877"   # p.ej. "ca-pub-1234567890123456" cuando AdSense te apruebe
GA_ID = "GTM-5RTXD6QD"          # p.ej. "G-ABC123XYZ" (Google Analytics); se usa GA_IDS por dominio si está relleno
GA_IDS = {}         # {"cochecuentas.es": "G-...", "calculadoradias.es": "G-...", "gastoluz.es": "G-..."}
AMAZON_TAG = ""       # p.ej. "cochecuentas-21" (tu ID de Amazon Afiliados)
def amz(q, label):
    u = "https://www.amazon.es/s?k=" + urllib.parse.quote_plus(q) + ("&tag=" + AMAZON_TAG if AMAZON_TAG else "")
    return f'<a class="afl" href="{u}" rel="sponsored nofollow noopener" target="_blank">{label}</a>'
def ext(u, label):
    return f'<a class="afl" href="{u}" rel="sponsored nofollow noopener" target="_blank">{label}</a>'
INDEXNOW_KEY = "8e05f4ba4cd46c3058928bdd08a6dd0e"   # clave IndexNow (Bing, DuckDuckGo, Yandex): se publica como <clave>.txt en la raíz
NETWORK = [("CocheCuentas", "https://cochecuentas.es/"), ("CalculadoraDías", "https://calculadoradias.es/"), ("GastoLuz", "https://gastoluz.es/")]
OWNER = "Juan Pedro Godino Moreno"
MAIL = 'el correo indicado en el <a href="/aviso-legal.html">aviso legal general del sitio</a>'

def css(acc):
    return """*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:#1d2433;background:#f6f7fb;line-height:1.6}
a{color:ACC}header{background:#fff;border-bottom:1px solid #e5e7ef}header .w{display:flex;justify-content:space-between;align-items:center;padding:14px 16px;flex-wrap:wrap}
.logo{font-weight:800;font-size:1.25rem;text-decoration:none;color:#1d2433}.logo span{color:ACC}nav a{margin-left:14px;font-size:.92rem;text-decoration:none;color:#4a5165}
.w{max-width:860px;margin:0 auto;padding:0 16px}h1{font-size:1.75rem;line-height:1.25;margin:28px 0 8px}h2{font-size:1.25rem;margin-top:32px}
.lead{color:#4a5165;font-size:1.05rem}.card{background:#fff;border:1px solid #e5e7ef;border-radius:14px;padding:20px;margin:20px 0;box-shadow:0 1px 3px rgba(0,0,0,.04)}
label{display:block;font-weight:600;font-size:.9rem;margin:12px 0 4px}input,select,textarea{width:100%;padding:11px 12px;border:1px solid #cfd3df;border-radius:10px;font-size:1rem;background:#fff;font-family:inherit}
.row{display:grid;grid-template-columns:1fr 1fr;gap:0 14px}@media(max-width:560px){.row{grid-template-columns:1fr}nav a{margin-left:8px;font-size:.85rem}}
button{margin-top:16px;width:100%;padding:13px;border:0;border-radius:10px;background:ACC;color:#fff;font-size:1.05rem;font-weight:700;cursor:pointer}
.res{margin-top:18px;padding:16px;border-radius:12px;background:ACCBG;font-size:1.05rem;display:none}.res b.big{font-size:1.7rem;display:block;color:ACC}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:14px;margin:20px 0}.tool{background:#fff;border:1px solid #e5e7ef;border-radius:14px;padding:18px;text-decoration:none;color:inherit;display:block}
.tool:hover{border-color:ACC}.tool h3{margin:0 0 6px;color:ACC;font-size:1.05rem}.tool p{margin:0;color:#4a5165;font-size:.92rem}
.ad{margin:22px 0;min-height:90px;border:1px dashed #cfd3df;border-radius:10px;display:flex;align-items:center;justify-content:center;color:#9aa0b0;font-size:.8rem}
.faq details{background:#fff;border:1px solid #e5e7ef;border-radius:10px;padding:12px 14px;margin:8px 0}.faq summary{font-weight:600;cursor:pointer}
.chk{display:flex;align-items:center;gap:8px;margin:6px 0}.chk input[type=checkbox]{width:auto}.chk input[type=number]{width:90px;padding:6px}.chk span{flex:1}
table{width:100%;border-collapse:collapse;font-size:.95rem}td,th{padding:8px;border-bottom:1px solid #e5e7ef;text-align:left}@media(max-width:560px){table{font-size:.88rem}td,th{padding:6px 4px}}
footer{margin-top:48px;background:#fff;border-top:1px solid #e5e7ef;padding:22px 0;font-size:.85rem;color:#6b7185}footer a{margin-right:12px;color:#6b7185}
#ck{position:fixed;bottom:0;left:0;right:0;background:#1d2433;color:#fff;padding:14px 16px;font-size:.88rem;display:none;z-index:9}#ck button{width:auto;margin:8px 8px 0 0;padding:8px 16px;font-size:.9rem}#ck .no{background:#4a5165}
.note{font-size:.85rem;color:#6b7185}.ficha{display:flex;gap:16px;align-items:center;margin-bottom:12px}.pegatina{flex:0 0 auto;width:84px;height:84px;border-radius:50%;color:#fff;font-weight:800;font-size:1.6rem;display:flex;align-items:center;justify-content:center;text-align:center;line-height:1;box-shadow:inset 0 0 0 5px rgba(255,255,255,.35)}.placa{display:inline-block;font-family:monospace;font-size:1.3rem;font-weight:700;letter-spacing:2px;background:#fff;border:2px solid #1d2433;border-left:14px solid #003399;border-radius:6px;padding:3px 10px;margin-bottom:6px}.avisos{margin-top:12px;font-size:.95rem}.avisos ul{margin:6px 0 0;padding-left:20px}#rec a{margin-right:8px}.upd{font-size:.82rem;color:#6b7185;margin:-2px 0 6px}.share{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:18px 0;font-size:.9rem;color:#4a5165}.share a{padding:7px 12px;border-radius:999px;background:#fff;border:1px solid #e5e7ef;text-decoration:none;font-weight:600}.affbox div{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}.tg{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:14px;margin:16px 0}.tm b{display:block;text-transform:capitalize;margin-bottom:4px}.tw{display:grid;grid-template-columns:repeat(7,1fr);gap:2px;font-size:.8rem;text-align:center}.tw i{font-style:normal;color:#6b7185}.tq{display:inline-block;padding:3px 0;border-radius:4px;background:#f1f3f7;min-width:22px;text-align:center}.tM{background:#ffe8a3}.tT{background:#ffc9a0}.tN{background:#b9c7f0}.tD{background:#bfe5c8}.tF{box-shadow:inset 0 0 0 2px #d6336c}@media print{header,footer,#ck,.share,.affbox,.faq,.grid,button{display:none!important}}.afl{display:inline-block;padding:9px 14px;border:1px solid ACC;border-radius:999px;text-decoration:none;font-weight:600;font-size:.92rem}""".replace("ACCBG", acc + "14").replace("ACC", acc)

JS_BASE = """const eur=n=>n.toLocaleString('es-ES',{style:'currency',currency:'EUR'});
const nf=(n,d=2)=>n.toLocaleString('es-ES',{maximumFractionDigits:d});
const v=id=>parseFloat(String(document.getElementById(id).value).replace(',','.'))||0;
function show(id,h){const r=document.getElementById(id);r.innerHTML=h;r.style.display='block';}
(function(){let s=null;try{s=localStorage.getItem('ck')}catch(e){}const b=document.getElementById('ck');if(!s)b.style.display='block';
function set(x){try{localStorage.setItem('ck',x)}catch(e){}b.style.display='none';}
document.getElementById('cka').onclick=()=>{set('1');if(window.loadGA)loadGA();};document.getElementById('ckr').onclick=()=>set('0');if(s==='1'&&window.loadGA)loadGA();})();
"""

def ga_js(site):
    gid = GA_IDS.get(site.get('domain', ''), GA_ID)
    if not gid:
        return ""
    if gid.startswith("GTM-"):
        # Contenedor de Google Tag Manager: se carga con gtm.js (gtag.js no sirve para identificadores GTM-)
        return ("window.loadGA=function(){if(window._ga)return;window._ga=1;window.dataLayer=window.dataLayer||[];window.dataLayer.push({'gtm.start':new Date().getTime(),event:'gtm.js'});"
                "var s=document.createElement('script');s.async=1;s.src='https://www.googletagmanager.com/gtm.js?id=" + gid + "';document.head.appendChild(s);};\n")
    return ("window.loadGA=function(){if(window._ga)return;window._ga=1;var s=document.createElement('script');s.async=1;s.src='https://www.googletagmanager.com/gtag/js?id=" + gid + "';document.head.appendChild(s);"
            "window.dataLayer=window.dataLayer||[];window.gtag=function(){dataLayer.push(arguments);};gtag('js',new Date());" + ("gtag('config','" + gid + "');" if gid.startswith("G-") else "") + "};\n")

def page(site, slug, title, desc, body, faqs=(), h1=None, extra_js=""):
    base = site['base']
    url = base + ("" if slug == "index" else slug + ".html")
    is_tool = slug not in ("index", "aviso-legal", "privacidad", "cookies", "404", "sobre-nosotros")
    ld = [{"@context": "https://schema.org", "@type": "WebPage", "name": title, "description": desc, "url": url, "inLanguage": "es-ES", "dateModified": TODAY, "publisher": {"@type": "Organization", "name": site['name'], "url": base, "logo": base + "favicon.svg"}}]
    if slug == "index":
        ld.append({"@context": "https://schema.org", "@type": "WebSite", "name": site['name'], "url": base, "inLanguage": "es-ES"})
    else:
        ld.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": site['name'], "item": base},
            {"@type": "ListItem", "position": 2, "name": (h1 or title.split(' | ')[0]), "item": url}]})
    if is_tool:
        ld.append({"@context": "https://schema.org", "@type": "WebApplication", "name": (h1 or title.split(' | ')[0]), "url": url,
                   "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any", "inLanguage": "es-ES",
                   "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}})
    if faqs:
        ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]})
    faqh = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faqs)
    faqh = f'<h2>Preguntas frecuentes</h2><div class="faq">{faqh}</div>' if faqs else ""
    rel = ""
    if slug not in ("index", "aviso-legal", "privacidad", "cookies", "404"):
        rel = '<h2>Otras calculadoras</h2><div class="grid">' + "".join(
            f'<a class="tool" href="{t[0]}.html"><h3>{t[1]}</h3><p>{t[2]}</p></a>' for t in site['tools'] if t[0] != slug) + '</div>'
    a = site.get('aff', {}).get(slug)
    aff = f'<div class="card affbox"><b>Te puede interesar</b><div>{a}</div><p class="note">Enlaces patrocinados: si compras a través de ellos podemos recibir una comisión sin coste para ti.</p></div>' if a else ''
    net = ' · '.join(f'<a href="{u}">{n}</a>' for n, u in NETWORK if n != site['name'])
    _d = datetime.date.fromisoformat(TODAY)
    upd = f'<p class="upd">Actualizado: {MESES[_d.month - 1]} de {_d.year} · Gratis y sin registro</p>' if is_tool else ''
    q = urllib.parse.quote
    share = (f'<div class="share"><span>¿Te ha sido útil? Compártela:</span>'
             f'<a href="https://wa.me/?text={q(title.split(" | ")[0] + " " + url)}" rel="noopener" target="_blank">WhatsApp</a>'
             f'<a href="https://t.me/share/url?url={q(url)}&text={q(title.split(" | ")[0])}" rel="noopener" target="_blank">Telegram</a>'
             f'<a href="https://twitter.com/intent/tweet?url={q(url)}&text={q(title.split(" | ")[0])}" rel="noopener" target="_blank">X</a></div>') if is_tool else ''
    counter = "" if slug in ("404", "estadisticas") else (
        "(function(){try{if(localStorage.getItem('nocount'))return;}catch(e){}"
        "var d=new Date(),k=d.getFullYear()+String(d.getMonth()+1).padStart(2,'0')+String(d.getDate()).padStart(2,'0');"
        "var h=function(x){try{fetch('https://abacus.jasoncameron.dev/hit/" + site['domain'] + "/'+x).catch(function(){});}catch(e){}};"
        "h('total');h('d-'+k);h('p-" + slug + "');"
        "try{if(localStorage.getItem('ck')==='1'&&localStorage.getItem('uv')!==k){localStorage.setItem('uv',k);h('u-'+k);}}catch(e){}})();\n")
    navl = "".join(f'<a href="{t[0]}.html">{t[3]}</a>' for t in [x for x in site['tools'] if x[3]][:3]) + site.get('nav_extra', '')
    e = html.escape
    return f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{url}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="website"><meta property="og:url" content="{url}">
<meta property="og:site_name" content="{site['name']}"><meta property="og:locale" content="es_ES"><meta property="og:image" content="{base}og/{slug}.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="{site['acc']}"><link rel="icon" href="favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="style.css">
{('<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client='+ADSENSE_CLIENT+'" crossorigin="anonymous"></script>') if ADSENSE_CLIENT else "<!-- AdSense: rellena ADSENSE_CLIENT en gen.py -->"}
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head><body>
<header><div class="w"><a class="logo" href="index.html">{site['logo']}</a><nav>{navl}</nav></div></header>
<main class="w"><h1>{h1 or title.split(' | ')[0]}</h1>{upd}{body}{share}
{aff}{faqh}{rel}</main>
<footer><div class="w"><p>© {TODAY[:4]} {site['name']} · Resultados orientativos; no sustituyen asesoramiento profesional.</p>
<p>Más calculadoras gratis: {net}</p><a href="sobre-nosotros.html">Sobre nosotros</a><a href="aviso-legal.html">Aviso legal</a><a href="privacidad.html">Privacidad</a><a href="cookies.html">Cookies</a></div></footer>
<div id="ck">Usamos cookies propias y de terceros (Google) para analítica y publicidad. <a href="cookies.html" style="color:#fff">Más info</a><br><button id="cka">Aceptar</button><button class="no" id="ckr">Rechazar</button></div>
<script>
{ga_js(site)}{JS_BASE}{counter}
{extra_js}
if(typeof calc==='function'){{try{{const r=document.getElementById('r');if(r&&r.style.display!=='block')calc();}}catch(e){{}}}}
</script></body></html>"""

def legal(site):
    n = site['name']
    al = f"""<p>En cumplimiento de la Ley 34/2002 de Servicios de la Sociedad de la Información (LSSI-CE) se informa de que el titular de este sitio web es <b>{OWNER}</b>.</p>
<h2>Objeto</h2><p>{n} ofrece calculadoras y herramientas gratuitas de carácter informativo. Los resultados son estimaciones orientativas y no constituyen asesoramiento profesional. El titular no se responsabiliza de decisiones tomadas en base a ellos.</p>
<h2>Propiedad intelectual</h2><p>Los textos, diseño y código de este sitio pertenecen a su titular salvo indicación en contrario. Queda prohibida su reproducción sin autorización.</p>
<h2>Enlaces de afiliado</h2><p>Este sitio puede contener enlaces de afiliado: si compras a través de ellos podemos recibir una comisión sin coste adicional para ti.</p>"""
    pr = f"""<p><b>Responsable:</b> {OWNER}.</p><h2>Qué datos tratamos</h2><p>Las calculadoras funcionan íntegramente en tu navegador: los datos que introduces no se envían ni se guardan en ningún servidor. Contamos las páginas vistas de forma anónima con un contador externo (Abacus), que solo suma uno por cada visita y no guarda cookies, direcciones ni datos que te identifiquen. Si aceptas las cookies, además contamos una vez al día tu navegador como visitante único. Las herramientas de publicidad de Google solo se activan si das tu consentimiento.</p>
<h2>Base legal</h2><p>Tu consentimiento (art. 6.1.a RGPD), que puedes retirar en cualquier momento borrando las cookies de tu navegador.</p><h2>Derechos</h2><p>Puedes ejercer tus derechos de acceso, rectificación, supresión, oposición, limitación y portabilidad contactando con el responsable. También puedes reclamar ante la Agencia Española de Protección de Datos (aepd.es).</p>"""
    ck = """<p>Este sitio usa cookies técnicas (necesarias para recordar tu elección sobre cookies) y, solo si las aceptas, cookies de terceros:</p>
<table><tr><th>Cookie</th><th>Titular</th><th>Finalidad</th></tr><tr><td>ck (localStorage)</td><td>Propia</td><td>Recordar tu consentimiento</td></tr><tr><td>uv (localStorage)</td><td>Propia</td><td>Contar visitantes únicos por día (solo si aceptas)</td></tr><tr><td>_ga, _gid</td><td>Google Analytics</td><td>Estadísticas de visitas</td></tr><tr><td>__gads, IDE</td><td>Google AdSense</td><td>Mostrar y medir publicidad</td></tr></table>
<p>Puedes retirar el consentimiento o borrar las cookies desde la configuración de tu navegador. Cómo usa Google los datos: policies.google.com/technologies/partner-sites</p>"""
    return [("aviso-legal", "Aviso legal | " + n, "Aviso legal de " + n, al),
            ("privacidad", "Política de privacidad | " + n, "Política de privacidad de " + n, pr),
            ("cookies", "Política de cookies | " + n, "Política de cookies de " + n, ck)]

def og_images(site, items):
    """Imagen 1200x630 para compartir en WhatsApp, Telegram, X y Facebook (og:image) de cada página."""
    d = site['dir']; os.makedirs(f"{d}/og", exist_ok=True)
    try:
        from playwright.sync_api import sync_playwright
    except Exception as ex:
        print("Aviso: sin playwright, no se generan imágenes og/", ex); return
    e = html.escape
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
        for slug, t in items:
            t = t.replace("<", "").replace(">", "")
            fs = 78 if len(t) < 34 else 64 if len(t) < 52 else 54
            pg.set_content(f"""<html><body style="margin:0;width:1200px;height:630px;background:{site['acc']};font-family:Inter,Segoe UI,Roboto,Arial,sans-serif;display:flex">
<div style="margin:48px;flex:1;background:#fff;border-radius:36px;padding:64px 72px;display:flex;flex-direction:column;justify-content:space-between">
<div style="font-size:40px;font-weight:800;color:#1d2433">{site['logo'].replace('<span>', '<span style="color:' + site['acc'] + '">')}</div>
<div style="font-size:{fs}px;font-weight:800;line-height:1.12;color:#1d2433">{e(t)}</div>
<div style="font-size:30px;color:#4a5165">Calculadora gratis · {site['domain']}</div></div></body></html>""")
            pg.screenshot(path=f"{d}/og/{slug}.png", type="png")
        b.close()

def build(site, pages):
    d = site['dir']
    os.makedirs(d, exist_ok=True)
    open(f"{d}/style.css", "w").write(css(site['acc']))
    grid = '<div class="grid">' + "".join(
        f'<a class="tool" href="{t[0]}.html"><h3>{t[1]}</h3><p>{t[2]}</p></a>' for t in site['tools']) + '</div>'
    home = ("index", site['home_title'], site['home_desc'],
            site['home_intro'] + grid + site['home_extra'],
            site.get('home_faq', ()), site['home_h1'], "")
    for p in [home] + pages:
        slug, t, ds, b = p[:4]
        faqs = p[4] if len(p) > 4 else ()
        h1 = p[5] if len(p) > 5 else None
        js = p[6] if len(p) > 6 else ""
        open(f"{d}/{slug}.html", "w").write(page(site, slug, t, ds, b, faqs, h1, js))
    for slug, t, ds, b in legal(site):
        open(f"{d}/{slug}.html", "w").write(page(site, slug, t, ds, b))
    open(f"{d}/404.html", "w").write(page(site, "404", "Página no encontrada | " + site['name'], "Página no encontrada",
                                          '<p>Esta página no existe. <a href="index.html">Vuelve al inicio</a>.</p>'))
    pages_list = [("index", "Portada")] + [(t[0], t[1]) for t in site['tools']]
    others = " · ".join(f'<a href="{u}estadisticas.html">{n}</a>' for n, u in NETWORK if n != site['name'])
    stats = f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>Estadísticas | {site['name']}</title><link rel="stylesheet" href="style.css"></head><body>
<header><div class="w"><a class="logo" href="index.html">{site['logo']}</a></div></header><main class="w"><h1>Visitas de {site['name']}</h1>
<p class="note">Panel privado: no aparece en Google ni está enlazado. Otras webs: {others}</p>
<div class="card"><div class="grid" id="sum" style="grid-template-columns:repeat(2,1fr)"></div><div id="bars" style="display:flex;align-items:flex-end;gap:3px;height:140px;margin-top:16px"></div><div id="bl" style="display:flex;justify-content:space-between;font-size:.75rem;color:#6b7185"></div></div>
<div class="card"><b>Páginas más vistas (desde siempre)</b><table id="pg"></table></div>
<div class="card"><b>Tus propias visitas</b><p class="note" id="nc"></p><button id="nb" style="width:auto;padding:10px 16px"></button></div>
<p class="note">Visitas = páginas vistas. Visitantes únicos = navegadores distintos al día que aceptaron cookies, así que suelen ser menos que los reales.</p></main>
<script>
const NS='{site['domain']}',P={json.dumps(pages_list, ensure_ascii=False)};
const sleep=m=>new Promise(r=>setTimeout(r,m));
let FAIL=0,OK=0;
async function g(k,w){{await sleep(w||0);for(let t=0;t<2;t++){{try{{const c=new AbortController(),tm=setTimeout(()=>c.abort(),7000);const r=await fetch('https://abacus.jasoncameron.dev/get/'+NS+'/'+k,{{signal:c.signal,cache:'no-store'}});clearTimeout(tm);if(r.status==404){{OK++;return 0;}}if(r.ok){{OK++;return (await r.json()).value||0;}}}}catch(e){{}}await sleep(800);}}FAIL++;return null;}}
const nn=x=>x===null?'—':x;
const dk=d=>d.getFullYear()+String(d.getMonth()+1).padStart(2,'0')+String(d.getDate()).padStart(2,'0');
function box(t,v,s){{return '<div class="tool"><p>'+t+'</p><h3 style="font-size:1.6rem;margin:4px 0">'+v.toLocaleString('es-ES')+'</h3><p>'+(s||'')+'</p></div>';}}
function nc(){{let on=false;try{{on=!!localStorage.getItem('nocount')}}catch(e){{}}document.getElementById('nc').textContent=on?'Tus visitas desde este navegador NO se cuentan.':'Tus visitas desde este navegador SÍ se cuentan.';document.getElementById('nb').textContent=on?'Volver a contarme':'No contar mis visitas en este navegador';}}
document.getElementById('nb').onclick=()=>{{try{{localStorage.getItem('nocount')?localStorage.removeItem('nocount'):localStorage.setItem('nocount','1')}}catch(e){{}}nc();}};nc();
document.getElementById('sum').innerHTML='<p class="note">Cargando visitas…</p>';
(async()=>{{const days=[];for(let i=13;i>=0;i--){{const d=new Date();d.setDate(d.getDate()-i);days.push(d);}}
const [tot,td,u0,yd]=await Promise.all([g('total'),g('d-'+dk(days[13]),150),g('u-'+dk(days[13]),300),g('d-'+dk(days[12]),450)]);
document.getElementById('sum').innerHTML=box('Hoy',nn(td),nn(u0)+' visitantes únicos')+box('Ayer',nn(yd),'')+box('Últimos 7 días','…','')+box('Total',nn(tot),'desde que se instaló el contador');
if(FAIL&&!OK){{document.getElementById('sum').insertAdjacentHTML('beforeend','<p class="note" style="grid-column:1/-1">El servicio del contador no responde ahora mismo. Vuelve a abrir esta página en unos minutos.</p>');}}
const vis=(await Promise.all(days.slice(0,12).map((d,i)=>g('d-'+dk(d),i*200)))).concat([td,yd].reverse()).map(x=>x||0);
vis[12]=yd||0;vis[13]=td||0;const w7=vis.slice(7).reduce((a,b)=>a+b,0);
document.getElementById('sum').children[2].outerHTML=box('Últimos 7 días',w7,'');
const mx=Math.max(1,...vis);document.getElementById('bars').innerHTML=vis.map((v,i)=>'<div title="'+days[i].toLocaleDateString('es-ES')+': '+v+'" style="flex:1;height:'+Math.max(3,Math.round(v/mx*100))+'%;background:{site['acc']};border-radius:3px 3px 0 0"></div>').join('');
document.getElementById('bl').innerHTML='<span>'+days[0].toLocaleDateString('es-ES',{{day:'numeric',month:'short'}})+'</span><span>hoy</span>';
const rows=[];for(const [s,n] of P){{rows.push([n,s,(await g('p-'+s,150))||0]);rows.sort((a,b)=>b[2]-a[2]);document.getElementById('pg').innerHTML='<tr><th>Página</th><th>Visitas</th></tr>'+rows.map(r=>'<tr><td><a href="'+(r[1]=='index'?'./':r[1]+'.html')+'">'+r[0]+'</a></td><td>'+r[2].toLocaleString('es-ES')+'</td></tr>').join('');}}
}})();
</script></body></html>"""
    open(f"{d}/estadisticas.html", "w").write(stats)
    letter = site['name'][0]
    open(f"{d}/favicon.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="{site["acc"]}"/><text x="32" y="44" font-family="Arial,sans-serif" font-size="36" font-weight="700" fill="#fff" text-anchor="middle">{letter}</text></svg>')
    about = site.get('about', f"<p>{site['name']} es un proyecto independiente de calculadoras gratuitas en español. Cada herramienta funciona en tu navegador, sin registro y sin guardar tus datos.</p>") + \
        "<h2>Cómo hacemos las calculadoras</h2><p>Partimos de fórmulas conocidas y de fuentes oficiales cuando las hay, explicamos el cálculo en cada página y revisamos las herramientas con regularidad. Los resultados son orientativos: para decisiones importantes, confírmalos con un profesional.</p>" + \
        "<h2>¿Has visto un error?</h2><p>Si algún resultado no te cuadra o echas en falta una calculadora, cuéntanoslo: mejoramos las webs cada semana.</p>"
    open(f"{d}/sobre-nosotros.html", "w").write(page(site, "sobre-nosotros", "Sobre nosotros | " + site['name'], "Quién está detrás de " + site['name'] + " y cómo hacemos nuestras calculadoras.", about, h1="Sobre " + site['name']))
    urls = [site['base']] + [site['base'] + p[0] + ".html" for p in pages] + [site['base'] + "sobre-nosotros.html"]
    open(f"{d}/sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"<url><loc>{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls) + "</urlset>\n")
    og_images(site, [("index", site['home_h1'])] + [(p[0], p[5] if len(p) > 5 and p[5] else p[1].split(' | ')[0]) for p in pages] + [("sobre-nosotros", "Sobre " + site['name'])] + [(x[0], x[1].split(' | ')[0]) for x in legal(site)] + [("404", "Página no encontrada")])
    open(f"{d}/CNAME", "w").write(site["domain"] + "\n")
    open(f"{d}/.nojekyll", "w").write("")
    open(f"{d}/{INDEXNOW_KEY}.txt", "w").write(INDEXNOW_KEY)
    bots = ["Googlebot", "Bingbot", "GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "Claude-User", "PerplexityBot", "Perplexity-User", "Google-Extended", "Applebot", "Applebot-Extended", "DuckDuckBot", "YandexBot"]
    open(f"{d}/robots.txt", "w").write("".join(f"User-agent: {b}\nAllow: /\n\n" for b in bots) + f"User-agent: *\nAllow: /\nDisallow: /estadisticas.html\n\nSitemap: {site['base']}sitemap.xml\n")
    # llms.txt: resumen de la web para buscadores con IA (ChatGPT, Claude, Perplexity, Gemini)
    tl = {p[0]: (p[1].split(' | ')[0], p[2]) for p in pages}
    llms = f"# {site['name']}\n\n> {site['home_desc']}\n\nCalculadoras gratuitas en español para España, sin registro. Cada página explica la fórmula, incluye un ejemplo y cita la fuente oficial cuando la hay. Web: {site['base']}\n\n## Herramientas\n\n"
    llms += "".join(f"- [{tl[t[0]][0]}]({site['base']}{t[0]}.html): {tl[t[0]][1]}\n" for t in site['tools'] if t[0] in tl)
    llms += f"\n## Sobre el sitio\n\n- [Sobre nosotros]({site['base']}sobre-nosotros.html)\n- [Aviso legal]({site['base']}aviso-legal.html)\n\n## Otras webs de la misma red\n\n" + "".join(f"- [{n}]({u})\n" for n, u in NETWORK if n != site['name'])
    open(f"{d}/llms.txt", "w").write(llms)
    # Anuncios automáticos de AdSense: con ADSENSE_CLIENT relleno se carga el script en <head> y Google coloca los anuncios solo.
    if ADSENSE_CLIENT:
        open(f"{d}/ads.txt", "w").write("google.com, " + ADSENSE_CLIENT.replace("ca-", "") + ", DIRECT, f08c47fec0942fa0\n")
