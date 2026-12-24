/* Roura Consulting · web. Lo genera _fuente/build.py (la configuración está en _fuente/contenido.py). */
(function () {
  "use strict";
  var CONFIG = {"ga": "G-7KHDB3LSTW", "altas": "https://nkwtmxppztvunrphwnpx.supabase.co/rest/v1/rpc/alta_novedades", "altas_key": "sb_publishable_DAOQTLYNxgG2OiHoo9Y0ZQ_k9hnYSXj", "endpoint": ""};
  var lang = document.documentElement.lang === "en" ? "en" : "es";
  var T = {
    es: {
      sending: "Enviando…",
      ok_contact_h: "Recibido. Gracias.",
      ok_contact_p: "Te responderemos en un máximo de 2 días laborables desde hola@rouraconsulting.es. Si es urgente, escribe directamente a ese correo.",
      ok_news_h: "Apuntado.",
      ok_news_p: "Recibirás como mucho un correo a la semana. Mientras tanto, llévate la checklist del art. 30:",
      mail_h: "Se ha abierto tu correo.",
      mail_p: "Revisa el mensaje que hemos preparado y pulsa enviar. Si no se ha abierto, escríbenos a hola@rouraconsulting.es.",
      subj_contact: "Contacto desde la web",
      gift: "Descargar la checklist (PDF)", gift_url: "/checklist-art-30-dora-proveedores.pdf",
      subj_news: "Alta en las novedades DORA",
      menu: "Menú", close: "Cerrar",
      labels: { nombre: "Nombre", email: "Email", empresa: "Empresa", cargo: "Cargo", tipo_empresa: "Tipo de empresa", necesidad: "Qué necesitas", plazo: "Plazo", mensaje: "Mensaje", llamada: "Quiere llamada de 30 min", novedades: "Quiere recibir novedades", privacidad: "Acepta la política de privacidad" }
    },
    en: {
      sending: "Sending…",
      ok_contact_h: "Received. Thank you.",
      ok_contact_p: "We will reply within 2 working days from hola@rouraconsulting.es. If it is urgent, email that address directly.",
      ok_news_h: "You're in.",
      ok_news_p: "You will get one email a week at most. In the meantime, take the Article 30 checklist:",
      mail_h: "Your email app has opened.",
      mail_p: "Check the message we prepared and press send. If nothing opened, write to hola@rouraconsulting.es.",
      subj_contact: "Website enquiry",
      gift: "Get the checklist", gift_url: "/en/dora-article-30-checklist/",
      subj_news: "DORA updates sign-up",
      menu: "Menu", close: "Close",
      labels: { nombre: "Name", email: "Email", empresa: "Company", cargo: "Role", tipo_empresa: "Company type", necesidad: "What you need", plazo: "Deadline", mensaje: "Message", llamada: "Wants a 30-min call", novedades: "Wants updates", privacidad: "Accepts the privacy policy" }
    }
  }[lang];

  /* Cabecera: filete al hacer scroll; en artículos, barra de lectura */
  var hd = document.querySelector(".hd");
  var bar = document.querySelector(".progress span");
  var reading = document.querySelector("[data-read]");
  var ticking = false;
  function paint() {
    ticking = false;
    if (hd) hd.classList.toggle("is-scrolled", window.scrollY > 8);
    if (bar && reading) {
      var r = reading.getBoundingClientRect();
      var total = r.height - window.innerHeight * 0.6;
      var done = total > 0 ? (window.innerHeight * 0.4 - r.top) / total : 0;
      bar.style.transform = "scaleX(" + Math.max(0, Math.min(1, done)).toFixed(4) + ")";
    }
  }
  function onScroll() { if (!ticking) { ticking = true; window.requestAnimationFrame(paint); } }
  window.addEventListener("scroll", onScroll, { passive: true });
  window.addEventListener("resize", onScroll);
  paint();

  /* Calendario y cifras: se dibujan cuando entran en pantalla */
  var drawn = document.querySelectorAll(".gantt, .kpis");
  if ("IntersectionObserver" in window) {
    var io2 = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add("is-in"); io2.unobserve(en.target); } });
    }, { threshold: 0.35 });
    drawn.forEach(function (el) { io2.observe(el); });
  } else {
    drawn.forEach(function (el) { el.classList.add("is-in"); });
  }

  /* Menú en móvil */
  var toggle = document.querySelector(".menu-btn");
  var nav = document.getElementById("menu");
  function setMenu(open) {
    document.body.classList.toggle("menu-open", open);
    if (toggle) {
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
      var l = toggle.querySelector(".lbl"); if (l) l.textContent = open ? T.close : T.menu;
    }
    if (open && nav) { var first = nav.querySelector("a"); if (first) first.focus({ preventScroll: true }); }
  }
  if (toggle && nav) {
    toggle.addEventListener("click", function () { setMenu(!document.body.classList.contains("menu-open")); });
    nav.addEventListener("click", function (e) { if (e.target.closest("a")) setMenu(false); });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && document.body.classList.contains("menu-open")) { setMenu(false); toggle.focus(); }
    });
    window.addEventListener("resize", function () { if (window.innerWidth > 1020) setMenu(false); });
  }

  /* Índices con el apartado activo (servicios y artículos) */
  document.querySelectorAll("[data-spy]").forEach(function (toc) {
    var links = Array.prototype.slice.call(toc.querySelectorAll("a[href^='#']"));
    var targets = links.map(function (a) { return document.getElementById(a.getAttribute("href").slice(1)); }).filter(Boolean);
    if (!("IntersectionObserver" in window) || !targets.length) return;
    var current = null, visible = {};
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { visible[en.target.id] = en.isIntersecting; });
      for (var i = 0; i < targets.length; i++) { if (visible[targets[i].id]) { current = targets[i].id; break; } }
      links.forEach(function (a) { a.setAttribute("aria-current", a.getAttribute("href") === "#" + current ? "true" : "false"); });
    }, { rootMargin: "-25% 0px -65% 0px" });
    targets.forEach(function (t) { io.observe(t); });
  });

  /* Consentimiento de cookies y Google Analytics (solo si se acepta) */
  var KEY = "rc_consent_v1";
  var MAX_AGE = 365 * 24 * 3600 * 1000;
  window.dataLayer = window.dataLayer || [];
  function gtag() { window.dataLayer.push(arguments); }
  window.gtag = gtag;
  gtag("consent", "default", { ad_storage: "denied", ad_user_data: "denied", ad_personalization: "denied", analytics_storage: "denied" });
  var gaLoaded = false;

  function readConsent() {
    try {
      var v = localStorage.getItem(KEY);
      if (!v) return null;
      var p = v.split("|");
      if (Date.now() - (+p[1] || 0) > MAX_AGE) return null;
      return p[0];
    } catch (e) { return null; }
  }
  function saveConsent(v) { try { localStorage.setItem(KEY, v + "|" + Date.now()); } catch (e) {} }
  function loadGA() {
    if (gaLoaded || !CONFIG.ga) return;
    gaLoaded = true;
    gtag("consent", "update", { analytics_storage: "granted" });
    var s = document.createElement("script");
    s.async = true;
    s.src = "https://www.googletagmanager.com/gtag/js?id=" + encodeURIComponent(CONFIG.ga);
    document.head.appendChild(s);
    gtag("js", new Date());
    gtag("config", CONFIG.ga);
  }
  function removeGACookies() {
    var host = location.hostname.replace(/^www\./, "");
    document.cookie.split(";").forEach(function (c) {
      var name = c.split("=")[0].trim();
      if (name.indexOf("_ga") === 0) {
        ["", host, "." + host].forEach(function (d) {
          document.cookie = name + "=; Max-Age=0; path=/" + (d ? "; domain=" + d : "");
        });
      }
    });
  }
  var banner = document.getElementById("cookie-banner");
  function showBanner() { if (banner && CONFIG.ga) banner.hidden = false; }
  function hideBanner() { if (banner) banner.hidden = true; }
  var consent = readConsent();
  if (consent === "granted") loadGA();
  else if (!consent) showBanner();

  function track(name, params) { if (gaLoaded) gtag("event", name, params || {}); }

  document.addEventListener("click", function (e) {
    var c = e.target.closest("[data-consent]");
    if (c) {
      var v = c.getAttribute("data-consent");
      saveConsent(v);
      hideBanner();
      if (v === "granted") loadGA();
      else { gtag("consent", "update", { analytics_storage: "denied" }); removeGACookies(); }
      return;
    }
    if (e.target.closest("[data-cookie-settings]")) { e.preventDefault(); if (banner) { banner.hidden = false; var b = banner.querySelector("button"); if (b) b.focus(); } return; }
    var t = e.target.closest("[data-track]");
    if (t) track(t.getAttribute("data-track"), { link_url: t.href || "", page_path: location.pathname });
  });

  /* Formularios: las altas al correo semanal van a Supabase; el contacto, a Notion (vía Zapier) o, si aún no hay conexión, abre el correo */
  var params = new URLSearchParams(location.search);
  document.querySelectorAll("form[data-form]").forEach(function (form) {
    var kind = form.getAttribute("data-form");
    if (params.get("motivo") === "llamada" && form.elements.llamada) form.elements.llamada.checked = true;
    var start = Date.now();
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (form.elements.website && form.elements.website.value) return;
      if (Date.now() - start < 2500) return;
      if (!form.checkValidity()) { form.reportValidity(); return; }
      var data = { tipo: kind, idioma: lang, pagina: location.pathname };
      Array.prototype.forEach.call(form.elements, function (el) {
        if (!el.name || el.name === "website") return;
        if (el.type === "checkbox") data[el.name] = el.checked ? "sí" : "no";
        else if (el.value) data[el.name] = el.value.trim();
      });
      var btn = form.querySelector("button[type=submit]");
      var msg = form.parentNode.querySelector(".form-msg");
      var okH = kind === "novedades" ? T.ok_news_h : T.ok_contact_h;
      var okP = kind === "novedades" ? T.ok_news_p : T.ok_contact_p;

      function finish(h, p) {
        if (msg) { msg.querySelector("h3").textContent = h; msg.querySelector("p").textContent = p; msg.classList.add("show"); }
        form.hidden = true;
        if (msg) msg.scrollIntoView({ behavior: "smooth", block: "center" });
      }
      function viaEmail() {
        var lines = [];
        Object.keys(T.labels).forEach(function (k) { if (data[k]) lines.push(T.labels[k] + ": " + data[k]); });
        var subject = (kind === "novedades" ? T.subj_news : T.subj_contact) + (data.empresa ? " · " + data.empresa : "");
        location.href = "mailto:hola@rouraconsulting.es?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(lines.join("\n"));
        finish(T.mail_h, T.mail_p);
      }
      if (kind === "novedades" && CONFIG.altas) {
        if (btn) { btn.disabled = true; btn.dataset.label = btn.textContent; btn.textContent = T.sending; }
        var utm = ["utm_source", "utm_medium", "utm_campaign", "utm_content"].map(function (k) { return params.get(k) || ""; });
        fetch(CONFIG.altas, {
          method: "POST",
          headers: { "Content-Type": "application/json", apikey: CONFIG.altas_key },
          body: JSON.stringify({
            p_email: data.email, p_idioma: lang, p_origen: data.origen || "", p_pagina: location.pathname,
            p_campana: utm.join("") ? utm.join("|") : null,
            p_consentimiento: form.querySelector("input[name=novedades]").parentNode.textContent.trim()
          })
        }).then(function (r) {
          if (!r.ok) throw new Error(r.status);
          track("generate_lead", { form_type: kind, form_origin: data.origen || "" });
          finish(okH, okP);
          if (msg) {
            var g = document.createElement("a");
            g.className = "lk"; g.href = T.gift_url; g.textContent = T.gift;
            g.addEventListener("click", function () { track("download_checklist", { page_path: location.pathname }); });
            msg.appendChild(g);
          }
        }).catch(function () {
          if (btn) { btn.disabled = false; btn.textContent = btn.dataset.label; }
          viaEmail();
        });
        return;
      }
      track("generate_lead", { form_type: kind });
      if (!CONFIG.endpoint) { viaEmail(); return; }
      if (btn) { btn.disabled = true; btn.dataset.label = btn.textContent; btn.textContent = T.sending; }
      fetch(CONFIG.endpoint, { method: "POST", mode: "no-cors", body: new URLSearchParams(data) })
        .then(function () { finish(okH, okP); })
        .catch(function () { if (btn) { btn.disabled = false; btn.textContent = btn.dataset.label; } viaEmail(); });
    });
  });
})();
