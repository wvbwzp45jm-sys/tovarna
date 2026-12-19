/* Mirasky · náčrty směru · kreslení noční oblohy do canvasu (statické snímky, žádná smyčka).
   Data: spolecne/data.js (skutečná Praha 15. 1. 2027 21:00). Barvy UI z tokenů; barvy scény jsou O-mirasky-1. */
(function () {
  "use strict";
  // Barvy scény --mir-* jsou jen na .scena (Smaragd 1.7, podmínka O-1), tokeny UI dědí i tam
  var css = getComputedStyle(document.querySelector(".scena") || document.documentElement);
  function tok(n, z) { var v = css.getPropertyValue(n).trim(); return v || z; }
  var B = {
    nebe: tok("--mir-nebe", "#06080D"), obzor: tok("--mir-nebe-obzor", "#0B1220"),
    limetka: tok("--limetka", "#A6E35A"), sodik: tok("--sodik", "#F2992E"), text: tok("--text", "#EEE6D3"),
    slabe: tok("--slabe", "#9AA7BD"), srst: tok("--srst", "#7D8E9C"), linka: tok("--linka", "#2C3852"),
    mapa: tok("--mir-mapa", "#0C1426"), mlhovina: tok("--mir-mlhovina", "#5F8CFF"), prach: tok("--mir-prach", "#261E28"), mrak: tok("--mir-mrak", "#16161C")
  };
  function pismo() { return getComputedStyle(document.body).fontFamily; }
  function rgba(hex, a) { var h = hex.replace("#", ""); if (h.length === 3) h = h.replace(/./g, "$&$&");
    var n = parseInt(h, 16); return "rgba(" + (n >> 16 & 255) + "," + (n >> 8 & 255) + "," + (n & 255) + "," + a + ")"; }
  // B−V → teplota (Ballesteros 2012) → barva černého tělesa (aproximace Tanner Helland), napůl k bílé jako vnímá oko.
  function barva(bv) {
    if (bv == null) bv = 0.65;
    bv = Math.max(-0.4, Math.min(2.0, bv));
    var T = 4600 * (1 / (0.92 * bv + 1.7) + 1 / (0.92 * bv + 0.62)) / 100, r, g, b;
    r = T <= 66 ? 255 : 329.7 * Math.pow(T - 60, -0.1332);
    g = T <= 66 ? 99.47 * Math.log(T) - 161.12 : 288.12 * Math.pow(T - 60, -0.0755);
    b = T >= 66 ? 255 : (T <= 19 ? 0 : 138.52 * Math.log(T - 10) - 305.04);
    return [r, g, b].map(function (v) { v = Math.max(0, Math.min(255, v)); return Math.round(v * 0.5 + 255 * 0.5); });
  }
  function rng(s) { s = s >>> 0 || 1; return function () { s ^= s << 13; s >>>= 0; s ^= s >> 17; s ^= s << 5; s >>>= 0; return s / 4294967296; }; }

  function platno(cv) {
    var dpr = Math.min(2, window.devicePixelRatio || 1), W = cv.clientWidth, H = cv.clientHeight;
    cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr);
    var c = cv.getContext("2d"); c.setTransform(dpr, 0, 0, dpr, 0, 0);
    return { c: c, W: W, H: H };
  }

  // Noční nebe bez vymyšlených hvězd: tma nahoře, světlejší vzduch k obzoru (přirozený jas noční oblohy a světlo měst).
  function pozadi(p, o) {
    o = o || {}; var c = p.c, W = p.W, H = p.H;
    var g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, B.nebe); g.addColorStop(0.6, B.nebe); g.addColorStop(1, B.obzor);
    c.fillStyle = g; c.fillRect(0, 0, W, H);
  }
  // Jasnost hvězdy podle magnitudy: plocha i jas klesají s mag (o 1 mag ≈ 2,5× slabší)
  function velikost(mag) { return Math.max(0.6, Math.min(4.6, 3.6 - 0.62 * (mag == null ? 4 : mag))); }
  function jasMag(mag) { return Math.max(0.18, Math.min(1, Math.pow(2.512, -((mag == null ? 4 : mag) - 1.0) * 0.55))); }
  function hvezda(c, x, y, mag, bv, o) {
    o = o || {}; var k = barva(bv), jas = o.jas == null ? 1 : o.jas;
    var r = o.r || velikost(mag); if (o.jas == null) jas = jasMag(mag);
    var z = o.zare || r * (mag != null && mag > 3.5 ? 2.2 : 4.5);
    var g = c.createRadialGradient(x, y, 0, x, y, z);
    g.addColorStop(0, "rgba(" + k + "," + (0.45 * jas) + ")"); g.addColorStop(1, "rgba(" + k + ",0)");
    c.fillStyle = g; c.beginPath(); c.arc(x, y, z, 0, 7); c.fill();
    c.fillStyle = "rgba(" + k + "," + Math.min(1, 0.35 + 0.65 * jas) + ")"; c.beginPath(); c.arc(x, y, r, 0, 7); c.fill();
  }

  function cara(c, body, barvaCary, sirka, zare) {
    if (body.length < 2) return;
    c.lineCap = "round"; c.lineJoin = "round";
    if (zare) { c.strokeStyle = rgba(barvaCary, 0.18); c.lineWidth = sirka * 4; c.beginPath(); body.forEach(function (b, i) { i ? c.lineTo(b[0], b[1]) : c.moveTo(b[0], b[1]); }); c.stroke(); }
    c.strokeStyle = barvaCary; c.lineWidth = sirka; c.beginPath(); body.forEach(function (b, i) { i ? c.lineTo(b[0], b[1]) : c.moveTo(b[0], b[1]); }); c.stroke();
  }

  // Umístí body 0–1000 do obdélníku (zachová poměr stran)
  function umisti(xy, box) {
    var xs = xy.map(function (p) { return p[0]; }), ys = xy.map(function (p) { return p[1]; });
    var x0 = Math.min.apply(0, xs), x1 = Math.max.apply(0, xs), y0 = Math.min.apply(0, ys), y1 = Math.max.apply(0, ys);
    var s = Math.min(box.w / Math.max(1, x1 - x0), box.h / Math.max(1, y1 - y0));
    var ox = box.x + (box.w - (x1 - x0) * s) / 2, oy = box.y + (box.h - (y1 - y0) * s) / 2;
    return { f: function (p) { return [ox + (p[0] - x0) * s, oy + (p[1] - y0) * s]; }, s: s };
  }

  /* Základní tah: kousek Orionu (7 hvězd). o.spojeno = kolik hvězd je spojeno, o.prst = true (prst na cestě k další),
     o.hotovo = rozsvícené souhvězdí, o.cele = ukázat zbytek Orionu slabě, o.popisky = jména hvězd. */
  function tah(p, o) {
    o = o || {}; var c = p.c, W = p.W, H = p.H, O = window.MIR.orion;
    var box = o.box || { x: 44, y: Math.max(H * 0.36, 170), w: W - 88, h: H * 0.80 - Math.max(H * 0.36, 170) };
    var u = umisti(O.kus, box), body = O.kus.map(u.f);
    (O.okoli || []).forEach(function (h) { if (h[2] > (o.mezMag || 5.5)) return; var q = u.f(h); if (q[0] < -10 || q[0] > W + 10 || q[1] < -10 || q[1] > H + 10) return; hvezda(c, q[0], q[1], h[2], h[3]); });
    if (o.cele) {
      var vse = O.cele.map(function (cr) { return cr.map(u.f); });
      vse.forEach(function (cr) { c.setLineDash([]); cara(c, cr, rgba(B.text, 0.16), 1.2); });
    }
    var n = o.hotovo ? body.length : (o.spojeno || 0);
    // cesta, která zbývá: čárkovaně
    c.setLineDash([3, 7]); cara(c, o.voditko === "usek" ? body.slice(Math.max(0, n - 1), n + 1) : body.slice(Math.max(0, n - 1)), rgba(B.slabe, o.hotovo ? 0 : 0.7), 2); c.setLineDash([]);
    if (n > 1) cara(c, body.slice(0, n), o.hotovo ? B.limetka : rgba(B.limetka, 0.95), 2.5, true);
    if (o.prst && n > 0 && n < body.length) {
      var a = body[n - 1], b = body[n], t = 0.55, fx = a[0] + (b[0] - a[0]) * t, fy = a[1] + (b[1] - a[1]) * t;
      cara(c, [a, [fx, fy]], B.limetka, 2.5, true);
      c.strokeStyle = rgba(B.limetka, 0.55); c.lineWidth = 1.5; c.beginPath(); c.arc(fx, fy, 28, 0, 7); c.stroke();
    }
    O.kus.forEach(function (s, i) {
      var spoj = i < n;
      hvezda(c, body[i][0], body[i][1], s[2], s[3], { r: spoj ? 5.5 : 4.5, zare: spoj ? 26 : 18, jas: spoj ? 1 : 0.75 });
    });
    if (o.popisky) {
      c.font = "12px " + pismo(); c.fillStyle = rgba(B.text, 0.7); c.textAlign = "center";
      O.kus.forEach(function (s, i) { if (s[4] && (i === 2 || i === 6)) c.fillText(s[4], body[i][0], body[i][1] + 26); });
    }
    return body;
  }

  /* Mapa oblohy z Prahy: zenit uprostřed, obzor kruh, sever nahoře, východ vlevo. */
  function mapa(p, o) {
    o = o || {}; var c = p.c, M = window.MIR, cx = o.cx, cy = o.cy, R = o.R;
    var ro = (o.rot || 0) * Math.PI / 180, cr = Math.cos(ro), sr = Math.sin(ro);
    var rt = function (b) { return [b[0] * cr - b[1] * sr, b[0] * sr + b[1] * cr]; }; // otočení mapy (gesto dvěma prsty)
    var g = c.createRadialGradient(cx, cy, R * 0.2, cx, cy, R);
    g.addColorStop(0, rgba(B.mapa, 1)); g.addColorStop(1, rgba(B.obzor, 1));
    c.fillStyle = g; c.beginPath(); c.arc(cx, cy, R, 0, 7); c.fill();
    c.strokeStyle = B.linka; c.lineWidth = 1; c.beginPath(); c.arc(cx, cy, R, 0, 7); c.stroke();
    c.save(); c.beginPath(); c.arc(cx, cy, R, 0, 7); c.clip();
    var ag = c.createRadialGradient(cx, cy, R * 0.75, cx, cy, R); ag.addColorStop(0, rgba(B.obzor, 0)); ag.addColorStop(1, rgba(B.srst, 0.22));
    c.fillStyle = ag; c.fillRect(cx - R, cy - R, 2 * R, 2 * R);
    M.pozadi.forEach(function (s) { var alt = 90 * (1 - Math.hypot(s[0], s[1])), ext = Math.max(0.15, Math.min(1, alt / 25)), q = rt(s);
      if (s[2] < 5.0) hvezda(c, cx + q[0] * R, cy + q[1] * R, s[2], s[3], { r: Math.max(0.5, velikost(s[2]) * 0.55), jas: jasMag(s[2]) * ext, zare: velikost(s[2]) * 1.6 }); });
    var hot = function (s) { return o.hotovo === "vse" ? true : o.hotovo === "nic" ? false : Array.isArray(o.hotovo) ? o.hotovo.indexOf(s.id) >= 0 : s.hotovo; };
    M.souhvezdi.forEach(function (s) {
      var akt = s.id === o.zvyraznit || s.id === o.cerstve, barvaC, sir;
      if (s.id === o.cerstve) { // právě dokreslené: záře pod souhvězdím, silná čára (onboarding, Android: „jen malá zelená čárka“)
        var q0 = rt(s.stred), gx = cx + q0[0] * R, gy = cy + q0[1] * R, gr = Math.max(36, R * 0.16), gz = c.createRadialGradient(gx, gy, 0, gx, gy, gr * 1.6);
        gz.addColorStop(0, rgba(B.limetka, 0.28)); gz.addColorStop(1, rgba(B.limetka, 0)); c.fillStyle = gz; c.beginPath(); c.arc(gx, gy, gr * 1.6, 0, 7); c.fill();
        barvaC = B.limetka; sir = 4; }
      else if (akt) { barvaC = B.limetka; sir = 2; }
      else if (o.tier && s.tier === o.tier && !hot(s)) { barvaC = rgba(B.sodik, 0.75); sir = 1.4; }
      else if (hot(s)) { barvaC = rgba(B.text, 0.6); sir = 1.3; }
      else if (s.tier <= 3) { barvaC = rgba(B.srst, 0.38); sir = 1; }
      else { barvaC = rgba(B.srst, 0.16); sir = 1; }
      s.cary.forEach(function (ca) { cara(c, ca.map(function (b) { var q = rt(b); return [cx + q[0] * R, cy + q[1] * R]; }), barvaC, sir, akt); });
      if (s.id === o.cerstve) s.cary.forEach(function (ca) { ca.forEach(function (b) { var q = rt(b); hvezda(c, cx + q[0] * R, cy + q[1] * R, 2, 0.5, { r: 4.5, zare: 16, jas: 1 }); }); });
    });
    c.restore();
    if (o.vyrez) { // výřez displeje kolem souhvězdí (minimapa ve stupni 3)
      var vz = M.souhvezdi.filter(function (s) { return s.id === o.vyrez[0]; })[0], vw = o.vyrez[1] * R, vh = o.vyrez[2] * R;
      c.strokeStyle = B.text; c.lineWidth = 1.5; c.strokeRect(cx + vz.stred[0] * R - vw / 2 + (o.vyrez[3] || 0) * R, cy + vz.stred[1] * R - vh / 2, vw, vh); }
    if (o.radiant) { var ra = rt(o.radiant); c.strokeStyle = rgba(B.text, 0.7); c.lineWidth = 1.2;
      for (var k2 = 0; k2 < 6; k2++) { var an = k2 * Math.PI / 3 + 0.3; c.beginPath(); c.moveTo(cx + ra[0] * R + Math.cos(an) * 5, cy + ra[1] * R + Math.sin(an) * 5); c.lineTo(cx + ra[0] * R + Math.cos(an) * 12, cy + ra[1] * R + Math.sin(an) * 12); c.stroke(); } }
    var obsazeno = [];
    if (o.mlhovina) { // Plejády v Býku: malá skvrna; text přes ni nesmí (Smaragd 1.7, O-1)
      var t = M.souhvezdi.filter(function (s) { return s.id === "Tau"; })[0], b = rt(t.cary[0][7]);
      var x = cx + b[0] * R, y = cy + b[1] * R; obsazeno.push({ x0: x - 16, x1: x + 16, y0: y - 16, y1: y + 16 }); var gg = c.createRadialGradient(x, y, 0, x, y, 14);
      gg.addColorStop(0, rgba(B.mlhovina, 0.7)); gg.addColorStop(1, rgba(B.mlhovina, 0)); c.fillStyle = gg; c.beginPath(); c.arc(x, y, 14, 0, 7); c.fill();
    }
    c.font = "600 12px " + pismo(); c.fillStyle = B.slabe; c.textAlign = "center"; c.textBaseline = "middle";
    var sv = o.svetove || ["S", "J", "V", "Z"];
    [[0, -1], [0, 1], [-1, 0], [1, 0]].forEach(function (b, i) { var q = rt(b); c.fillText(sv[i], cx + q[0] * (R + 10), cy + q[1] * (R + 10)); });
    if (o.popisky) {
      c.font = "12px " + pismo();
      var kand = M.souhvezdi.filter(function (s) { return (o.popiskyVse || hot(s) || s.id === o.zvyraznit || s.id === o.cerstve || (o.tier && s.tier === o.tier)) && s.alt >= 8; })
        .sort(function (a, b) { return (b.id === o.cerstve) - (a.id === o.cerstve) || (b.id === o.zvyraznit) - (a.id === o.zvyraznit) || b.alt - a.alt; });
      kand.forEach(function (s) {
        var q = rt(s.stred), t = s.jm[o.jazyk || "cs"], x = cx + q[0] * R, y = cy + q[1] * R, w = c.measureText(t).width + 6, h = 16;
        var bx = { x0: x - w / 2, x1: x + w / 2, y0: y - h / 2, y1: y + h / 2 };
        if (obsazeno.some(function (q) { return bx.x0 < q.x1 && bx.x1 > q.x0 && bx.y0 < q.y1 && bx.y1 > q.y0; })) return;
        obsazeno.push(bx);
        if (s.id === o.cerstve) { var vel = 16; c.font = "600 " + vel + "px " + pismo(); var w2 = c.measureText(t).width + 20, yy = y + Math.max(40, R * 0.2);
          c.fillStyle = rgba(B.nebe, 0.85); c.beginPath(); if (c.roundRect) c.roundRect(x - w2 / 2, yy - 15, w2, 30, 15); else c.rect(x - w2 / 2, yy - 15, w2, 30); c.fill();
          c.strokeStyle = B.limetka; c.lineWidth = 1.5; c.stroke(); c.fillStyle = B.text; c.fillText(t, x, yy); c.font = "12px " + pismo(); return; }
        c.fillStyle = s.id === o.zvyraznit ? B.text : rgba(B.text, 0.7); c.fillText(t, x, y);
      });
    }
  }

  /* Mlhovina: Plejády pod prachem, část rozhrnutá. */
  function mlhovina(p, o) {
    o = o || {}; var c = p.c, W = p.W, H = p.H, M = window.MIR.mlhovina;
    var box = { x: 30, y: H * 0.34, w: W - 60, h: H * 0.48 }, cx = box.x + box.w / 2, cy = box.y + box.h / 2, s = box.w / 2.6;
    var poz = function (h) { return [cx + h[0] * s, cy + h[1] * s]; };
    // modrá reflexní mlhovina
    M.hvezdy.forEach(function (h) { var q = poz(h), z = 90 - h[2] * 9, g = c.createRadialGradient(q[0], q[1], 0, q[0], q[1], z);
      g.addColorStop(0, rgba(B.mlhovina, 0.3)); g.addColorStop(1, rgba(B.mlhovina, 0)); c.fillStyle = g; c.beginPath(); c.arc(q[0], q[1], z, 0, 7); c.fill(); });
    // prach jako maska nízkého rozlišení
    var m = document.createElement("canvas"); m.width = 64; m.height = 48; var mc = m.getContext("2d"), r = rng(42), d = mc.createImageData(64, 48);
    for (var i = 0; i < 64 * 48; i++) { var ex = ((i % 64) - 31.5) / 32, ey = (Math.floor(i / 64) - 23.5) / 24, okraj = Math.max(0, Math.min(1, (1 - Math.hypot(ex, ey)) * 2.2)); var v = (0.72 + r() * 0.22) * okraj, pr = parseInt(B.prach.slice(1), 16); d.data[i * 4] = pr >> 16 & 255; d.data[i * 4 + 1] = pr >> 8 & 255; d.data[i * 4 + 2] = pr & 255; d.data[i * 4 + 3] = v * 255; }
    mc.putImageData(d, 0, 0);
    mc.globalCompositeOperation = "destination-out";
    (o.stopa || []).forEach(function (b) { var gx = b[0] * 64, gy = b[1] * 48, g = mc.createRadialGradient(gx, gy, 0, gx, gy, 7);
      g.addColorStop(0, "rgba(0,0,0,1)"); g.addColorStop(1, "rgba(0,0,0,0)"); mc.fillStyle = g; mc.beginPath(); mc.arc(gx, gy, 7, 0, 7); mc.fill(); });
    var nalezene = o.nalezene || [];
    M.hvezdy.forEach(function (h, i) { if (nalezene.indexOf(i) < 0) return; var q = poz(h); hvezda(c, q[0], q[1], h[2], h[3], { r: 4.5, zare: 22 }); });
    c.imageSmoothingEnabled = true; c.drawImage(m, box.x - 20, box.y - 20, box.w + 40, box.h + 40);
    M.hvezdy.forEach(function (h, i) { if (nalezene.indexOf(i) < 0) return; var q = poz(h);
      c.strokeStyle = rgba(B.limetka, 0.6); c.lineWidth = 1.5; c.beginPath(); c.arc(q[0], q[1], 14, 0, 7); c.stroke(); });
    if (o.prst) { c.strokeStyle = rgba(B.limetka, 0.5); c.lineWidth = 1.5; c.beginPath(); c.arc(box.x + o.prst[0] * box.w, box.y + o.prst[1] * box.h, 30, 0, 7); c.stroke(); }
    return { box: box };
  }

  /* Expozice: hvězdy kolem Polárky a stopy podle úhlu tahu (stupně). Sever: proti směru hodin. */
  function expozice(p, o) {
    o = o || {}; var c = p.c, W = p.W, H = p.H, P = window.MIR.pol;
    var cx = W / 2, cy = o.cy || H * 0.6, s = (W * 0.46) / 36, uhel = (o.uhel || 0) * Math.PI / 180;
    P.forEach(function (h) {
      var x = h[0] * s, y = h[1] * s, r = Math.hypot(x, y), a0 = Math.atan2(y, x);
      if (r > Math.max(W, H)) return;
      if (uhel > 0) { var k = barva(h[3]); c.strokeStyle = "rgba(" + k + "," + (o.vyvolano ? 0.85 : 0.6) + ")"; c.lineWidth = Math.max(0.8, 2.6 - 0.45 * h[2]);
        c.beginPath(); c.arc(cx, cy, r, a0, a0 - uhel, true); c.stroke(); }
      var a1 = a0 - uhel; hvezda(c, cx + Math.cos(a1) * r, cy + Math.sin(a1) * r, h[2], h[3], { jas: 0.9 });
    });
    hvezda(c, cx, cy, 2.0, 0.6, { r: 4, zare: 22 });
    if (o.voditko !== false && !o.vyvolano) {
      var R = o.R || W * 0.34; c.setLineDash([3, 7]); c.strokeStyle = rgba(B.slabe, 0.7); c.lineWidth = 2; c.beginPath(); c.arc(cx, cy, R, 0, 7); c.stroke(); c.setLineDash([]);
      var start = Math.PI / 2; c.strokeStyle = B.limetka; c.lineWidth = 3; c.lineCap = "round"; c.beginPath(); c.arc(cx, cy, R, start, start - uhel, true); c.stroke();
      var fx = cx + Math.cos(start - uhel) * R, fy = cy + Math.sin(start - uhel) * R;
      c.strokeStyle = rgba(B.limetka, 0.55); c.lineWidth = 1.5; c.beginPath(); c.arc(fx, fy, 28, 0, 7); c.stroke();
    }
    if (o.vyvolano) { var g = c.createRadialGradient(cx, cy, 0, cx, cy, W); g.addColorStop(0, rgba(B.sodik, 0.1)); g.addColorStop(1, rgba(B.sodik, 0)); c.fillStyle = g; c.fillRect(0, 0, W, H); }
    return { cx: cx, cy: cy };
  }


  /* Stupně 3–4 křivky obtížnosti: kousek na větší ploše (část mimo obrazovku, šipka u okraje)
     a dalekohled (slabé hvězdy jen v kruhu u palce). o.lupa = [x, y] v px, o.sipka = true. */
  function hledani(p, o) {
    o = o || {}; var c = p.c, W = p.W, H = p.H, O = window.MIR.orion;
    var box = { x: -W * 0.55, y: H * 0.30, w: W * 1.55, h: H * 0.62 };
    var u = umisti(O.kus, box), body = O.kus.map(u.f), slaba = o.slaba == null ? 5 : o.slaba, L = o.lupa, RL = 64;
    var vLupe = function (q) { return L && Math.hypot(q[0] - L[0], q[1] - L[1]) < RL; };
    if (L) { c.fillStyle = rgba(B.mapa, 0.5); c.beginPath(); c.arc(L[0], L[1], RL, 0, 7); c.fill(); }
    (O.okoli || []).forEach(function (h) { var q = u.f(h); if (q[0] < -10 || q[0] > W + 10 || q[1] < -10 || q[1] > H + 10) return;
      var vl = vLupe(q); if (h[2] > 4.5 && !vl) return; hvezda(c, q[0], q[1], vl ? h[2] - 1.2 : h[2], h[3]); });
    c.setLineDash([]); cara(c, body.slice(3, 5), B.limetka, 2.5, true);
    O.kus.forEach(function (s, i) {
      if (i === slaba && !vLupe(body[i])) return;
      hvezda(c, body[i][0], body[i][1], s[2], s[3], { r: (i === 3 || i === 4) ? 5.5 : 4.5, zare: 20, jas: (i === 3 || i === 4) ? 1 : 0.75 });
    });
    if (L) { cara(c, [body[4], L], B.limetka, 2.5, true); }
    if (L) { c.strokeStyle = rgba(B.text, 0.55); c.lineWidth = 2; c.beginPath(); c.arc(L[0], L[1], RL, 0, 7); c.stroke(); }
    if (o.sipka) { // část souhvězdí je vlevo za okrajem
      var y = body[1][1]; c.fillStyle = B.sodik; c.beginPath(); c.moveTo(10, y); c.lineTo(24, y - 10); c.lineTo(24, y + 10); c.closePath(); c.fill();
      c.font = "12px " + pismo(); c.fillStyle = B.slabe; c.textAlign = "start"; c.fillText("2 další", 30, y + 4);
    }
    return body;
  }


  /* Překážky (křivka obtížnosti): mraky zakryjí hvězdy, vláček satelitů je řada slabých bodů přes oblohu. */
  function prekazky(p, o) {
    o = o || {}; var c = p.c, W = p.W, H = p.H, r = rng(o.seed || 5);
    if (o.vlacek) { var v = o.vlacek, n = 22;
      for (var i = 0; i < n; i++) { var t = i / (n - 1), x = v[0] + (v[2] - v[0]) * t, y = v[1] + (v[3] - v[1]) * t;
        hvezda(c, x, y, 4.2 + r() * 0.8, 0.6, { r: 1.1, zare: 4, jas: 0.55 + r() * 0.3 }); } }
    if (o.mraky) {
      var m = document.createElement("canvas"); m.width = 48; m.height = 96; var mc = m.getContext("2d"), d = mc.createImageData(48, 96);
      var pr = parseInt(B.mrak.slice(1), 16), sit = [];
      for (var k = 0; k < 9; k++) sit.push([r() * 48, 20 + r() * 50, 6 + r() * 12]);
      for (var y = 0; y < 96; y++) for (var x = 0; x < 48; x++) { var a = 0;
        sit.forEach(function (q) { var dd = Math.hypot(x - q[0], (y - q[1]) * 1.6) / q[2]; a = Math.max(a, 1 - dd); });
        a = Math.max(0, Math.min(1, a * 1.8 + (r() - 0.5) * 0.15)); var i2 = (y * 48 + x) * 4;
        d.data[i2] = pr >> 16 & 255; d.data[i2 + 1] = pr >> 8 & 255; d.data[i2 + 2] = pr & 255; d.data[i2 + 3] = a * 235; }
      mc.putImageData(d, 0, 0); c.imageSmoothingEnabled = true;
      var ox = o.mraky[0] * W, oy = o.mraky[1] * H; c.drawImage(m, ox, oy, W * 0.9, H * 0.75);
    }
  }


  /* Meteorický roj: stopy vycházejí paprskovitě z radiantu (o.radiant v px, může být mimo obrazovku). */
  function meteory(p, o) {
    var c = p.c, W = p.W, H = p.H, r = rng(o.seed || 11), R = o.radiant;
    for (var i = 0; i < (o.pocet || 5); i++) {
      var x1 = 48 + r() * (W - 96), y1 = H / 3 + 32 + r() * (H * 0.82 - H / 3 - 64);
      var dx = x1 - R[0], dy = y1 - R[1], d = Math.hypot(dx, dy), L = 60 + r() * 60, x0 = x1 - dx / d * L, y0 = y1 - dy / d * L;
      var g = c.createLinearGradient(x0, y0, x1, y1); g.addColorStop(0, rgba(B.text, 0)); g.addColorStop(1, rgba(B.text, 0.9));
      c.strokeStyle = g; c.lineWidth = 1.8; c.lineCap = "round"; c.beginPath(); c.moveTo(x0, y0); c.lineTo(x1, y1); c.stroke();
      hvezda(c, x1, y1, 1.5, 0.3, { r: 1.8, zare: 9 });
      if (o.zachycene && i < o.zachycene) { c.strokeStyle = rgba(B.limetka, 0.6); c.lineWidth = 1.5; c.beginPath(); c.arc(x1, y1, 32, 0, 7); c.stroke(); }
    }
  }

  /* --- Fáze 3 (detail C) --- */
  // Kousek libovolného souhvězdí z mapových dat (body čáry + jasnost nejbližší hvězdy pozadí)
  function kusZDat(id, n) {
    var M = window.MIR, s = M.souhvezdi.filter(function (x) { return x.id === id; })[0], body = s.cary[0].slice(0, n || 99);
    return body.map(function (b) { var best = null, bd = 1e9;
      M.pozadi.forEach(function (q) { var d = Math.hypot(q[0] - b[0], q[1] - b[1]); if (d < bd) { bd = d; best = q; } });
      return [b[0] * 1000, b[1] * 1000, best && bd < 0.012 ? best[2] : 4.4, best && bd < 0.012 ? best[3] : 0.6]; });
  }
  /* Tah na kousku z dat. o.id, o.n (kolik bodů), o.spojeno, o.prst, o.voditko 'cele' | 'usek', o.mezMag (mlha), o.lupa [x, y] (dalekohled), o.duch (3 s „duch prstu“) */
  function kus(p, o) {
    var c = p.c, W = p.W, H = p.H, M = window.MIR, K = kusZDat(o.id, o.n);
    var ro = (o.rot || 0) * Math.PI / 180, mx = 0, my = 0; K.forEach(function (k) { mx += k[0] / K.length; my += k[1] / K.length; });
    var rk = function (b) { var dx = b[0] - mx, dy = b[1] - my; return [mx + dx * Math.cos(ro) - dy * Math.sin(ro), my + dx * Math.sin(ro) + dy * Math.cos(ro)].concat(b.slice(2)); };
    K = K.map(rk);
    var box = o.box || { x: 56, y: Math.max(H * 0.40, 190), w: W - 112, h: H * 0.78 - Math.max(H * 0.40, 190) };
    var u = umisti(K, box), body = K.map(u.f), L = o.lupa, RL = 64, mez = o.mezMag || 5.0;
    var vLupe = function (q) { return L && Math.hypot(q[0] - L[0], q[1] - L[1]) < RL; };
    if (L) { c.fillStyle = rgba(B.mapa, 0.5); c.beginPath(); c.arc(L[0], L[1], RL, 0, 7); c.fill(); }
    M.pozadi.forEach(function (h) { var q = u.f(rk([h[0] * 1000, h[1] * 1000])); if (q[0] < -10 || q[0] > W + 10 || q[1] < -10 || q[1] > H + 10) return;
      if (h[2] > mez && !vLupe(q)) return; hvezda(c, q[0], q[1], h[2], h[3]); });
    var n = o.spojeno || 0;
    var zbyva = o.voditko === "usek" ? body.slice(Math.max(0, n - 1), n + 1) : body.slice(Math.max(0, n - 1));
    c.setLineDash([3, 7]); cara(c, zbyva, rgba(B.slabe, 0.7), 2); c.setLineDash([]);
    if (n > 1) cara(c, body.slice(0, n), B.limetka, 2.5, true);
    K.forEach(function (s, i) { var spoj = i < n; if (s[2] > mez && !vLupe(body[i]) && !spoj) return;
      hvezda(c, body[i][0], body[i][1], s[2], s[3], { r: spoj ? 5.5 : 4.5, zare: spoj ? 26 : 18, jas: spoj ? 1 : 0.75 }); });
    if (L) { if (n > 0) cara(c, [body[n - 1], L], B.limetka, 2.5, true); c.strokeStyle = rgba(B.text, 0.55); c.lineWidth = 2; c.beginPath(); c.arc(L[0], L[1], RL, 0, 7); c.stroke(); }
    if (o.prst && n > 0 && n < body.length) { var a = body[n - 1], b = body[n], fx = a[0] + (b[0] - a[0]) * 0.55, fy = a[1] + (b[1] - a[1]) * 0.55;
      cara(c, [a, [fx, fy]], B.limetka, 2.5, true); c.strokeStyle = rgba(B.limetka, 0.55); c.lineWidth = 1.5; c.beginPath(); c.arc(fx, fy, 28, 0, 7); c.stroke(); }
    if (o.duch) { var d0 = body[0], d1 = body[1]; c.fillStyle = rgba(B.text, 0.18); c.beginPath(); c.arc(d0[0] + (d1[0] - d0[0]) * 0.3, d0[1] + (d1[1] - d0[1]) * 0.3, 22, 0, 7); c.fill();
      c.strokeStyle = rgba(B.text, 0.35); c.lineWidth = 1.5; c.beginPath(); c.arc(d0[0], d0[1], 28, 0, 7); c.stroke(); }
    return body;
  }
  // Letadlo: bílý záblesk, červené a zelené poziční světlo, slabá stopa za ním (přelet 15–30 s)
  function letadlo(p, o) {
    var c = p.c, x = o.x, y = o.y, dx = o.dx || -1, dy = o.dy || 0.18;
    for (var i = 1; i <= 6; i++) { c.fillStyle = rgba(B.text, 0.16 - i * 0.02); c.beginPath(); c.arc(x - dx * i * 16, y - dy * i * 16, 1.6, 0, 7); c.fill(); }
    var g = c.createRadialGradient(x, y, 0, x, y, 18); g.addColorStop(0, rgba(B.text, 0.9)); g.addColorStop(1, rgba(B.text, 0));
    c.fillStyle = g; c.beginPath(); c.arc(x, y, 18, 0, 7); c.fill();
    c.fillStyle = B.sodik; c.beginPath(); c.arc(x - 7, y + 2, 2.2, 0, 7); c.fill();
    c.fillStyle = B.limetka; c.beginPath(); c.arc(x + 7, y - 2, 2.2, 0, 7); c.fill();
  }
  // Mlha a opar u obzoru: světlejší vzduch zdola, hvězdy nad 3,5 mag mimo dalekohled kreslí volající bez nich (o.mezMag)
  function mlha(p, o) {
    var c = p.c, W = p.W, H = p.H, g = c.createLinearGradient(0, H * 0.25, 0, H);
    g.addColorStop(0, rgba(B.srst, 0)); g.addColorStop(0.6, rgba(B.srst, 0.16)); g.addColorStop(1, rgba(B.srst, 0.3));
    c.fillStyle = g; c.fillRect(0, 0, W, H);
  }
  // Santa se soby: osvětlená silueta jako letadlo (jen 20.–26. 12., až po tahu). Bez postav z cizích děl.
  function santa(p, o) {
    var c = p.c, x = o.x, y = o.y, s = o.s || 1, k = rgba(B.text, 0.85);
    c.save(); c.translate(x, y); c.scale(s, s); c.strokeStyle = k; c.fillStyle = k; c.lineWidth = 1.6; c.lineCap = "round";
    for (var i = 0; i < 4; i++) { var rx = -60 + i * 22, ry = -10 - i * 5;
      c.beginPath(); c.ellipse(rx, ry, 8, 3.5, -0.15, 0, 7); c.fill();
      c.beginPath(); c.moveTo(rx - 5, ry + 2); c.lineTo(rx - 8, ry + 9); c.moveTo(rx + 5, ry + 2); c.lineTo(rx + 8, ry + 8);
      c.moveTo(rx - 7, ry - 1); c.lineTo(rx - 11, ry - 6); c.lineTo(rx - 14, ry - 11); c.moveTo(rx - 11, ry - 6); c.lineTo(rx - 9, ry - 11); c.stroke(); }
    c.beginPath(); c.moveTo(-64, -9); c.lineTo(28, -32); c.strokeStyle = rgba(B.text, 0.4); c.lineWidth = 1; c.stroke();
    c.fillStyle = k; c.beginPath(); c.moveTo(30, -34); c.lineTo(58, -40); c.lineTo(60, -28); c.lineTo(34, -24); c.closePath(); c.fill();
    c.beginPath(); c.arc(50, -44, 5, 0, 7); c.fill();
    c.fillStyle = B.sodik; c.beginPath(); c.arc(28, -34, 2.2, 0, 7); c.fill();
    c.restore();
  }
  // Kde kreslit mapu: nad listem (kompaktní), nebo vedle něj (střední a široká, list jako panel v polovině)
  function oblast(p, o) {
    o = o || {}; var l = document.querySelector(".list"), top = 64 + 22, x0 = 24, x1 = p.W - 24, dole = p.H - 32, r = l && l.getBoundingClientRect();
    if (r && r.width > 0 && r.width < p.W * 0.62) { if (r.left > p.W / 2) x1 = r.left - 24; else x0 = r.right + 24; }
    else if (r && r.width > 0) dole = r.top - 22;
    var R = Math.max(40, Math.min((x1 - x0) / 2 - 14, (dole - top) / 2, o.max || 9999));
    return { cx: (x0 + x1) / 2, cy: top + (dole - top) / 2, R: R };
  }

  /* Karta souhvězdí: celé souhvězdí z dat (všechny čáry), hotové kousky limetkou, zbytek čárkovaně */
  function portret(p, o) {
    var c = p.c, W = p.W, H = p.H, M = window.MIR, s = M.souhvezdi.filter(function (x) { return x.id === o.id; })[0];
    c.fillStyle = B.nebe; c.fillRect(0, 0, W, H);
    var body = []; s.cary.forEach(function (ca) { body = body.concat(ca); });
    var x0 = Math.min.apply(null, body.map(function (b) { return b[0]; })), x1 = Math.max.apply(null, body.map(function (b) { return b[0]; }));
    var y0 = Math.min.apply(null, body.map(function (b) { return b[1]; })), y1 = Math.max.apply(null, body.map(function (b) { return b[1]; }));
    var okr = o.okraj != null ? o.okraj : 48, k = Math.min((W - okr) / (x1 - x0 || 1), (H - okr) / (y1 - y0 || 1)), ox = W / 2 - (x0 + x1) / 2 * k, oy = H / 2 - (y0 + y1) / 2 * k;
    var f = function (b) { return [ox + b[0] * k, oy + b[1] * k]; };
    if (!o.bezPozadi) M.pozadi.forEach(function (h) { var q = f(h); if (q[0] < 0 || q[0] > W || q[1] < 0 || q[1] > H || h[2] > 5.2) return; hvezda(c, q[0], q[1], h[2], h[3], { r: Math.max(0.6, velikost(h[2]) * 0.8) }); });
    var hot = o.hotovo || 0, vse = s.cary[0].length;
    s.cary.forEach(function (ca) { var b = ca.map(f), n = Math.round(b.length * hot / 3);
      if (n > 1) cara(c, b.slice(0, n), B.limetka, 2, true);
      c.setLineDash([3, 7]); cara(c, b.slice(Math.max(0, n - 1)), rgba(B.slabe, 0.7), 2); c.setLineDash([]);
      b.forEach(function (q) { hvezda(c, q[0], q[1], 2.5, 0.6, { r: 3.2, zare: 12, jas: 0.9 }); }); });
    return vse;
  }
  /* Zástupce astronomické fotky v náčrtu (skutečné fotky ESO/NASA/NOIRLab vybírá vývojář podle licence) */
  function foto(p, o) {
    var c = p.c, W = p.W, H = p.H, r = rng(o.seed || 7); c.fillStyle = B.nebe; c.fillRect(0, 0, W, H);
    (o.barvy || ["#c45a8a", "#3fa7a0"]).forEach(function (b, i) { for (var j = 0; j < 7; j++) {
      var x = W * (0.3 + r() * 0.4), y = H * (0.3 + r() * 0.4), rr = Math.min(W, H) * (0.18 + r() * 0.3), g = c.createRadialGradient(x, y, 0, x, y, rr);
      g.addColorStop(0, rgba(b, 0.30 - i * 0.08)); g.addColorStop(1, rgba(b, 0)); c.fillStyle = g; c.fillRect(0, 0, W, H); } });
    if (o.silueta) { c.fillStyle = B.nebe; c.beginPath(); c.moveTo(W * 0.42, H); c.lineTo(W * 0.44, H * 0.55); c.quadraticCurveTo(W * 0.5, H * 0.32, W * 0.6, H * 0.4); c.lineTo(W * 0.56, H * 0.5); c.lineTo(W * 0.6, H); c.fill(); }
    for (var i = 0; i < 160; i++) hvezda(c, r() * W, r() * H, 3 + r() * 3, r() * 1.4, { r: 0.4 + r() * 0.9, zare: 0 });
  }

  // Pod text na nebi (nápověda, HUD) ztmaví scénu, aby text neležel přes mlhovinu (≥ 4,5 : 1)
  function podText(p) {
    var c = p.c, cv = c.canvas.getBoundingClientRect();
    document.querySelectorAll(".napoveda, .hud .zacatek").forEach(function (e) {
      var r = e.getBoundingClientRect(); if (!r.width) return;
      var x = r.left - cv.left - 16, y = r.top - cv.top - 12, w = r.width + 32, h = r.height + 24;
      c.fillStyle = rgba(B.nebe, 0.92); c.beginPath(); if (c.roundRect) c.roundRect(x, y, w, h, 16); else c.rect(x, y, w, h); c.fill();
    });
  }
  function ztlum(p, a) { p.c.fillStyle = "rgba(0,0,0," + a + ")"; p.c.fillRect(0, 0, p.W, p.H); }

  window.MO = { portret: portret, foto: foto, podText: podText, kus: kus, kusZDat: kusZDat, letadlo: letadlo, mlha: mlha, santa: santa, oblast: oblast, platno: platno, pozadi: pozadi, hvezda: hvezda, tah: tah, mapa: mapa, mlhovina: mlhovina, expozice: expozice, hledani: hledani, prekazky: prekazky, meteory: meteory, ztlum: ztlum, B: B };

  // Spustí kreslení po načtení písma a při změně velikosti
  window.MO.kresli = function (fn) {
    var cv = document.getElementById("platno");
    function go() { var p = platno(cv); fn(p); }
    (document.fonts ? document.fonts.ready : Promise.resolve()).then(go);
    window.addEventListener("resize", go);
  };
})();
