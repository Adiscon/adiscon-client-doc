// Website shell menus: keep at most one menu open; close on outside click or Escape.
(function () {
  "use strict";
  var menus = document.querySelectorAll(".st-nav-group, .st-mobile");
  function closeAll(except) {
    menus.forEach(function (m) {
      if (m !== except) m.removeAttribute("open");
    });
  }
  menus.forEach(function (m) {
    m.addEventListener("toggle", function () {
      if (m.open) closeAll(m);
    });
  });
  document.addEventListener("click", function (e) {
    menus.forEach(function (m) {
      if (m.open && !m.contains(e.target)) m.removeAttribute("open");
    });
  });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") closeAll(null);
  });
})();
