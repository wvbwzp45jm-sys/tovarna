# Smaragd 2.6.1: nadpis bez obrysu, zdroje plynou s textem

**Stav: VYDÁNO 27. 12. 2026.** Schválil Vojta 27. 12. v kartách: „Ano, zrušit“ (rámeček kolem nadpisu) a „Ano“ (zdroje), předala hlavní Minie.

**Co se mění** (`komponenty.css`)
1. `:is(h1, h2, h3)[tabindex="-1"]:focus-visible { outline: none }`. Fokus na nadpisu zůstává.
2. Odkazy v `.karta-foto > figcaption` a `.karta-zdroje` jsou v textu, dotykovou výšku 44 px drží padding.

## Brána
**Kritik** (nezávislý, jen z kódu): „vydat po opravách“, P0 žádný. Opravu už znovu neviděl.
- P1: záloha pro prohlížeče bez jednotky `lh` nefungovala, na iOS 16.0 až 16.3 by se odkazy překrývaly → jednotka `lh` odstraněna.
- P2: krátký odkaz (autor „NASA“, zdroj „ČSÚ“) už nemá šířku 44 px, jen výšku. Přijato: jinak by odkaz nemohl plynout s textem. Přímý odkaz na licenci šířku 44 px má.

**Měření** v prohlížeči po opravě: 324 sestav (cs, th, ar, ja, hi, vi; 320, 390 a 768 px; písmo 100, 150 a 200 %; výchozí větev, Studio, Dokumenty; dlouhé i krátké názvy). Bez přetečení, výška odkazu nejméně 43,98 px, překryv sousedních odkazů nejvýš 1,3 px. Obrys: `h1` až `h3` s `tabindex="-1"` žádný; tlačítko, odkaz, `input`, `textarea`, `select`, `summary` i nadpis s `tabindex="0"` 2 px. Kontrast se neměřil znovu, barvy se nemění.

**Neověřeno:** iPhone, Safari (ani starší bez `lh`), VoiceOver.
