/* Catlight · náčrt směru · zástupná scéna úrovně 1 (Cela).
   Jen pro náčrt: barvy bere z tokenů Smaragdu (větev studio), ve hře budou sprity ze staré hry a paleta BRAND.
   Souřadnice v dlaždicích 16 px, origin vlevo nahoře. */
(function () {
  var MAPA = [
    "############",
    "#...x..#####",
    "#NH.x.*#####",
    "#...x..#####",
    "##.#########",
    "#..........#",
    "#..........#",
    "#UB........#",
    "#..........#",
    "#...------.#",
    "#..........#",
    "#..........#",
    "#1.......L.#",
    "#######....#",
    "#######2EEE#",
    "########===#"
  ];
  var SVETLO = { x0: 6, x1: 10, y0: 11, y1: 13 }; // dlaždice, kam svítí lampa
  function tok(n) { return getComputedStyle(document.documentElement).getPropertyValue(n).trim(); }
  function rgba(hex, a) {
    hex = hex.replace("#", ""); if (hex.length === 3) hex = hex.split("").map(function (c) { return c + c; }).join("");
    var n = parseInt(hex, 16); return "rgba(" + (n >> 16 & 255) + "," + (n >> 8 & 255) + "," + (n & 255) + "," + a + ")";
  }
  function T(x, y) { return (MAPA[y] || "").charAt(x) || "#"; }

  window.kresliScenu = function (cv, o) {
    var B = {
      noc: tok("--noc"), podlaha: tok("--plocha"), podlaha2: tok("--plocha-2"), linka: tok("--linka"),
      zed: tok("--srst-tmava"), sodik: tok("--sodik"), limetka: tok("--limetka"), srst: tok("--srst"),
      srstS: tok("--srst-svetla"), pes: tok("--tlapky-tmave"), obojek: tok("--chyba"), text: tok("--text")
    };
    var dpr = window.devicePixelRatio || 1, W = cv.clientWidth, H = cv.clientHeight;
    cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr);
    var c = cv.getContext("2d"); c.setTransform(dpr, 0, 0, dpr, 0, 0); c.imageSmoothingEnabled = false;
    var s = 16 * o.meritko;                // dlaždice v CSS px
    var ox = o.posun ? o.posun[0] : (W - 12 * s) / 2, oy = o.posun ? o.posun[1] : (H - 16 * s) / 2;
    c.fillStyle = B.noc; c.fillRect(0, 0, W, H);
    function X(x) { return ox + x * s; } function Y(y) { return oy + y * s; }
    var lampa = o.lampa !== false;
    for (var y = 0; y < 16; y++) for (var x = 0; x < 12; x++) {
      var t = T(x, y), px = X(x), py = Y(y);
      if (t === "#") {
        var dole = T(x, y + 1) !== "#" && T(x, y + 1) !== "=";
        c.fillStyle = B.linka; c.fillRect(px, py, s, s);
        if (dole) { c.fillStyle = B.zed; c.fillRect(px, py + s * .55, s, s * .45); }
        continue;
      }
      c.fillStyle = (x + y) % 2 ? B.podlaha : B.podlaha2; c.fillRect(px, py, s, s);
      if (t === "x") { c.fillStyle = B.srstS; c.fillRect(px + s * .12, py, s * .1, s); c.fillRect(px + s * .78, py, s * .1, s); }
      if (t === "B") { c.fillStyle = B.zed; c.fillRect(px + 1, py + 1, s - 2, s - 2); c.strokeStyle = B.noc; c.lineWidth = 2; c.strokeRect(px + 3, py + 3, s - 6, s - 6); c.beginPath(); c.moveTo(px + 3, py + 3); c.lineTo(px + s - 3, py + s - 3); c.stroke(); }
      if (t === "1" || t === "2") { c.fillStyle = B.srstS; c.fillRect(px + s * .3, py + s * .25, s * .4, s * .5); c.fillStyle = o.vypinac === t ? B.limetka : B.sodik; c.fillRect(px + s * .42, py + s * .32, s * .16, s * .16); }
      if (t === "E") { c.strokeStyle = rgba(B.limetka, .7); c.setLineDash([4, 4]); c.lineWidth = 2; c.strokeRect(px + 2, py + 2, s - 4, s - 4); c.setLineDash([]); }
      if (t === "=") { for (var k = 0; k < 4; k++) { c.fillStyle = k % 2 ? B.noc : B.sodik; c.fillRect(px + k * s / 4, py + s * .6, s / 4, s * .4); } }
      if (t === "*" && !o.vickoSebrane) { c.fillStyle = B.srstS; c.beginPath(); c.moveTo(px + s / 2, py + s * .3); c.lineTo(px + s * .7, py + s / 2); c.lineTo(px + s / 2, py + s * .7); c.lineTo(px + s * .3, py + s / 2); c.fill(); }
    }
    // tma přes celou scénu
    c.fillStyle = rgba(B.noc, .38); c.fillRect(X(0), Y(0), 12 * s, 16 * s);
    // lampa
    if (lampa) {
      var lx = X(9.5), ly = Y(12.2), g = c.createRadialGradient(lx, ly, s * .2, lx, ly, s * 3.2);
      g.addColorStop(0, rgba(B.sodik, .75)); g.addColorStop(.6, rgba(B.sodik, .3)); g.addColorStop(1, rgba(B.sodik, 0));
      c.save(); c.beginPath();
      for (var yy = SVETLO.y0; yy <= SVETLO.y1; yy++) for (var xx = SVETLO.x0; xx <= SVETLO.x1; xx++) if (T(xx, yy) !== "#") c.rect(X(xx), Y(yy), s, s);
      c.clip(); c.fillStyle = g; c.fillRect(X(5), Y(10), 7 * s, 5 * s); c.restore();
    }
    c.fillStyle = lampa ? B.sodik : B.zed; c.beginPath(); c.arc(X(9.5), Y(12.5), s * .18, 0, 7); c.fill();
    // kužel baterky psa
    if (o.pes) {
      var p = o.pes, ax = X(p.x), ay = Y(p.y), sm = p.smer === "vlevo" ? Math.PI : 0, d = 4 * s, u = 24 * Math.PI / 180;
      var gk = c.createRadialGradient(ax, ay, 2, ax, ay, d);
      gk.addColorStop(0, rgba(B.sodik, .7)); gk.addColorStop(1, rgba(B.sodik, .05));
      c.fillStyle = gk; c.beginPath(); c.moveTo(ax, ay); c.arc(ax, ay, d, sm - u, sm + u); c.closePath(); c.fill();
      c.strokeStyle = rgba(B.sodik, .55); c.lineWidth = 1.5; c.stroke();
    }
    // cesta (náčrt B)
    if (o.cesta) {
      c.strokeStyle = B.limetka; c.lineWidth = Math.max(2, s / 8); c.setLineDash([s / 5, s / 5]); c.beginPath();
      o.cesta.forEach(function (b, i) { var a = X(b[0]), bb = Y(b[1]); if (i) c.lineTo(a, bb); else c.moveTo(a, bb); }); c.stroke(); c.setLineDash([]);
      var cil = o.cesta[o.cesta.length - 1]; c.lineWidth = 2; c.beginPath(); c.arc(X(cil[0]), Y(cil[1]), s * .45, 0, 7); c.stroke();
    }
    // úkryt: kroužek, když v něm kočka je
    if (o.ukryt) { c.strokeStyle = B.limetka; c.lineWidth = 2; c.beginPath(); c.arc(X(o.ukryt[0]), Y(o.ukryt[1]), s * .55, 0, 7); c.stroke(); }
    function kocka(k, velka) {
      var cx = X(k.x), cy = Y(k.y), r = s * (velka ? .42 : .34);
      c.globalAlpha = k.ceka ? .7 : 1;
      c.fillStyle = rgba(B.noc, .6); c.beginPath(); c.ellipse(cx, cy + r * .7, r, r * .35, 0, 0, 7); c.fill();
      c.fillStyle = velka ? B.srstS : B.srst;
      if (k.lezi) { c.beginPath(); c.ellipse(cx, cy, r * 1.3, r * .6, 0, 0, 7); c.fill(); }
      else {
        c.beginPath(); c.ellipse(cx, cy, r * .85, r, 0, 0, 7); c.fill();
        c.beginPath(); c.moveTo(cx - r * .8, cy - r * .5); c.lineTo(cx - r * .55, cy - r * 1.5); c.lineTo(cx - r * .1, cy - r * .8); c.fill();
        c.beginPath(); c.moveTo(cx + r * .8, cy - r * .5); c.lineTo(cx + r * .55, cy - r * 1.5); c.lineTo(cx + r * .1, cy - r * .8); c.fill();
      }
      c.fillStyle = B.limetka; var e = Math.max(2, r * .22);
      c.fillRect(cx - r * .45 - e / 2, cy - r * .35, e, e); c.fillRect(cx + r * .45 - e / 2, cy - r * .35, e, e);
      c.globalAlpha = 1;
      if (k.aktivni) { c.strokeStyle = B.limetka; c.lineWidth = 2; c.beginPath(); c.ellipse(cx, cy + r * .7, r * 1.25, r * .5, 0, 0, 7); c.stroke(); }
      if (o.popisky) { c.font = "600 12px 'Bricolage Grotesque', sans-serif"; c.fillStyle = B.text; c.textAlign = "center"; c.fillText(velka ? "Hamlet" : "Naoko", cx, cy - r * 1.8); }
    }
    if (o.pes) {
      var dx = X(o.pes.x), dy = Y(o.pes.y), r2 = s * .42;
      c.fillStyle = B.pes; c.beginPath(); c.roundRect ? c.roundRect(dx - r2, dy - r2, r2 * 2, r2 * 2, r2 * .4) : c.rect(dx - r2, dy - r2, r2 * 2, r2 * 2); c.fill();
      c.fillStyle = B.obojek; c.fillRect(dx - r2, dy + r2 * .1, r2 * 2, r2 * .3);
    }
    if (o.naoko) kocka(o.naoko, false);
    if (o.hamlet) kocka(o.hamlet, true);
    if (o.ven) { c.font = "700 " + Math.max(12, s * .45) + "px 'Bricolage Grotesque', sans-serif"; c.fillStyle = B.limetka; c.textAlign = "center"; c.fillText("Ven", X(9.5), Y(14.62)); }
  };
})();
