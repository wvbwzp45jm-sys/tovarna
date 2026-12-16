# Návrh · Smaragd 1.3 · odchylky Domova A

Správce DS, 16. 12. 2026. Stav: **návrh, verze 2 po kritikovi, čeká na Vojtovo OK**. Soubory Smaragdu se zatím nemění.
Podklad: `zakazky/domov/SMER.md`, oddíl „Odchylky pro správce DS“ (O1–O9), a lepidlo v `<style>` náčrtu `~/minie/projekty/tovarna/nahledy/domov-a/`.
Náhled před a po: `smaragd-1.3-nahled.html` (kopie v Domově: `/projekty/tovarna/smaragd-1.3/`). Zmenši okno a uvidíš dlaždice a mřížku ve všech třídách.

**Ve zkratce:** z devíti odchylek beru 4 jako obecnou změnu (O1, O2 + O3 jako jedna věc, O8, O9). Dvě jsou chyby v 1.2, které opravím přímo v existujících třídách bez nového jména (O4, O6). O5 vyřeším bez nové třídy, O7 jen zčásti (1 ikona místo 4). Do Smaragdu přibudou 3 třídy (`.na-radek`, `.na-dva-radky`, `a.hlaska`), 1 ikona (`rodokmen`) a 2 věty pravidel. Ostrý Domov se tím nezmění.

---

## Přehled rozhodnutí

| ID | Odchylka | Rozhodnutí | Co přibude do Smaragdu |
|---|---|---|---|
| O1 | tlačítko v záhlaví karty | **přijímám** jako obecnou „akci ke kartě v záhlaví“ | pravidlo `.karta > h2 > .tlacitko` (bez nové třídy) |
| O2 | hláška jako odkaz na 1 řádek | **přijímám**, sloučeno s O3 | `a.hlaska` |
| O3 | zkrácení na 1 a 2 řádky | **přijímám** jako jednu dvojici pomocných tříd místo tří lepidel | `.na-radek`, `.na-dva-radky` |
| O4 | dlaždice pevně 3 / 6 | **oprava 1.2**, bez modifikátoru `.tri` a bez zlomů vázaných na panel | změna `.dlazdice.male` |
| O5 | checkbox nahoře u víceřádkového úkolu | **přijímám bez nové třídy**, plyne z O3 | `.ukol:has(> .na-dva-radky)` |
| O6 | přesně 2 sloupce i na široké | **odmítám `.mrizka.dve`**, opravím `.mrizka` | `auto-fill` → `auto-fit` + 1 karta = šířka čtení |
| O7 | 4 nové ikony | **přijímám jen 1** (`rodokmen`), 3 odmítám | 1 ikona + 1 věta pravidla |
| O8 | pořadí bloků Přehledu | **přijímám jako změnu šablony, ne jako výjimku** | text šablony Přehled |
| O9 | číslo na dlaždici jen když je > 0 | **přijímám se zpřesněním** | věta v tabulce Karta, řádek, dlaždice |

---

## O1 · Akce ke kartě v záhlaví

**Problém:** 1.2 říká „akce ke kartě obrysově v kartě“ a „3 položky + Všechny“. Obrysové `.tlacitko` má min. 44 px, nadpis karty ~19 px. Tlačítko v záhlaví ho zvětší o ~17 px. Na Přehledu A by pak byla rezerva 0 z 679 px a v nejhorší den na 360 × 780 by dlaždice zajely pod lištu (R11).
**Existujícím prvkem nejde:** tlačítko pod seznamem (`.tlacitka`) stojí 56 px a řádek „Všechny“ v kartě s úkoly by byl druhý typ řádku (K2).
**Proč obecně:** každá karta na Přehledu s „3 + Všechny“ (Domov, dashboardy v artefaktech) to potřebuje. Je tedy aspoň na dvou místech.

```css
/* Akce ke kartě v záhlaví: dotyková plocha 44 px zůstane, záhlaví se nezvětší */
.karta > h2 > .tlacitko { position: relative; margin: calc(-1 * var(--m-3)) 0 calc(-1 * var(--m-3)) auto;
  padding: 0 var(--m-3); font-size: var(--vel-s); letter-spacing: 0; }
```
- Pravidlo do README: v záhlaví karty je nejvýš 1 akce, obrysová, vpravo, s **krátkým popiskem** (slovo + číslo, nejvýš ~12 znaků, např. „Všechny 13“). Plné tlačítko tam nikdy. Delší popisek na 320 px zalomí nadpis karty (změřeno: při 130 % písma má záhlaví „Pro Vojtu V · Všechny 13“ na 320 px 49 px místo 22).
- **Ověří se klepnutím** na skutečném telefonu v B3/B4: okraj prvního `.ukol` (je to `label`, celá plocha odškrtává) nesmí omylem otevřít „Všechny“ a naopak.
- **Cena:** plocha tlačítka přesahuje 4 px do horního odsazení prvního řádku. Obsah řádku nezakrývá. `position: relative` zajistí, že v těch 4 px vyhraje tlačítko, ne zaškrtávátko pod ním. Druhá možnost (bez přesahu) stojí 12 px výšky a v nejhorší den na Androidu by dlaždice zajely pod lištu. Proto beru přesah.

## O2 + O3 · Zkrácení textu a hláška jako odkaz

**Problém:** Smaragd umí jen „sbalit text delší než 6 řádků“. Přehled ale chce hlášku na 1 řádek (šablona 1.2) a řádky Dnes na 1 řádek. Úkoly Vojty mají až 300 znaků a na Úkolech mají mít nejvýš 2 řádky. Dnešní Domov už má vlastní `.ukol.kratky .ukol-text` (line-clamp 3), takže potřeba je na víc místech.
**Návrh:** místo tří lepidel (`.jeden .text`, `.hlaska.jedna span`, `.dlazdice.male .nazev`) dvě pomocné třídy na **textový prvek** a `a.hlaska`:

```css
/* Zkrácení textu (celé znění musí být vidět o úroveň dál nebo v aria-label) */
.na-radek { min-width: 0; max-width: 100%; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.na-dva-radky { min-width: 0; overflow: hidden; display: -webkit-box; -webkit-box-orient: vertical; -webkit-line-clamp: 2; line-clamp: 2; }
/* Hláška jako odkaz: celá plocha vede na podrobnosti (Přehled: nejvýš 1, na 1 řádek) */
a.hlaska { color: var(--text); text-decoration: none; align-items: center; min-height: var(--dotyk); }
a.hlaska .ikona { margin-top: 0; }
a.hlaska > .na-radek { flex: 1; }   /* šipka vpravo */
```
- Funguje v `.radek`, `a.radek`, `.ukol`, `a.hlaska` i v názvu `.dlazdice`. V dlaždici je to **ověřené v náhledu**: třídy proto nemají `flex: 1`, které by ve sloupcovém flexu dlaždice natáhlo název na výšku (kritik). `flex: 1` má jen text v `a.hlaska`, kde šipka patří vpravo.
- **Změna chování v Domově:** přechod `.ukol.kratky` (dnes 3 řádky) na `.na-dva-radky` zkrátí dlouhé úkoly ze 3 na 2 řádky. Není to čistá náhrada a v B3 se to musí uvést jako změna.
- Pravidlo: zkrácený text nesmí být jediné místo, kde informace je. Cílová obrazovka ukazuje celé znění.

## O4 · Dlaždice 3 / 6 (oprava 1.2)

**Problém:** `.dlazdice.male` má `auto-fill` s minimem 104 px. Na 320 px tak spadne do 2 sloupců a 3 řad (+71 px) a na střední dá 5 + 1 osiřelou. To odporuje vlastnímu pravidlu 1.2 („3 na řádek, nejvýš 6“), takže je to chyba v 1.2, ne odchylka.
**Návrh:** žádný modifikátor `.tri`, opraví se přímo `.dlazdice.male` (dnes ji nepoužívá nic kromě ukázky Smaragdu).

```css
/* 3, nebo 6 v řadě podle šířky samotného rozcestníku (ne okna): 6, když má dlaždice aspoň 108 px
   (6 × 108 + 5 mezer = 688 px), jinak 3. Bez @media, takže nezávisí na panelu 256 px ani na okrajích. */
.dlazdice.male { grid-template-columns: repeat(auto-fill, minmax(max(calc((100% - 5 * var(--m-2)) / 6 - 0.1px),
  min(calc((100% - 2 * var(--m-2)) / 3 - 0.1px), calc((6 * 108px + 5 * var(--m-2) - 100%) * 999))), 1fr)); margin: var(--m-3) 0; }
/* Pod 360 px (jen telefony): menší vnitřek a písmo 12, ať se vejde „Rodokmeny“ */
@media (max-width: 359px) { .dlazdice.male a { padding-inline: var(--m-2); font-size: var(--vel-xs); } }
```
- **Zlomy už neopisují panel (kritik 6):** verze 1 měla `@media` 712 / 840–983, tedy natvrdo 256 px panelu + 2 × okraj. Teď rozhoduje šířka rozcestníku samotného (`100 %` v `minmax`), takže změna panelu, okrajů nebo `--sirka-prehledu` nic nerozjede. Jediná pevná čísla jsou 108 px (nejmenší dlaždice) a mezera `--m-2`.
- Minimum je 108 místo 104: při 104 px se na 700 px okna „Rodokmeny“ (81 px při 14 px písma) do vnitřku 80 px nevešly.
- **320 px (kritik 7):** „Rodokmeny“ se na 93 px dlaždici ořízly. Řešení: pod 360 px vnitřek 8 místo 12 a písmo 12 místo 14. Text má 70 px a vnitřek 77 px. Kratší popisek v datech nepomůže („Rodokmen“ má 73 px) a zalomení slova bez dělení by bylo horší.
- **Změřeno v iframe s `.po` obalem** (náhled, šířka okna → sloupce × px dlaždice, oříznuté názvy):

| Okno | 320 | 360 | 390 | 600 | 700 | 712 | 800 | 1 024 | 1 280 |
|---|---|---|---|---|---|---|---|---|---|
| Dlaždice | 3 × 93 | 3 × 107 | 3 × 117 | 3 × 187 | 3 × 220 | 6 × 108 | 6 × 123 | 6 × 160 | 6 × 163 |
| Oříznuté | – | – | – | – | – | – | – | – | – |

  Výška 2 řad je 150–156 px a nejnižší dlaždice má 60 px (≥ 44). Nikde nic nepřetéká vodorovně. **Při 130 % písma** se „Rodokmeny“ na 320–390 ořízne třemi tečkami. Přístupný název zůstane celý, takže to beru jako mez. Řešit by to šlo jen kratším názvem.

## O5 · Víceřádkový úkol

**Problém:** `.ukol` centruje zaškrtávátko, což u 2 řádků textu vypadá jako chyba.
**Proč neměním `.ukol`:** změna `align-items` v základní třídě by posunula jednořádkové úkoly v ostrém Domově.
**Návrh bez nové třídy:** víceřádkový úkol je jen ten se zkráceným textem (O3), tak se na něj pravidlo naváže:

```css
/* :has() nikdy neslučovat do seznamu selektorů (a, b:has(…)): prohlížeč bez :has by zahodil celý seznam. */
.ukol:has(> .na-dva-radky) { align-items: flex-start; padding-block: calc((var(--dotyk) - 1.5em) / 2); }
```
- Jednořádkový text v takovém řádku leží přesně tam, kde dnes (10,75 px shora, výška 44). U dvou řádků je zaškrtávátko u prvního řádku.
- Bez `:has()` (iOS < 15.4) zůstane dnešní centrování, nic se nerozbije.

## O6 · Dvě karty na široké (oprava 1.2)

**Problém:** `.mrizka` dává od 840 px `auto-fill` po 264 px. Na Přehledu (1 040) jsou tedy 3 stopy a dvě karty Dnes | Pro Vojtu nechají prázdnou třetinu. To je chyba 1.2, protože prázdný sloupec nedává smysl nikde.
**Odmítám `.mrizka.dve`.** Stačí jedno slovo v existujícím pravidle:

```css
@media (min-width: 840px) { .mrizka { grid-template-columns: repeat(auto-fit, minmax(min(100%, 264px), 1fr)); } }
```
```css
/* Jediná karta v mřížce = šířka pro čtení, na všech šířkách stejně (kritik 2) */
.mrizka > :only-child { grid-column: 1 / -1; max-width: var(--sirka-obsahu); }
```
- `auto-fit` by jinak jedinou kartu na široké roztáhl na 1 040 px a na střední by měla polovinu. Teď má jedna karta všude celou šířku, nejvýš 720 (změřeno: 296 / 576 / 720 / 720 px na 320 / 600 / 800 / 1 280). Je to nové pravidlo, `.mrizka` se jinak nemění. V náhledu je ukázané.
- `auto-fit` sbalí prázdné stopy. Dvě karty si rozdělí šířku napůl, tři a víc se chovají přesně jako dnes. Totéž platí pro Úkoly (Doma | Pro Vojtu) i pro Detail a Formulář („vlevo / vpravo“).

## O7 · Ikony (posouzeno zvlášť)

Pravidlo, podle kterého soudím: **v jednom rozcestníku a v navigaci nesmí dvě různé věci sdílet ikonu a ikona cíle navigace se jinde nepoužije pro něco jiného.** Novou ikonu kreslím jen tam, kde to pravidlo jinak nejde splnit.

| Dlaždice | Dnes | Konflikt? | Rozhodnutí |
|---|---|---|---|
| Rodokmeny | `projekty` | **ano**, stejná ikona jako cíl lišty Projekty a jako dlaždice „Všechny“ by měla vést tam | **nová ikona `rodokmen`** (3 uzly spojené čarou, tah 2, mřížka 24) |
| Budovy | `domacnost` (dům) | ne. Domácnost v navigaci A není a Budovy jsou dějiny domu, takže dům sedí | zůstává `domacnost` |
| Knihy | `dokument` | ne, v rozcestníku ani v liště se `dokument` jinde nepoužívá | zůstává `dokument` |
| LEGO | `cena` | ne. LEGO je hlídač cen a výdělku, takže cena sedí | zůstává `cena` |
| Všechny | `dal` | ne, šipka = „dál“ | zůstává |

- Kniha, kostka a budova by byly 3 ikony pro jedinou obrazovku. Systém má zůstat malý, proto je nepřidávám. Až bude Domácnost zase cíl navigace vedle Budov, vrátím se k `budova`.
- `rodokmen` se použije i v projektu Rodokmeny (hlavička, favicon projektu), takže je potřeba na 2 místech.

## O8 · Pořadí bloků Přehledu (posouzeno zvlášť)

**Problém:** šablona 1.2 má pořadí dlaždice (3.) → Čeká na tebe (4.) → Dnes (5.). Vojta v zadání 1a chce dnešek nahoře a Přehled A ho tak má. Recenze to hlásí jako R9.
**Proč ne „výjimka, když se vše vejde“:** podmíněné pravidlo se nedá posoudit předem a každá obrazovka by si ho vykládala jinak.
**Proč změna šablony je bezpečná:**
- Důvod 1.2 pro dlaždice nahoře byl, aby byly na 1. obrazovce. To hlídá R11 („dlaždice celé nad ohybem“), nikoli pořadí.
- Bloky nad dlaždicemi mají od 1.2 pevný strop (Dnes nejvýš 2 řádky, Čeká 3 + Všechny, hláška 1 řádek, souhrn 1 řádek). Poloha dlaždic je proto stejná každý den. Změřeno na A: běžný i nejhorší den 662 px, dlaždice v PWA končí na ~709 z 750 (iPhone) a ~702 z ~704 (Android 360 × 780).

**Nový text šablony Přehled (pořadí bloků):**
1. hlavička se souhrnem jedním řádkem
2. nejvýš 1 hláška na 1 řádek (`a.hlaska`), jen když je problém
3. **Dnes**: nejvýš 2 řádky, řádky samy vedou na celý seznam
4. **Čeká na tebe**: 3 + Všechny (akce v záhlaví karty, O1)
5. **dlaždice projektů** bez nadpisu, celé nad ohybem (R11)

Střední a široká: Dnes | Čeká vedle sebe, pod nimi dlaždice přes celou šířku.
**Co ustoupí, když se dlaždice nevejdou** (větší písmo, delší data), v tomhle pořadí:
1. **Dnes se slije do 1 řádku** („Dnes 1 · po termínu 2“), řádek vede na Úkoly › Doma.
2. **Hláška ustoupí**: na Přehledu zmizí, souhrn v hlavičce dostane „· 1 upozornění“, pokud se vejde na řádek. Stav Minie zůstává v Projektech.
3. Teprve potom se smí rolovat. Dlaždice se nikdy nezmenšují ani neskrývají.

Domov to pozná měřením po vykreslení (spodní hrana dlaždic vs. horní hrana lišty), ne podle velikosti okna. Kroky se vrací zpět, když je místo.

**Změřeno (kritik 1):** Přehled A, běžný i nejhorší den, iframe, písmo zvětšené přes tokeny `--vel-*`. Číslo je spodní hrana dlaždic v prohlížeči. Limit je 664 na Androidu 360 × 780 (lišta ~704 − 40) a 703 na iPhonu 390 × 844 (750 − 47).

| Písmo | bez úprav | krok 1 (Dnes 1 řádek) | krok 2 (+ bez hlášky) |
|---|---|---|---|
| 100 % | 662 (Android ✓ o 2 px, iPhone ✓) | 618 | 572 |
| 115 % | 684 (Android ✗, iPhone ✓) | 640 ✓ ✓ | 591 |
| 130 % | 713 (✗ ✗) | 667 (Android ✗ o 3 px, iPhone ✓) | 614 ✓ ✓ |

Se dvěma kroky se tedy dlaždice vejdou do 130 % písma na obou telefonech. **R11 se proto měří na 390 × 844 i 360 × 780, při 100 % a 130 % písma.** Výška dat je v obou dnech stejná, protože bloky mají pevný strop.

## O9 · Číslo na dlaždici

**Problém:** 1.2 říká „všechny nesou číslo stejného druhu, nebo žádná“. Výdělek ale dnes mají jen Soutěže a nula nebo odhad by sváděly.
**Přijímám se zpřesněním (nová věta do tabulky Karta, řádek, dlaždice):**
> Na dlaždicích jednoho rozcestníku je nejvýš **jeden druh čísla** (stejný význam i jednotka, např. „získáno, Kč“). Dlaždice, která ho nemá nebo má 0, je bez čísla, nikdy „0“, „—“ ani odhad. Význam čísla je v `aria-label` dlaždice („Soutěže, získáno 2 950 Kč“).

Tím zůstává smysl K3: čísla nejsou smíšená, jen některá chybí.

---

## Dopad

- **Ostrý Domov dnes:** beze změny. O1, O2, O3 a O5 jsou nová pravidla a třídy, které Domov nepoužívá (O5 platí jen s `.na-dva-radky`). O4 a O6 mění pravidla z 1.2, která Domov ani jiný produkt zatím nepoužívá (grep: jen `ukazka.html` Smaragdu). O7 je nová ikona, O8 a O9 jsou text README.
- **Domov v zakázce (B3):** pořadí ustupování na Přehledu (O8) je potřeba naprogramovat. `.ukol.kratky` se zkrátí na 2 řádky (O3). Lepidlo náčrtu se zmenší na čistě obsahové věci. Odpadne `.jeden .text`, `.hlaska.jedna`, `.v-zahlavi`, `.tri`, `.a-karty` i `.uk-sloupce`, protože obojí dělá `.mrizka`. `.ukol.kratky` v `app.css` půjde nahradit `.na-dva-radky`.
- **Artefakty:** dashboardy se 2 kartami na široké už nenechají prázdný sloupec (O6). `.na-radek` se hodí do tabulek a seznamů.
- **Studio:** bez dopadu.
- **RECENZE.md:** R9 se odkazuje na novou šablonu Přehled. R11 dostane text „390 × 844 i 360 × 780, písmo 100 % i 130 %; když se nevejde, platí pořadí ustupování ze šablony“. Nové R-pravidlo není potřeba.

## Kontrast a kompatibilita

- **Kontrast:** nepřibývá žádná barva ani nový pár barev. `a.hlaska` má `--text` na stejném podkladu jako dnešní `.hlaska` (pozor/chyba přes `color-mix` se zálohou `--plocha-2`, tedy beze změny). Tlačítko v záhlaví je dnešní obrysové `.tlacitko`. Ikona `rodokmen` bere `currentColor` jako ostatní. `color-mix()` se v návrhu nepoužívá.
- **Kompatibilita:**
  - `:has()` funguje od iOS 15.4, Chrome 105 a Firefox 121. Bez něj zůstane dnešní centrování.
  - `-webkit-line-clamp` funguje všude. Standardní `line-clamp` je navíc.
  - `auto-fit` funguje všude, kde funguje `auto-fill`. `min()` a `max()` v `minmax()` fungují od iOS 11.3.
- **Dotyk (P2):** všechny plochy mají dál 44 px. Jediná výjimka je přesah 4 px u O1 (viz výše).
- **Kontroly:** návrh nemá px mezery mimo škálu 4 px, písmo pod 12 px ani hex. Jediný `@media` (359 px) je šířka okna, není to mezera.

## Pro Vojtu

1. **Smaragd 1.3:** z 9 odchylek Domova přidám do Smaragdu 3 malé třídy, 1 ikonu (rodokmen) a 2 věty pravidel a 2 chyby z 1.2 opravím. Na Přehledu bude dnešek nad dlaždicemi, jak jsi chtěl. 3 ikony a 2 nové třídy navíc nepřidám. Platí? (ano / ne / jinak)

## Zapracováno po kritikovi (verze 2)

1. O8 a R11: změřeno při 115 a 130 % písma, do šablony přibylo pořadí ustupování (Dnes na 1 řádek, pak hláška).
2. O6: jediná karta v `.mrizka` = šířka čtení, ukázané v náhledu.
3. O1: krátký popisek do README, ověření klepnutím v B3/B4.
4. `:has`: poznámka v CSS, že se nesmí slučovat do seznamu selektorů.
5. `.na-radek` v dlaždici otestovaná (bez `flex: 1`), `.ukol.kratky` 3 → 2 řádky je uvedené jako změna chování.
6. O4 bez zlomů okna, rozhoduje šířka rozcestníku, takže panel nic nerozjede.
7. 320 px: pod 360 px písmo 12 a vnitřek 8, „Rodokmeny“ se vejdou. Ověřeno v iframe 320–1 280.

## Kritik

16. 12. 2026. **Shrnutí:** 3 třídy, 1 ikona a 2 věty pravidel, 2 opravy 1.2 a šablona Přehled s dneškem nad dlaždicemi. **Ostrý Domov se nezmění, ověřila jsem to grepem v `~/kod/domov/app`:** `.mrizka` ani `.dlazdice.male` se tam nepoužívají (má vlastní `.prehled-dlazdice`). `.hlaska` je tam jen `div`. V `h2` karty je holé `<a>`, ne `.tlacitko`. Na `.ukol` se nové pravidlo bez `.na-dva-radky` nechytne.
1. **O8 má rezervu ~2 px na 360 × 780, a to jen při výchozí velikosti písma.** Když si někdo zvětší text v iOS nebo Androidu (115–130 %), dlaždice zajedou pod lištu. Tím se poruší „nechci překlikávat“ (VKUS 13. 12.). Pořadí samo VKUS 16. 12. („dnešek nahoře“) odpovídá. Úprava: R11 měřit i při 130 % textu. Do šablony přidat pravidlo, co ustoupí, když se dlaždice nevejdou: Dnes na 1 řádek, nebo hláška pryč. Teprve potom to pustit.
2. **O6 `auto-fit` mění i mřížku s 1 kartou.** Na široké ji roztáhne na 1 040 px. Dnes má třetinu. Textová karta pak má řádky delší, než dovoluje čtení (720). Na 600–839 px má přitom 1 karta pořád polovinu, takže se to chová nesourodě. Úprava: buď pravidlo „1 karta v `.mrizka` = šablona čtení“, nebo to vědomě přijmout a ukázat v náhledu.
3. **O1 vezme ~4 px z dotykové plochy prvního `.ukol`.** Je to `label` a celá jeho plocha odškrtává. Klepnutí na okraj tak otevře „Všechny“ místo odškrtnutí. Je to vpravo a malé, čitelnost je v pořádku (14 px ≥ 12). Úprava: ověřit klepnutím na skutečném telefonu. Do README dopsat, že je v záhlaví nejvýš 1 akce a krátký popisek, jinak se nadpis na 320 px zkrátí.
- **`:has` je v pořádku.** Pravidlo stojí samo, takže iOS < 15.4 ho zahodí celé a zůstane dnešní centrování. Do CSS je potřeba poznámka, aby ho nikdo nesloučil do seznamu selektorů, jinak padne celý seznam.
- **Drobnosti:**
  - Tvrzení, že `.na-radek` funguje v `.dlazdice`, náhled neukazuje. `flex: 1` ve sloupcovém flexu dlaždice název roztáhne na výšku. Buď to otestovat, nebo to tvrzení vyškrtnout.
  - Při přechodu `.ukol.kratky` na `.na-dva-radky` se Domov zkrátí ze 3 řádků na 2. Je to změna chování, ne čistá náhrada.
  - Zlomy 840–983 px opisují šířku panelu 256 px. Když se panel změní, tiše se rozjedou.
- Nutnost: O4 a O6 jsou opravy, O7 je střídmé. O1 má druhé místo použití („dashboardy“) zatím jen teoreticky, obhájí ho ale změřený problém R11.

**Verdikt: pustit s úpravou** (body 1 a 2 vyřešit před Vojtovým OK, bod 3 ověřit při B3).
