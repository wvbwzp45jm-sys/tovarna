/* Mirasky · náčrty · jazyk obrazovky z ?lang=ar|ja (jinak čeština). Nastaví lang a dir (Smaragd 1.6, D15)
   a vymění texty [data-t] podle window.TEXTY. Překlady náčrtu jsou AI, neověřené rodilým mluvčím. */
(function () {
  "use strict";
  var q = new URLSearchParams(location.search).get("lang"), T = window.TEXTY || {};
  if (!q || !T[q]) q = "cs";
  document.documentElement.lang = q;
  document.documentElement.dir = q === "ar" ? "rtl" : "ltr";
  window.JAZYK = q;
  if (q !== "cs") {
    var t = T[q];
    document.querySelectorAll("[data-t]").forEach(function (e) { var k = e.getAttribute("data-t"); if (t[k] != null) e.innerHTML = t[k]; });
    document.querySelectorAll("[data-t-label]").forEach(function (e) { var k = e.getAttribute("data-t-label"); if (t[k] != null) e.setAttribute("aria-label", t[k]); });
    if (t._titulek) document.title = t._titulek;
  }
  window.T = function (k, z) { var t = T[q] || {}; return t[k] != null ? t[k] : z; };
})();

/* Toast místo alert(): ukáže text na 2,6 s (Smaragd .toast) */
window.ukazToast = function (text) {
  var e = document.getElementById("toast"); if (!e) return;
  e.querySelector("span").textContent = text; e.classList.add("videt");
  clearTimeout(window._toastT); window._toastT = setTimeout(function () { e.classList.remove("videt"); }, 2600);
};
