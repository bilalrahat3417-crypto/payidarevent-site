# -*- coding: utf-8 -*-
"""Payidar Events sitesini üretir.  Kullanım:  python3 kaynak/build.py  [--onizleme HEDEF_KLASOR]
Hizmet metinleri kaynak/icerik.py, ortak parçalar kaynak/parcalar.py içindedir."""
import os, re, sys, shutil, datetime
sys.path.insert(0, os.path.dirname(__file__))
from html import escape as E
from icerik import H, SLUGS, KATEGORILER, REHBER, LIMONLUK
from parcalar import *

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUGUN = datetime.date.today().isoformat()
SAYFALAR = []  # (yol, oncelik) sitemap için

def resim(slug):
    for uz in ("webp", "jpg"):
        p = f"/assets/img/hizmet/{slug}.{uz}"
        if os.path.exists(KOK + p):
            return p
    return None

def sayfa(yol, title, desc, govde, aktif="", schema=None, noindex=False, oncelik="0.6", og=None):
    url = SITE + yol
    sch = "".join(jsonld({"@context": "https://schema.org", **s}) for s in (schema or []))
    robots = "noindex, follow" if noindex else "index, follow, max-image-preview:large"
    html = f"""<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="{robots}">
<meta property="og:type" content="website"><meta property="og:locale" content="tr_TR"><meta property="og:site_name" content="Payidar Events">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}{og or '/assets/img/og-events.jpg'}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#000000">
<meta name="geo.region" content="TR-63"><meta name="geo.placename" content="Şanlıurfa">
<link rel="icon" type="image/svg+xml" href="/assets/img/favicon.svg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@200;300;400;500;600;700;800;900&display=swap" rel="stylesheet">
<script src="/assets/js/tema.js?v={BUGUN}"></script>
<link rel="stylesheet" href="/assets/css/events.css?v={BUGUN}">
<link rel="stylesheet" href="/assets/css/payidar.css?v={BUGUN}">
{sch}
</head>
<body>
{SPRITE}
{gpj_header(aktif)}
<main id="icerik">
{govde}
</main>
{gpj_footer()}
{dock()}
<script src="/assets/js/config.js?v={BUGUN}"></script>
<script src="/assets/js/site.js?v={BUGUN}" defer></script>
<script src="/assets/js/logo.js?v={BUGUN}" defer></script>
</body>
</html>
"""
    hedef = KOK + yol + ("index.html" if yol.endswith("/") else "")
    os.makedirs(os.path.dirname(hedef), exist_ok=True)
    with open(hedef, "w", encoding="utf-8") as f:
        f.write(html)
    if not noindex:
        SAYFALAR.append((yol, oncelik))

def crumbs(*parcalar):
    h = ['<a href="/events/">Payidar Events</a>']
    for ad, href in parcalar:
        h.append(f'<a href="{href}">{E(ad)}</a>' if href else f'<span>{E(ad)}</span>')
    return '<nav class="crumbs" aria-label="Konum">' + " › ".join(h) + "</nav>"

def bc_schema(*parcalar):
    items = [{"@type": "ListItem", "position": 1, "name": "Payidar Events", "item": SITE + "/events/"}]
    for k, (ad, yol) in enumerate(parcalar, 2):
        items.append({"@type": "ListItem", "position": k, "name": ad, "item": SITE + yol})
    return {"@type": "BreadcrumbList", "itemListElement": items}

def phero(h1, lead, ctas="", ust="", balon=True):
    return (f'<section class="phero">{drape()}{balonlar(False) if balon else ""}<div class="wrap">{ust}<h1>{E(h1)}</h1>'
            f'<p class="lead">{lead}</p><div class="ctas">{ctas}</div></div></section>')

def ctas_std(form_hash="#teklif", msg="Merhaba Payidar Events, teklif almak istiyorum."):
    return (f'<a class="btn big" href="{form_hash}">{ic("form",16)} Teklif al</a>'
            f'<a class="btn big ghost" href="{wa(msg)}">{ic("wa",16)} WhatsApp</a>'
            f'<a class="btn big ghost" href="tel:{TEL}">{ic("tel",16)} {TELG}</a>')

def tile(h):
    r = resim(h["slug"])
    gorsel = f'<img src="{r}" alt="{E(h["h1"])}" loading="lazy" width="600" height="576">' if r else tile_art(h["ikon"])
    return f'<a class="qtile" href="/events/hizmetler/{h["slug"]}/">{gorsel}<span class="ql">{ic(h["ikon"],16)}{E(h["ad"])}</span></a>'

def kartlar(sluglar):
    return '<div class="cards">' + "".join(
        f'<a class="card" href="/events/hizmetler/{s}/"><h3>{E(SLUGS[s]["h1"])}</h3><p>{E(SLUGS[s]["giris"][0][:150].rsplit(" ",1)[0])}…</p><span class="go">İncele ›</span></a>'
        for s in sluglar) + '</div>'

ADIMLAR = [("Tanışma","Telefon, WhatsApp ya da formla tarih, kişi sayısı ve beklentinizi dinliyoruz."),
           ("Konsept ve teklif","Tema, renk, yerleşim ve hizmet kalemlerini netleştirip yazılı teklif hazırlıyoruz."),
           ("Hazırlık ve kurulum","Üretim, tedarik ve kurulum, etkinlik saatinden önce tamamlanıyor."),
           ("Sizin gününüz","Akışı ekibimiz yönetiyor; bitişte toplama ve teslim de bizde.")]
def adimlar(liste=ADIMLAR, cls=""):
    return f'<ol class="steps {cls}">' + "".join(f'<li><h3>{E(a)}</h3><p>{E(b)}</p></li>' for a, b in liste) + '</ol>'

def faq(liste):
    return '<div class="faq">' + "".join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in liste) + '</div>'

def faq_schema(liste):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in liste]}

def cta_band(baslik="Tarihiniz belli mi? Hemen konuşalım.", alt="Formu doldurun ya da WhatsApp'tan yazın; size özel konsept ve teklifle dönelim."):
    return (f'<section class="osec"><div class="promo">{balon_yukselis()}<div style="position:relative;z-index:2"><p class="tag">PAYİDAR EVENTS · 2018\'DEN BERİ</p><h2>{E(baslik)}</h2>'
            f'<p>{E(alt)}</p><div class="ctas" style="display:flex;gap:10px;flex-wrap:wrap">{ctas_std("/events/teklif/")}</div></div>'
            f'<div class="contact" style="position:relative;z-index:2;margin:0"><a href="tel:{TEL}"><small>Telefon</small><span>{TELG}</span></a>'
            f'<a href="{wa()}"><small>WhatsApp</small><span>{TELG}</span></a><a href="{HARITA}"><small>Adres</small><span>Karaköprü / Şanlıurfa</span></a>'
            f'<div><small>Çalışma saatleri</small><span>Her gün 10:00 – 22:00</span></div></div></div></section>')

GENEL_SSS = [
 ("Payidar Events hangi organizasyonları yapıyor?","Doğum günü, temalı çocuk partileri, 1 yaş, baby shower, cinsiyet partisi, diş buğdayı, sünnet, kız isteme, söz, nişan, kına, düğün, evlilik teklifi, bride to be, açılış, lansman, bayi toplantısı, seminer, gala ve okul etkinlikleri düzenliyoruz."),
 ("Ne zamandan beri hizmet veriyorsunuz?","Payidar 2018'de Şanlıurfa'da kuruldu ve o günden bu yana organizasyon hizmeti veriyor."),
 ("Hangi ilçelerde hizmet veriyorsunuz?","Merkezde Karaköprü, Haliliye ve Eyyübiye başta olmak üzere Şanlıurfa'nın tüm ilçelerinde kurulum yapıyoruz; il dışı talepler için ayrıca görüşüyoruz."),
 ("Fiyatlar nasıl belirleniyor?","Kişi sayısı, mekân, dekor yoğunluğu ve ek hizmetlere göre. Formu doldurduğunuzda kapsamınıza özel yazılı teklif hazırlıyoruz."),
 ("Kendi mekânınız var mı?","Evet. Karaköprü Doğukent'teki Payidar Limonluk'ta doğum günü ve bride partileri gibi davetler düzenleyebiliyoruz."),
 ("Kurumlarla faturalı çalışıyor musunuz?","Evet, kurumsal işlerde sözleşme ve fatura ile, tek muhatap üzerinden çalışıyoruz."),
]

# ======================= ANA SAYFA =======================
def ana_sayfa():
    """GPJ tarzı Payidar Events ana sayfası: kaynak/events-ana.html şablonundan üretilir."""
    s = open(os.path.join(os.path.dirname(__file__), "events-ana.html"), encoding="utf-8").read()
    # görseller
    s = s.replace('src="img/', 'src="/events/img/').replace("'img/", "'/events/img/").replace('url(img/', 'url(/events/img/').replace('"img/${', '"/events/img/${')
    # menü ve bağlantılar gerçek sayfalara
    for a, b_ in [('href="#calismalar"', 'href="/events/referanslar/"'), ('href="#hizmetler" data-i="nav2"', 'href="/events/hizmetler/" data-i="nav2"'),
                  ('href="#kurumsal" data-i="nav3"', 'href="/events/kurumsal/" data-i="nav3"'), ('href="#hakkimizda"', 'href="/events/hakkimizda/"'),
                  ('href="#iletisim" data-i="nav6"', 'href="/events/iletisim/" data-i="nav6"'), ('href="#limonluk">Payidar Limonluk', 'href="/limonluk/">Payidar Limonluk'),
                  ('href="#kurumsal" data-i="fk3"', 'href="/events/hizmetler/kurumsal-etkinlik-ve-lansman/" data-i="fk3"'),
                  ('href="#hizmetler" data-i="t1"', 'href="/events/hizmetler/dogum-gunu-organizasyonu/" data-i="t1"'),
                  ('href="#hizmetler" data-i="t2"', 'href="/events/hizmetler/nisan-organizasyonu/" data-i="t2"'),
                  ('href="#hizmetler" data-i="t3"', 'href="/events/hizmetler/kina-organizasyonu/" data-i="t3"'),
                  ('href="#teklif" data-i="f3b"', 'href="/events/kurumsal/#teklif" data-i="f3b"'),
                  ('href="#teklif" data-i="f1b"', 'href="/events/hizmetler/dogum-gunu-organizasyonu/#teklif" data-i="f1b"'),
                  ('href="#teklif" data-i="f2b"', 'href="/events/teklif/" data-i="f2b"'),
                  ('href="#hizmetler" data-i="kesfet"', 'href="/events/hizmetler/" data-i="kesfet"')]:
        s = s.replace(a, b_)
    hiz = {"dogum-gunu": "dogum-gunu-organizasyonu", "nisan": "nisan-organizasyonu", "kina": "kina-organizasyonu", "cocuk-dogum-gunu": "cocuk-dogum-gunu",
           "soz": "kiz-isteme-ve-soz", "bir-yas": "bir-yas-dogum-gunu", "surpriz": "surpriz-parti"}
    def tile(m):
        blok = m.group(0); g = re.search(r'/events/img/([a-z-]+)\.webp', blok)
        return blok.replace('href="#hizmetler"', f'href="/events/hizmetler/{hiz.get(g.group(1), "") }/"'.replace("//", "/") if g else 'href="/events/hizmetler/"', 1)
    s = re.sub(r'<a class="duo rv" href="#hizmetler">.*?</a>', tile, s, flags=re.S)
    s = s.replace("{img:'/events/img/", "{img:'/events/img/")
    for k, v in hiz.items():
        s = s.replace(f"{{img:'/events/img/{k}.webp'", f"{{img:'/events/img/{k}.webp',lnk:'/events/hizmetler/{v}/'")
    s = s.replace("items:DEMO.map(d=>({...d,link:'#hizmetler'}))", "items:DEMO.map(d=>({...d,link:d.lnk||'/events/hizmetler/'}))")
    s = s.replace('href="/limonluk/" data-i="lmb3"', 'href="/limonluk/" data-i="lmb3"')
    # renk: yayında sabit (tema.js SITE_RENK), önizlemede seçici
    s = s.replace("setPal(store.get('pe_pal')||'nane');", "setPal(document.documentElement.classList.contains('onizleme')?(store.get('pe_pal')||window.SITE_RENK||'nane'):(window.SITE_RENK||'nane'));")
    s = s.replace("</style>\n<div class=\"pal\"", "html:not(.onizleme) .pal{display:none}\n</style>\n<div class=\"pal\"", 1)
    # SEO başlığı
    url = SITE + "/events/"
    sch = "".join(jsonld({"@context": "https://schema.org", **x}) for x in [
        {"@graph": [ORG, {"@type": "WebSite", "@id": SITE + "/#site", "name": "Payidar Events", "url": url, "inLanguage": "tr"}]}, faq_schema(GENEL_SSS)])
    bas = (f'<link rel="canonical" href="{url}">\n<meta name="robots" content="index, follow, max-image-preview:large">\n'
           f'<meta property="og:type" content="website"><meta property="og:locale" content="tr_TR"><meta property="og:site_name" content="Payidar Events">\n'
           f'<meta property="og:title" content="Payidar Events · Şanlıurfa Organizasyon Firması"><meta property="og:description" content="Doğum günü, söz, nişan, kına, düğün, açılış ve kurumsal etkinlikler. Kuruluş 2018.">\n'
           f'<meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}/events/img/dogum-gunu.webp"><meta name="twitter:card" content="summary_large_image">\n'
           f'<meta name="theme-color" content="#000000"><meta name="geo.region" content="TR-63"><meta name="geo.placename" content="Şanlıurfa">\n'
           f'<script src="/assets/js/tema.js?v={BUGUN}"></script>\n{sch}\n')
    s = re.sub(r'<link rel="icon"[^>]*>', '<link rel="icon" type="image/svg+xml" href="/assets/img/favicon.svg">', s, count=1)
    s = re.sub(r'<meta name="claude:search"[^>]*>\n?', '', s)
    s = s.replace('</head>', bas + '</head>', 1)
    # takip, form ve çerez altyapısı
    s = s.replace('</body>', dock().split('<nav class="mbar"')[0].replace('<form class="dock"', '<form class="dock" hidden') + '<div class="cookie" id="cookie"' + dock().split('<div class="cookie" id="cookie"')[1] +
                  f'\n<link rel="stylesheet" href="/assets/css/cerez.css?v={BUGUN}">\n<script src="/assets/js/config.js?v={BUGUN}"></script>\n<script src="/assets/js/site.js?v={BUGUN}" defer></script>\n</body>', 1)
    hedef = KOK + "/events/index.html"
    os.makedirs(os.path.dirname(hedef), exist_ok=True)
    open(hedef, "w", encoding="utf-8").write(s)
    SAYFALAR.append(("/events/", "1.0"))

def hizmet_sayfasi(h):
    yol = f'/events/hizmetler/{h["slug"]}/'
    limon = f'<div class="panel" style="margin-top:22px"><p class="eyebrow">Payidar Limonluk</p><p style="color:#d3ccbb">{E(LIMONLUK)}</p><p style="margin-top:12px"><a class="more" href="/events/payidar-limonluk/">Mekânı inceleyin ›</a></p></div>' if h["limonluk"] else ""
    r = resim(h["slug"])
    gorsel = f'<img src="{r}" alt="{E(h["h1"])}" style="width:100%;border-radius:20px;aspect-ratio:16/10;object-fit:cover;margin-bottom:24px" loading="lazy">' if r else ""
    diger = [x for x in H if x["kat"] != h["kat"]][:8]
    govde = f"""
{phero(h["h1"], E(h["giris"][0]), ctas_std("#teklif", f"Merhaba Payidar Events, {h['ad'].lower()} organizasyonu için teklif almak istiyorum."), crumbs(("Organizasyonlar","/events/hizmetler/"),(h["ad"],None)))}
<section class="osec"><div class="two">
 <article class="prose">{gorsel}
  <p>{E(h["giris"][1])}</p>
  <h2>{E(h["ad"])} organizasyonunda neler var?</h2>
  <ul class="ticks">{"".join(f"<li>{E(k)}</li>" for k in h["kapsam"])}</ul>
  <h2>Planlarken dikkat edin</h2>
  <ul class="ticks">{"".join(f"<li>{E(k)}</li>" for k in h["ipuclari"])}</ul>
  {limon}
  <h2>Şanlıurfa'nın her ilçesinde</h2>
  <p>Karaköprü, Haliliye ve Eyyübiye başta olmak üzere Siverek, Viranşehir, Birecik, Suruç, Akçakale, Ceylanpınar, Harran, Hilvan, Bozova ve Halfeti'de {E(h["ad"].lower())} organizasyonu için kurulum yapıyoruz. Fiyat; kişi sayısı, mekân ve seçtiğiniz hizmetlere göre belirlenir, formu doldurduğunuzda yazılı teklif hazırlıyoruz.</p>
 </article>
 <div id="teklif" style="position:sticky;top:80px">{form_html(h["form"], h["slug"])}</div>
</div></section>
<section class="osec"><h2 class="oh">Nasıl çalışıyoruz?</h2>{adimlar()}</section>
<section class="osec"><h2 class="oh">{E(h["ad"])} hakkında sık sorulanlar</h2>{faq(h["sss"])}</section>
{silk()}
<section class="osec"><div class="ohead"><h2 class="oh">Bunlar da ilginizi çekebilir</h2><a class="more" href="/events/hizmetler/">Tümü ›</a></div>{kartlar(h["ilgili"])}</section>
<section class="osec"><div class="chiprow">{"".join(f'<a class="chip" href="/events/hizmetler/{x["slug"]}/">{E(x["h1"])}</a>' for x in diger)}</div></section>
{cta_band(f"{h['ad']} için tarihinizi ayırtalım", "Kısa formu doldurun, kapsamınıza özel teklif ve konsept önerisiyle dönelim.")}
"""
    sch = [{"@type": "Service", "name": h["h1"], "serviceType": h["ad"] + " organizasyonu", "description": h["desc"],
            "provider": {"@id": SITE + "/events/#isletme"}, "areaServed": {"@type": "City", "name": "Şanlıurfa"}, "url": SITE + yol},
           faq_schema(h["sss"]), bc_schema(("Organizasyonlar", "/events/hizmetler/"), (h["ad"], yol)), ORG]
    sayfa(yol, h["title"], h["desc"], govde, h["slug"], sch, oncelik="0.9")

def hizmetler_hub():
    bolumler = "".join(f'<section class="osec"><h2 class="oh">{E(t)}</h2><div class="qgrid">{"".join(tile(h) for h in H if h["kat"]==k)}</div></section>' for k, t in KATEGORILER.items())
    govde = phero("Şanlıurfa'da tüm organizasyon türleri", f"{len(H)} farklı organizasyon türü için ayrı sayfa, ayrı form. İhtiyacınızı seçin, ayrıntıları inceleyin, teklif alın.", ctas_std("/events/teklif/"), crumbs(("Organizasyonlar", None))) + bolumler + cta_band()
    sayfa("/events/hizmetler/", "Şanlıurfa Organizasyon Hizmetleri | Payidar Events",
          "Doğum günü, nişan, kına, düğün, bride, baby shower, sünnet, açılış, lansman, seminer, gala: Payidar Events'in Şanlıurfa'daki tüm organizasyon hizmetleri.",
          govde, "hizmetler", [bc_schema(("Organizasyonlar", "/events/hizmetler/")), ORG], oncelik="0.9")

# ======================= KURUMSAL =======================
def kurumsal():
    ksl = [h for h in H if h["kat"] == "kurumsal"]
    prensip = [("Sözleşme ve fatura","Kurumsal fatura, kamu kurumları için e-fatura ve gerekli evrakla çalışırız."),
               ("Tek muhatap","Proje boyunca size tek bir proje sorumlusu bakar; tüm tedarikçiler bizim üzerimizden yönetilir."),
               ("Operasyon planı","Saat saat akış, yerleşim çizimi, teknik liste ve sorumlular yazılı olarak paylaşılır."),
               ("Keşif ve prova","Mekân keşfi ve etkinlik öncesi teknik prova standarttır."),
               ("Kurumsal kimlik","Logo, renk ve kurumsal dilinize uygun baskı, dekor ve sahne tasarımı."),
               ("Etkinlik sonrası rapor","Fotoğraf, video ve katılım özetini etkinlik sonrası teslim ederiz.")]
    k_adim = [("Brief","Talep formunu doldurun ya da brief dosyanızı gönderin."),("Keşif ve teklif","Mekân keşfi, yerleşim ve kalem kalem teklif."),
              ("Operasyon planı","Akış, teknik liste, ekip ve tedarikçi takvimi."),("Uygulama ve rapor","Etkinlik günü yönetim, sonrasında görsel ve rapor teslimi.")]
    k_sss = [("Kamu kurumlarıyla çalışıyor musunuz?","Evet; belediye, il müdürlükleri, üniversite ve okullar için teklif, fatura ve gerekli evrakla çalışıyoruz."),
             ("Teklif ne kadar sürede hazırlanıyor?","Brief netse kısa sürede ilk teklif ve operasyon taslağını paylaşıyoruz; mekân keşfi gereken işlerde keşif sonrası kesin teklif veriyoruz."),
             ("Şehir dışından gelen katılımcılar için konaklama ayarlıyor musunuz?","Evet, otel ve transfer koordinasyonunu teklife ekleyebiliyoruz."),
             ("Kurumsal tanıtım dosyanızı alabilir miyiz?","Talep formunda ilgili kutuyu işaretleyin, tanıtım dosyamızı e-postanıza gönderelim.")]
    govde = f"""
{phero("Kurumlar için organizasyon", "Lansmandan bayi toplantısına, seminerden galaya, açılıştan okul etkinliklerine: Şanlıurfa'da kurumlara tek muhatap, faturalı ve planlı organizasyon hizmeti.",
  f'<a class="btn big" href="#teklif">{ic("form",16)} Kurumsal talep formu</a><a class="btn big ghost" href="{wa("Merhaba Payidar Events, kurumumuz için etkinlik organizasyonu hakkında görüşmek istiyoruz.")}">{ic("wa",16)} WhatsApp</a><a class="btn big ghost" href="tel:{TEL}">{ic("tel",16)} Ara</a>',
  crumbs(("Kurumsal", None)))}
<section class="osec"><h2 class="oh">Kurumsal hizmetlerimiz</h2><div class="qgrid">{"".join(tile(h) for h in ksl)}{tile(SLUGS["catering-ve-ikram"])}{tile(SLUGS["workshop-ve-atolye"])}</div></section>
<section class="osec"><p class="eyebrow">Çalışma prensiplerimiz</p><h2 style="margin-bottom:22px">Kurumların beklediği disiplinle</h2>
 <div class="cards">{"".join(f'<div class="card"><h3>{E(a)}</h3><p>{E(b)}</p></div>' for a,b in prensip)}</div></section>
<section class="osec"><h2 class="oh">Kurumsal süreç</h2>{adimlar(k_adim)}</section>
{silk()}
<section class="osec" id="teklif"><div class="two">
 <div class="prose"><p class="eyebrow">Kurumsal talep</p><h2>Brief'inizi paylaşın</h2>
  <p>Etkinliğin amacını, tarihini, katılımcı sayısını ve ihtiyaç duyduğunuz hizmetleri işaretleyin. Brief dosyanız varsa bağlantısını ekleyin. Talebiniz proje sorumlumuza iletilir.</p>
  <ul class="ticks"><li>Ürün lansmanı, bayi ve satış toplantıları</li><li>Seminer, konferans, panel ve eğitimler</li><li>Gala, yılsonu, ödül töreni, kurumsal iftar</li><li>Açılış, kuruluş yıl dönümü, imza töreni</li><li>Mezuniyet, okul şenlikleri, festival ve kamu etkinlikleri</li><li>Personel etkinlikleri ve takım çalışmaları</li></ul>
  <div class="panel" style="margin-top:22px"><p style="color:#d3ccbb">Hızlı görüşmek isterseniz: <a href="tel:{TEL}">{TELG}</a> · <a href="{wa()}">WhatsApp</a></p></div>
 </div>
 <div>{form_html("kurumsal","kurumsal-sayfa")}</div></div></section>
<section class="osec"><h2 class="oh">Kurumların sık sorduğu sorular</h2>{faq(k_sss)}</section>
<section class="osec"><div class="cards">
 <a class="card" href="/events/is-ortakligi/"><h3>Tedarikçi misiniz?</h3><p>Mekân, ses-ışık, catering, baskı ya da çekim hizmeti veriyorsanız iş ortaklığı başvurusu yapın.</p><span class="go">Başvur ›</span></a>
 <a class="card" href="/events/rehber/kurumsal-etkinlik-kontrol-listesi/"><h3>Kurumsal etkinlik kontrol listesi</h3><p>Brief'ten ölçüme kadar 12 kontrol noktası.</p><span class="go">Oku ›</span></a>
 <a class="card" href="/events/hizmetler/acilis-organizasyonu/"><h3>Açılış organizasyonu</h3><p>Mağaza, şube, klinik ve restoran açılışları.</p><span class="go">İncele ›</span></a></div></section>
"""
    sayfa("/events/kurumsal/", "Şanlıurfa Kurumsal Organizasyon ve Etkinlik Firması | Payidar Events",
          "Şanlıurfa'da kurumsal etkinlik organizasyonu: lansman, bayi toplantısı, seminer, gala, açılış, okul ve kamu etkinlikleri. Faturalı hizmet, tek muhatap. Talep formu.",
          govde, "kurumsal", [faq_schema(k_sss), bc_schema(("Kurumsal", "/events/kurumsal/")), ORG], oncelik="0.95")

# ======================= TEKLİF MERKEZİ =======================
def teklif():
    sekmeler = [("genel","Genel teklif"),("dogum-gunu","Doğum günü"),("dugun-oncesi","Söz · nişan · kına · düğün"),("bride","Bride to be"),
                ("aile","Baby shower · sünnet · diş buğdayı"),("ozel","Evlilik teklifi · atölye"),("acilis","Açılış"),("kurumsal","Kurumsal"),
                ("mekan","Payidar Limonluk rezervasyon"),("geri-arama","Sizi arayalım")]
    tabs = "".join(f'<a class="chip" href="#{k}" data-tab="{k}">{E(t)}</a>' for k, t in sekmeler)
    formlar = "".join(f'<section class="fsec" id="{k}" style="scroll-margin-top:90px;margin-bottom:18px">{form_html(k, "teklif-"+k)}</section>' for k, _ in sekmeler)
    govde = f"""
{phero("Teklif alın", "Organizasyonunuza uygun formu seçin. Her form, o kutlama için ihtiyaç duyduğumuz bilgileri soruyor; böylece ilk dönüşümüz doğrudan teklif olur.", f'<a class="btn big ghost" href="{wa("Merhaba Payidar Events, teklif almak istiyorum.")}">{ic("wa",16)} WhatsApp\'tan yazın</a><a class="btn big ghost" href="tel:{TEL}">{ic("tel",16)} {TELG}</a>', crumbs(("Teklif al", None)), balon=False)}
<section class="osec"><div class="ftabs" role="tablist" aria-label="Form türleri">{tabs}</div>
<div class="two" style="grid-template-columns:minmax(0,1.4fr) minmax(0,.6fr)"><div data-tabs>{formlar}</div>
<aside class="panel" style="position:sticky;top:80px"><p class="eyebrow">Neler olacak?</p><ol class="steps" style="grid-template-columns:1fr">{"".join(f'<li><h3>{E(a)}</h3><p>{E(b)}</p></li>' for a,b in ADIMLAR[:3])}</ol>
<div class="contact"><a href="tel:{TEL}"><small>Telefon</small><span>{TELG}</span></a><div><small>Saatler</small><span>Her gün 10:00–22:00</span></div></div></aside></div></section>
"""
    sayfa("/events/teklif/", "Organizasyon Teklif Formu | Payidar Events Şanlıurfa",
          "Doğum günü, nişan, kına, düğün, bride, açılış ve kurumsal organizasyon için teklif formu. Payidar Events Şanlıurfa'dan hızlı ve yazılı teklif alın.",
          govde, "teklif", [bc_schema(("Teklif al", "/events/teklif/")), ORG], oncelik="0.9")

# ======================= MEKÂN =======================
def limonluk():
    govde = f"""
{phero("Payidar Limonluk'ta doğum günü ve bride partisi", "Karaköprü Doğukent'teki mekânımızda doğum günleri, bride to be partileri ve küçük davetler. İç ve dış alan, kurulum ve ikram tek elden.", f'<a class="btn big" href="#teklif">{ic("form",16)} Tarih sor</a><a class="btn big ghost" href="{IG_L}">{ic("ig",16)} @payidarlimonluk</a><a class="btn big ghost" href="{HARITA}">{ic("pin",16)} Yol tarifi</a>', crumbs(("Payidar Limonluk", None)))}
<section class="osec"><div class="two">
 <div class="prose"><h2>Davetiniz için hazır bir mekân</h2>
  <p>Payidar Limonluk, Payidar Events'in kendi mekânı. Doğum günleri ve bride partileri başta olmak üzere baby shower, atölye ve küçük toplantılar için kullanılabiliyor. Dekoru ekibimiz kuruyor; dilerseniz ikram, pasta, animatör ve fotoğrafçı da ekliyoruz.</p>
  <ul class="ticks"><li>Çocuk ve yetişkin doğum günleri</li><li>Bride to be ve bekarlığa veda partileri</li><li>Baby shower ve küçük aile davetleri</li><li>Workshop ve atölye buluşmaları</li><li>Küçük toplantı ve sunumlar</li></ul>
  <h2>Konum ve ulaşım</h2>
  <div class="contact"><a href="{HARITA}"><small>Adres</small><span>{E(ADRES)}</span></a><a href="tel:{TEL}"><small>Telefon</small><span>{TELG}</span></a><div><small>Saatler</small><span>Her gün 10:00 – 22:00</span></div></div>
 </div>
 <div id="teklif">{form_html("mekan","limonluk-sayfa")}</div></div></section>
<section class="osec"><div class="ohead"><h2 class="oh">Limonluk'ta yapılan organizasyonlar</h2></div><div class="qgrid">{"".join(tile(SLUGS[s]) for s in ["dogum-gunu-organizasyonu","cocuk-dogum-gunu","bir-yas-dogum-gunu","surpriz-parti","bride-to-be","workshop-ve-atolye"])}</div></section>
{cta_band("Limonluk için tarih soralım", "Takvimimiz hafta sonları hızlı doluyor; formu doldurun, uygun saatleri hemen bildirelim.")}
"""
    sayfa("/events/payidar-limonluk/", "Payidar Limonluk | Karaköprü Doğum Günü ve Bride Partisi Mekânı",
          "Şanlıurfa Karaköprü'de doğum günü ve bride to be partisi mekânı: Payidar Limonluk. İç ve dış alan, dekor, ikram ve kurulum Payidar Events'ten.",
          govde, "limonluk", [bc_schema(("Payidar Limonluk", "/events/payidar-limonluk/")), ORG], oncelik="0.8")

# ======================= KURUMSAL BİLGİ SAYFALARI =======================
def hakkimizda():
    govde = f"""
{phero("Şanlıurfa'nın özel günlerinde, kuruluş 2018", "2018'de kurulan Payidar Events, Şanlıurfa'da aile kutlamalarından kurumsal etkinliklere kadar organizasyon hizmeti veren bir ekip.", ctas_std("/events/teklif/"), crumbs(("Hakkımızda", None)))}
<section class="osec"><div class="two">
 <div class="prose">
  <p>Payidar, 2018 yılında Şanlıurfa'da kuruldu. İlk günden beri aynı fikirle çalışıyoruz: bir organizasyonun güzelliği ayrıntıdadır, ayrıntı da ancak önceden yazıya dökülürse kusursuz olur.</p>
  <p>Bugün doğum günü, nişan, kına, düğün, bride, baby shower ve sünnet gibi aile kutlamalarının yanında; açılış, lansman, seminer, gala ve okul etkinlikleri gibi kurumsal organizasyonlar da yapıyoruz. Karaköprü'deki Payidar Limonluk, doğum günü ve bride partileri için kendi mekânımız.</p>
  <h2>Nasıl çalışırız?</h2>
  <ul class="ticks"><li>Her organizasyon için yazılı konsept, akış ve teklif</li><li>Tek muhatap: tüm tedarikçiler bizim üzerimizden</li><li>Kurulum, etkinlik yönetimi ve toplama aynı ekipte</li><li>Kurumlara sözleşme ve faturalı hizmet</li><li>Fotoğraf, video ve drone için Mozaik Film iş ortaklığı</li></ul>
  <h2>Bizi takip edin</h2>
  <p>Kurduğumuz davetleri her hafta Instagram'da paylaşıyoruz: <a href="{IG}">@payidarevent</a> ve <a href="{IG_L}">@payidarlimonluk</a>.</p>
 </div>
 <div class="panel"><p class="eyebrow">Kısaca</p><div class="facts" style="margin-top:6px;grid-template-columns:repeat(2,minmax(0,1fr))">
  <div><b>2018</b><span>kuruluş</span></div><div><b>11,4 B</b><span>Instagram takipçisi</span></div><div><b>{len(H)}</b><span>organizasyon türü</span></div><div><b>1</b><span>kendi mekânımız</span></div></div>
  <div class="contact"><a href="tel:{TEL}"><small>Telefon</small><span>{TELG}</span></a><a href="{HARITA}"><small>Adres</small><span>Karaköprü / Şanlıurfa</span></a></div></div>
</div></section>
{cta_band()}
"""
    sayfa("/events/hakkimizda/", "Hakkımızda | Payidar Events · Şanlıurfa, Kuruluş 2018",
          "2018'de kurulan Payidar Events, Şanlıurfa'da doğum günü, nişan, kına, düğün, açılış ve kurumsal organizasyon hizmeti veriyor. Ekibimizi ve çalışma şeklimizi tanıyın.",
          govde, "hakkimizda", [bc_schema(("Hakkımızda", "/events/hakkimizda/")), ORG], oncelik="0.6")

def iletisim():
    govde = f"""
{phero("İletişim", "Telefon, WhatsApp ya da formla bize ulaşın. Her gün 10:00 – 22:00 arası dönüş yapıyoruz.", "", crumbs(("İletişim", None)), balon=False)}
<section class="osec"><div class="two">
 <div><div class="contact" style="margin-top:0">
  <a href="tel:{TEL}"><small>Telefon</small><span>{TELG}</span></a>
  <a href="{wa("Merhaba Payidar Events, bilgi almak istiyorum.")}"><small>WhatsApp</small><span>{TELG}</span></a>
  <a href="{HARITA}"><small>Adres</small><span>{E(ADRES)}</span></a>
  <div><small>Çalışma saatleri</small><span>Her gün 10:00 – 22:00</span></div>
  <a href="{IG}"><small>Instagram</small><span>@payidarevent</span></a>
  <a href="{IG_L}"><small>Mekân</small><span>@payidarlimonluk</span></a></div>
  <div class="cards" style="margin-top:24px"><a class="card" href="/events/teklif/"><h3>Teklif formu</h3><p>Organizasyonunuza özel formla yazılı teklif alın.</p><span class="go">Forma git ›</span></a>
  <a class="card" href="/events/kurumsal/#teklif"><h3>Kurumsal talep</h3><p>Brief'inizi gönderin, operasyon taslağıyla dönelim.</p><span class="go">Forma git ›</span></a></div></div>
 <div>{form_html("geri-arama","iletisim")}</div></div></section>
"""
    sayfa("/events/iletisim/", "İletişim | Payidar Events Şanlıurfa · " + TELG,
          f"Payidar Events iletişim: {TELG}, WhatsApp, Karaköprü/Şanlıurfa adres ve yol tarifi. Her gün 10:00–22:00. Sizi arayalım formu.",
          govde, "iletisim", [bc_schema(("İletişim", "/events/iletisim/")), ORG], oncelik="0.8")

def sss():
    tum = GENEL_SSS + [q for h in H for q in h["sss"][:1]]
    govde = phero("Sık sorulan sorular", "Organizasyon, fiyatlandırma, mekân ve kurumsal çalışma hakkında en çok sorulanlar.", ctas_std("/events/teklif/"), crumbs(("SSS", None)), balon=False) + \
        f'<section class="osec">{faq(tum)}</section>' + cta_band()
    sayfa("/events/sss/", "Organizasyon Hakkında Sık Sorulan Sorular | Payidar Events",
          "Şanlıurfa'da doğum günü, nişan, kına, düğün, açılış ve kurumsal organizasyon hakkında sık sorulan sorular ve cevapları.",
          govde, "", [faq_schema(tum), bc_schema(("SSS", "/events/sss/"))], oncelik="0.6")

def form_sayfasi(yol, fid, h1, lead, title, desc, noindex=False, aktif=""):
    govde = phero(h1, lead, "", crumbs((h1, None)), balon=False) + f'<section class="osec"><div style="max-width:820px">{form_html(fid, fid)}</div></section>'
    sayfa(yol, title, desc, govde, aktif, [bc_schema((h1, yol))], noindex=noindex, oncelik="0.4")

def rehber():
    kart = "".join(f'<a class="card" href="/events/rehber/{r["slug"]}/"><h3>{E(r["baslik"])}</h3><p>{E(r["ozet"])}</p><span class="go">Oku ›</span></a>' for r in REHBER)
    sayfa("/events/rehber/", "Organizasyon Rehberi | Payidar Events",
          "Doğum günü, kına, açılış ve kurumsal etkinlik planlarken işinize yarayacak rehberler ve kontrol listeleri.",
          phero("Organizasyon rehberi", "Planlarken işinize yarayacak kontrol listeleri.", "", crumbs(("Rehber", None)), balon=False) + f'<section class="osec"><div class="cards">{kart}</div></section>' + cta_band(),
          "", [bc_schema(("Rehber", "/events/rehber/"))], oncelik="0.6")
    for r in REHBER:
        yol = f'/events/rehber/{r["slug"]}/'
        icerik = "".join(f'<h2>{E(t)}</h2><p>{E(p)}</p>' for t, p in r["bolumler"])
        govde = f"""{phero(r["baslik"], E(r["ozet"]), ctas_std("/events/teklif/"), crumbs(("Rehber","/events/rehber/"),(r["baslik"][:40]+"…",None)), balon=False)}
<section class="osec"><div class="two"><article class="prose">{icerik}<p style="margin-top:22px">Bu adımları sizin yerinize üstlenmemizi isterseniz <a href="/events/teklif/">teklif formunu</a> doldurun.</p></article>
<aside><div class="panel"><p class="eyebrow">İlgili organizasyonlar</p>{kartlar(r["ilgili"])}</div></aside></div></section>{cta_band()}"""
        sayfa(yol, r["title"], r["desc"], govde, "", [{"@type": "Article", "headline": r["baslik"], "description": r["desc"], "inLanguage": "tr",
              "datePublished": "2026-12-11", "author": {"@id": SITE + "/events/#isletme"}, "publisher": {"@id": SITE + "/events/#isletme"}, "mainEntityOfPage": SITE + yol},
              bc_schema(("Rehber", "/events/rehber/"), (r["baslik"], yol)), ORG], oncelik="0.6")

# ======================= REFERANS + PANEL =======================
def referanslar():
    filtre = '<button class="chip" type="button" data-kat="" aria-pressed="true">Tümü</button>' + "".join(
        f'<button class="chip" type="button" data-kat="{k}" aria-pressed="false">{E(t)}</button>' for k, t in KATEGORILER.items())
    govde = f"""
{phero("Referanslar", "Ekibimizin kurduğu davetler: doğum günleri, nişanlar, kınalar, açılışlar ve kurumsal etkinlikler. Her paylaşım, işi yapan ekip arkadaşımız tarafından eklenir.", f'<a class="btn big ghost" href="{IG}">{ic("ig",16)} Instagram\'da tümü</a>', crumbs(("Referanslar", None)), balon=False)}
<section class="osec"><div class="chiprow" style="margin-bottom:18px" data-ref-filter>{filtre}</div>
<div class="refgrid" data-ref-list><div class="empty">Referanslar yükleniyor…</div></div></section>
{cta_band("Sıradaki referansımız sizin davetiniz olsun")}
"""
    sayfa("/events/referanslar/", "Referanslar | Payidar Events Şanlıurfa Organizasyon Çalışmaları",
          "Payidar Events'in Şanlıurfa'da kurduğu doğum günü, nişan, kına, bride, açılış ve kurumsal organizasyonlardan fotoğraflar ve hikâyeler.",
          govde, "referanslar", [bc_schema(("Referanslar", "/events/referanslar/")), ORG], oncelik="0.8")
    govde2 = f"""<section class="phero">{drape()}<div class="wrap">{crumbs(("Referanslar","/events/referanslar/"),("Çalışma",None))}<h1 data-ref-title>Referans</h1><p class="lead" data-ref-meta></p></div></section>
<section class="osec"><article class="prose" data-ref-detail style="max-width:900px"><div class="empty">Yükleniyor…</div></article></section>{cta_band()}"""
    sayfa("/events/referanslar/calisma/", "Referans | Payidar Events", "Payidar Events organizasyon çalışması.", govde2, "referanslar", noindex=True)

def giris():
    govde = f"""<section class="phero"><div class="wrap"><h1>Ekip girişi</h1><p class="lead">Referans paylaşımları ve talepler için Payidar Events ekip paneli.</p></div></section>
<section class="osec"><div id="panel" data-panel><div class="empty">Panel yükleniyor…</div></div></section>"""
    sayfa("/events/giris/", "Ekip girişi | Payidar Events", "Payidar Events ekip paneli.", govde, "", noindex=True)

# ======================= YASAL =======================
def yasal():
    kvkk = f"""<p>Bu aydınlatma metni, 6698 sayılı Kişisel Verilerin Korunması Kanunu (KVKK) kapsamında, payidarevent.com.tr üzerindeki formlar aracılığıyla paylaştığınız kişisel verilerin işlenmesine ilişkindir.</p>
<h2>Veri sorumlusu</h2><p>Payidar Events (Payidar Organizasyon) · {E(ADRES)} · {TELG}</p>
<h2>İşlenen veriler</h2><p>Ad soyad, telefon, e-posta, firma ve unvan bilgisi; etkinlik tarihi, kişi sayısı, mekân ve tercih bilgileri; formda paylaştığınız notlar; teknik olarak sayfa adresi ve kampanya kaynağı (utm) bilgisi.</p>
<h2>İşleme amaçları</h2><p>Talebinize teklif hazırlamak, sizinle iletişime geçmek, organizasyonu planlamak ve yürütmek, sözleşme ve fatura süreçlerini tamamlamak, hizmet kalitesini ölçmek.</p>
<h2>Hukuki sebep</h2><p>KVKK m.5/2-c (sözleşmenin kurulması ve ifası), m.5/2-f (meşru menfaat) ve açık rızanızın gerektiği hallerde m.5/1 (açık rıza).</p>
<h2>Aktarım</h2><p>Verileriniz, yalnızca hizmetin yerine getirilmesi için gerekli olduğu ölçüde; barındırma ve form altyapısı sağlayıcılarımıza ve organizasyonda görev alan tedarikçilerimize aktarılabilir. Altyapı sağlayıcılarının sunucuları yurt dışında bulunabilir.</p>
<h2>Saklama süresi</h2><p>Teklif aşamasında kalan talepler en fazla 2 yıl, sözleşmeye dönüşen işlere ait kayıtlar yasal saklama süreleri boyunca saklanır.</p>
<h2>Haklarınız</h2><p>KVKK m.11 kapsamındaki haklarınız için {TELG} numarasından ya da adresimize yazılı başvuru ile bize ulaşabilirsiniz.</p>
<p style="color:var(--mute);font-size:13px">Son güncelleme: {BUGUN}. Bu metin bir taslaktır; yayın öncesinde hukuki danışmanınızla gözden geçirmeniz önerilir.</p>"""
    cerez = """<p>payidarevent.com.tr, sitenin çalışması için zorunlu çerezleri ve onay vermeniz halinde ölçüm ve reklam çerezlerini kullanır.</p>
<h2>Zorunlu</h2><p>Çerez tercihinizi ve ekip girişi oturumunu hatırlamak için tarayıcınızda küçük kayıtlar tutulur.</p>
<h2>Analiz ve reklam (onayınızla)</h2><p>Google Analytics 4 ve Google Ads etiketleri; ziyaret istatistiklerini ölçmek, form ve arama dönüşümlerini saymak için kullanılır. Onay vermezseniz bu etiketler çerez yazmaz.</p>
<h2>Tercihinizi değiştirme</h2><p>Tarayıcınızın site verilerini temizleyerek tercihinizi sıfırlayabilirsiniz; sayfa yeniden açıldığında tercih kutusu tekrar görünür.</p>"""
    for yol, h1, txt, t in [("/kvkk/", "KVKK aydınlatma metni", kvkk, "KVKK Aydınlatma Metni | Payidar Events"),
                            ("/cerez-politikasi/", "Çerez politikası", cerez, "Çerez Politikası | Payidar Events")]:
        sayfa(yol, t, h1 + " — Payidar Events.", phero(h1, "", "", "", balon=False) + f'<section class="osec"><article class="prose">{txt}</article></section>', "", oncelik="0.2")

def bulunamadi():
    govde = phero("Aradığınız sayfa burada değil", "Bağlantı değişmiş olabilir. Aşağıdan devam edebilirsiniz.", ctas_std("/events/teklif/")) + \
        f'<section class="osec"><div class="qgrid">{"".join(tile(SLUGS[s]) for s in ["dogum-gunu-organizasyonu","nisan-organizasyonu","kina-organizasyonu","bride-to-be","acilis-organizasyonu","kurumsal-etkinlik-ve-lansman"])}</div></section>'
    sayfa("/404.html", "Sayfa bulunamadı | Payidar Events", "Sayfa bulunamadı.", govde, "", noindex=True)

def sitemap():
    SAYFALAR.insert(0, ("/", "0.7"))
    x = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for yol, p in SAYFALAR:
        x.append(f"<url><loc>{SITE}{yol}</loc><lastmod>{BUGUN}</lastmod><priority>{p}</priority></url>")
    x.append("</urlset>")
    open(KOK + "/sitemap.xml", "w", encoding="utf-8").write("\n".join(x) + "\n")
    open(KOK + "/robots.txt", "w", encoding="utf-8").write(f"User-agent: *\nAllow: /\nDisallow: /events/giris/\nDisallow: /kaynak/\n\nSitemap: {SITE}/sitemap.xml\n")

def onizleme(hedef):
    """Göreli bağlantılarla (index.html) önizleme kopyası üretir."""
    if os.path.exists(hedef): shutil.rmtree(hedef)
    shutil.copytree(KOK, hedef, ignore=shutil.ignore_patterns(".git", "kaynak", "__pycache__"))
    for kok, _, dosyalar in os.walk(hedef):
        for d in dosyalar:
            if not d.endswith(".html"): continue
            p = os.path.join(kok, d)
            derinlik = os.path.relpath(p, hedef).count(os.sep)
            on = "../" * derinlik or "./"
            s = open(p, encoding="utf-8").read()
            def rep(m):
                attr, yol = m.group(1), m.group(2)
                anchor = ""
                if "#" in yol: yol, anchor = yol.split("#", 1); anchor = "#" + anchor
                if yol.endswith("/"): yol += "index.html"
                return f'{attr}="{on}{yol.lstrip("/")}{anchor}"'
            s = re.sub(r'(href|src)="(/[^"/][^"]*|/)"', rep, s)
            s = s.replace('url(../img/led-gold.svg)', 'url(../img/led-gold.svg)')
            open(p, "w", encoding="utf-8").write(s)

if __name__ == "__main__":
    ana_sayfa(); hizmetler_hub()
    for h in H: hizmet_sayfasi(h)
    kurumsal(); teklif(); limonluk(); hakkimizda(); iletisim(); sss(); rehber(); referanslar(); giris()
    form_sayfasi("/events/is-ortakligi/", "is-ortakligi", "İş ortaklığı ve tedarikçi başvurusu", "Mekân, fotoğraf-video, pasta, çiçek, ses-ışık, catering ve baskı alanında birlikte çalışalım.", "Tedarikçi ve İş Ortaklığı Başvurusu | Payidar Events", "Payidar Events ile Şanlıurfa'da organizasyon tedarikçisi ve iş ortağı olarak çalışmak için başvuru formu.")
    form_sayfasi("/events/kariyer/", "kariyer", "Ekibimize katılın", "Kurulum, dekor, hostes, animatör ve organizasyon asistanı olarak Payidar Events ekibinde yer alın.", "Kariyer | Payidar Events Şanlıurfa", "Payidar Events ekibine katılın: kurulum, balon ve dekor, hostes, animatör, servis ve organizasyon asistanı başvuru formu.")
    form_sayfasi("/events/degerlendirme/", "degerlendirme", "Etkinliğinizi değerlendirin", "Görüşünüz bir sonraki daveti daha iyi yapmamızı sağlar.", "Etkinlik Değerlendirme | Payidar Events", "Payidar Events etkinlik değerlendirme formu.", noindex=True)
    SAYFALAR.extend([("/limonluk/", "0.9"), ("/limonluk/menu/", "0.8")])
    yasal(); bulunamadi(); sitemap()
    if "--onizleme" in sys.argv:
        onizleme(sys.argv[sys.argv.index("--onizleme") + 1])
    print(len(SAYFALAR), "dizinlenebilir sayfa")
