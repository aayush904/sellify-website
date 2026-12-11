(function () {
  document.documentElement.classList.remove("no-js");
  var header = document.querySelector(".site-header");
  var onScroll = function () { if (header) header.classList.toggle("scrolled", window.scrollY > 8); };
  window.addEventListener("scroll", onScroll, { passive: true }); onScroll();

  var toggle = document.querySelector(".nav-toggle"), links = document.getElementById("nav-links");
  if (toggle && links) {
    toggle.addEventListener("click", function () {
      var open = toggle.getAttribute("aria-expanded") !== "true";
      toggle.setAttribute("aria-expanded", String(open));
      toggle.setAttribute("aria-label", open ? "Close menu" : "Open menu");
      links.classList.toggle("open", open);
    });
    links.addEventListener("click", function (e) {
      if (e.target.tagName === "A") { links.classList.remove("open"); toggle.setAttribute("aria-expanded", "false"); }
    });
  }

  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var revs = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window && !reduce) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } });
    }, { rootMargin: "0px 0px -8% 0px" });
    revs.forEach(function (el) { io.observe(el); });
  } else revs.forEach(function (el) { el.classList.add("in"); });

  // Offer tabs (WAI-ARIA tabs pattern)
  document.querySelectorAll("[role=tablist]").forEach(function (list) {
    var tabs = Array.prototype.slice.call(list.querySelectorAll("[role=tab]"));
    function select(t, focus) {
      tabs.forEach(function (x) {
        var on = x === t;
        x.setAttribute("aria-selected", String(on)); x.tabIndex = on ? 0 : -1;
        document.getElementById(x.getAttribute("aria-controls")).hidden = !on;
      });
      if (focus) t.focus();
    }
    tabs.forEach(function (t, i) {
      t.addEventListener("click", function () { select(t); });
      t.addEventListener("keydown", function (e) {
        var n = e.key === "ArrowRight" ? i + 1 : e.key === "ArrowLeft" ? i - 1 : e.key === "Home" ? 0 : e.key === "End" ? tabs.length - 1 : null;
        if (n === null) return; e.preventDefault(); select(tabs[(n + tabs.length) % tabs.length], true);
      });
    });
  });

  // Table of contents highlight
  var toc = document.querySelectorAll(".toc a");
  if (toc.length && "IntersectionObserver" in window) {
    var map = {}; toc.forEach(function (a) { map[a.getAttribute("href").slice(1)] = a; });
    var tio = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { toc.forEach(function (a) { a.classList.remove("active"); }); var a = map[e.target.id]; if (a) a.classList.add("active"); } });
    }, { rootMargin: "-20% 0px -70% 0px" });
    Object.keys(map).forEach(function (id) { var h = document.getElementById(id); if (h) tio.observe(h); });
  }

  // Hero product mock
  var mock = document.querySelector("[data-mock]");
  if (!mock) return;
  var tiers = mock.querySelectorAll(".tier"), btn = mock.querySelector(".mock-btn"), drawer = mock.querySelector(".drawer"),
      bar = mock.querySelector(".bar i"), goal = mock.querySelector(".goal-txt"), gift = mock.querySelector(".line.gift"),
      qty = mock.querySelector("[data-qty]"), sub = mock.querySelector("[data-sub]"), total = mock.querySelector("[data-total]");
  var data = [{ q: 1, p: "24.00" }, { q: 2, p: "43.20" }, { q: 3, p: "61.20" }];
  function pick(i) {
    tiers.forEach(function (t, j) { t.classList.toggle("on", i === j); t.setAttribute("aria-checked", String(i === j)); });
    qty.textContent = "Everyday tee × " + data[i].q; sub.textContent = "$" + data[i].p; total.textContent = "$" + data[i].p;
  }
  function final() {
    pick(2); drawer.classList.add("show"); bar.style.width = "100%"; gift.classList.add("show");
    goal.innerHTML = "<b>Free shipping and a free tote added.</b>";
  }
  if (reduce) { final(); return; }
  var timers = [];
  function at(ms, fn) { timers.push(setTimeout(fn, ms)); }
  function run() {
    timers.forEach(clearTimeout); timers = [];
    pick(0); drawer.classList.remove("show"); gift.classList.remove("show"); bar.style.width = "0%";
    goal.innerHTML = "Add $26.00 for free shipping";
    at(1100, function () { pick(1); });
    at(2100, function () { pick(2); });
    at(3000, function () { btn.classList.add("press"); });
    at(3250, function () { btn.classList.remove("press"); btn.textContent = "Added"; });
    at(3500, function () { drawer.classList.add("show"); bar.style.width = "40%"; });
    at(4200, function () { bar.style.width = "83%"; goal.innerHTML = "<b>Free shipping reached.</b> $10.00 to a free tote"; });
    at(5300, function () { bar.style.width = "100%"; goal.innerHTML = "<b>Free shipping and a free tote added.</b>"; gift.classList.add("show"); });
    at(9500, function () { btn.textContent = "Add to cart"; run(); });
  }
  var started = false;
  var mio = new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting && !started) { started = true; run(); } });
  });
  mio.observe(mock);
})();
