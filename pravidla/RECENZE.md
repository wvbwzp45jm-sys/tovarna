# Pravidla recenze

Verze 1.1 (16. 12. 2026, + R9–R13 z pravidel rozložení Smaragdu 1.2). Každý nález se odkazuje na ID. **[A]** = měří `kontroly/` (recenzent výsledek jen převezme), **[R]** = posuzuje recenzent.

Závažnost: **0** není problém · **1** kosmetika · **2** menší (zdrží, zmate) · **3** velký (úkol jde splnit jen s potížemi nebo ho člověk nedokončí) · **4** blokuje (úkol nejde, ztráta dat, rozpor nápovědy s chováním).

**Brána projde:** všechna [A] zelená, žádná 3–4, dvojky mají opravu nebo zapsaný důvod.

## P · Přístupnost
| ID | Pravidlo | Typ | Výchozí závažnost |
|---|---|---|---|
| P1 | Kontrast textu ≥ 4,5:1, velkého textu (≥ 24 px, nebo ≥ 18,7 px tučně) ≥ 3:1, ikon a ovládacích prvků ≥ 3:1; světlý i tmavý režim | A | 3 |
| P2 | Dotyková plocha ≥ 44 × 44 px, mezi sousedními plochami ≥ 8 px. Odkaz uvnitř věty je výjimka (min. 24 px řádek). | A | 2 (pod 24 px: 3) |
| P3 | Písmo ≥ 12 px; zvětšení textu na 200 % nic neořízne | A | 2 |
| P4 | Každý ovládací prvek má přístupný název, obrázky alt, pole popisek | A | 3 |
| P5 | Informace se nepředává jen barvou; fokus je vidět a nic ho nezakrývá; při `prefers-reduced-motion` se nic nehýbe; tažení má alternativu klepnutím | R | 2 |

## R · Rozložení
| ID | Pravidlo | Typ | Výchozí závažnost |
|---|---|---|---|
| R1 | Obrazovka odpovídá jedné šabloně Smaragdu a má jeden hlavní úkol | R | 2 |
| R2 | Mezery jen ze škály 4 px a tokenů; na 320 px nic nepřetéká vodorovně | A | 2 (přetečení: 3) |
| R3 | Jedna hlavní akce na obrazovku, nejvýš jedno plné zelené tlačítko, hlavní akce v dosahu palce (spodní polovina nebo hlavička) | R/A | 2 |
| R4 | Hlavní otázku obrazovky zodpoví první pohled bez rolování (390 × 844) | R | 3 na úvodní obrazovce, jinde 2 |
| R5 | Hierarchie nejvýš 3 úrovně; stejně důležité vypadá stejně, nestejně důležité se liší velikostí nebo pořadím | R | 2 |
| R6 | Navigace 3–5 cílů, na všech obrazovkách stejná, je vidět, kde jsem, zpět vlevo nahoře | R | 3 |
| R7 | Rozložení se přizpůsobí velikosti okna (kompaktní / střední / široká), na široké obrazovce není jen roztažený mobil; na skládačce a dvou displejích nic důležitého neleží přes pant | R | 2 |
| R8 | Náhledový seznam nejvýš 3 položky + „Všechny“; dlouhý text sbalený | R | 2 |
| R9 | Obrazovka odpovídá jedné ze 7 šablon README Smaragdu (Přehled, Seznam, Detail, Formulář, Projekt, Stav, Hra): pořadí bloků a „nepatří sem“. `data-sablona` na `.obrazovka` je doporučený. | R | 2 |
| R10 | Na 360, 768 a 1280 px nic nepřetéká vodorovně a obsah nepřekročí max. šířku (čtení 720, přehled 1 040). Na 768 jsou karty ve 2 sloupcích s mezerou přes střed okna. | A | 2 |
| R11 | Úvodní obrazovka (Přehled) se na 390 × 844 vejde do 1 obrazovky včetně lišty a safe area, dlaždice projektů jsou celé nad ohybem | A | 3 |
| R12 | Přes pant a ohyb jde jen pozadí (text, ovládání ani obrázek s informací ne). Ověřuje se emulací Dua v Chrome DevTools a Android emulátorem skládačky (kniha i stolek). | R | 3 |
| R13 | Navigace má 3–5 cílů a od 840 px je vlevo jako postranní panel; na každé šířce nejvýš 1 viditelné `.tlacitko.hlavni` | A | 2 |

## K · Konzistence
| ID | Pravidlo | Typ | Výchozí závažnost |
|---|---|---|---|
| K1 | Jen tokeny (žádné hex), písma Smaragdu, ikony ze sady, žádné emoji v rozhraní | A | 1 (emoji v navigaci: 2) |
| K2 | Stejný prvek se chová stejně (co vypadá jako odkaz, je odkaz; co jde odškrtnout, vypadá jako úkol) | R | 3 |
| K3 | Stejná věc se jmenuje všude stejně; stejný typ čísla znamená všude totéž; dlaždice jen pro souměřitelné věci | R | 2 |
| K4 | Komponenty Smaragdu, žádné vlastní náhražky existujících komponent | R | 1 |

## O · Obsah
| ID | Pravidlo | Typ | Výchozí závažnost |
|---|---|---|---|
| O1 | Tón Smaragdu: nejdřív výsledek, tlačítka jsou slovesa, bez žargonu (launchd, sudo, Sonnet, API…) v rodinném rozhraní, bez `alert()` | R/A | 2 |
| O2 | Formát čísel, data, času a měny podle Smaragdu | R | 1 |
| O3 | Každý seznam a karta má prázdný stav, načítání, chybu a offline | R | 2 |
| O4 | Česky; cizí texty z dat (počasí, kalendář) přeložené nebo skryté | R | 1 |

## U · Použitelnost
Nielsenových 10 heuristik (stav systému, shoda se světem, kontrola a svoboda, konzistence, prevence chyb, rozpoznání místo vybavování, flexibilita, minimalismus, zotavení z chyb, nápověda). ID nálezu: U1–U10. Závažnost podle stupnice výše.

## T · Technika
| ID | Pravidlo | Typ | Výchozí závažnost |
|---|---|---|---|
| T1 | První načtení na mobilu < 2,5 s (LCP), odezva na klepnutí < 100 ms | A | 2 |
| T2 | 0 chyb v konzoli; funguje offline s posledními daty | A | 3 |

## H · Hry
| ID | Pravidlo | Typ | Výchozí závažnost |
|---|---|---|---|
| H1 | Nápověda odpovídá chování | R | 4 |
| H2 | Rodinná obtížnost: časová okna ≥ 1,5 s | A | 3 |
| H3 | Ovládání palcem, cíl jasný do 10 s | R | 3 |
| H4 | Menu, ikona a úvod podle Smaragdu; scéna smí mít vlastní styl | R | 1 |

## Vzorové případy (kalibrace)

Skutečné chyby, které má recenze chytit. Přidávají se po každé zakázce.

| Datum | Případ | Pravidlo | Záv. |
|---|---|---|---|
| 2026-12-11 | Domov: obrazovka Dnes měla ~5 výšek obrazovky, počasí a kalendář až na 3. obrazovce | R4 | 3 |
| 2026-12-11 | Domov: řádky vypadají stejně, ale odškrtnout jde jen část | K2 | 3 |
| 2026-12-11 | Domov: datum jednou znamená přidání, jindy termín | K3 | 2 |
| 2026-12-11 | Domov: žargon v rodinné appce (sudo, launchd, Ollama) | O1 | 2 |
| 2026-12-11 | Domov: hlavička neříká, ve které sekci jsem | R6 | 2 |
| 2026-12-13 | Domov: Přehled má 8 dlaždic, čísla znamenají pokaždé něco jiného (úkoly, položky, „hráno“, rutiny) a některé dlaždice číslo nemají | K3, R5 | 3 |
| 2026-12-13 | Domov: Víc → Pro Vojtu je ~1 700 px dlouhý seznam bez sbalení | R8 | 2 |
| 2026-12-11 | Blues: nápověda slibuje průchod mřížemi, postava se nevejde | H1 | 4 |
