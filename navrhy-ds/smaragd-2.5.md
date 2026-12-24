# Smaragd 2.5: společné obrazovky her a appek (návrh)

**Stav: NEVYDÁNO, čeká na výslovné Vojtovo OK** (otázka „Společné obrazovky her“ v `~/minie/data/ukoly-vojta.md`, sekce 0). Vojta 24. 12. 2026 rozhodl, že všechny appky mají stejné platformní funkce (`PLATFORMA.md`). To je rozhodnutí o platformě. K obrázku `~/minie/data/hlaseni/spolecne-obrazovky.jpg` se nevyjádřil.

**Co smí Továrna už teď:** stavět společné obrazovky v appkách z hotových tříd Smaragdu 2.4.7, podle PLATFORMA.md. Nové třídy níž patří do CSS appky, ne do Smaragdu. Mirasky se kvůli tomu nepřestavují.

Maketa: `~/minie/projekty/tovarna/nahledy/mapemo-vzhled/spolecne.js` (`o=sUvod|sNastaveni|sObchod|sDeveloper`, `a=mapemo|mirasky`, `s=1|2`).

## Kostra (jedna, appka dodá data)
| Obrazovka | Pořadí | Co dodá appka |
|---|---|---|
| Onboarding | obrázek, nadpis, jedna až dvě věty, nejvýš dvě tlačítka v `.akce` dole | obrázek ze svého světa, texty, kroky |
| Nastavení | Zvuk a vibrace · Čtení a pohyb · Hra · Aplikace; dole verze, build, hash | jen řádky skupiny Hra, Připomínky v ní poslední |
| Obchod | všechno dohromady s obrázkem · Po jednom · Tvoje · Obnovit nákupy | jméno, obrázky, položky; cena vždy z obchodu |
| Developer (anglicky) | Build · Time · New user · vlastní část · Sound · Store and ads | vlastní část |

- Skládá se z `.hlavicka-pod`, `.oddil`, `.karta`, `.spinac`, `button.radek`, `.prepinac`, `.stitek.ok`, `.tlacitka`.
- Řádek, který v appce nic nedělá, se nevykreslí. Developer v ostrém sestavení není vůbec (PLATFORMA C2).
- Hlavní zelené tlačítko je na obrazovce jedno: v obchodě u celku, položky mají obyčejné.

## Nové třídy
```css
/* 2.5: položka obchodu (obrázek, jméno, popis, akce); na úzké a s velkým písmem se akce zalomí pod text */
.polozka { display: flex; flex-wrap: wrap; gap: var(--m-3); align-items: center; padding: var(--m-3) 0; }
.polozka + .polozka { border-top: 1px solid var(--linka); }
.polozka > .obrazek { flex: none; width: 72px; height: 72px; border-radius: var(--zaobleni-s); overflow: hidden; }
.polozka > .popis { flex: 1 1 4.5rem; min-width: 0; }
.polozka small { display: block; color: var(--slabe); font-size: var(--vel-s); line-height: 1.35; }
/* 2.5: verze a build na konci Nastavení */
.verze { text-align: center; margin: var(--m-4) 0 0; color: var(--slabe); font-size: var(--vel-s); }
```

## Ověřeno a neověřeno
Ověřeno na maketě: 390 px obě větve, 320 px s písmem 200 % v podobě pro Mapemo.
**Před vydáním zbývá:** Mirasky na 320 px a 200 %, nezávislý kritik, měření tříd přejmenovaných z makety (`.zb` → `.polozka`), arabština, od 600 px dva sloupce, telefon.
