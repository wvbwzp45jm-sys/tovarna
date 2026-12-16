# Detail: Domov (přestavba) · fáze 3, směr A Karty · Smaragd 1.3

Stav: 16. 12. 2026 večer, designér. Podklady: ZADANI.md, OBSAH.md v3, SMER.md (vybrána A, Vojta 20:07), RECENZE-SMER.md, ROZHODNUTI.md (směr A; Anička jen společné věci; Smaragd 1.3 schválen, Úkoly se otevírají na Doma, karta Pro Vojtu zůstává; Couple goals 2022 se nezobrazuje; řádek limitů se bez pole `limity` skryje), README Smaragdu 1.3, ostrý Domov (`~/kod/domov/app`, jen čteno).

**Náčrty:** `navrhy/detail/` (klikací kopie `~/minie/projekty/tovarna/nahledy/domov-detail/`, v Domově `/projekty/tovarna/domov-detail/`).
- `index.html` je rozcestník obrazovek a stavů.
- `domov.html` je běžný den se všemi obrazovkami. Navigace přes hash (`#prehled`, `#ukoly-doma`, `#ukoly-vojta`, `#nakupy`, `#projekty`, `#souteze`, `#majetek`, `#minie`, `#projekt/<složka>`).
- Stavy: `nejhorsi-den.html`, `hodne-dat.html`, `prazdny.html`, `nacitani.html`, `chyba.html`, `offline.html`.
- Parametry adresy: `?pismo=130` zvětší všechny tokeny `--vel-*` ×1,3, `?rozpocet=679` nastaví mez pro ustupování Přehledu, `?rezim=tmavy`.
- Data jsou snímek `/api/prehled` z 16. 12. 21:28 (`navrhy/detail/prehled.json`), nic se nenačítá živě. Stavy jsou upravené kopie snímku. Vyrábí je `generuj-detail.py` (`python3 generuj-detail.py`).
- **Náčrty nemají `<style>`.** Používají jen třídy Smaragdu 1.3. Lepidla z náčrtu A nahradily `.karta > h2 > .tlacitko`, `.na-radek`, `.na-dva-radky`, `a.hlaska`, `.mrizka` (auto-fit), `.dlazdice.male` (3, nebo 6) a ikona `rodokmen`.
  - Inline styl zbyl na dvou místech: výška rámečku projektu (návrh odchylky D1) a šířka pruhu v grafu (data, stejně jako v ostrém Domově).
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
| střední 600–839 (iPad na výšku, rozložená skládačka na výšku) | `.mrizka` přesně 2 sloupce: Dnes \| Pro Vojtu, mezera na středu okna (na 768 přesně v 384 = ohyb). Dlaždice 3 v řadě do 687 px obsahu, 6 v řadě od 688 (na 768 je 6) | 2 sloupce; Úkoly Doma \| Pro Vojtu bez přepínače | vlevo odpověď a výhry / stav, vpravo čísla a podrobnosti |
| široká ≥ 840 (iPad na šířku, Mac, Duo přes oba displeje) | panel 256 vlevo, strop 1 040; 2 karty si dělí šířku napůl (1.3), dlaždice 6 v řadě (na 884 jen 3, obsah 564 px) | 2 sloupce (dvě karty napůl, 1.3) | 2 sloupce |

**Skládačka a Duo:**
- **Složená skládačka (344):** jako telefon. Dlaždice jsou 3 v řadě a končí na 647 px.
- **Rozložená skládačka (střední):** obsah stojí ve 2 sloupcích a mezera mezi nimi padne na ohyb. Přes ohyb nevede žádný text ani ovládání.
- **Duo se dvěma segmenty:** segmentový blok `komponenty.css` posadí panel a první sloupec do levého segmentu. Platí to jen pro obrazovky, kde je `.mrizka` přímým obsahem: Přehled, Úkoly, Nákupy, Majetek, Soutěže a Stav Minie. Hlavička se do levého segmentu zúží sama.
- **Ověření:** jen čtením CSS, emulace segmentů ani Android emulátor tu nejsou (Z2 až po simulátorech).

### Stavy (stejné vzorce všude)
| Stav | Jak vypadá | Náčrt |
|---|---|---|
| **Načítání** | Při prvním spuštění bez uložených dat mají karty nadpis a `.kostra` (Přehled: souhrn kratka, Dnes 2, Pro Vojtu 3) a dlaždice jsou hned celé, bez čísla. **S uloženými daty (`localStorage domov-data`, ostrý Domov už má) se kostra neukazuje:** vykreslí se poslední data a obnoví se na místě, nic neposkočí. | `nacitani.html` |
| **Chyba po kartách** | Když chybí jedna část dat, má jen ta karta `.karta.chyba`. Nadpis zůstane, akce v záhlaví je „Zkusit znovu“ a pod ní 1 věta „Připomínky se nenačetly, ostatní je v pořádku“. Ostatní karty i dlaždice zůstanou. Když chybí data celé obrazovky (Nákupy bez Připomínek, Soutěže bez statistiky), použije se šablona Stav: ikona `chyba`, nadpis, 1 věta, „Zkusit znovu“ a čas posledního načtení. Dlaždice bez dat je bez čísla, nikdy „—“. | `chyba.html` |
| **Offline** | Zůstanou poslední data a jedna neutrální hláška `div.hlaska` s ikonou `offline`: „Offline · data z 21:28 · odškrtávat půjde po připojení“. Na Přehledu nahradí hlášku o problému (pořád jen 1 hláška), počet upozornění zůstane ve Stavu Minie. Odškrtnutí offline neproběhne, checkbox se vrátí a toast řekne „Jsi offline. Odškrtni, až bude spojení.“ | `offline.html` |
| **Prázdný** | Dnes: „Dnes nic. Užij si to.“ (1 řádek `.slabe`). Karta Pro Vojtu bez úkolů zmizí (karta bez obsahu se neukazuje). Prázdné seznamy mají `.prazdne` s nadpisem a 1 klidnou větou bez akce: „Doma je hotovo.“, „Nic nečeká.“, „Nic nechybí.“, Majetek „Zatím nic nesepsaného.“. Soutěže bez výher: „Zatím nic. Losuje se průběžně.“ | `prazdny.html` |
| **Hodně dat** | Skupina s víc než 15 řádky ukáže prvních 10 a zbytek je v `details` „Dalších n“. Při víc než 15 úkolech pro Vojtu je otevřená jen 1. skupina. Od 50 položek mají Nákupy pole hledání. Karta na Přehledu má nejvýš 3 položky + „Všechny n“. Text je zkrácený `.na-radek` nebo `.na-dva-radky` a celé znění je o úroveň dál nebo v `aria-label`. Víc upozornění se ukáže jako „3 věci potřebují pozornost“. | `hodne-dat.html` |
| **Nejhorší den** | 2 dnešní věci, 2 prošlé a dlouhá hláška. Karta Dnes neroste, protože víc dnešních věcí se slije do 1 řádku „Dnes 2 · …“. | `nejhorsi-den.html` |
| **Písmo 130 %** | Přehled ustupuje podle Smaragdu 1.3, měří po vykreslení spodní hranu dlaždic proti mezi. Krok 1: Dnes se slije do 1 řádku „Dnes 1 · po termínu 2“ → Úkoly › Doma. Krok 2: hláška zmizí a souhrn dostane „· 1 upozornění“, jen když se vejde na řádek. Krok 3: rolovat. Kroky se vrací, když je místo (při změně velikosti se měří znovu). | `domov.html?pismo=130&rozpocet=679` |

### Texty a čísla
- Tón podle Smaragdu: nejdřív výsledek, tlačítka jsou slovesa („Zkusit znovu“, „Zavřít“), bez žargonu.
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
| 2 | hláška (jen při problému) | `a.hlaska.pozor` > ikona `pozor` + `span.na-radek` + ikona `dal` | text z dat beze změny: „Záloha na GitHub: domov: chybí klíč pro GitHub.“; při 2 a víc „n věci potřebují pozornost“ | → Stav Minie |
| 3 | karta Dnes | `.karta` > `h2` (ikona `dnes`, „Dnes“, `.stitek` „z Připomínek“) + nejvýš 2 × `a.radek` (`span.na-radek` + ikona `dal`) | „**Dnes 1** · 19:00 Leštidlo a sůl do myčky“ · `a.radek.prosle` „**Po termínu 2** · Koťata granule objednat, Zalít kytky“ | Dnes → Úkoly › Doma › Dnes; Po termínu → Úkoly › Doma › Po termínu (tam jsou právě ty 2) |
| 4 | karta Pro Vojtu | `.karta` > `h2` (ikona `ukol`, „Pro Vojtu“, `.osoba` V, `a.tlacitko` „Všechny 12“) + 3 × `label.ukol` (`input[aria-label=celé znění]` + `span.na-radek` název do první dvojtečky) | Simulátory pro Továrnu · Domácnost → Automatizace · Vysavač Xiaomi do Home Assistantu | checkbox: odškrtne (toast „Odškrtnuto · klepnutím vrátíš“, řádek zůstane přeškrtnutý do dalšího obnovení); „Všechny 12“ → Úkoly · Pro Vojtu |
| 5 | dlaždice | `nav.dlazdice.male` > 6 × `a` (ikona + `b.na-radek` + `span` jen s číslem) | Knihy (`dokument`), Soutěže (`soutez`, „2 950 Kč“, `aria-label` „Soutěže, získáno 2 950 Kč“), LEGO (`cena`), Rodokmeny (`rodokmen`), Budovy (`domacnost`), Všechny (`dal`, `aria-label` „Všechny projekty“) | projekt v rámečku / Soutěže / Projekty |

- **Nepatří sem:** karta Čísla, spotřeba, Nákupy, surový Markdown, druhá hláška, plné tlačítko, nadpis nad dlaždicemi.
- **Pořadí Dnes:** kalendářní položka shodná s připomínkou se ukáže jednou, s časem z kalendáře.
- **Po termínu** počítá jen Domácí práce + Opravit. Prošlá položka z Nákupů je jen v Nákupech.
- **Kompaktní:** v pořadí 1–5. **Střední, široká:** Dnes | Pro Vojtu vedle sebe, dlaždice pod nimi přes celou šířku (3, nebo 6 v řadě).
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
| 3b | Pro Vojtu | skupiny ze souboru `h3.oddil` + `.karta` s `label.ukol` > `input` + `span.na-dva-radky` (zaškrtávátko u 1. řádku, 1.3) | U Macu – základ domácnosti (5) · Z mobilu (4) · Až bude čas (3, sbalené) · Hotovo (19, sbalené) |

- **Klepnutí:** checkbox odškrtne (POST /api/ukol beze změny). Řádek Doma nic nedělá: nemá šipku ani checkbox, takže nevypadá jako úkol (K2).
- **Kompaktní:** přepínač a jeden panel. **Střední, široká:** Doma | Pro Vojtu vedle sebe, bez přepínače, mezera přes ohyb.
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
  3. `label.pole` „Hledat v nákupech“ (`input type=search`, od 50 položek); hledání filtruje řádky, otevře sbalené a při 0 výsledcích ukáže `.prazdne` „Nic takového v seznamu není.“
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
  2. odpověď `div.hlaska` (ikona `soutez`) z řádku SOUHRN: „Dnes přihlášeno 14 (Vojta 9, Anička 5) · k odkliknutí 6 v Chromu · e-mailem 4 · dnes nové výhry 0“
  3. `.karta` Výhry 3. Nejdřív výhra s dnešní akcí, pak ostatní s akcí, nakonec uplatněné. Řádek: název (tučně, když výhra čeká na akci) + `.slabe` stav + vpravo Kč, např. „**2 vstupenky na Vánoční koncert FOK** · vyzvednout dnes na pokladně · 2 400 Kč“. Při víc než 3 výhrách je v záhlaví „Všechny n“ → `.list` zespodu (3. úroveň se nepřidává).
  4. `.cislice`: 179 hráno · 116 čeká na los · 4,8 % úspěšnost · 2 950 získáno, Kč (jednotka v popisku, ať se šestimístná částka vejde)
  5. `.karta` Brzy výsledky 3 + „Všechny 5“ (list zespodu)
  6. `.karta` Kdo hraje: `.osoba` V „hráno 179 · výhry 3 · 2 950 Kč“, A „hráno 101 · výhry 0“
  7. sbalené `details`: Po týdnech (`.pruh`, 8 týdnů), „Celý dnešní přehled od Minie“ (`.md`, bez emoji)
  8. `p.slabe` „Data z 16. 12. 6:15“
- **Šířky:** kompaktní v pořadí 1–8. Od 600 `.mrizka`: vlevo odpověď a výhry, vpravo 4–8.
- **Stavy:**
  - Chyba: šablona Stav „Soutěže se nenačetly“ + „Statistiku přepisuji každé ráno v 6:15…“ + Zkusit znovu. Dlaždice Soutěže pak nemá číslo.
  - Prázdno: „Zatím nic. Losuje se průběžně.“, brzy výsledky se neukážou.
  - Hodně dat (12 výher, 30 výsledků): 3 + Všechny, list zespodu.

## 6. Majetek · šablona `seznam` · úroveň 2

- **Hlavní úkol:** zjistit, co doma máme a co ověřit. **Hlavní akce:** žádná.
- **Bloky:**
  1. `.hlavicka-pod` „Majetek“
  2. `p.slabe` „43 věcí · 6 k ověření · stav z 13. 12.“
  3. `.mrizka`: K ověření (6, otevřená, řádek „Momidži · Deskovky · obývák…“); Návrhy prodeje (jen když jsou); druhy sbalené v `details`: Deskovky 20, Knihy 10, LEGO 10, Rostliny 2, Ostatní 1. Prázdná Elektronika se neukáže.
- **Šířky:** od 600 ve 2 sloupcích.
- **Stavy:** prázdný „Zatím nic nesepsaného. Majetek sepisuje Minie z fotek…“. Hodně dat: K ověření 10 + Dalších n.

## 7. Stav Minie · šablona `detail` · úroveň 2

- **Hlavní úkol:** ověřit, že Minie a rutiny běží. **Hlavní akce:** žádná.
- **Bloky:**
  1. `.hlavicka-pod` „Stav Minie“
  2. odpověď: `div.hlaska.ok` (ikona `hotovo`) „Rutiny běží · kontrola 21:28“, nebo `.hlaska.pozor` „n rutin potřebuje pozornost · kontrola …“
  3. upozornění: `div.hlaska.pozor` pro každé, text z dat
  4. **Limity Claude** (`.karta`, 2 řádky „5 h · zbývá 22 % (do 23:00)“, „Týden · zbývá 89 %“). **Jen když API pošle pole `limity`.** Bez něj se nevykreslí nic, ani nadpis. Dnes pole není, v `domov.html` proto chybí, ukázka je v `hodne-dat.html#minie`.
  5. sbalené: Úlohy Minie (10), Rutiny Macu (12), Trezor (1 řádek), „Odkud a kdy jsou data“ (Připomínky 7:00, Soutěže 6:15, Úlohy 18:59, Majetek 13. 12., Domov 21:28). Řádek má název, `.slabe` kdy a `.stitek` stav (`.ok` „běží“, `.pozor`, `.chyba`, neutrální „čeká na 1. běh“).
- **Šířky:** od 600 vlevo odpověď, upozornění a limity, vpravo sbalené.
- **Vstupy:** hláška na Přehledu a Projekty › Minie.

## 8. Projekt (Knihy, LEGO, Rodokmeny, Budovy, Náhledy) · šablona `projekt` · úroveň 2

- **Bloky:** `.hlavicka-pod` (Zpět + název projektu) a pod ní `iframe` na celou zbylou výšku. Výška zatím inline, viz návrh odchylky D1.
- Lišta svítí na Projektech. Zpět vede na Přehled nebo Projekty podle toho, odkud člověk přišel.
- Obsah projektu je mimo zakázku.

---

## 9. Měření (designér, 16. 12. ~21:45)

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

**Nepokryto:** Duo (segmenty) a skládačka v emulátoru (Z2), skutečná safe area v PWA (Z3), T1/T2 (statický náčrt), Úkoly · Pro Vojtu s celým zněním (otázka 1).

---

## 10. Datový kontrakt `/api/prehled`

Nic se neodebírá ani nemění. Appka čte jen tato pole:

| Pole | Kde | Když chybí nebo je špatně |
|---|---|---|
| `ted`, `pocasi` | souhrn | souhrn jen s datem |
| `pripominky[]` (Domácí práce, Opravit, Nákupy), `kalendar[]`, `export_cas` | Dnes, Úkoly › Doma, Nákupy | karta Dnes a panel Doma `.chyba`, Nákupy šablona Stav |
| `ukoly_vojta[]` (+ POST /api/ukol beze změny) | Pro Vojtu, Úkoly | karta Pro Vojtu `.chyba` |
| `upozorneni[]`, `ulohy` (`claude`, `launchd`, `trezor`, `ted`; **`problemy` je dnes číslo, ne seznam**: problémy se počítají ze `stav` úloh `pozor`/`chyba`) | hláška, Stav Minie | bez hlášky, Stav Minie bez sbalených skupin |
| `souteze` (1. řádek SOUHRN + Markdown), `souteze_stat` (`celkem`, `vyhry`, `brzy_vysledky`, `osoby`, `po_tydnech`, `cas`) | Soutěže, dlaždice | Soutěže šablona Stav, dlaždice bez čísla |
| `knihy.penize.vydelano`, `knihy.nalezeno`, `lego.stats.deals`, `projekty[]` | dlaždice, Projekty | bez čísla / bez popisu |
| `majetek` | Majetek, Projekty | prázdný stav |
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
| toast „Odškrtnuto.“ s tlačítkem Vrátit (`.toast button` v app.css) | náčrt: řádek zůstane přeškrtnutý do obnovení a druhé klepnutí vrátí. Zachovat Vrátit = D4. |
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
| **D5** (k úvaze) | Částky od 100 000 Kč na `.dlazdice.male` při 130 % písma zalomí číslo na 2 řádky (1. řada dlaždic 128 px), Přehled musí ustoupit o krok víc. Dnes reálně není (2 950 Kč). | Pravidlo „dlaždice se nezmenšují“ a formát čísel Smaragdu. | formát „129 tis. Kč“ od 100 000 na dlaždicích, nebo přijmout krok 2 |

**Drobnosti, které nejsou odchylky:**
- Název dlaždice je `b.na-radek`, takže má tučnost 700 místo 600, jak bylo v náhledu 1.3. Rozdíl je malý, lepidlo jsem nedávala.
- `.kostra` je 34 px na řádek proti 44 px `.ukol`. Při prvním spuštění bez uložených dat proto dlaždice po načtení posunou o ~150 px (499 → 653). S uloženými daty se kostra neukazuje, takže to nevadí. Kdyby to vadilo, správce může přidat `.kostra.radek` (44 px).

## 13. Otevřené otázky

1. **Celé znění úkolů Vojty (pro Vojtu).** Úkoly mají až 288 znaků a často obsahují příkazy. Na Úkolech jsou podle 1.3 zkrácené na 2 řádky a celé znění je jen v `aria-label`/`title`. Ve Víc bylo dosud celé.
   - a) Na Úkolech celé znění. Odhad Pro Vojtu ~1,8 obr. na 390, neměřeno. *(doporučuji: úkoly jsou návody)*
   - b) 2 řádky, celé znění v listu zespodu po klepnutí na text (checkbox zvlášť, mění chování `.ukol`).
   - c) 2 řádky jako teď.
2. **Správce DS:** D1–D3 (opravy a chybějící třída, bez nového vzhledu), D4 a D5 k rozhodnutí.
3. **Pro vedoucí (Z2):** ověřit Duo (segmenty) a skládačku v emulátoru, až budou simulátory (úkol „Simulátory pro Továrnu“ je zatím otevřený).
4. **Rezerva 360 × 780 při 130 %:** jen 5 px po kroku 1. V B4 změřit na skutečném Androidu (lišta a gesta se liší podle výrobce).
