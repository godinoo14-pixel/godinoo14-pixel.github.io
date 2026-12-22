import json, os, html, urllib.parse, datetime
TODAY = datetime.date.today().isoformat()
MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
# === CONFIGURACIÓN DE MONETIZACIÓN ===
ADSENSE_CLIENT = "ca-pub-3194168303618877"   # p.ej. "ca-pub-1234567890123456" cuando AdSense te apruebe
GA_ID = "GTM-5RTXD6QD"          # p.ej. "G-ABC123XYZ" (Google Analytics); se usa GA_IDS por dominio si está relleno
GA_IDS = {}         # {"cochecuentas.es": "G-...", "calculadoradias.es": "G-...", "gastoluz.es": "G-..."}
AMAZON_TAG = ""       # p.ej. "cochecuentas-21" (tu ID de Amazon Afiliados)
def amz(q, label):
    if not AMAZON_TAG:
        return ""  # sin ID de afiliado no se publican enlaces a Amazon (18/12/2026: no aportan nada y AdSense rechazó gastoluz.es)
    u = "https://www.amazon.es/s?k=" + urllib.parse.quote_plus(q) + ("&tag=" + AMAZON_TAG if AMAZON_TAG else "")
    return f'<a class="afl" href="{u}" rel="sponsored nofollow noopener" target="_blank">{label}</a>'
def ext(u, label):
    return f'<a class="afl" href="{u}" rel="sponsored nofollow noopener" target="_blank">{label}</a>'
INDEXNOW_KEY = "8e05f4ba4cd46c3058928bdd08a6dd0e"   # clave IndexNow (Bing, DuckDuckGo, Yandex): se publica como <clave>.txt en la raíz
NETWORK = [("CocheCuentas", "https://cochecuentas.es/"), ("CalculadoraDías", "https://calculadoradias.es/"), ("GastoLuz", "https://gastoluz.es/")]
OWNER = "Juan Pedro Godino Moreno"
CONTACT = 'pedro.godino.negocio@gmail.com'  # correo de contacto público (Pedro lo autorizó el 20/12/2026)
MAIL = f'el correo <a href="mailto:{CONTACT}">{CONTACT}</a>'

ICONS = {
    "placa": '<rect x="2" y="7" width="20" height="10" rx="2"/><path d="M6 12h3M12 12h6"/>',
    "surtidor": '<path d="M3 22V5a2 2 0 0 1 2-2h7a2 2 0 0 1 2 2v17M2 22h13M6 8h5"/><path d="M14 10h2a2 2 0 0 1 2 2v4a1.5 1.5 0 0 0 3 0V8l-3-3"/>',
    "coche": '<path d="M3 17v-4l2-5h14l2 5v4H3z"/><path d="M6 17v2M18 17v2"/><circle cx="7.5" cy="13.5" r="1"/><circle cx="16.5" cy="13.5" r="1"/>',
    "recibo": '<path d="M6 2h12v20l-3-2-3 2-3-2-3 2z"/><path d="M9 7h6M9 11h6M9 15h4"/>',
    "escudo": '<path d="M12 2l8 3v6c0 5-3.5 9-8 11-4.5-2-8-6-8-11V5z"/><path d="M12 8v5M12 16h.01"/>',
    "llave": '<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.8-3.8a6 6 0 0 1-7.9 7.9l-6.9 6.9a2.1 2.1 0 0 1-3-3l6.9-6.9a6 6 0 0 1 7.9-7.9z"/>',
    "lupa": '<circle cx="11" cy="11" r="7"/><path d="M21 21l-4.3-4.3"/>',
    "check": '<path d="M20 6L9 17l-5-5"/>',
    "rayo": '<path d="M13 2L3 14h9l-1 8 10-12h-9l1-8z"/>',
    "datos": '<ellipse cx="12" cy="5" rx="8" ry="3"/><path d="M4 5v14c0 1.7 3.6 3 8 3s8-1.3 8-3V5"/><path d="M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3"/>',
    "persona": '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 4-6 8-6s8 2 8 6"/>',
    "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
    "calendario": '<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/>',
    "reloj": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 3"/>',
    "maletin": '<rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/>',
    "paraguas": '<path d="M23 12a11 11 0 0 0-22 0z"/><path d="M12 12v8a2 2 0 0 0 4 0"/>',
    "corazon": '<path d="M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.7l-1-1.1a5.5 5.5 0 0 0-7.8 7.8l1 1.1L12 21l7.8-7.5 1-1.1a5.5 5.5 0 0 0 0-7.8z"/>',
    "termometro": '<path d="M14 14.8V4a2 2 0 0 0-4 0v10.8a4 4 0 1 0 4 0z"/>',
    "enchufe": '<path d="M9 2v6M15 2v6"/><path d="M6 8h12v4a6 6 0 0 1-12 0z"/><path d="M12 18v4"/>',
    "sol": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
    "bombilla": '<path d="M9 18h6M10 22h4"/><path d="M12 2a7 7 0 0 0-4 12.7V17h8v-2.3A7 7 0 0 0 12 2z"/>',
    "candado": '<rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>',
}
def icon(name, size=20):
    return f'<svg class="i" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS.get(name, "")}</svg>'

# Diseño v3 (21/12/2026): estilo editorial, sin degradados ni brillos; titulares en Source Serif 4 (OFL, alojada en /fonts/serif.woff2)
V2CSS = r""":root{--ink:#1c1b19;--ink2:#3b3a36;--mut:#6d6b65;--line:#e6e2da;--line2:#cfcac0;--bg:#fff;--paper:#f6f4ef;--accd:ACCD;--accbg:ACCBG;--serif:"Source Serif",Georgia,"Times New Roman",serif}[hidden]{display:none!important}
html{-webkit-text-size-adjust:100%}
body{font-family:Inter,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;font-size:16.5px;line-height:1.65;color:var(--ink);background:var(--bg);-webkit-font-smoothing:antialiased;font-feature-settings:"cv11","ss01"}
.w{max-width:1140px;padding:0 24px}
a{color:var(--accd);text-decoration-thickness:1px;text-underline-offset:.18em}a:hover{color:var(--ink)}nav a{margin-left:0}
h1,h2,h3{font-family:var(--serif);color:var(--ink);font-weight:600}
h1{font-size:2.5rem;line-height:1.12;letter-spacing:-.018em}
h2{font-size:1.6rem;line-height:1.22;letter-spacing:-.01em;margin:52px 0 14px}
h3{font-size:1.18rem;line-height:1.3;letter-spacing:-.005em}
p,li{max-width:72ch}
.lead{color:var(--ink2);font-size:1.13rem;line-height:1.6}
::selection{background:ACC33}
:focus-visible{outline:2px solid var(--ink);outline-offset:2px}
/* Cabecera */
.hd{position:sticky;top:0;z-index:20;background:#fff;border-top:3px solid ACC;border-bottom:1px solid var(--line)}
header .w.hdw{display:flex;align-items:center;gap:6px;height:62px;padding:0 24px;flex-wrap:nowrap}
.hd .logo{display:flex;align-items:center;gap:10px;margin-right:auto;font-family:Inter,system-ui,sans-serif;font-weight:800;font-size:1.3rem;letter-spacing:-.035em;white-space:nowrap;color:var(--ink);text-decoration:none}
.hd .logo .lt,footer .flogo .lt{color:var(--ink)}.hd .logo .lt span,footer .flogo .lt span{color:var(--accd)}
.hd .lm,footer .lm{display:inline-flex;flex:0 0 auto;line-height:0}.hd .lm svg,footer .lm svg{display:block}
.cnav{display:flex;gap:0}.cnav a{padding:8px 7px;font-size:.88rem;font-weight:500;color:var(--ink2);text-decoration:none;white-space:nowrap;border-radius:0}.cnav a:hover{color:var(--ink);text-decoration:underline;text-decoration-color:ACC;text-decoration-thickness:2px;text-underline-offset:8px}
.mbtn{width:auto;margin:0 0 0 10px;padding:8px 14px;font-size:.9rem;font-weight:500;border-radius:4px;display:inline-flex;align-items:center;gap:8px;background:#fff;color:var(--ink);border:1px solid var(--line2);white-space:nowrap;min-height:0}.mbtn:hover{background:var(--paper);border-color:var(--ink)}
@media(max-width:1260px){.cnav{display:none}}
.menu{border-top:1px solid var(--line);background:#fff;max-height:calc(100vh - 65px);overflow:auto;padding:22px 0 32px;box-shadow:0 18px 30px rgba(28,27,25,.10)}
.menu input{font-size:1.05rem;padding:13px 14px;border-radius:4px;background:#fff;border:1px solid var(--ink)}
.mgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:4px 36px;margin-top:8px}
.mcat b{display:block;margin:22px 0 6px;padding-bottom:6px;border-bottom:1px solid var(--ink);color:var(--ink);font-size:.74rem;text-transform:uppercase;letter-spacing:.09em}.mcat b svg{display:none}
.mcat a{display:block;padding:6px 0;margin:0;color:var(--ink2);text-decoration:none;font-size:.95rem;border-bottom:1px solid var(--line)}.mcat a:hover{color:var(--accd);text-decoration:underline}
/* Portada */
.hero{position:relative;background:var(--paper);color:var(--ink);padding:56px 0 60px;border-bottom:1px solid var(--line)}
.hero:before{content:none}
.hgrid{position:relative;display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,.8fr);gap:64px;align-items:start}
.eyebrow{display:block;padding:0;background:none;border:0;font-size:.74rem;font-weight:600;letter-spacing:.1em;text-transform:uppercase;color:var(--accd)}
.eyebrow i{display:none}
.hero h1{color:var(--ink);font-size:2.9rem;margin:14px 0 18px;line-height:1.05;letter-spacing:-.025em;font-weight:600}.hero h1 em{font-style:normal;color:var(--accd)}
.hero .lead{color:var(--ink2);font-size:1.15rem;max-width:600px;margin:0}.hero .lead a{color:var(--ink);text-decoration-color:ACC}.hero .lead b{color:var(--ink)}
.plate{background:#fff;color:var(--ink);border:1px solid var(--line2);border-radius:6px;padding:20px 22px 18px;margin:30px 0 0;box-shadow:0 1px 0 rgba(28,27,25,.04);max-width:600px}
.plate>label{display:block;margin:0 0 12px;font-family:var(--serif);font-size:1.12rem;font-weight:600;color:var(--ink)}
.qgrid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:0 12px}.qgrid label{margin:0 0 6px;font-size:.82rem}.qgrid input{min-width:0}
.qres{margin-top:14px;padding:12px 14px;border-left:3px solid ACC;background:var(--paper);font-size:.95rem;line-height:1.5}.qres b{font-size:1.4rem;color:var(--ink);letter-spacing:-.01em;font-variant-numeric:tabular-nums}.qres a{font-weight:600}
.prow{display:flex;gap:10px}.prow .pl{flex:1;min-width:0}.prow button{width:auto;margin:0;padding:0 24px;white-space:nowrap}
.pl{display:flex;border:2px solid var(--ink);border-radius:5px;overflow:hidden;background:#fff}
.eu{background:#003399;color:#fff;font-weight:700;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;padding:5px 8px;font-size:.78rem;gap:3px}.eu:before{content:"\2605";font-size:.55rem;color:#ffcc00}
.pl input{border:0;border-radius:0;font-size:1.5rem;font-family:ui-monospace,SFMono-Regular,Menlo,monospace;letter-spacing:3px;text-transform:uppercase;text-align:center;font-weight:700;min-height:54px;box-shadow:none!important}
.plate .note{margin:10px 0 0;font-size:.84rem}
.hchips{display:flex;flex-wrap:wrap;gap:6px 18px;margin-top:22px;align-items:baseline;font-size:.92rem;color:var(--mut);max-width:620px}
.hchips span{font-size:.74rem;font-weight:600;letter-spacing:.09em;text-transform:uppercase;color:var(--mut);width:100%}
.hchips a{padding:0;background:none;border:0;color:var(--ink);text-decoration:underline;text-decoration-color:var(--line2);font-weight:500}.hchips a:hover{text-decoration-color:ACC;color:var(--ink)}
.live{background:#fff;border:1px solid var(--line2);border-top:3px solid var(--ink);border-radius:0;padding:18px 20px 6px}
.live h2{color:var(--ink);font-family:Inter,system-ui,sans-serif;font-size:.76rem;font-weight:700;letter-spacing:.1em;text-transform:uppercase;margin:0 0 2px}.live h2 svg{display:none}
.live .sub{color:var(--mut);font-size:.8rem;margin:0 0 8px}
.kpi{display:flex;justify-content:space-between;align-items:center;gap:14px;padding:13px 0;border-top:1px solid var(--line);text-decoration:none;color:var(--ink)}.kpi:hover span{text-decoration:underline;text-decoration-color:ACC}
.kpi span{font-size:.94rem;font-weight:500}.kpi small{display:block;color:var(--mut);font-size:.78rem;font-weight:400;margin-top:1px}
.kv{font-family:var(--serif);font-size:1.45rem;font-weight:600;color:var(--ink);font-variant-numeric:tabular-nums lining-nums;white-space:nowrap;letter-spacing:-.01em}
.trust{background:#fff;border-bottom:1px solid var(--line)}.tgrid{display:grid;grid-template-columns:repeat(4,1fr);gap:0}
.tgrid div{display:flex;gap:10px;align-items:center;font-size:.86rem;color:var(--ink2);font-weight:500;line-height:1.35;padding:16px 18px;border-left:1px solid var(--line)}.tgrid div:first-child{border-left:0;padding-left:0}.tgrid svg{color:var(--mut);width:18px;height:18px;flex:0 0 auto}
.shead{margin:64px 0 22px;padding-top:0}.shead h2{margin:0;font-size:2rem}.shead p{margin:8px 0 0;color:var(--mut);max-width:640px}
.kick{display:block;font-size:.74rem;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--accd);margin-bottom:8px}
.ic{display:none}
.cats,.feat{display:grid;grid-template-columns:repeat(var(--cc,3),minmax(0,1fr));gap:0 36px}
.fcard{display:flex;flex-direction:column;gap:0;background:none;border:0;border-top:2px solid var(--ink);border-radius:0;padding:16px 0 26px;text-decoration:none;color:var(--ink)}
.fcard b{display:block;font-family:var(--serif);font-size:1.28rem;font-weight:600;line-height:1.25;margin-bottom:6px;letter-spacing:-.01em}.fcard p{margin:0;color:var(--ink2);font-size:.94rem;line-height:1.5}
.fcard .go{margin-top:auto;padding-top:12px;color:var(--accd);font-weight:600;font-size:.88rem}.fcard:hover b{text-decoration:underline;text-decoration-color:ACC;text-decoration-thickness:2px;text-underline-offset:4px}
.catc{display:block;background:none;border:0;border-top:1px solid var(--line2);border-radius:0;padding:14px 0 18px;text-decoration:none;color:var(--ink)}
.catc b{display:block;font-family:var(--serif);font-size:1.12rem;font-weight:600;margin-bottom:3px}.catc p{margin:0;color:var(--mut);font-size:.9rem;line-height:1.45}.catc small{display:block;margin-top:8px;color:var(--accd);font-weight:600;font-size:.82rem}
.catc:hover b{text-decoration:underline;text-decoration-color:ACC}
section.cat{scroll-margin-top:84px}h2.sec{display:block;margin:60px 0 4px;padding-bottom:10px;border-bottom:2px solid var(--ink);scroll-margin-top:84px;font-size:1.55rem}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:0 36px;margin:0}
.tool{position:relative;display:block;background:none;border:0;border-bottom:1px solid var(--line);border-radius:0;padding:14px 0 15px;text-decoration:none;color:var(--ink);transition:none}
.tool h3{color:var(--ink);font-family:Inter,system-ui,sans-serif;font-size:1rem;font-weight:600;margin:0 0 3px;padding:0;line-height:1.35;letter-spacing:0}.tool p{margin:0;color:var(--mut);font-size:.9rem;line-height:1.5}
.tool:after{content:none}.tool:hover h3{color:var(--accd);text-decoration:underline}
.catc:hover,.fcard:hover,.tool:hover{box-shadow:none;transform:none;border-color:inherit}.fcard:hover{border-top-color:var(--ink)}.tool:hover{border-bottom-color:var(--line)}
/* Páginas de herramienta */
.phead{background:var(--paper);border-bottom:1px solid var(--line);padding:22px 0 26px}
.bc{font-size:.84rem;color:var(--mut);display:flex;flex-wrap:wrap;gap:6px;margin:0}.bc a{color:var(--mut);text-decoration:none}.bc a:hover{color:var(--ink);text-decoration:underline}
.phead h1{margin:10px 0 12px;max-width:920px}
.meta{display:flex;flex-wrap:wrap;gap:0;font-size:.85rem;color:var(--mut)}.bdg{display:inline;padding:0;border-radius:0;background:none;color:var(--mut);font-size:.85rem;font-weight:400}.bdg svg{display:none}.bdg+.bdg:before{content:"\00b7";margin:0 9px;color:var(--line2)}
.lay{display:grid;grid-template-columns:minmax(0,1fr) 280px;gap:64px;align-items:start}
.mn{min-width:0}.mn>.lead:first-child{margin-top:28px}
.side{position:sticky;top:90px;margin-top:30px;display:flex;flex-direction:column;gap:30px}
.sbox{background:none;border:0;border-top:2px solid var(--ink);border-radius:0;padding:12px 0 0}
.sbox .sh{display:block;font-size:.74rem;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--ink);margin-bottom:6px}
.sbox ul{list-style:none;margin:0;padding:0}.sbox li a{display:block;padding:7px 0;margin:0;border-bottom:1px solid var(--line);border-radius:0;color:var(--ink2);text-decoration:none;font-size:.9rem;line-height:1.4}.sbox li a:hover{color:var(--accd);background:none;text-decoration:underline}
.sbox li a[aria-current]{color:var(--ink);font-weight:600;background:none;box-shadow:inset 3px 0 0 ACC;padding-left:10px}.sbox li small{color:var(--mut);float:right;font-size:.8rem;line-height:1.75}
.cta{background:var(--paper);border:1px solid var(--line);border-top:2px solid ACC;padding:16px 18px 18px;color:var(--ink2)}.cta b{color:var(--ink);display:block;font-family:var(--serif);font-size:1.12rem;letter-spacing:0;text-transform:none;line-height:1.3}.cta p{color:var(--ink2);font-size:.9rem;margin:6px 0 14px}
.btn{display:inline-block;background:var(--ink);color:#fff!important;text-decoration:none;font-weight:600;padding:9px 16px;border-radius:4px;font-size:.9rem}.btn:hover{background:var(--accd)}
.card{background:#fff;border:1px solid var(--line2);border-radius:6px;padding:26px;margin:24px 0;box-shadow:none}
label{display:block;font-size:.86rem;font-weight:600;color:var(--ink2);margin:14px 0 6px}
input,select,textarea{border:1px solid var(--line2);border-radius:4px;min-height:46px;background:#fff;color:var(--ink);transition:border-color .12s,box-shadow .12s;font-variant-numeric:tabular-nums}
input:hover,select:hover{border-color:#a9a397}
input:focus,select:focus,textarea:focus{outline:0;border-color:var(--ink);box-shadow:0 0 0 3px ACC2e}
button,input,select,textarea{font-family:inherit}button{border-radius:4px;font-weight:600;background:ACC;color:#fff;letter-spacing:.005em;transition:background .12s}button:hover{background:var(--accd)}button:active{transform:translateY(1px)}
.res{border-radius:0 4px 4px 0;background:var(--paper);border:0;border-left:4px solid ACC;padding:18px 20px;color:var(--ink2)}.res b.big{font-family:var(--serif);font-size:2.3rem;font-weight:600;letter-spacing:-.02em;margin:2px 0 6px;color:var(--ink);font-variant-numeric:tabular-nums lining-nums;line-height:1.15}
table{width:100%;border:0;border-radius:0;border-collapse:collapse;background:#fff;font-size:.93rem;font-variant-numeric:tabular-nums;margin:14px 0}
th{background:none;font-size:.8rem;font-weight:700;color:var(--ink);text-transform:none;letter-spacing:0;border-bottom:2px solid var(--ink);padding:9px 10px 7px 0;text-align:left;vertical-align:bottom}
td{border-bottom:1px solid var(--line);padding:9px 10px 9px 0;vertical-align:top}tr:last-child td{border-bottom:1px solid var(--line2)}
.note{color:var(--mut);font-size:.86rem}.upd{display:none}
.faq details{border:0;border-top:1px solid var(--line2);border-radius:0;padding:0;margin:0;background:none}.faq details:last-child{border-bottom:1px solid var(--line2)}
.faq summary{list-style:none;padding:16px 44px 16px 0;position:relative;font-family:var(--serif);font-size:1.1rem;font-weight:600;cursor:pointer;color:var(--ink)}.faq summary::-webkit-details-marker{display:none}
.faq summary:after{content:"+";position:absolute;right:4px;top:50%;transform:translateY(-50%);font-family:Inter,sans-serif;font-size:1.3rem;color:var(--mut);font-weight:300}.faq details[open] summary:after{content:"\2212"}
.faq details p{margin:0;padding:0 0 18px;color:var(--ink2)}
.share{display:flex;flex-wrap:wrap;align-items:center;gap:6px 16px;margin:36px 0 8px;padding-top:16px;border-top:1px solid var(--line);font-size:.86rem;color:var(--mut)}.share a{background:none;border:0;padding:0;color:var(--ink);font-weight:500;text-decoration:underline;text-decoration-color:var(--line2)}.share a:hover{text-decoration-color:var(--ink)}
.srcbox,.affbox{background:var(--paper);border:0;border-top:1px solid var(--line2);border-radius:0;padding:18px 20px}.srcbox b,.affbox b{font-family:var(--serif);font-size:1.1rem}.srcbox ul{margin:8px 0 0;padding-left:18px}.srcbox li{font-size:.9rem;margin:3px 0}
.afl{display:inline-block;padding:8px 14px;margin:4px 8px 4px 0;border:1px solid var(--line2);border-radius:4px;background:#fff;color:var(--ink)!important;text-decoration:none;font-weight:600;font-size:.88rem}.afl:hover{border-color:var(--ink)}
.side{align-self:stretch}.toc{position:sticky;top:90px}.toc li a{border-bottom:0;padding:5px 0 5px 12px;box-shadow:inset 1px 0 0 var(--line2);font-size:.86rem;color:var(--mut)}.toc li a.on{color:var(--ink);font-weight:600;box-shadow:inset 3px 0 0 ACC}.toc li a:hover{text-decoration:none;color:var(--ink)}
.mn h2{scroll-margin-top:84px}.byline{color:var(--mut)!important}
@media(max-width:1000px){.toc{display:none}}
@media print{.hd,.side,footer,#ck,.share,.faq,.srcbox,.affbox,.hchips,.phead .meta,button,.btn{display:none!important}.lay{display:block}.phead{background:none;border:0;padding:0}.card{border:0;padding:0}body{font-size:11pt}a{color:inherit;text-decoration:none}}
/* Pie */
footer{background:var(--paper);color:var(--ink2);border-top:1px solid var(--line2);padding:52px 0 28px;margin-top:96px}
.fwrap{display:grid;grid-template-columns:1.5fr repeat(3,1fr);gap:40px}
footer .flogo{display:inline-flex;align-items:center;gap:10px;color:var(--ink);font-family:Inter,system-ui,sans-serif;font-weight:800;font-size:1.25rem;text-decoration:none;margin:0 0 12px;letter-spacing:-.035em}
footer p{font-size:.88rem;line-height:1.65;margin:0 0 10px;color:var(--ink2)}footer b{display:block;color:var(--ink);font-size:.72rem;text-transform:uppercase;letter-spacing:.1em;margin:4px 0 10px;padding-bottom:8px;border-bottom:1px solid var(--line2)}
footer a{color:var(--ink2);text-decoration:none;margin:0}footer a:hover{color:var(--ink);text-decoration:underline}.fcol a{display:block;padding:4px 0;font-size:.9rem}
.fbot{display:flex;flex-wrap:wrap;justify-content:space-between;gap:12px;border-top:1px solid var(--line2);margin-top:40px;padding-top:18px;font-size:.82rem;color:var(--mut)}
/* Aviso de cookies */
#ck{left:0;right:0;bottom:0;max-width:none;border-radius:0;box-shadow:0 -6px 24px rgba(28,27,25,.10);background:#fff;color:var(--ink2);border-top:1px solid var(--line2);padding:14px 24px;line-height:1.5;font-size:.88rem}#ck a{color:var(--ink)!important}
#ck button{border-radius:4px;padding:8px 18px;margin:8px 8px 0 0;font-size:.88rem;background:var(--ink);color:#fff;width:auto}#ck .no{background:#fff;color:var(--ink);border:1px solid var(--line2)}
@media(min-width:760px){#ck{text-align:center}#ck br{display:none}#ck button{margin:0 0 0 10px}}
/* Responsive */
@media(max-width:1000px){.lay{grid-template-columns:minmax(0,1fr);gap:8px}.side{position:static;margin-top:40px}.fwrap{grid-template-columns:1fr 1fr}}
@media(max-width:900px){.hgrid{grid-template-columns:minmax(0,1fr);gap:34px}.hero{padding:34px 0 40px}.cats,.feat{grid-template-columns:repeat(2,minmax(0,1fr))}.tgrid{grid-template-columns:1fr 1fr}.tgrid div:nth-child(3){border-left:0;padding-left:0}.tgrid div{border-top:1px solid var(--line)}.tgrid div:nth-child(-n+2){border-top:0}}
@media(max-width:560px){body{font-size:16px}table{display:block;overflow-x:auto;width:100%}td,th{padding:8px 8px 8px 0}.w,header .w.hdw{padding-left:18px;padding-right:18px}
.hero h1{font-size:2.15rem}h1{font-size:1.85rem}h2{font-size:1.4rem}.shead h2{font-size:1.6rem}.cats,.feat,.fwrap{grid-template-columns:minmax(0,1fr)}.prow{flex-direction:column}.prow button{padding:14px}.card{padding:18px}.plate{padding:16px}
.mbtn span{display:none}.mbtn{padding:8px 10px}.shead{margin-top:48px}h2.sec{margin-top:48px}.tgrid{grid-template-columns:minmax(0,1fr)}.tgrid div{border-left:0;padding:11px 0;border-top:1px solid var(--line)}.tgrid div:nth-child(2){border-top:1px solid var(--line)}.tgrid div:first-child{border-top:0}.res b.big{font-size:2rem}.hd .logo{font-size:1.18rem;gap:8px}.hd .lm svg{width:30px;height:30px}}"""

V2JS = r"""(function(){var sd=document.querySelector('.side'),mn=document.querySelector('.mn');if(!sd||!mn)return;var hs=[].slice.call(mn.querySelectorAll(':scope>h2'));if(hs.length<4)return;
var ul='';hs.forEach(function(h,i){if(!h.id)h.id='s'+(i+1)+'-'+h.textContent.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'').slice(0,40);ul+='<li><a href="#'+h.id+'">'+h.textContent+'</a></li>';});
var d=document.createElement('div');d.className='sbox toc';d.innerHTML='<b class="sh">En esta página</b><ul>'+ul+'</ul>';sd.appendChild(d);
var ls=d.querySelectorAll('a');function up(){var k=-1;hs.forEach(function(h,i){if(h.getBoundingClientRect().top<140)k=i;});ls.forEach(function(a,i){a.classList.toggle('on',i===k);});}
window.addEventListener('scroll',up,{passive:true});up();})();
(function(){var b=document.getElementById('mbtn'),m=document.getElementById('menu'),q=document.getElementById('q'),n=document.getElementById('qn');if(!b)return;
function op(o){m.hidden=!o;b.setAttribute('aria-expanded',o?'true':'false');if(o)setTimeout(function(){q.focus();},30);}
b.onclick=function(){op(m.hidden);};document.addEventListener('keydown',function(e){if(e.key==='Escape'&&!m.hidden)op(false);});
var N=function(s){return s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();};
q.oninput=function(){var t=N(q.value.trim()),any=0;m.querySelectorAll('.mcat').forEach(function(c){var k=0;c.querySelectorAll('a').forEach(function(a){var ok=!t||N(a.textContent+' '+(a.getAttribute('data-k')||'')).indexOf(t)>-1;a.hidden=!ok;if(ok)k++;});c.hidden=!k;any+=k;});n.hidden=!!any;};
q.onkeydown=function(e){if(e.key==='Enter'){var a=m.querySelector('.mcat a:not([hidden])');if(a)location.href=a.href;}};})();
"""

def _mix(acc, t, f):
    r, g, b = (int(acc[i:i + 2], 16) for i in (1, 3, 5))
    return "#%02x%02x%02x" % tuple(round(c + (t - c) * f) for c in (r, g, b))

# Inter alojada en la propia web (15/12/2026): sin peticiones a Google Fonts (más rápido y sin enviar la IP del visitante a Google). Licencia SIL OFL en /fonts/OFL.txt.
FONTFACE = ("@font-face{font-family:Inter;font-style:normal;font-weight:100 900;font-display:swap;src:url(/fonts/inter.woff2) format('woff2')}\n"
            "@font-face{font-family:'Source Serif';font-style:normal;font-weight:200 900;font-display:swap;src:url(/fonts/serif.woff2) format('woff2')}\n")


def css(acc, v2=False):
    if not v2:
        return _css(acc)
    return FONTFACE + _css(acc) + "\n" + V2CSS.replace("ACCBG", acc + "14").replace("ACCD", _mix(acc, 0, .18)).replace("ACCL", _mix(acc, 255, .38)).replace("ACC", acc)

def _css(acc):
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
.note{font-size:.85rem;color:#6b7185}.ficha{display:flex;gap:16px;align-items:center;margin-bottom:12px}.pegatina{flex:0 0 auto;width:84px;height:84px;border-radius:50%;color:#fff;font-weight:800;font-size:1.6rem;display:flex;align-items:center;justify-content:center;text-align:center;line-height:1;box-shadow:inset 0 0 0 5px rgba(255,255,255,.35)}.placa{display:inline-block;font-family:monospace;font-size:1.3rem;font-weight:700;letter-spacing:2px;background:#fff;border:2px solid #1d2433;border-left:14px solid #003399;border-radius:6px;padding:3px 10px;margin-bottom:6px}.avisos{margin-top:12px;font-size:.95rem}.avisos ul{margin:6px 0 0;padding-left:20px}#rec a{margin-right:8px}.upd{font-size:.82rem;color:#6b7185;margin:-2px 0 6px}.share{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:18px 0;font-size:.9rem;color:#4a5165}.share a{padding:7px 12px;border-radius:999px;background:#fff;border:1px solid #e5e7ef;text-decoration:none;font-weight:600}.affbox div{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}.tg{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:14px;margin:16px 0}.tm b{display:block;text-transform:capitalize;margin-bottom:4px}.tw{display:grid;grid-template-columns:repeat(7,1fr);gap:2px;font-size:.8rem;text-align:center}.tw i{font-style:normal;color:#6b7185}.tq{display:inline-block;padding:3px 0;border-radius:4px;background:#f1f3f7;min-width:22px;text-align:center}.tM{background:#ffe8a3}.tT{background:#ffc9a0}.tN{background:#b9c7f0}.tD{background:#bfe5c8}.tF{box-shadow:inset 0 0 0 2px #d6336c}@media print{header,footer,#ck,.share,.affbox,.faq,.grid,button{display:none!important}}.srcbox ul{margin:8px 0 0;padding-left:20px}.srcbox li{margin:3px 0}.afl{display:inline-block;padding:9px 14px;border:1px solid ACC;border-radius:999px;text-decoration:none;font-weight:600;font-size:.92rem}""".replace("ACCBG", acc + "14").replace("ACC", acc)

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

# Logotipos (21/12/2026): CocheCuentas = cuentakilómetros, CalculadoraDías = hoja de calendario, GastoLuz = rayo. SVG 32×32.
LOGOS = {'cochecuentas.es': '<rect width="32" height="32" rx="8" fill="#1c1b19"/><path d="M8.58 24.92A10.5 10.5 0 1 1 26.40 16.04" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round"/><path d="M9.60 17.50L7.80 17.50M11.47 12.97L10.20 11.70M16.00 11.10L16.00 9.30M20.53 12.97L21.80 11.70M22.40 17.50L24.20 17.50" stroke="#fff" stroke-opacity=".55" stroke-width="1.6" stroke-linecap="round"/><path d="M26.47 18.23A10.5 10.5 0 0 1 23.42 24.92" fill="none" stroke="#f97316" stroke-width="2.4" stroke-linecap="round"/><path d="M16 17.5L22.69 11.48" stroke="#f97316" stroke-width="2.6" stroke-linecap="round"/><circle cx="16" cy="17.5" r="2.6" fill="#f97316"/><circle cx="16" cy="17.5" r="1" fill="#1c1b19"/>', 'calculadoradias.es': '<rect x="1" y="2" width="30" height="29" rx="6" fill="#fff" stroke="#1c1b19" stroke-width="2"/><path d="M1 8a6 6 0 0 1 6-6h18a6 6 0 0 1 6 6v3H1z" fill="#b42318"/><path d="M9 0.5v5M23 0.5v5" stroke="#1c1b19" stroke-width="2.4" stroke-linecap="round"/><text x="16" y="27" text-anchor="middle" font-family="Source Serif,Georgia,serif" font-weight="700" font-size="15" fill="#1c1b19">31</text>', 'gastoluz.es': '<rect width="32" height="32" rx="8" fill="#1c1b19"/><path d="M18.2 4.5 8.6 18h6.2l-1.4 9.5 9.9-14h-6.4z" fill="#3fd0d4"/>'}
def logo_svg(site, size=34):
    m = LOGOS.get(site.get('domain', ''))
    return f'<svg width="{size}" height="{size}" viewBox="0 0 32 32" aria-hidden="true">{m}</svg>' if m else icon(site.get('logo_icon', 'coche'), 20)

def catmap(site):
    return {sl: c for c in site.get('cats', []) for sl in c[3]}

def v2_header(site):
    tl = {t[0]: t for t in site['tools']}
    e = html.escape
    cn = "".join(f'<a href="/#{c[0]}">{c[4]}</a>' for c in site['cats'])
    mg = "".join(f'<div class="mcat"><b>{icon(c[2], 16)}{c[1]}</b>' + "".join(f'<a href="{sl}.html" data-k="{e(tl[sl][2])}">{tl[sl][1]}</a>' for sl in c[3] if sl in tl) + '</div>' for c in site['cats'])
    return (f'<header class="hd"><div class="w hdw"><a class="logo" href="/" aria-label="{site["name"]}, inicio"><span class="lm">{logo_svg(site)}</span><span class="lt">{site["logo"]}</span></a><nav class="cnav" aria-label="Categorías">{cn}</nav>'
            f'<button class="mbtn" id="mbtn" type="button" aria-expanded="false" aria-controls="menu" aria-label="Buscar calculadoras">{icon("lupa", 18)}<span>Buscar calculadora</span></button></div>'
            f'<div class="menu" id="menu" hidden><div class="w"><input id="q" type="search" placeholder="¿Qué quieres calcular? Ej.: ITV, gasolina, multa…" autocomplete="off" aria-label="Buscar una calculadora">'
            f'<p id="qn" class="note" hidden>No encontramos ninguna calculadora con ese nombre. Prueba con otra palabra.</p><div class="mgrid">{mg}</div></div></div></header>')

def v2_footer(site, net):
    tl = {t[0]: t for t in site['tools']}
    cats = "".join(f'<a href="/#{c[0]}">{c[1]}</a>' for c in site['cats'])
    pop = "".join(f'<a href="{x}.html">{tl[x][1]}</a>' for x in site.get('popular', [])[:6] if x in tl)
    return (f'<footer><div class="w"><div class="fwrap"><div><a class="flogo" href="/"><span class="lm">{logo_svg(site)}</span><span class="lt">{site["logo"]}</span></a><p>{site.get("foot_about", "")}</p></div>'
            f'<div class="fcol"><b>Categorías</b>{cats}</div><div class="fcol"><b>Las más usadas</b>{pop}</div>'
            f'<div class="fcol"><b>{site["name"]}</b><a href="sobre-nosotros.html">Sobre nosotros</a><a href="sobre-nosotros.html#contacto">Contacto</a><a href="aviso-legal.html">Aviso legal</a><a href="privacidad.html">Privacidad</a><a href="cookies.html">Cookies</a><b style="margin-top:20px">Otras webs</b>{net.replace(" · ", "")}</div></div>'
            f'<div class="fbot"><span>© {TODAY[:4]} {site["name"]}. Resultados orientativos; no sustituyen el asesoramiento de un profesional.</span><span>{site.get("foot_data", "")}</span></div></div></footer>')

def v2_side(site, slug):
    c = catmap(site).get(slug)
    tl = {t[0]: t for t in site['tools']}
    out = ""
    if c:
        out += (f'<div class="sbox"><b class="sh"><span class="ic">{icon(c[2], 18)}</span>{c[1]}</b><ul>' + "".join(
            f'<li><a href="{x}.html"' + (' aria-current="page"' if x == slug else '') + f'>{tl[x][1]}</a></li>' for x in c[3] if x in tl) + '</ul></div>')
    out += site.get('side_cta', '')
    out += ('<div class="sbox"><b class="sh">Todas las categorías</b><ul>' + "".join(
        f'<li><a href="/#{k[0]}">{k[1]} <small>{len([x for x in k[3] if x in tl])}</small></a></li>' for k in site['cats']) + '</ul></div>')
    return out

def v2_related(site, slug):
    return ""

def v2_home_grid(site):
    tl = {t[0]: t for t in site['tools']}
    cm = catmap(site)
    feat = "".join(f'<a class="fcard" href="{x}.html"><span class="ic">{icon(cm[x][2], 22)}</span><b>{tl[x][1]}</b><p>{tl[x][2]}</p><span class="go">Abrir herramienta →</span></a>' for x in site.get('popular', []) if x in tl)
    cards = "".join(f'<a class="catc" href="#{c[0]}"><span class="ic">{icon(c[2], 22)}</span><span><b>{c[1]}</b><p>{site.get("cat_desc", {}).get(c[0], "")}</p><small>{len([x for x in c[3] if x in tl])} herramientas →</small></span></a>' for c in site['cats'])
    secs = "".join(f'<section class="cat" id="{c[0]}"><h2 class="sec"><span class="ic">{icon(c[2])}</span>{c[1]}</h2><div class="grid">' + "".join(
        f'<a class="tool" href="{tl[x][0]}.html"><h3>{tl[x][1]}</h3><p>{tl[x][2]}</p></a>' for x in c[3] if x in tl) + '</div></section>' for c in site['cats'])
    return (f'<div class="shead"><span class="kick">Empieza aquí</span><h2>Las herramientas más usadas</h2><p>{site.get("popular_sub","Las calculadoras que más se consultan cada día.")}</p></div><div class="feat">{feat}</div>'
            f'<div class="shead" id="todas"><span class="kick">Todas las herramientas</span><h2>Explora por categorías</h2><p>{len(tl)} calculadoras gratuitas, ordenadas por lo que necesitas resolver.</p></div><div class="cats"{' style="--cc:4"' if len(site['cats']) == 4 else ''}>{cards}</div>{secs}')

def page(site, slug, title, desc, body, faqs=(), h1=None, extra_js=""):
    base = site['base']
    url = base + ("" if slug == "index" else slug + ".html")
    is_tool = slug not in ("index", "aviso-legal", "privacidad", "cookies", "404", "sobre-nosotros")
    ld = [{"@context": "https://schema.org", "@type": "WebPage", "name": title, "description": desc, "url": url, "inLanguage": "es-ES", "dateModified": TODAY, "publisher": {"@type": "Organization", "name": site['name'], "url": base, "logo": base + "favicon.svg"}}]
    if slug == "index":
        ld.append({"@context": "https://schema.org", "@type": "WebSite", "name": site['name'], "url": base, "inLanguage": "es-ES"})
    else:
        _c = catmap(site).get(slug)
        _it = [{"@type": "ListItem", "position": 1, "name": site['name'], "item": base}]
        if _c:
            _it.append({"@type": "ListItem", "position": 2, "name": _c[1], "item": base + "#" + _c[0]})
        _it.append({"@type": "ListItem", "position": len(_it) + 1, "name": (h1 or title.split(' | ')[0]), "item": url})
        ld.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": _it})
    if slug.startswith("guia-"):
        _au = {"@type": "Person", "name": "Pedro Godino", "url": base + "sobre-nosotros.html"} if "Revisado por" in body else {"@type": "Organization", "name": site['name'], "url": base}
        ld.append({"@context": "https://schema.org", "@type": "Article", "headline": (h1 or title.split(' | ')[0])[:110], "description": desc, "url": url, "mainEntityOfPage": url, "inLanguage": "es-ES",
                   "datePublished": "2026-12-20", "dateModified": TODAY, "author": _au,
                   "publisher": {"@type": "Organization", "name": site['name'], "url": base, "logo": {"@type": "ImageObject", "url": base + "favicon.svg"}}})
    elif is_tool:
        ld.append({"@context": "https://schema.org", "@type": "WebApplication", "name": (h1 or title.split(' | ')[0]), "url": url,
                   "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any", "inLanguage": "es-ES",
                   "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}})
    if faqs:
        ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]})
    faqh = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faqs)
    faqh = f'<h2>Preguntas frecuentes</h2><div class="faq">{faqh}</div>' if faqs else ""
    rel = ""
    v2 = bool(site.get('cats'))
    if v2 and slug not in ("index", "aviso-legal", "privacidad", "cookies", "404", "sobre-nosotros"):
        rel = v2_related(site, slug)
    elif slug not in ("index", "aviso-legal", "privacidad", "cookies", "404"):
        rel = '<h2>Otras calculadoras</h2><div class="grid">' + "".join(
            f'<a class="tool" href="{t[0]}.html"><h3>{t[1]}</h3><p>{t[2]}</p></a>' for t in site['tools'] if t[0] != slug) + '</div>'
    a = (site.get('aff', {}).get(slug) or "").strip()
    _afnote = "Enlaces patrocinados: si compras a través de ellos podemos recibir una comisión sin coste para ti." if (AMAZON_TAG and "amazon." in a) else "Enlaces a webs externas, que se abren en otra pestaña."
    aff = f'<div class="card affbox"><b>Te puede interesar</b><div>{a}</div><p class="note">{_afnote}</p></div>' if a else ''
    # Fuentes oficiales de la página (S['src'][slug] o S['src_default']): lista de (nombre, url)
    _src = site.get('src', {}).get(slug) if is_tool else None
    if is_tool and _src is None:
        _src = site.get('src_default')
    if _src:
        aff = ('<div class="card srcbox"><b>Fuentes y método</b><p class="note">Las cifras y fórmulas de esta página se basan en estas fuentes oficiales; revisamos los datos cuando cambian. Los resultados son orientativos.</p><ul>'
               + "".join(f'<li><a href="{u}" rel="noopener" target="_blank">{n}</a></li>' for n, u in _src) + '</ul></div>') + aff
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
    _h1 = h1 or title.split(' | ')[0]
    after = ""
    fonts = ""
    if v2:
        fonts = '<link rel="preload" href="/fonts/inter.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="/fonts/serif.woff2" as="font" type="font/woff2" crossorigin>'
        if site.get('domain') == 'cochecuentas.es' and ('carb/' in body or 'carb/' in extra_js):
            fonts += '<script src="/carb-live.js"></script>'  # plan B de precios de carburantes (15/12/2026)
        hdr = v2_header(site)
        _c = catmap(site).get(slug)
        upd = ""
        if slug == "index":
            top = (f'<div class="hero"><div class="w hgrid"><div><span class="eyebrow"><i></i>{site.get("home_eyebrow", "")}</span><h1>{site.get("home_h1_html", _h1)}</h1>{site.get("home_hero", "")}</div>'
                   f'<div>{site.get("home_side", "")}</div></div></div>{site.get("home_trust", "")}\n<main class="w">')
        else:
            bc = '<nav class="bc" aria-label="Estás en"><a href="/">Inicio</a><span>›</span>' + (f'<a href="/#{_c[0]}">{_c[1]}</a><span>›</span>' if _c else '') + '</nav>'
            bd = ""
            if is_tool:
                bd = (f'<div class="meta"><span class="bdg">{icon("check", 14)}Actualizado: {MESES[_d.month - 1]} de {_d.year}</span><span class="bdg">{icon("check", 14)}Gratis y sin registro</span>'
                      + (f'<span class="bdg">{_c[1]}</span>' if _c else '') + '</div>')
            top = f'<div class="phead"><div class="w">{bc}<h1>{_h1}</h1>{bd}</div></div>'
            if is_tool:
                top += '<div class="w lay"><main class="mn">'
                after = f'<aside class="side" aria-label="Más herramientas">{v2_side(site, slug)}</aside></div>'
            else:
                top += '<main class="w">'
        ftr = v2_footer(site, ' · '.join(f'<a href="{u}">{n}</a>' for n, u in NETWORK if n != site['name']))
    else:
        hdr = f'<header><div class="w"><a class="logo" href="/">{site["logo"]}</a><nav>{navl}</nav></div></header>'
        top = f'<main class="w"><h1>{_h1}</h1>'
        ftr = (f'<footer><div class="w"><p>© {TODAY[:4]} {site["name"]} · Resultados orientativos; no sustituyen asesoramiento profesional.</p>\n'
               f'<p>Más calculadoras gratis: {net}</p><a href="sobre-nosotros.html">Sobre nosotros</a><a href="aviso-legal.html">Aviso legal</a><a href="privacidad.html">Privacidad</a><a href="cookies.html">Cookies</a></div></footer>')
    e = html.escape
    return f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title.rsplit(" | ", 1)[0] if len(title) > 60 and title.endswith(" | " + site["name"]) else title)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{url}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="website"><meta property="og:url" content="{url}">
<meta property="og:site_name" content="{site['name']}"><meta property="og:locale" content="es_ES"><meta property="og:image" content="{base}og/{slug}.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="{site['acc']}"><link rel="icon" href="favicon.svg" type="image/svg+xml">{fonts}<link rel="stylesheet" href="style.css">
{('<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client='+ADSENSE_CLIENT+'" crossorigin="anonymous"></script>') if ADSENSE_CLIENT else "<!-- AdSense: rellena ADSENSE_CLIENT en gen.py -->"}
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head><body>
{hdr}
{top}{upd}{body}{share}
{aff}{faqh}{rel}</main>{after}
{ftr}
<div id="ck">Usamos cookies propias y de terceros (Google) para analítica y publicidad. <a href="cookies.html" style="color:#fff">Más info</a><br><button id="cka">Aceptar</button><button class="no" id="ckr">Rechazar</button></div>
<script>
{ga_js(site)}{JS_BASE}{V2JS if v2 else ''}{counter}
{extra_js}
if(typeof calc==='function'){{try{{const r=document.getElementById('r');if(r&&r.style.display!=='block')calc();}}catch(e){{}}}}
</script></body></html>"""

def legal(site):
    n = site['name']
    al = f"""<p>En cumplimiento de la Ley 34/2002 de Servicios de la Sociedad de la Información (LSSI-CE) se informa de que el titular de este sitio web es <b>{OWNER}</b>. Correo de contacto: <a href="mailto:{CONTACT}">{CONTACT}</a>.</p>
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
    open(f"{d}/style.css", "w").write(css(site['acc'], bool(site.get('cats'))))
    if site.get('cats'):
        import shutil as _sh2
        os.makedirs(f"{d}/fonts", exist_ok=True)
        _sh2.copyfile("vendor/inter/inter.woff2", f"{d}/fonts/inter.woff2")
        _sh2.copyfile("vendor/inter/OFL.txt", f"{d}/fonts/OFL.txt")
        _sh2.copyfile("vendor/serif/serif.woff2", f"{d}/fonts/serif.woff2")
        _sh2.copyfile("vendor/serif/OFL.txt", f"{d}/fonts/OFL-serif.txt")
        if site.get('domain') == 'cochecuentas.es':
            _sh2.copyfile("vendor/carb-live.js", f"{d}/carb-live.js")
    grid = '<div class="grid">' + "".join(
        f'<a class="tool" href="{t[0]}.html"><h3>{t[1]}</h3><p>{t[2]}</p></a>' for t in site['tools']) + '</div>'
    home = ("index", site['home_title'], site['home_desc'],
            site['home_intro'] + (v2_home_grid(site) if site.get('cats') else grid) + site['home_extra'],
            site.get('home_faq', ()), site['home_h1'], site.get('home_js', ""))
    for p in [home] + pages:
        slug, t, ds, b = p[:4]
        faqs = p[4] if len(p) > 4 else ()
        h1 = p[5] if len(p) > 5 else None
        js = p[6] if len(p) > 6 else ""
        open(f"{d}/{slug}.html", "w").write(page(site, slug, t, ds, b, faqs, h1, js))
    for slug, t, ds, b in legal(site):
        open(f"{d}/{slug}.html", "w").write(page(site, slug, t, ds, b))
    open(f"{d}/404.html", "w").write(page(site, "404", "Página no encontrada | " + site['name'], "Página no encontrada",
                                          '<p>Esta página no existe. <a href="/">Vuelve al inicio</a>.</p>'))
    pages_list = [("index", "Portada")] + [(t[0], t[1]) for t in site['tools']]
    others = " · ".join(f'<a href="{u}estadisticas.html">{n}</a>' for n, u in NETWORK if n != site['name'])
    stats = f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>Estadísticas | {site['name']}</title><link rel="stylesheet" href="style.css"></head><body>
<header><div class="w"><a class="logo" href="/">{site['logo']}</a></div></header><main class="w"><h1>Visitas de {site['name']}</h1>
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
    open(f"{d}/favicon.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32">{LOGOS[site["domain"]]}</svg>' if site.get("domain") in LOGOS else f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="{site["acc"]}"/><text x="32" y="44" font-family="Arial,sans-serif" font-size="36" font-weight="700" fill="#fff" text-anchor="middle">{letter}</text></svg>')
    about = site.get('about', f"<p>{site['name']} es un proyecto independiente de calculadoras gratuitas en español. Cada herramienta funciona en tu navegador, sin registro y sin guardar tus datos.</p>") + \
        f"<h2>Quién hay detrás</h2><p>{site['name']} es una web independiente creada y mantenida por {OWNER}, titular del sitio (lo encontrarás también en el <a href=\"aviso-legal.html\">aviso legal</a>). Forma parte de una pequeña red de webs de calculadoras gratuitas en español, junto a " + " y ".join(f'<a href="{u}">{n}</a>' for n, u in NETWORK if n != site['name']) + ". No tiene relación con ninguna Administración pública: cuando usamos datos oficiales, lo decimos y enlazamos la fuente.</p>" + \
        "<h2>De dónde salen los datos</h2>" + site.get('about_data', "<p>De fuentes oficiales y públicas, que enlazamos en el apartado «Fuentes y método» de cada calculadora.</p>") + \
        "<h2>Cómo hacemos las calculadoras</h2><p>Partimos de fórmulas conocidas y de fuentes oficiales cuando las hay, explicamos el cálculo en cada página con un ejemplo resuelto y revisamos las herramientas con regularidad: cuando cambia una tarifa, un impuesto o un calendario oficial, actualizamos la página y su fecha en el mapa del sitio. Los resultados son orientativos: para decisiones importantes, confírmalos con un profesional.</p>" + \
        "<h2>Publicidad</h2><p>La web es gratuita y se financia con publicidad de Google, que solo usa cookies si las aceptas. Los anuncios no influyen en los cálculos ni en los textos.</p>" + \
        "<h2 id=\"contacto\">Contacto</h2><p>Si algún resultado no te cuadra, echas en falta una calculadora o quieres hacernos cualquier consulta, escríbenos a <a href=\"mailto:" + CONTACT + "\">" + CONTACT + "</a>. Respondemos en unos días y mejoramos las webs cada semana.</p>"
    open(f"{d}/sobre-nosotros.html", "w").write(page(site, "sobre-nosotros", "Sobre nosotros | " + site['name'], "Quién está detrás de " + site['name'] + " y cómo hacemos nuestras calculadoras.", about, h1="Sobre " + site['name']))
    urls = [site['base']] + [site['base'] + p[0] + ".html" for p in pages] + [site['base'] + "sobre-nosotros.html"]
    # lastmod real: solo cambia cuando cambia el contenido de la página (sin contar la fecha del día), para que Google confíe en el sitemap
    import hashlib
    lmf = f"lastmod_{site['domain']}.json"
    try:
        lm = json.load(open(lmf))
    except Exception:
        lm = {}
    _dd = datetime.date.fromisoformat(TODAY)
    def _norm(t):
        return t.replace(TODAY, "").replace(f"{MESES[_dd.month - 1]} de {_dd.year}", "")
    for u in urls:
        fn = f"{d}/index.html" if u == site['base'] else f"{d}/{u[len(site['base']):]}"
        h = hashlib.sha1(_norm(open(fn).read()).encode()).hexdigest()
        if lm.get(u, {}).get("h") != h:
            lm[u] = {"h": h, "d": TODAY}
    json.dump(lm, open(lmf, "w"), indent=0, ensure_ascii=False)
    # dateModified del JSON-LD = misma fecha que el lastmod del sitemap (antes era la fecha de cada generación)
    for u in urls:
        fn = f"{d}/index.html" if u == site['base'] else f"{d}/{u[len(site['base']):]}"
        _t = open(fn).read()
        if lm[u]['d'] != TODAY and f'"dateModified": "{TODAY}"' in _t:
            open(fn, "w").write(_t.replace(f'"dateModified": "{TODAY}"', f'"dateModified": "{lm[u]["d"]}"'))
    open(f"{d}/sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"<url><loc>{u}</loc><lastmod>{lm[u]['d']}</lastmod></url>\n" for u in urls) + "</urlset>\n")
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
