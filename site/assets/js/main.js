/* ==========================================================================
   GoHUB — Interactions (vanilla JS, aucune dépendance)
   ========================================================================== */
(function () {
  "use strict";

  var doc = document;
  var body = doc.body;
  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* --- En-tête : état au défilement ------------------------------------- */
  var header = doc.querySelector("[data-header]");
  var lastY = window.scrollY;

  function onScroll() {
    if (!header) return;
    var y = window.scrollY;
    header.classList.toggle("is-scrolled", y > 8);
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  /* --- Navigation mobile ------------------------------------------------ */
  var toggle = doc.querySelector("[data-menu-toggle]");
  var mobileNav = doc.querySelector("[data-mobile-nav]");

  function closeMenu() {
    if (!toggle || !mobileNav) return;
    toggle.setAttribute("aria-expanded", "false");
    mobileNav.classList.remove("is-open");
    body.classList.remove("nav-open");
  }

  if (toggle && mobileNav) {
    toggle.addEventListener("click", function () {
      var open = toggle.getAttribute("aria-expanded") === "true";
      toggle.setAttribute("aria-expanded", String(!open));
      mobileNav.classList.toggle("is-open", !open);
      body.classList.toggle("nav-open", !open);
      if (!open) {
        var first = mobileNav.querySelector("a, button");
        if (first) first.focus({ preventScroll: true });
      }
    });
    mobileNav.addEventListener("click", function (e) {
      if (e.target.closest("a")) closeMenu();
    });
    doc.addEventListener("keydown", function (e) {
      if (e.key === "Escape") closeMenu();
    });
  }

  /* --- Sous-menus ------------------------------------------------------- */
  var items = Array.prototype.slice.call(doc.querySelectorAll(".nav__item.has-panel"));
  items.forEach(function (item) {
    var link = item.querySelector(".nav__link");
    if (!link) return;
    link.addEventListener("click", function (e) {
      if (window.matchMedia("(hover: none)").matches) {
        e.preventDefault();
        var open = item.classList.contains("is-open");
        items.forEach(function (i) {
          i.classList.remove("is-open");
          var l = i.querySelector(".nav__link");
          if (l) l.setAttribute("aria-expanded", "false");
        });
        item.classList.toggle("is-open", !open);
        link.setAttribute("aria-expanded", String(!open));
      }
    });
  });
  doc.addEventListener("click", function (e) {
    if (!e.target.closest(".nav__item.has-panel")) {
      items.forEach(function (i) {
        i.classList.remove("is-open");
        var l = i.querySelector(".nav__link");
        if (l) l.setAttribute("aria-expanded", "false");
      });
    }
  });

  /* --- Révélations au défilement ---------------------------------------- */
  var reveals = doc.querySelectorAll(".reveal");
  if (reduceMotion || !("IntersectionObserver" in window)) {
    reveals.forEach(function (el) { el.classList.add("is-visible"); });
  } else {
    var revealObserver = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          revealObserver.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -8% 0px" });
    reveals.forEach(function (el) { revealObserver.observe(el); });
  }

  /* --- Compteurs -------------------------------------------------------- */
  function animateCount(el) {
    var target = parseFloat(el.getAttribute("data-count"));
    if (isNaN(target)) return;
    var decimals = (el.getAttribute("data-decimals") || "0") | 0;
    var duration = 1500;
    var start = null;
    function frame(ts) {
      if (!start) start = ts;
      var p = Math.min((ts - start) / duration, 1);
      var eased = 1 - Math.pow(1 - p, 3);
      el.textContent = (target * eased).toFixed(decimals).replace(".", ",");
      if (p < 1) requestAnimationFrame(frame);
    }
    requestAnimationFrame(frame);
  }

  var counters = doc.querySelectorAll("[data-count]");
  if (!reduceMotion && "IntersectionObserver" in window) {
    var countObserver = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          animateCount(entry.target);
          countObserver.unobserve(entry.target);
        }
      });
    }, { threshold: 0.6 });
    counters.forEach(function (el) { countObserver.observe(el); });
  }

  /* --- Accordéons ------------------------------------------------------- */
  doc.querySelectorAll("[data-accordion]").forEach(function (acc) {
    var buttons = Array.prototype.slice.call(acc.querySelectorAll(".accordion__btn"));
    buttons.forEach(function (btn) {
      var panel = doc.getElementById(btn.getAttribute("aria-controls"));
      if (!panel) return;
      if (btn.getAttribute("aria-expanded") === "true") {
        panel.style.height = panel.scrollHeight + "px";
      }
      btn.addEventListener("click", function () {
        var open = btn.getAttribute("aria-expanded") === "true";
        buttons.forEach(function (other) {
          if (other === btn) return;
          other.setAttribute("aria-expanded", "false");
          var p = doc.getElementById(other.getAttribute("aria-controls"));
          if (p) p.style.height = "0px";
        });
        btn.setAttribute("aria-expanded", String(!open));
        panel.style.height = open ? "0px" : panel.scrollHeight + "px";
      });
    });
  });

  /* --- Filtres ---------------------------------------------------------- */
  doc.querySelectorAll("[data-filter-group]").forEach(function (group) {
    var buttons = Array.prototype.slice.call(group.querySelectorAll("[data-filter]"));
    var targetSel = group.getAttribute("data-filter-target");
    var container = targetSel ? doc.querySelector(targetSel) : null;
    if (!container) return;
    var cards = Array.prototype.slice.call(container.querySelectorAll("[data-type]"));
    buttons.forEach(function (btn) {
      btn.addEventListener("click", function () {
        var f = btn.getAttribute("data-filter");
        buttons.forEach(function (b) { b.classList.toggle("is-active", b === btn); });
        cards.forEach(function (card) {
          var types = (card.getAttribute("data-type") || "").split(" ");
          card.hidden = f !== "all" && types.indexOf(f) === -1;
        });
      });
    });
  });

  /* --- Sous-navigation : section active --------------------------------- */
  var subnav = doc.querySelector("[data-subnav]");
  if (subnav && "IntersectionObserver" in window) {
    var links = Array.prototype.slice.call(subnav.querySelectorAll("a[href^='#']"));
    var sections = links.map(function (a) { return doc.querySelector(a.getAttribute("href")); }).filter(Boolean);
    var subObserver = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        links.forEach(function (l) {
          l.classList.toggle("is-active", l.getAttribute("href") === "#" + entry.target.id);
        });
      });
    }, { rootMargin: "-40% 0px -55% 0px" });
    sections.forEach(function (s) { subObserver.observe(s); });
  }

  /* --- Formulaires ------------------------------------------------------ */
  doc.querySelectorAll("form[data-form]").forEach(function (form) {
    var success = form.querySelector(".form__success");
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var valid = true;
      form.querySelectorAll("[required]").forEach(function (input) {
        var field = input.closest(".field") || input.closest(".check");
        var ok = input.type === "checkbox" ? input.checked : input.value.trim() !== "";
        if (input.type === "email" && ok) ok = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(input.value.trim());
        if (field) field.classList.toggle("field--error", !ok);
        if (!ok) valid = false;
      });
      if (!valid) {
        var first = form.querySelector(".field--error input, .field--error select, .field--error textarea");
        if (first) first.focus();
        return;
      }
      var submit = form.querySelector("[type='submit']");
      if (submit) { submit.disabled = true; submit.textContent = "Envoi en cours…"; }
      window.setTimeout(function () {
        form.reset();
        if (submit) { submit.disabled = false; submit.textContent = submit.getAttribute("data-label") || "Envoyer"; }
        if (success) {
          success.classList.add("is-visible");
          success.setAttribute("tabindex", "-1");
          success.focus();
        }
      }, 650);
    });
  });

  /* --- Année courante --------------------------------------------------- */
  doc.querySelectorAll("[data-year]").forEach(function (el) {
    el.textContent = String(new Date().getFullYear());
  });

  /* --- Bouton haut de page ---------------------------------------------- */
  var toTop = doc.querySelector("[data-to-top]");
  if (toTop) {
    window.addEventListener("scroll", function () {
      toTop.classList.toggle("is-visible", window.scrollY > 700);
    }, { passive: true });
    toTop.addEventListener("click", function () {
      window.scrollTo({ top: 0, behavior: reduceMotion ? "auto" : "smooth" });
    });
  }
})();

/* Helper de recette : positionnement vertical via ?y= (captures, QA) */
(function () {
  try {
    var q = new URLSearchParams(window.location.search);
    if (q.has("y")) {
      var y = parseInt(q.get("y"), 10) || 0;
      window.setTimeout(function () { window.scrollTo(0, y); }, 150);
    }
  } catch (e) {}
})();


/* --- Hero : liste de missions qui défile ------------------------------- */
(function () {
  var decks = document.querySelectorAll("[data-mission-deck]");
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  Array.prototype.forEach.call(decks, function (deck) {
    var list = deck.querySelector("[data-mission-list]");
    var view = deck.querySelector(".mission-deck__viewport");
    if (!list || !view) return;
    var items = Array.prototype.slice.call(list.children);
    var count = Math.round(items.length / 3);
    var idx = count;
    var timer = null;

    function place(animate) {
      var h = items[0].offsetHeight || 52;
      var vh = view.clientHeight;
      var y = vh / 2 - (idx * h + h / 2);
      list.style.transition = animate ? "" : "none";
      list.style.transform = "translateY(" + y + "px)";
      items.forEach(function (li, i) {
        li.classList.toggle("is-active", i === idx);
      });
    }

    function tick() {
      idx += 1;
      place(!reduce);
      if (idx >= count * 2) {
        window.setTimeout(function () {
          idx = count;
          place(false);
        }, 820);
      }
    }

    function start() {
      if (timer) return;
      timer = window.setInterval(tick, 2600);
    }
    function stop() {
      window.clearInterval(timer);
      timer = null;
    }

    function settle() { place(false); }
    window.addEventListener("load", settle);
    window.setTimeout(settle, 400);
    if (window.ResizeObserver) {
      new ResizeObserver(settle).observe(view);
    }
    place(false);
    deck.addEventListener("mouseenter", stop);
    deck.addEventListener("mouseleave", start);
    deck.addEventListener("focusin", stop);
    deck.addEventListener("focusout", start);
    window.addEventListener("resize", function () { place(false); });
    start();
  });
})();


// Sous-titres français activés par défaut sur la vidéo
document.querySelectorAll("video").forEach(function (v) {
  if (!v.querySelector("track")) return;
  function show() {
    if (v.textTracks && v.textTracks[0]) v.textTracks[0].mode = "showing";
  }
  show();
  v.addEventListener("loadedmetadata", show);
});

// Fiches équipe : ouverture d'une mini-fenêtre
document.querySelectorAll("[data-team-open]").forEach(function (btn) {
  btn.addEventListener("click", function () {
    var d = document.getElementById(btn.getAttribute("data-team-open"));
    if (d && typeof d.showModal === "function") d.showModal();
  });
});
document.querySelectorAll(".team-modal").forEach(function (d) {
  d.querySelectorAll("[data-team-close]").forEach(function (b) {
    b.addEventListener("click", function () { d.close(); });
  });
  d.addEventListener("click", function (e) { if (e.target === d) d.close(); });
});
