/* Payidar Events — ekip paneli: giriş, referans paylaşımı, onay, talepler (Supabase) */
{
const C = window.PAYIDAR || {};
const kok = document.querySelector("[data-panel]");
const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const KAT = { aile: "Doğum günü ve aile", dugun: "Söz · nişan · kına · düğün", ozel: "Özel davet", kurumsal: "Kurumsal ve açılış" };
const DURUM = { beklemede: "Onay bekliyor", yayinda: "Yayında", reddedildi: "Reddedildi", taslak: "Taslak" };
const TDURUM = ["yeni", "arandı", "teklif verildi", "kazanıldı", "kaybedildi"];

if (!C.supabaseUrl || !C.supabaseAnonKey) {
  kok.innerHTML = `<div class="panel" style="max-width:720px"><h2 style="font-size:26px">Panel kurulumu bekleniyor</h2>
  <p class="lead" style="margin-top:10px">Giriş ve paylaşım sistemi Supabase ile çalışır. <code>assets/js/config.js</code> dosyasına proje adresini ve anahtarını ekleyince bu sayfa giriş ekranına dönüşür. Adımlar: <code>kaynak/KURULUM.md</code>.</p></div>`;
} else {
  const s = document.createElement("script");
  s.src = "/assets/vendor/supabase/supabase.js"; /* @supabase/supabase-js 2.45.4, sitede barındırılır */
  s.onload = basla; s.onerror = () => kok.innerHTML = `<div class="empty">Bağlantı kurulamadı. Sayfayı yenileyin.</div>`;
  document.head.appendChild(s);
}

function basla() {
  const sb = window.supabase.createClient(C.supabaseUrl, C.supabaseAnonKey);
  let kullanici = null, profil = null;

  sb.auth.onAuthStateChange(async (olay, oturum) => {
    if (olay === "PASSWORD_RECOVERY") return yeniSifre();
    kullanici = oturum?.user || null;
    if (kullanici) { await profilYukle(); panel(); } else giris();
  });

  async function profilYukle() {
    const { data } = await sb.from("profiller").select("*").eq("id", kullanici.id).maybeSingle();
    profil = data || { ad: kullanici.email, rol: "editor" };
  }

  function giris(mesaj = "") {
    kok.innerHTML = `<form class="form" id="girisF" style="max-width:460px"><h3>Giriş yapın</h3><p class="fdesc">Hesabınız yöneticimiz tarafından açılır.</p>
      <label class="f"><span>E-posta</span><input name="eposta" type="email" autocomplete="username" required></label>
      <label class="f"><span>Şifre</span><input name="sifre" type="password" autocomplete="current-password" required></label>
      <button class="btn big" type="submit">Giriş yap</button>
      <button class="btn ghost" type="button" id="unuttum">Şifremi unuttum</button>
      <p class="fout ${mesaj ? "err" : ""}" role="status">${esc(mesaj)}</p></form>`;
    const f = kok.querySelector("#girisF"), out = f.querySelector(".fout");
    f.addEventListener("submit", async e => {
      e.preventDefault(); out.className = "fout"; out.textContent = "Giriş yapılıyor…";
      const { error } = await sb.auth.signInWithPassword({ email: f.eposta.value.trim(), password: f.sifre.value });
      if (error) { out.className = "fout err"; out.textContent = "E-posta ya da şifre hatalı."; }
    });
    f.querySelector("#unuttum").addEventListener("click", async () => {
      if (!f.eposta.value) { out.className = "fout err"; out.textContent = "Önce e-posta adresinizi yazın."; f.eposta.focus(); return; }
      await sb.auth.resetPasswordForEmail(f.eposta.value.trim(), { redirectTo: location.origin + "/events/giris/" });
      out.className = "fout ok"; out.textContent = "Şifre yenileme bağlantısı e-postanıza gönderildi.";
    });
  }

  function yeniSifre() {
    kok.innerHTML = `<form class="form" id="sifreF" style="max-width:460px"><h3>Yeni şifre belirleyin</h3>
      <label class="f"><span>Yeni şifre (en az 8 karakter)</span><input name="sifre" type="password" minlength="8" autocomplete="new-password" required></label>
      <button class="btn big" type="submit">Kaydet</button><p class="fout" role="status"></p></form>`;
    const f = kok.querySelector("#sifreF");
    f.addEventListener("submit", async e => {
      e.preventDefault();
      const { error } = await sb.auth.updateUser({ password: f.sifre.value });
      f.querySelector(".fout").textContent = error ? "Kaydedilemedi: " + error.message : "Şifreniz güncellendi.";
      if (!error) setTimeout(() => location.reload(), 1200);
    });
  }

  function panel() {
    const admin = profil.rol === "admin";
    const sekmeler = [["yeni", "Yeni paylaşım"], ["benim", "Paylaşımlarım"]].concat(admin ? [["onay", "Onay bekleyenler"], ["talepler", "Talepler"]] : []);
    kok.innerHTML = `<div class="ohead"><div><h2 class="oh">Merhaba, ${esc(profil.ad || kullanici.email)}</h2><p>${admin ? "Yönetici" : "Ekip üyesi"} · ${esc(kullanici.email)}</p></div>
      <button class="btn ghost" type="button" id="cikis">Çıkış</button></div>
      <div class="ftabs" role="tablist">${sekmeler.map(([k, t], i) => `<button class="chip" type="button" data-s="${k}" aria-pressed="${i === 0}">${t}</button>`).join("")}</div>
      <div id="alan"></div>`;
    kok.querySelector("#cikis").onclick = () => sb.auth.signOut();
    kok.querySelectorAll("[data-s]").forEach(b => b.onclick = () => {
      kok.querySelectorAll("[data-s]").forEach(x => x.setAttribute("aria-pressed", String(x === b))); goster(b.dataset.s);
    });
    goster("yeni");
  }
  const alan = () => kok.querySelector("#alan");
  const goster = k => ({ yeni: yeniPaylasim, benim: paylasimlarim, onay: onayBekleyen, talepler })[k]();

  /* görseli tarayıcıda küçült: en uzun kenar 2400 px, WebP (vitrinde net görünsün) */
  const kucult = dosya => new Promise((ok, red) => {
    const img = new Image(); const url = URL.createObjectURL(dosya);
    img.onload = () => {
      const o = Math.min(1, 2400 / Math.max(img.width, img.height));
      const c = document.createElement("canvas"); c.width = Math.round(img.width * o); c.height = Math.round(img.height * o);
      c.getContext("2d").drawImage(img, 0, 0, c.width, c.height); URL.revokeObjectURL(url);
      c.toBlob(b => b ? ok(b) : red(new Error("dönüştürülemedi")), "image/webp", 0.86);
    };
    img.onerror = () => red(new Error("görsel okunamadı")); img.src = url;
  });

  function yeniPaylasim() {
    const admin = profil.rol === "admin";
    alan().innerHTML = `<form class="form" id="refF" style="max-width:860px"><h3>Çalışma paylaş</h3><p class="fdesc">${admin ? "Yönetici olarak doğrudan yayınlayabilirsiniz." : "Paylaşımınız yönetici onayından sonra sitede görünür."}</p>
      <div class="fgrid">
      <label class="f full"><span>Başlık <span class="req">*</span></span><input name="baslik" required maxlength="120" placeholder="Örn: Ela'nın orman temalı 5. yaş günü"></label>
      <label class="f"><span>Kategori <span class="req">*</span></span><select name="kategori" required>${Object.entries(KAT).map(([k, t]) => `<option value="${k}">${t}</option>`).join("")}</select></label>
      <label class="f"><span>Tarih</span><input name="tarih" type="date"></label>
      <label class="f full"><span>Yer</span><input name="yer" maxlength="120" placeholder="Örn: Payidar Limonluk, Karaköprü"></label>
      <label class="f full"><span>Kısa özet</span><input name="ozet" maxlength="220" placeholder="Bir cümleyle bu organizasyon"></label>
      <label class="f full"><span>Hikâye</span><textarea name="icerik" placeholder="Konsept, renkler, kurulum, kullanılan ürünler…"></textarea></label>
      <label class="f full"><span>Görseller <span class="req">*</span></span><input name="gorsel" type="file" accept="image/*" multiple required><span class="hint">En fazla 12 görsel. İlk görsel kapak olur; görseller otomatik küçültülür.</span></label>
      ${admin ? `<fieldset class="f full"><legend>Durum</legend><div class="opts"><label><input type="radio" name="durum" value="yayinda" checked>Hemen yayınla</label><label><input type="radio" name="durum" value="beklemede">Taslak olarak beklet</label></div></fieldset>
      <label class="f full chk"><input type="checkbox" name="vitrin"><span>Ana sayfa vitrininde göster (kapak görseli en az 1600 px genişlikte olmalı)</span></label>` : ""}
      </div><div class="refgrid" id="onizle"></div>
      <label class="consent"><input type="checkbox" required><span>Görsellerde yer alan kişilerden paylaşım için izin alındığını onaylıyorum.</span></label>
      <button class="btn big" type="submit">Paylaş</button><p class="fout" role="status"></p></form>`;
    const f = alan().querySelector("#refF"), out = f.querySelector(".fout");
    f.gorsel.onchange = () => {
      f.querySelector("#onizle").innerHTML = [...f.gorsel.files].slice(0, 12).map(d => `<div class="ref"><div class="m"><img src="${URL.createObjectURL(d)}" alt=""></div></div>`).join("");
    };
    f.addEventListener("submit", async e => {
      e.preventDefault();
      if (!f.checkValidity()) { out.className = "fout err"; out.textContent = "Lütfen zorunlu alanları doldurun."; return; }
      const dosyalar = [...f.gorsel.files].slice(0, 12);
      const btn = f.querySelector("button[type=submit]"); btn.disabled = true;
      try {
        const urller = [];
        for (let i = 0; i < dosyalar.length; i++) {
          out.className = "fout"; out.textContent = `Görsel yükleniyor: ${i + 1} / ${dosyalar.length}`;
          const blob = await kucult(dosyalar[i]);
          const yol = `${kullanici.id}/${Date.now()}-${i}.webp`;
          const { error } = await sb.storage.from("referanslar").upload(yol, blob, { contentType: "image/webp", upsert: false });
          if (error) throw error;
          urller.push(sb.storage.from("referanslar").getPublicUrl(yol).data.publicUrl);
        }
        const durum = admin ? (f.durum?.value || "yayinda") : "beklemede";
        const { error } = await sb.from("referanslar").insert({
          baslik: f.baslik.value.trim(), kategori: f.kategori.value, tarih: f.tarih.value || null, yer: f.yer.value.trim(),
          ozet: f.ozet.value.trim(), icerik: f.icerik.value.trim(), kapak_url: urller[0], gorseller: urller, durum, vitrin: admin ? !!f.vitrin?.checked : false, yazar_id: kullanici.id
        });
        if (error) throw error;
        out.className = "fout ok"; out.textContent = durum === "yayinda" ? "Yayınlandı." : "Gönderildi; onaydan sonra yayınlanacak.";
        f.reset(); f.querySelector("#onizle").innerHTML = "";
      } catch (err) { out.className = "fout err"; out.textContent = "Kaydedilemedi: " + (err.message || err); }
      btn.disabled = false;
    });
  }

  const satir = (r, butonlar) => `<div class="ref"><div class="m">${r.kapak_url ? `<img src="${esc(r.kapak_url)}" alt="" loading="lazy">` : ""}</div>
    <div class="b"><span class="k">${esc(DURUM[r.durum] || r.durum)}</span><h3>${esc(r.baslik)}</h3><p>${esc(KAT[r.kategori] || "")}${r.tarih ? " · " + esc(r.tarih) : ""}</p>
    <div style="display:flex;gap:8px;flex-wrap:wrap;margin-top:8px">${butonlar}</div></div></div>`;

  async function paylasimlarim() {
    alan().innerHTML = `<div class="empty">Yükleniyor…</div>`;
    const { data = [] } = await sb.from("referanslar").select("*").eq("yazar_id", kullanici.id).order("created_at", { ascending: false });
    alan().innerHTML = data.length ? `<div class="refgrid">${data.map(r => satir(r,
      `${r.durum === "yayinda" ? `<a class="btn ghost" href="/events/referanslar/calisma/?id=${r.id}">Görüntüle</a>` : ""}<button class="btn ghost" type="button" data-sil="${r.id}">Sil</button>`)).join("")}</div>`
      : `<div class="empty">Henüz paylaşımınız yok.</div>`;
    alan().querySelectorAll("[data-sil]").forEach(b => b.onclick = async () => {
      if (b.dataset.onay !== "1") { b.dataset.onay = "1"; b.textContent = "Emin misiniz? Tekrar basın"; return; }
      await sb.from("referanslar").delete().eq("id", b.dataset.sil); paylasimlarim();
    });
  }

  async function onayBekleyen() {
    alan().innerHTML = `<div class="empty">Yükleniyor…</div>`;
    const { data = [] } = await sb.from("referanslar").select("*").eq("durum", "beklemede").order("created_at");
    alan().innerHTML = data.length ? `<div class="refgrid">${data.map(r => satir(r,
      `<button class="btn" type="button" data-d="yayinda" data-id="${r.id}">Yayınla</button><button class="btn ghost" type="button" data-d="reddedildi" data-id="${r.id}">Reddet</button>`)).join("")}</div>`
      : `<div class="empty">Onay bekleyen paylaşım yok.</div>`;
    alan().querySelectorAll("[data-d]").forEach(b => b.onclick = async () => {
      await sb.from("referanslar").update({ durum: b.dataset.d }).eq("id", b.dataset.id); onayBekleyen();
    });
  }

  async function talepler() {
    alan().innerHTML = `<div class="empty">Yükleniyor…</div>`;
    const { data = [], error } = await sb.from("talepler").select("*").order("created_at", { ascending: false }).limit(300);
    if (error) { alan().innerHTML = `<div class="empty">Talepler okunamadı: ${esc(error.message)}</div>`; return; }
    const csv = () => {
      const b = ["tarih", "form", "ad", "telefon", "eposta", "firma", "durum", "kaynak", "detay"];
      const q = v => `"${String(v ?? "").replace(/"/g, '""')}"`;
      return [b.join(";")].concat(data.map(t => [t.created_at, t.form_turu, t.ad, t.telefon, t.eposta, t.firma, t.durum,
        JSON.stringify(t.kaynak || {}), JSON.stringify(t.veri || {})].map(q).join(";"))).join("\n");
    };
    alan().innerHTML = `<div class="ohead"><p>${data.length} talep · en yeni üstte</p><button class="btn ghost" type="button" id="csv">CSV olarak kopyala</button></div>
      <div style="display:grid;gap:10px">${data.map(t => `<details class="panel" style="padding:16px 18px"><summary style="cursor:pointer;display:flex;gap:12px;flex-wrap:wrap;align-items:center;list-style:none">
        <b style="font-family:var(--serif)">${esc(t.ad || t.firma || "—")}</b><span class="chip" style="padding:6px 10px">${esc(t.form_turu)}</span>
        <span style="color:var(--mute);font-size:13px">${new Date(t.created_at).toLocaleString("tr-TR")}</span>
        <a href="tel:${esc(t.telefon)}" style="margin-inline-start:auto">${esc(t.telefon)}</a>
        <select data-t="${t.id}" aria-label="Durum" style="min-height:36px;border-radius:9px;background:#0b0a08;color:var(--ink);border:1px solid var(--line)">${TDURUM.map(d => `<option ${d === t.durum ? "selected" : ""}>${d}</option>`).join("")}</select></summary>
        <div style="margin-top:12px;display:grid;gap:4px;font-size:14px;color:#d3ccbb">${Object.entries(t.veri || {}).filter(([k]) => !["kvkk", "website"].includes(k)).map(([k, v]) => `<div><span style="color:var(--mute)">${esc(k)}:</span> ${esc(Array.isArray(v) ? v.join(", ") : v)}</div>`).join("")}
        ${t.kaynak && Object.keys(t.kaynak).length ? `<div><span style="color:var(--mute)">kampanya:</span> ${esc(JSON.stringify(t.kaynak))}</div>` : ""}<div><span style="color:var(--mute)">sayfa:</span> ${esc(t.sayfa)}</div></div></details>`).join("")}</div>`;
    alan().querySelector("#csv").onclick = async e => { try { await navigator.clipboard.writeText(csv()); e.target.textContent = "Kopyalandı"; } catch (er) { e.target.textContent = "Kopyalanamadı"; } };
    alan().querySelectorAll("[data-t]").forEach(s => { s.onclick = e => e.stopPropagation(); s.onchange = async () => { await sb.from("talepler").update({ durum: s.value }).eq("id", s.dataset.t); }; });
  }
}
}
