/** Shared navigation, theme, and accessible disclosure state. */
(function () {
  var path = window.location.pathname || "";
  var base = "";
  if (path.indexOf("/research/topics/") !== -1) base = "../../";
  else if (path.indexOf("/blog/") !== -1 || path.indexOf("/research/") !== -1) base = "../";

  function initNav() {
    var nav = document.querySelector(".main-nav");
    var toggle = document.querySelector(".nav-toggle");
    if (!toggle || !nav) return;

    toggle.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      toggle.setAttribute("aria-expanded", String(open));
      toggle.setAttribute("aria-label", open ? "Close menu" : "Open menu");
    });

    nav.querySelectorAll("a").forEach(function (link) {
      link.addEventListener("click", function () {
        nav.classList.remove("open");
        toggle.setAttribute("aria-expanded", "false");
        toggle.setAttribute("aria-label", "Open menu");
      });
    });
  }

  function initTheme() {
    var themeButton = document.querySelector(".theme-toggle");
    if (!themeButton) return;

    var savedTheme = localStorage.getItem("theme");
    var isDark = savedTheme === "dark" || (!savedTheme && window.matchMedia("(prefers-color-scheme: dark)").matches);
    document.documentElement.classList.toggle("dark", isDark);
    themeButton.setAttribute("aria-label", isDark ? "Switch to light mode" : "Switch to dark mode");

    themeButton.addEventListener("click", function () {
      isDark = document.documentElement.classList.toggle("dark");
      localStorage.setItem("theme", isDark ? "dark" : "light");
      themeButton.setAttribute("aria-label", isDark ? "Switch to light mode" : "Switch to dark mode");
    });
  }

  function initDisclosures() {
    document.querySelectorAll("details").forEach(function (details) {
      var summary = details.querySelector("summary");
      if (!summary) return;
      summary.setAttribute("aria-expanded", String(details.open));
      details.addEventListener("toggle", function () {
        summary.setAttribute("aria-expanded", String(details.open));
      });
    });
  }


  function initCitationCopy() {
    var panel = document.querySelector("[data-citation-panel]");
    if (!panel || !navigator.clipboard) return;

    panel.querySelectorAll("[data-copy-cite]").forEach(function (button) {
      button.addEventListener("click", function () {
        var block = button.closest("[data-cite-format]");
        var textNode = block ? block.querySelector("[data-cite-text]") : null;
        if (!textNode) return;
        var label = button.textContent;
        navigator.clipboard.writeText(textNode.textContent.trim()).then(function () {
          button.textContent = "Copied";
          window.setTimeout(function () {
            button.textContent = label;
          }, 1800);
        }).catch(function () {
          button.textContent = "Copy unavailable";
        });
      });
    });
  }

  function initGallery() {
    var roots = Array.prototype.slice.call(document.querySelectorAll("[data-gallery]"));
    if (!roots.length) return;
    var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

    roots.forEach(function (root) {
      var track = root.querySelector(".gallery-track");
      var slides = Array.prototype.slice.call(root.querySelectorAll(".gallery-slide"));
      var prev = root.querySelector(".gallery-prev");
      var next = root.querySelector(".gallery-next");
      var status = root.querySelector(".gallery-status");
      var dotsWrap = root.querySelector(".gallery-dots");
      if (!track || !slides.length || !prev || !next || !dotsWrap) return;

      var index = 0;
      var timer = null;
      var autoplayMs = parseInt(root.getAttribute("data-autoplay") || "0", 10);

      dotsWrap.innerHTML = "";
      slides.forEach(function (_, i) {
        var dot = document.createElement("button");
        dot.type = "button";
        dot.className = "gallery-dot" + (i === 0 ? " is-active" : "");
        dot.setAttribute("aria-label", "Show photo " + (i + 1));
        dot.addEventListener("click", function () { show(i, true); });
        dotsWrap.appendChild(dot);
      });

      var dots = Array.prototype.slice.call(dotsWrap.querySelectorAll(".gallery-dot"));

      function stopAutoplay() {
        if (timer) {
          window.clearInterval(timer);
          timer = null;
        }
      }

      function startAutoplay() {
        stopAutoplay();
        if (reduceMotion || !autoplayMs || slides.length < 2) return;
        timer = window.setInterval(function () {
          show(index + 1, false);
        }, autoplayMs);
      }

      function show(nextIndex, userAction) {
        index = (nextIndex + slides.length) % slides.length;
        track.style.transform = "translateX(-" + (index * 100) + "%)";
        dots.forEach(function (dot, i) {
          dot.classList.toggle("is-active", i === index);
        });
        if (status) status.textContent = (index + 1) + " / " + slides.length;
        if (userAction) startAutoplay();
      }

      prev.addEventListener("click", function () { show(index - 1, true); });
      next.addEventListener("click", function () { show(index + 1, true); });
      root.addEventListener("keydown", function (event) {
        if (event.key === "ArrowLeft") show(index - 1, true);
        if (event.key === "ArrowRight") show(index + 1, true);
      });
      root.setAttribute("tabindex", "0");
      root.addEventListener("mouseenter", stopAutoplay);
      root.addEventListener("mouseleave", startAutoplay);
      root.addEventListener("focusin", stopAutoplay);
      root.addEventListener("focusout", function (event) {
        if (!root.contains(event.relatedTarget)) startAutoplay();
      });

      var touchStartX = 0;
      root.addEventListener("touchstart", function (event) {
        touchStartX = event.changedTouches[0].screenX;
        stopAutoplay();
      }, { passive: true });
      root.addEventListener("touchend", function (event) {
        var delta = event.changedTouches[0].screenX - touchStartX;
        if (delta > 40) show(index - 1, true);
        else if (delta < -40) show(index + 1, true);
        else startAutoplay();
      }, { passive: true });

      show(0, false);
      startAutoplay();
    });
  }
  function renderFallbackHeader(header) {
    header.innerHTML = '<div class="wrap topbar-inner"><a class="brand brand-mark" href="' + (base || "./") + '">Siva Bayyavarapu</a><a class="text-link" href="' + (base || "./") + 'blog/">Writing</a></div>';
  }

  var header = document.getElementById("site-header");
  if (header) {
    // Research pages load shared nav; portfolio pages already bake the header markup in.
    if (!header.querySelector(".topbar-inner")) {
      fetch(base + "includes/header.html?v=redesign1")
        .then(function (response) {
          if (!response.ok) throw new Error("Header unavailable");
          return response.text();
        })
        .then(function (html) {
          header.innerHTML = html;
          initNav();
          initTheme();
        })
        .catch(function () {
          renderFallbackHeader(header);
          initTheme();
        });
    } else {
      initNav();
      initTheme();
    }
  } else {
    initNav();
    initTheme();
  }

  function initReveal() {
    var nodes = document.querySelectorAll(".reveal");
    if (!nodes.length) return;
    var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (reduceMotion || !("IntersectionObserver" in window)) {
      nodes.forEach(function (node) { node.classList.add("is-visible"); });
      return;
    }
    document.documentElement.classList.add("js-reveal");
    var observer = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (!entry.isIntersecting) return;
          entry.target.classList.add("is-visible");
          observer.unobserve(entry.target);
        });
      },
      { rootMargin: "0px 0px -4% 0px", threshold: 0.08 }
    );
    nodes.forEach(function (node) {
      var rect = node.getBoundingClientRect();
      if (rect.top < window.innerHeight * 0.92) {
        node.classList.add("is-visible");
        return;
      }
      observer.observe(node);
    });
  }

  initDisclosures();
  initCitationCopy();
  initGallery();
  initReveal();
})();
