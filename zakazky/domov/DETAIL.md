# Detail: Domov (přestavba) · fáze 3, směr A Karty · Smaragd 1.3

Stav: 16. 12. 2026 večer, designér. **Oprava po bráně B3 (RECENZE-DETAIL.md, NEPROŠLA kvůli R12): 16. 12. v noci**, seznam oprav je v oddílu 14. Podklady: ZADANI.md, OBSAH.md v3, SMER.md (vybrána A, Vojta 20:07), RECENZE-SMER.md, ROZHODNUTI.md (směr A; Anička jen společné věci; Smaragd 1.3 schválen, Úkoly se otevírají na Doma, karta Pro Vojtu zůstává; Couple goals 2022 se nezobrazuje; řádek limitů se bez pole `limity` skryje), README Smaragdu 1.3, ostrý Domov (`~/kod/domov/app`, jen čteno).

**Náčrty:** `navrhy/detail/` (klikací kopie `~/minie/projekty/tovarna/nahledy/domov-detail/`, v Domově `/projekty/tovarna/domov-detail/`).
- `index.html` je rozcestník obrazovek a stavů.
- `domov.html` je běžný den se všemi obrazovkami. Navigace přes hash (`#prehled`, `#ukoly-doma`, `#ukoly-vojta`, `#nakupy`, `#projekty`, `#souteze`, `#majetek`, `#minie`, `#projekt/<složka>`).
- Stavy: `nejhorsi-den.html`, `hodne-dat.html`, `prazdny.html`, `nacitani.html`, `chyba.html`, `offline.html`.
- Parametry adresy: `?pismo=130` zvětší všechny tokeny `--vel-*` ×1,3, `?rozpocet=679` nastaví mez pro ustupování Přehledu, `?rezim=tmavy`.
- Data jsou snímek `/api/prehled` z 16. 12. 21:28 (`navrhy/detail/prehled.json`), nic se nenačítá živě. Stavy jsou upravené kopie snímku. Vyrábí je `generuj-detail.py` (`python3 generuj-detail.py`).
- **Náčrty nemají `<style>`.** Používají jen třídy Smaragdu 1.3. Lepidla z náčrtu A nahradily `.karta > h2 > .tlacitko`, `.na-radek`, `.na-dva-radky`, `a.hlaska`, `.mrizka` (auto-fit), `.dlazdice.male` (3, nebo 6) a ikona `rodokmen`.
  - Inline styl zbyl na dvou místech: výška rámečku projektu (návrh odchylky D1) a šířka pruhu v grafu (data, stejně jako v ostrém Domově).
  - R12 (nic přes střed na střední šířce) řeší náčrt bez změny Smaragdu, ale dvěma obezličkami: prázdný `<template>` v `.mrizka` (obsah zůstane v levém sloupci) a JS, které od 600 px rozdělí dlaždice do dvou rozcestníků po 3. Čisté řešení je návrh odchylky D6.
  - Skrývání flexových komponent dělá JS přes `style.display`, protože `.prepinac`, `.hlaska` a `.radek` přebijí atribut `hidden` (D3).

---

## 0. Co platí na všech obrazovkách

### Navigace a úrovně
- **Cíle:** Přehled · Úkoly · Nákupy · Projekty (ikony `kocka`, `ukol`, `nakupy`, `projekty`). Do 839 px `nav.lista` dole, od 840 px postranní panel 256 px (`.aplikace`).
- **Úroveň 2:** Soutěže, Majetek, Stav Minie a projekt v rámečku.
  - Lišta na nich svítí **vždy na Projektech**, i když přišel člověk z Přehledu. Je to stejné pravidlo pro všechny čtyři a odpovídá místu obrazovky v mapě (úprava OBSAH v3, kde projekt svítil „podle toho, odkud“; důvod K2, R6).
  - Zpět je vlevo nahoře (`.hlavicka-pod`) a vrací tam, odkud člověk přišel: „Zpět na Přehled“, nebo „Zpět na Projekty“.
- **Kde jsem:** `h1` = název sekce, titulek okna „Soutěže · Domov“. Odkaz s názvem X otevře obrazovku X (dlaždice Všechny → Projekty, „Všechny 12“ → Úkoly · Pro Vojtu).
- **Staré adresy** (`#/prehled`, `#/dnes`, `#/nakupy`, `#/domov`, `#/vic`) přesměruje appka na nové: Dnes → Přehled, Domácnost → Úkoly › Doma, Víc → Projekty. Záložky v telefonech tak dál fungují.

### Třídy okna (změřeno, oddíl 9)
| Třída | Přehled | Seznamy (Úkoly, Nákupy, Majetek, Projekty) | Detail (Soutěže, Stav Minie) |
|---|---|---|---|
| kompaktní < 600 (telefon, vnější displej skládačky 344, panel Dua ~540) | 1 sloupec: hlavička, hláška, Dnes, Pro Vojtu, dlaždice 3 × 2 | 1 sloupec; Úkoly s přepínačem Doma · Pro Vojtu | 1 sloupec: odpověď, akce, podrobnosti |
| střední 600–839 (iPad na výšku, rozložená skládačka na výšku) | `.mrizka` přesně 2 sloupce: hláška jen vlevo; Dnes \| Pro Vojtu; dlaždice 3 \| 3 (dva rozcestníky v `.mrizka`). Mezera mřížky leží na středu okna (na 768 přesně 376–392, střed 384 = ohyb) | 2 sloupce; Úkoly Doma \| Pro Vojtu bez přepínače | vlevo odpověď a výhry / stav, vpravo čísla a podrobnosti |
| široká ≥ 840 (iPad na šířku, Mac, Duo přes oba displeje) | panel 256 vlevo, strop 1 040; 2 karty si dělí šířku napůl (1.3), dlaždice 3 \| 3 | 2 sloupce (dvě karty napůl, 1.3) | 2 sloupce |

**Práh 872 (nález 8):** na 840–871 px má obsah méně než 552 px (2 × 264 + 24), takže se `.mrizka` na široké složí do **1 sloupce** (Úkoly pak 2,22 obr., Pro Vojtu pod Doma). Dva sloupce jsou na široké až od **872 px**. Smaragd to připouští („2–3 sloupce“), Domov to přijímá: šířka 840–871 je jen úzké okno na Macu. Dlaždice jsou tam pod sebou 3 a 3.

**Skládačka a Duo:**
- **Složená skládačka (344):** jako telefon. Dlaždice jsou 3 v řadě a končí na 647 px.
- **Rozložená skládačka (střední):** obsah stojí ve 2 sloupcích a mezera mezi nimi padne na ohyb. **Přes střed okna nevede žádný text ani ovládání:** změřeno na 600, 700, 768 a 839 px na všech obrazovkách ve všech stavech (oddíl 9). Co by šlo přes celou šířku (hláška, poznámka a hledání v Nákupech, prázdný a chybový stav), stojí v levém sloupci.
- **Duo se dvěma segmenty:** segmentový blok `komponenty.css` posadí panel a první sloupec do levého segmentu. Platí to jen pro obrazovky, kde je `.mrizka` přímým obsahem: Přehled, Úkoly, Nákupy, Majetek, Soutěže a Stav Minie. Hlavička se do levého segmentu zúží sama.
- **Ověření:** jen čtením CSS, emulace segmentů ani Android emulátor tu nejsou (Z2 až po simulátorech).

### Stavy (stejné vzorce všude)
| Stav | Jak vypadá | Náčrt |
|---|---|---|
| **Načítání** | Při prvním spuštění bez uložených dat mají karty nadpis a `.kostra` (Přehled: souhrn kratka, Dnes 2, Pro Vojtu 3) a dlaždice jsou hned celé, bez čísla. **S uloženými daty (`localStorage domov-data`, ostrý Domov už má) se kostra neukazuje:** vykreslí se poslední data a obnoví se na místě, nic neposkočí. | `nacitani.html` |
| **Chyba po kartách** | Když chybí jedna část dat, má jen ta karta `.karta.chyba`. Nadpis zůstane, akce v záhlaví je „Zkusit znovu“ a pod ní 1 věta „Připomínky se nenačetly, ostatní je v pořádku“. Ostatní karty i dlaždice zůstanou. Když chybí data celé obrazovky (Nákupy bez Připomínek, Soutěže bez statistiky, **Majetek bez `majetek`, Stav Minie bez `ulohy`**), použije se šablona Stav: ikona `chyba`, nadpis, 1 věta, „Zkusit znovu“ a čas posledního načtení. **Výpadek dat se nikdy nevydává za prázdno** („Zatím nic nesepsaného“ jen když `majetek` přišel a má 0 položek). Dlaždice bez dat je bez čísla, nikdy „—“. | `chyba.html` (Přehled, Úkoly, Nákupy, Soutěže, Majetek, Stav Minie) |
| **Offline** | Zůstanou poslední data a jedna neutrální hláška `div.hlaska` s ikonou `offline`: „Offline · data z 21:28 · odškrtávat půjde po připojení“. Na Přehledu nahradí hlášku o problému (pořád jen 1 hláška), počet upozornění zůstane ve Stavu Minie. Odškrtnutí offline neproběhne, checkbox se vrátí a toast řekne „Jsi offline. Odškrtni, až bude spojení.“ | `offline.html` |
| **Prázdný** | Dnes: „Dnes nic. Užij si to.“ (1 řádek `.slabe`). Karta Pro Vojtu bez úkolů zmizí (karta bez obsahu se neukazuje). Prázdné seznamy mají `.prazdne` s nadpisem a 1 klidnou větou bez akce: „Doma je hotovo.“, „Nic nečeká.“, „Nic nechybí.“, Majetek „Zatím nic nesepsaného.“. Soutěže bez výher: „Zatím nic. Losuje se průběžně.“ a všechna čísla 0 (Celkem i Kdo hraje), dnes „Dnes se nehrálo“. | `prazdny.html` |
| **Hodně dat** | Skupina s víc než 15 řádky ukáže prvních 10 a zbytek je v `details` „Dalších n“. Při víc než 15 úkolech pro Vojtu je otevřená jen 1. skupina. Od 50 položek mají Nákupy pole hledání. Karta Pro Vojtu na Přehledu má nejvýš 2 úkoly + „Všechny úkoly n“ dole. Text je zkrácený `.na-radek` nebo `.na-dva-radky` a celé znění je o úroveň dál nebo v `aria-label`. Víc upozornění se ukáže jako „3 věci potřebují pozornost“. | `hodne-dat.html` |
| **Nejhorší den** | 2 dnešní věci, 2 prošlé a dlouhá hláška. Karta Dnes neroste, protože víc dnešních věcí se slije do 1 řádku „2 dnes · …“. | `nejhorsi-den.html` |
| **Písmo 130 %** | Přehled ustupuje podle Smaragdu 1.3, měří po vykreslení spodní hranu dlaždic proti mezi. Krok 1: Dnes se slije do 1 řádku „1 dnes · 2 po termínu“ → Úkoly › Doma. Krok 2: hláška zmizí a souhrn dostane „· 1 upozornění“, jen když se vejde na řádek. Krok 3: rolovat. Kroky se vrací, když je místo (při změně velikosti se měří znovu). | `domov.html?pismo=130&rozpocet=679` |

### Texty a čísla
- Tón podle Smaragdu: nejdřív výsledek, tlačítka jsou slovesa („Zkusit znovu“, „Zavřít“), bez žargonu.
- **Text hlášek (nález 5).** Hlášku na Přehledu a upozornění ve Stavu Minie čte celá rodina, ne jen Vojta:
  1. **Nejdřív výsledek v lidské řeči**, co se stalo nebo nestalo: „Rohlík mě odhlásil.“, „Ranní export Připomínek se nepovedl.“ Ne název rutiny, souboru, klíče nebo služby.
  2. **Pak co dělat:** buď co má udělat člověk (sloveso, kde: „Přihlas se v appce Rohlíku na Macu“), nebo co udělá Minie a kdy („Zkusím to znovu v 7:30.“). Když nemusí nikdo nic, hláška nevzniká, stačí řádek ve Stavu Minie.
  3. **Důsledek jen když mění den** („úkoly jsou ze včerejška“, „nákup v pátek musíte objednat ručně“). Na Přehledu je vidět jen 1. věta (`.na-radek`), proto musí stačit sama.
  4. Minie píše v 1. osobě (Smaragd), ženský rod. Bez kódu, cest, ID rutin a anglických chyb. Technické znění zůstává v logu rutiny a ve sbalených skupinách Stavu Minie (název rutiny + `.stitek`).
  5. Hlášky skládá **Minie při zápisu** `upozorneni[]` (skripty), ne appka. Appka text nepřekládá, jen ho zkrátí na 1 řádek. Dokud skripty píšou technicky, je to úkol pro Minie, ne pro appku.
  - Příklad v náčrtu: „Rohlík mě odhlásil. Přihlas se v appce Rohlíku na Macu, ať připravím páteční košík.“ (dřívější „Záloha na GitHub: domov: chybí klíč pro GitHub.“ už neplatí, zálohu Minie opravila).
- Emoji z dat se při zobrazení odstraňují (Připomínky, Markdown soutěží).
- Čísla: tisíce s úzkou mezerou, `%` a `Kč` s úzkou mezerou, časy bez nuly (7:00), data „so 19. 12.“, do týdne se zkratkou dne, jinak „11. 1. 2027“.
- **Jeden význam čísla:** na dlaždicích jen „získáno, Kč“ (dnes jen Soutěže 2 950 Kč), v Úkolech jen počty položek, ve Stavu Minie jen časy.

---

## 1. Přehled · šablona `prehled` · úroveň 1

- **Hlavní úkol:** zjistit, co dnes čeká a co hoří.
- **Hlavní akce:** žádné plné tlačítko. Nejčastější akce je odškrtnout úkol Vojty 1 klepnutím.

| # | Blok | Třídy | Obsah (data 16. 12.) | Klepnutí |
|---|---|---|---|---|
| 1 | hlavička | `.hlavicka` > `div.na-radek` > `h1` + `p.slabe.na-radek`; `.tlacitko.ikonove` Obnovit | „Přehled“ · „st 16. 12. · 4–8 °C, převážně oblačno“ (1 řádek, bez čísel) | Obnovit: načte data, toast „Aktualizováno 21:30“ |
| 2 | hláška (jen při problému) | `.mrizka` > `a.hlaska.pozor` (ikona `pozor` + `span.na-radek` + ikona `dal`) + `template`; od 600 jen v levém sloupci (R12, D6) | text z dat podle pravidla „Text hlášek“: „Rohlík mě odhlásil. Přihlas se v appce Rohlíku na Macu, ať připravím páteční košík.“; při 2 a víc „n věci potřebují pozornost“ | → Stav Minie |
| 3 | karta Dnes | `.karta` > `h2` (ikona `dnes`, „Dnes“, `.stitek` „z Připomínek“) + nejvýš 2 × `a.radek` (`span.na-radek` + ikona `dal`) | „**1 dnes** · 19:00 Leštidlo a sůl do myčky“ · `a.radek.prosle` „**2 po termínu** · Koťata granule objednat, Zalít kytky“ (počet napřed, slovo „Dnes“ se neopakuje s nadpisem) | Dnes → Úkoly › Doma › Dnes; Po termínu → Úkoly › Doma › Po termínu (tam jsou právě ty 2) |
| 4 | karta Pro Vojtu | `.karta` > `h2` (ikona `ukol`, „Pro Vojtu“, `.osoba` V) + 2 × `label.ukol` (`input[aria-label=celé znění]` + `span.na-radek` název) + `.tlacitka` > `a.tlacitko` „Všechny úkoly 12“ | Simulátory pro Továrnu · Domácnost → Automatizace | checkbox: odškrtne (toast „Odškrtnuto. Vrátíš ho dalším klepnutím na úkol.“, řádek zůstane přeškrtnutý do dalšího obnovení; s D4 tlačítko „Vrátit“); „Všechny úkoly 12“ → Úkoly · Pro Vojtu |
| 5 | dlaždice | kompaktní `nav.dlazdice.male` > 6 × `a` (3 × 2); od 600 `.mrizka` > 2 × `nav.dlazdice.male` po 3 (R12, D6) (ikona + `b.na-radek` + `span` jen s číslem) | Knihy (`dokument`), Soutěže (`soutez`, „2 950 Kč“, `aria-label` „Soutěže, získáno 2 950 Kč“), LEGO (`cena`), Rodokmeny (`rodokmen`), Budovy (`domacnost`), Všechny (`dal`, `aria-label` „Všechny projekty“) | projekt v rámečku / Soutěže / Projekty |

- **Proč „Všechny úkoly“ dole a jen 2 úkoly (nález 4):** tlačítko v záhlaví karty (`.karta > h2 > .tlacitko`, záporný okraj −12 px) se dotýkalo checkboxu prvního úkolu (0 px), takže špatný zásah odškrtl úkol. Dole v `.tlacitka` je od posledního úkolu 12 px (změřeno). Aby Přehled zůstal na 1 obrazovce, ukazuje karta 2 úkoly místo 3 (oddíl 9).
- **Název úkolu (nález 9):** text do první dvojtečky, tečky, závorky nebo pomlčky, bez kódu v \`…\`, bez adres a bez `cz.minie.` u názvů rutin. Když by název měl pod 10 znaků („GitHub“), přidá se první část za dvojtečkou („GitHub: propojit účet“). Uvozovky se neuříznou. Stejný název je na Úkolech.
- **Nepatří sem:** karta Čísla, spotřeba, Nákupy, surový Markdown, druhá hláška, plné tlačítko, nadpis nad dlaždicemi.
- **Pořadí Dnes:** kalendářní položka shodná s připomínkou se ukáže jednou, s časem z kalendáře.
- **Po termínu** počítá jen Domácí práce + Opravit. Prošlá položka z Nákupů je jen v Nákupech.
- **Kompaktní:** v pořadí 1–5. **Střední, široká:** hláška v levém sloupci, Dnes | Pro Vojtu vedle sebe, dlaždice pod nimi 3 | 3 (každá trojice ve svém sloupci, mezera na středu).
- **Stavy:**
  - Načítání: kostra v kartách a dlaždice bez čísla.
  - Chyba Připomínek: karta Dnes `.chyba` se „Zkusit znovu“, Pro Vojtu i dlaždice zůstanou.
  - Offline: hláška offline místo hlášky o problému.
  - Prázdno: „Dnes nic. Užij si to.“ a karta Pro Vojtu zmizí.
  - Nejhorší den a hodně dat: stejná výška.
  - 130 %: kroky ustupování, viz oddíl 9.

## 2. Úkoly · šablona `seznam` · úroveň 1

- **Hlavní úkol:** projít a odškrtnout, co je potřeba udělat.
- **Hlavní akce:** odškrtnout úkol Vojty (`.ukol`). Řádky z Připomínek jsou jen ke čtení (`.radek` bez checkboxu).

| # | Blok | Třídy | Obsah |
|---|---|---|---|
| 1 | hlavička | `.hlavicka` | kompaktní „Úkoly · Doma“ / „Úkoly · Pro Vojtu“, střední a široká „Úkoly“; podnadpis „Doma 24 · Pro Vojtu 12“ |
| 2 | přepínač (jen < 600) | `.prepinac` (2 volby, `aria-pressed`) | Doma · Pro Vojtu. Výchozí je **Doma** (ROZHODNUTÍ 21:24), poslední volba se pamatuje na zařízení (`localStorage domov-ukoly`). Odkazy z Přehledu volbu přepnou. |
| 3 | panely | `.mrizka` > 2 × `div` s `h2` („Doma“ `.osoba.oba` / „Pro Vojtu“ `.osoba` V); `h2` jen od 600 | |
| 3a | Doma | `p.slabe` „Z Připomínek, jen ke čtení · odškrtni v Připomínkách · stav z 7:00“; skupiny `h3.oddil` + `.karta` s `.radek` (`.prosle`), vpravo datum | Po termínu (2) · Dnes (1, „19:00 dnes“) · Tento týden (5) · Opravit (2) · Později (14, sbalené `details`). Bez Couple goals 2022. |
| 3b | Pro Vojtu | skupiny ze souboru `h3.oddil` + `.karta` s `label.ukol` > `input` + `span.na-dva-radky` (zaškrtávátko u 1. řádku, 1.3); text je **název** (pravidlo v oddílu 1), celé znění v `aria-label` a `title`, otázka 1 | U Macu – základ domácnosti (5) · Z mobilu (4) · Až bude čas (3, sbalené) · Hotovo (19, sbalené). Nadpis skupiny bez čísla pořadí a bez poznámky v závorce, počet jen jednou. |

- **Celé znění (rozhodnutí 17. 12.):** úkoly Pro Vojtu se v Úkolech ukazují celé, bez `.na-dva-radky` (Vojta: „Celé“, ROZHODNUTI.md 2026-12-17 · Celé znění úkolů, Smaragd 1.4 schválen, stavba); zkrácený název zůstává jen v kartě Pro Vojtu na Přehledu.
- **Klepnutí:** checkbox odškrtne (POST /api/ukol beze změny). Řádek Doma nic nedělá: nemá šipku ani checkbox, takže nevypadá jako úkol (K2).
- **Kompaktní:** přepínač a jeden panel. **Střední, široká:** Doma | Pro Vojtu vedle sebe, bez přepínače, mezera přes ohyb.
- **Přepínač (nález 4):** segmenty mají mezi sebou 2 px, je to vzor Smaragdu (`.prepinac`). Nechávám ho: špatný zásah jen přepne pohled, nic nezapíše a jde vrátit dalším klepnutím.
- **Stavy:**
  - Načítání: kostra ve skupinách.
  - Chyba Připomínek: panel Doma `.karta.chyba` „Připomínky se nenačetly. Úkoly pro Vojtu jsou v pořádku“, panel Vojty zůstane.
  - Prázdno: „Doma je hotovo. Nové věci přibudou z Připomínek každé ráno v 7:00.“ a „Nic nečeká.“
  - Hodně dat: skupina nad 15 → 10 + „Dalších n“; nad 15 úkolů Vojty otevřená jen 1. skupina.
  - Offline: odškrtnutí se vrátí s toastem.
- **Místo pro featury** (FEATURY.md): 1 „odškrtnout domácí práci“ změní `.radek` v Doma na `.ukol`, tedy jen typ řádku, ne rozložení. 4 „Kalendář na týden“ přidá do skupiny Tento týden řádky z kalendáře.

## 3. Nákupy · šablona `seznam` · úroveň 1

- **Hlavní úkol:** zjistit, co koupit. **Hlavní akce:** žádná (jen čtení; featura 2 sem přidá pole „Přidat…“ jako blok 3 šablony).
- **Bloky:**
  1. `.hlavicka` „Nákupy“ · „58 položek · jen ke čtení · stav z 7:00“
  2. `p.slabe` „V seznamu jsou zatím i svatba a úkoly. Rozdělení v Připomínkách čeká na vaše OK.“ (jen dokud seznam obsahuje svatební položky, OBSAH 6)
  3. `label.pole` „Hledat v nákupech“ (2 a 3 jsou v `.mrizka` + `template`, od 600 jen v levém sloupci, R12) (`input type=search`, od 50 položek); hledání filtruje řádky, otevře sbalené a při 0 výsledcích ukáže `.prazdne` „Nic takového v seznamu není.“
  4. `.mrizka` skupin: Po termínu (1, `.prosle`) · S termínem (1, „Lvice Elsa · Babi filmy“, so 19. 12.) · Bez termínu (56: 10 + „Dalších 46“)
- **Šířky:** kompaktní 1 sloupec, od 600 skupiny ve 2 sloupcích.
- **Stavy:**
  - Chyba: šablona Stav „Nákupní seznam se nenačetl“ + „Seznam máš i v Připomínkách“ + Zkusit znovu + „Naposledy načteno v 7:00“.
  - Prázdno: „Nic nechybí.“
  - Načítání: kostra.
  - Hodně dat (100): 10 + Dalších 90, hledání.
- **Vyřazeno z Nákupů:** karty LEGO, Knihy, TV Sony a soundbary (OBSAH 5).

## 4. Projekty · šablona `seznam` · úroveň 1

- **Hlavní úkol:** otevřít projekt, který není na Přehledu. **Hlavní akce:** žádná.
- **Bloky:**
  1. `.hlavicka` „Projekty“ · „7 projektů“
  2. `.karta` s jedním typem řádku `a.radek` (`span.na-radek` název + `span.slabe` popis + ikona `dal`): Knihy · 79 tipů, Soutěže · získáno 2 950 Kč, LEGO · 11 příležitostí, Rodokmeny · 38 osob, Budovy · 5 domů, Majetek · 43 věcí, Náhledy z Továrny. Návody k domu jen když existuje `index.html` (dnes ne).
  3. `h2.oddil` „Minie“ + `.karta` s `a.radek` „Stav Minie · 1 upozornění“ / „· vše běží“
- **Šířky:** kompaktní 1 sloupec, od 600 vedle sebe seznam | Minie.
- **Stavy:** seznam projektů je z `projekty` (server), takže prázdný není nikdy. Chybí-li počet, řádek je bez popisu.

## 5. Soutěže · šablona `detail` · úroveň 2

- **Hlavní úkol:** zjistit, co se dnes hrálo, co vyhrálo a co odkliknout.
- **Hlavní akce:** dnes žádná, odklikává se v Chromu na Macu. Featura 3 sem přidá blok „Na vás“ jako bod 3 šablony a featura 5 „K uplatnění“.
- **Bloky:**
  1. `.hlavicka-pod` „Soutěže“
  2. odpověď `div.hlaska` (ikona `soutez`) z řádku SOUHRN: „Dnes přihlášeno 14 (Vojta 9, Anička 5) · k odkliknutí 6 v Chromu · e-mailem 4 · dnes nové výhry 0“; bez dat „Dnes se nehrálo“
  3. `.karta` Výhry 3. Nejdřív výhra s dnešní akcí, pak ostatní s akcí, nakonec uplatněné. Řádek: název (tučně, když výhra čeká na akci) + `.slabe` stav + vpravo Kč, např. „**2 vstupenky na Vánoční koncert FOK** · vyzvednout dnes na pokladně · 2 400 Kč“. Při víc než 3 výhrách je **pod řádky** `.tlacitka` „Všechny 5“ (`aria-label` „Všechny výhry, 5“) → `.list` zespodu (3. úroveň se nepřidává).
  4. `.karta` Celkem (ikona `cena`): řádek „Získáno · 2 950 Kč“ a pod ním `p.slabe` „Hráno 179 · čeká na los 116 · úspěšnost 4,8 %“, který se zalomí. **Dřív `.cislice`:** její sloupce mají pevné minimum 84 px, které s písmem neroste, a při 200 % „úspěšnost“ přetekla (nález 2).
  5. `.karta` Brzy výsledky 3 + dole „Všechny 5“ (list zespodu)
  6. `.karta` Kdo hraje: `.osoba` V + jméno + `.slabe` „· hráno 179 · výhry 3“ v jednom zalomitelném textu (bez `.vpravo`, nález 2). Částka je jen v Celkem (jedno číslo na jednom místě, nález 6).
  7. sbalené `details`: Po týdnech (`.pruh`, 8 týdnů), „Celý dnešní přehled od Minie“ (`.md`, bez emoji)
  8. `p.slabe` „Data z 16. 12. 6:15“
- **Šířky:** kompaktní v pořadí 1–8. Od 600 `.mrizka`: vlevo odpověď a výhry, vpravo 4–8.
- **Písmo 200 % (nález 2):** 390 i 360 bez vodorovného přetečení (oddíl 9).
- **Stavy:**
  - Chyba: šablona Stav „Soutěže se nenačetly“ + „Statistiku přepisuji každé ráno v 6:15…“ + Zkusit znovu. Dlaždice Soutěže pak nemá číslo.
  - Prázdno: „Dnes se nehrálo“, „Zatím nic. Losuje se průběžně.“, brzy výsledky a Po týdnech se neukážou, Celkem i Kdo hraje mají 0 (nález 6).
  - Hodně dat (12 výher, 30 výsledků): 3 + Všechny, list zespodu.

## 6. Majetek · šablona `seznam` · úroveň 2

- **Hlavní úkol:** zjistit, co doma máme a co ověřit. **Hlavní akce:** žádná.
- **Bloky:**
  1. `.hlavicka-pod` „Majetek“
  2. `p.slabe` „43 věcí · 6 k ověření · stav z 13. 12.“
  3. `.mrizka`: K ověření (6, otevřená, řádek „Momidži · Deskovky · obývák…“); Návrhy prodeje (jen když jsou); druhy sbalené v `details`: Deskovky 20, Knihy 10, LEGO 10, Rostliny 2, Ostatní 1. Prázdná Elektronika se neukáže.
- **Šířky:** od 600 ve 2 sloupcích.
- **Stavy:**
  - Prázdný (`majetek` přišel, 0 položek): „Zatím nic nesepsaného. Majetek sepisuje Minie z fotek…“.
  - Chyba (`majetek` chybí nebo nemá `kategorie`): šablona Stav, ikona `chyba`, „Majetek se nenačetl“, „Soupis je v pořádku, jen se teď nepřečetl. Zkusím to znovu při obnovení.“, Zkusit znovu, „Naposledy načteno 16. 12. 21:28“ (nález 12).
  - Hodně dat: K ověření 10 + Dalších n.

## 7. Stav Minie · šablona `detail` · úroveň 2

- **Hlavní úkol:** ověřit, že Minie a rutiny běží. **Hlavní akce:** žádná.
- **Bloky:**
  1. `.hlavicka-pod` „Stav Minie“
  2. odpověď (nález 7): **zelená `div.hlaska.ok` (ikona `hotovo`) „Vše běží · kontrola 21:28“ jen bez upozornění.** Při jakémkoli upozornění `.hlaska.pozor` „1 upozornění · rutiny běží · kontrola 21:28“, při rutině s chybou „3 upozornění · 1 rutina nedoběhla · kontrola …“.
  3. upozornění: `.karta` „Co potřebuje pozornost“ (ikona `pozor`), každé upozornění 1 `.radek` s celým lidským textem (pravidlo Text hlášek). Rutina s chybou přidá svou `pozn` (lidsky), ne svůj technický název.
  4. **Limity Claude** (`.karta`, 2 řádky „5 h · zbývá 22 % (do 23:00)“, „Týden · zbývá 89 %“). **Jen když API pošle pole `limity`.** Bez něj se nevykreslí nic, ani nadpis. Dnes pole není, v `domov.html` proto chybí, ukázka je v `hodne-dat.html#minie`.
  5. sbalené: Úlohy Minie (10), Rutiny Macu (12), Trezor (1 řádek), „Odkud a kdy jsou data“ (Připomínky 7:00, Soutěže 6:15, Úlohy 18:59, Majetek 13. 12., Domov 21:28). Řádek má název, `.slabe` kdy a `.stitek` stav (`.ok` „běží“, `.pozor`, `.chyba`, neutrální „čeká na 1. běh“).
- **Šířky:** od 600 vlevo odpověď, upozornění a limity, vpravo sbalené.
- **Vstupy:** hláška na Přehledu a Projekty › Minie.
- **Chyba** (`ulohy` chybí): šablona Stav, ikona `chyba`, „Stav Minie se nenačetl“, „Přehled rutin se nepřečetl, Minie ale může běžet dál. Zkusím to znovu při obnovení.“, Zkusit znovu, čas posledního načtení (nález 12). Ne holá obrazovka.

## 8. Projekt (Knihy, LEGO, Rodokmeny, Budovy, Náhledy) · šablona `projekt` · úroveň 2

- **Bloky:** `.hlavicka-pod` (Zpět + název projektu) a pod ní `iframe` na celou zbylou výšku. Výška zatím inline, viz návrh odchylky D1.
- Lišta svítí na Projektech. Zpět vede na Přehled nebo Projekty podle toho, odkud člověk přišel.
- Obsah projektu je mimo zakázku.

---

## 9. Měření (designér, 16. 12. ~21:45)

> První verze před bránou B3. Čísla Přehledu a Soutěží po opravě jsou v **9b** níže, tahle tabulka zůstává pro srovnání.

**Jak:**
- Měřila jsem ve vestavěném prohlížeči (okno 1024 × 768). Každá velikost byla `iframe` přesně dané šířky a výšky, protože emulace pod ~547 px nefunguje.
- Do iframu jsem vložila `kontroly/prohlizec.js` přes `contentWindow.eval` a k tomu změřila `getBoundingClientRect().bottom` dlaždic.
- Písmo 130 % = tokeny `--vel-*` ×1,3.
- Prohlížeč nemá safe area. Rozpočet proto platí pro souřadnice v prohlížeči: **390 × 844: 679** (844 − 47 − 34 − 84), **360 × 780: 664** (lišta ~704 − 40).
- Emulaci okna jsem neměnila, nakonec jsem ji pro jistotu vrátila na preset desktop.

**R11: spodní hrana dlaždic na Přehledu (px, menší je lepší)**
| Data · písmo | 390 × 844 (mez 679) | 360 × 780 (mez 664) |
|---|---|---|
| běžný den 16. 12. · 100 % | **653**, krok 0, rezerva 26 | **653**, krok 0, rezerva 11 |
| nejhorší den · 100 % | 653, krok 0 | 653, krok 0 |
| hodně dat · 100 % | 653, krok 0 | 653, krok 0 |
| běžný den · **130 %** | **659**, krok 1 (Dnes do 1 řádku), rezerva 20 | **659**, krok 1, rezerva 5 · Obnovit 41 × 44 (D2) |
| nejhorší den · 130 % | 659, krok 1 | 659, krok 1 · D2 |
| hodně dat · 130 % (12 450 Kč a 128 950 Kč na dlaždicích, 1. řada 128 px) | 633, krok 2 (hláška pryč; „· 3 upozornění“ se do souhrnu nevešlo, a tak tam není) | 633, krok 2 · D2 |

- Proti náčrtu směru (662) je Přehled o 9 px nižší.
- Bez ustupování by při 130 % byl o 1 řádek (44 px) delší, tedy nad oběma mezemi. Krok 1 je proto při zvětšeném písmu potřeba vždy.
- Ve všech řádcích tabulky je 0 přetečení, 0 chyb kontrastu a 0 písma pod 12 px. Jediný malý dotykový cíl je D2.

**Ostatní obrazovky, data 16. 12. (výška v obrazovkách; `prohlizec.js` zelené, pokud není uvedeno jinak)**
| Obrazovka | 390 × 844 | 360 × 780 | 320 × 568 | 768 × 1024 | 1280 × 800 |
|---|---|---|---|---|---|
| Přehled | 1 | 1 | 1,23 (699 px, mimo cíl ZADANI; dlaždice 3 v řadě, nic nepřetéká) | 1 | 1 |
| Úkoly · Doma | 1,28 | 1,39 | — | 1,14 (2 sloupce) | 1,37 (2 sloupce) |
| Úkoly · Pro Vojtu | 1,41 | 1,52 | 2,09 | (vedle Doma) | (vedle Doma) |
| Nákupy | 1,34 | 1,44 | — | 1,16 | 1,28 |
| Projekty | 1 | 1 | — | 1 | 1 |
| Soutěže | 1,53 | 1,76 | 2,62 (výhra s dlouhým štítkem přetékala, opraveno: stav je teď text) | 1 | 1 |
| Majetek | 1,46 | 1,58 | — | 1 | 1 |
| Stav Minie | 1 | 1 | — | 1 | 1 |

- **Stavy na 390:**
  - prázdný: všechny obrazovky 1 obr., dlaždice na 311;
  - chyba: Přehled 1 obr., dlaždice na 565; ostatní ≤ 1,46;
  - offline: jako běžný den;
  - načítání: vše 1 obr., dlaždice na 499;
  - hodně dat: Doma 1,61, Pro Vojtu 1,0 (otevřená jen 1. skupina), Nákupy 1,34 (na 360: 1,44), Soutěže 1,48, Majetek 1,70, Stav Minie 1,17.
- Žádná sekce na 390 nepřesáhne 2 obrazovky.
- **Tmavý režim** (390: Přehled, Úkoly · Pro Vojtu, Soutěže): zelené.
- **Šířky Přehledu:**

  | Šířka | Mřížka | Dlaždice | Poznámka |
  |---|---|---|---|
  | 344 | 1 sloupec | 3 v řadě, konec 647 | |
  | 600 | 2 × 268 | 3 | |
  | 768 | 2 × 352 | 6 | mezera 376–392, střed 384 |
  | 884 | panel + 2 × 270 | 3 | |
  | 1280 | panel + 2 × 468 | 6 | |

### 9b. Měření po opravě B3 (designér, 16. 12. v noci)

Stejný postup: vlastní nová záložka, `iframe` přesné velikosti, emulace beze změny, záložku jsem na konci zavřela. Text měřen přes `Range.getClientRects()` po oříznutí předky s `overflow` (zkrácený `.na-radek` se počítá jen ve viditelné části).

**R12, střed okna na střední šířce.** Hledáno: text nebo ovládací prvek (`a`, `button`, `input`, `summary`, `label`, `.ukol`, `.osoba`, `.stitek`, ikona), který leží přes svislý střed okna.
- **600, 700, 768 a 839 px × 7 souborů (běžný den, nejhorší den, hodně dat, prázdný, načítání, chyba, offline) × 8 obrazovek (Přehled, Úkoly · Doma, Úkoly · Pro Vojtu, Nákupy, Projekty, Soutěže, Majetek, Stav Minie) = 224 měření: 0 prvků přes střed, 0 přetečení.**
- Dlaždice na Přehledu (všech 7 stavů stejně):

  | Šířka | Levá trojice | Pravá trojice | Mezera / střed |
  |---|---|---|---|
  | 600 | 24–292 | 308–576 | 292–308 / 300 |
  | 700 | 24–342 | 358–676 | 342–358 / 350 |
  | 768 | 24–376 | 392–744 | 376–392 / 384 |
  | 839 | 24–412 | 428–815 | 412–428 / 419,5 |

- Hláška (dříve 24–576 na 600, 24–676 na 700) a hledání v Nákupech (dříve 24–744 na 768) jsou teď jen v levém sloupci.

**R11, spodní hrana dlaždic na Přehledu (px), po opravě**
| Data · písmo | 390 × 844 (mez 679) | 360 × 780 (mez 664) |
|---|---|---|
| běžný den, nejhorší den, hodně dat, offline · 100 % | **665**, krok 0 | 621, **krok 1** (bez kroku 665, o 1 px přes) |
| totéž · 130 % | 671, krok 1 | 618, **krok 2** (hláška pryč) |
| chyba · 100 % / 130 % | 577 krok 0 / 652 krok 0 | 577 krok 0 / 652 krok 0 |
| prázdný · 100 % / 130 % | 311 / 350, krok 0 | 311 / 350, krok 0 |
| načítání · 100 % / 130 % | 499 / 527, krok 0 | 499 / 527, krok 0 |

- Proti první verzi (653) je Přehled o 12 px vyšší: „Všechny úkoly 12“ je dole s mezerou 12 px (nález 4) a karta má 2 úkoly místo 3. Na 390 se pořád vejde bez ustupování, na 360 je potřeba o krok víc.
- **Nález 4:** „Všechny úkoly 12“ (44 px vysoké) má od posledního úkolu **12 px** ve všech stavech (dřív 0 px).

**Písmo 200 % (nález 2), Soutěže:** 390 a 360 × běžný den, hodně dat, prázdný: **bez vodorovného přetečení** (scrollWidth = šířka). Při 200 % jsem prošla i všech 8 obrazovek v 6 stavech na 390 a 360: jediné přetečení bylo „Všechny výsledky 30“ na 360 (363 px), opraveno na „Všechny 30“ s `aria-label`, potom 0. Na 320 × 640 při 200 % přetéká o 4 px lišta (Smaragd, „Projekty“) a datum v Brzy výsledcích, mimo rozsah recenze.

**Výšky obrazovek na 390 × 844 po opravě (obrazovek):** Úkoly · Doma 1,28 · Pro Vojtu 1,21 (dřív 1,41, kratší názvy) · Nákupy 1,34 · Projekty 1 · Soutěže **1,67** (dřív 1,53: „Všechny“ jsou pod řádky a Celkem je karta) · Majetek 1,46 · Stav Minie 1. Na 360 Soutěže 1,81. Hodně dat: Soutěže 1,69, Majetek 1,70, Stav Minie 1,20. Chyba: všechny obrazovky 1.

**`prohlizec.js`:** 390 × 844 a 768 × 1024 × 5 stavů (běžný den, nejhorší den, prázdný, chyba, offline) × 7 obrazovek = 70 obrazovek, **všechny zelené** (bez přetečení, malých cílů, malého písma, chyb kontrastu a ovladačů bez názvu).

**Nepokryto:** Duo (segmenty) a skládačka v emulátoru (Z2), skutečná safe area v PWA (Z3), T1/T2 (statický náčrt), Úkoly · Pro Vojtu s celým zněním (otázka 1).

---

## 10. Datový kontrakt `/api/prehled`

Nic se neodebírá ani nemění. Appka čte jen tato pole:

| Pole | Kde | Když chybí nebo je špatně |
|---|---|---|
| `ted`, `pocasi` | souhrn | souhrn jen s datem |
| `pripominky[]` (Domácí práce, Opravit, Nákupy), `kalendar[]`, `export_cas` | Dnes, Úkoly › Doma, Nákupy | karta Dnes a panel Doma `.chyba`, Nákupy šablona Stav |
| `ukoly_vojta[]` (+ POST /api/ukol beze změny) | Pro Vojtu, Úkoly | karta Pro Vojtu `.chyba` |
| `upozorneni[]` (lidské věty, pravidlo Text hlášek), `ulohy` (`claude`, `launchd`, `trezor`, `ted`; **`problemy` je dnes číslo, ne seznam**: problémy se počítají ze `stav` úloh `pozor`/`chyba`, text z `pozn`) | hláška, Stav Minie | bez `upozorneni`: bez hlášky; bez `ulohy`: Stav Minie šablona Stav s chybou |
| `souteze` (1. řádek SOUHRN + Markdown), `souteze_stat` (`celkem`, `vyhry`, `brzy_vysledky`, `osoby`, `po_tydnech`, `cas`) | Soutěže, dlaždice | Soutěže šablona Stav, dlaždice bez čísla |
| `knihy.penize.vydelano`, `knihy.nalezeno`, `lego.stats.deals`, `projekty[]` | dlaždice, Projekty | bez čísla / bez popisu |
| `majetek` | Majetek, Projekty | chybí: šablona Stav s chybou; 0 položek: prázdný stav |
| **`limity`** (nepovinné, přibude): `{ "pet_hodin_zbyva": 22, "pet_hodin_do": "23:00", "tyden_zbyva": 89, "cas": "…" }` | Stav Minie, karta Limity | **karta se nevykreslí** (ověřeno v `domov.html`) |

`spotreba`, `tv` a `soundbary` zůstávají v API, ale appka je nečte.

## 11. Přechod z dnešního Domova

| Dnes | Po přestavbě |
|---|---|
| lišta Přehled · Dnes · Nákupy · Domácnost · Víc | Přehled · Úkoly · Nákupy · Projekty; staré hashe přesměrovat (oddíl 0) |
| Přehled: karta Souhrn se znakem a pozdravem (`.karta.zvyraznena.souhrn`), 10 dlaždic `.prehled-dlazdice` s čísly různého druhu, karta Čísla, karta „Kdo nejvíc čerpá limit“ | hlavička se souhrnem 1 řádek, hláška, Dnes, Pro Vojtu, 6 `.dlazdice.male`; Čísla a spotřeba vyřazeny (1a, 2a); dlaždice Dnes, Úkoly, Domácnost, Nákupy, Rutiny, Majetek vyřazeny (lišta, Projekty) |
| sekce Dnes (časová osa „Dnes a zítra“, Čeká na tebe) | Přehled › karta Dnes (jen dnešek a prošlé) a Úkoly › Doma (týden) |
| sekce Domácnost (Domácí práce, Opravit, Couple goals) | Úkoly › Doma; Couple goals 2022 se nezobrazuje |
| Víc: Pro Vojtu, projekty, soutěže, majetek, rutiny, spotřeba | Úkoly › Pro Vojtu, Projekty, Soutěže, Majetek, Stav Minie; spotřeba pryč |
| Nákupy: seznam + karty LEGO, Knihy, TV | jen seznam (+ hledání) |
| `#offline` pod hlavičkou | hláška offline (na Přehledu místo hlášky o problému, jinde nad obsahem) |
| **`.ukol.kratky`: text úkolu nejvýš 3 řádky** (Dnes › Čeká na tebe), datum „od“ vpravo | **Přehled: 1 řádek `.na-radek`, jen název do první dvojtečky. Úkoly › Pro Vojtu: `.na-dva-radky` (2 řádky, celé znění v `aria-label` a `title`), dřív bylo ve Víc celé znění.** Datum přidání „od“ mizí (K3: datum má v appce jen význam termínu). Otázka 1. |
| toast „Odškrtnuto.“ s tlačítkem Vrátit (`.toast button` v app.css) | náčrt (Smaragd 1.3): toast „Odškrtnuto. Vrátíš ho dalším klepnutím na úkol.“, řádek zůstane přeškrtnutý do obnovení a druhé klepnutí vrátí. Po schválení 1.4 (D4 přijato) toast „Odškrtnuto“ + `button` „Vrátit“ (nález 11). |
| úlohy a rutiny s vlastními tečkami (`.uloha`, `.stav-tecka`) | `.radek` + `.stitek.ok/.pozor/.chyba` s `.tecka` |

**Z `app.css` po přestavbě odpadne:** `.souhrn`, `.kdy`, `.celky`, `.sloupce`/`.sloupec*`, `.prehled-dlazdice*`, `.cisla-*`, `.cislice.tri`, `.karta > h2 a`, `.karta > h2 .stitek`, `.karta h3`, `details.sprava`, `.ukol.kratky*`, `.ukol .ukol-text`, `.ukol > .slabe`, `.uloha*`, `.stav-*`, `a.radek` (je ve Smaragdu), `#offline`.
**Zůstane jen:** `#ramec` (do schválení D1), `.toast button` (když D4), `#obnovit.nacita` (točení ikony při obnově).

**Další technika:**
- Nová verze cache v `sw.js` (PB11), před testem odregistrovat service worker (PB10).
- Ustupování Přehledu měří po vykreslení a po změně velikosti okna.
- Obal: všechny obrazovky v jednom `div` uvnitř `.aplikace` (D3).

## 12. Návrhy odchylek pro správce DS

Smaragd 1.3 pokryl všech 9 odchylek ze směru (O1–O9). Zbylo tohle:

| ID | Co | Proč to nejde existujícím prvkem | Návrh |
|---|---|---|---|
| **D1** | Rámeček projektu na celou zbylou výšku | Šablona Projekt to chce, ale Smaragd nemá třídu. `.scena` je jen pro hry (100dvh, bez lišty). Dnes to dělá `#ramec` v app.css a v náčrtu inline styl z tokenů. | `.ramec` (iframe: blok, 100 % šířky, výška `100dvh − hlavička-pod − lišta − safe area`, zaoblení l, bez rámečku) |
| **D2** | Ikonové tlačítko v `.hlavicka` se smrskne pod 44 px (41 × 44 na 360 při 130 % písma), protože `.tlacitko` nemá `flex: none` | Bez CSS nejde. Zkrácení souhrnu `.na-radek` pomohlo jen částečně. | `.hlavicka > .tlacitko { flex: none }` (oprava, ne nový vzhled; R11 a P2) |
| **D3** | `.obrazovka` jako přímé dítě `.aplikace` se na široké zúží na šířku obsahu (`margin: 0 auto` v mřížce = fit-content; na 1024 měřeno 490 px místo 768) | Náčrt to obchází obalem `<div>` kolem obrazovek. Dál `.prepinac`, `.hlaska` a `.radek` mají `display: flex` a přebijí `hidden`. | README: „obrazovky v `.aplikace` balit do jednoho prvku“, nebo `.aplikace > .obrazovka { width: 100% }`; `[hidden] { display: none !important }` do základu |
| **D4** (volitelné) | Akce „Vrátit“ v toastu | `.toast` tlačítko nemá (ostrý Domov ho stylí v app.css). | `.toast > button` (podtržené, tučné, ≥ 44 px na výšku). Bez D4 platí chování z náčrtu (druhé klepnutí vrací). |
| **D6** (R12, po B3) | Obsah jen v levém sloupci `.mrizka` a rozcestník 3 \| 3 na střední šířce | `.mrizka > :only-child` roztáhne jediný prvek přes oba sloupce, takže hláška a hledání šly přes střed. Náčrt to obchází prázdným `<template>` jako druhým dítětem. Dva `.dlazdice.male` v `.mrizka` by na kompaktní měly mezi řadami 12 px místo 8, náčrt je proto rozděluje JS až od 600 px. | `.mrizka > .sloupec` (zůstane v 1. sloupci, i když je jediný) a `.mrizka > .dlazdice.male + .dlazdice.male` s mezerou `--m-2` na kompaktní. Podrobně `navrhy-ds/smaragd-1.4.md`, D6. |
| **D5** (k úvaze) | Částky od 100 000 Kč na `.dlazdice.male` při 130 % písma zalomí číslo na 2 řádky (1. řada dlaždic 128 px), Přehled musí ustoupit o krok víc. Dnes reálně není (2 950 Kč). | Pravidlo „dlaždice se nezmenšují“ a formát čísel Smaragdu. | formát „129 tis. Kč“ od 100 000 na dlaždicích, nebo přijmout krok 2 |

**Drobnosti, které nejsou odchylky:**
- Název dlaždice je `b.na-radek`, takže má tučnost 700 místo 600, jak bylo v náhledu 1.3. Rozdíl je malý, lepidlo jsem nedávala.
- `.kostra` je 34 px na řádek proti 44 px `.ukol`. Při prvním spuštění bez uložených dat proto dlaždice po načtení posunou o ~150 px (499 → 653). S uloženými daty se kostra neukazuje, takže to nevadí. Kdyby to vadilo, správce může přidat `.kostra.radek` (44 px).

## 13. Otevřené otázky

1. **Celé znění úkolů Vojty (pro Vojtu, nález 10).** Úkoly mají až 288 znaků a jsou to návody s příkazy. Náčrt teď ukazuje jen **název** (nález 9: „Simulátory pro Továrnu“, „GitHub: propojit účet“) a celé znění je jen v `aria-label`/`title`, na dotyku se k němu nikdo nedostane. Ve Víc bylo dosud celé.
   - a) Na Úkolech celé znění pod názvem. Odhad Pro Vojtu ~1,8 obr. na 390, neměřeno.
   - b) Název, **celé znění v listu zespodu** po klepnutí na text (checkbox zvlášť, mění chování `.ukol`).
   - c) Jen název jako teď.
   - **Doporučuji celé znění** (a nebo b, podle toho, jestli chceš návod vidět hned): úkol, ze kterého nepoznáš, co udělat, nesplní účel. Technika v textu pak zůstane jen u tebe, ve společné části appky (Přehled) je jen název.
2. **Správce DS:** D1–D5 jsou rozhodnuté v návrhu 1.4 (čeká na Vojtu). **D6 je nový** (R12, z brány B3), doplněný do téhož návrhu.
3. **Pro vedoucí (Z2):** ověřit Duo (segmenty) a skládačku v emulátoru, až budou simulátory (úkol „Simulátory pro Továrnu“ je zatím otevřený).
4. **Rezerva 360 × 780:** po opravě (tlačítko Všechny dole) chybí Přehledu na 360 při 100 % 1 px, a tak udělá krok 1 (Dnes do 1 řádku), při 130 % krok 2 (hláška do souhrnu). V B4 změřit na skutečném Androidu (lišta a gesta se liší podle výrobce).

## 14. Opravy po bráně B3 (16. 12. v noci)

| Nález | Záv. | Oprava | Ověřeno |
|---|---|---|---|
| 1 R12 | 3 | Hláška, poznámka a hledání v Nákupech, prázdné a chybové stavy jsou od 600 px jen v levém sloupci `.mrizka`. Dlaždice od 600 px ve dvou rozcestnících po 3, každý ve svém sloupci. Bez změny Smaragdu, s obezličkami (`template`, JS); čisté řešení D6. | 224 měření na 600/700/768/839: 0 prvků přes střed |
| 2 P3 | 2 | `.cislice` nahrazena kartou Celkem (1 řádek + zalomitelný text), Kdo hraje bez `.vpravo` a bez Kč, „Všechny n“ dole s `aria-label`. | 200 % na 390 a 360: bez přetečení |
| 4 P2 | 2 | „Všechny úkoly 12“ ze záhlaví dolů do `.tlacitka`; karta má 2 úkoly. Přepínač 2 px: vzor Smaragdu, důvod v oddílu 2. | 12 px od úkolu |
| 5 O1 | 2 | Pravidlo „Text hlášek“ (oddíl 0), lidský příklad v náčrtu, upozornění ve Stavu Minie jako řádky karty. | text v `domov.html`, `nejhorsi-den.html` |
| 6 K3 | 2 | Prázdné Soutěže: 0 všude (Celkem, Kdo hraje), „Dnes se nehrálo“; částka jen v Celkem. | `prazdny.html#souteze` |
| 7 U1 | 2 | Zelená odpověď jen bez upozornění, jinak `.hlaska.pozor` „1 upozornění · rutiny běží · kontrola 21:28“. | `domov.html#minie`, `hodne-dat.html#minie` |
| 12 O3 | 2 | Majetek a Stav Minie mají stav chyby (ikona `chyba`, Zkusit znovu, čas); `chyba.html` je ukazuje. | `chyba.html#majetek`, `#minie` |
| 8 R7 | 1 | Práh 872 zapsán (oddíl 0). | z měření recenze |
| 9 O1 | 1 | Na Úkolech i Přehledu jen název úkolu bez kódu, adres a `cz.minie.`. | texty v `domov.html#ukoly-vojta` |
| 11 U1 | 1 | Toast říká, na co klepnout; po 1.4 tlačítko Vrátit (D4). | text |
| 13 K3 | 1 | „1 dnes“, „2 po termínu“; nadpisy skupin bez čísla pořadí a poznámky v závorce. Zpět zůstává jen šipka s `aria-label` (vzor `.hlavicka-pod`). | texty |
| 10 U6 | 2 | Otázka 1 pro Vojtu, doporučení celé znění. | — |
| 3 P2 | 2 | Beze změny, čeká na D2 ve Smaragdu 1.4. | — |
