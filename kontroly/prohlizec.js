// Kontrola vykreslené stránky podle pravidel [A] továrny (pravidla/RECENZE.md).
// Vlož celý obsah do konzole / javascript_tool; výsledkem je objekt s nálezy.
// Kontroluje jen to, co je právě vidět v DOM (aktivní obrazovku). Bez závislostí.
(() => {
  const VW = innerWidth, VH = innerHeight;
  const vidim = el => {
    const s = getComputedStyle(el);
    if (s.display === "none" || s.visibility === "hidden" || +s.opacity === 0) return false;
    const r = el.getBoundingClientRect();
    return r.width > 0 && r.height > 0 && !el.closest("[hidden],[aria-hidden=true],template");
  };
  const popis = el => {
    let t = (el.getAttribute("aria-label") || el.innerText || el.value || el.title || "").trim().replace(/\s+/g, " ");
    let id = el.tagName.toLowerCase() + (el.id ? "#" + el.id : "") + (el.classList.length ? "." + [...el.classList].slice(0, 3).join(".") : "");
    return (id + (t ? " „" + t.slice(0, 40) + "“" : "")).slice(0, 90);
  };
  const rgb = c => {
    const m = c.match(/-?[\d.]+/g); if (!m) return null;
    const v = m.map(Number);
    if (c.startsWith("color(srgb")) return [v[0] * 255, v[1] * 255, v[2] * 255, v[3] ?? 1];
    if (c.startsWith("rgb")) return v;
    return null; // oklch, lab…: neměřím
  };
  const lum = ([r, g, b]) => { const f = v => (v /= 255) <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b); };
  const smichej = (horni, spodni) => { const a = horni[3] ?? 1; return [0, 1, 2].map(i => horni[i] * a + spodni[i] * (1 - a)); };
  const pozadi = el => {
    const vrstvy = [];
    for (let e = el; e; e = e.parentElement) {
      const s = getComputedStyle(e);
      if (s.backgroundImage && s.backgroundImage !== "none") return null; // obrázek nebo přechod: neměřím
      const c = rgb(s.backgroundColor);
      if (c && (c[3] ?? 1) > 0) { vrstvy.push(c); if ((c[3] ?? 1) >= 1) break; }
    }
    let barva = [255, 255, 255];
    for (const v of vrstvy.reverse()) barva = smichej(v, barva);
    return barva;
  };
  const vysledek = { velikost: VW + "×" + VH, rezim: matchMedia("(prefers-color-scheme: dark)").matches ? "tmavý" : "světlý",
    pretece: null, malyDotyk: [], malyDotykVTextu: [], malePismo: [], kontrast: [], hlavniTlacitka: 0, emoji: [], bezNazvu: [], nadOhybem: [] };

  // R2 přetečení
  const sirka = document.documentElement.scrollWidth;
  if (sirka > VW + 1) {
    const viny = [...document.querySelectorAll("body *")].filter(e => vidim(e) && e.getBoundingClientRect().right > VW + 1).slice(0, 5).map(popis);
    vysledek.pretece = { sirka, viny };
  }

  // P2 dotyk + P4 názvy
  const ovladani = [...document.querySelectorAll("a[href], button, input:not([type=hidden]), select, textarea, summary, [role=button], [role=tab], [role=link], [tabindex]:not([tabindex='-1'])")].filter(vidim);
  for (const el of ovladani) {
    const r = el.getBoundingClientRect();
    const vText = el.tagName === "A" && getComputedStyle(el).display === "inline" && [...el.parentElement.childNodes].some(n => n !== el && n.nodeType === 3 && n.textContent.trim());
    let w = r.width, h = r.height;
    const lbl = el.matches("input[type=checkbox], input[type=radio]") && el.closest("label");
    if (lbl) { const lr = lbl.getBoundingClientRect(); w = Math.max(w, lr.width); h = Math.max(h, lr.height); }
    if (w < 43.5 || h < 43.5) (vText ? vysledek.malyDotykVTextu : vysledek.malyDotyk).push(`${popis(el)} ${Math.round(w)}×${Math.round(h)}`);
    const nazev = (el.getAttribute("aria-label") || el.getAttribute("aria-labelledby") || el.innerText || el.value || el.title || el.getAttribute("alt") || (el.labels && el.labels[0] && el.labels[0].innerText) || el.querySelector("img[alt],svg title")?.textContent || "").trim();
    if (!nazev && !el.matches("input[type=checkbox], input[type=radio]") || (el.matches("input[type=checkbox], input[type=radio]") && !el.closest("label") && !el.getAttribute("aria-label"))) vysledek.bezNazvu.push(popis(el));
  }
  for (const img of document.querySelectorAll("img")) if (vidim(img) && !img.hasAttribute("alt")) vysledek.bezNazvu.push(popis(img) + " (img bez alt)");

  // R3 hlavní tlačítka
  vysledek.hlavniTlacitka = [...document.querySelectorAll(".tlacitko.hlavni")].filter(vidim).length;

  // P1 kontrast, P3 písmo, K1 emoji — jen prvky s vlastním textem
  const EMOJI = /[\u{1F300}-\u{1FAFF}\u{2600}-\u{27BF}\u{1F000}-\u{1F2FF}⭐]/u;
  const videno = new Set();
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, { acceptNode: n => n.textContent.trim() ? 1 : 2 });
  while (walker.nextNode()) {
    const el = walker.currentNode.parentElement;
    if (!el || videno.has(el) || !vidim(el) || el.closest("script,style,noscript,svg")) continue;
    videno.add(el);
    const s = getComputedStyle(el), px = parseFloat(s.fontSize), tucne = +s.fontWeight >= 700;
    if (px < 11.5) vysledek.malePismo.push(`${popis(el)} ${px}px`);
    const bg = pozadi(el), fg = rgb(s.color);
    if (bg && fg) {
      const f = smichej(fg, bg), [a, b] = [lum(f), lum(bg)].sort((x, y) => y - x), k = (a + 0.05) / (b + 0.05);
      const prah = (px >= 24 || (px >= 18.66 && tucne)) ? 3 : 4.5;
      if (k < prah - 0.05) vysledek.kontrast.push(`${popis(el)} ${k.toFixed(2)}:1 (min ${prah})`);
    }
    if (EMOJI.test(walker.currentNode.textContent)) vysledek.emoji.push(popis(el));
    const r = el.getBoundingClientRect();
    if (r.top < VH && r.bottom > 0 && /^H[1-3]$/.test(el.tagName)) vysledek.nadOhybem.push(el.innerText.trim().slice(0, 40));
  }
  for (const k of ["malyDotyk", "malyDotykVTextu", "malePismo", "kontrast", "emoji", "bezNazvu"]) {
    const v = vysledek[k]; vysledek[k] = { pocet: v.length, prvni: [...new Set(v)].slice(0, 8) };
  }
  vysledek.vyskaStranky = document.documentElement.scrollHeight;
  vysledek.obrazovek = +(document.documentElement.scrollHeight / VH).toFixed(1);
  vysledek.zelene = !vysledek.pretece && !vysledek.malyDotyk.pocet && !vysledek.malePismo.pocet && !vysledek.kontrast.pocet && vysledek.hlavniTlacitka <= 1 && !vysledek.bezNazvu.pocet;
  return vysledek;
})();
