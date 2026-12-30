(function () {
  var toggles = Array.prototype.slice.call(document.querySelectorAll("[data-submenu-toggle]"));

  if (!toggles.length) {
    return;
  }

  function setOpen(toggle, open) {
    toggle.setAttribute("aria-expanded", open ? "true" : "false");
  }

  function closeAll(except) {
    toggles.forEach(function (toggle) {
      if (toggle !== except) {
        setOpen(toggle, false);
      }
    });
  }

  toggles.forEach(function (toggle) {
    toggle.addEventListener("click", function () {
      var open = toggle.getAttribute("aria-expanded") !== "true";
      closeAll(toggle);
      setOpen(toggle, open);
    });
  });

  document.addEventListener("click", function (event) {
    if (!event.target.closest(".masthead__menu-item--parent")) {
      closeAll();
    }
  });

  document.addEventListener("keydown", function (event) {
    if (event.key !== "Escape") {
      return;
    }
    var open = toggles.filter(function (toggle) {
      return toggle.getAttribute("aria-expanded") === "true";
    })[0];
    if (open) {
      setOpen(open, false);
      open.focus();
    }
  });

  document.addEventListener("focusout", function (event) {
    var parent = event.target.closest(".masthead__menu-item--parent");
    if (parent && !parent.contains(event.relatedTarget)) {
      setOpen(parent.querySelector("[data-submenu-toggle]"), false);
    }
  });
})();
