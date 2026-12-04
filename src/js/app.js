/* Personal website — behaviour.
   Modules: LanguageSwitcher, MobileMenu, ContactForm, Reveal (see docs/diagrams/class.mmd).
   Rule: text from the dictionary is always inserted with textContent, never innerHTML. */
(function () {
  "use strict";

  var SUPPORTED = ["kk", "ru", "en"];
  var FALLBACK = "en";
  var STORAGE_KEY = "lang";
  var dict = window.I18N || {};

  document.documentElement.classList.add("js");

  /* ---------- storage helpers (localStorage can throw in private mode) ---------- */
  function readSaved() {
    try { return window.localStorage.getItem(STORAGE_KEY); } catch (e) { return null; }
  }
  function save(lang) {
    try { window.localStorage.setItem(STORAGE_KEY, lang); } catch (e) { /* ignore */ }
  }

  /* ---------- LanguageSwitcher ---------- */
  var current = FALLBACK;

  function t(key, lang) {
    var table = dict[lang || current] || {};
    if (Object.prototype.hasOwnProperty.call(table, key)) return table[key];
    var fb = dict[FALLBACK] || {};
    return Object.prototype.hasOwnProperty.call(fb, key) ? fb[key] : null;
  }

  function detectInitial() {
    var fromUrl = null;
    try { fromUrl = new URLSearchParams(window.location.search).get("lang"); } catch (e) { /* old browser */ }
    if (fromUrl && SUPPORTED.indexOf(fromUrl) !== -1) return fromUrl;
    var saved = readSaved();
    if (saved && SUPPORTED.indexOf(saved) !== -1) return saved;
    var nav = (navigator.languages && navigator.languages[0]) || navigator.language || "";
    var short = nav.slice(0, 2).toLowerCase();
    return SUPPORTED.indexOf(short) !== -1 ? short : FALLBACK;
  }

  function translateText() {
    var nodes = document.querySelectorAll("[data-i18n]");
    for (var i = 0; i < nodes.length; i++) {
      var value = t(nodes[i].getAttribute("data-i18n"));
      if (value !== null) nodes[i].textContent = value;
    }
  }

  function translateAttributes() {
    var nodes = document.querySelectorAll("[data-i18n-attr]");
    for (var i = 0; i < nodes.length; i++) {
      var pairs = nodes[i].getAttribute("data-i18n-attr").split(";");
      for (var j = 0; j < pairs.length; j++) {
        var parts = pairs[j].split(":");
        if (parts.length !== 2) continue;
        var value = t(parts[1].trim());
        if (value !== null) nodes[i].setAttribute(parts[0].trim(), value);
      }
    }
  }

  function updateButtons() {
    var buttons = document.querySelectorAll(".lang-switch button[data-lang]");
    for (var i = 0; i < buttons.length; i++) {
      buttons[i].setAttribute("aria-pressed", buttons[i].getAttribute("data-lang") === current ? "true" : "false");
    }
  }

  function apply(lang, persist) {   // persist only when the visitor clicks a button (review R-04)
    if (SUPPORTED.indexOf(lang) === -1) lang = FALLBACK;
    current = lang;
    document.documentElement.setAttribute("lang", lang);
    translateText();
    translateAttributes();
    updateButtons();
    ContactForm.refreshErrors();
    if (persist) save(lang);
  }

  /* ---------- MobileMenu ---------- */
  var MobileMenu = {
    button: null,
    nav: null,
    init: function () {
      this.button = document.querySelector('[data-testid="menu"]');
      this.nav = document.getElementById("site-nav");
      if (!this.button || !this.nav) return;
      var self = this;
      this.button.addEventListener("click", function () { self.toggle(); });
      this.nav.addEventListener("click", function (e) {
        if (e.target.closest && e.target.closest("a")) self.close();
      });
      document.addEventListener("keydown", function (e) {
        if (e.key === "Escape" && self.isOpen()) { self.close(); self.button.focus(); }
      });
    },
    isOpen: function () { return this.nav.classList.contains("is-open"); },
    toggle: function () { this.isOpen() ? this.close() : this.open(); },
    open: function () {
      this.nav.classList.add("is-open");
      this.button.setAttribute("aria-expanded", "true");
    },
    close: function () {
      this.nav.classList.remove("is-open");
      this.button.setAttribute("aria-expanded", "false");
    }
  };

  /* ---------- ContactForm ---------- */
  var EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;

  var ContactForm = {
    form: null,
    errors: {},          // field id -> dictionary key of the current error
    init: function () {
      this.form = document.getElementById("contact-form");
      if (!this.form) return;
      var self = this;
      this.form.addEventListener("submit", function (e) { self.submit(e); });
    },
    fields: function () {
      return {
        name: document.getElementById("cf-name"),
        email: document.getElementById("cf-email"),
        message: document.getElementById("cf-message")
      };
    },
    showError: function (input, key) {
      var box = document.getElementById(input.id + "-err");
      if (key) {
        this.errors[input.id] = key;
        input.setAttribute("aria-invalid", "true");
        box.textContent = t(key);
      } else {
        delete this.errors[input.id];
        input.removeAttribute("aria-invalid");
        box.textContent = "";
      }
    },
    refreshErrors: function () {       // re-translate visible messages after a language change
      for (var id in this.errors) {
        if (Object.prototype.hasOwnProperty.call(this.errors, id)) {
          var box = document.getElementById(id + "-err");
          if (box) box.textContent = t(this.errors[id]);
        }
      }
      var status = document.getElementById("cf-status");
      if (status && status.getAttribute("data-key")) status.textContent = t(status.getAttribute("data-key"));
    },
    validate: function () {
      var f = this.fields();
      var name = f.name.value.trim();
      var email = f.email.value.trim();
      var message = f.message.value.trim();
      this.showError(f.name, name.length < 2 ? "form.errName" : null);
      this.showError(f.email, email === "" ? "form.errEmailEmpty" : (!EMAIL_RE.test(email) ? "form.errEmail" : null));
      this.showError(f.message, message.length < 10 ? "form.errMessage" : null);
      var firstBad = [f.name, f.email, f.message].filter(function (el) { return el.getAttribute("aria-invalid") === "true"; })[0];
      if (firstBad) { firstBad.focus(); return false; }
      return true;
    },
    buildMailto: function () {
      var f = this.fields();
      var to = this.form.getAttribute("data-email");
      var subject = t("form.mailSubject") + " " + f.name.value.trim();
      var body = f.message.value.trim() + "\n\n— " + f.name.value.trim() + " <" + f.email.value.trim() + ">";
      return "mailto:" + to + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(body);
    },
    submit: function (e) {
      e.preventDefault();
      var status = document.getElementById("cf-status");
      status.textContent = "";
      status.removeAttribute("data-key");
      if (!this.validate()) return;
      status.setAttribute("data-key", "form.opening");
      status.textContent = t("form.opening");
      window.location.href = this.buildMailto();
    }
  };

  /* ---------- Reveal on scroll ---------- */
  function initReveal() {
    var items = document.querySelectorAll(".reveal");
    var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (reduce || !("IntersectionObserver" in window)) {
      for (var i = 0; i < items.length; i++) items[i].classList.add("is-visible");
      return;
    }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) { entry.target.classList.add("is-visible"); io.unobserve(entry.target); }
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.05 });
    for (var j = 0; j < items.length; j++) io.observe(items[j]);
    // Safety net: show everything after 2.5 s even if the observer never fires.
    setTimeout(function () { for (var k = 0; k < items.length; k++) items[k].classList.add("is-visible"); }, 2500);
  }

  /* ---------- In-page links: show where the link went ----------
     If the target is already on screen (e.g. Privacy from the footer) the page cannot
     scroll, so the click looked like it did nothing. Highlight the target and move focus to it. */
  function initInPageLinks() {
    document.addEventListener("click", function (e) {
      var link = e.target.closest && e.target.closest('a[href^="#"]');
      if (!link) return;
      var id = link.getAttribute("href").slice(1);
      var target = id && document.getElementById(id);
      if (!target || target.id === "main") return;
      if (!target.hasAttribute("tabindex")) target.setAttribute("tabindex", "-1");
      target.focus({ preventScroll: true });
      target.classList.remove("flash");
      void target.offsetWidth;              // restart the animation on repeated clicks
      target.classList.add("flash");
      setTimeout(function () { target.classList.remove("flash"); }, 1600);
    });
  }

  /* ---------- start ---------- */
  function start() {
    var buttons = document.querySelectorAll(".lang-switch button[data-lang]");
    for (var i = 0; i < buttons.length; i++) {
      buttons[i].addEventListener("click", function () { apply(this.getAttribute("data-lang"), true); });
    }
    MobileMenu.init();
    initInPageLinks();
    ContactForm.init();
    apply(detectInitial());
    initReveal();
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start);
  else start();
})();
