/* Payidar Limonluk — fon müziği
   Şarkıları limonluk/muzik/ klasörüne MP3 olarak koyup aşağıdaki listeye ekleyin.
   Tarayıcılar sesli otomatik oynatmayı çoğu zaman engeller: sayfa açılınca çalmayı dener,
   engellenirse ziyaretçinin ilk dokunuşunda / tıklamasında başlar. Kapatma tercihi hatırlanır. */
(function () {
  var LISTE = [
    // { src: "muzik/akdeniz-1.mp3", ad: "Akdeniz esintisi" },
  ];
  if (!LISTE.length) return;

  var HEDEF_SES = 0.32, ANAHTAR = "payidar-muzik";
  var kapali = false;
  try { kapali = localStorage.getItem(ANAHTAR) === "kapali"; } catch (e) {}

  var sira = 0, audio = new Audio();
  audio.preload = "auto";
  audio.volume = 0;
  function yukle(i) { sira = (i + LISTE.length) % LISTE.length; audio.src = LISTE[sira].src; btn.title = "Müzik: " + LISTE[sira].ad; }
  audio.addEventListener("ended", function () { yukle(sira + 1); oynat(); });

  var fadeT;
  function sesGecisi(hedef, ms, bitince) {
    clearInterval(fadeT);
    var bas = audio.volume, adim = 0, n = Math.max(1, Math.round(ms / 50));
    fadeT = setInterval(function () {
      adim++;
      audio.volume = Math.min(1, Math.max(0, bas + (hedef - bas) * adim / n));
      if (adim >= n) { clearInterval(fadeT); if (bitince) bitince(); }
    }, 50);
  }
  function oynat() {
    var p = audio.play();
    if (p && p.then) {
      p.then(function () { durum(true); sesGecisi(HEDEF_SES, 2200); })
       .catch(function () { durum(false); ilkDokunusuBekle(); });
    }
  }
  function durdur() { sesGecisi(0, 500, function () { audio.pause(); }); durum(false); }

  var bekliyor = false;
  function ilkDokunusuBekle() {
    if (bekliyor || kapali) return;
    bekliyor = true;
    var bir = function (e) {
      if (e.target && e.target.closest && e.target.closest(".pl-muzik")) return;
      ["pointerdown", "keydown", "touchend"].forEach(function (t) { removeEventListener(t, bir, true); });
      bekliyor = false;
      if (!kapali) oynat();
    };
    ["pointerdown", "keydown", "touchend"].forEach(function (t) { addEventListener(t, bir, true); });
  }

  var css = document.createElement("style");
  css.textContent =
    ".pl-muzik{position:fixed;left:max(16px,env(safe-area-inset-left));bottom:max(16px,env(safe-area-inset-bottom));z-index:45;" +
    "display:flex;align-items:center;gap:10px;height:48px;padding:0 16px 0 6px;border-radius:999px;border:1px solid rgba(255,255,255,.35);" +
    "background:rgba(14,30,66,.88);backdrop-filter:blur(12px);color:#fff;font:600 13px/1 Inter,system-ui,sans-serif;cursor:pointer;" +
    "box-shadow:0 14px 30px -14px rgba(3,14,40,.7)}" +
    ".pl-muzik i{width:36px;height:36px;border-radius:50%;background:#F2C81B;display:grid;place-items:center}" +
    ".pl-muzik .bar{display:flex;gap:2px;align-items:flex-end;height:14px}" +
    ".pl-muzik .bar b{width:3px;height:4px;border-radius:2px;background:#123A8C}" +
    ".pl-muzik.on .bar b{animation:plb 1s ease-in-out infinite}" +
    ".pl-muzik.on .bar b:nth-child(2){animation-delay:.2s}.pl-muzik.on .bar b:nth-child(3){animation-delay:.4s}" +
    "@keyframes plb{50%{height:14px}}" +
    "@media (prefers-reduced-motion:reduce){.pl-muzik.on .bar b{animation:none;height:10px}}" +
    "@media (max-width:620px){.pl-muzik span{display:none}.pl-muzik{padding:0 6px}}";
  document.head.appendChild(css);

  var btn = document.createElement("button");
  btn.type = "button";
  btn.className = "pl-muzik";
  btn.innerHTML = '<i><span class="bar"><b></b><b></b><b></b></span></i><span>Müzik kapalı</span>';
  document.body.appendChild(btn);
  function durum(acik) {
    btn.classList.toggle("on", acik);
    btn.setAttribute("aria-pressed", acik ? "true" : "false");
    btn.querySelector("span:last-child").textContent = acik ? "Müzik açık" : "Müzik kapalı";
  }
  btn.addEventListener("click", function () {
    if (audio.paused) {
      kapali = false; try { localStorage.removeItem(ANAHTAR); } catch (e) {}
      oynat();
    } else {
      kapali = true; try { localStorage.setItem(ANAHTAR, "kapali"); } catch (e) {}
      durdur();
    }
  });
  document.addEventListener("visibilitychange", function () {
    if (document.hidden && !audio.paused) audio.pause();
    else if (!document.hidden && !kapali && audio.src && btn.classList.contains("on")) audio.play().catch(function () {});
  });

  yukle(0);
  durum(false);
  if (!kapali) oynat();
})();
