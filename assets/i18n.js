/* ============================================================
   SardIA — Selector de idioma (ES · CAT · EN)
   ------------------------------------------------------------
   Cada idioma es una página estática propia:
     /            castellano (HTML fuente)
     /ca/         catalán  (generado con i18n/build.py)
     /en/         inglés   (generado con i18n/build.py)
   Este script ya no traduce nada en el navegador. Solo:
     1. Inyecta el conmutador ES/CAT/EN en la cabecera; cada botón
        enlaza a la misma página en el otro idioma.
     2. Recuerda la elección en localStorage y, en visitas
        siguientes, lleva a la versión elegida.
     3. En la primera visita a la versión en castellano, si el
        idioma principal del navegador es el catalán, lleva a /ca/.
   Los textos traducidos viven en i18n/translations.json.
   ============================================================ */
(function () {
  "use strict";

  var STORAGE = "sardia_lang";
  var LANGS = ["es", "ca", "en"];
  var LABEL = { es: "ES", ca: "CAT", en: "EN" };

  var page = (document.documentElement.getAttribute("lang") || "es").slice(0, 2).toLowerCase();
  if (LANGS.indexOf(page) < 0) page = "es";

  function fileName() {
    var p = location.pathname.replace(/^\/(ca|en)(\/|$)/, "/");
    var f = p.slice(p.lastIndexOf("/") + 1);
    return f === "index.html" ? "" : f;
  }

  function urlFor(lang) {
    return (lang === "es" ? "/" : "/" + lang + "/") + fileName() + location.search + location.hash;
  }

  function saved() {
    try { return localStorage.getItem(STORAGE); } catch (e) { return null; }
  }

  function remember(lang) {
    try { localStorage.setItem(STORAGE, lang); } catch (e) {}
  }

  function browserIsCatalan() {
    var l = (navigator.languages && navigator.languages[0]) || navigator.language || "";
    return /^ca\b/i.test(l);
  }

  /* ---------- redirección por preferencia ---------- */
  var pref = saved();
  var target = null;
  if (LANGS.indexOf(pref) >= 0) {
    if (pref !== page) target = pref;
  } else if (page === "es" && browserIsCatalan()) {
    target = "ca";
  }
  if (target) {
    location.replace(urlFor(target));
    return;
  }

  /* ---------- conmutador de idioma ---------- */
  function injectCSS() {
    var css =
      ".lang-switch{display:inline-flex;align-items:center;gap:1px;background:var(--surface-2);" +
      "border:1px solid var(--line);border-radius:var(--pill);padding:3px;flex-shrink:0}" +
      ".lang-switch a{display:inline-block;text-decoration:none;" +
      "cursor:pointer;font-family:'Archivo',sans-serif;font-stretch:75%;font-size:.8rem;" +
      "font-weight:700;letter-spacing:.02em;color:var(--text-dim);padding:6px 9px;border-radius:3px;" +
      "line-height:1;transition:color .2s var(--ease),background .2s var(--ease)}" +
      ".lang-switch a:hover{color:var(--text)}" +
      ".lang-switch a[aria-current='true']{background:var(--text);color:var(--bg)}" +
      "@media (max-width:400px){.lang-switch a{padding:10px 8px;letter-spacing:.03em}}";
    var st = document.createElement("style");
    st.setAttribute("data-i18n-style", "1");
    st.textContent = css;
    document.head.appendChild(st);
  }

  function buildSwitch() {
    var host = document.querySelector(".header__cta");
    if (!host) return;
    var wrap = document.createElement("div");
    wrap.className = "lang-switch";
    wrap.setAttribute("role", "group");
    wrap.setAttribute("aria-label", "Idioma / Language");
    LANGS.forEach(function (l) {
      var a = document.createElement("a");
      a.href = urlFor(l);
      a.hreflang = l;
      a.lang = l;
      a.textContent = LABEL[l];
      a.setAttribute("aria-label", LABEL[l]);
      a.setAttribute("aria-current", l === page ? "true" : "false");
      a.addEventListener("click", function () { remember(l); });
      wrap.appendChild(a);
    });
    host.insertBefore(wrap, host.firstChild);
  }

  function init() {
    injectCSS();
    buildSwitch();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
