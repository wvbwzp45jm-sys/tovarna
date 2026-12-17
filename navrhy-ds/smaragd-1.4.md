# Návrh · Smaragd 1.4 · nálezy z detailu Domova (D1–D5)

Správce DS, 16. 12. 2026 v noci. Stav: **zapsáno 17. 12. 2026** (schválil Vojta ráno, „Ano“; `zakazky/domov/ROZHODNUTI.md`). D1–D4 podle návrhu, D6 po posouzení v upravené podobě (oddíl Zápis), D5 nezapsáno. Spolu s tím upraven ostrý Domov (podmínka kritika).
Podklad: `zakazky/domov/DETAIL.md` (oddíl 12, měření v oddílu 9), náčrty `zakazky/domov/navrhy/detail/` (`generuj-detail.py`), `komponenty.css` 1.3, ostrý Domov `~/kod/domov/app` (jen čteno).
Náhled před a po: `smaragd-1.4-nahled.html` (kopie v Domově: `/projekty/tovarna/smaragd-1.4/`). Každý náhled pod sebou vypíše, co sám naměřil.

## Pro Vojtu (3 řádky)

> Smaragd 1.4: opravuju 2 chyby, které našel Domov. Na velkém písmu se tlačítka v hlavičce smrskávala pod 44 px. Na iPadu a Macu se obrazovka zužovala a skryté věci byly vidět.
> Přibude rámeček pro projekt na celou výšku a „Vrátit“ v toastu. Tím zmizí i neviditelné tlačítko Vrátit, které v dnešním Domově zůstává dole a dá se na něj omylem klepnout.
> Formát „tis. Kč“ na dlaždicích nechci: není užší a částky přes 100 000 dnes nemáme. Zapsat? a) ano b) chci změny

---

## Proč 1.4, a ne 1.3.1

D2 a D3 jsou čisté opravy a samy by stačily na 1.3.1. D1 a D4 ale přidávají nové věci (třídu `.ramec` a část komponenty `.toast > button`). Nová třída podle změnovníku znamená novou vedlejší verzi. Jedna verze 1.4 místo 1.3.1 + 1.4 také znamená jedno OK a jedno přegenerování ukázky.

## Přehled rozhodnutí

| ID | Nález | Platí? | Rozhodnutí | Co přibude do Smaragdu |
|---|---|---|---|---|
| D1 | rámeček projektu na zbylou výšku | ano. Šablona Projekt ho v README žádá, třída chybí. | **přijímám jako doplnění 1.2** | `.ramec` |
| D2 | ikonové tlačítko v `.hlavicka` pod 44 px | **ano, chyba**, a horší, než ukázalo měření | **oprava 1.3**, obecněji, než navrhl designér | `flex: none` u `.tlacitko.ikonove` |
| D3a | `.obrazovka` v `.aplikace` se na široké zúží | **ano, chyba 1.2**. Navíc v 1.2 záleží na pořadí lišty v kódu. | **oprava 1.2** | umístění v mřížce + `width: 100%` |
| D3b | flexové komponenty přebijí `hidden` | **ano**, týká se přes 20 tříd, ne 3 | **obecná změna** (1 pravidlo v základu) | `[hidden] { display: none !important }` |
| D4 | „Vrátit“ v toastu | ano. README Vrátit v toastu žádá, styl chybí. Ostrý Domov má v app.css chybu. | **přijímám** | `.toast > button` |
| D6 | R12: obsah jen v levém sloupci `.mrizka` a rozcestník 3 \| 3 (z brány B3 Domova, doplnil designér) | ano, jinak jen obezličkami | **přijato v upravené podobě** (viz Zápis) | `.mrizka > .vlevo`, mezera a výška dvou `.dlazdice.male` |
| D5 | „tis. Kč“ od 100 000 na dlaždicích | stav nenastává (dnes 2 950 Kč). „129 tis. Kč“ je delší než „128 950 Kč“. | **odmítám**. Platí ustupování (krok 2), podmínka návratu níže. | nic |

---

## D2 · Ikonové tlačítko v hlavičce (oprava 1.3)

**Ověřeno v CSS:** `.tlacitko.ikonove` má `width: 44px`, ale `flex-shrink: 1`. Automatické minimum flexové položky je menší z obou hodnot: šířky obsahu (ikona 20 px) a zadané šířky (44 px). Tlačítko se tedy smí smrsknout až na 20 px. Smrštění se dělí podle základní šířky, takže na tlačítko připadne 44 / (44 + šířka textu) z přetečení.
- V náčrtu má text třídu `.na-radek`, a proto se zkracuje. Tlačítko přesto nese svůj díl smrštění. Naměřených 41 px odpovídá textu ~295 px. **S delším souhrnem se tlačítko smrskne víc**, v krajním případě až na 20 px. Chyba tedy závisí na délce dat, ne jen na písmu 130 %.
- Stejná chyba je v `.hlavicka-pod`. `h1` tam má `flex: 1` (základ 0), takže **celé přetečení nese tlačítko Zpět.** Stačí dlouhé slovo v názvu.
- **Ostrý Domov** (načítá `komponenty.css` přímo) má v `.hlavicka` dvě ikonová tlačítka a podnadpis bez zkrácení. Podle výpočtu na 390 px při 130 % mají ~39 px. Neměřeno, viz Ověření.
- Textového `.tlacitka` se to netýká: má `white-space: nowrap` bez pevné šířky, takže pod svůj text neklesne.

**Proč ne `.hlavicka > .tlacitko`, jak navrhl designér:** chyba je v tlačítku, ne v hlavičce. Ikonové tlačítko stojí i v `.hlavicka-pod`, v `.radek` a v `.akce-dole`. Jedno pravidlo místo seznamu míst.

```css
/* úprava existujícího řádku v Tlačítkách */
.tlacitko.ikonove { flex: none; width: var(--dotyk); padding: 0; border-radius: 50%; border-color: transparent; background: transparent; }
```
- Vzhled se nemění. Na běžném písmu je výsledek stejný. Na velkém písmu nebo s dlouhým textem zůstane tlačítko 44 × 44 a zkrátí se nebo zalomí text vedle.

## D3a · Obrazovka v obalu `.aplikace` (oprava 1.2)

**Ověřeno v CSS:** od 840 px je `.aplikace` mřížka `256px minmax(0, 1fr)`. `.obrazovka` má `margin: 0 auto`. Položka mřížky s automatickými okraji se neroztáhne, dostane šířku podle obsahu (fit-content). Krátký obsah tedy dá úzkou obrazovku, naměřeno 490 px místo 768. Strop 720 nebo 1 040 pak nic neřeší. V náhledu 1.2 to nebylo vidět, protože tam byly dlouhé texty.

**Druhá chyba ve stejném místě:** mřížka nemá určené, kam co patří. Když je `nav.lista` v kódu **až za obsahem** (tak to má dnešní Domov), obsah padne do sloupce 256 px a lišta vedle něj. Při přestavbě Domova by to vyšlo najevo hned.

```css
/* do bloku @media (min-width: 840px) u .aplikace */
.aplikace > .lista { grid-column: 1; grid-row: 1; }
.aplikace > :not(.lista) { grid-column: 2; }
.aplikace > .obrazovka { width: 100%; }   /* vyplní sloupec, strop max-width a centrování zůstávají */
```
- `width: 100%` se počítá ze sloupce 1fr. `max-width` (720 nebo 1 040) obrazovku dál omezí a `margin: auto` ji vycentruje. Na 1024 px tedy 768 px.
- Segmentový blok (`max-width: none; margin: 0`) dává stejný výsledek jako dosud.
- Obal kolem obrazovek, jak ho má náčrt, dál funguje (`div` se roztáhne), jen už není nutný.
- **Pravidlo do README (Navigace):** `.aplikace` má dvě děti, `nav.lista` a jeden prvek s obsahem: `.obrazovka`, nebo obal se všemi obrazovkami. Pořadí v kódu nerozhoduje. Vidět je vždy jen jedna obrazovka, ostatní mají `hidden`.

## D3b · Atribut `hidden` (obecná změna)

**Ověřeno v CSS:** atribut `hidden` skrývá jen pravidlem prohlížeče `display: none`, které má nejnižší prioritu. Každá třída s vlastním `display` ho přebije. Ve Smaragdu jich je **přes 20**: `.hlavicka`, `.hlavicka-pod`, `.radek`, `.kostra`, `.stitek`, `.osoba`, `.cislice`, `.tlacitka`, `.tlacitko` (i ikonové), `.prepinac`, `.spinac`, `.ukol`, `.pruh`, `.dlazdice`, `.lista`, `.hlaska`, `.toast`, `.mrizka`, `.akce-dole`, `.scena`, od 840 px i `.aplikace` a `details > summary`. Výjimku si dnes řeší jednotlivě `.list-pozadi[hidden]` ve Smaragdu, `#zpet[hidden]` a `#offline[hidden]` v ostrém Domově, globální `[hidden] … !important` v Knižních nákupech a v náčrtu Domova `style.display` místo `hidden`. Řešení se tedy objevuje aspoň na čtyřech místech, proto patří do základu.

```css
/* do Základu, za pravidlo button */
[hidden]:not([hidden="until-found"]) { display: none !important; }
```
```css
/* odebrat (je teď zbytečné) */
.list-pozadi[hidden] { display: none; }
```
- `!important` je tu záměrně. Atribut je výslovné přání „teď skrýt“ a žádná třída ho nemá přebít. Stejně to dělají běžné resety (modern-normalize) i Knižní nákupy.
- `hidden="until-found"` (obsah, který jde najít hledáním na stránce) vynechávám, jinak by `!important` hledání rozbil. Smaragd ho dnes nepoužívá, ale výjimka nic nestojí.
- **Nová věta do README (Přístupnost a technika):** „Skrývej atributem `hidden`, ne `style.display`. Smaragd ho vynutí u všech komponent.“
- Náčrt i přestavba Domova pak mohou `skryj()` zjednodušit na `el.hidden = ano`.

## D1 · Rámeček projektu `.ramec` (doplnění 1.2)

**Ověřeno:** README 1.2 má šablonu **Projekt** („pod `.hlavicka-pod` projekt na celou zbylou výšku“), ale Smaragd pro ni nemá CSS. Ostrý Domov to řeší přes `#ramec { height: calc(100dvh - 190px) }`, náčrt inline stylem. Obojí jsou magická čísla. Existujícím prvkem to nejde: `.scena` je pro hry (100dvh, bez lišty a hlavičky).
- **V inline stylu náčrtu je navíc chyba:** odečítá výšku lišty i na široké, kde lišta dole není (je z ní panel). Rámeček tam končí o 52 px dřív.

```css
/* nový blok 1.4: rámeček projektu (šablona Projekt), iframe pod .hlavicka-pod */
.ramec { display: block; width: 100%; border: 0; border-radius: var(--zaobleni-l); background: var(--plocha);
  height: calc(100dvh - env(safe-area-inset-top) - var(--dotyk) - 2 * var(--m-2) - 84px - env(safe-area-inset-bottom)); }
@media (min-width: 840px) {
  .aplikace .ramec { height: calc(100dvh - env(safe-area-inset-top) - var(--dotyk) - 2 * var(--m-2) - var(--m-6) - env(safe-area-inset-bottom)); }
}
```
- `var(--dotyk) + 2 × var(--m-2)` = výška `.hlavicka-pod` (tlačítko Zpět 44 + odsazení), 84 px a `--m-6` jsou spodní odsazení `.obrazovka` bez a s panelem. Čísla jsou svázaná se stejnými pravidly v `komponenty.css` a komentář to říká.
- Platí, dokud se název v `.hlavicka-pod` vejde na řádek. Dlouhý název projektu: `h1.na-radek` (existující třída, celé znění je na dlaždici). Jinak stránka odroluje o ~13 px.
- Šablona Projekt v README dostane „`iframe.ramec`“. Ostrý Domov si `#ramec` nechá do přestavby, nic se mu nemění.

## D4 · „Vrátit“ v toastu

**Ověřeno:** README říká „Nebezpečná akce … nabídne Vrátit v toastu“. `.toast` ale tlačítko nestylí, takže v holém Smaragdu je to šedé tlačítko prohlížeče. Ostrý Domov ho stylí v app.css (`.toast button`) a už ho používá (odškrtnutí úkolu).

**Chyba v ostrém Domově (jen čteno, zjištěno z kódu):** `.toast button { pointer-events: auto }` platí i po zmizení toastu. Tlačítko v DOM zůstává až do dalšího toastu (`innerHTML` se mění jen při novém volání). Nad lištou uprostřed tak zůstane **neviditelné tlačítko Vrátit**. Klepnutí do tohoto místa (~60 × 32 px) kdykoli později vrátí poslední odškrtnutý úkol (`akce.fn()` → `ulozUkol(text, !hotovo)`). Ve Smaragdu proto platí `pointer-events` jen u viditelného toastu.

```css
/* do bloku Toast */
.toast > button { flex: none; min-height: var(--dotyk); margin: -10px calc(-1 * var(--m-2)) -10px var(--m-1); padding: 0 var(--m-2);
  border: 0; background: none; color: inherit; font: inherit; text-decoration: underline; text-underline-offset: 2px; cursor: pointer; }
.toast > button:focus-visible { outline-color: currentColor; outline-offset: -4px; }
.toast.videt > button { pointer-events: auto; }
```
- Dotyková plocha 44 px. Záporný okraj −10 px odpovídá svislému odsazení toastu, takže toast zůstane 44 px vysoký. Písmo zdědí tučnost toastu.
- **Zaostření:** zelený obrys `--zaostreni` má na tmavém toastu ve světlém režimu 2,5 : 1 (pod 3 : 1). Proto obrys v barvě textu (14,6 : 1) a dovnitř tlačítka, aby nepřelezl okraj toastu na světlé pozadí.
- **Pravidlo do README (Hlavní akce):** v toastu je nejvýš 1 akce, sloveso („Vrátit“). Toast s akcí vydrží 5 s, bez akce 2,6 s (jako dnes v Domově).

## D5 · „tis. Kč“ na dlaždicích (odmítám)

- **Stav nenastává.** Dlaždice dnes nesou Soutěže 2 950 Kč a Knihy 0 (bez čísla). 128 950 Kč je jen ve stavu „hodně dat“.
- **Nepomůže to.** „129 tis. Kč“ má 11 znaků, „128 950 Kč“ 10. Zkratka „tis.“ je široká asi jako tři číslice. Užší by bylo jen číslo bez jednotky, a to pravidlo „jeden druh čísla, význam v `aria-label`“ nepřipouští.
- **Ustupování to už řeší:** hodně dat při 130 % naměřil designér po kroku 2 na 633 px, pod mezí 664 i 679.
- **Drobnost pro designéra:** náčrt píše částky s obyčejnou mezerou (`128 950 Kč`, U+0020). Smaragd chce úzkou nezlomitelnou (U+202F, jako `kc()` v Domově). S ní se šestimístná částka na úzké dlaždici nezalomí, ale **přeteče**. Podle odhadu ~10 px na 360 px při 130 %, neměřeno. Měření v oddílu 9 tedy pro šestimístná čísla neplatí.
- **Podmínka návratu:** až některá dlaždice poprvé ukáže ≥ 100 000 Kč, změřím to se správnou mezerou a navrhnu řešení. Nejspíš to bude zalomení před jednotkou, ne zkratka.

---

## D6 · R12: nic přes střed na střední šířce (návrh designéra, 16. 12. v noci)

**Doplnil designér po bráně B3 Domova (RECENZE-DETAIL.md, nález 1, závažnost 3). Správce DS ho zatím neposoudil, kritik ho neviděl.** Soubory Smaragdu jsem neměnila.

**Problém:** R12 říká, že přes ohyb rozložené skládačky (střed okna na střední šířce 600–839) smí jít jen pozadí. Smaragd 1.3 k tomu dává `.mrizka` se 2 sloupci, ale chybí mu dvě věci:
1. **Prvek jen v levém sloupci.** `.mrizka > :only-child` roztáhne jediný prvek přes oba sloupce (šířka čtení), což je pro karty správně, ale hláška, hledání nebo stav obrazovky pak vedou textem přes střed. Náčrt Domova to obchází prázdným `<template>` jako druhým dítětem `.mrizka` (prvek pak není `:only-child`, `template` nemá box a na kompaktní nepřidá mezeru). Funguje, ale je to obezlička, kterou nikdo neuhodne.
2. **Rozcestník 3 | 3.** `.dlazdice.male` má 3 v řadě do 687 px a 6 od 688. Při 3 v řadě (600–687 px) stojí prostřední dlaždice přímo na středu (recenze: 211–389 na 600, 244–456 na 700). Dva `.dlazdice.male` po 3 v `.mrizka` to řeší, ale na kompaktní (1 sloupec) mají mezi řadami mezeru mřížky 12 px místo 8 px rozcestníku. Náčrt je proto rozděluje JS až od 600 px.

**Návrh:**
```css
/* do bloku Mřížka */
.mrizka > .sloupec, .mrizka > .sloupec:only-child { grid-column: auto; max-width: none; }
/* dva rozcestníky vedle sebe: na kompaktní pod sebou se stejnou mezerou jako uvnitř rozcestníku */
.mrizka > .dlazdice.male + .dlazdice.male { margin-top: calc(var(--m-2) - var(--mezera-mrizky)); }
@media (min-width: 600px) { .mrizka > .dlazdice.male + .dlazdice.male { margin-top: 0; } }
```
- **Pravidlo do README (Šablony, Přehled):** „Na střední šířce nesmí přes střed okna vést text ani ovládání (R12). Co by šlo přes celou šířku (hláška, pole hledání, stav obrazovky), dej do `.mrizka` jako `.sloupec`. Rozcestník s 6 dlaždicemi rozděl do dvou `.dlazdice.male` po 3 v `.mrizka`.“
- Při 6 v řadě (od 688 px obsahu jednoho rozcestníku, tedy jen na velmi široké) zůstanou dva rozcestníky po 3 vedle sebe. Na 1280 je to 2 × 468 px, každý 3 v řadě, celkem 6 v řadě. Žádná změna vzhledu.
- Mřížka ≥ 840 (`auto-fit`): na 840–871 px se složí do 1 sloupce, pak jsou rozcestníky pod sebou s mezerou 24 px. To je široká třída (R12 neplatí), přijatelné.

**Dopad:** jen nové selektory, nic existujícího se nemění. Domov po přestavbě: `template` a JS rozdělení dlaždic odpadnou. Ostatní produkty (Knižní nákupy, ukázka, Catlight) `.mrizka > .dlazdice` nepoužívají (neověřeno grepem, jen podle náčrtů).

**Ověřeno v náčrtu Domova (s obezličkami, ne s tímto CSS):** 600, 700, 768 a 839 px × 7 stavů × 8 obrazovek: 0 textů a ovládacích prvků přes střed (DETAIL.md, oddíl 9b). Samotné CSS výše nikdo v prohlížeči nezkoušel; správce DS ho má změřit v náhledu 1.4.

**Pro Vojtu (1 řádek k těm třem):** „Na iPadu a rozložené skládačce nepůjde žádný text přes ohyb: hláška a hledání zůstanou vlevo a dlaždice se rozdělí 3 a 3.“

## Dopad na produkty

| Produkt | D1 `.ramec` | D2 | D3a `.aplikace` | D3b `[hidden]` | D4 toast |
|---|---|---|---|---|---|
| **Ostrý Domov** (načítá Smaragd přímo, změna se projeví hned) | nic (má `#ramec`) | Zpět a Obnovit zůstanou 44 px i při velkém písmu, podnadpis se dřív zalomí | nic (`.aplikace` nepoužívá) | nic vidět (vše s `hidden` už skryté je) | ve stejném kroku smazáno `.toast button` i `.toast.videt button` z app.css (pokrývá je Smaragd), cache v17. Neviditelné Vrátit opravil už a94be2c; naměřeno po zápisu níže. |
| **Domov po přestavbě** | `iframe.ramec` místo inline stylu | Obnovit 44 × 44 (měření R11 se nezmění, šířka ne výška) | obal `div` už není nutný | `skryj()` → `hidden` | z app.css zmizí `#ramec` i `.toast button`. Zůstane jen `#obnovit.nacita`. |
| Knižní nákupy | nic | jen pokud mají ikonové tlačítko ve flexu: přestane se smršťovat | nic | stejné pravidlo už mají, žádná změna | nic |
| Náčrty Továrny (Domov A–C, Catlight), ukázka | nic | jako výše | náčrt detailu: šířky na široké se změní z 490 na 768 jen bez obalu, s obalem nic | nic, kromě míst se `style.display` | nic |
| Studio, artefakty | Smaragd nenačítají přímo, ukázka (`ukazka-samostatna.html`) se přegeneruje | | | | |

**Doporučení pro zakázku Domov (ne pro Smaragd):** neviditelné Vrátit opravit hned, nečekat na přestavbu. Stačí v app.css změnit `.toast button {` na `.toast.videt button {`. Je to ostrá appka, takže rozhoduje vedoucí nebo Vojta, já ji neměním.

## Kontrast a kompatibilita

- **Kontrast:** Vrátit má barvy toastu: světlý režim 14,6 : 1, tmavý 15,7 : 1, Studio podobně. Obrys zaostření v barvě textu ≥ 3 : 1 ve všech režimech. Jiné barvy návrh nepřidává.
- **Kompatibilita:** `:not([hidden="until-found"])`, `100dvh` (jako `.scena` a `.aplikace`, iOS 15.4+), `env()`. Žádné `:has()` ani `color-mix()`.
- **Mimo škálu 4 px:** −10 px u toastu odpovídá jeho existujícímu odsazení 10 px. 84 px je stejné číslo jako v `.obrazovka`. Žádné nové hex, žádné písmo pod 12 px.
- **Pořadí kaskády:** `[hidden]` s `!important` vyhraje i nad stavovými modifikátory a nad `@media print`. To je správně.

## Ověření

- **Hotovo:** rozbor `komponenty.css` 1.3 a náčrtu (`generuj-detail.py`), výpočet podle pravidel flexu a mřížky (D2, D3a), výčet tříd s `display` (D3b), čtení ostrého Domova (`index.html`, `app.css`, `app.js`: toast, `#ramec`, `hidden`), kontrast obrysu.
- **Neměřeno v prohlížeči:** vestavěný prohlížeč měly jiné role a samostatný headless Chrome mi nebyl povolen. Náhled `smaragd-1.4-nahled.html` proto **nikdo neotevřel**. Je postavený tak, že čísla změří sám (Obnovit, šířka obrazovky, počet viditelných `hidden`, výška toastu). Očekávám:
  - D2 při 360 px a 130 %: před < 44, po 44 × 44.
  - D3: před ~490 px a 2 viditelné skryté prvky, po 768 px a 0.
  - D4: Vrátit ≥ 44 px vysoké, toast 44 px.
- **Kritik prosím:** otevřít náhled na 390 a 1024 px a porovnat s očekáváním výše. Změřit i ostrý Domov při 130 % (D2) a ověřit neviditelné Vrátit klepnutím 6 s po odškrtnutí.
- **Po OK (krok 3):** zapsat do `komponenty.css` (hlavička verze 1.4), README (4 věty a změnovník), přegenerovat `ukazka-samostatna.html` (`sestav.py`) a pořídit snímky Domova a ukázky.

## Návrh řádku do změnovníku

| 2026-12-1x | 1.4 · schválil Vojta (…) · opravy 1.3/1.2 z detailu Domova: `.tlacitko.ikonove` se nesmršťuje (`flex: none`), `.aplikace` určuje sloupce lišty a obsahu a obrazovka vyplní sloupec, `[hidden]` vždy skryje (místo `.list-pozadi[hidden]`); nové: `.ramec` (šablona Projekt), `.toast > button` (Vrátit, klikatelné jen u viditelného toastu). Návrh: `~/kod/tovarna/navrhy-ds/smaragd-1.4.md` | správkyně DS, schválil Vojta |

## Kritik

16. 12. 2026. Rozhodnutí: 1.4 opraví smršťování ikonových tlačítek, zúžení obrazovky v `.aplikace` a přebíjení `hidden` a přidá `.ramec` a Vrátit v toastu. Měřeno ve vlastní záložce, iframe vložené JS (náhled 1.4 + vlastní kopie srcdoc).
- **Náhled sedí s očekáváním.** D2 při 130 %: před 34,9 px (390) / 32,4 px (360), po 44 × 44. D3 na 1024: před **313 px** (horší než odhad 490) a 2 viditelné skryté, po 768 px a 0. S lištou v kódu až za obsahem: před obsah 256 px vlevo, po lišta 0–256 a obsah vpravo. D4 samotný Smaragd: před Vrátit 56 × 29, toast 49; po 56 × 44, toast 44; bez `.videt` má Vrátit `pointer-events: none`.
- **Námitka 1 (D4 × ostrý Domov):** Domov načítá Smaragd živě a jeho `.toast button` (app.css, stejná specificita, později) přebije `min-height` na 32 px, ale záporné okraje −10 px ze Smaragdu zůstanou. Naměřeno s app.css: Vrátit 32 px (ne 44), toast 52 → **43 px** při 100 %, Vrátit +4 px širší. Když 1.4 vyjde dřív než úprava app.css, pak se v ostré appce bez upozornění změní výška toastu a slib „Vrátit 44 px“ v Domově neplatí. Ověření/úprava: ve stejném kroku smazat z app.css `.toast button` (pravidlo `.toast.videt button` z a94be2c může zůstat, je neškodné) a zvednout cache `domov-v17`. Tabulka dopadu (neviditelné Vrátit „zůstane“) je po a94be2c zastaralá, opravit.
- **Námitka 2 (D3b `[hidden] !important`):** grep v Domově (`#zpet`, `#offline`, 6× `.stranka`, vše přepíná `el.hidden`), Knižních nákupech (pravidlo už mají), ukázce (`.list-pozadi`) a Catlightu nenašel nic, co by spoléhalo na viditelný `hidden`. Domov s 1.4: `#offline` i skryté `#zpet` zůstanou `none`, Zpět po odkrytí 44 px (dnes 31,5 při 130 %). Jediná změna chování: Catlight má `hidden` na `.tlacitko` (bAkce, bMnau, bPrepnout) a `.hud`, které dnes kvůli `display` třídy vidět jsou. Je to kostra bez hra.js (repo bez commitu), takže to je správně, ale autor hry musí počítat s tím, že `hidden` platí. Riziko do budoucna: kdo by chtěl `hidden` prvek ukázat CSS animací/třídou, nepřebije ho. Věta do README to má říct výslovně.
- **Námitka 3 (D3a):** Domov `.aplikace` nepoužívá a pravidla jsou jen v `@media (min-width: 840px)` pod `.aplikace >`, takže Domov na široké se nemění (ověřeno grepem, ne snímkem). Riziko je jen v náčrtech s obalem. `.aplikace > :not(.lista)` dá do sloupce 2 i toast nebo dialog, pokud by byly přímým dítětem `.aplikace` (fixed pozice to skryje, ale vznikne prázdný řádek mřížky). Úprava: README „toast a list mimo `.aplikace`“.
- D1 a D5 bez námitek (D1 neměřeno v prohlížeči, Domov ho nepoužívá).
- **Verdikt: pustit s úpravou** – zapsat 1.4 jen spolu s úpravou app.css Domova (smazat `.toast button`, cache v17) a změřit toast v ostrém Domově; opravit řádek Domova v tabulce dopadu; do README dvě věty k `hidden` a k dětem `.aplikace`.

## Zápis (správce DS, 17. 12. 2026)

**Zapsáno:** D1 `.ramec`, D2 `flex: none`, D3a mřížka `.aplikace` od 840, D3b `[hidden]:not([hidden="until-found"]) { display: none !important }` (a pryč `.list-pozadi[hidden]`), D4 `.toast > button`, D6 upraveně. D5 ne. README: věty k R12, `.aplikace` (toast a list mimo), Vrátit v toastu, `hidden` nejde přebít třídou, `iframe.ramec`, změnovník. Ukázka 1.4 (hláška `.vlevo`, rozcestník 3 | 3, toast s Vrátit), `ukazka-samostatna.html` přes `sestav.py`.

**D6, posouzení:** princip platí, CSS designéra ne.
- `.sloupec` přejmenováno na **`.vlevo`**: ostrý Domov už má `.sloupec` (sloupcový graf: `flex: 1; display: flex; height: 100%` v app.css), hláška s tou třídou by se rozbila. `.vlevo` odpovídá i funkci `vlevo()` v náčrtu.
- Stačí `.mrizka > .vlevo { grid-column: auto; }` (stojí za pravidlem `:only-child`, stejná specificita). `max-width: none` je zbytečné: na střední je sloupec užší než 720 a na široké má jediný prvek šířku čtení jako karta.
- **Chyba v mezeře:** `.dlazdice.male` má okraj 12 nahoře i dole a v mřížce se okraje nesčítají do sebe. Mezera pod sebou je 12 + 12 + 12 = 36 (naměřeno), s návrhem designéra (−4) by byla 20, ne 8. Zapsáno: `@media (max-width: 599px) { .mrizka > .dlazdice.male + .dlazdice.male { margin-top: calc(var(--m-2) - var(--mezera-mrizky) - var(--m-3)); } }` = −16, mezera 8. Okraje 12 kolem zůstávají, takže dva rozcestníky v `.mrizka` jsou náhrada jednoho bez dalších úprav.
- **Doplněno `align-self: stretch`:** v `.mrizka` (`align-items: start`) měly poloviny různou výšku dlaždic, když jen jedna nese číslo (ukázka na 700: 88 vs. 63 px). Teď 88 / 88 jako v jednom rozcestníku.

**D6, měření** (vlastní záložka, srcdoc iframe nad živým Smaragdem; `.aplikace` + `.obrazovka.prehledova`, hláška `.vlevo`, Dnes + Čeká, rozcestník, pole hledání `.vlevo`; počítá se každý prvek v obrazovce kromě `.mrizka`, `nav.dlazdice` a `.hlavicka` jako obalů bez pozadí):

| Šířka | 1.3 (před), jeden rozcestník 6 | 1.3, dva rozcestníky + hláška/hledání bez D6 | 1.4 |
|---|---|---|---|
| 600 | prostřední dlaždice 211–389 přes střed 300, hláška a hledání 24–576 | hláška a hledání 24–576 | **0 prvků přes střed**, hláška a hledání 24–292, rozcestníky 24–292 \| 308–576 |
| 700 | dlaždice 244–456 přes 350, hláška, hledání | hláška, hledání | **0**, 24–342 \| 358–676 |
| 768 | hláška, hledání (dlaždice 6 v řadě, střed v mezeře) | hláška, hledání | **0**, 24–376 \| 392–744 |
| 839 | hláška, hledání | hláška, hledání | **0**, 24–412 \| 428–815 |
| 390 | – | mezera mezi rozcestníky 36 | **8** (jako uvnitř rozcestníku), odstup od karet a od hledání 12 |

- Lišta dole na střední: prostřední cíl stojí na středu (tak je to od 1.2, mimo D6, neřešeno).
- Široká: 840 s panelem = mřížka 1 sloupec, rozcestníky pod sebou s mezerou 48 (12 + 24 + 12). R12 tam neplatí, přijatelné; 1024: vedle sebe 288–628 \| 652–992.

**Ostrý Domov po zápisu** (http://127.0.0.1:8765/, `toast("Odškrtnuto.","hotovo",{text:"Vrátit",fn})`): toast 204 × **44**, Vrátit 56 × **44** (`min-height` 44, okraj −10 −8 −10 4), během toastu `elementFromPoint` = Vrátit. 6,5 s po zobrazení: `videt` pryč, Vrátit `pointer-events: none`, `elementFromPoint` = odkaz lišty pod ním, `fn` nezavolána. Přehled před a po (390 v iframe a desktop 1024 × 768, poloha a velikost všech 165 prvků): beze změny, jediný rozdíl je obsah skrytého toastu z měření.
