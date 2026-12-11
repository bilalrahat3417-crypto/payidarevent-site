# -*- coding: utf-8 -*-
"""Ortak parçalar: ikonlar, balon/kumaş SVG'leri, menü, footer, formlar."""
from html import escape as E
import json

SITE = "https://payidarevent.com.tr"
TEL = "+905455647484"
TELG = "+90 545 564 74 84"
WA = "905455647484"
ADRES = "Doğukent, Mimar Sinan Blv. Elma Koru Altı, 63320 Karaköprü / Şanlıurfa"
HARITA = "https://maps.google.com/maps?cid=17706706511988420570"
IG = "https://www.instagram.com/payidarevent/"
IG_L = "https://www.instagram.com/payidarlimonluk/"

def wa(msg=""):
    from urllib.parse import quote
    return f"https://wa.me/{WA}" + (f"?text={quote(msg)}" if msg else "")

# ---------- ikonlar (24px çizgi) ----------
P = {
 "ev":'<path d="M3 10.5 12 3l9 7.5V21h-6v-6H9v6H3z"/>',
 "balon":'<path d="M12 3a6 6 0 0 0-6 6c0 4 3.5 7 6 8 2.5-1 6-4 6-8a6 6 0 0 0-6-6z"/><path d="M11 17h2l-1 2zM12 19c-1 1 1 2 0 3"/>',
 "pasta":'<path d="M4 21h16v-8H4zM4 16c2 1.4 3.4-1.4 5.3 0s3.4 1.4 5.4 0 3.4-1.4 5.3 0"/><path d="M12 13V8M12 5.5c.9 0 1.4-.8 1.4-1.5S12 2 12 2s-1.4 1.3-1.4 2 .5 1.5 1.4 1.5z"/>',
 "yuzuk":'<circle cx="12" cy="15" r="6"/><path d="M9 4h6l-1.5 3.5h-3z"/>',
 "kina":'<path d="M5 18h14l-2 3H7zM6 18c0-4 3-6 6-6s6 2 6 6"/><path d="M12 12V9M12 7c.8 0 1.2-.6 1.2-1.3S12 3.5 12 3.5s-1.2 1.5-1.2 2.2.4 1.3 1.2 1.3z"/>',
 "tac":'<path d="M3 8l4.5 4L12 5l4.5 7L21 8l-2 11H5z"/>',
 "kalp":'<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/>',
 "bebek":'<circle cx="12" cy="9" r="5"/><path d="M9.5 9h.01M14.5 9h.01M10.5 11.5c.9.7 2.1.7 3 0M5 21c1.5-3 4-4 7-4s5.5 1 7 4"/>',
 "makas":'<circle cx="6" cy="17" r="3"/><circle cx="6" cy="7" r="3"/><path d="M8.5 8.5 20 18M8.5 15.5 20 6"/>',
 "kurumsal":'<path d="M3 21h18M5 21V5l7-3 7 3v16M9 9h1M14 9h1M9 13h1M14 13h1M10 21v-4h4v4"/>',
 "kadeh":'<path d="M6 3h5l-.5 6a2.5 2.5 0 0 1-4 0zM8.5 11v8M6 21h5M13 3h5l-.5 6a2.5 2.5 0 0 1-4 0zM15.5 11v8M13 21h5"/>',
 "mikrofon":'<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3M8 21h8"/>',
 "kep":'<path d="M2 9l10-5 10 5-10 5zM6 11v5c3 2 9 2 12 0v-5M22 9v6"/>',
 "firca":'<path d="M14 4l6 6-8 8H6v-6zM4 20l3-3"/>',
 "yildiz":'<path d="M12 3l2.6 5.6 6.1.7-4.5 4.2 1.2 6-5.4-3-5.4 3 1.2-6L3.3 9.3l6.1-.7z"/>',
 "wa":'<path d="M4 20l1.3-4A8 8 0 1 1 8 19z"/><path d="M9 9.5c.5 2 2.5 4 4.5 4.5l1-1.2 2 .9c-.3 1.3-1.4 2-2.6 1.8C11 15 8.9 13 8.4 10.6 8.2 9.4 9 8.3 10.2 8l.9 2z"/>',
 "tel":'<path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2z"/>',
 "ig":'<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1"/>',
 "form":'<path d="M6 2h9l5 5v15H6z"/><path d="M14 2v6h6M9 13h8M9 17h8M9 9h3"/>',
 "ref":'<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/>',
 "bilgi":'<circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.5h.01"/>',
 "pin":'<path d="M12 21s-7-6.2-7-12a7 7 0 0 1 14 0c0 5.8-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/>',
 "kisi":'<circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/>',
 "ok":'<path d="M5 12h14M13 6l6 6-6 6"/>',
 "gonder":'<path d="M12 19V5M6 11l6-6 6 6"/>',
 "limon":'<ellipse cx="12" cy="13" rx="7" ry="6"/><path d="M12 7c1-2 3-3 5-3-1 2-2.5 3-5 3z"/>',
 "kitap":'<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2zM4 21V5M8 7h7"/>',
 "is":'<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v2M3 13h18"/>',
 "sss":'<circle cx="12" cy="12" r="9"/><path d="M9.5 9a2.5 2.5 0 1 1 3.5 2.3c-.6.3-1 .9-1 1.7M12 17h.01"/>',
}
def ic(n, s=18):
    return (f'<svg class="ic" width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{P[n]}</svg>')

# ---------- SVG tanımları (her sayfada bir kez) ----------
SPRITE = """<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<radialGradient id="gG" cx=".34" cy=".3" r=".75"><stop offset="0" stop-color="#FFE3E8"/><stop offset=".16" stop-color="#E8A3B0"/><stop offset=".45" stop-color="#8F2A3F"/><stop offset=".78" stop-color="#4D1022"/><stop offset="1" stop-color="#1E060C"/></radialGradient>
<radialGradient id="gB" cx=".34" cy=".3" r=".75"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".22" stop-color="#F7EEE4"/><stop offset=".6" stop-color="#E3D2BF"/><stop offset=".85" stop-color="#B59F88"/><stop offset="1" stop-color="#6F5E4E"/></radialGradient>
<radialGradient id="gC" cx=".34" cy=".3" r=".75"><stop offset="0" stop-color="#FFF2F4"/><stop offset=".3" stop-color="#F0C3CB"/><stop offset=".68" stop-color="#C98A96"/><stop offset="1" stop-color="#6A3440"/></radialGradient>
<linearGradient id="gS" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#B5596B"/><stop offset=".4" stop-color="#7A2235"/><stop offset="1" stop-color="#2A0811"/></linearGradient>
<linearGradient id="gSh" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#FFE3E8" stop-opacity=".5"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<linearGradient id="gR" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#4D1822"/><stop offset=".25" stop-color="#E7B9C1"/><stop offset=".5" stop-color="#7A2235"/><stop offset=".75" stop-color="#F3E7DA"/><stop offset="1" stop-color="#4D1822"/></linearGradient>
<symbol id="b" viewBox="0 0 100 160"><path d="M50 4C24 4 8 26 8 50c0 28 22 50 42 56 20-6 42-28 42-56C92 26 76 4 50 4z"/><path d="M45 106h10l-5 7z"/><path d="M50 113c-7 10 7 18 0 28s5 14 0 18" fill="none" stroke="#E3D2BF" stroke-opacity=".7" stroke-width="1.4"/><ellipse cx="34" cy="30" rx="10" ry="15" fill="#fff" opacity=".42" transform="rotate(-24 34 30)"/><ellipse cx="66" cy="78" rx="5" ry="9" fill="#fff" opacity=".12" transform="rotate(-24 66 78)"/></symbol>
</defs></svg>"""

def bl(kind, x, y, w, d=9, dl=0, r=-4, cls=""):
    fill = {"g": "url(#gG)", "k": "url(#gB)", "c": "url(#gC)"}[kind]
    return (f'<svg class="bl {cls}" viewBox="0 0 100 160" style="left:{x};top:{y};--w:{w}px;--d:{d}s;--dl:{dl}s;--r:{r}deg" '
            f'aria-hidden="true"><use href="#b" fill="{fill}"/></svg>')

def balonlar(yogun=True):
    s = [bl("g","3%","18%",86,9,0,-5), bl("k","9%","44%",64,11,1.2,4), bl("c","1%","58%",52,10,2.4,-3,"hide-m"),
         bl("g","88%","14%",74,10,.6,5), bl("k","93%","40%",58,12,1.8,-4,"hide-m"), bl("c","84%","52%",48,9,3,3)]
    if not yogun: s = s[:2] + s[3:5]
    return '<div class="balloons" aria-hidden="true">' + "".join(s) + "</div>"

def balon_yukselis():
    xs = [("g","6%",60,17,0),("k","18%",46,21,4),("c","32%",40,19,9),("g","64%",54,18,2),("k","78%",44,23,7),("c","90%",58,20,12)]
    fm = {"g": "gG", "k": "gB", "c": "gC"}
    return '<div class="balloons rise" aria-hidden="true">' + "".join(
        f'<svg class="bl" viewBox="0 0 100 160" style="left:{x};--w:{w}px;--d:{d}s;--dl:{dl}s" aria-hidden="true"><use href="#b" fill="url(#{fm[k]})"/></svg>'
        for k,x,w,d,dl in xs) + "</div>"

def drape():
    n, W = 5, 1200
    seg = W / n
    g = []
    for i in range(n):
        x0, x1 = i * seg, (i + 1) * seg
        m = (x0 + x1) / 2
        folds = "".join(f'<path d="M{x0+8} 0 Q{m} {64+k*14} {x1-8} 0" fill="none" stroke="#1E060C" stroke-opacity=".45" stroke-width="1.2"/>' for k in range(3))
        g.append(f'<g class="sw" style="--d:{6+i%3}s;--dl:{i*0.7}s"><path d="M{x0} 0 Q{m} 118 {x1} 0 Z" fill="url(#gS)"/>{folds}'
                 f'<path d="M{x0} 0 Q{m} 118 {x1} 0" fill="none" stroke="#F7D3DA" stroke-opacity=".6" stroke-width="1.5"/></g>')
    knots = "".join(f'<circle cx="{i*seg:.0f}" cy="6" r="9" fill="url(#gG)"/><path d="M{i*seg-4:.0f} 12 l-6 34 M{i*seg+4:.0f} 12 l6 34" stroke="#C98A96" stroke-width="3" stroke-linecap="round"/>' for i in range(1, n))
    return (f'<div class="drape" aria-hidden="true"><svg viewBox="0 0 {W} 130" preserveAspectRatio="none">'
            f'<rect width="{W}" height="6" fill="url(#gS)"/>{"".join(g)}{knots}'
            f'<rect class="sheen" x="0" y="0" width="{W}" height="120" fill="url(#gSh)" opacity=".3"/></svg></div>')

def silk():
    import math
    def ribbon(y, a, th, per=600, w=2400):
        top, bot = [], []
        for i in range(0, w + 1, 40):
            t = i / per * 2 * math.pi
            top.append((i, y + a * math.sin(t)))
            bot.append((i, y + th + a * math.sin(t + .9) * .8))
        d = "M" + " L".join(f"{x},{v:.1f}" for x, v in top) + " L" + " L".join(f"{x},{v:.1f}" for x, v in reversed(bot)) + " Z"
        return d
    s1 = f'<svg viewBox="0 0 2400 100" preserveAspectRatio="none"><path d="{ribbon(40,22,14)}" fill="url(#gR)" opacity=".9"/><path d="{ribbon(46,22,3)}" fill="#FFE3E8" opacity=".3"/></svg>'
    s2 = f'<svg viewBox="0 0 2400 100" preserveAspectRatio="none"><path d="{ribbon(52,18,9,800)}" fill="url(#gR)" opacity=".7"/></svg>'
    return f'<div class="silk" aria-hidden="true">{s1}{s2}</div>'

# büyük kutu çizimleri (görsel gelene kadar)
def tile_art(ikon):
    return (f'<div class="art"><svg viewBox="0 0 200 150" aria-hidden="true">'
            f'<use href="#b" x="8" y="10" width="54" height="86" fill="url(#gB)"/>'
            f'<use href="#b" x="140" y="4" width="50" height="80" fill="url(#gC)"/>'
            f'<circle cx="100" cy="72" r="46" fill="url(#gG)"/><circle cx="100" cy="72" r="38" fill="#140a0c" opacity=".86"/>'
            f'<g transform="translate(76 48) scale(2)" fill="none" stroke="#F3E7DA" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round">{P[ikon]}</g>'
            f'</svg></div>')

# ---------- menü ----------
MENU_HIZMET = [("dogum-gunu-organizasyonu","Doğum günü","balon"),("nisan-organizasyonu","Nişan","yuzuk"),
               ("kina-organizasyonu","Kına","kina"),("dugun-organizasyonu","Düğün","kalp"),
               ("bride-to-be","Bride","tac"),("baby-shower","Baby shower","bebek"),
               ("acilis-organizasyonu","Açılış","makas"),("kurumsal-etkinlik-ve-lansman","Lansman","kurumsal")]

def nav_links(aktif):
    def si(href, label, ikon, key, extra=""):
        on = ' on" aria-current="page' if key == aktif else ""
        return f'<a class="si{on}" href="{href}">{ic(ikon)}<span>{label}</span>{extra}</a>'
    h = [si("/events/", "Ana sayfa", "ev", "home")]
    h.append('<p class="sg">Teklif</p>')
    h.append(f'<a class="si feat{" on" if aktif=="teklif" else ""}" href="/events/teklif/"><span class="fi">{ic("form")}</span><span>Teklif al</span><em>2 dk</em></a>')
    h.append(f'<a class="si feat{" on" if aktif=="kurumsal" else ""}" href="/events/kurumsal/"><span class="fi">{ic("kurumsal")}</span><span>Kurumsal talep</span></a>')
    h.append('<p class="sg">Organizasyonlar</p><div class="tools">')
    for slug, ad, ik in MENU_HIZMET:
        on = " on" if aktif == slug else ""
        h.append(f'<a class="tool{on}" href="/events/hizmetler/{slug}/">{ic(ik,16)}<span>{ad}</span></a>')
    h.append('</div>')
    h.append(si("/events/hizmetler/", "Tüm organizasyonlar", "ref", "hizmetler"))
    h.append('<p class="sg">Payidar</p>')
    h.append(si("/events/payidar-limonluk/", "Payidar Limonluk", "limon", "limonluk"))
    h.append(si("/events/referanslar/", "Referanslar", "yildiz", "referanslar"))
    h.append(si("/events/hakkimizda/", "Hakkımızda", "bilgi", "hakkimizda"))
    h.append(si("/events/iletisim/", "İletişim", "pin", "iletisim"))
    h.append('<p class="sg">Bize ulaşın</p>')
    h.append(si(wa("Merhaba Payidar Events, organizasyon hakkında bilgi almak istiyorum."), "WhatsApp", "wa", "_"))
    h.append(si(f"tel:{TEL}", TELG, "tel", "_"))
    h.append(si(IG, "@payidarevent", "ig", "_"))
    return "".join(h)

def side(aktif):
    return (f'<aside class="side" aria-label="Ana menü"><a class="brand" href="/events/"><span class="mark">P</span>'
            f'<span>Payidar Events<small>2018\'den beri</small></span></a><nav>{nav_links(aktif)}</nav>'
            f'<div class="sfoot"><b>Her gün 10:00–22:00</b><br>Karaköprü / Şanlıurfa</div></aside>')

def topbar(aktif):
    return (f'<header class="top"><a class="brand-m" href="/events/"><span class="mark">P</span><span>Payidar Events</span></a>'
            f'<a class="tphone" href="tel:{TEL}">{TELG}</a>'
            f'<a class="ticon" href="{IG}" aria-label="Instagram @payidarevent">{ic("ig")}</a>'
            f'<a class="btn ghost" href="{wa("Merhaba Payidar Events, bilgi almak istiyorum.")}">{ic("wa",16)} WhatsApp</a>'
            f'<a class="btn" href="/events/teklif/">Teklif al <span aria-hidden="true">›</span></a>'
            f'<details class="menu"><summary aria-label="Menü"><i></i><i></i><i></i></summary><div class="mpanel">{nav_links(aktif)}</div></details></header>')

def footer():
    from icerik import H, KATEGORILER
    cols = {k: [h for h in H if h["kat"] == k] for k in KATEGORILER}
    def col(t, items):
        return f'<div><h4>{t}</h4>' + "".join(f'<a href="/events/hizmetler/{h["slug"]}/">{E(h["ad"])}</a>' for h in items) + '</div>'
    return (f'<footer class="foot"><div class="wrap"><div class="fgrid4">'
            f'<div><h4>Payidar Events</h4><p style="color:#cfc8b6;max-width:34ch">2018\'den beri Şanlıurfa\'da doğum günü, nişan, kına, düğün, açılış ve kurumsal organizasyonlar.</p>'
            f'<div class="fcontact" style="margin-top:14px"><a href="tel:{TEL}">{TELG}</a><a href="{wa()}">WhatsApp</a>'
            f'<a href="{HARITA}">Doğukent, Karaköprü / Şanlıurfa</a><a href="{IG}">@payidarevent</a></div></div>'
            f'{col("Aile ve doğum günü", cols["aile"][:6])}{col("Düğün ve özel", cols["dugun"] + cols["ozel"][:2])}'
            f'<div><h4>Kurumsal</h4>' + "".join(f'<a href="/events/hizmetler/{h["slug"]}/">{E(h["ad"])}</a>' for h in cols["kurumsal"]) +
            f'<a href="/events/kurumsal/">Kurumsal talep formu</a><a href="/events/is-ortakligi/">İş ortaklığı</a><a href="/events/kariyer/">Kariyer</a></div></div>'
            f'<div class="fbottom"><span>© 2026 Payidar Events · Payidar Organizasyon · payidarevent.com.tr</span>'
            f'<span><a href="/events/rehber/">Rehber</a> · <a href="/events/sss/">SSS</a> · <a href="/kvkk/">KVKK</a> · <a href="/cerez-politikasi/">Çerezler</a> · <a href="/events/giris/" rel="nofollow">Ekip girişi</a></span></div></div></footer>')

def dock():
    return (f'<form class="dock" data-wa-form><span>{ic("wa")}</span><input name="mesaj" aria-label="Mesajınız" placeholder="Organizasyonunuzu bir cümleyle anlatın…">'
            f'<button type="submit" aria-label="WhatsApp\'ta gönder">{ic("gonder",18)}</button></form>'
            f'<nav class="mbar" aria-label="Hızlı iletişim"><a class="btn ghost" href="tel:{TEL}">{ic("tel",16)} Ara</a>'
            f'<a class="btn ghost" href="{wa("Merhaba Payidar Events, bilgi almak istiyorum.")}">{ic("wa",16)} WhatsApp</a>'
            f'<a class="btn" href="/events/teklif/">Teklif al</a></nav>'
            f'<div class="cookie" id="cookie" role="dialog" aria-label="Çerez tercihi"><p>Sitemizi geliştirmek ve reklamlarımızı ölçmek için çerez kullanıyoruz. Ayrıntılar: <a href="/cerez-politikasi/">çerez politikası</a>.</p>'
            f'<div class="row"><button class="btn" type="button" data-cookie="1">Kabul et</button><button class="btn ghost" type="button" data-cookie="0">Yalnızca gerekli</button></div></div>')

# ---------- formlar ----------
ILCELER = ["Karaköprü","Haliliye","Eyyübiye","Siverek","Viranşehir","Birecik","Suruç","Akçakale","Ceylanpınar","Harran","Hilvan","Bozova","Halfeti","Şanlıurfa dışı"]
BUTCE = ["Belirtmek istemiyorum","10.000 ₺'ye kadar","10.000 – 25.000 ₺","25.000 – 50.000 ₺","50.000 – 100.000 ₺","100.000 ₺ üzeri"]
BUTCE_K = ["Belirtmek istemiyorum","50.000 ₺'ye kadar","50.000 – 150.000 ₺","150.000 – 300.000 ₺","300.000 – 600.000 ₺","600.000 ₺ üzeri"]
MEKAN = ["Mekânım var","Mekân önerin","Payidar Limonluk","Evde / bahçede"]

def F(ad, etiket, tip="text", req=False, full=False, opts=None, hint="", ph="", auto=""):
    return dict(ad=ad, etiket=etiket, tip=tip, req=req, full=full, opts=opts or [], hint=hint, ph=ph, auto=auto)

ILETISIM = [F("ad","Adınız soyadınız",req=True,auto="name"), F("telefon","Telefon",tip="tel",req=True,auto="tel",ph="05xx xxx xx xx"),
            F("eposta","E-posta",tip="email",auto="email")]

FORMS = {
 "genel": dict(baslik="Teklif isteyin", aciklama="Hangi organizasyonu planladığınızı yazın; kapsamınıza özel teklifle dönelim.", alanlar=ILETISIM+[
    F("tur","Organizasyon türü",tip="select",req=True,opts=["Seçin"]),
    F("tarih","Tarih",tip="date"), F("kisi","Kişi sayısı",tip="number"),
    F("ilce","İlçe",tip="select",opts=ILCELER), F("mekan","Mekân durumu",tip="radio",full=True,opts=MEKAN),
    F("butce","Bütçe aralığı",tip="select",opts=BUTCE,hint="Doğru öneri için; zorunlu değil."),
    F("not","Kısaca anlatın",tip="textarea",full=True,ph="Tema, renk, özel istekler…")]),
 "dogum-gunu": dict(baslik="Doğum günü teklif formu", aciklama="Kimin için, kaç kişi, hangi tema? Gerisini biz planlayalım.", alanlar=ILETISIM+[
    F("kimin","Kimin doğum günü?",tip="radio",full=True,req=True,opts=["Çocuk","Bebek (1 yaş)","Genç","Yetişkin","Sürpriz parti"]),
    F("yas","Kaç yaşına giriyor?",tip="number"), F("tema","Tema",ph="Uzay, orman, prenses, metalik…"),
    F("tarih","Tarih",tip="date",req=True), F("saat","Saat",tip="time"),
    F("cocuk","Çocuk sayısı",tip="number"), F("yetiskin","Yetişkin sayısı",tip="number"),
    F("mekan","Mekân",tip="radio",full=True,opts=MEKAN), F("ilce","İlçe",tip="select",opts=ILCELER),
    F("renk","Renk tercihi",ph="Örn. gold–beyaz, pastel mavi"),
    F("hizmet","İstediğiniz hizmetler",tip="check",full=True,opts=["Balon ve fon","Pasta","Tatlı masası","İkram","Animatör / palyaço","Yüz boyama","Sihirbaz","Fotoğraf / video","Hediye çantası","Davetiye"]),
    F("butce","Bütçe aralığı",tip="select",opts=BUTCE), F("not","Notunuz",tip="textarea",full=True)]),
 "aile": dict(baslik="Aile kutlaması teklif formu", aciklama="Baby shower, cinsiyet partisi, diş buğdayı, sünnet ve diğer aile davetleri.", alanlar=ILETISIM+[
    F("tur","Kutlama türü",tip="radio",full=True,req=True,opts=["Baby shower","Cinsiyet partisi","Diş buğdayı","Sünnet düğünü","Mevlit","Diğer"]),
    F("tarih","Tarih",tip="date",req=True), F("kisi","Kişi sayısı",tip="number"),
    F("mekan","Mekân",tip="radio",full=True,opts=MEKAN), F("ilce","İlçe",tip="select",opts=ILCELER),
    F("hizmet","İstediğiniz hizmetler",tip="check",full=True,opts=["Dekor ve balon","Tatlı / pasta","İkram","Sürpriz efekt (konfeti, duman)","Sünnet yatağı süsleme","Ses sistemi","Fotoğraf / video","Misafir hediyesi"]),
    F("butce","Bütçe aralığı",tip="select",opts=BUTCE), F("not","Notunuz",tip="textarea",full=True)]),
 "dugun-oncesi": dict(baslik="Söz, nişan, kına ve düğün formu", aciklama="Çift olarak hayalinizi yazın; konsept ve teklifle dönelim.", alanlar=ILETISIM+[
    F("tur","Organizasyon",tip="radio",full=True,req=True,opts=["Kız isteme","Söz","Nişan","Kına gecesi","Düğün","Nikâh"]),
    F("cift","Çiftin isimleri"), F("tarih","Tarih",tip="date",req=True), F("kisi","Davetli sayısı",tip="number"),
    F("ilce","İlçe",tip="select",opts=ILCELER), F("mekan","Mekân",tip="radio",full=True,opts=["Mekânım var","Mekân önerin","Evde / bahçede"]),
    F("konsept","Konsept",tip="radio",full=True,opts=["Klasik","Modern","Rustik","Geleneksel / yöresel","Öneri istiyorum"]),
    F("hizmet","İstediğiniz hizmetler",tip="check",full=True,opts=["Planlama","Dekor ve çiçek","Masa düzeni","Ses-ışık-DJ","Pasta / çikolata","İkram","Kına ekipmanı","Fotoğraf / video","Drone","Davetiye","Gün içi koordinasyon"]),
    F("butce","Bütçe aralığı",tip="select",opts=BUTCE), F("not","Hayalinizdeki gün",tip="textarea",full=True)]),
 "bride": dict(baslik="Bride to be formu", aciklama="Payidar Limonluk'ta ya da sizin mekânınızda bride partisi.", alanlar=ILETISIM+[
    F("tarih","Tarih",tip="date",req=True), F("kisi","Kişi sayısı",tip="number"),
    F("mekan","Mekân",tip="radio",full=True,opts=["Payidar Limonluk","Kendi mekânım","Mekân önerin"]),
    F("format","Format",tip="radio",full=True,opts=["Kahvaltı / brunch","Öğleden sonra","Akşam partisi"]),
    F("hizmet","İstediğiniz hizmetler",tip="check",full=True,opts=["Neon ve fon","Taç ve kuşak","Masa düzeni","Pasta ve tatlı","İkram","Fotoğrafçı","Atölye"]),
    F("renk","Renk tercihi",ph="Pembe–beyaz, gold, lila…"), F("butce","Bütçe aralığı",tip="select",opts=BUTCE),
    F("not","Gelin hakkında birkaç cümle",tip="textarea",full=True)]),
 "ozel": dict(baslik="Özel davet formu", aciklama="Evlilik teklifi, atölye ve diğer özel buluşmalar.", alanlar=ILETISIM+[
    F("tur","Etkinlik",tip="radio",full=True,req=True,opts=["Evlilik teklifi","Workshop / atölye","Yıl dönümü","Mezuniyet kutlaması","Diğer"]),
    F("tarih","Tarih",tip="date"), F("kisi","Kişi sayısı",tip="number"),
    F("mekan","Mekân",tip="radio",full=True,opts=MEKAN), F("butce","Bütçe aralığı",tip="select",opts=BUTCE),
    F("not","Planınızı anlatın",tip="textarea",full=True,hint="Sürpriz ise nasıl ulaşmamızı istediğinizi de yazın.")]),
 "acilis": dict(baslik="Açılış organizasyonu formu", aciklama="Mağaza, şube, klinik, restoran ve ofis açılışları için.", alanlar=[
    F("firma","Firma / işletme adı",req=True), F("ad","Yetkili adı soyadı",req=True,auto="name"),
    F("telefon","Telefon",tip="tel",req=True,auto="tel"), F("eposta","E-posta",tip="email",auto="email"),
    F("sektor","Sektör",ph="Restoran, klinik, mağaza…"), F("ilce","İlçe",tip="select",opts=ILCELER),
    F("tarih","Açılış tarihi",tip="date",req=True), F("saat","Saat",tip="time"), F("kisi","Tahmini davetli",tip="number"),
    F("protokol","Protokol konuşması olacak mı?",tip="radio",opts=["Evet","Hayır","Henüz belli değil"]),
    F("hizmet","İstediğiniz hizmetler",tip="check",full=True,opts=["Giriş / balon süsleme","Çiçek","Kurdele kesimi","Ses sistemi ve sunucu","Hostes","İkram / kokteyl","Davetiye ve baskı","Fotoğraf / video / drone","Sosyal medya duyurusu","İzin süreçleri"]),
    F("fatura","Fatura",tip="radio",opts=["Kurumsal fatura","Şahıs"]), F("butce","Bütçe aralığı",tip="select",opts=BUTCE),
    F("not","Notunuz",tip="textarea",full=True)]),
 "kurumsal": dict(baslik="Kurumsal talep formu", aciklama="Brief'inizi paylaşın; ilk teklif ve operasyon taslağıyla dönelim.", alanlar=[
    F("firma","Kurum / firma adı",req=True,auto="organization"), F("ad","Yetkili adı soyadı",req=True,auto="name"),
    F("unvan","Unvan / departman"), F("telefon","Telefon",tip="tel",req=True,auto="tel"),
    F("eposta","Kurumsal e-posta",tip="email",req=True,auto="email"),
    F("kurum","Kurum türü",tip="radio",full=True,opts=["Özel şirket","Kamu kurumu","Belediye","Üniversite / okul","STK / dernek","Ajans"]),
    F("tur","Etkinlik türü",tip="select",req=True,opts=["Seçin","Ürün lansmanı","Bayi / satış toplantısı","Seminer / konferans / panel","Gala / yılsonu","Ödül töreni","Açılış","Kurumsal iftar / bayramlaşma","Personel etkinliği / takım çalışması","Mezuniyet / okul etkinliği","Festival / kamu etkinliği","Fuar standı","Diğer"]),
    F("tarih","Planlanan tarih",tip="date",req=True), F("tarih2","Alternatif tarih",tip="date"),
    F("sure","Süre",tip="select",opts=["Yarım gün","Tam gün","Akşam programı","Çok günlü"]),
    F("kisi","Katılımcı sayısı",tip="number",req=True),
    F("mekan","Mekân",tip="radio",full=True,opts=["Mekânımız belli","Mekân önerin","Kendi tesisimiz"]),
    F("hizmet","İhtiyaç duyulan hizmetler",tip="check",full=True,opts=["Mekân","Sahne","LED ekran","Ses ve ışık","Kayıt ve karşılama","Hostes","Coffee break","Yemek","Kokteyl","Dekor ve baskı","Konaklama","Transfer","Fotoğraf / video","Canlı yayın","Simültane çeviri","Promosyon ürünleri","Sunucu / moderatör","Sanatçı / eğlence"]),
    F("butce","Bütçe aralığı",tip="select",opts=BUTCE_K), F("sonteklif","Teklif son tarihi",tip="date"),
    F("fatura","Ödeme / fatura",tip="radio",opts=["Kurumsal fatura","Kamu (e-fatura / hakediş)","Görüşelim"]),
    F("brief","Brief ya da dosya bağlantısı",tip="url",full=True,ph="https://…",hint="Drive, WeTransfer vb. bağlantı."),
    F("tanitim","Kurumsal tanıtım dosyamızı da gönderelim mi?",tip="check",full=True,opts=["Evet, e-postama gönderin"]),
    F("not","Etkinliğin amacı ve notlar",tip="textarea",full=True)]),
 "mekan": dict(baslik="Payidar Limonluk mekân rezervasyonu", aciklama="Doğum günü, bride partisi ve küçük davetler için tarih sorun.", alanlar=ILETISIM+[
    F("tur","Etkinlik",tip="radio",full=True,req=True,opts=["Doğum günü","Bride to be","Baby shower","Atölye","Toplantı","Diğer"]),
    F("tarih","Tarih",tip="date",req=True), F("saat","Başlangıç saati",tip="time"),
    F("sure","Süre",tip="select",opts=["2 saat","3 saat","4 saat","Yarım gün"]), F("kisi","Kişi sayısı",tip="number",req=True),
    F("alan","Alan tercihi",tip="radio",opts=["İç alan","Dış alan","Fark etmez"]),
    F("dekor","Dekor",tip="radio",full=True,opts=["Dekoru Payidar Events kursun","Kendi dekorumu getireceğim","Sadece mekân"]),
    F("hizmet","Ek hizmetler",tip="check",full=True,opts=["İkram","Pasta","Animatör","Fotoğrafçı"]),
    F("not","Notunuz",tip="textarea",full=True)]),
 "geri-arama": dict(baslik="Sizi arayalım", aciklama="Numaranızı bırakın, size uygun saatte dönelim.", alanlar=[
    F("ad","Adınız",req=True,auto="name"), F("telefon","Telefon",tip="tel",req=True,auto="tel"),
    F("saat","Uygun saat",tip="select",opts=["Hemen","10:00–13:00","13:00–17:00","17:00–21:00"]),
    F("konu","Konu",tip="select",opts=["Doğum günü","Nişan / kına / düğün","Bride to be","Açılış","Kurumsal etkinlik","Payidar Limonluk rezervasyon","Diğer"])]),
 "is-ortakligi": dict(baslik="Tedarikçi ve iş ortaklığı başvurusu", aciklama="Mekân, fotoğraf, pasta, çiçek, ses-ışık… birlikte çalışalım.", alanlar=[
    F("firma","Firma adı",req=True), F("ad","Yetkili",req=True,auto="name"), F("telefon","Telefon",tip="tel",req=True,auto="tel"),
    F("eposta","E-posta",tip="email",auto="email"),
    F("alan","Hizmet alanınız",tip="check",full=True,req=False,opts=["Mekân","Fotoğraf / video","Pasta / tatlı","Çiçek","Ses ve ışık","Catering","Animasyon","Baskı","Ekipman kiralama","Diğer"]),
    F("web","Instagram ya da web sitesi",full=True,ph="@hesabiniz ya da https://…"), F("bolge","Hizmet verdiğiniz bölge"),
    F("not","Kısaca kendinizi anlatın",tip="textarea",full=True)]),
 "kariyer": dict(baslik="Ekibimize katılın", aciklama="Etkinlik bazlı ya da sürekli çalışma için başvurun.", alanlar=ILETISIM+[
    F("pozisyon","İlgilendiğiniz alanlar",tip="check",full=True,opts=["Organizasyon asistanı","Kurulum ekibi","Balon ve dekor","Hostes","Animatör","Servis","Sosyal medya"]),
    F("calisma","Çalışma şekli",tip="radio",full=True,opts=["Tam zamanlı","Yarı zamanlı","Etkinlik bazlı"]),
    F("portfolyo","Portfolyo / Instagram",full=True), F("not","Deneyiminiz",tip="textarea",full=True)]),
 "degerlendirme": dict(baslik="Etkinliğinizi değerlendirin", aciklama="Görüşünüz bir sonraki daveti daha iyi yapmamızı sağlar.", alanlar=[
    F("ad","Adınız soyadınız",req=True,auto="name"), F("telefon","Telefon",tip="tel",auto="tel"),
    F("tur","Etkinlik türü",tip="select",opts=["Doğum günü","Nişan / kına / düğün","Bride to be","Aile kutlaması","Açılış","Kurumsal","Diğer"]),
    F("tarih","Etkinlik tarihi",tip="date"),
    F("genel","Genel memnuniyet",tip="radio",req=True,full=True,opts=["5","4","3","2","1"]),
    F("ekip","Ekip ve iletişim",tip="radio",full=True,opts=["5","4","3","2","1"]),
    F("dekor","Dekor ve kurulum",tip="radio",full=True,opts=["5","4","3","2","1"]),
    F("yorum","Yorumunuz",tip="textarea",full=True),
    F("izin","Yayın izni",tip="check",full=True,opts=["Yorumumun adımın baş harfleriyle sitede yayınlanmasına izin veriyorum"])]),
}

def tur_secenekleri():
    from icerik import H
    return ["Seçin"] + [h["ad"] for h in H] + ["Diğer"]

def form_html(fid, kaynak="", baslik=None):
    fd = FORMS[fid]
    out = [f'<form class="form" id="form-{fid}" data-form="{fid}" novalidate><div class="fbody">',
           f'<h3>{E(baslik or fd["baslik"])}</h3><p class="fdesc">{E(fd["aciklama"])}</p><div class="fgrid">']
    for a in fd["alanlar"]:
        i = f'{fid}-{a["ad"]}'
        req = ' required' if a["req"] else ''
        star = ' <span class="req" aria-hidden="true">*</span>' if a["req"] else ''
        cls = "f full" if a["full"] or a["tip"] in ("textarea",) else "f"
        hint = f'<span class="hint">{E(a["hint"])}</span>' if a["hint"] else ''
        opts = a["opts"]
        if fid in ("genel",) and a["ad"] == "tur":
            opts = tur_secenekleri()
        if a["tip"] in ("radio", "check"):
            t = "radio" if a["tip"] == "radio" else "checkbox"
            items = "".join(f'<label><input type="{t}" name="{a["ad"]}" value="{E(o)}"{req if t=="radio" and k==0 else ""}>{E(o)}</label>' for k, o in enumerate(opts))
            out.append(f'<fieldset class="{cls}"><legend>{E(a["etiket"])}{star}</legend><div class="opts">{items}</div>{hint}</fieldset>')
        elif a["tip"] == "select":
            o = "".join(f'<option value="{"" if (k==0 and x=="Seçin") else E(x)}">{E(x)}</option>' for k, x in enumerate(opts))
            out.append(f'<label class="{cls}" for="{i}"><span>{E(a["etiket"])}{star}</span><select id="{i}" name="{a["ad"]}"{req}>{o}</select>{hint}</label>')
        elif a["tip"] == "textarea":
            out.append(f'<label class="{cls}" for="{i}"><span>{E(a["etiket"])}{star}</span><textarea id="{i}" name="{a["ad"]}" placeholder="{E(a["ph"])}"{req}></textarea>{hint}</label>')
        else:
            extra = ' inputmode="numeric" min="1"' if a["tip"] == "number" else ''
            ac = f' autocomplete="{a["auto"]}"' if a["auto"] else ''
            out.append(f'<label class="{cls}" for="{i}"><span>{E(a["etiket"])}{star}</span><input id="{i}" name="{a["ad"]}" type="{a["tip"]}" placeholder="{E(a["ph"])}"{ac}{extra}{req}>{hint}</label>')
    out.append('</div>')
    out.append(f'<input type="hidden" name="kaynak" value="{E(kaynak)}"><div class="hp" aria-hidden="true"><label>Web sitesi<input name="website" tabindex="-1" autocomplete="off"></label></div>')
    out.append(f'<label class="consent"><input type="checkbox" name="kvkk" required><span><a href="/kvkk/">KVKK aydınlatma metnini</a> okudum; bilgilerimin teklif ve iletişim amacıyla işlenmesini kabul ediyorum.</span></label>')
    out.append(f'<button class="btn big" type="submit">{ic("gonder",16)} Talebi gönder</button><p class="fout" role="status" aria-live="polite"></p></div>')
    out.append(f'<div class="fdone"><h4>Talebiniz alındı</h4><p data-done-text>Ekibimiz en kısa sürede sizinle iletişime geçecek. Daha hızlı dönüş için talebinizi WhatsApp\'tan da iletebilirsiniz.</p>'
               f'<a class="btn" data-done-wa href="{wa()}">{ic("wa",16)} WhatsApp\'ta gönder</a></div></form>')
    return "".join(out)

def jsonld(obj):
    return f'<script type="application/ld+json">{json.dumps(obj, ensure_ascii=False)}</script>'

ORG = {"@type": ["LocalBusiness", "ProfessionalService"], "@id": SITE + "/events/#isletme", "name": "Payidar Events",
       "alternateName": ["Payidar Organizasyon", "Payidar Event"], "url": SITE + "/events/", "telephone": TEL,
       "foundingDate": "2018", "priceRange": "₺₺", "image": SITE + "/assets/img/og-events.jpg", "logo": SITE + "/assets/img/favicon.svg",
       "description": "2018'de kurulan Payidar Events: Şanlıurfa'da doğum günü, nişan, kına, düğün, bride to be, açılış ve kurumsal etkinlik organizasyonu.",
       "address": {"@type": "PostalAddress", "streetAddress": "Doğukent, Mimar Sinan Blv. Elma Koru Altı", "addressLocality": "Karaköprü",
                   "addressRegion": "Şanlıurfa", "postalCode": "63320", "addressCountry": "TR"},
       "geo": {"@type": "GeoCoordinates", "latitude": 37.2020637, "longitude": 38.8168755},
       "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"], "opens": "10:00", "closes": "22:00"}],
       "areaServed": {"@type": "AdministrativeArea", "name": "Şanlıurfa"}, "hasMap": HARITA,
       "sameAs": [IG, IG_L]}


# ---------- GPJ kabuğu (ana sayfa ile aynı üst menü ve alt bilgi) ----------
LOGO_UST = '<a class="logo" href="/events/" aria-label="Payidar Events"><svg class="lg" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false" viewBox="0 0 785.8 130.0" overflow="visible"><defs><clipPath id="lgclip" clipPathUnits="userSpaceOnUse"><rect id="lgclipr" x="-20" y="-20" width="845.8" height="170.0"/></clipPath></defs><path class="lg-wm" clip-path="url(#lgclip)" fill="currentColor" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round" d="M548.08 38.69H551.27Q568.08 38.69 578.38 49.74Q588.67 60.79 588.67 76.24Q588.67 91.69 578.42 102.69Q568.17 113.69 551.27 113.69H548.08ZM552.08 41.69H551.27V110.59H552.08Q566.67 110.59 576.02 100.49Q585.38 90.39 585.38 76.24Q585.38 62.09 576.02 51.89Q566.67 41.69 552.08 41.69ZM749.57 38.69H753.88Q763.57 38.69 770.92 45.84Q778.27 52.99 778.27 62.64Q778.27 72.29 770.77 79.39Q763.27 86.49 754.67 86.49H753.97L779.77 113.69H775.47L752.77 89.89V113.69H749.57ZM220.38 38.69H223.68Q234.07 38.69 241.38 45.84Q248.68 52.99 248.68 62.69Q248.68 72.39 241.12 79.39Q233.57 86.39 224.48 86.39H223.68V113.69H220.38ZM752.77 83.59H754.57Q762.67 83.59 768.87 77.39Q775.07 71.19 775.07 62.69Q775.07 54.19 768.67 47.89Q762.27 41.59 754.07 41.59H752.77ZM223.68 83.59H224.48Q232.88 83.59 239.12 77.39Q245.38 71.19 245.38 62.69Q245.38 54.19 239.03 47.89Q232.68 41.59 224.48 41.59H223.68ZM633.13 114.54 629.62 112.84 639.02 93.44 647.75 75.44 663.18 43.58 665.87 38.04 666.46 38.32 666.51 38.29 666.65 38.2 666.8 38.12 666.96 38.06 667.12 38 667.29 37.97 667.46 37.94 667.62 37.94 667.79 37.94 667.96 37.97 668.13 38 668.29 38.06 668.45 38.12 668.6 38.2 668.74 38.29 668.79 38.32 669.38 38.04 672.07 43.58 687.5 75.44 696.23 93.44 705.63 112.84 702.12 114.54 692.72 95.15 684 77.14 668.56 45.28 667.62 43.36 651.25 77.14 642.53 95.15ZM291.93 114.54 288.42 112.84 291.11 107.3 297.82 93.44 306.55 75.44 315.27 57.43 321.99 43.58 324.67 38.04 325.26 38.32 325.31 38.29 325.45 38.2 325.6 38.12 325.76 38.06 325.92 38 326.09 37.97 326.26 37.94 326.42 37.94 326.59 37.94 326.76 37.97 326.93 38 327.09 38.06 327.25 38.12 327.4 38.2 327.54 38.29 327.59 38.32 328.18 38.04 330.86 43.58 337.58 57.43 346.3 75.44 355.03 93.44 361.74 107.3 364.43 112.84 360.92 114.54 358.24 109 351.52 95.15 342.8 77.14 334.07 59.13 326.42 43.36 325.49 45.28 318.78 59.13 310.05 77.14 301.33 95.15ZM428.98 113.69H425.67V83.69L402.88 38.69H406.48L427.58 80.19L448.27 38.69H451.27L428.98 83.69ZM495.27 38.69H498.58V113.69H495.27ZM326.42 80.69 332.42 89.69 326.42 98.69 320.42 89.69ZM667.62 80.69 673.62 89.69 667.62 98.69 661.62 89.69ZM496.93 13.69 502.43 21.69 496.93 29.69 491.43 21.69Z"/><g class="lg-car"><g transform="translate(6.0 4.0) scale(1.2292)" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round">\n<path d="M45 62 C 38 30, 62 14, 75 14 C 88 14, 112 30, 105 62"/><path d="M75 14 V62 M60 20 C 54 34, 54 50, 58 62 M90 20 C 96 34, 96 50, 92 62"/>\n<path d="M68.5 13.6 L71 8 L75 11.5 L79 8 L81.5 13.6"/><circle cx="75" cy="4.6" r="1.7" fill="currentColor" stroke="none"/>\n<path d="M18 44 C 22 52, 30 59.5, 42 62 H108 C 120 59.5, 132 50, 140 40"/>\n<g class="lg-wh" data-c="48"><circle cx="48" cy="78" r="15"/><path d="M48 64 V92 M34 78 H62 M38.1 68.1 L57.9 87.9 M57.9 68.1 L38.1 87.9" stroke-width="1.722"/><circle cx="48" cy="78" r="2.6" fill="currentColor" stroke="none"/></g>\n<g class="lg-wh" data-c="102"><circle cx="102" cy="78" r="15"/><path d="M102 64 V92 M88 78 H116 M92.1 68.1 L111.9 87.9 M111.9 68.1 L92.1 87.9" stroke-width="1.722"/><circle cx="102" cy="78" r="2.6" fill="currentColor" stroke="none"/></g>\n</g></g></svg></a>'
LOGO_ALT = '<a class="logo" href="/events/" aria-label="Payidar Events"><svg class="lg" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false" viewBox="0 0 607.4 440.8" ><g transform="translate(135.88 24.00) scale(2.2376)" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"><path d="M45 62 C 38 30, 62 14, 75 14 C 88 14, 112 30, 105 62"/><path d="M75 14 V62 M60 20 C 54 34, 54 50, 58 62 M90 20 C 96 34, 96 50, 92 62"/>\n<path d="M68.5 13.6 L71 8 L75 11.5 L79 8 L81.5 13.6"/><circle cx="75" cy="4.6" r="1.7" fill="currentColor" stroke="none"/>\n<path d="M18 44 C 22 52, 30 59.5, 42 62 H108 C 120 59.5, 132 50, 140 40"/>\n<circle cx="48" cy="78" r="15"/><circle cx="102" cy="78" r="15"/>\n<path d="M48 64 V92 M34 78 H62 M38.1 68.1 L57.9 87.9 M57.9 68.1 L38.1 87.9 M102 64 V92 M88 78 H116 M92.1 68.1 L111.9 87.9 M111.9 68.1 L92.1 87.9" stroke-width="1.148"/>\n<circle cx="48" cy="78" r="2.6" fill="currentColor" stroke="none"/><circle cx="102" cy="78" r="2.6" fill="currentColor" stroke="none"/></g><path fill="currentColor" d="M351.7 297.81H354.9Q371.7 297.81 382 308.86Q392.3 319.91 392.3 335.36Q392.3 350.81 382.05 361.81Q371.8 372.81 354.9 372.81H351.7ZM355.7 300.81H354.9V369.71H355.7Q370.3 369.71 379.65 359.61Q389 349.51 389 335.36Q389 321.21 379.65 311.01Q370.3 300.81 355.7 300.81ZM553.2 297.81H557.5Q567.2 297.81 574.55 304.96Q581.9 312.11 581.9 321.76Q581.9 331.41 574.4 338.51Q566.9 345.61 558.3 345.61H557.6L583.4 372.81H579.1L556.4 349.01V372.81H553.2ZM24 297.81H27.3Q37.7 297.81 45 304.96Q52.3 312.11 52.3 321.81Q52.3 331.51 44.75 338.51Q37.2 345.51 28.1 345.51H27.3V372.81H24ZM556.4 342.71H558.2Q566.3 342.71 572.5 336.51Q578.7 330.31 578.7 321.81Q578.7 313.31 572.3 307.01Q565.9 300.71 557.7 300.71H556.4ZM27.3 342.71H28.1Q36.5 342.71 42.75 336.51Q49 330.31 49 321.81Q49 313.31 42.65 307.01Q36.3 300.71 28.1 300.71H27.3ZM436.75 373.66 433.25 371.96 442.64 352.57 451.37 334.56 466.81 302.7 469.5 297.16 470.09 297.45 470.13 297.41 470.28 297.32 470.43 297.24 470.58 297.18 470.75 297.13 470.91 297.09 471.08 297.07 471.25 297.06 471.42 297.07 471.59 297.09 471.75 297.13 471.92 297.18 472.07 297.24 472.23 297.32 472.37 297.41 472.41 297.45 473 297.16 475.69 302.7 491.13 334.56 499.86 352.57 509.25 371.96 505.75 373.66 496.35 354.27 487.62 336.26 472.18 304.4 471.25 302.48 454.88 336.26 446.15 354.27ZM95.55 373.66 92.05 371.96 94.73 366.42 101.44 352.57 118.9 316.55 125.61 302.7 128.3 297.16 128.89 297.45 128.93 297.41 129.07 297.32 129.23 297.24 129.38 297.18 129.55 297.13 129.71 297.09 129.88 297.07 130.05 297.06 130.22 297.07 130.39 297.09 130.55 297.13 130.72 297.18 130.87 297.24 131.02 297.32 131.17 297.41 131.21 297.45 131.8 297.16 134.49 302.7 141.2 316.55 158.66 352.57 165.37 366.42 168.05 371.96 164.55 373.66 161.86 368.12 155.15 354.27 137.69 318.25 130.05 302.48 129.12 304.4 122.41 318.25 104.95 354.27ZM232.6 372.81H229.3V342.81L206.5 297.81H210.1L231.2 339.31L251.9 297.81H254.9L232.6 342.81ZM298.9 297.81H302.2V372.81H298.9ZM130.05 339.81 136.05 348.81 130.05 357.81 124.05 348.81ZM471.25 339.81 477.25 348.81 471.25 357.81 465.25 348.81ZM402.81 407.32Q402.81 406.38 403.28 405.62Q403.76 404.86 404.69 404.41Q405.63 403.96 406.96 403.96Q408.29 403.96 409.23 404.41Q410.16 404.86 410.64 405.62Q411.12 406.38 411.12 407.32Q411.12 408.34 410.58 409.1Q410.04 409.86 409.09 410.23Q410.18 410.56 410.82 411.39Q411.46 412.22 411.46 413.4Q411.46 414.53 410.9 415.38Q410.34 416.23 409.31 416.7Q408.29 417.16 406.96 417.16Q405.63 417.16 404.62 416.7Q403.62 416.23 403.06 415.38Q402.5 414.53 402.5 413.4Q402.5 412.22 403.13 411.38Q403.76 410.54 404.84 410.23Q403.86 409.84 403.34 409.11Q402.81 408.37 402.81 407.32ZM372.85 403.96Q375.28 403.96 376.26 405.65Q377.24 407.34 377.24 410.35Q377.24 413.41 376.26 415.11Q375.28 416.81 372.85 416.81Q370.4 416.81 369.42 415.11Q368.44 413.41 368.44 410.35Q368.44 407.34 369.42 405.65Q370.4 403.96 372.85 403.96ZM300.55 272.81 306.05 280.81 300.55 288.81 295.05 280.81ZM261.88 416.81H260.29L253.89 407.1V416.81H252.29V404.59H253.89L260.29 414.29V404.59H261.88ZM372.85 405.42Q371.66 405.42 371.04 406.06Q370.42 406.71 370.22 407.77Q370.02 408.83 370.02 410.35Q370.02 411.93 370.22 412.99Q370.42 414.06 371.04 414.71Q371.66 415.36 372.85 415.36Q374.02 415.36 374.64 414.71Q375.27 414.06 375.47 412.99Q375.67 411.93 375.67 410.35Q375.67 408.83 375.47 407.77Q375.27 406.71 374.64 406.06Q374.02 405.42 372.85 405.42ZM291.21 413.55H292.91Q293 414.41 293.62 415Q294.24 415.58 295.43 415.58Q296.57 415.58 297.23 415.02Q297.88 414.45 297.88 413.55Q297.88 412.85 297.5 412.42Q297.11 411.98 296.53 411.75Q295.96 411.52 294.98 411.26Q293.77 410.95 293.04 410.63Q292.32 410.32 291.8 409.64Q291.28 408.97 291.28 407.83Q291.28 406.83 291.79 406.06Q292.3 405.29 293.22 404.87Q294.14 404.45 295.33 404.45Q297.04 404.45 298.13 405.31Q299.23 406.17 299.37 407.59H297.62Q297.53 406.89 296.88 406.35Q296.24 405.82 295.17 405.82Q294.17 405.82 293.54 406.34Q292.91 406.85 292.91 407.78Q292.91 408.44 293.29 408.86Q293.66 409.28 294.21 409.5Q294.77 409.72 295.76 410Q296.97 410.33 297.71 410.66Q298.44 410.98 298.97 411.66Q299.49 412.33 299.49 413.48Q299.49 414.38 299.02 415.16Q298.55 415.95 297.62 416.44Q296.69 416.93 295.43 416.93Q294.22 416.93 293.27 416.5Q292.32 416.07 291.77 415.31Q291.23 414.55 291.21 413.55ZM355.91 407.74Q355.91 406.61 355.36 405.95Q354.81 405.29 353.58 405.29Q352.39 405.29 351.74 406.04Q351.08 406.78 351.03 408.02H349.49Q349.56 406.06 350.68 405Q351.8 403.93 353.57 403.93Q355.37 403.93 356.43 404.93Q357.49 405.92 357.49 407.67Q357.49 409.13 356.62 410.5Q355.75 411.87 354.65 412.92Q353.55 413.96 351.83 415.34H357.85V416.67H349.44V415.53Q351.66 413.75 352.92 412.6Q354.18 411.45 355.04 410.2Q355.91 408.95 355.91 407.74ZM236.16 405.91V409.98H240.6V411.3H236.16V415.5H241.13V416.81H234.57V404.59H241.13V405.91ZM197.85 405.91V409.98H202.3V411.3H197.85V415.5H202.82V416.81H196.26V404.59H202.82V405.91ZM224.07 404.61 219.46 416.81H217.63L213.02 404.61H214.72L218.55 415.13L222.39 404.61ZM280.85 404.61V405.91H277.53V416.81H275.94V405.91H272.59V404.61ZM404.02 413.34Q404.02 414.46 404.81 415.15Q405.61 415.83 406.96 415.83Q408.31 415.83 409.09 415.15Q409.88 414.46 409.88 413.34Q409.88 412.17 409.08 411.55Q408.27 410.93 406.96 410.93Q405.66 410.93 404.84 411.53Q404.02 412.14 404.02 413.34ZM387.76 405.61V404.16H391.05V416.81H389.44V405.61ZM406.96 405.29Q405.75 405.29 405.05 405.87Q404.35 406.45 404.35 407.53Q404.35 408.51 405.08 409.11Q405.8 409.7 406.96 409.7Q408.13 409.7 408.86 409.1Q409.58 408.5 409.58 407.52Q409.58 406.45 408.88 405.87Q408.18 405.29 406.96 405.29ZM323.48 410.84Q323.48 410.39 323.8 410.07Q324.11 409.76 324.57 409.76Q325.01 409.76 325.31 410.07Q325.62 410.39 325.62 410.84Q325.62 411.3 325.31 411.61Q325.01 411.93 324.57 411.93Q324.11 411.93 323.8 411.61Q323.48 411.3 323.48 410.84Z"/></svg></a>'
NAV_GPJ = [("hizmetler","/events/hizmetler/","Hizmetler"),("kurumsal","/events/kurumsal/","Kurumsal"),
           ("referanslar","/events/referanslar/","Çalışmalarımız"),("limonluk","/limonluk/","Payidar Limonluk"),
           ("hakkimizda","/events/hakkimizda/","Hakkımızda"),("iletisim","/events/iletisim/","İletişim")]

def gpj_header(aktif):
    nav = "".join(f'<a href="{u}"' + (' aria-current="page"' if k == aktif else "") + f'>{t}</a>' for k, u, t in NAV_GPJ)
    return (f'<header class="hdr" id="hdr"><div class="wrap">{LOGO_UST}<nav class="nav" id="nav" aria-label="Ana menü">{nav}</nav>'
            f'<a class="pill acc" href="/events/teklif/">Teklif al</a>'
            f'<button class="burger" id="burger" aria-label="Menü" aria-expanded="false"><svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>'
            f'</div></header>')

def gpj_footer():
    from icerik import H
    org = [h for h in H if h["kat"] in ("aile", "dugun")][:8]
    kur = [h for h in H if h["kat"] == "kurumsal"]
    return ('<footer class="ftr"><div class="wrap">'
            f'<div>{LOGO_ALT}<p class="ftxt">Şanlıurfa\'da doğum günü, söz, nişan, kına, düğün, açılış ve kurumsal organizasyonlar. Kuruluş 2018.</p></div>'
            '<div><h4>Organizasyonlar</h4>' + "".join(f'<a href="/events/hizmetler/{h["slug"]}/">{E(h["ad"])}</a>' for h in org) + '<a href="/events/hizmetler/">Tümü</a></div>'
            '<div><h4>Kurumsal</h4>' + "".join(f'<a href="/events/hizmetler/{h["slug"]}/">{E(h["ad"])}</a>' for h in kur) +
            '<a href="/events/kurumsal/">Kurumsal talep formu</a><a href="/events/referanslar/">Çalışmalarımız</a><a href="/events/is-ortakligi/">İş ortaklığı</a><a href="/events/kariyer/">Kariyer</a></div>'
            f'<div><h4>İletişim</h4><a href="tel:{TEL}">{TELG}</a><a href="{wa()}">WhatsApp</a><a href="{HARITA}">Doğukent, Karaköprü / Şanlıurfa</a>'
            f'<a href="{IG}">@payidarevent</a><a href="/limonluk/">Payidar Limonluk</a><a href="{IG_L}">@payidarlimonluk</a></div>'
            '<p class="copy">© 2026 Payidar Events · payidarevent.com.tr · Görseller temsilidir. · <a style="display:inline" href="/events/rehber/">Rehber</a> · <a style="display:inline" href="/events/sss/">SSS</a> · '
            '<a style="display:inline" href="/kvkk/">KVKK</a> · <a style="display:inline" href="/cerez-politikasi/">Çerezler</a> · <a style="display:inline" href="/events/giris/" rel="nofollow">Ekip girişi</a></p>'
            '</div></footer>')
