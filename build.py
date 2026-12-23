#!/usr/bin/env python3
"""Φτιάχνει το site από το content.json: / (αγγλικά), /el/, /ro/, /bg/, /de/, /tr/, /sr/, οδηγοί, sitemap.xml, robots.txt
Τρέξε: python3 build.py"""
import html
import json
import os
from urllib.parse import quote

ROOT = os.path.dirname(os.path.abspath(__file__))
C = json.load(open(os.path.join(ROOT, "content.json"), encoding="utf-8"))
SITE, LANGS, P = C["site"], C["languages"], C["photos"]
e = lambda s: html.escape(str(s), quote=True)
hl = lambda l: {"sr": "sr-Latn"}.get(l, l)  # για το Google: τα σερβικά είναι σε λατινικό αλφάβητο
path = lambda l: "/" if l == "en" else f"/{l}/"
gurl = lambda l, slug: f"{path(l)}{slug}/"

HERO = "inlet"  # η πρώτη μεγάλη φωτογραφία της αρχικής

# (φωτογραφία, slug οδηγού, πλάτος, μήκος). Ίδια σειρά με τα beaches/villages του content.json.
# Μόλις υπάρξει οδηγός με αυτό το slug, η κάρτα γίνεται αυτόματα link. Συντεταγμένες: OpenStreetMap
BEACHES = [("giola", "giola", 40.58634, 24.67861), ("marble", "marble-beach", 40.75053, 24.74813),
           ("golden", "golden-beach", 40.73061, 24.76097), ("paradise", "paradise-beach", 40.64524, 24.76705),
           ("aliki", "aliki", 40.60509, 24.74109)]
VILLAGES = [("limenas", "limenas", 40.77820, 24.70588), ("panagia", "panagia", 40.73126, 24.72921),
            ("kazaviti", "kazaviti", 40.72436, 24.62462), ("theologos", "theologos", 40.65945, 24.69200),
            ("monastery", "archangel-michael-monastery", 40.59710, 24.70165)]
UTM = "?utm_source=thassos_guide&utm_medium=referral"  # το ζητά το Unsplash
GUIDES = {g["slug"]: g for g in C["guides"]}

# Εικονίδια: Lucide (ISC License)
ICONS = {
    "ship": '<path d="M2 21c.6.5 1.2 1 2.5 1 2.5 0 2.5-2 5-2 1.3 0 1.9.5 2.5 1 .6.5 1.2 1 2.5 1 2.5 0 2.5-2 5-2 1.3 0 1.9.5 2.5 1"/><path d="M19.38 20A11.6 11.6 0 0 0 21 14l-9-4-9 4c0 2.9.94 5.34 2.81 7.76"/><path d="M19 13V7a2 2 0 0 0-2-2H7a2 2 0 0 0-2 2v6"/><path d="M12 10v4"/><path d="M12 2v3"/>',
    "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2"/><path d="M12 20v2"/><path d="m4.93 4.93 1.41 1.41"/><path d="m17.66 17.66 1.41 1.41"/><path d="M2 12h2"/><path d="M20 12h2"/><path d="m6.34 17.66-1.41 1.41"/><path d="m19.07 4.93-1.41 1.41"/>',
    "waves": '<path d="M2 6c.6.5 1.2 1 2.5 1C7 7 7 5 9.5 5c2.6 0 2.4 2 5 2 2.5 0 2.5-2 5-2 1.3 0 1.9.5 2.5 1"/><path d="M2 12c.6.5 1.2 1 2.5 1 2.5 0 2.5-2 5-2 2.6 0 2.4 2 5 2 2.5 0 2.5-2 5-2 1.3 0 1.9.5 2.5 1"/><path d="M2 18c.6.5 1.2 1 2.5 1 2.5 0 2.5-2 5-2 2.6 0 2.4 2 5 2 2.5 0 2.5-2 5-2 1.3 0 1.9.5 2.5 1"/>',
    "gem": '<path d="M6 3h12l4 6-10 13L2 9Z"/><path d="M11 3 8 9l4 13 4-13-3-6"/><path d="M2 9h20"/>',
    "plane": '<path d="M17.8 19.2 16 11l3.5-3.5C21 6 21.5 4 21 3c-1-.5-3 0-4.5 1.5L13 8 4.8 6.2c-.5-.1-.9.1-1.1.5l-.3.5c-.2.5-.1 1 .3 1.3L9 12l-2 3H4l-1 1 3 2 2 3 1-1v-3l3-2 3.5 5.3c.3.4.8.5 1.3.3l.5-.2c.4-.3.6-.7.5-1.2z"/>',
    "check": '<path d="M20 6 9 17l-5-5"/>',
    "expand": '<path d="M15 3h6v6"/><path d="M9 21H3v-6"/><path d="m21 3-7 7"/><path d="m3 21 7-7"/>',
    "x": '<path d="M18 6 6 18"/><path d="m6 6 12 12"/>',
    "left": '<path d="m15 18-6-6 6-6"/>',
    "right": '<path d="m9 18 6-6-6-6"/>',
    "menu": '<path d="M4 12h16"/><path d="M4 6h16"/><path d="M4 18h16"/>',
}
ic = lambda n: f'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true">{ICONS[n]}</svg>'


def img(key, w):
    p = P[key]
    if p.get("src"):
        return f"{p['src']}&w={w}&auto=format&fit=crop&q=80"
    return f"https://commons.wikimedia.org/wiki/Special:FilePath/{quote(p['file'])}?width={w}"


def source(key):
    p = P[key]
    return p["page"] + UTM if p.get("src") else f"https://commons.wikimedia.org/wiki/File:{quote(p['file'])}"


def credit(key):
    """Μικρή αναφορά επάνω ή κάτω από κάθε φωτογραφία: φωτογράφος και άδεια."""
    p = P[key]
    lic = "Unsplash" if p.get("src") else p["license"]
    return f'<a class="cr" href="{e(source(key))}" target="_blank" rel="noopener">© {e(p["author"])}, {e(lic)}</a>'


def full_credit(key, label):
    p = P[key]
    where = "Unsplash" if p.get("src") else "Wikimedia Commons"
    who = f'<a href="{e(p["author_url"])}{UTM}" target="_blank" rel="noopener">{e(p["author"])}</a>' if p.get("author_url") else e(p["author"])
    return (f'<li><a href="{e(source(key))}" target="_blank" rel="noopener">{e(label)}</a>: {who}, '
            f'<a href="{e(p["license_url"])}" target="_blank" rel="noopener">{e(p["license"])}</a>, {where}</li>')


CSS = """
:root{--sea:#0b4f6c;--deep:#062a3a;--emerald:#0f8b6f;--sand:#f6f1e7;--marble:#fbfaf7;--ink:#14212b;--muted:#55636d;--gold:#d9a441;--line:#e5dfd2;
--serif:Georgia,"Times New Roman",serif}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth;scroll-padding-top:84px}
body{font-family:system-ui,-apple-system,"Segoe UI",Roboto,"Noto Sans",Arial,sans-serif;color:var(--ink);background:var(--marble);line-height:1.65}
h1,h2,h3{font-family:var(--serif);line-height:1.15;letter-spacing:-.01em;text-wrap:balance}
a{color:var(--sea)}
img{display:block;width:100%;object-fit:cover;background:#cfe0dd}
ul{list-style:none}
:focus-visible{outline:3px solid var(--gold);outline-offset:3px}
.wrap{max-width:1180px;margin:0 auto;padding:0 24px}
.ic{width:24px;height:24px;fill:none;stroke:currentColor;stroke-width:1.75;stroke-linecap:round;stroke-linejoin:round;flex:none}

header.top{position:fixed;inset:0 0 auto;z-index:1100;color:#fff}
header.top .wrap{display:flex;align-items:center;height:70px;gap:24px}
header.top.solid,header.top.open{background:var(--marble);color:var(--ink);box-shadow:0 1px 0 var(--line)}
.brand{color:inherit;font-family:var(--serif);font-size:1.3rem;font-weight:700;text-decoration:none;display:flex;align-items:center;gap:10px;margin-right:auto;white-space:nowrap}
.brand i{width:30px;height:30px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#5fd3b3,var(--emerald) 60%,var(--deep))}
nav.links{display:flex;gap:22px}
nav.links a{color:inherit;text-decoration:none;font-size:.94rem;white-space:nowrap}
nav.links a:hover{text-decoration:underline;text-underline-offset:5px}
.langsel select{font:inherit;font-size:.9rem;color:inherit;background:transparent;border:1px solid currentColor;border-radius:999px;padding:7px 12px;cursor:pointer}
.langsel option{color:var(--ink);background:#fff}
.burger{display:none;width:44px;height:44px;border:0;background:none;color:inherit;place-items:center;cursor:pointer}
@media(max-width:1040px){
 .burger{display:grid;margin-right:-10px}
 header.top .wrap{gap:10px}
 nav.links{display:none;position:absolute;top:70px;left:0;right:0;background:var(--marble);flex-direction:column;gap:0;padding:4px 24px 18px;box-shadow:0 18px 30px -18px #062a3a66}
 .open nav.links{display:flex}
 nav.links a{padding:13px 0;font-size:1.08rem;border-bottom:1px solid var(--line)}
}

.hero{position:relative;min-height:92vh;min-height:92svh;display:flex;align-items:flex-end;color:#fff;background:var(--deep)}
.hero>img{position:absolute;inset:0;height:100%}
.hero:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,#06293a8c 0,#06293a00 150px),linear-gradient(78deg,#062a3ad9 0%,#062a3a8c 36%,#062a3a00 66%)}
.hero .wrap{position:relative;z-index:1;width:100%;padding-top:120px;padding-bottom:112px}
.hero .where{font-size:1.05rem;color:#d3f0e6}
.hero h1{font-size:clamp(2.7rem,7.4vw,5.6rem);margin:8px 0 18px;max-width:8.6em}
.hero p.sub{font-size:clamp(1.05rem,2vw,1.28rem);max-width:37em}
.hero>.cr{position:absolute;z-index:2;right:16px;bottom:72px;color:#fff;background:#062a3a99;padding:2px 8px;border-radius:6px}
.btn{display:inline-block;margin-top:28px;background:var(--gold);color:#1e1503;font-weight:700;padding:14px 26px;border-radius:12px;text-decoration:none}
.btn:hover{background:#e6b65a}

.facts{position:relative;z-index:2;margin-top:-56px;background:#fff;border-radius:18px;display:grid;grid-template-columns:repeat(4,1fr);box-shadow:0 18px 44px -24px #062a3a80}
.facts li{padding:24px;display:flex;gap:14px;min-width:0}
.facts li+li{border-left:1px solid var(--line)}
.facts .ic{color:var(--emerald);margin-top:2px}
.facts b{display:block;font-family:var(--serif);font-size:1.22rem;line-height:1.25}
.facts span{color:var(--muted);font-size:.92rem}
@media(max-width:860px){.facts{grid-template-columns:1fr 1fr}.facts li{padding:18px 16px;gap:10px}.facts li:nth-child(3){border-left:0}.facts li:nth-child(n+3){border-top:1px solid var(--line)}}

section.s{padding-top:96px}
h2{font-size:clamp(1.9rem,4vw,2.8rem);margin-bottom:30px}
.cr{font-size:.72rem;color:var(--muted);text-decoration:none}
.cr:hover{text-decoration:underline}

.beaches{display:grid;grid-template-columns:repeat(4,1fr);grid-auto-rows:minmax(365px,auto);gap:14px}
.beach{position:relative;border-radius:16px;overflow:hidden;color:#fff;display:flex;flex-direction:column;justify-content:flex-end;padding:90px 20px 20px;isolation:isolate}
.beach:first-child{grid-column:span 2;grid-row:span 2;padding:32px}
.beach>img{position:absolute;inset:0;height:100%;z-index:-2;transition:transform .6s}
.beach:before{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(180deg,#062a3a00 22%,#062a3ad9 72%,#062a3af2)}
.beach:first-child:before{background:linear-gradient(180deg,#062a3a00 50%,#062a3ae6 92%)}
.beach:has(h3 a):hover>img{transform:scale(1.04)}
.beach h3{font-size:1.3rem;margin-bottom:6px}
.beach:first-child h3{font-size:2.3rem}
.beach p{font-size:.94rem;line-height:1.5}
.beach:first-child p{font-size:1.06rem;max-width:30em}
.beach h3 a{color:inherit;text-decoration:none}
.beach h3 a:after{content:"";position:absolute;inset:0}
.beach .more{margin-top:10px;font-weight:700;font-size:.92rem;text-decoration:underline;text-underline-offset:5px;text-decoration-color:var(--gold);text-decoration-thickness:2px}
.beach .cr{position:absolute;z-index:1;top:10px;right:10px;color:#fff;background:#062a3a99;padding:2px 8px;border-radius:6px}
.beach:not(:first-child){background:var(--deep);padding:0 20px 20px}
.beach:not(:first-child):before{content:none}
.beach:not(:first-child)>img{position:static;flex:1 1 180px;height:180px;min-height:0;width:calc(100% + 40px);margin:0 -20px 16px}
@media(max-width:1000px){.beaches{grid-template-columns:1fr 1fr;grid-auto-rows:auto}.beach:first-child{grid-row:auto;min-height:420px}}
@media(max-width:600px){.beaches{grid-template-columns:1fr}.beach:first-child{grid-column:auto;min-height:360px;padding:20px}}

.mapsec{margin-top:96px;background:var(--deep);color:#fff;padding:80px 0}
.mapgrid{display:grid;grid-template-columns:300px 1fr;gap:36px}
#map{height:600px;border-radius:16px;background:#aad3df;color:var(--ink);z-index:0}
.places h3{font-size:1.15rem;margin:0 0 6px;display:flex;align-items:center;gap:10px}
.places h3:before,.pin{content:"";width:14px;height:14px;border-radius:50%;background:var(--c)}
.places>div+div{margin-top:28px}
.places button{font:inherit;color:#e4eef0;background:none;border:0;border-bottom:1px solid #ffffff24;width:100%;text-align:left;padding:10px 0;cursor:pointer}
.places button:hover,.places button[aria-pressed=true]{color:#fff;border-color:var(--gold)}
.pin{display:block;width:24px!important;height:24px!important;border:3px solid #fff;box-shadow:0 2px 8px #0007}
.leaflet-popup-content{margin:0!important;width:230px!important;font:inherit;font-size:.9rem}
.leaflet-popup-content-wrapper{border-radius:12px!important;overflow:hidden;padding:0!important}
.leaflet-popup-content img{height:130px}
.leaflet-popup-content div{padding:12px 14px 14px;line-height:1.45}
.leaflet-popup-content b{display:block;font-family:var(--serif);font-size:1.1rem;margin-bottom:4px}
.leaflet-popup-content .more{display:inline-block;margin-top:8px;font-weight:700}
.leaflet-container a.leaflet-popup-close-button{color:#fff;background:#062a3a99;border-radius:50%;top:6px;right:6px}
@media(max-width:860px){.mapgrid{grid-template-columns:1fr;gap:26px}#map{height:430px;order:-1}.places{display:grid;grid-template-columns:1fr 1fr;column-gap:22px}.places>div+div{margin-top:0}.places>div{min-width:0}.mapsec{padding:60px 0}}

.villages{display:grid;grid-template-columns:repeat(6,1fr);gap:36px 22px}
.villages li{grid-column:span 2;min-width:0}
.villages li:nth-child(-n+2){grid-column:span 3}
.villages img{border-radius:14px;aspect-ratio:3/2;margin-bottom:6px}
.villages li:nth-child(-n+2) img{aspect-ratio:16/9}
.villages h3{font-size:1.35rem;color:var(--sea);margin:8px 0 4px}
.villages p{color:#3c4a54}
@media(max-width:760px){.villages{grid-template-columns:1fr;gap:30px}.villages li,.villages li:nth-child(-n+2){grid-column:auto}}

.routes{display:grid;grid-template-columns:repeat(3,1fr);background:var(--sand);border-radius:18px}
.routes li{padding:30px 28px}
.routes li+li{border-left:1px solid #e3d9c4}
.routes .ic{color:var(--emerald);width:30px;height:30px}
.routes h3{font-size:1.25rem;color:var(--sea);margin:12px 0 8px}
.note{margin-top:16px;font-size:.94rem;color:var(--muted)}
.routes-more{margin-top:14px;font-weight:700}
.routes-more a{color:var(--sea);text-decoration:underline;text-underline-offset:5px;text-decoration-color:var(--gold);text-decoration-thickness:2px}
.around{margin-top:56px;display:grid;grid-template-columns:1fr 1.2fr;gap:44px;align-items:center}
.around h3{font-size:1.7rem;margin-bottom:12px}
.around img{border-radius:16px;aspect-ratio:16/10;margin-bottom:6px}
@media(max-width:860px){.routes,.around{grid-template-columns:1fr}.routes li+li{border-left:0;border-top:1px solid #e3d9c4}.around{gap:24px}}

.guides{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:22px}
.guides a{display:block;color:inherit;text-decoration:none}
.guides img{border-radius:14px;aspect-ratio:16/10}
.guides h3{font-size:1.25rem;color:var(--sea);margin:14px 0 6px}
.guides a:hover h3{text-decoration:underline;text-underline-offset:4px}
.guides p{font-size:.95rem;color:#3c4a54}

.tips{display:grid;grid-template-columns:1fr 1fr;gap:20px 48px}
.tips li{display:flex;gap:14px}
.tips .ic{color:var(--emerald);margin-top:2px}
@media(max-width:760px){.tips{grid-template-columns:1fr}}

footer{margin-top:96px;background:var(--deep);color:#c9d6dd;padding:52px 0;font-size:.9rem}
footer a{color:#fff}
footer .cols{display:grid;grid-template-columns:1fr 1.3fr;gap:44px}
footer .cols>div{min-width:0}
footer h3{color:#fff;font-size:1.1rem;margin-bottom:12px}
footer p+p{margin-top:12px}
footer li{padding:2px 0;overflow-wrap:anywhere}
.langs{display:flex;flex-wrap:wrap;gap:8px 16px}
@media(max-width:760px){footer .cols{grid-template-columns:1fr}section.s{padding-top:72px}.wrap{padding:0 20px}}
h1,h2,h3,.facts b,.facts span{overflow-wrap:break-word;hyphens:manual}
.facts li>div{min-width:0}
.places h3:before{flex:none}
@media(max-width:600px){
 .brand{font-size:1.1rem;line-height:1.1;white-space:normal;min-width:0;gap:8px}.brand i{width:26px;height:26px;flex:none}
 .langsel select{width:104px;padding:7px 8px}.burger{flex:none}
 .hero h1{font-size:clamp(2.2rem,11vw,2.8rem)}
 .hero:after{background:linear-gradient(180deg,#06293a8c 0,#06293a00 130px),linear-gradient(180deg,#062a3a00 20%,#062a3a99 44%,#062a3ac7)}
 .hero>img{object-position:42% 50%}
 h2{font-size:clamp(1.5rem,7.4vw,1.9rem)}
 .places{grid-template-columns:1fr}.places>div+div{margin-top:26px}
 .facts .ic{width:20px;height:20px}.facts b{font-size:1.08rem}
 .beach:first-child{min-height:430px}.beach:first-child:before{background:linear-gradient(180deg,#062a3a00 38%,#062a3ae6 66%,#062a3af2)}
}

.hero{overflow:hidden}
.hero>img{transform-origin:58% 22%;animation:drift 28s ease-out both}
@keyframes drift{to{transform:scale(1.1)}}
.actions{display:flex;flex-wrap:wrap;align-items:center;gap:16px 26px;margin-top:28px}
.actions .btn{margin:0}
.wx{font-size:.92rem;line-height:1.4;visibility:hidden}
.wx.on{visibility:visible}
.wx b{display:block;font-size:1.12rem}
.wx a{color:inherit}

.zoom{position:absolute;z-index:1;top:8px;left:8px;width:40px;height:40px;border:0;border-radius:50%;background:#062a3a99;color:#fff;display:grid;place-items:center;cursor:zoom-in}
.zoom:hover{background:var(--deep)}
.zoom .ic{width:18px;height:18px}
.ph{display:block;width:100%;border:0;padding:0;background:none;cursor:zoom-in;border-radius:14px}
html:has(.gal[open]){overflow:hidden}
.gal{border:0;width:100vw;height:100dvh;max-width:none;max-height:none;background:#041c27;color:#fff}
.track{display:flex;height:100%;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none}
.track::-webkit-scrollbar{display:none}
.track figure{flex:0 0 100%;scroll-snap-align:center;scroll-snap-stop:always;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;padding:64px 16px 24px}
.track img{width:auto;height:auto;max-width:100%;max-height:calc(100dvh - 150px);min-height:0;object-fit:contain;background:none;border-radius:6px}
.track figcaption{text-align:center}
.track figcaption b{display:block;font-family:var(--serif);font-size:1.25rem}
.track .cr{color:#c9d6dd}
.gal>button{position:absolute;z-index:1;width:48px;height:48px;border:0;border-radius:50%;background:#ffffff24;color:#fff;display:grid;place-items:center;cursor:pointer}
.gal>button:hover{background:#ffffff40}
.gal .close{top:12px;right:12px}.gal .prev{left:16px;top:calc(50% - 24px)}.gal .next{right:16px;top:calc(50% - 24px)}
@media(pointer:coarse){.gal .prev,.gal .next{display:none}}

.guide header.top{background:var(--marble);color:var(--ink);box-shadow:0 1px 0 var(--line)}
.ghead{padding-top:94px}
.ghead h1{font-size:clamp(2.1rem,5vw,3.7rem);max-width:18ch}
.ghead .lead{font-size:1.18rem;color:#2b3a44;max-width:44em;margin-top:18px}
.ghead img{border-radius:18px;height:min(58vh,580px);view-transition-name:photo;margin-bottom:6px}
.ghead h1{margin-top:26px}
.article{max-width:720px;margin:0 auto;padding:30px 24px 0}
.article h2{font-size:1.7rem;color:var(--sea);margin:38px 0 10px}
.article p{font-size:1.06rem;color:#2b3a44}
.tipbox{margin-top:44px;background:var(--sand);border-radius:18px;padding:28px}
.tipbox h2{margin:0 0 14px;font-size:1.4rem}
.tipbox li{display:flex;gap:12px;padding:6px 0}
.tipbox .ic{color:var(--emerald);margin-top:2px}
.article .srcs{margin-top:30px;font-size:.9rem;color:var(--muted)}
.article .btn{margin-top:30px}
@media(max-width:600px){.ghead{padding-top:84px}.ghead img{height:290px}}
::view-transition-group(photo){animation-duration:.5s;animation-timing-function:cubic-bezier(.2,.7,.2,1)}
::view-transition-old(photo),::view-transition-new(photo){height:100%;object-fit:cover}
@media(prefers-reduced-motion:no-preference){@view-transition{navigation:auto}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}*{transition:none!important;animation:none!important}}
"""

JS = """
const top_=document.querySelector('header.top'),burger=document.querySelector('.burger');
const solid=()=>top_.classList.toggle('solid',scrollY>60);solid();addEventListener('scroll',solid,{passive:true});
const menu=o=>{top_.classList.toggle('open',o);burger.setAttribute('aria-expanded',o)};
burger.onclick=()=>menu(!top_.classList.contains('open'));
document.querySelectorAll('nav.links a').forEach(a=>a.onclick=()=>menu(false));
addEventListener('keydown',ev=>{if(ev.key==='Escape')menu(false)});
// Η φωτογραφία της κάρτας που πατήθηκε «γίνεται» η φωτογραφία του οδηγού
document.querySelectorAll('.beach h3 a,.guides a').forEach(a=>a.addEventListener('click',()=>{
  document.querySelectorAll('main img').forEach(i=>i.style.viewTransitionName='');
  a.closest('.beach,.guides a').querySelector('img').style.viewTransitionName='photo';
}));
const gal=document.querySelector('.gal');
if(gal){
  const track=gal.querySelector('.track'),go=d=>track.scrollBy({left:d*track.clientWidth,behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'});
  document.querySelectorAll('[data-i]').forEach(b=>b.onclick=()=>{gal.showModal();track.scrollLeft=b.dataset.i*track.clientWidth});
  gal.querySelector('.close').onclick=()=>gal.close();
  gal.querySelector('.prev').onclick=()=>go(-1);gal.querySelector('.next').onclick=()=>go(1);
  gal.onkeydown=ev=>{const d={ArrowLeft:-1,ArrowRight:1}[ev.key];if(d){ev.preventDefault();go(d)}};
  track.onclick=ev=>{if(ev.target.tagName==='FIGURE')gal.close()};
}
const wx=document.querySelector('.wx');
if(wx)fetch('https://api.met.no/weatherapi/locationforecast/2.0/compact?lat=40.78&lon=24.71').then(r=>r.ok?r.json():Promise.reject()).then(j=>{
  const now=j.properties.timeseries.filter(x=>new Date(x.time)<=Date.now()).pop()||j.properties.timeseries[0],d=now.data.instant.details;
  const [n,e,s,w]=wx.dataset.dir,dir=[n,n+e,e,s+e,s,s+w,w,n+w][Math.round(d.wind_from_direction/45)%8];
  const bft=Math.round(Math.cbrt((d.wind_speed/.836)**2));
  wx.querySelector('b').textContent=`${Math.round(d.air_temperature)}°C, ${wx.dataset.wind} ${dir} ${bft} Bft`;
  wx.classList.add('on');
}).catch(()=>{});
addEventListener('load',()=>{
  if(!window.L)return;
  const still=matchMedia('(prefers-reduced-motion:reduce)').matches;
  // Στο κινητό ο χάρτης μετακινείται με δύο δάχτυλα, ώστε να μη μπλοκάρει το scroll της σελίδας
  const map=L.map('map',{scrollWheelZoom:false,dragging:!matchMedia('(pointer:coarse)').matches});
  L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png',{maxZoom:17,attribution:'&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>'}).addTo(map);
  const btns=[...document.querySelectorAll('.places button')];
  const marks=PLACES.map((p,i)=>L.marker([p.lat,p.lon],{title:p.name,alt:p.name,icon:L.divIcon({className:'',iconSize:[24,24],popupAnchor:[0,-10],html:`<span class="pin" style="--c:${p.color}"></span>`})})
    .addTo(map).bindPopup(p.html,{maxWidth:230,minWidth:230})
    .on('popupopen',()=>btns[i].setAttribute('aria-pressed',true)).on('popupclose',()=>btns[i].setAttribute('aria-pressed',false)));
  const all=L.featureGroup(marks).getBounds();
  map.fitBounds(all,{padding:[36,36]});
  btns.forEach((b,i)=>b.onclick=()=>{
    if(innerWidth<=860)document.getElementById('map').scrollIntoView({block:'center',behavior:still?'auto':'smooth'});
    map.setView(marks[i].getLatLng(),12,{animate:!still});marks[i].openPopup();
  });
});
"""


def head(lang, title, desc, slug, photo, ld, leaflet=False):
    to = lambda l: SITE + (gurl(l, slug) if slug else path(l))
    alts = "".join(f'<link rel="alternate" hreflang="{hl(l)}" href="{to(l)}">' for l in LANGS) + f'<link rel="alternate" hreflang="x-default" href="{to("en")}">'
    ld = json.dumps({"@context": "https://schema.org", **ld}, ensure_ascii=False).replace("</", "<\\/")
    lf = ('<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" '
          'integrity="sha256-p4NxAoJBhIIN+hmNHrzRCf9tD/miZyoHS5obTRR9BMY=" crossorigin="">') if leaflet else ""
    return f"""<!DOCTYPE html>
<html lang="{hl(lang)}">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="google-site-verification" content="bIGBCT5ZKMfr6wYTzHqtlYJxI6Z6y_axiCzH9b8dbJc">
<link rel="canonical" href="{to(lang)}">
{alts}
<meta property="og:type" content="website"><meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}"><meta property="og:image" content="{e(img(photo, 1280))}">
<meta property="og:url" content="{to(lang)}"><meta property="og:locale" content="{hl(lang)}">
<meta property="og:site_name" content="{e(C['i18n'][lang]['brand'])}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}"><meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{e(img(photo, 1280))}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Ccircle cx='32' cy='32' r='30' fill='%230f8b6f'/%3E%3Cpath d='M10 40c8-6 14-6 22 0s14 6 22 0' stroke='%23fff' stroke-width='5' fill='none' stroke-linecap='round'/%3E%3C/svg%3E">
{lf}<style>{CSS}</style>
<script type="application/ld+json">{ld}</script>
</head>
"""


def bar(lang, slug):
    """Επάνω μπάρα. slug: ο οδηγός που βλέπουμε, ή κενό στην αρχική."""
    t = C["i18n"][lang]
    nav, home = t["nav"], path(lang) if slug else ""
    to = lambda l: gurl(l, slug) if slug else path(l)
    opts = "".join(f'<option value="{to(l)}"{" selected" if l == lang else ""}>{e(C["i18n"][l]["name"])}</option>' for l in LANGS)
    links = "".join(f'<a href="{home}#{i}">{e(x)}</a>' for i, x in (("beaches", nav["beaches"]), ("villages", nav["villages"]),
                    ("getting", nav["getting"]), ("guides", t["guides_h"]), ("tips", nav["tips"])))
    return f"""<body{' class="guide"' if slug else ''}>
<header class="top"><div class="wrap">
  <a class="brand" href="{path(lang)}"><i></i>{e(t['brand'])}</a>
  <nav class="links" id="nav">{links}</nav>
  <label class="langsel"><select aria-label="{e(t['lang_label'])}" onchange="location.href=this.value">{opts}</select></label>
  <button class="burger" type="button" aria-label="{e(t['menu'])}" aria-expanded="false" aria-controls="nav">{ic('menu')}</button>
</div></header>
"""


def guide_page(lang, g):
    t, gt = C["i18n"][lang], g["i18n"][lang]
    k = g["photo"]
    secs = "".join(f"<h2>{e(h)}</h2><p>{e(p)}</p>" for h, p in gt["sections"])
    tips = "".join(f"<li>{ic('check')}<span>{e(x)}</span></li>" for x in gt["tips"])
    srcs = ", ".join(f'<a href="{e(x["url"])}" target="_blank" rel="noopener">{e(x["name"])}</a>' for x in g["sources"])
    ld = {"@type": "Article", "headline": gt["h1"], "description": gt["description"], "inLanguage": hl(lang),
          "dateModified": g["updated"], "image": img(k, 1280), "mainEntityOfPage": SITE + gurl(lang, g["slug"])}
    return head(lang, gt["title"], gt["description"], g["slug"], k, ld) + bar(lang, g["slug"]) + f"""<main>
<div class="wrap ghead"><img src="{img(k, 1280)}" alt="{e(gt['h1'])}" fetchpriority="high">{credit(k)}<h1>{e(gt['h1'])}</h1><p class="lead">{e(gt['intro'])}</p></div>
<article class="article">{secs}
  <div class="tipbox"><h2>{e(t['tips_box'])}</h2><ul>{tips}</ul></div>
  <p class="srcs">{e(t['sources'])}: {srcs}<br>{e(t['updated'])}: {g['updated']}</p>
  <a class="btn" href="{path(lang)}">{e(t['back'])}</a>
</article></main>
<footer><div class="wrap cols"><div><h3>{e(t['brand'])}</h3><p>{e(t['disclaimer'])}</p>
<p class="langs">{''.join(f'<a href="{gurl(l, g["slug"])}">{e(C["i18n"][l]["name"])}</a>' for l in LANGS)}</p></div>
<div><h3>{e(t['photo_credits'])}</h3><ul>{full_credit(k, gt['h1'])}</ul></div></div></footer>
<script>{JS}</script>
</body></html>
"""


def page(lang):
    t = C["i18n"][lang]
    nav, wx = t["nav"], t["weather"]

    def link(slug, text):
        return f'<a href="{gurl(lang, slug)}">{text}</a>' if slug in GUIDES else text

    beaches = "".join(
        f'<article class="beach"><img src="{img(k, 1280 if i == 0 else 960)}" alt="{e(h)}" loading="lazy">{credit(k)}'
        f'<button class="zoom" type="button" data-i="{i}" aria-label="{e(h)}">{ic("expand")}</button>'
        f'<h3>{link(slug, e(h))}</h3><p>{e(p)}</p>'
        + (f'<span class="more" aria-hidden="true">{e(t["read"])}</span>' if slug in GUIDES else "") + "</article>"
        for i, ((k, slug, _, _), (h, p)) in enumerate(zip(BEACHES, t["beaches"])))
    villages = "".join(
        f'<li><button class="ph" type="button" data-i="{i}"><img src="{img(k, 960)}" alt="{e(h)}" loading="lazy"></button>{credit(k)}<h3>{link(slug, e(h))}</h3><p>{e(p)}</p></li>'
        for i, ((k, slug, _, _), (h, p)) in enumerate(zip(VILLAGES, t["villages"]), len(BEACHES)))

    places = []
    for color, src, texts in (("#0f8b6f", BEACHES, t["beaches"]), ("#d9a441", VILLAGES, t["villages"])):
        for (k, slug, lat, lon), (h, p) in zip(src, texts):
            more = f'<br><a class="more" href="{gurl(lang, slug)}">{e(t["read"])}</a>' if slug in GUIDES else ""
            places.append({"name": h, "lat": lat, "lon": lon, "color": color,
                           "html": f'<img src="{img(k, 500)}" alt=""><div><b>{e(h)}</b>{e(p)}{more}<br>{credit(k)}</div>'})
    plist = lambda texts: "<ul>" + "".join(f'<li><button type="button" aria-pressed="false">{e(h)}</button></li>' for h, _ in texts) + "</ul>"

    facts = "".join(f"<li>{ic(i)}<div><b>{e(b)}</b><span>{e(s)}</span></div></li>"
                    for i, (_, b, s) in zip(("ship", "sun", "waves", "gem"), t["facts"]))
    routes = "".join(f"<li>{ic(i)}<h3>{e(h)}</h3><p>{e(p)}</p></li>" for i, (h, p) in zip(("ship", "ship", "plane"), t["getting"]))
    ferries_more = (f'<p class="routes-more"><a href="{gurl(lang, "ferries")}">{e(t["ferries_more"])} →</a></p>'
                    if "ferries" in GUIDES else "")
    guides = "".join(
        f'<a href="{gurl(lang, s)}"><img src="{img(g["photo"], 960)}" alt="" loading="lazy">'
        f'<h3>{e(g["i18n"][lang]["h1"])}</h3><p>{e(g["i18n"][lang]["description"])}</p></a>' for s, g in GUIDES.items())
    tips = "".join(f"<li>{ic('check')}<span>{e(x)}</span></li>" for x in t["tips"])
    names = {k: h for src, tx in ((BEACHES, t["beaches"]), (VILLAGES, t["villages"])) for (k, *_), (h, _) in zip(src, tx)}
    names = {HERO: t["brand"], "village": t["around_h"], **names}
    credits = "".join(full_credit(k, n) for k, n in names.items())
    figs = "".join(f'<figure><img src="{img(k, 1280)}" alt="{e(h)}" loading="lazy"><figcaption><b>{e(h)}</b>{credit(k)}</figcaption></figure>'
                   for src, tx in ((BEACHES, t["beaches"]), (VILLAGES, t["villages"])) for (k, *_), (h, _) in zip(src, tx))
    c, pv, nx = (e(t["gallery"][x]) for x in ("close", "prev", "next"))
    gallery = (f'<dialog class="gal"><button class="close" type="button" aria-label="{c}">{ic("x")}</button>'
               f'<button class="prev" type="button" aria-label="{pv}">{ic("left")}</button><button class="next" type="button" aria-label="{nx}">{ic("right")}</button>'
               f'<div class="track">{figs}</div></dialog>')
    data = json.dumps(places, ensure_ascii=False).replace("</", "<\\/")

    ld = {"@type": "TouristDestination", "name": "Thassos", "url": SITE + path(lang), "description": t["description"],
          "image": img(HERO, 1280), "inLanguage": hl(lang), "geo": {"@type": "GeoCoordinates", "latitude": 40.68, "longitude": 24.65}}
    return head(lang, t["title"], t["description"], "", HERO, ld, leaflet=True) + bar(lang, "") + f"""<main>
<div class="hero"><img src="{img(HERO, 2400)}" alt="" fetchpriority="high">{credit(HERO)}<div class="wrap">
  <p class="where">{e(t['hero_kicker'])}</p>
  <h1>{e(t['hero_title'])}</h1>
  <p class="sub">{e(t['hero_sub'])}</p>
  <div class="actions"><a class="btn" href="#getting">{e(t['cta'])}</a>
  <p class="wx" data-wind="{e(wx['wind'])}" data-dir="{e(wx['compass'])}"><b>&nbsp;</b>{e(wx['now'])}, <a href="https://www.met.no/en" target="_blank" rel="noopener">MET Norway</a></p></div>
</div></div>
<div class="wrap"><ul class="facts">{facts}</ul></div>

<section class="s" id="beaches"><div class="wrap"><h2>{e(t['beaches_h'])}</h2><div class="beaches">{beaches}</div></div></section>

<section class="mapsec" id="mapsec"><div class="wrap"><h2>{e(t['map_h'])}</h2><div class="mapgrid">
  <div class="places"><div><h3 style="--c:#0f8b6f">{e(nav['beaches'])}</h3>{plist(t['beaches'])}</div><div><h3 style="--c:#d9a441">{e(t['villages_h'])}</h3>{plist(t['villages'])}</div></div>
  <div id="map"></div>
</div></div></section>

<section class="s" id="villages"><div class="wrap"><h2>{e(t['villages_h'])}</h2><ul class="villages">{villages}</ul></div></section>

<section class="s" id="getting"><div class="wrap"><h2>{e(t['getting_h'])}</h2><ul class="routes">{routes}</ul><p class="note">{e(t['getting_note'])}</p>{ferries_more}
  <div class="around"><div><h3>{e(t['around_h'])}</h3><p>{e(t['around'])}</p></div><div><img src="{img('village', 1200)}" alt="" loading="lazy">{credit('village')}</div></div>
</div></section>

<section class="s" id="guides"><div class="wrap"><h2>{e(t['guides_h'])}</h2><div class="guides">{guides}</div></div></section>

<section class="s" id="tips"><div class="wrap"><h2>{e(t['tips_h'])}</h2><ul class="tips">{tips}</ul></div></section>
</main>
{gallery}
<footer><div class="wrap cols">
  <div><h3>{e(t['brand'])}</h3><p>{e(t['disclaimer'])}</p><p>{e(t['updated_label'])}: {C['updated']}</p>
  <p class="langs">{''.join(f'<a href="{path(l)}">{e(C["i18n"][l]["name"])}</a>' for l in LANGS)}</p></div>
  <div><h3>{e(t['photo_credits'])}</h3><ul>{credits}</ul></div>
</div></footer>
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js" integrity="sha256-20nQCchB9co0qIjJZRGuk2/Z9VM+kNiyxNV1lvTlZBo=" crossorigin="" defer></script>
<script>const PLACES={data};{JS}</script>
</body></html>
"""


def write(rel, text):
    f = os.path.join(ROOT, *rel.strip("/").split("/"))
    os.makedirs(os.path.dirname(f), exist_ok=True)
    with open(f, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


def main():
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']

    def entry(to, date):
        alts = "".join(f'<xhtml:link rel="alternate" hreflang="{hl(l)}" href="{SITE}{to(l)}"/>' for l in LANGS)
        sm.extend(f"<url><loc>{SITE}{to(l)}</loc><lastmod>{date}</lastmod>{alts}</url>" for l in LANGS)

    for l in LANGS:
        write(path(l) + "index.html", page(l))
    entry(path, C["updated"])
    for slug, g in GUIDES.items():
        for l in LANGS:
            write(gurl(l, slug) + "index.html", guide_page(l, g))
        entry(lambda l: gurl(l, slug), g["updated"])
    write("sitemap.xml", "\n".join(sm + ["</urlset>\n"]))
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    print("OK:", ", ".join(LANGS))


if __name__ == "__main__":
    main()
