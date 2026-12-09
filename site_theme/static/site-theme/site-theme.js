// Website shell menus: keep at most one menu open; close on outside click,
// when keyboard focus leaves the menu, or on Escape (focus returns to the
// menu button so keyboard users keep a visible focus target).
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
    m.addEventListener("focusout", function (e) {
      if (m.open && e.relatedTarget && !m.contains(e.relatedTarget)) {
        m.removeAttribute("open");
      }
    });
  });
  document.addEventListener("click", function (e) {
    menus.forEach(function (m) {
      if (m.open && !m.contains(e.target)) m.removeAttribute("open");
    });
  });
  document.addEventListener("keydown", function (e) {
    if (e.key !== "Escape") return;
    menus.forEach(function (m) {
      if (m.open && m.contains(document.activeElement)) {
        m.querySelector("summary").focus();
      }
    });
    closeAll(null);
  });
})();
