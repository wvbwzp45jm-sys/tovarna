# Detail: Catlight · varianta B „Jedním palcem“ (pro vývojáře)

Stav: 16. 12. 2026 v noci, designér. Platí, pokud vedoucí s kritikem přijmou doporučení ze SMER.md, ráno to potvrdí Vojta. Kdyby vyhrála A, platí všechno kromě oddílu „Ovládání“, který nahradí DESIGN 3 staré hry (joystick, Akce Ø 76, Přepnout Ø 64).

Smaragd 1.3, šablona Hra, `<html lang="cs" data-vetev="studio">`. Scéna kreslí ve vlastní paletě BRAND (`noc`, `beton`, `zed`, `sodik`, `oci`…). Všechno mimo canvas (HUD, pás, menu, texty) je jen z tokenů a komponent. Náčrt herní obrazovky je v `navrhy/smer-b/index.html`.

## 1. Pravidla a konstanty (jedno pravidlo všude)

| Co | Hodnota |
|---|---|
| Dlaždice | 16 px logicky, svět 48 px na dlaždici jako dřív. Hitbox Naoko r 15, Hamlet r 19 světových px. |
| Chůze (1 klepnutí, šipky) | tichá · Naoko 2,6 dl/s · Hamlet 2,0 dl/s |
| Běh (dvojklep do 350 ms, Shift + šipky) | Naoko 3,4 dl/s · Hamlet 2,6 dl/s · kruh hluku 2,5 dl |
| Pes vidí | kužel baterky 48°, dosah 4 dl (zeď, bedna i regál ho stíní) **nebo** kočku ve světle lampy v přímé viditelnosti do 7 dl, ať kouká kamkoli |
| Pes nevidí | kočku ve tmě mimo kužel, nikdy |
| Pes slyší | běh do 2,5 dl (bez raycastu) → dojde k místu, 2 s se rozhlíží („?“) a vrací se na trasu |
| Zahlédnutí | 0,6 s odpočet (obrys kužele a oči kočky tikají `obojek`), pak chycení. Když kočka do 0,6 s zmizí ze světla, nic se nestane. Hvězda 2 je ale pryč. |
| Vypínač | Naoko cvakne → lampa zhasne na 8 s v úrovni 1 a na 6 s jinde. Posledních 1,5 s bliká. Hamlet si lehne → tma trvá, dokud leží. |
| Chycení | úroveň znovu od začátku (kočky, pes, lampy, víčko), bez životů |
| Hvězdy | 1 obě kočky venku · 2 nikdo vás nezahlédl (ani jednou nezačal odpočet) · 3 víčko |

## 2. Ovládání a rozměry

**Dotyk a myš (jeden ukazatel, druhý současný dotyk se ignoruje):**
- **Klepnutí na podlahu:** aktivní kočka jde nejkratší cestou po dlaždicích (BFS, 4 směry + úhlopříčky bez řezání rohů).
  - Klepnutí se přichytí k nejbližší průchozí dlaždici v okruhu 1 dlaždice. Na zeď dál než 1 dlaždici se nic nestane.
  - Cesta je čárkovaná `oci` (limetková), na konci je kroužek cíle. Při běhu jsou čárky delší a kolem kočky pulzuje kruh hluku.
- **Klepnutí na předmět** (vypínač, mříž, plechovka): plocha 48 × 48 CSS px. Kočka dojde na sousední dlaždici a provede akci své kočky:
  - Naoko: „Cvaknout“,
  - Hamlet: „Lehnout“ (vypínač), „Shodit“ (plechovka).
  - Když kočka akci neumí, nápověda řekne proč („Tam nevylezu.“, „Tudy se nevejdu.“).
- **Klepnutí na druhou kočku** (kruh ≥ 48 px) nebo na přepínač dole kočku přepne.
- **Zastavení před světlem:** když další dlaždice cesty leží ve světle lampy, které pes právě vidí, kočka zastaví na kraji. Nápověda řekne „Ve světle tě uvidí. Zhasni lampu, nebo klepni znovu.“ Další klepnutí na cíl ji pošle i světlem. Kužel baterky hra nehlídá.
- **Hamlet vstane**, když dostane nový cíl nebo když klepneš na „Vstát“.

**Klávesnice:** šipky nebo WASD pro tichou chůzi, Shift pro běh, mezerník pro Akci (předmět na sousední dlaždici), Tab nebo Q pro přepnutí, Esc pro pauzu, Enter pro hlavní tlačítko overlaye. Při klávese se zruší cesta z klepnutí.

**Rozvržení (měřeno po vykreslení, ne podle zařízení):**
- **HUD:**
  - Odsazení safe area + 12 px.
  - Vlevo nahoře `h1` (20 px) „1 · Cela“ a pod ním `.napoveda` (15 px, nejvýš 2 řádky, šířka ≤ 72 %, na střední a široké ≤ 45 %).
  - Vpravo nahoře `.tlacitko` „Pauza“ (44 px) a pod ní `.stitek` „Víčko 0/1“, po sebrání `.stitek.aktivni` „Víčko 1/1“.
- **Scéna:** celá úroveň. Měřítko je největší z ×3 / ×2 / ×1,5 / ×1, při kterém se mapa vejde mezi HUD a pás. Na výšku 390 × 844 vyjde ×2 (384 × 512), na 320 × 568 ×1,5, na tabletu 820 × 1180 ×3 a na počítači 1280 × 800 ×3 (s pásem po stranách). Vykresluje se nearest-neighbour a dithering tmy je předpočítaný do vrstvy (B0 úprava 5).
- **Pás dole** (na výšku, šířka < 840):
  - Výška 64 + 12 nahoře + safe area + 12 dole, obsah nejvýš 400 px uprostřed.
  - Vlevo `.prepinac` „Naoko | Hamlet“ (O3: výška 64). Každá volba ≥ 112 px a má ikonu `kocka`, jméno a pod ním stav 12 px: „schovaná“, „čeká“, „drží vypínač“, „venku“, „vidí tě!“.
  - Vpravo 1–2 sloty 64 × 64 (O1), mezera 8:
    - kontextová akce („Cvaknout“, „Lehnout“, „Vstát“, „Shodit“) jen když kočka stojí u předmětu, jinak je slot prázdný a nic neskáče,
    - v úrovni 3 „Mňau“.
  - Žádné plné zelené tlačítko. Hlavní akce je klepnutí do scény.
- **Na šířku a od 840 px:** pás se rozdělí do sloupců po stranách scény. Vlevo je název a nápověda, vpravo Pauza, Víčko, přepínač svisle (2 × 64) a sloty. Scéna jde na celou výšku.

## 3. Obrazovky a texty (přesně)

Každá obrazovka má jednu hlavní akci (jediné `.tlacitko.hlavni`). Overlaye mají `.list-pozadi`, panel je uprostřed a široký nejvýš 400 px. Enter spustí hlavní akci a Esc zavře nebo vrátí.

### Úvod (Hra · úvod)
- Obraz: dvě zelené oči ze starého loga (SVG), jednou za 4 s mrknou. Při `prefers-reduced-motion` nemrkají.
- Název `h1` 40 px: **Catlight**, pod ním `.slabe` **Blues Run Home**.
- Věta: **Dostaň Naoko a Hamleta ze skladu: ve tmě je pes nevidí, ale slyší.**
- Hlavní: **Hrát**. Spustí nejvyšší odemčenou úroveň. Když je odemčená úroveň 2 a víc, je pod tlačítkem `.slabe` „Pokračuješ úrovní 2 · Skladiště“.
- Obrysové: **Úrovně**. Jemné: **Jak hrát**.

### Jak hrát (list zespodu, `.list`)
- `h2` **Jak hrát**
- Řádek s ikonou `svetlo`: **Světlo tě prozradí. Ve tmě tě pes nevidí, ale slyší, když běžíš blízko.**
- Řádek s ikonou `kocka`: **Každá kočka umí něco jiného. Naoko proleze mříží a cvakne vypínač. Hamlet si na vypínač lehne a drží ho.**
- Řádek s ikonou `hra`: **Doveď obě kočky k východu. Když tě pes chytí, úroveň začne znovu.**
- Ovládání pro dotyk: **Klepni, kam má kočka jít. Dvojím klepnutím běží. Klepnutím na vypínač ho použije. Kočky přepínáš dole.**
- Ovládání pro klávesy (jen když poslední vstup byl klávesnice nebo myš bez dotyku): **Šipky: chůze · Shift: běh · mezerník: akce · Tab: přepnout · Esc: pauza**
- Hlavní: **Rozumím**

### Výběr úrovní (Hra · menu)
- `.hlavicka-pod` s „Zpět“ a **Úrovně**.
- 3 dlaždice, jediný druh čísla jsou hvězdy:
  - **1 · Cela** „2 ze 3 hvězd“,
  - **2 · Skladiště** „0 ze 3 hvězd“,
  - **3 · Rampa** „Zamčeno“ bez čísla.
  - `aria-label`: „Úroveň 1 Cela, 2 ze 3 hvězd“.
- Zamčená dlaždice není klikací a nese ikonu zámku podle O5. Do té doby stačí text „Zamčeno · dohraj Skladiště“.

### Hra
Viz oddíl 2 a náčrt. Úroveň začne bez odpočtu a pes se hýbe od prvního snímku. První nápověda se objeví hned.

### Pauza (Hra · menu, nejvýš 4 volby)
- `h2` **Pauza**
- Hlavní: **Pokračovat** · obrysové **Znovu úroveň** · obrysové **Úrovně** · jemné **Zvuk: vypnutý** / **Zvuk: zapnutý** (jen když je zvuk postavený, jinak jsou volby 3).

### Chycení (Hra · menu, překryv)
- Zpětná vazba: záblesk 80 ms a otřes 6 px / 220 ms (bez nich při `prefers-reduced-motion`), 300 ms klidu a pak panel.
- `h2` **Viděl tě.**
- Text: **Zkus to znovu.** Od 2. chycení ve stejném kroku přibude rada podle místa:
  - v hale: **Za bednou tě pes nevidí. Počkej, až se otočí.**
  - ve světle: **Lampu zhasne vypínač vlevo dole.**
  - při běhu blízko psa: **Pes tě slyšel. Klepni jednou a jdi potichu.**
- Hlavní: **Znovu**

### Výsledek (Hra · výsledek)
- `h2` **Venku.** a text **Vzduch voní jako svoboda.**
- `.cislice` se 2 poli:
  - **1:14** „čas“,
  - **1:02** „rekord“. Při novém rekordu je místo toho `.stitek.aktivni` **Nový rekord**.
- 3 řádky hvězd, splněné s ikonou `hotovo`, nesplněné `.slabe`:
  - **Obě kočky venku**,
  - **Nikdo vás nezahlédl**,
  - **Víčko**.
- Hlavní: **Další úroveň** · obrysové **Hrát znovu** · jemné **Úrovně**.
- Když se úložiště nepovede: `.slabe` **Hvězdy se v tomhle okně nepamatují.**

### Konec kapitoly (po úrovni 3, Hra · výsledek)
- `h2` **Kapitola 1 hotová.** a text **Venku je Praha. Naoko a Hamlet míří domů.**
- `.cislice`: **7 z 9** „hvězd“ a **6:40** „celkový čas“.
- Zamčená dlaždice: **Kapitola 2: cesta do Nových Butovic** a pod ní „Brzy“.
- Hlavní: **Hrát znovu** (úroveň 1, hvězdy zůstanou) · jemné **Úrovně**.

## 4. Úroveň 1 · Cela

Mapa 12 × 16 dlaždic (192 × 256 px). Souřadnice jsou (x, y) od levého horního rohu, sloupce 0–9 a dál A = 10, B = 11.

```
    0123456789AB
 0  ############
 1  #...x..#####
 2  #NH.x.*#####
 3  #...x..#####
 4  ##.#########
 5  #..........#
 6  #..........#
 7  #UB........#
 8  #..........#
 9  #...------.#
10  #..........#
11  #..........#
12  #1.......L.#
13  #######....#
14  #######2EEE#
15  ########===#
```

| Znak | Co | Pozice |
|---|---|---|
| N, H | start Naoko (aktivní) a Hamleta, cela x 1–3, y 1–3, výstup z cely (2,4) | (1,2), (2,2) |
| x | mříž, projde jen Naoko, Hamlet ani pes ne, výhled psa neblokuje | x 4, y 1–3 |
| * | víčko (hvězda 3), ve tmě za mříží | (6,2) |
| U | úkryt: kužel ho nikdy nezasáhne. Ve hře je to stínová nika, a když v ní kočka stojí, svítí zelený kroužek a stav „schovaná“. | (1,7) |
| B | bedna: neprojdeš, stíní výhled | (2,7) |
| - | trasa psa Bručouna: y 9, x 4 → 9 → 4, 1,5 dl/s, pauza 1 s na koncích (otočení). Start (6,9), jde vlevo. | y 9 |
| L | lampa. Svítí na dlaždice x 6–10, y 11–13 (bez zdí) a pes ji z trasy vždy vidí. | (9,12) |
| 1 | vypínač u vstupu do chodby, ve tmě | (1,12) |
| 2 | vypínač u východu, ve tmě | (7,14) |
| E | východ (zóna), ve tmě. Kočka v něm je v bezpečí a čeká. | x 8–10, y 14 |
| = | vrata ven (dekor, otevřená) | x 8–10, y 15 |

**Krok 1 · tma a pes** (jediná nová věc: pes vidí jen tam, kam svítí):
- Hráč klepne za bednu do úkrytu U a odtud dolů podél levé zdi (x 1) na (1,11).
- Levý sloupec y 8–10 je v kuželu jen tehdy, když pes stojí v x ≤ 5 a kouká vlevo. To je asi 1,7 s z cyklu 8,7 s, **bezpečné okno je tedy přibližně 7 s** (≥ 3 s).
- U, cela a řádek 12 x 1–5 kužel nikdy nezasáhne, takže všude, kde se čeká, je bezpečno.
- Cesta x 1 je od trasy psa vzdálená 3 dlaždice, tedy víc než dosah hluku 2,5 dlaždice, a i běh po vyznačené cestě projde.

**Krok 2 · lampa a vypínač** (nová věc: světlo zhasneš):
- Chodba y 12 vede k východu přes světlo lampy. Ve světle je na cestě 3 dlaždice (0,9 s pro Naoko), takže se tudy bez zhasnutí neprojde.
- **Cesta A:** Hamlet si lehne na 1, lampa je zhaslá, Naoko dojde do E. Pak Naoko cvakne 2 a má 8 s tmy, Hamlet z 1 do E urazí 9 dlaždic za 4,5 s. Rezerva je 3 s.
- **Cesta B:** Naoko cvakne 1 a má 8 s tmy. Přepnutí na Hamleta zabere asi 0,5 s a Hamlet dojde do E za 4,5 s. Pak se Naoko vrátí k 1, cvakne a za 3,5 s je venku.
- Kužel psa na řádky 11–14 nedosáhne, pozor je potřeba jen na lampu.

**Nápovědy podle kroků** (vždy 1 věta, nahoře, mění se jen při události; první hodnota je pro dotyk, za lomítkem pro klávesy):

| Stav | Nápověda |
|---|---|
| start, nikdo v U ani pod řádkem 10 | „Klepni za bednu. Tam tě pes neuvidí.“ / „Dojdi šipkami za bednu. Tam tě pes neuvidí.“ (+ pulzující kroužek na U, 3×) |
| aktivní kočka v U | „Schovaná. Až pes půjde doprava, klepni dolů k vypínači.“ / „…, jdi dolů k vypínači.“ |
| aktivní kočka v y ≥ 11, druhá výš | „Dobře. Přepni dole na Hamleta a přiveď ho stejnou cestou.“ / „… Tabem přepni na Hamleta …“ (jméno podle kočky) |
| obě kočky v y ≥ 11, lampa svítí | „Lampa u východu tě prozradí. Klepni na vypínač.“ / „… Stoupni si k vypínači a zmáčkni mezerník.“ |
| Naoko cvakla | „Tma jen na chvíli. Klepni na východ.“ / „Tma jen na chvíli. Běž k východu.“ |
| Hamlet leží na vypínači | „Hamlet drží tmu. Přepni na Naoko a klepni na východ.“ |
| jedna kočka v E, Hamlet venku z E | „Naoko je u východu. Cvakni vypínač vedle ní a přiveď Hamleta.“ |
| jedna kočka v E, Naoko venku z E | „Hamlet je u východu. Naoko si vypínač cvakne sama.“ |
| Naoko u mříže (≤ 1 dl), nebo po 20 s v cele | „Za mříží se něco leskne. Projde jen Naoko.“ |
| Hamlet klepnut na mříž | „Tudy se nevejdu.“ |
| zastavení na kraji světla | „Ve světle tě uvidí. Zhasni lampu, nebo klepni znovu.“ |

**Kontrola nápověd (H1, pro testera):** každou větu zkus udělat přesně podle ní, skutečným klepnutím na `hra.bodDlazdice(x, y)`. Cíle: první správný krok do 30 s, první dohrání za 1–3 min, se znalostí pod 60 s.

## 5. Úroveň 2 · Skladiště (stručně)

Nová věc: plechovka a hluk běhu.

```
    0123456789AB
 0  ############
 1  #NH.......c#
 2  #..........#
 3  #.########.#
 4  #.########.#
 5  #..........#
 6  #..........#
 7  #...D......#
 8  #.RRRRRRRRR#
 9  #..........#
10  #####*##...#
11  ########EEE#
12  ########===#
```

- **D (4,7):** pes stojí a hlídá vlevo. Kužel kryje průchod (1,6)–(1,8), takže bez rozptýlení dolů nevede žádná cesta.
- **c (10,1):** regál s plechovkou. Hamlet ji shodí ze sousední dlaždice. Hluk má dosah 8 dl bez raycastu.
  - Pes jde přes (10,5) a chodbu x 10 k plechovce, cesta mu trvá asi 5 s. Pak 6 s čichá a otočený je k plechovce.
  - Hamlet mezitím musí odejít vlevo, 7 dlaždic za 3,5 s.
  - Průchod vlevo je volný zhruba 14 s.
- **R:** nízký regál. Neprojdeš ho a výhled stíní, zvuk ne.
  - Chodba y 9 je od stanoviště psa 2 dlaždice, takže tam běh uslyší.
  - Tady se učí „nespěchej“: „Za regálem tě pes nevidí, ale slyší. Klepni jednou, ať jdeš potichu.“
- **Víčko (5,10)** je ve výklenku přímo pod psem a vede k němu jen chůze.
- **Nápovědy:**
  - start: „Pes hlídá cestu dolů. Hamlet: shoď plechovku vpravo nahoře.“
  - po hluku: „Pes jde za zvukem. Odejdi potichu a běžte dolů.“
  - v chodbě y 9 viz výše.
- **Okna** ≥ 1,5 s, ověřit přes `hra.tik`.

## 6. Úroveň 3 · Rampa (stručně)

Nová věc: Mňau a jistič na čas. Konec kapitoly.

- Hala 12 × 16. Tři lampy (3,6), (6,9), (9,6) svítí na celý střed. Pes obchází obdélník x 2–9, y 4–11 a vidí celé světlo.
- **Hamlet** začíná v kotci (1–2, 1–2) a brána je na (3,2).
- **Naoko** začíná vpravo nahoře (10,1) vedle vypínače brány V (10,2).
  - Krok 1: Naoko cvakne V a brána se otevře natrvalo.
- **Jistič J** je u východu (9,13) a k němu se jde tmou podél pravé a dolní zdi (x 10, y 14). Kužel tam nedosáhne, když pes stojí na levé straně trasy.
  - Krok 2: Naoko cvakne J a všechny 3 lampy zhasnou na 6 s, posledních 1,5 s blikají.
  - Hamlet může J místo toho držet, nejvýš 6 s, pak jistič vyhodí a Hamlet se zvedne.
- **Mňau** (slot v pásu, klávesa M): druhá kočka jde za volající po BFS tiše a 1,25× rychleji.
  - Hamlet přejde tmavou halu z kotce k J (asi 11 dl za 4,4 s) v okně 6 s.
  - Mňau slyší i pes do 3,5 dl.
- **Východ** E je x 8–10, y 15. Víčko (6,1) je za mříží mezi kotcem a V a dostane se k němu jen Naoko.
- **Nápovědy:**
  - start: „Hamlet je zavřený. Naoko: cvakni vypínač vedle sebe.“
  - pak: „Dojdi tmou podél zdi k jističi u východu.“
  - u jističe: „Cvakni jistič a hned zavolej Hamleta Mňau.“
- **Výhra** vede na Konec kapitoly.

## 7. Stavy

| Stav | Chování |
|---|---|
| Skrytí stránky (`visibilitychange` hidden, `pagehide`) | Hra se zastaví na Pauze a zvuk se uspí. Po návratu zůstane Pauza, nic samo nepokračuje. V `?test=1` se nepauzuje. |
| Otočení a změna velikosti | Když hra běží, přejde na Pauzu. Pak se přepočítá měřítko a rozvržení (výška, šířka a `visualViewport`, kvůli liště Safari). |
| Malá výška | Když se mapa nevejde ani v ×1: nápověda se zkrátí na 1 řádek (`.na-radek`, celé znění v `aria-label`). Když to nestačí, kamera začne svisle sledovat aktivní kočku. Pod 280 px výšky se ukáže šablona Stav: ikona `info`, „Málo místa“, „Otoč telefon na výšku nebo zvětši okno.“ |
| Offline | Po prvním načtení hraje ze service workeru (vlastní scope `/projekty/tovarna/catlight/`, verze cache, B0 úprava 6), bez hlášky. |
| Úložiště nejde | Hraje se dál. Na Výsledku je věta „Hvězdy se v tomhle okně nepamatují.“ |
| `prefers-reduced-motion` | Bez otřesu, záblesku, pulzu lampy a mrkání. Cesta je plná, bez pohybu čárek. |
| Načítání | Hra má < 400 kB, Úvod se ukáže hned a písmo se načítá se `swap`. Bez točítka. |
| Odpočet zahlédnutí | Obrys kužele tiká `obojek`, ve stavu kočky v pásu je „vidí tě!“ a `aria-live` řekne „Pes tě vidí.“ |

## 8. Pant, skládačky, Duo

- Přes pant smí jen scéna (výjimka Smaragdu). HUD, nápověda, pás ani overlay přes pant nejdou.
- **Dva segmenty vedle sebe** (Duo, kniha na šířku): levý segment drží HUD a pás pod sebou, pravý celou úroveň, měřítko se počítá podle segmentu.
- **Segmenty nad sebou** (stolek): nahoře scéna, dole HUD a pás.
- **Bez API** (rozložená skládačka na výšku, 600–839):
  - nápověda je široká nejvýš 45 %,
  - přepínač stojí v levé polovině a sloty v pravé, takže střed pásu zůstane prázdný,
  - overlay má nejvýš 400 px a stojí uprostřed, takže na střední šířce přes ohyb jde. Proto se na střední zarovná do levého sloupce (šablona Stav).

## 9. Test API (převzít a doplnit)

- `?test=1`: smyčka nejede přes rAF a hra se nepauzuje.
- Funkce:
  - `hra.tik(n)` posune hru o n kroků po 1/60 s,
  - `hra.stav` vrací kočky (x, y, stav), psa (x, y, směr, stav), lampy, cestu, hvězdy a čas,
  - `hra.snimek()` vrátí PNG plátna,
  - `hra.ovladani()` vrátí středy voleb přepínače a slotů,
  - **nově `hra.bodDlazdice(x, y)`** vrátí CSS px středu dlaždice pro skutečné pointer klepnutí. Teleport žádný.

## 10. Návrhy odchylek od Smaragdu

O1 `.herni` slot 64 × 64, O3 `.prepinac` ve výšce 64 se stavem, O4 ikona `pauza` (zatím text „Pauza“), **O5 ikony `hvezda` a `zamek`** (zatím text „2 ze 3 hvězd“, „Zamčeno“). Rozhodne správce DS a Vojta. Do té doby se staví bez nich podle textů výše.
