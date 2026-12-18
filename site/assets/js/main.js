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
      var label = submit ? (submit.getAttribute("data-label") || "Envoyer") : "";
      var failure = form.querySelector(".form__error");
      var endpoint = form.getAttribute("action") || "";
      if (failure) { failure.classList.remove("is-visible"); }
      if (submit) { submit.disabled = true; submit.textContent = "Envoi en cours…"; }

      function rearm() {
        if (submit) { submit.disabled = false; submit.textContent = label; }
      }

      function showError(message, mailto) {
        if (failure) {
          failure.innerHTML = "";
          var texte = doc.createTextNode(message + " ");
          failure.appendChild(texte);
          if (mailto) {
            var lien = doc.createElement("a");
            lien.href = mailto;
            lien.textContent = "Écrire directement à contact@gohub.com";
            failure.appendChild(lien);
          }
          failure.classList.add("is-visible");
          failure.setAttribute("tabindex", "-1");
          failure.focus();
        }
        rearm();
      }

      if (!endpoint || endpoint === "#") {
        // formulaire non relié : on n'invente pas d'envoi
        showError("L'envoi automatique n'est pas encore actif sur cette version.");
        return;
      }

      var donnees = new FormData(form);
      fetch(endpoint, { method: "POST", body: donnees, headers: { "Accept": "application/json" } })
        .then(function (reponse) {
          return reponse.json().catch(function () { return { ok: false }; })
            .then(function (charge) { return { statut: reponse.status, charge: charge }; });
        })
        .then(function (res) {
          if (res.charge && res.charge.ok) {
            form.reset();
            if (success) {
              success.classList.add("is-visible");
              success.setAttribute("tabindex", "-1");
              success.focus();
            }
            rearm();
          } else {
            var message = (res.charge && res.charge.error) || "L'envoi n'a pas abouti.";
            showError(message, "mailto:contact@gohub.com?subject=" + encodeURIComponent("Demande depuis le site GoHUB"));
          }
        })
        .catch(function () {
          showError("Envoi impossible depuis cette page.",
                    "mailto:contact@gohub.com?subject=" + encodeURIComponent("Demande depuis le site GoHUB"));
        });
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

// Load the GoHUB assistant widget (FAQ + optional AI) without hard-coding page depth.
(function () {
  try {
    if (window.__GOHUB_ASSISTANT__ || document.querySelector(".gh-assistant")) return;
    var self = document.currentScript;
    if (!self) return;
    var s = document.createElement("script");
    var vq = (self.src.split("?")[1] || "");
    s.src = new URL("assistant.js" + (vq ? "?" + vq : ""), self.src).href;
    s.defer = true;
    document.head.appendChild(s);
  } catch (e) {}
})();

// Logo qui rebondit a l'ouverture, une seule fois par session
(function () {
  try {
    if (sessionStorage.getItem("gh-logo-bounce")) return;
    sessionStorage.setItem("gh-logo-bounce", "1");
    var logo = document.querySelector(".brand__logo");
    if (!logo) return;
    if (window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    logo.classList.add("is-bounce");
    setTimeout(function () { logo.classList.remove("is-bounce"); }, 1700);
  } catch (e) {}
})();

// Flash lumineux a l'ouverture de l'accueil, une seule fois par session (v6.31)
(function () {
  try {
    var hero = document.querySelector(".hero--full");
    if (!hero || !hero.querySelector(".hero__bg")) return;
    if (sessionStorage.getItem("gh-hero-flash")) return;
    sessionStorage.setItem("gh-hero-flash", "1");
    if (window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    var veil = document.createElement("div");
    veil.className = "gh-flash";
    veil.setAttribute("aria-hidden", "true");
    document.body.appendChild(veil);
    hero.classList.add("is-flash");
    requestAnimationFrame(function () {
      requestAnimationFrame(function () { veil.classList.add("is-on"); });
    });
    setTimeout(function () { hero.classList.remove("is-flash"); }, 1600);
    setTimeout(function () { if (veil.parentNode) veil.parentNode.removeChild(veil); }, 1500);
  } catch (e) {}
})();


/* --- Film de marque : hero 3D + cinema (v6.28) --- */
(function () {
  var film = document.querySelector("[data-film]");
  var inline = document.querySelector("[data-film-inline]");
  var modal = document.querySelector("[data-film-modal]");
  var player = modal ? modal.querySelector("video") : null;
  if (!film || !inline) return;
  var reduce = false;
  try { reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches; } catch (e) {}

  function tryPlay() {
    if (reduce) return;
    try { var p = inline.play(); if (p && p.catch) p.catch(function () {}); } catch (e) {}
  }
  if (inline.readyState >= 2) tryPlay(); else inline.addEventListener("loadeddata", tryPlay, { once: true });

  if ("IntersectionObserver" in window) {
    new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) tryPlay(); else try { inline.pause(); } catch (e) {}
      });
    }, { threshold: 0.15 }).observe(film);
  }

  if (!reduce) {
    film.addEventListener("pointermove", function (ev) {
      var r = film.getBoundingClientRect();
      var x = (ev.clientX - r.left) / r.width - 0.5;
      var y = (ev.clientY - r.top) / r.height - 0.5;
      film.style.setProperty("--film-ry", (x * 16 - 6) + "deg");
      film.style.setProperty("--film-rx", (-y * 12 + 2) + "deg");
      film.classList.add("is-live");
    });
    film.addEventListener("pointerleave", function () {
      film.classList.remove("is-live");
      film.style.removeProperty("--film-ry");
      film.style.removeProperty("--film-rx");
    });
  }

  // v6.32 : lecture fiabilisee (prechargement au survol, repli sans showModal, carte entiere cliquable)
  var warmed = false;
  function warmPlayer() {
    if (warmed || !player) return;
    warmed = true;
    try { player.preload = "auto"; player.load(); } catch (e) {}
  }
  film.addEventListener("pointerenter", warmPlayer);
  film.addEventListener("focusin", warmPlayer);
  film.addEventListener("touchstart", warmPlayer, { passive: true });

  function startPlayer() {
    if (!player) return;
    try { if (player.readyState < 1) player.load(); } catch (e) {}
    try { player.currentTime = 0; } catch (e) {}
    var pr = null;
    try { pr = player.play(); } catch (e) {}
    if (pr && pr.catch) pr.catch(function () {
      try { player.muted = true; var p2 = player.play(); if (p2 && p2.catch) p2.catch(function () {}); } catch (e2) {}
    });
  }
  function openFilm() {
    if (!modal || modal.open) return;
    try { inline.pause(); } catch (e) {}
    if (typeof modal.showModal === "function") {
      try { modal.showModal(); } catch (e) { modal.setAttribute("open", ""); document.documentElement.classList.add("film-open"); }
    } else {
      modal.setAttribute("open", "");
      document.documentElement.classList.add("film-open");
    }
    startPlayer();
  }
  function closeFilm() {
    if (!modal || !modal.open) return;
    if (typeof modal.close === "function") modal.close();
    else { modal.removeAttribute("open"); document.documentElement.classList.remove("film-open"); }
  }
  document.querySelectorAll("[data-film-open]").forEach(function (btn) {
    btn.addEventListener("click", openFilm);
  });
  var screen = film.querySelector(".hero-film__screen");
  if (screen) screen.addEventListener("click", function (e) {
    if (e.target && e.target.closest && e.target.closest("[data-film-open]")) return;
    openFilm();
  });
  if (modal) {
    modal.querySelectorAll("[data-film-close]").forEach(function (b) { b.addEventListener("click", closeFilm); });
    modal.addEventListener("click", function (e) { if (e.target === modal) closeFilm(); });
    modal.addEventListener("close", function () {
      document.documentElement.classList.remove("film-open");
      try { player.pause(); } catch (e) {}
      tryPlay();
    });
    modal.addEventListener("cancel", function () { document.documentElement.classList.remove("film-open"); });
  }
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && modal && modal.open && typeof modal.showModal !== "function") closeFilm();
  });
})();


/* --- Tableau des domaines : inclinaison 3D au pointeur (v6.29) --- */
(function () {
  var board = document.querySelector("[data-board]");
  if (!board) return;
  var reduce = false;
  try { reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches; } catch (e) {}
  if (reduce) return;
  if (window.matchMedia && window.matchMedia("(max-width: 960px)").matches) return;
  board.addEventListener("pointermove", function (ev) {
    var r = board.getBoundingClientRect();
    var x = (ev.clientX - r.left) / r.width - 0.5;
    var y = (ev.clientY - r.top) / r.height - 0.5;
    board.style.setProperty("--b-ry", (x * 12 - 2) + "deg");
    board.style.setProperty("--b-rx", (6 - y * 10) + "deg");
    board.classList.add("is-live");
  });
  board.addEventListener("pointerleave", function () {
    board.classList.remove("is-live");
    board.style.removeProperty("--b-ry");
    board.style.removeProperty("--b-rx");
  });
})();
