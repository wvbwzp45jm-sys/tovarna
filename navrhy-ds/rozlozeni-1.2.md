# Návrh · Smaragd 1.2 · pravidla rozložení

Správce DS, 16. 12. 2026. Stav: **návrh, verze 2 po kritikovi a vedoucím**. Čeká na Vojtovo OK, soubory Smaragdu se zatím nemění.
Náhled: `rozlozeni-1.2-nahled.html` (kopie v Domově: `/projekty/tovarna/smaragd-1.2/`). Zmenši okno a uvidíš všechny tři třídy.

**Ve zkratce:** rozhoduje šířka okna, ne zařízení. Tři třídy: kompaktní < 600, střední 600–839, široká ≥ 840. Sedm šablon obrazovek jako text v README. Navigace je lišta dole, od 840 postranní panel. Na obrazovce je jedna hlavní akce a přes pant jde jen pozadí. Do Smaragdu přibude 5 tokenů, 5 tříd a řádek-odkaz `a.radek` (přesun z Domova). Všechno je dobrovolné, takže Domov se sám nezmění.

**Změny proti verzi 1:**
- Přehled má dlaždice projektů nad ohybem. Výška je změřená se skutečnými daty.
- Skládačky jsou zúžené na minimum. Opravila jsem pojistku pro střední třídu.
- Vyhodila jsem boční pruh, `.rozdeleni` a tři tokeny šířek.
- O okraji a FAB jsem rozhodla sama.

---

## 1. Problém

Smaragd 1.1 má barvy, písmo a komponenty, ale neříká, **jak z nich složit obrazovku**. README má jen větu „mobil první, obsah nejvýš 720 px, desktopové rozvržení zatím neděláme“. Každá obrazovka se proto skládá od nuly a na Domově to bylo vidět:
- Dnes měla asi 5 výšek obrazovky (4 140 px) a počasí s kalendářem byly až na 3. obrazovce (R4).
- Přehled měl 8 dlaždic a každé číslo znamenalo něco jiného: úkoly, položky, „hráno“, rutiny (K3).
- Řádky vypadaly stejně, ale odškrtnout šla jen část (K2). Hlavička neříkala, kde jsem, a z projektů nevedla cesta zpět (R6).
- Na tabletu a počítači je Domov roztažený mobil v pruhu 720 px. Na skládačce může text ležet přes pant.

## 2. Velikosti okna

| Třída | Šířka okna (CSS px = pt = dp) | Typicky |
|---|---|---|
| **kompaktní** | < 600 | iPhone na výšku (375–440), zavřená skládačka (~ 344–412), Flip, jeden displej Dua (~ 540), iPad v úzkém Split View, úzké okno na Macu |
| **střední** | 600–839 | iPad na výšku (744, 820, 834), rozložená skládačka na výšku (~ 670–840 podle modelu) |
| **široká** | ≥ 840 | iPad na šířku (1024–1376), skládačka na šířku, Duo přes oba displeje (~ 1100 + pant), Mac, telefon na šířku (844–956) |

**Proč tyhle hranice:**
- Jsou stejné jako v Material 3 (compact / medium / expanded), takže Compose je počítá sám.
- Na iOS se kryjí se size classes: kompaktní = `.compact`, střední a široká = `.regular`.
- 600 leží nad největším telefonem na výšku (440) a pod nejmenším tabletem (744).
- 840 leží těsně nad iPadem Pro 11 na výšku (834), takže každý iPad na výšku je střední a na šířku široký.

**Jak se rozhoduje:** jen podle **šířky okna**, nikdy podle typu zařízení, user-agentu ani `pointer`. iPad ve Split View je kompaktní, okno na Macu projde všemi třídami a skládačka mění třídu, když se rozloží. Když segmenty (kap. 4) hlásí pant, mají přednost před šířkou.

## 3. Mřížka a okraje

Všechno je ze škály 4 px (`--m-1` … `--m-7`).

| | Kompaktní | Střední | Široká |
|---|---|---|---|
| Sloupce (pojmově) | 4 | 8 | 12 |
| Okraj `--okraj` | 12 (`--m-3`, jako dnes) | 24 (`--m-5`) | 32 (`--m-6`) |
| Mezera `--mezera-mrizky` | 12 | 16 | 24 |
| Navigace | lišta dole | lišta dole | postranní panel 256 |
| Karet vedle sebe (`.mrizka`) | 1 | **přesně 2** | 2–3 (min. 264 px na kartu) |

**Max. šířky** (nad nimi se obsah centruje):
- **čtení** (Detail, formulář, text): `--sirka-obsahu` 720, beze změny. To je ~ 75 znaků na řádek.
- **přehled** (Přehled, mřížka karet, dashboardy v artefaktech): nový `--sirka-prehledu` 1040, tedy nejvýš 3 karty.

**Proč na střední přesně 2 sloupce a lišta dole:** rozložená skládačka na výšku je střední a ohyb má přesně uprostřed okna. Když je lišta dole a okraje jsou souměrné, padne mezera mezi dvěma sloupci přesně na střed okna, takže přes ohyb nevede text ani bez API. Boční pruh by střed posunul, proto na střední není. Ztráta je malá, iPad na výšku má na iOS taky lištu (tab bar).

## 4. Skládačky a dva displeje (minimum)

**Pravidlo:** přes pant a ohyb jde **jen pozadí**. Text, ovládací prvek ani obrázek s informací přes něj nevedou. [R]

- **Bez API (rozložená skládačka na výšku = střední):** platí kap. 3. Obsah je ve dvou sloupcích s mezerou ve středu. Detail má vlevo odpověď a akci, vpravo podrobnosti. Formulář má vlevo pole a akci, vpravo co se stane. Stav je v levém sloupci. Jediná výjimka je scéna hry: smí jít přes střed, ale HUD a texty ne.
- **S API (dva segmenty vedle sebe: Duo, skládačka v poloze kniha):** levý segment = navigace a první sloupec, pravý segment = druhý sloupec. Postará se o to jeden blok CSS. Prohlížeč bez Viewport Segments API (Safari, starší Chrome) ho přeskočí a platí šířka.
- **Segmenty nad sebou (poloha stolek):** jen pravidlo bez CSS. Nahoře čtení nebo scéna, dole ovládání a hlavní akce. Ověřuje se ručně v emulátoru (R12).

```css
/* Dva segmenty vedle sebe. Bez API se blok přeskočí a platí šířka (kap. 3). */
@media (horizontal-viewport-segments: 2) {
  :root { --pant: calc(env(viewport-segment-left 1 0) - env(viewport-segment-right 0 0)); }
  .aplikace .obrazovka { max-width: none; margin: 0; }
  .aplikace .obrazovka > .hlavicka,
  .aplikace .obrazovka > .hlavicka-pod { max-width: calc(env(viewport-segment-width 0 0) - 256px - 2 * var(--okraj)); }
  .aplikace .mrizka { grid-template-columns: calc(env(viewport-segment-width 0 0) - 256px - 2 * var(--okraj)) minmax(0, 1fr);
    column-gap: calc(var(--pant) + 2 * var(--okraj)); }
}
```
Geometrie: panel 256 + okraj + 1. sloupec + okraj = šířka levého segmentu. 2. sloupec pak začíná o okraj za pantem. Když API je, `--pant` je šířka pantu, jinak 0.

Hranice: rozložený Pixel Fold má 841 px a ohyb uprostřed, takže je široký. Panel tam posune střed a bez API pojistka nefunguje. Bereme to tak, protože ohyb ohebného displeje je čitelný a nemá mezeru. Duo hlásí segmenty vždy, takže ho blok výše pokryje.

## 5. Sedm šablon obrazovek (text do README, ověřuje recenzent [R])

Šablony jsou pravidla, ne CSS. Doporučený atribut `data-sablona` na `.obrazovka` (`prehled`, `seznam`, `detail`, `formular`, `projekt`, `stav`, `hra`) recenzi usnadní a umožní měřit R11. Nic ale nestyluje a povinný není.

### 1. Přehled (`prehled`)
- **K čemu:** co je nového a co čeká na mě. Appka se vždy otevírá tady a **odsud se otevírají projekty** (VKUS 13. 12.: „nechci překlikávat“).
- **Pořadí bloků:**
  1. hlavička se souhrnem **jedním řádkem** („st 16. 12. · 8 °C · 3 po termínu“)
  2. nejvýš **1 hláška** o problému na **1 řádek**, jen když nějaký je; podrobnosti po klepnutí
  3. **dlaždice projektů** bez nadpisu, nejvýš 2 řady (`.dlazdice.male`, 3 na řádek, nejvýš 6, jinak 5 + „Všechny“)
  4. **Čeká na tebe** (3 + Všechny)
  5. **Dnes**: na kompaktní 2 řádky + Celý týden, od střední 3
- **Nepatří sem:** souhrn delší než řádek, karta s čísly, dlouhé seznamy, surový Markdown, technika (rutiny, logy), zástupné karty, víc než 1 hláška, plné zelené tlačítko.
- **Kompaktní:** sloupec. **Střední:** dlaždice přes celou šířku, Čeká a Dnes vedle sebe. **Široká:** totéž, strop 1040.
- **Délka:** nejvýš 1 obrazovka na 390 × 844 (bez rolování nad lištou). Výpočet se skutečnými daty je v kap. 11.

### 2. Seznam (`seznam`)
- **K čemu:** projít a najít věci jednoho typu (nákupy, úkoly, knihy).
- **Pořadí bloků:**
  1. hlavička (název, počet)
  2. filtr (`.prepinac`, nejvýš 4 volby), od 50 položek hledání
  3. pole „Přidat…“
  4. skupiny (`.oddil` + karta, nejdřív s termínem, bez termínu sbalené)
  5. prázdný stav
- **Nepatří sem:** dva typy řádků, které vypadají stejně a chovají se jinak (odškrtávací = `.ukol`, odkaz = `a.radek` se šipkou), rozbalený detail, dlaždice.
- **Kompaktní:** sloupec. **Střední:** skupiny ve 2 sloupcích. **Široká:** 2–3 sloupce. Detail se otevře jako další obrazovka. Seznam + Detail vedle sebe přijde, až ho budou chtít 2 obrazovky.
- **Délka:** neomezená. Od 20 položek skupiny.

### 3. Detail (`detail`)
- **K čemu:** jedna věc a co s ní udělat.
- **Pořadí bloků:**
  1. `.hlavicka-pod` (zpět + název)
  2. odpověď (stav, cena, termín ve 2 řádcích)
  3. hlavní akce
  4. podrobnosti
  5. historie a zdroje sbalené
- **Nepatří sem:** další celý seznam (jen 3 + Všechny), druhá hlavní akce, třetí úroveň navigace.
- **Kompaktní:** sloupec, akce dole (`.akce-dole`). **Střední:** vlevo odpověď a akce, vpravo podrobnosti. **Široká:** totéž, nebo sloupec 720.
- **Délka:** odpověď a akce na 1. obrazovce, celé nejvýš 3 obrazovky.

### 4. Úkol / formulář (`formular`)
- **K čemu:** udělat jednu věc (přidat termín, schválit košík).
- **Pořadí bloků:**
  1. `.hlavicka-pod` (zpět nebo Zavřít + sloveso)
  2. co se stane (1 věta)
  3. pole s popiskem nad polem
  4. hlavní akce (`.akce-dole`)
  5. „Zrušit“ jemně
- **Nepatří sem:** víc než 7 polí na krok (pak „Krok 2 ze 3“), nebezpečná akce vedle hlavní.
- **Kompaktní:** do 3 polí list zespodu (`.list`), jinak celá obrazovka. Akce přilepená dole nad lištou. **Střední a široká:** vlevo pole a akce na konci, vpravo co se stane nebo náhled.
- **Délka:** 1 obrazovka na krok.

### 5. Vnořený projekt (`projekt`)
- **K čemu:** projekt (Rodokmeny, Budovy, Knihy, LEGO) otevřený uvnitř appky **z dlaždice na Přehledu**.
- **Pořadí bloků:** `.hlavicka-pod` („Zpět na Přehled“ + název projektu), pod ní projekt na celou zbylou výšku. Uvnitř projekt používá šablony 1–4 a 6.
- **Nepatří sem:** druhá spodní lišta, nové okno, vlastní tlačítko zpět vedle appkového.
- **Všechny třídy:** lišta nebo panel appky zůstávají a projekt bere hlavní plochu.

### 6. Stav (`stav`): prázdný, chyba, offline, načítání
- **K čemu:** proč tu nic není a co dál.
- **Pořadí bloků:**
  1. ikona
  2. nadpis
  3. 1 věta (co jsem udělala, co máš udělat ty)
  4. nejvýš 1 akce
  5. „Aktualizováno před 12 min“
- Načítání se kreslí `.kostra`, ne točítkem.
- **Nepatří sem:** omluvy, kódy chyb (jen sbalené), smazání už načteného obsahu (chyba patří do karty).
- **Kompaktní a široká:** uprostřed, nejvýš 400. **Střední:** v levém sloupci.
- **Délka:** 1 obrazovka, bez rolování.

### 7. Hra (`hra`): úvod, menu, pauza, výsledek
- **K čemu:** rámy okolo scény hry ze Studia (`data-vetev="studio"`).
- **Pořadí bloků:**
  - úvod: název, 1 věta, „Hrát“ (jediné plné tlačítko), „Jak hrát“
  - menu a pauza: nejvýš 4 volby pod sebou
  - výsledek: číslo (`.cislice`), rekord, „Hrát znovu“
  - HUD: nejvýš 3 údaje v rozích
- **Nepatří sem:** lišta appky, rolování, ovládání pod 44 px.
- **Všechny třídy:** `.scena` na celou výšku. Menu je uprostřed a nejvýš 400 široké. Na šířku má ovládání po stranách.
- **Délka:** bez rolování.

## 6. Navigace

| Třída | Prvek |
|---|---|
| kompaktní a střední | **spodní lišta** (`.lista`, dnešní), 3–5 cílů, ikona + popisek |
| široká | **postranní panel** 256 vlevo, stejné cíle, ikona + popisek vedle, aktivní na `--hlavni-mekka` |
| dva segmenty vedle sebe | panel v levém segmentu |

- Je to jeden prvek (`nav.lista` v obalu `.aplikace`), takže cíle i pořadí jsou všude stejné (R6). Víc než 5 cílů nepřidáváme.
- **Hloubka nejvýš 2:** úroveň 1 = cíl navigace (Přehled, sekce). Úroveň 2 = detail, formulář a projekt z dlaždice. Hlubší věc se otevře jako list zespodu.
- **Zpět vlevo nahoře** v `.hlavicka-pod`, ikona `zpet` s názvem „Zpět na Přehled“. Gesto a tlačítko zpět prohlížeče dělají totéž.
- **Kde jsem:** aktivní cíl je zelený a tučný (`aria-current="page"`), `h1` je název sekce nebo věci a titulek okna „Nákupy · Domov“. Klepnutí na aktivní cíl vrátí na začátek sekce.

## 7. Hlavní akce

Obrazovka má **nejvýš jednu hlavní akce** a jen ta smí být **plné zelené tlačítko**. Je to totéž pravidlo jako „nejvýš 1 plné zelené tlačítko“ v README, jen řečené z druhé strany. Ostatní akce jsou obrysové, jemné nebo ikonové.

| Kde | Kdy |
|---|---|
| **dole v dosahu palce** (`.akce-dole`), přilepená nad lištou | kompaktní: formulář, detail s akcí |
| **na konci obsahu vpravo** | střední a široká: `.akce-dole` se sama odlepí |
| **v hlavičce vpravo**, ikonově | časté vedlejší akce (Přidat, Upravit) |
| **v kartě** | Přehled: akce ke kartě, obrysová |

Přehled plné tlačítko nemá. Nebezpečná akce není nikdy hlavní, nestojí vedle hlavní a nabídne „Vrátit“ v toastu.

## 8. Karta × řádek × dlaždice

| Prvek | Kdy | Pravidlo |
|---|---|---|
| **řádek** | jedna věc v seznamu | Celý řádek je jedna plocha ≥ 44. Odkaz = `a.radek` se šipkou `dal`. Co jde odškrtnout, je `.ukol`. V jednom seznamu je jeden typ řádku. |
| **karta** | skupina řádků k tématu | Nejvýš 1 akce. Na Přehledu **3 položky + „Všechny (12)“**. Karta bez obsahu se neukazuje. |
| **dlaždice** | rozcestník na rovnocenné cíle, nebo souměřitelná čísla | Jen **stejný typ údaje**: buď všechny nesou číslo stejného druhu a jednotky, nebo žádná. Projekty na Přehledu jsou bez čísel, protože počet mají jen 2 z 5. 2–6 dlaždic. |

**Sbalování:** text delší než 6 řádků, Markdown souhrn a karta delší než 1 obrazovka se sbalí do `details`. Otevřené `details` zůstávají otevřené po překreslení.

## 9. Nové CSS (návrh)

Všechno je **opt-in**: nová pravidla platí jen uvnitř `.aplikace`, nebo jsou to nové třídy a modifikátory. Dnešní třídy se nemění.

**tokeny.css** (5 nových):
```css
  --okraj: var(--m-3);            /* 12 / 24 / 32 */
  --mezera-mrizky: var(--m-3);    /* 12 / 16 / 24 */
  --sirka-prehledu: 1040px;       /* strop přehledových obrazovek */
  --vyska-listy: 60px;            /* spodní lišta bez safe area (50 + 2 × 4 + linka) */
  --pant: 0px;                    /* šířka pantu, plní ji segmentový blok */
}
@media (min-width: 600px) { :root { --okraj: var(--m-5); --mezera-mrizky: var(--m-4); } }
@media (min-width: 840px) { :root { --okraj: var(--m-6); --mezera-mrizky: var(--m-5); } }
```
Hranice 600 a 840 budou jen v `tokeny.json` pro Swift, Kotlin a JS, protože v CSS `@media` proměnnou nevezme.

**komponenty.css** (nový oddíl „Rozložení“):
```css
/* Obal appky: lišta dole, od 840 postranní panel. Bez obalu vše jako v 1.1. */
.aplikace .obrazovka { padding-inline: var(--okraj); }
@media (min-width: 840px) {
  .aplikace { display: grid; grid-template-columns: 256px minmax(0, 1fr); min-height: 100dvh; }
  .aplikace > .lista { position: sticky; top: 0; height: 100dvh; flex-direction: column; justify-content: flex-start; gap: var(--m-1);
    padding: calc(var(--m-4) + env(safe-area-inset-top)) var(--m-3) var(--m-3); border-top: 0; border-right: var(--linka-sila) solid var(--linka); }
  .aplikace > .lista a { flex: none; flex-direction: row; justify-content: flex-start; gap: var(--m-3); min-height: var(--dotyk);
    padding: 0 var(--m-3); border-radius: var(--zaobleni-m); font-size: var(--vel-ms); }
  .aplikace > .lista a[aria-current="page"] { background: var(--hlavni-mekka); }
  .aplikace .obrazovka { padding-bottom: calc(var(--m-6) + env(safe-area-inset-bottom)); }
}
/* Přehledová obrazovka */
.obrazovka.prehledova { max-width: var(--sirka-prehledu); }
/* Mřížka karet: 1 / přesně 2 / 2–3 sloupce */
.mrizka { display: grid; grid-template-columns: minmax(0, 1fr); gap: var(--mezera-mrizky); align-items: start; }
@media (min-width: 600px) { .mrizka { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
@media (min-width: 840px) { .mrizka { grid-template-columns: repeat(auto-fill, minmax(min(100%, 264px), 1fr)); } }
.mrizka > .karta { margin: 0; }
.mrizka > .cela { grid-column: 1 / -1; }
/* Malé dlaždice: rozcestník projektů na Přehledu, 3 na řádek už na 375 px, 2 řady = 134 px */
.dlazdice.male { grid-template-columns: repeat(auto-fill, minmax(104px, 1fr)); margin: var(--m-3) 0; }
.dlazdice.male a { padding: var(--m-2) var(--m-3); gap: var(--m-1); font-size: var(--vel-s); }
.dlazdice.male a .ikona { width: 20px; height: 20px; }
/* Řádek-odkaz (doslova z app.css Domova) */
a.radek { color: var(--text); text-decoration: none; min-height: var(--dotyk); align-items: center; }
a.radek > .ikona { color: var(--slabe); }
/* Hlavní akce v dosahu palce, nad lištou */
.akce-dole { position: sticky; bottom: calc(var(--vyska-listy) + env(safe-area-inset-bottom)); z-index: 1;
  display: flex; gap: var(--m-2); padding: var(--m-3) 0; background: var(--pozadi); }
.list .akce-dole { bottom: 0; background: var(--plocha); }
@media (min-width: 600px) { .akce-dole { justify-content: flex-end; } .akce-dole .tlacitko.plne { width: auto; } }
@media (min-width: 840px) { .akce-dole { position: static; } }
/* Scéna hry: celá výška, bez rolování */
.scena { position: relative; height: 100dvh; overflow: hidden; display: grid; place-items: center;
  padding: env(safe-area-inset-top) env(safe-area-inset-right) env(safe-area-inset-bottom) env(safe-area-inset-left); }
/* + segmentový blok z kap. 4 */
```

**Kompatibilita:**
- Domov nepoužívá `.aplikace`, `.mrizka`, `.dlazdice.male` ani `.akce-dole`, takže se nezmění. `a.radek` je stejné pravidlo jako v jeho `app.css`.
- Nic nepotřebuje `color-mix()`.
- `100dvh` má iOS od 15.4, starší prohlížeč ho ignoruje.
- Po OK přegeneruju `ukazka-samostatna.html` a doplním do README oddíl Rozložení (šablony jako text) a změnovník 1.2.

## 10. Přenos na iOS a Android

Jednotky sedí 1 : 1 (CSS px ≈ pt ≈ dp) a tokeny přijdou z `tokeny.json`.

| Smaragd | SwiftUI | Compose (Material 3 Adaptive) |
|---|---|---|
| třída okna | `horizontalSizeClass` (`.compact` / `.regular`), střední × široká podle šířky ≥ 840 pt | `currentWindowAdaptiveInfo().windowSizeClass` (stejné hranice) |
| lišta → panel | `TabView` + `.tabViewStyle(.sidebarAdaptable)` | `NavigationSuiteScaffold`. Na MEDIUM vynutit lištu (`NavigationSuiteType.NavigationBar`), ať platí kap. 3. |
| mřížka karet | `LazyVGrid` (2 sloupce na regular do 840, pak `.adaptive(minimum: 264)`) | `LazyVerticalGrid(GridCells.Fixed(2))` / `GridCells.Adaptive(264.dp)` |
| pant | iOS skládačku zatím nemá | `WindowInfoTracker` → `FoldingFeature` (`isSeparating`, poloha), `windowPosture` |
| hlavní akce dole | `.safeAreaInset(edge: .bottom)` | `Scaffold(bottomBar = …)` |
| zpět | `NavigationStack` | `TopAppBar(navigationIcon = …)` + systémové zpět |

Seznam + Detail (`NavigationSplitView`, `ListDetailPaneScaffold`) se použije, až ho Smaragd přidá.

## 11. Dopad a měření

- **Domov:** dnes se nic nezmění. V zakázce Domov:
  - obal `.aplikace` (panel na iPadu na šířku a na Macu)
  - Dnes podle šablony Přehled s dlaždicemi projektů (ne přes Víc)
  - sekce v `.mrizka`
- **Artefakty (Dokumenty):** dashboardy dostanou `.obrazovka.prehledova` + `.mrizka`, čtení zůstane na 720.
- **Studio:** šablona Hra a `.scena`.

**Výška Přehledu na 390 × 844 se skutečnými daty z 16. 12.** (`/api/prehled`: 5 projektů, 3 věci po termínu, 1 položka v kalendáři, 1 upozornění). Výšku jsem **spočítala z CSS**, protože headless Chrome v sandboxu nejde spustit. Změří vedoucí v prohlížeči: `document.getElementById('prehled-ukazka').getBoundingClientRect().height` minus 20 px čárkovaného rámečku.

| Blok | px |
|---|---|
| hlavička se souhrnem (1 řádek) | 78 |
| hláška (1 řádek) + mezera | 47 + 12 |
| dlaždice projektů 2 řady + mezera | 134 + 12 |
| Čeká na tebe (3 + Všechny) + mezera | 223 + 12 |
| Dnes (1 položka + Celý týden) | 144 |
| **obsah celkem** | **≈ 662** |
| místo na iPhonu (PWA): 844 − 47 horní safe area − 60 lišta − 34 dolní safe area | 703 |

- **Rezerva** je ~ 41 px. Dlaždice končí na ~ 330 px, takže jsou vysoko nad ohybem.
- **Nejhorší případ** (Dnes 2 položky): ≈ 700 px, vejde se těsně. Proto má Dnes na kompaktní nejvýš 2 řádky, hláška 1 řádek a nad dlaždicemi není nadpis oddílu.
- **V Safari bez instalace** (s adresním řádkem ~ 660 px) přesáhne Přehled o pár px. Rozhodující je ale PWA, protože Domov běží jako appka.
- Verze 1 (souhrn 3 řádky, hláška 2 řádky, nadpis „Projekty“, velké dlaždice) by měla ≈ 790 px, tedy o ~ 85 px víc.

**Nová pravidla recenze (návrh do `pravidla/RECENZE.md`):**

| ID | Pravidlo | Typ | Záv. |
|---|---|---|---|
| R9 | Obrazovka odpovídá jedné ze 7 šablon README: pořadí bloků a „nepatří sem“. `data-sablona` je doporučený. | R | 2 |
| R10 | Na 360, 768 a 1280 px nic nepřetéká vodorovně a obsah nepřekročí max. šířku (čtení 720, přehled 1040). Na 768 jsou karty ve 2 sloupcích s mezerou přes střed okna. | A | 2 |
| R11 | Úvodní obrazovka (Přehled) se na 390 × 844 vejde do 1 obrazovky včetně lišty a safe area, dlaždice projektů jsou celé nad ohybem | A | 3 |
| R12 | Přes pant a ohyb jde jen pozadí. Ověřuje se emulací Dua v Chrome DevTools a Android emulátorem skládačky (kniha i stolek). | R | 3 |
| R13 | Navigace má 3–5 cílů a od 840 px je vlevo; na každé šířce nejvýš 1 viditelné `.tlacitko.hlavni` | A | 2 |

## 12. Rozhodnutí a otázky

**Rozhodla správkyně DS (16. 12., na pokyn vedoucí):**
- Okraj obrazovky na telefonu zůstává **12 px**. Je víc místa na 375 px a Domov se nemění.
- **Plovoucí tlačítko (FAB) nepoužíváme nikde.** Přidávání řeší pole nahoře seznamu nebo plus v hlavičce. Vzhled je pak všude stejný a nic nepřekrývá obsah ani pant.

**Pro Vojtu:**
1. **Kdy převést Domov na nové rozložení:** A) v zakázce Domov v továrně, spolu s ostatními úpravami · B) hned po OK jen obal `.aplikace`. **Doporučuji A**, ať se Domov nepřestavuje dvakrát.
2. **Jaké skládací nebo dvoudisplejové zařízení doma opravdu je?** Psal jsi „iphone Duo, skládačky“. Napiš model (např. Galaxy Z Fold 6, Surface Duo 2, Pixel Fold), nebo „žádné, jen do budoucna“. Podle toho ho dám do testování na zařízeních, nebo zůstane jen emulátor.

---
**Stav:** schváleno Vojtou 16. 12. 2026 v 19:27 („2. Ok“). Domov se převede v rámci zakázky („3. ano“). Skládačku doma nemáme, testuje se na emulátoru a v prohlížeči.
