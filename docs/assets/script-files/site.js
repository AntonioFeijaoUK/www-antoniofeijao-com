// Theme toggle, copy buttons and table-of-contents highlighting. No dependencies.
(function () {
  "use strict";
  var root = document.documentElement;

  var toggle = document.querySelector(".theme-toggle");
  if (toggle) {
    toggle.hidden = false;
    toggle.addEventListener("click", function () {
      var dark = root.dataset.theme
        ? root.dataset.theme === "dark"
        : window.matchMedia("(prefers-color-scheme: dark)").matches;
      root.dataset.theme = dark ? "light" : "dark";
      try { localStorage.setItem("theme", root.dataset.theme); } catch (e) { /* storage blocked */ }
    });
  }

  if (navigator.clipboard) {
    document.querySelectorAll(".prose pre").forEach(function (pre) {
      var box = document.createElement("div");
      var button = document.createElement("button");
      box.className = "code-box";
      button.type = "button";
      button.className = "copy";
      button.textContent = "Copy";
      button.setAttribute("aria-label", "Copy code");
      pre.parentNode.insertBefore(box, pre);
      box.appendChild(pre);
      box.appendChild(button);
      button.addEventListener("click", function () {
        navigator.clipboard.writeText(pre.innerText).then(
          function () { button.textContent = "Copied"; },
          function () { button.textContent = "Copy failed"; }
        ).then(function () { setTimeout(function () { button.textContent = "Copy"; }, 1500); });
      });
    });
  }

  var toc = document.querySelector(".toc");
  if (!toc) return;
  if (window.innerWidth < 1180) toc.open = false;
  var links = {};
  toc.querySelectorAll("a").forEach(function (a) { links[decodeURIComponent(a.hash.slice(1))] = a; });
  if (!("IntersectionObserver" in window)) return;
  var current;
  var observer = new IntersectionObserver(function (entries) {
    entries.forEach(function (entry) {
      var link = links[entry.target.id];
      if (!entry.isIntersecting || !link) return;
      if (current) current.removeAttribute("aria-current");
      link.setAttribute("aria-current", "true");
      current = link;
    });
  }, { rootMargin: "-10% 0px -75% 0px" });
  document.querySelectorAll(".prose h2[id]").forEach(function (h) { observer.observe(h); });
})();
