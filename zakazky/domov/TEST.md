# Test: Domov (nový, směr A)

## 2026-12-17 · náhled domov-nova na živých datech · verze 4ea68eb (~/kod/domov/app-a)
Úrovně: Z1 ano (vestavěný prohlížeč, iframe 390×844, 360×780, 344×882, 320×568, 720×840, 768×1024, 1280×800; skutečné kliky) · Z2 ne (simulátory neprověřeny, mimo rozsah tohoto běhu) · Z3 ne

Adresa: http://127.0.0.1:8765/projekty/tovarna/domov-nova/ (zápisy jen s `?test=1`). Service worker odregistrován, cache smazána. Snímky: `snimky/2026-12-17-domov-nova-*.jpg`. Poznámka k metodě: snímky pořízené přes panel prohlížeče jsou zmenšené (iframe v hostitelské stránce), pro míry slouží `prohlizec.js`.

| Hlavní úkol | Velikosti | Kroků | Výsledek |
|---|---|---|---|
| Vojta: co je dnes a po termínu | 390, 360, 768, 1280 | 0 | prošlo: „1 dnes · Anička: práce u Lenky“, „2 po termínu · Koťata granule…, Leštidlo…“, kalendářní Leštidlo se neduplikuje |
| Vojta: odškrtnout úkol Pro Vojtu na Přehledu | 390 | 1 klepnutí, Vrátit 2. | prošlo: přeškrtnuto + toast „Odškrtnuto · Vrátit“ (5 s), Vrátit vrátí řádek a ukáže „Vráceno mezi úkoly“. Chyba zápisu (`&zapis=chyba`) řádek vrátí a napíše „Nepodařilo se uložit“ |
| Vojta: odškrtnout ostatní úkoly | 390 | 2 (lišta Úkoly, checkbox; volba Pro Vojtu se pamatuje) | prošlo |
| Vojta: Všechny úkoly 8 → Úkoly · Pro Vojtu | 390 | 1 | prošlo (i když je uložená volba Doma) |
| Anička: společné (Úkoly › Doma), po termínu/dnes/týden | 390, 1280 | 1 | prošlo; viz F1 u přepnutí |
| Anička: Nákupy + hledání | 390 | 1 + psaní | prošlo s výhradou F4 (číslo u skupiny); prázdný výsledek „Nic takového v seznamu není.“, × vymaže |
| Soutěže (výhry, brzy, Všechny 5 jako list, Zavřít, Zpět) | 390, 1280 | 2 (Projekty → Soutěže) nebo 1 z dlaždice | prošlo s výhradou F2 (odkazy) |
| Majetek | 390 | 2 | prošlo (k ověření 6, skupiny sbalené) |
| Projekty, Rodokmeny v rámečku, Knihy, LEGO | 390 | 1 z dlaždice, 2 z Projektů | prošlo; rámeček vyplní plochu nad lištou, Zpět vrací tam, odkud jsem přišel (Přehled nebo Projekty) |
| Stav Minie (hláška → Stav, rozbalení, `&limity=1`) | 390 | 1 z hlášky, 2 z Projektů | prošlo; řádek limitů „5 h zbývá 22 % (do 23:00) · Týden zbývá 89 %“ |
| Staré odkazy #/prehled, #/dnes, #/nakupy, #/hlidace, #/domov, #/domacnost, #/vic, #/projekty, #/rutiny, #/p/projekty/rodokmen | 390 | – | prošlo (všechny převedeny); neznámé `#/…` → Přehled |
| Tlačítko Zpět (šipka i Zpět prohlížeče) | 390 | – | prošlo |
| Paměť přepínače Doma · Pro Vojtu | 390 | – | prošlo (po novém načtení zůstane Pro Vojtu; Přehled → Dnes řádek i Všechny úkoly vždy otevřou správnou volbu) |
| Stavy: prázdný, chyba, offline, načítání, hodně dat, hláška, nejhorší den | 390 | – | prošlo s výhradami F3, F6 |
| Písmo 130 % a tmavý režim | 390, 360 | – | prošlo s výhradami F5 |
| Porovnání se starým Domovem | 390 | – | viz oddíl níže, F2 |

**Automatické kontroly:**
- `kontrola.py ~/kod/domov/app-a`: bez nálezů.
- `prohlizec.js`: 8 obrazovek (Přehled, Úkoly Doma, Úkoly Pro Vojtu, Nákupy, Projekty, Soutěže, Majetek, Stav Minie) × velikosti 390, 360 (světlý, tmavý, 130 %, tmavý 130 %, hodně dat 130 %) = 80 měření, a 768, 1280, 344, 720, 320 (světlý, tmavý, hodně dat 130 %) = 120 měření. Přetečení, malý dotyk (P2), malé písmo, kontrast, víc hlavních tlačítek, emoji, prvky bez názvu: **0 nálezů ve všech 200 měřeních**.
- Vlastní kontrola oříznutého textu (scrollWidth > clientWidth) našla: dlaždice Rodokmeny (F3), čísla Kč a podtitul při 130 % (F5), řádek v Soutěžích na 320 px (F7).
- Konzole bez chyb při načtení (konzoli jsem četl po druhém načtení).

**Porovnání se starým Domovem (http://127.0.0.1:8765/):** vše, co OBSAH nevyřazuje, najdu: Dnes a po termínu (Přehled), Čeká na tebe/Pro Vojtu (Přehled + Úkoly), Domácí práce a Opravit (Úkoly › Doma, Připomínky jen ke čtení), Nákupní seznam (Nákupy + hledání), Soutěže a statistiky (Soutěže), Majetek, Stav, Úlohy Minie, Rutiny na Macu, trezor, časy dat (Stav Minie), LEGO, Knihy, Rodokmeny, Budovy (projekty v rámečku). Záměrně pryč: karty Čísla a Spotřeba, TV Sony, Couple goals, Soundbary. **Zmizelo, co OBSAH nevyřazuje:** klikací odkazy v textu soutěží (F2). Podnět k otázce 1 v OBSAH: TV Sony (sledování cen) nemá nové místo, je to potvrzené vyřazení do odpovědi Vojty.

**Chyby:**
Závažnost: 3 blokuje · 2 vadí · 1 kosmetika.

| # | Kroky | Očekávané | Skutečné | Závažnost | Snímek |
|---|---|---|---|---|---|
| F1 | Přehled → řádek „2 po termínu“ (hash `#ukoly-proslo`) → klepnout na přepínač „Pro Vojtu“ → cokoli, co překreslí obrazovku: otočení/rozložení skládačky přes 600 px, obnovení dat po návratu do appky (visibilitychange) nebo po offline → online. Reprodukováno změnou šířky 390 → 700 → 390 a jednou samo po odškrtnutí úkolu | zůstane Pro Vojtu | přepne zpět na „Úkoly · Doma“. Příčina v kódu `ukaz()`: při překreslení čte volbu z hashe (`ukoly-proslo/dnes/doma` → doma) dřív než poslední volbu, a přepínač hash nemění. Neplatí při příchodu přes lištu (`#ukoly`) | 2 | snimky/2026-12-17-domov-nova-ukoly-vojta-390.jpg |
| F2 | Soutěže → „Celý dnešní přehled od Minie“ (nebo kdekoli jinde), odkazy, které má Vojta odkliknout (Prima Vánoční cesta, Life4you…) | klikací odkazy jako ve starém Domově (starý `md()` převádí `https://…` a `[text](url)` na `<a>`; Soutěže tam měly 3 odkazy) | v novém Domově je na žádné obrazovce ani jeden odkaz `http(s)`, adresy jsou prostý text (nejdou otevřít jedním klepnutím). Hlavní úkol Vojty č. 4 „co odkliknout“ tím ztrácí smysl: souhrn říká „6 k odkliknutí“, ale cesta k nim zmizela | 3 | snimky/2026-12-17-domov-nova-souteze-390.jpg |
| F3 | Přehled na šířce 360 (světlý, 100 %), také 720 a 130 % na 390 | text dlaždice „Rodokmeny“ celý | ořízne se na „Rodokm…“ (ostatní dlaždice vyjdou). Na 390 ve 100 % je v pořádku | 2 | snimky/2026-12-17-domov-nova-prehled-390-pismo130.jpg |
| F4 | Nákupy → hledat „kapes“ | počty u skupin odpovídají nálezům | skupina říká „Bez termínu (56)“ a pod ní „Dalších 46“ (rozbalené, bez obsahu), přitom nález je 1; nad ním zůstane vodorovná čára | 1 | snimky/2026-12-17-domov-nova-nakupy-hledani-390.jpg |
| F5 | Přehled s `&stav=hodne&pismo=130` na 320, 344, 720, 768 | čísla a podtitul se vejdou | „128 950 Kč“, „12 450 Kč“, podtitul s datem a „3 věci potřebují pozornost“ oříznuté s „…“ (na 360 při 130 % i podtitul) | 1 | – |
| F6 | `&stav=offline` na 390 | přečtu celé „odškrtávat půjde po připojení“ | pruh je na jeden řádek a končí „odškrtávat půjde po …“, důležitá druhá půlka je pryč; podobně hláška „Rohlík mě odhlásil. Přihlas s…“ (celý text až po klepnutí na Stav Minie) | 1 | snimky/2026-12-17-domov-nova-stav-offline-390.jpg |
| F7 | Soutěže na šířce 320, rozbalit „Celý dnešní přehled“ | text se zalomí | dlouhá adresa v bodu seznamu přeteče o 15 px (kontrola celé stránky přetečení nehlásí, takže text vyčnívá z karty) | 1 | – |
| F8 | Toast „Vráceno mezi úkoly“ na 390 | jeden řádek jako „Odškrtnuto“ | zalomí se na dva řádky | 1 | – |
| F9 | Otevřít projekt (LEGO, Rodokmeny) z Přehledu | lišta svítí podle toho, odkud jsem přišel (OBSAH, řádek Projekt) | lišta svítí vždy Projekty; je to záměr podle DETAIL.md (změna oproti OBSAH v3), jen to zapisuji jako odchylku | 1 | snimky/2026-12-17-domov-nova-lego-ramec-390.jpg |
| F10 | Přehled → `#xyz` (neznámý hash bez lomítka) | přesměrování na `#prehled` | zobrazí Přehled, ale hash zůstane `#xyz` | 1 | – |

**Podněty k datům (ne chyby kódu):**
- Soutěže: „Hráno 181“ celkem se rovná Vojtovi, Anička má navíc „hráno 111“ (součet nesedí).
- „Brzy výsledky“ obsahuje dvakrát Kompavu (Kompava – vánoční soutěž / Kompava.cz).
- Nákupy obsahují úkoly („Naplánovat návštěvu výstavy“, „Babi filmy › Lvice Elsa“), známé z OBSAH oddílu 6.
- Rodokmeny: dlaždice „38 osob“, v projektu „37 známých předků“ (jiná metrika).
- Majetek má stav z 13. 12.

**Neověřeno:** offline start ze service workeru (SW se v náhledu neregistruje), Z2 (simulátory, skládačka s pantem, safe area), Z3 (telefony Vojty a Aničky), hodnoty „ustupování“ Přehledu při rozbalení lišty prohlížeče na reálném zařízení.

**Verdikt pro bránu:** F2 blokuje (regrese hlavního úkolu Vojty, stačí vyrenderovat odkazy jako starý `md()`), F1 a F3 opravit před přepnutím. Zbytek jsou kosmetika.
