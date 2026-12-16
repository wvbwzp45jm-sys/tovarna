# Featury pro Domov: návrh 5 nových věcí

Stav: 16. 12. 2026 večer, produkťák. Je to jen návrh ke schválení, nic se nestaví. Navazuje na schválený směr A (SMER.md), Smaragd 1.3 a OBSAH.md v3.

**Výchozí bod:** Domov po přestavbě A, tedy Přehled · Úkoly · Nákupy · Projekty, Soutěže a Stav Minie na úrovni 2. Každá featura se staví až po B4 přestavby a každá je samostatná zakázka velikosti S nebo M (CLAUDE.md továrny, Velikost zakázky).

**Podle čeho jsem vybírala:**
- Vojta: denní úkoly z OBSAH oddíl 2, „nechci překlikávat“ (VKUS 13. 12.).
- Anička Domov zatím nepoužívá a stačí jí společné věci (ROZHODNUTI 16. 12. 20:08). Featura, která jí dá důvod appku otevřít, proto má váhu.
- Data, která už existují nebo jdou získat bez nového účtu.

**Hranice, které drží všech 5:**
- Žádné platby, objednávky ani změny účtů.
- Žádný trezor.
- Nic soukromého na společné obrazovce. Pracuje se jen se sdílenými seznamy a se sdíleným kalendářem STALKING 1.0.
- Rutiny jdou jen přes schvalovač. Vzhled jen ze Smaragdu 1.3.

**Rozpočet Přehledu:** 679 px obsahu na 390 × 844 a 664 px spodní hrana dlaždic na 360 × 780. Směr A má dnes změřeno 662 / 662 (SMER.md, Měření; smaragd-1.3.md O8). **Žádná z 5 featur nepřidává na Přehled blok ani řádek.** Mění jen obsah existujících řádků, které jsou zkrácené na 1 řádek (`.na-radek`). Rozpočet proto drží beze změny.

| # | Featura | Užitek jednou větou | Pro koho | Vel. | Závislosti |
|---|---|---|---|---|---|
| 1 | **Odškrtnout domácí práci** (a čerstvé Připomínky po 15 min) | Hotovou domácí práci odškrtneš 1 klepnutím v Domově a Domov přestane celý den ukazovat jako prošlé to, co je dávno hotové. | oba (Anička hlavně) | M | nová rutina `cz.minie.pripominky` (schvalovač, pravidlo 11), povolení Automatizace na Macu, přestavba A (Úkoly › Doma) |
| 2 | **Přidat na nákup** | „Došlo mléko“ napíšeš do Nákupů v Domově a do 2 minut je to ve sdíleném seznamu Nákupy v Připomínkách. | oba (Anička hlavně) | S | featura 1 (stejná rutina a fronta) |
| 3 | **Soutěže: co je na tobě** | Na obrazovce Soutěže je seznam věcí k odkliknutí pro Vojtu a pro Aničku. E-mailovou soutěž Anička odešle dvěma klepnutími a „Odesláno“ se samo zapíše do trackeru. | oba (přivede Aničku) | M | relace Soutěže (nový výstup a čtení hlášení), přestavba A (obrazovka Soutěže) |
| 4 | **Kalendář na týden** | Dnes v Domově ukáže skutečné akce ze společného kalendáře (dnes je tam jen připomínka) a Úkoly › Doma ukážou celý týden. | oba | S | ranní souhrn (plánovaná úloha zapíše soubor), konektor Google Kalendáře |
| 5 | **Výhry k uplatnění** | Výhry a vouchery s termínem („vyzvednout dnes“, „uplatnit do 30. 4.“) jsou nahoře v Soutěžích a v den termínu i v Dnes, takže výhra nepropadne. | oba | S | relace Soutěže (pevný tvar termínu), featura 4 (cesta do Dnes) |

---

## 1. Odškrtnout domácí práci (a čerstvé Připomínky po 15 min)

### 1.1 Problém a důkaz
- Inventura řádek 5, „Odškrtnout připomínku“: kdo oba, denně, důležitost 3, dnes 0 míst, mimo rozsah přestavby (OBSAH.md, oddíl 1). Je to jediný úkol s důležitostí 3, který Domov vůbec neumí.
- Zadání B0 ho vyřadilo jen z přestavby: „zápis zpět může být samostatná zakázka“ (ZADANI.md, Mimo rozsah). Tohle je ta zakázka.
- Data jsou staletá: Připomínky se exportují 1× denně v 7:00 (`launchd/cz.minie.podklady.plist`, `skripty/export-domaci.sh`), „odškrtnutí na telefonu se v appce projeví až další den“ (ZADANI.md, Co nevíme). Číslo „Po termínu 2“ na Přehledu tedy lže každý den od chvíle, kdy někdo věc udělá.
- „Objednat granule koťatům“ je v ranním souhrnu jako ⏰ prošlé 4 dny po sobě (data/zapisky/2026-12-13 až 16). Kdo ji udělal, nikde nevidí, a kdo ji neudělal, nemá jak ji odškrtnout jinde než v Připomínkách.
- ZADANI cíl: „Odškrtnout 1 klepnutím všude, kde je úkol vidět.“ Dnes to pro Domácí práce řeší jen tím, že nevypadají jako úkol.

### 1.2 Uživatelský příběh a místo v mapě
- *Jako Anička (nebo Vojta) chci po vyčištění záchodu odškrtnout „Vyčistit modrý záchod“ tam, kde ho vidím, aby ho druhý už neviděl jako nesplněný.*
- Hlavní úkol: „Odškrtnout hotovou věc“ (ZADANI úkol 2, Anička úkol 1–2).
- **Úkoly › Doma** (úroveň 1, šablona Seznam): řádky skupin Po termínu, Dnes, Tento týden a Opravit se změní z `.radek` jen ke čtení na `.ukol` se zaškrtávátkem. Skupina Později zůstává sbalená. Pořadí skupin se nemění.
- **Nákupy**: řádky seznamu Nákupy taky jako `.ukol` (koupeno = odškrtnuto).
- **Přehled:** beze změny tvaru. Karta Dnes má dál 2 řádky `a.radek`, které vedou na Úkoly › Doma (S2, C1 ze SMER). Mění se jen čerstvost čísel: „Po termínu n“ a „Dnes n“ jsou nejvýš 15 min stará, po odškrtnutí v Domově hned. Rozpočet 679 / 664 drží.
- Odškrtnutí: 1 klepnutí na Úkolech, 2 z Přehledu (řádek Dnes, pak zaškrtávátko). Splňuje cíl ≤ 2.

### 1.3 Rozhraní (Smaragd 1.3)
- Řádek: `.ukol` s `.na-dva-radky` (zaškrtávátko u 1. řádku, 1.3), vpravo termín v `.vpravo` („15. 12.“).
- Prošlá položka dostane za textem `.stitek.pozor` **„po termínu“**. `.prosle` má Smaragd jen u `.radek`, takže se na `.ukol` nepřenáší a nová třída nevzniká.
- Podúkol se ukazuje jako „Koťata › Vyčistit modrý záchod“ a celý text je v `aria-label`. Emoji z dat se nezobrazují (OBSAH oddíl 5).
- Záhlaví skupin `.oddil`. Pod nadpisem obrazovky popisek místo „jen ke čtení · odškrtni v Připomínkách · stav z 7:00“:
  - normálně: **„Ze sdílených Připomínek · stav z 10:45“**
  - když fronta čeká: **„Ze sdílených Připomínek · 1 změna se zapisuje“**
- Po odškrtnutí: řádek se hned přeškrtne a zmizí ze skupiny, `.toast` **„Odškrtnuto · zapíšu do Připomínek.“** s akcí **„Vrátit“** (stejně jako dnešní `/api/ukol`, app.js 161).
- Položka čekající na zápis má za textem `.stitek` s `.tecka` **„zapisuji“**. Po zápisu štítek zmizí.
- **Stavy:**
  - *Chyba zápisu* (rutina nenašla položku nebo AppleScript selhal): řádek se vrátí a ukáže se `.hlaska.pozor` v seznamu **„Zalít kytky se nepodařilo odškrtnout v Připomínkách. Zkusím to znovu za 15 minut, nebo to odškrtni v Připomínkách.“**
  - *Offline:* zaškrtávátko je `disabled` a `.toast` **„Jsi offline. Odškrtnout jde, až bude Domov spojený s Macem.“** Do fronty v telefonu se nic neukládá, aby se nezapsalo pozdě a dvakrát.
  - *Prázdná skupina:* skupina se neukazuje. Celé Doma prázdné: `.prazdne` **„Doma nic nečeká. Užij si to.“**
  - *Export starší než 1 h* (rutina neběží): popisek zežloutne na `.stitek.pozor` **„stav z 7:00 · Připomínky se neobnovují“**. Zápis se dál přijímá do fronty.

### 1.4 Data a backend
- **Zdroj:** databáze Připomínek přes `skripty/pripominky.py`, beze změny výstupu `stav/pripominky.txt` (čte ho i souhrn).
- **Nový výstup vedle:** `stav/pripominky.json` z téhož skriptu (přepínač `--json`) s identifikátorem položky (`ZCKIDENTIFIER`), seznamem, názvem, termínem a rodičem. Formát .txt se nemění.
- **server.py, jen přidání:**
  - `POVOLENE_SEZNAMY = {"Domácí práce", "Opravit", "Nákupy"}`. Couple goals a FlashSport zapsat nejde (FlashSport je i dál skrytý přes `SKRYTE_SEZNAMY`).
  - `POST /api/pripominka` `{op: "hotovo"|"vratit", seznam, id, text}`:
    - kontrola stejného původu a JSON jako u `/api/ukol`, `seznam` musí být z `POVOLENE_SEZNAMY`, `id` z posledního `pripominky.json`, `text` nejvýš 200 znaků bez nového řádku;
    - zapíše řádek do `~/minie/data/pripominky-fronta.jsonl` pod zámkem (`fcntl` jako knihy) a vrátí `{"ok": true}`.
  - `/api/prehled` přidá pole (nic se neodebírá):
    - `pripominky_cas`: čas změny `stav/pripominky.txt`;
    - `pripominky_fronta`: čekající a chybné operace `[{op, seznam, id, text, cas, stav: "ceka"|"chyba"}]` ze `data/pripominky-fronta.jsonl` a `stav/pripominky-zapis.json`;
    - `pripominky[].polozky[].id`, když je k dispozici `pripominky.json`.
  - Appka podle `pripominky_fronta` schová odškrtnuté položky hned, ještě před novým exportem.
- **Rutina:** `launchd/cz.minie.pripominky.plist`:
  - `WatchPaths` na `data/pripominky-fronta.jsonl` (zápis do 1 min) + `StartInterval` 900 (čerstvý export po 15 min), `RunAtLoad`.
  - Spouští `skripty/pripominky-zapis.command` v Terminálu, stejně jako podklady, protože k databázi Připomínek a k Automatizaci je potřeba Plný přístup k disku Terminálu.
  - Skript `skripty/pripominky_zapis.py`:
    1. přečte frontu;
    2. přes `osascript` v Připomínkách najde položku podle id (fallback: název + seznam + termín, jen když je shoda právě 1) a nastaví `completed`;
    3. výsledek zapíše do `stav/pripominky-zapis.json`, zpracované řádky odebere z fronty;
    4. spustí `pripominky.py` (txt + json).

  Kalendář ani počasí se nespouští.
- **Žádost pro schvalovač** `schvalovani/pripominky.txt`:
  ```
  popis: Domov: odškrtnutí a přidání do sdílených Připomínek (Domácí práce, Opravit, Nákupy) z fronty data/pripominky-fronta.jsonl a čerstvý export Připomínek každých 15 min. Jen tyto 3 seznamy, nic nemaže.
  plist: launchd/cz.minie.pripominky.plist
  soubory: skripty/pripominky-zapis.command skripty/pripominky_zapis.py skripty/pripominky.py
  ```
- **Co se kam zapisuje:**
  - server: jen `data/pripominky-fronta.jsonl`;
  - rutina: Připomínky (stav hotovo), `stav/pripominky-zapis.json`, `stav/pripominky.txt` a `stav/pripominky.json`, log do `logy/pripominky.log`.

### 1.5 Akceptační kritéria a test
1. Na 390 × 844 klepnu v Úkoly › Doma na zaškrtávátko u testovací položky „Test Domova“ (seznam Domácí práce, termín včera). Do 1 s je vidět toast „Odškrtnuto · zapíšu do Připomínek.“ a položka zmizí. Přehled hned ukáže „Po termínu“ o 1 menší.
2. Do 2 min je položka hotová v Připomínkách na Macu i na iPhonu, `stav/pripominky.txt` ji neobsahuje a štítek „zapisuji“ zmizel.
3. **Opakovaná připomínka** (testovací „Test Domova opakovaná“, každý den) po odškrtnutí z Domova vytvoří v Připomínkách další výskyt stejně jako odškrtnutí na iPhonu. Když ne, featura se nespouští (viz rizika).
4. Položku odškrtnutou na iPhonu přestane Domov ukazovat do 16 min bez zásahu.
5. `curl` POST na seznam „Couple goals 2022“ nebo „FlashSport“ vrátí 400 a nic se nezapíše. „Vrátit“ do 5 s položku v Připomínkách vrátí jako nesplněnou.
6. `/api/prehled` před a po se liší jen přidanými poli (diff klíčů). Automatické kontroly (`kontroly/`) jsou zelené ve světlém i tmavém režimu.

Test: Z1 ručně v prohlížeči na 390 a 768 (PB2), pak Z3 na Vojtově iPhonu přes Tailscale. Testovací položky se po testu smažou ručně v Připomínkách.

### 1.6 Odhad, rizika, co obětuje
- **M:** server ~60 řádků, `pripominky.py --json`, nový skript a rutina, appka (řádky + overlay fronty).
- **Rizika:**
  - (a) AppleScript u opakovaných připomínek nemusí založit další výskyt, Domácí práce jsou z velké části opakované (filtry, myčka, kávovar). Proto kritérium 3 a záloha: odškrtnutí přes zkratku Zkratek „Odškrtnout připomínku“ (Zkratky už na Macu běží kvůli počasí).
  - (b) AppleScript nad Připomínkami byl pomalý (export-domaci.sh, „spojení padalo -609“). Zápis ale hledá 1 položku v 1 seznamu, s limitem 90 s.
  - (c) Shoda podle názvu u položek se stejným názvem se nezapíše a vrátí chybu, nikdy neodškrtne náhodnou.
  - (d) Rutina potřebuje 1× povolit Automatizaci Terminál → Připomínky u Macu (Vojta).
  - **Kritik:** text a id předávat do `osascript` jen jako argumenty (`on run argv`), nikdy je nevkládat do zdrojového textu skriptu. Text přichází z formuláře v Domově (u featury 2 volný text) a vložený do AppleScriptu by se dal spustit jako kód.
  - **Kritik:** před stavbou ručně ověřit, že AppleScript `id` připomínky je `x-apple-reminder://` + `ZCKIDENTIFIER` z databáze. Bez toho zůstává jen záloha podle názvu, a ta u opakovaných domácích prací se stejným názvem selže. Změna `pripominky.py` se po schválení přepíše i do kopie, kterou používá `cz.minie.podklady`, takže test musí ověřit i nezměněný `stav/pripominky.txt` pro souhrn. `.command` v Terminálu každých 15 min (96× denně) musí po sobě zavřít okno.
- **Obětuje:**
  - Pravidlo z přestavby „řádky z Připomínek jen ke čtení“ (ZADANI, B0). Je to vědomá změna, kterou Vojta schvaluje touhle featurou.
  - Datový kontrakt „zapisuje jen ukoly-vojta.md a knihy.json“ rozšíří o 1 soubor fronty.
- **Závislosti:**
  - pravidlo 11 (rutiny po jedné, týden): na řadě je `cz.minie.limity` od 17. 12., takže `cz.minie.pripominky` nejdřív 24. 12., pokud Vojta neudělá výjimku;
  - přestavba A postavená (B4).

---

## 2. Přidat na nákup

### 2.1 Problém a důkaz
- Nákupy jsou hlavní úkol obou, 1–2× týdně (ZADANI úkol 5, OBSAH Anička 3). Domov je umí jen číst.
- ARCHITEKTURA.md, Zásobník nápadů, „Jídlo · Došlo… ve skupině: Položka rovnou do seznamu Nákupy“, označeno **hned**. Dodnes nikde neexistuje (grep skripty/, prompty/).
- Přidat dnes jde jen v Připomínkách, nebo zprávou Minie, a ta to pak musí zapsat přes computer use (data/plan-uloh.md: „Připomínky přes computer use“, osascript ze sandboxu nejde).
- Nákupní seznam po rozdělení (OBSAH oddíl 6, otázka 2) bude čistý, takže přidávání z Domova má smysl.

### 2.2 Uživatelský příběh a místo v mapě
- *Jako Anička chci v kuchyni napsat „sezamový olej“ a mít jistotu, že je to v Nákupech, které uvidí Vojta i Minie při přípravě košíku.*
- **Nákupy** (úroveň 1, šablona Seznam, bod 3 „pole Přidat…“): pole nahoře nad skupinami, pod hlavičkou. Na Přehledu nic, rozpočet drží.
- 1 klepnutí na lištu, pak psaní a Enter. Cíl ≤ 2 klepnutí splněn.

### 2.3 Rozhraní (Smaragd 1.3)
- `.pole` s popiskem nad polem **„Přidat na nákup“** a placeholderem **„Co došlo? Třeba mléko“**. Odeslání klávesou Enter nebo `.tlacitko.ikonove` s ikonou `plus` a `aria-label` **„Přidat“**. Plné zelené tlačítko se nepoužívá (Nákupy mají bez něj 0 hlavních akcí navíc).
- Po přidání se pole vyprázdní a položka se ukáže nahoře ve skupině **„Právě přidané“** jako `.ukol` se `.stitek` **„zapisuji“**. `.toast` **„Přidáno do Nákupů · zapíšu do Připomínek.“** s akcí **„Vrátit“**.
- Duplicita (stejný text v Nákupech bez ohledu na velikost písmen a emoji): nic se nepřidá, `.toast` **„Mléko už v Nákupech je.“**
- **Stavy:**
  - *Prázdný text:* tlačítko je `disabled`, žádná chyba.
  - *Offline:* pole je `disabled` s popiskem **„Přidat jde, až bude Domov spojený s Macem.“**
  - *Chyba zápisu:* `.hlaska.pozor` **„Mléko se nepodařilo zapsat do Připomínek. Zkusím to znovu za 15 minut.“**
- Pole se nikdy nepřidá do seznamu Úkoly › Doma (přidávání úkolů je jiná věc a mimo tento návrh).

### 2.4 Data a backend
- `POST /api/pripominka` `{op: "pridat", seznam: "Nákupy", text}`, stejná fronta a stejná rutina jako featura 1. Rutina `make new reminder in list "Nákupy" with properties {name: text}`, bez termínu.
- server.py: `op` „pridat“ dovolí jen seznam „Nákupy“; text 1–80 znaků, oříznout mezery, bez nového řádku. Duplicitu ověří proti poslednímu exportu a frontě.
- `/api/prehled`: nic nového navíc proti featuře 1 (`pripominky_fronta` nese i „pridat“).
- Rutina a žádost: ta z featury 1 (soubor je jeden, popis to už zahrnuje).
- **Zápis:** `data/pripominky-fronta.jsonl`, Připomínky › Nákupy.

### 2.5 Akceptační kritéria a test
1. Na 390 × 844 v Nákupech napíšu „Test Domova mléko“ a stisknu Enter. Položka je do 1 s ve skupině „Právě přidané“ se štítkem „zapisuji“.
2. Do 2 min je v Připomínkách › Nákupy na Macu i iPhonu a štítek zmizel. Po dalším exportu je v běžném seznamu, ne ve „Právě přidané“.
3. Opakované přidání téhož textu (i „test domova MLÉKO“) nic nepřidá a ukáže toast o duplicitě.
4. `curl` s `seznam: "Domácí práce"` a op „pridat“, nebo s textem 81 znaků, vrátí 400.
5. Přidání a „Vrátit“ do 5 s nezanechá v Připomínkách nic.

Test: Z1 a Z3 jako u featury 1. Testovací položky se pak smažou.

### 2.6 Odhad, rizika, co obětuje
- **S**, když je postavená featura 1 (pole, 1 větev v serveru, 1 větev v rutině).
- **Rizika:**
  - Minie při přípravě košíku Rohlíku bere Nákupy jako vstup, takže by do košíku mohla navrhnout i nesmysl. Košík ale stejně schvalují oba („ok 1“, CLAUDE.md bod 2).
  - Psaní na sdíleném tabletu bez identity: nevíme, kdo položku přidal. Přijatelné, Připomínky to taky neukazují.
- **Obětuje:** nic z přestavby. Šablona Seznam pole „Přidat…“ počítá.
- **Závislosti:** featura 1 (rutina, fronta, Automatizace). Rozdělení nákupního seznamu (OBSAH otázka 2) je vhodné předem, ale není podmínkou.

---

## 3. Soutěže: co je na tobě

### 3.1 Problém a důkaz
- Úkoly ze soutěží jsou jen v Markdownu a v ranní zprávě:
  - `stav/souteze-dnes.md` 16. 12.: „V Chromu čeká 6 vyplněných karet“, „Aničko: 4 soutěže e-mailem ze tvého Gmailu“, ke každé adresa, předmět, odpověď a termín (do půlnoci, do 28. 12. 12:00, do 31. 1.).
  - V Domově je to dnes surový Markdown a přestavba ho sbalí (OBSAH #15, „zbytek Markdownu sbalený“).
- Zpětná vazba „odesláno“ chodí jen přes iMessage a ztrácí se:
  - 14. 12.: „Aniččiny 3 karty zmizely z Chromu, nachystány znovu“;
  - „Vojta: Aniččin Oetker, Na prkénko, Carla, Lenovo a JYSK vést jako odeslané“;
  - „Oetker a kalendáře z telefonu neověřeny“.

  Zdroj: data/zapisky/2026-12-14.md.
- Anička Domov nepoužívá (ROZHODNUTI 16. 12. 20:08), ale každý den pro ni vzniká konkrétní práce. Soutěže hraje 101× (`souteze_stat.osoby.anicka.hrano`).
- Termíny propadají: „do půlnoci“ u adventních okének a Na prkénko (souteze-dnes.md 16. 12.), „Adventy dnes neběžely, do půlnoci“ (souhrn 15. 12.).

### 3.2 Uživatelský příběh a místo v mapě
- *Jako Anička chci v Domově vidět své 4 e-mailové soutěže, jednu klepnutím otevřít jako hotový e-mail, odeslat ji a označit „Odesláno“, aby ji Minie zapsala do trackeru.*
- *Jako Vojta chci večer vidět, co v Chromu na Macu ještě čeká a do kdy, a po odkliknutí to označit.*
- **Soutěže** (úroveň 2, šablona Detail): mezi odpověď („dnes přihlášeno 14 · 6 k odkliknutí · 0 nových výher“) a výhry se vloží blok **„Na vás“** jako hlavní akce obrazovky (Detail, bod 3).
- Pořadí obrazovky: hlavička-pod → odpověď → **Na vás** → K uplatnění (featura 5) → výhry → brzy výsledky → kdo hraje → čísla celkem → sbalené.
- Přehled se nemění: dlaždice Soutěže zůstává s „2 950 Kč“, druhé číslo na ni nepatří (Smaragd 1.3, jeden druh čísla). Cesta je 1 klepnutí na dlaždici. Rozpočet drží.

### 3.3 Rozhraní (Smaragd 1.3)
- Blok **„Na vás“** jsou dvě karty `.karta`. Na střední a široké stojí vedle sebe (`.mrizka`, Detail „vlevo odpověď a akce“).
  - `h2` **„Aničko“** s `.osoba` A, akce v záhlaví žádná;
  - `h2` **„Vojto“** s `.osoba` V.
  - Položka pro oba (V+A) je v obou kartách.
- Řádek: `a.radek` se šipkou `dal`, text `.na-dva-radky`: **„Kultura21 Inkoust · e-mailem“**, vpravo `.vpravo` termín **„do 28. 12.“**, u termínu dnes `.stitek.pozor` **„do půlnoci“**. V jedné kartě je jen tenhle typ řádku.
- Klepnutí otevře **list zespodu** (`.list-pozadi` + `.list`):
  - nadpis = název soutěže, 1 věta co udělat (z dat);
  - u e-mailu: **Komu**, **Předmět**, **Odpověď** v `.radek`;
  - hlavní akce `.tlacitko.hlavni` **„Napsat e-mail“** (odkaz `mailto:` s adresou, předmětem a odpovědí v těle);
  - u Chromu bez hlavní akce věta **„Karta čeká v Chromu na Macu, odklikni ji u Macu nebo přes Sdílení obrazovky.“**;
  - u odkazu pro telefon `.tlacitko` **„Otevřít soutěž“** (odkaz z dat, nové okno prohlížeče);
  - pod tím `.ukol` **„Odesláno“** a jemné `.tlacitko.jemne` **„Vynechat“**;
  - u e-mailu drobný popisek **„Zkontroluj, že odesíláš ze soutěžního Gmailu.“**
- Po „Odesláno“ se list zavře, řádek zmizí a ukáže se `.toast` **„Zapsáno · Minie to ráno převezme do trackeru.“** s akcí **„Vrátit“**.
- **Stavy:**
  - *Prázdná karta* se neukazuje (Smaragd: karta bez obsahu se neukazuje).
  - *Obě prázdné:* `.prazdne` uvnitř bloku **„Na vás dnes nic nečeká.“**
  - *Data starší než dnešní ráno* (`souteze_ukony.cas` < dnes 5:00): `.stitek.pozor` u nadpisu bloku **„ze včerejška“**.
  - *Offline:* „Odesláno“ je `disabled`, `mailto:` funguje (nepotřebuje Mac).
  - *Chyba POST:* toast **„Nepodařilo se uložit, zkus to znovu.“** (stejně jako u úkolů).

### 3.4 Data a backend
- **Zdroj:** relace Soutěže zapíše na konci běhu vedle `stav/souteze-dnes.md` i `stav/souteze-ukony.json`:
  ```json
  {"cas": "2026-12-16T06:15", "ukony": [
    {"id": "S-261216-03", "kdo": "A", "typ": "email", "nazev": "Kultura21 Inkoust",
     "co": "Pošli odpověď e-mailem.", "komu": "souteze@kultura21.cz", "predmet": "Soutěž Inkoust",
     "odpoved": "Ondřej Soukup", "do": "2026-12-28T12:00"},
    {"id": "S-261216-07", "kdo": "V+A", "typ": "chrome", "nazev": "Dr. Oetker okénko 16",
     "co": "Opiš kód z obrázku a klikni Poslat.", "do": "2026-12-16T23:59"},
    {"id": "S-261216-09", "kdo": "V+A", "typ": "odkaz", "nazev": "Na prkénko okénko 16",
     "co": "Zaškrtni souhlas a odešli.", "odkaz": "https://…", "do": "2026-12-16T23:59"}]}
  ```
  Změna promptu je jen technický doplněk k bodu 8 `prompty/souteze-relace.md`, stejně jako statistiky. Obsah lovu se nemění (Vojta: „přesně jako na předchozím účtu“).
- **server.py, jen přidání:**
  - `/api/prehled` → `souteze_ukony`: načtený JSON bez položek, které už jsou v `data/souteze-hlaseni.jsonl`, a bez položek po termínu;
  - `POST /api/souteze` `{id, kdo: "V"|"A", stav: "odeslano"|"vynechat"|"vratit"}` → řádek do `data/souteze-hlaseni.jsonl` pod zámkem. `id` musí být v aktuálním `souteze-ukony.json`.
- **Relace Soutěže** na začátku každého běhu přečte `data/souteze-hlaseni.jsonl`, zapíše stav do listu Soutěže / Anička a zpracované řádky přesune do `data/souteze-hlaseni-zpracovano.jsonl`. To je nový bod 8b promptu.
- **Rutina:** žádná nová. Běží v existující plánované úloze souteze (5:08).
- **Zápis:** server `data/souteze-hlaseni.jsonl`; relace `stav/souteze-ukony.json`, tracker (Google Sheets, soutěžní účet).

### 3.5 Akceptační kritéria a test
1. Po ranním běhu je `stav/souteze-ukony.json` platný JSON. Na 390 × 844 ukazují Soutěže › Na vás stejný počet položek jako „k odkliknutí“ + „e-mailem“ v řádku SOUHRN.
2. Na iPhonu klepnu na e-mailovou položku a „Napsat e-mail“. Otevře se Mail s vyplněnou adresou, předmětem a odpovědí (Z3, ověří Vojta za Aničku).
3. „Odesláno“ zapíše 1 řádek do `data/souteze-hlaseni.jsonl` a položka zmizí na obou telefonech po obnovení. Druhý den ráno je stav v trackeru „přihlášeno“ a řádek je v `…-zpracovano.jsonl`.
4. Položka s termínem dnes má štítek „do půlnoci“. Po termínu zmizí sama.
5. Bez souboru `souteze-ukony.json` se blok Na vás neukáže a obrazovka Soutěže funguje jako po přestavbě A.

Test: Z1 se souborem z ostrého dne a se 2 vymyšlenými položkami s dlouhým názvem (PB9), Z3 mailto na iPhonu.

### 3.6 Odhad, rizika, co obětuje
- **M:** prompt relace (výstup + čtení hlášení), server (1 pole, 1 endpoint), appka (blok, list zespodu).
- **Rizika:**
  - (a) `mailto:` neumí zvolit odesílatele. Když má Anička jako výchozí jiný účet než soutěžní Gmail, přihláška půjde z něj. Proto popisek v listu a ověření u Aničky před spuštěním.
  - (b) Relace Soutěže musí výstup psát spolehlivě. Při chybě JSON server pole vynechá (`try/except` jako u statistik).
  - (c) Odkazy jsou z webů soutěží: ukazují se jen jako odkaz ven, nic se z nich nespouští (CLAUDE.md bod 4).
  - **Kritik:** popisek „Zkontroluj, že odesíláš ze soutěžního Gmailu.“ je u Aničky špatně. Podle `stav/souteze-dnes.md` posílá Anička e-mailové soutěže ze svého Gmailu, soutěžní účet vbruk je Vojtův. Text proto řídit podle `kdo`: u A „Odešli ze svého Gmailu.“, u V „Odešli ze soutěžního Gmailu.“
- **Obětuje:** obrazovka Soutěže bude delší, odpověď a Na vás ale zůstávají na 1. obrazovce (Detail: „odpověď a akce na 1. obrazovce, celé nejvýš 3“). Výhry a brzy výsledky sjedou níž.
- **Závislosti:** přestavba A (obrazovka Soutěže), relace Soutěže. Volitelně featura 5 (stejný endpoint pro „Uplatněno“).
- **Možná odchylka (nenavrhuju teď):** „Odesláno“ 1 klepnutím přímo v řádku by chtělo `.ukol` s druhou plochou (text otevře list). To je odchylka od pravidla „jeden typ řádku“ a šla by přes relaci Design systém. Teď 2 klepnutí (řádek, Odesláno), což cíl ≤ 2 splní.

---

## 4. Kalendář na týden

### 4.1 Problém a důkaz
- Domov čte kalendář jen z Apple Kalendáře hubu (`skripty/export-domaci.sh`, AppleScript nad `calendars`). Sdílený Google kalendář **STALKING 1.0** tam není. Dnes byla v `stav/kalendar-dnes.txt` jediná položka „Leštidlo a sůl do myčky [Scheduled Reminders]“, tedy připomínka, ne akce (OBSAH.md, úvod).
- Ranní souhrn přitom akce má, protože je bere z konektoru (prompty/ranni-souhrn-aplikace.md bod 1b):
  - 13. 12.: „Puchlovice · 11:00 marmeláda“;
  - 14. 12.: „Anna – večeře s Lenkou“;
  - 15. 12.: „Vojta – Content Pivo“.

  Zdroj: data/zapisky. Dnes v Domově tedy ukazuje míň než zpráva v iMessage.
- „Zítřek ani týden se neexportuje“ (ZADANI, Co nevíme). Titulek „Dnes a zítra“ zítřek sliboval a neukazoval (diagnóza, ZADANI problém 2).
- Kalendář je ve hlavním úkolu 1 obou („co dnes čeká“) a v ARCHITEKTURA „Přehled · Kolize v kalendáři“ (hned).

### 4.2 Uživatelský příběh a místo v mapě
- *Jako kdokoli z nás chci ráno v Domově vidět, co je dnes a zítra ve společném kalendáři, a v Úkolech celý týden, abych nemusel otevírat Kalendář.*
- **Přehled › karta Dnes:** 1. řádek „Dnes n · …“ bere akce ze STALKING 1.0 místo prázdného Apple exportu. Tvar a počet řádků se nemění (max 2, `.na-radek`, S2 ze SMER), například **„Dnes 2 · 19:00 Leštidlo a sůl…, A: večeře s Lenkou“**. Rozpočet 679 / 664 drží.
- **Úkoly › Doma:** nová skupina **„V kalendáři“** (vlastní `.oddil` + karta, takže v jedné kartě je jeden typ řádku) za skupinou Dnes. Dnes a Zítra jsou rozbalené, „Další dny (n)“ jsou v `details`.
- Na Úkolech jsou akce jen ke čtení. Kalendář se z Domova nemění.

### 4.3 Rozhraní (Smaragd 1.3)
- Řádek akce: `.radek` (bez šipky, nic se neotevírá) s `.osoba` V / A / `.oba` podle předpony „V:“, „A:“, „A+V:“ (předpona se z textu odstraní), text `.na-radek`, vpravo `.vpravo` čas **„19:00“** nebo **„celý den“**. Podnadpisy dnů jsou `h3` v kartě: **„Dnes“**, **„Zítra · čt 17. 12.“**, **„Pá 18. 12.“**.
- Akce ze „Scheduled Reminders“ se neukazují, protože je to kopie připomínky (OBSAH oddíl 5, „ukázat 1×“). Akce shodná s připomínkou stejného dne se ukáže jen jednou, jako připomínka.
- Popisek pod nadpisem skupiny: **„Společný kalendář STALKING 1.0 · stav z {čas z pole `cas`}“** (ve všední dny obvykle 6:45, o víkendu 8:35).
- **Stavy:**
  - *Prázdný týden:* skupina se neukazuje. Dnes bez akcí: řádek 1 karty Dnes počítá jen připomínky jako po přestavbě.
  - *Soubor starší než dnešní ráno:* popisek **„stav ze včerejška · kalendář se dnes nenačetl“** se `.stitek.pozor` a do Dnes se akce nepočítají (ať Dnes nelže). Platí fallback na `kalendar-dnes.txt`.
  - *Offline:* poslední uložená data s existující lištou „Offline · data z …“ (app.js 619).

### 4.4 Data a backend
- **Zdroj:** konektor Google Calendar soutěžního účtu, kalendář STALKING 1.0, který už používá ranní souhrn. Nový účet ani klíč není potřeba.
- **Kdo zapíše:** plánované úlohy ranni-souhrn-vsedni a -vikend. Doplní se bod 1d do `prompty/ranni-souhrn-aplikace.md`: „`list_events` na dnešek + 6 dní a zapiš `stav/kalendar-tyden.json`“, jen akce, bez popisu, účastníků a odkazů:
  ```json
  {"cas": "2026-12-17T06:45", "akce": [
    {"den": "2026-12-17", "cas": "19:00", "nazev": "A: večeře s Lenkou", "celodenni": false, "misto": ""}]}
  ```
  Minie stejný soubor přepíše, kdykoli přes den zapisuje do STALKING (doplnit do toho promptu jednou větou). Rutina launchd se nemění a schvalovač není potřeba (plánované úlohy zakládá Minie, ARCHITEKTURA Rozhodnuto).
- **server.py, jen přidání:** `/api/prehled` → `kalendar_tyden` (načtený JSON; neplatný = `null`). Pole `kalendar` zůstává.
- **Appka:** Dnes bere dnešní akce z `kalendar_tyden`, když je z dneška, jinak z `kalendar` bez „Scheduled Reminders“.
- **Zápis:** jen `stav/kalendar-tyden.json` (plánovaná úloha).

### 4.5 Akceptační kritéria a test
1. Po ranním souhrnu je `stav/kalendar-tyden.json` z dneška a počet akcí na dnešek sedí s částí 📅 Dnes ve zprávě do skupiny.
2. Na 390 × 844 ukazuje řádek Dnes na Přehledu dnešní akci ze STALKING. Přehled je pořád 1 obrazovka (spodní hrana dlaždic ≤ 703 na 390 × 844 a ≤ 664 na 360 × 780, měřeno `getBoundingClientRect`).
3. Úkoly › Doma › V kalendáři ukazují Dnes a Zítra se štítky V / A / oba bez předpony v textu. Ostatní dny jsou sbalené.
4. „Leštidlo a sůl do myčky“ je v Dnes jen jednou.
5. S `kalendar-tyden.json` ze včerejška se ukáže „stav ze včerejška“ a do čísla Dnes se akce nepočítají.

Test: Z1 se souborem z ostrého rána + nejhorší den (5 akcí dnes, dlouhé názvy) na 390 a 360. Z3 na Vojtově iPhonu.

### 4.6 Odhad, rizika, co obětuje
- **S:** 1 bod promptu, 1 pole v serveru, skupina v Úkolech a zdroj řádku Dnes.
- **Rizika:**
  - Stav je jen z rána (plus z chvil, kdy do kalendáře zapisuje Minie). Akci, kterou Vojta nebo Anička přidají přes den v telefonu, Domov uvidí až další ráno. Popisek „stav z 6:45“ to říká.
  - **Kritik:** popisek „stav z 6:45“ neodpovídá skutečnosti. Úloha ranni-souhrn-vsedni běží od 17. 12. v 6:45 (podklady 6:30) a -vikend v 8:35 (podklady 8:30), takže od 5:00 do 6:45 (o víkendu do 8:35) je soubor „ze včerejška“ a Dnes v tu dobu akce nepočítá. Popisek má brát čas z pole `cas` a kritérium 5 má pokrýt i ranní okno před souhrnem.
  - Přísnější varianta: tajná adresa iCal kalendáře a stažení skriptem po 15 min. Je to ale tajemství, které by Vojta musel vytáhnout v nastavení Google, a další rutina. Navrhuju až podle zkušenosti.
- **Soukromí:** jen STALKING 1.0, tedy to, co oba už vidí ve svém kalendáři. Osobní kalendáře ne (ZADANI, mimo rozsah).
- **Obětuje:** Úkoly › Doma se prodlouží o 1 skupinu (Dnes a Zítra ~4–6 řádků). Cíl „žádná sekce delší než 2 obrazovky“ se musí změřit. Když přeteče, Zítra se sbalí.
- **Závislosti:** konektor Google Calendar (funguje, souhrn ho používá), přestavba A.

---

## 5. Výhry k uplatnění

### 5.1 Problém a důkaz
- `souteze_stat.vyhry[].stav` je volný text:
  - „vyzvednout dnes na pokladně“ (2 vstupenky FOK, 2 400 Kč);
  - „kód přišel e-mailem, uplatnit do 30. 4. 2027“ (Dramox, 300 Kč).

  Zdroj: /api/prehled 16. 12.
- V Domově je to schované ve Víc a po přestavbě v Soutěžích jako obyčejný řádek výher. OBSAH #16b: „do Dnes jen přes kalendář“, oddíl 7: „Do Domova to parsovat nebudeme.“
- Výhru FOK hlídala Minie 4 dny ručně ve zprávách (zápisky 13.–16. 12.: koncept odpovědi, „převzetí lístků FOK“, „zítra vyzvednout… nejpozději v 19:00“).
- ARCHITEKTURA, Zásobník: „Kupóny a věrnostní slevy: vede si kupóny, vouchery a body s platností; … připomene před koncem“, označeno **hned**, v Domově nic.

### 5.2 Uživatelský příběh a místo v mapě
- *Jako Vojta chci vidět výhry, které musím uplatnit nebo vyzvednout, seřazené podle termínu, a v den termínu je mít v Dnes, aby 2 400 Kč nepropadlo.*
- **Soutěže** (Detail): blok **„K uplatnění“** hned za „Na vás“ (featura 3), nebo za odpovědí, když featura 3 není. Jen výhry s termínem a bez stavu „uplatněno“.
- **Přehled:** nic nového. Do karty Dnes se výhra dostane jako akce kalendáře (featura 4): relace Soutěže u výhry s datem založí ve STALKING akci „V: Vyzvednout 2 vstupenky FOK“ v den termínu. Tvar karty Dnes se nemění, rozpočet drží.

### 5.3 Rozhraní (Smaragd 1.3)
- Karta `h2` **„K uplatnění“**. Řádek `.radek` (jen ke čtení): `.osoba` V/A, text `.na-dva-radky` **„2 vstupenky na Vánoční koncert FOK · vyzvednout na pokladně“**, vpravo `.vpravo` **„dnes“** / **„do 30. 4.“**.
- Do 3 dnů od termínu `.stitek.pozor` **„za 2 dny“**. V den termínu **„dnes“** jako `.stitek.pozor`. Na Soutěžích je tlapka jen jednou, pro to, co čeká na tebe, a tady se nepoužívá.
- Hodnota výhry je dál jen ve výhrách (jeden domov čísla). Tady se Kč neukazují.
- Když je postavená featura 3: řádek je `a.radek` a otevře list zespodu s `.ukol` **„Uplatněno“** (POST `/api/souteze` se `stav: "uplatneno"`) a toastem **„Zapsáno · Minie to převezme do trackeru.“**
- **Stavy:**
  - *Nic k uplatnění:* karta se neukazuje.
  - *Termín prošel* a není uplatněno: řádek zůstane 7 dní s `.stitek.chyba` **„propadlo?“**, pak zmizí. Relace Soutěže ho při dalším běhu zapíše jako propadlé.
  - *Offline:* jako zbytek Soutěží.

### 5.4 Data a backend
- **Relace Soutěže** (bod 8 promptu, jen technický doplněk): ve sloupci Stav listu Výhry píše termín v pevném tvaru **„uplatnit do RRRR-MM-DD“** nebo **„vyzvednout RRRR-MM-DD“**. U vyzvednutí s datem založí akci ve STALKING (konektor Kalendáře, předpona podle `kdo`).
- **`skripty/souteze_statistiky.py`** (spouští ho relace, není to launchd, takže schvalovač není potřeba): k výhře přidá odvozená pole `termin` (ISO datum z textu, jinak `null`) a `akce` („uplatnit“ / „vyzvednout“ / `null`). Starý volný text zůstává v `stav`.
- **server.py:** beze změny čtení (`souteze_stat` se předává celé). Když je postavená featura 3, `POST /api/souteze` přijme i `stav: "uplatneno"` s `id` výhry.
- **Zápis:** relace → tracker, `stav/souteze-statistiky.json`, STALKING. Server → `data/souteze-hlaseni.jsonl` (jen s featurou 3).

### 5.5 Akceptační kritéria a test
1. Po ranním běhu má výhra Dramox `termin: "2027-04-30"` a `akce: "uplatnit"`. Výhra s „uplatněno“ v bloku není.
2. Na 390 × 844 ukazují Soutěže › K uplatnění výhry seřazené podle termínu, nejbližší nahoře, s V/A a „do 30. 4.“.
3. Výhra s termínem za 2 dny má štítek „za 2 dny“ (test: upravený `souteze-statistiky.json` v náčrtu, PB9).
4. Výhra „vyzvednout RRRR-MM-DD“ má v den termínu akci ve STALKING a s featurou 4 je v Přehled › Dnes.
5. Bez polí `termin` (starý JSON) se blok neukáže a nic jiného se nerozbije.

Test: Z1 s ostrými daty a s vymyšlenou výhrou s termínem zítra a s dlouhým názvem. Z3 jen pohledem na Vojtově iPhonu.

### 5.6 Odhad, rizika, co obětuje
- **S:** regex a 2 pole ve skriptu, 2 věty v promptu, 1 karta v appce.
- **Rizika:**
  - Spolehlivost závisí na tom, jestli relace dodrží pevný tvar termínu. Bez něj se výhra v bloku neukáže, chybné číslo ale nevznikne.
  - Akce v kalendáři ze soutěží uvidí oba. To je v pořádku, soutěže jsou rodinná věc a jdou i do skupiny.
- **Obětuje:** obrazovka Soutěže je o 1 kartu delší (dnes 2–3 řádky).
- **Závislosti:** relace Soutěže. Featura 4 je cesta do Dnes (bez ní jen obrazovka Soutěže). Featura 3 je volitelná kvůli „Uplatněno“.

---

## Co jsem zvažovala a nevybrala

**Rohlík: košík v Nákupech.** Návrh košíku chodí do skupiny i s cenami a schvaluje se tam („ok 1“), takže appka by jen opakovala zprávu.

**Home Assistant: teplota a kdo je doma.** Hlavice jsou v HomeKit Bridge teprve od 16. 12. a čtení z Domova by potřebovalo nový přístupový token. Vrátit se k tomu, až bude v Domácnosti co ovládat.

**Zbytek limitů Claude.** Ten už je v přestavbě (2a), jen čeká na hlídač limitů.

Schválení: 1 ☑ 2 ☑ 3 ? 4 ☑ 5 ☑ (Vojta 16. 12. večer přes Minie: „1. Ok 2. Ok 3. Nechápu - co to je? 4. Ok ok 5. Ok“; 3 čeká na vysvětlení)
