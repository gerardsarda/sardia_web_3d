/* Botón flotante de WhatsApp.
   Abre un chat con un saludo en el idioma de la página: el webhook del ERP
   solo atiende los chats que llegan con ese texto «(desde la web)».

   Oculto mientras se prueba: se muestra con ?wa=1 (se recuerda en la sesión).
   Para publicarlo, poner WA_VISIBLE = true. */
(function () {
  "use strict";

  var WA_VISIBLE = false;
  // Número de prueba de Meta. Cambiar por el número real de SardIA al pasar a producción.
  var WA_NUMERO = "15551825840";

  var SALUDO = {
    es: "Hola SardIA 👋 (desde la web) ",
    ca: "Hola SardIA 👋 (des del web) ",
    en: "Hi SardIA 👋 (from the website) "
  };
  var ETIQUETA = {
    es: "Escríbenos por WhatsApp",
    ca: "Escriu-nos per WhatsApp",
    en: "Message us on WhatsApp"
  };

  function visible() {
    if (WA_VISIBLE) return true;
    try {
      if (/[?&]wa=1\b/.test(location.search)) sessionStorage.setItem("sardia_wa", "1");
      return sessionStorage.getItem("sardia_wa") === "1";
    } catch (e) {
      return /[?&]wa=1\b/.test(location.search);
    }
  }

  function idioma() {
    var l = (document.documentElement.getAttribute("lang") || "es").slice(0, 2);
    return SALUDO[l] ? l : "es";
  }

  function enlace() {
    return "https://wa.me/" + WA_NUMERO + "?text=" + encodeURIComponent(SALUDO[idioma()]);
  }

  function init() {
    if (!visible()) return;

    var css = document.createElement("style");
    css.textContent =
      ".wa-btn{position:fixed;right:20px;bottom:20px;z-index:40;width:56px;height:56px;border-radius:50%;" +
      "display:flex;align-items:center;justify-content:center;background:#25D366;color:#fff;" +
      "box-shadow:0 8px 24px -6px rgba(0,0,0,.45);transition:transform .2s cubic-bezier(.2,.8,.2,1)}" +
      ".wa-btn:hover{transform:scale(1.06)}.wa-btn:active{transform:scale(.96)}" +
      ".wa-btn:focus-visible{outline:2px solid #fff;outline-offset:3px}" +
      ".wa-btn svg{width:30px;height:30px}" +
      "@media (max-width:600px){.wa-btn{right:14px;bottom:14px;width:52px;height:52px}}" +
      "@media (prefers-reduced-motion:reduce){.wa-btn{transition:none}}";
    document.head.appendChild(css);

    var a = document.createElement("a");
    a.className = "wa-btn";
    a.setAttribute("data-umami-event", "click-whatsapp");
    a.target = "_blank";
    a.rel = "noopener";
    a.innerHTML =
      '<svg viewBox="0 0 32 32" aria-hidden="true" fill="currentColor"><path d="M16 3C8.8 3 3 8.7 3 15.8c0 2.5.7 4.9 2 7L3 29l6.4-2c2 1.1 4.3 1.7 6.6 1.7 7.2 0 13-5.7 13-12.8S23.2 3 16 3zm0 23.4c-2.1 0-4.1-.6-5.9-1.7l-.4-.2-3.8 1.2 1.2-3.7-.3-.4c-1.2-1.8-1.8-3.8-1.8-5.9C5 10 9.9 5.2 16 5.2S27 10 27 15.9 22.1 26.4 16 26.4zm6-7.8c-.3-.2-1.9-.9-2.2-1-.3-.1-.5-.2-.7.2-.2.3-.8 1-1 1.2-.2.2-.4.2-.7.1-.3-.2-1.4-.5-2.6-1.6-1-.9-1.6-1.9-1.8-2.2-.2-.3 0-.5.1-.7l.5-.6c.2-.2.2-.3.3-.6.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.6.1-.9.4-.3.3-1.2 1.1-1.2 2.8s1.2 3.2 1.4 3.4c.2.2 2.4 3.6 5.8 5 .8.4 1.4.6 1.9.7.8.3 1.6.2 2.2.1.7-.1 1.9-.8 2.2-1.5.3-.7.3-1.4.2-1.5-.1-.2-.3-.3-.6-.4z"/></svg>';

    function actualizar() {
      a.href = enlace();
      a.setAttribute("aria-label", ETIQUETA[idioma()]);
      a.title = ETIQUETA[idioma()];
    }
    actualizar();
    // El idioma puede cambiar con el selector: se recalcula al pasar o pulsar.
    a.addEventListener("pointerenter", actualizar);
    a.addEventListener("focus", actualizar);
    a.addEventListener("click", actualizar);

    document.body.appendChild(a);
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
