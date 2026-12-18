// Smaragd 2.0 „Sklo“ (D30): chování skleněné vrstvy. Bez knihoven, pasivní posluchače.
// 1) Rolování dolů zmenší lištu na ikony, nahoru ji vrátí. 2) Když velký nadpis odroluje, objeví se titulek ve skle.
(() => {
  const html = document.documentElement;
  let posledni = scrollY, cekam = false;
  addEventListener("scroll", () => {
    if (cekam) return; cekam = true;
    requestAnimationFrame(() => {
      const y = scrollY, dolu = y > posledni + 4, nahoru = y < posledni - 4;
      if (dolu && y > 80) html.classList.add("sklo-sbalena");
      if (nahoru || y < 80) html.classList.remove("sklo-sbalena");
      posledni = y; cekam = false;
      titulek();
    });
  }, { passive: true });
  const t = document.createElement("div"); t.className = "sklo-titulek"; t.setAttribute("aria-hidden", "true"); document.body.append(t);
  function titulek() {
    const h1 = document.querySelector("main:not([hidden]) .hlavicka h1");
    const videt = h1 && h1.getBoundingClientRect().bottom < 8;
    if (h1) t.textContent = h1.textContent;
    t.classList.toggle("videt", !!videt);
  }
  addEventListener("hashchange", () => { html.classList.remove("sklo-sbalena"); setTimeout(titulek, 50); });
})();
