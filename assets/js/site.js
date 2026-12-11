/* Payidar Events — site davranışları */
{
const C = window.PAYIDAR || {};
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const waUrl = msg => `https://wa.me/${C.whatsapp}?text=${encodeURIComponent(msg)}`;
const sb = !!(C.supabaseUrl && C.supabaseAnonKey);
const ls = { get(k) { try { return localStorage.getItem(k) } catch (e) { return null } }, set(k, v) { try { localStorage.setItem(k, v) } catch (e) {} } };
const ss = { get(k) { try { return sessionStorage.getItem(k) } catch (e) { return null } }, set(k, v) { try { sessionStorage.setItem(k, v) } catch (e) {} } };

/* --- kampanya kaynağı (utm, gclid) --- */
const q = new URLSearchParams(location.search);
const utm = {};
["utm_source","utm_medium","utm_campaign","utm_term","utm_content","gclid"].forEach(k => { if (q.get(k)) utm[k] = q.get(k) });
if (Object.keys(utm).length) ss.set("pe_utm", JSON.stringify(utm));
const kaynakBilgisi = () => { try { return JSON.parse(ss.get("pe_utm") || "{}") } catch (e) { return {} } };

/* --- Google etiketleri: Consent Mode v2, onay gelince açılır --- */
window.dataLayer = window.dataLayer || [];
function gtag(){ dataLayer.push(arguments) }
window.gtag = window.gtag || gtag;
const etiketVar = C.ga4Id || C.adsId;
if (etiketVar) {
  gtag("consent", "default", { ad_storage: "denied", analytics_storage: "denied", ad_user_data: "denied", ad_personalization: "denied", wait_for_update: 500 });
  const s = document.createElement("script"); s.async = true;
  s.src = "https://www.googletagmanager.com/gtag/js?id=" + (C.ga4Id || C.adsId); document.head.appendChild(s);
  gtag("js", new Date());
  if (C.ga4Id) gtag("config", C.ga4Id);
  if (C.adsId) gtag("config", C.adsId);
}
const onay = ls.get("pe_cerez");
const onayVer = ok => {
  ls.set("pe_cerez", ok ? "1" : "0");
  if (etiketVar) gtag("consent", "update", ok ? { ad_storage: "granted", analytics_storage: "granted", ad_user_data: "granted", ad_personalization: "granted" } : {});
  $("#cookie")?.classList.remove("show");
};
if (onay === "1") onayVer(true); else if (onay === null && etiketVar) $("#cookie")?.classList.add("show");
$$("[data-cookie]").forEach(b => b.addEventListener("click", () => onayVer(b.dataset.cookie === "1")));

const donusum = (tur, ekstra = {}) => {
  if (!etiketVar) return;
  if (tur === "form") gtag("event", "generate_lead", ekstra);
  else gtag("event", tur === "telefon" ? "click_to_call" : "click_whatsapp", ekstra);
  const etiket = (C.adsDonusum || {})[tur];
  if (C.adsId && etiket) gtag("event", "conversion", { send_to: `${C.adsId}/${etiket}` });
};
document.addEventListener("click", e => {
  const a = e.target.closest("a[href]"); if (!a) return;
  if (a.href.startsWith("tel:")) donusum("telefon", { sayfa: location.pathname });
  else if (a.href.includes("wa.me/")) donusum("whatsapp", { sayfa: location.pathname });
});

/* --- yazı kutusu ve alt çubuk: WhatsApp'a gönder --- */
$$("[data-wa-form]").forEach(f => f.addEventListener("submit", e => {
  e.preventDefault();
  const mesaj = (f.mesaj?.value || "").trim(), tur = f.tur?.value || "";
  if (!mesaj && !tur) { f.mesaj?.focus(); return; }
  const metin = `Merhaba Payidar Events,${tur ? `\nOrganizasyon: ${tur}` : ""}${mesaj ? `\n${mesaj}` : ""}`;
  donusum("whatsapp", { sayfa: location.pathname, kaynak: "yazi-kutusu" });
  const w = window.open(waUrl(metin), "_blank", "noopener"); if (!w) location.href = waUrl(metin);
}));
$$("[data-fill]").forEach(b => b.addEventListener("click", () => {
  const t = $(".prompt textarea"); if (!t) return; t.value = b.dataset.fill; t.focus();
}));

/* --- teklif sayfası sekmeleri (#hash) --- */
const sekmeKap = $("[data-tabs]");
if (sekmeKap) {
  const goster = () => {
    const bolumler = $$(".fsec", sekmeKap);
    const id = location.hash.slice(1);
    const hedef = bolumler.find(b => b.id === id) || bolumler[0];
    bolumler.forEach(b => b.hidden = b !== hedef);
    $$("[data-tab]").forEach(t => t.setAttribute("aria-pressed", String(t.dataset.tab === hedef.id)));
  };
  addEventListener("hashchange", goster); goster();
}

/* --- formlar --- */
const ETIKET = {};
const ozet = (f, veri) => {
  const baslik = $("h3", f)?.textContent || "Talep";
  const satir = [`Merhaba Payidar Events, ${baslik.toLowerCase()} üzerinden yazıyorum.`];
  for (const [k, v] of Object.entries(veri)) {
    if (!v || (Array.isArray(v) && !v.length) || ["kvkk","website","kaynak"].includes(k)) continue;
    const lbl = ETIKET[f.dataset.form + ":" + k] || k;
    satir.push(`${lbl}: ${Array.isArray(v) ? v.join(", ") : v}`);
  }
  return satir.join("\n");
};
$$("form[data-form]").forEach(f => {
  $$("[name]", f).forEach(el => {
    const lb = el.closest("label.f, fieldset.f");
    if (lb) ETIKET[f.dataset.form + ":" + el.name] = (lb.querySelector("legend")?.textContent || lb.querySelector("span")?.textContent || el.name).replace("*", "").trim();
  });
  f.addEventListener("submit", async e => {
    e.preventDefault();
    const out = $(".fout", f); out.className = "fout"; out.textContent = "";
    if (f.website && f.website.value) return; // spam
    if (!f.checkValidity()) {
      const ilk = $$(":invalid", f).find(x => x.name);
      out.classList.add("err");
      out.textContent = ilk?.name === "kvkk" ? "Devam etmek için KVKK onay kutusunu işaretleyin." : "Lütfen yıldızlı alanları doldurun.";
      ilk?.focus(); return;
    }
    const fd = new FormData(f), veri = {};
    for (const [k, v] of fd.entries()) {
      if (k in veri) veri[k] = [].concat(veri[k], v);
      else veri[k] = $$(`input[type=checkbox][name="${k}"]`, f).length > 1 ? [v] : v;
    }
    const btn = $("button[type=submit]", f); btn.disabled = true; out.textContent = "Gönderiliyor…";
    let kaydedildi = false;
    if (sb) {
      try {
        const r = await fetch(`${C.supabaseUrl}/rest/v1/talepler`, {
          method: "POST",
          headers: { apikey: C.supabaseAnonKey, Authorization: `Bearer ${C.supabaseAnonKey}`, "Content-Type": "application/json", Prefer: "return=minimal" },
          body: JSON.stringify({ form_turu: f.dataset.form, ad: veri.ad || veri.firma || "", telefon: veri.telefon || "", eposta: veri.eposta || "",
            firma: veri.firma || "", veri, sayfa: location.pathname, kaynak: kaynakBilgisi() })
        });
        kaydedildi = r.ok;
      } catch (err) { kaydedildi = false; }
    }
    btn.disabled = false; out.textContent = "";
    donusum("form", { form: f.dataset.form, sayfa: location.pathname });
    const mesaj = ozet(f, veri);
    const waBtn = $("[data-done-wa]", f); waBtn.href = waUrl(mesaj);
    $("[data-done-text]", f).textContent = kaydedildi
      ? "Teşekkürler! Talebiniz ekibimize ulaştı; en kısa sürede sizi arayacağız. Daha hızlı dönüş için WhatsApp'tan da yazabilirsiniz."
      : "Son adım: aşağıdaki düğmeye basın, bilgileriniz WhatsApp'ta hazır mesaj olarak açılsın ve gönderin.";
    f.classList.add("sent");
    f.scrollIntoView({ behavior: "smooth", block: "center" });
  });
});

/* --- referanslar (herkese açık okuma) --- */
const KAT = { aile: "Doğum günü ve aile", dugun: "Söz · nişan · kına · düğün", ozel: "Özel davet", kurumsal: "Kurumsal ve açılış" };
const refKart = r => `<a class="ref" href="/events/referanslar/calisma/?id=${encodeURIComponent(r.id)}"><div class="m">${r.kapak_url ? `<img src="${esc(r.kapak_url)}" alt="${esc(r.baslik)}" loading="lazy">` : ""}</div>
  <div class="b"><span class="k">${esc(KAT[r.kategori] || "Organizasyon")}</span><h3>${esc(r.baslik)}</h3><p>${esc([r.yer, r.tarih ? new Date(r.tarih + "T12:00").toLocaleDateString("tr-TR", { month: "long", year: "numeric" }) : ""].filter(Boolean).join(" · "))}</p></div></a>`;
const bos = `<div class="empty">İlk paylaşımlar çok yakında burada. Şimdilik tüm çalışmalarımızı Instagram'da <a href="https://www.instagram.com/payidarevent/">@payidarevent</a> hesabımızda görebilirsiniz.</div>`;
const refGetir = async (filtre = "", limit = 60) => {
  if (!sb) return [];
  const url = `${C.supabaseUrl}/rest/v1/referanslar?select=id,baslik,kategori,yer,tarih,kapak_url,ozet&durum=eq.yayinda&order=tarih.desc.nullslast&limit=${limit}` + (filtre ? `&kategori=eq.${encodeURIComponent(filtre)}` : "");
  const r = await fetch(url, { headers: { apikey: C.supabaseAnonKey, Authorization: `Bearer ${C.supabaseAnonKey}` } });
  return r.ok ? r.json() : [];
};
$$("[data-ref-list]").forEach(async kap => {
  const ciz = async kat => {
    try { const l = await refGetir(kat, +(kap.dataset.limit || 60)); kap.innerHTML = l.length ? l.map(refKart).join("") : bos; }
    catch (e) { kap.innerHTML = bos; }
  };
  ciz("");
  const fl = $("[data-ref-filter]");
  fl?.addEventListener("click", e => {
    const b = e.target.closest("[data-kat]"); if (!b) return;
    $$("[data-kat]", fl).forEach(x => x.setAttribute("aria-pressed", String(x === b))); ciz(b.dataset.kat);
  });
});
const det = $("[data-ref-detail]");
if (det) (async () => {
  const id = q.get("id");
  if (!sb || !id) { det.innerHTML = bos; return; }
  try {
    const r = await fetch(`${C.supabaseUrl}/rest/v1/referanslar?select=*&id=eq.${encodeURIComponent(id)}&durum=eq.yayinda`, { headers: { apikey: C.supabaseAnonKey, Authorization: `Bearer ${C.supabaseAnonKey}` } });
    const [x] = r.ok ? await r.json() : [];
    if (!x) { det.innerHTML = bos; return; }
    document.title = `${x.baslik} | Payidar Events`;
    $("[data-ref-title]").textContent = x.baslik;
    $("[data-ref-meta]").textContent = [KAT[x.kategori], x.yer, x.tarih && new Date(x.tarih + "T12:00").toLocaleDateString("tr-TR", { day: "numeric", month: "long", year: "numeric" })].filter(Boolean).join(" · ");
    const gorseller = (x.gorseller || []).map(u => `<img src="${esc(u)}" alt="${esc(x.baslik)}" loading="lazy" style="width:100%;border-radius:18px;margin:0 0 14px">`).join("");
    det.innerHTML = (x.ozet ? `<p style="font-size:18px">${esc(x.ozet)}</p>` : "") + esc(x.icerik || "").split(/\n{2,}/).map(p => `<p>${p.replace(/\n/g, "<br>")}</p>`).join("") + gorseller;
  } catch (e) { det.innerHTML = bos; }
})();

/* --- ekip paneli: yalnızca giriş sayfasında yüklenir --- */
if ($("[data-panel]")) {
  const s = document.createElement("script"); s.src = "/assets/js/panel.js?v=1"; s.defer = true; document.body.appendChild(s);
}
}
