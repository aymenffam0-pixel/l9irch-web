(function () {
  "use strict";

  document.addEventListener("DOMContentLoaded", function () {
    var toggle = document.getElementById("menuToggle");
    var links = document.getElementById("navLinks");
    if (toggle && links) {
      toggle.addEventListener("click", function () {
        var open = links.classList.toggle("is-open");
        toggle.setAttribute("aria-expanded", open ? "true" : "false");
      });
      links.addEventListener("click", function (event) {
        if (event.target.tagName === "A") {
          links.classList.remove("is-open");
          toggle.setAttribute("aria-expanded", "false");
        }
      });
    }

    var tabs = document.querySelectorAll("[data-tab]");
    var panels = document.querySelectorAll("[data-panel]");
    function activate(name, push) {
      tabs.forEach(function (tab) {
        tab.classList.toggle("is-active", tab.getAttribute("data-tab") === name);
      });
      panels.forEach(function (panel) {
        panel.classList.toggle("is-active", panel.getAttribute("data-panel") === name);
      });
      if (push && history.replaceState) {
        history.replaceState(null, "", "#" + name);
      }
    }
    tabs.forEach(function (tab) {
      tab.addEventListener("click", function () {
        activate(tab.getAttribute("data-tab"), true);
      });
    });
    if (tabs.length && location.hash) {
      var wanted = location.hash.replace("#", "");
      if (document.querySelector('[data-panel="' + wanted + '"]')) {
        activate(wanted, false);
      }
    }

    document.querySelectorAll("[data-copy]").forEach(function (button) {
      button.addEventListener("click", function () {
        var value = button.getAttribute("data-copy") || "";
        var done = function () {
          var old = button.textContent;
          button.textContent = "✓";
          button.disabled = true;
          window.setTimeout(function () {
            button.textContent = old;
            button.disabled = false;
          }, 1200);
        };
        if (navigator.clipboard && window.isSecureContext) {
          navigator.clipboard.writeText(value).then(done).catch(function () {});
        } else {
          var input = document.createElement("textarea");
          input.value = value;
          input.style.position = "fixed";
          input.style.opacity = "0";
          document.body.appendChild(input);
          input.select();
          try { document.execCommand("copy"); done(); } catch (e) {}
          document.body.removeChild(input);
        }
      });
    });

    var detect = document.getElementById("detectIp");
    var ipInput = document.getElementById("ipInput");
    if (detect && ipInput) {
      detect.addEventListener("click", function () {
        detect.disabled = true;
        detect.textContent = "جارٍ...";
        fetch("/api/my-ip", { headers: { "Accept": "application/json" } })
          .then(function (response) { return response.json(); })
          .then(function (data) {
            if (data && data.ip) {
              ipInput.value = data.ip;
              ipInput.focus();
            }
          })
          .catch(function () {})
          .finally(function () {
            detect.disabled = false;
            detect.textContent = "اكتشف IP";
          });
      });
    }

    document.querySelectorAll('input[name="key"]').forEach(function (input) {
      input.addEventListener("input", function () {
        var start = input.selectionStart;
        input.value = input.value.toUpperCase();
        if (start !== null) input.setSelectionRange(start, start);
      });
    });
  });
})();
