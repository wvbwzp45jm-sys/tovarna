# Domov: diagnóza dnešního stavu (fáze 0), 16. 12. 2026

Tester, ostrý server http://127.0.0.1:8765/, vestavěný prohlížeč. Service worker a cache před testem: 0 registrací, 0 cache (nebylo co mazat), reload. Nic se neopravovalo, data ani kód se nezměnily, nic se neodškrtlo.

## 1. Snímky (`zakazky/domov/snimky/`)

Telefon 390 × 844, světlý:
- Přehled: `2026-12-16-prehled-390-1.jpg` až `-3.jpg` (3 obrazovky, stránka 1799 px)
- Dnes: `2026-12-16-dnes-390-1.jpg`, `-2.jpg` (1354 px)
- Nákupy: `2026-12-16-nakupy-390-1.jpg` až `-3.jpg` (2106 px)
- Domácnost: `2026-12-16-domacnost-390-1.jpg`, `-2.jpg` (1515 px)
- Víc: `2026-12-16-vic-390-1.jpg` až `-5.jpg` (3471 px, 5. snímek je konec stránky)
- Knihy (projekt v appce): `2026-12-16-knihy-390-1.jpg`
- Přehled tmavý: `2026-12-16-prehled-390-tmavy-1.jpg`

Počítač a tablet (první obrazovka):
- `2026-12-16-prehled-1280-1.jpg`, `2026-12-16-dnes-1280-1.jpg` (pozor: snímek prohlížeče vyšel zmenšený na 800 × 500)
- `2026-12-16-prehled-820-1.jpg` (800 × 1151)

## 2. Automatické kontroly

`kontrola.py ~/kod/domov/app`: exit 0, 2 nálezy R2 (mezera mimo škálu 4 px):
- `app.css:35` `.sloupce { gap: 6px }`
- `app.css:52` `.stav-tecka { margin-top: 7px }`

`prohlizec.js`, 390 × 844, světlý, nahoře na stránce:

| Sekce | Přetečení | Malý dotyk | Písmo < 12 | Kontrast | Hlavní tl. | Bez názvu | Emoji | Zelená |
|---|---|---|---|---|---|---|---|---|
| Přehled | ne | 0 (1 odkaz v textu „Podrobnosti“ 87×18) | 0 | 0 | 0 | 0 | 0 | ano |
| Dnes | ne | 0 (2 odkazy v textu 87×18, 93×18) | 0 | 0 | 0 | 1 odkaz | 5 (data z ~/minie, upozornění) | ne |
| Nákupy | ne | 0 | 0 | 0 | 0 | 0 | 0 | ano |
| Domácnost | ne | 0 | 0 | 0 | 0 | 0 | 19 (data) | ano |
| Víc | ne | 0 (2 odkazy v textu 91×18, 159×18) | 0 | 0 | 0 | 2 odkazy | 0 | ne |
| Knihy (projekt) | ne | 0 | 0 | 0 | 0 | 0 | 0 | ano |

Poznámky:
- „Bez názvu“ jsou odkazy ve vkládaném textu úkolu (naprkenko.cz na Dnes, mcp.rohlik.cz a minie.tail697977.ts.net na Víc): mají text, ale prvek je v ořezaném řádku a innerText je prázdný. Nález je spíš falešný, ale odkazy v ořezaném textu jsou nepoužitelné (nejdou rozkliknout, když je text useknutý).
- Tmavý režim 390 × 844 na všech 5 sekcích: kontrast 0 nálezů, písmo 0, bez přetečení.
- Kontrola je změřena jen pro horní obrazovku sekce; text hluboko na stránce (Víc) se do „nadOhybem“ nedostal, ale kontrast a písmo se měří přes celé DOM sekce.
- Poznámka k nástroji: prohlížeč opakovaně sám zrušil emulaci velikosti (jednou skočil na 1024 × 768 uprostřed kontroly). Výsledky pro Domácnost a Víc jsem proto opakoval a platí ty z 390 × 844.
- Konzole (jen chyby): 3× „An unknown error occurred when fetching the script.“ (nejspíš načtení service workeru po mém odregistrování; jiné chyby žádné).

## 3. Hlavní úkoly skutečným klikáním (390 × 844)

Počítáno od Přehledu jako výchozí obrazovky.

a) Co mě dnes čeká (kalendář, úkoly): 1 klepnutí (záložka Dnes) a 1 posun. Na Dnes je shrnutí „12 věcí čeká na tebe · 4 věci na dnešek“, karta Čeká na tebe (jen 3 z 12) a Dnes a zítra. Zarazil jsem se: žádný skutečný kalendář tam není, jen domácí úkoly s termínem (jediná „hodinová“ položka je „Leštidlo a sůl do myčky 19:00“). Titulek „Dnes a zítra“ slibuje zítřek, ale zobrazeny jsou jen 3 prošlé a 1 dnešní. Tři ze čtyř „věcí na dnešek“ jsou ve skutečnosti prošlé z minulých dnů (11. 12., včera, 12. 12.), čtenář to v čísle „4“ nepozná.
b) Odškrtnout úkol (neodškrtnuto): checkboxy jsou jen v kartě „Čeká na tebe“ na Dnes (a v kartě Pro Vojtu na Víc). 22 × 22 px uvnitř řádku, bez aria-label (přístupný název je text řádku v labelu). Na Dnes u dnešních a prošlých úkolů („Dnes a zítra“) checkbox není vůbec, ani na Domácnosti. Úkol „Zalít kytky“ jde tedy jen přečíst, ne odškrtnout. 1 klepnutí k nalezení, odškrtnout lze jen úkoly z „Čeká na tebe“.
c) Co je na nákupním seznamu: 2 klepnutí na zobrazení (záložka Nákupy, hotovo; vidím 2 položky z 58) a 3. klepnutí „Bez termínu (56)“ pro zbytek. Zarazil jsem se: „Nákupní seznam“ obsahuje úkoly a svatební poznámky („Naplánovat návštěvu výstavy“, „Ani – prodat telefon starý“, „Cedulky na židle kdo kde sedí při obřadu“, „DJ“, „2026 nákupy“), ne skutečné nákupy. Číslo 58 uvádí i Přehled jako „na nákupním seznamu“. Rozbalený seznam je dlouhý (56 řádků), bez hledání a bez odškrtnutí.
d) Výsledky soutěží: Přehled, klepnutí na dlaždici Soutěže (1 klepnutí, vede na záložku Víc a sama sjede na kartu Soutěže). Výhry jsou vidět hned, „Brzy výsledky“ po 2 posunech. Zarazil jsem se jen na názvu: dlaždice „Soutěže“ otevře stránku nadepsanou „Víc“. Na Dnes je navíc druhý souhrn soutěží s odkazy „Statistiky“ a „Celý přehled“, které vedou jinam, než čekám (do karty na Víc).
e) Knižní tipy a zpět: Přehled, dlaždice Knihy (1 klepnutí, otevře se v appce `#/p/projekty/knizni-nakupy/`), zpět šipkou vlevo nahoře (2. klepnutí), vrátí na Přehled. Prošlo bez zaseknutí. Poznámky: spodní lišta při tom svítí „Víc“, ne „Přehled“; Knihy mají na Přehledu číslo 73 „tipů k nákupu“, v projektu „Vše 85, Nalezeno 73“.

## 4. Inventura prvků (390 × 844)

Výška v px = `getBoundingClientRect().height`. Všechny sekce mají nahoře záhlaví 78 px (nadpis + datum aktualizace + tlačítko obnovit) a dole fixní spodní lištu (5 záložek, přes 44 px).

### Přehled (stránka 1799 px)
1. Karta „Ahoj. 12 věcí čeká na tebe · 4 věci na dnešek · 4–8 °C“ s kočkou, 80 px. Text s čísly (úkoly, dnešek, teplota). Bez akce.
2. Hláška „1 rutina potřebuje pozornost. Podrobnosti“, 47 px, odkaz na Víc. Dlaždice na ni navazují bez mezery (rozestup mezi hláškou a dlaždicemi chybí, vidět i na tabletu).
3. Dlaždice (grid 2 × 5, každá 147 px, celkem 765 px): Rodokmeny 38 osob, Budovy 5 domů, Knihy 73 tipů, LEGO 11 příležitostí (tyto 4 otevírají projekt), Soutěže 179 hráno, Dnes 4, Úkoly 12, Domácnost 24, Nákupy 58, Rutiny 1 (tyto vedou na záložky). Číslo má různý význam: počet osob, domů, tipů, příležitostí, odehraných soutěží, úkolů, položek seznamu, rutin.
4. Karta „Čísla“, 380 px: 3 řady po 3 číslech (Soutěže: výhry, úspěšnost, Kč; Knihy: Kč vydělané, Kč očekáváno, knih v oběhu; LEGO: příležitostí, se ziskem, prohledáno). Řady jsou odkazy.
5. Karta „Kdo nejvíc čerpá limit“, 305 px: 4 pruhy v % (Ostatní 50, Soutěže 35, Minie 13, Ranní souhrn 1), odkaz „Celá spotřeba“ (44 px).

### Dnes (1354 px)
1. Karta se shrnutím (jako na Přehledu), 80 px.
2. Karta „Upozornění“ (rámeček pozor), 89 px: „Záloha na GitHub: domov: chybí klíč pro GitHub.“ Text, bez akce.
3. Hláška „1 rutina potřebuje pozornost: Knihy přes den. Podrobnosti“, 69 px.
4. Karta „Čeká na tebe“ (Všechny 12), 291 px: 3 úkoly s checkboxem 22 px, texty useknuté na 3 řádky.
5. Karta „Dnes a zítra“, 242 px: 4 řádky s datem (3 červené prošlé, 1 dnešní), bez akce.
6. Karta „Soutěže“, 339 px: 3 čísla (hráno, úspěšnost, Kč), odkaz „Statistiky“, věta „dnes přihlášeno 14 …“, rozbalovač „Celý přehled · dnes 6:15“.

### Nákupy (2106 px)
1. Karta „Nákupní seznam“ (58), 184 px: 2 položky s termínem, rozbalovač „Bez termínu (56)“. Skutečně úkoly.
2. Karta „LEGO na Bazoši“, 566 px: 3 čísla, 5 řádků „se ziskem“ s +Kč a %, odkaz „Celý přehled“.
3. Karta „TV Sony“, 546 px: odrážkový výpis 10 řádků cen a prodejců (text, bez čísel v samostatných polích).
4. Karta „Knižní nákupy“ (73), 526 px: 6 knih s cenou a stavem a zisk +Kč, odkaz „Všechny knihy a stavy“.
5. Poznámka „Brzy přibude: páteční košík na Rohlík, pravidelné nákupy a soundbary“, 42 px.

### Domácnost (1515 px)
1. Karta „Domácí práce“, 998 px: dlouhý seznam 24 úkolů s datem (bez checkboxů), prošlé červeně.
2. Karta „Opravit“, 140 px: 2 položky bez data.
3. Karta „Další seznamy“, 106 px: rozbalovač „Couple goals 2022 (4)“.
4. Poznámka „Brzy přibude: ovládání fontánky, vysavače, hlavic a HomePodu“.

### Víc (3471 px)
1. Karta „Pro Vojtu“ (12), 1451 px: 12 úkolů s checkboxem, rozdělené do skupin („2. U Macu“, „3. Z mobilu“, „4. Až bude čas“), rozbalovač „Hotovo: 18“.
2. Nadpis „PROJEKTY“ a 5 dlaždic (Soutěže, Rodokmeny, Budovy, Knihy, LEGO), výška 286 px, každá 90 px (jiná velikost a vzhled než dlaždice na Přehledu).
3. Karta „Soutěže“, 1221 px: 6 čísel, „Kdo hraje“ (dva pruhy), Výhry (3), Brzy výsledky (3 + Další 2), graf po týdnech (8 sloupců).
4. Nadpis „RUTINY“ a karta „Stav“ (pozor), 159 px: „Pozornost potřebuje: Knihy přes den“, čas kontroly.
5. Rozbalovač „Úlohy, rutiny a spotřeba Minie“, 52 px.

## 5. Duplicity

- Shrnutí „12 věcí čeká na tebe · 4 věci na dnešek“ je na Přehledu a na Dnes (stejná karta) a navíc jako dlaždice Úkoly 12 a Dnes 4.
- „Rutina potřebuje pozornost“: hláška na Přehledu, hláška na Dnes, dlaždice Rutiny 1, karta Stav na Víc. Čtyřikrát totéž.
- Soutěže: dlaždice 179 na Přehledu, řádek v kartě Čísla (3 výhry, 4,8 %, 2 950 Kč), karta Soutěže na Dnes (179, 4,8 %, 2 950 Kč), dlaždice Soutěže a celá karta Soutěže na Víc (opět 179, 4,8 %, 2 950 Kč).
- Knihy a LEGO: dlaždice na Přehledu, řádek v Číslech, karty na Nákupech, dlaždice na Víc. Stejné číslo 73 tipů je na Přehledu, v Nákupech i v projektu.
- Úkoly Vojty: „Čeká na tebe“ (Dnes, 3 z 12) a „Pro Vojtu“ (Víc, 12) jsou stejná data ve dvou vzhledech.
- „Naplánovat návštěvu výstavy“: v Nákupním seznamu i v Dnes a zítra (jako prošlý úkol).
- Domácí práce: úkol „Zalít kytky“ a „Koťata granule objednat“ jsou na Dnes i na Domácnosti.
- Dvě různá „Soutěže“ na Přehledu: dlaždice a řádek v Číslech.

## 6. Nesoulady

- Dlaždice na Přehledu (147 px) a dlaždice projektů na Víc (90 px) vypadají podobně, ale Víc je bez čísla; část dlaždic na Přehledu otevře projekt, část jen přepne záložku, část vede na Víc na „kartu“ (Soutěže, Úkoly, Rutiny), kde stránka nese jiný název.
- Dvě různé hlášky o problémech vedle sebe na Dnes: karta „Upozornění“ (rámeček, jiný tvar) a pruh „1 rutina potřebuje pozornost“ (béžový). Jiný vzhled, jiná váha, žádná se nedá potvrdit ani zavřít.
- Čísla různého významu vedle sebe: „4“ (dnes) vs „12“ (čeká na tebe) vs „58“ (nákupní seznam, ale jde o úkoly), „Kč vydělané 0“ vs „Kč očekáváno 9 105“ vs „Kč získáno 2 950“ vs „Kč čekající hodnota 1 583“ vs „tis. Kč ve hře 356“ (Soutěže na Víc); „11 příležitostí“ vs „231 se ziskem“ (231 je víc než 11 příležitostí).
- „Dnes“ 4 věci jsou ve skutečnosti 3 prošlé a 1 dnešní; „Dnes a zítra“ zítřek neukazuje.
- Spodní lišta při otevření projektu svítí „Víc“, ne záložku, odkud jsem přišel; Knihy z Přehledu a z Víc tak vypadají shodně, ale vrátí zpět jinak (zpět vždy na Přehled, i když jsem přišel z Víc je třeba ověřit).
- Odškrtávání: v kartě „Čeká na tebe“ jde, v „Dnes a zítra“ a „Domácí práce“, které vypadají jako stejný seznam úkolů, ne.
- Emoji v datech (koťata, kytka, záchod) se mísí s ikonami rozhraní, na Domácnosti je jich 19.
- Rozhraní používá dva vzhledy rozbalovače: šipka „› Bez termínu (56)“ a „› Celý přehled“ (světlý text) vs „Hotovo: 18“ a „Úlohy, rutiny a spotřeba Minie“ (summary 44–52 px).
- Dlaždice a text v rozhraní: kontrola.py hlásí 2 mezery mimo škálu (6 px, 7 px), drobné.
- Na tabletu (820) a počítači (1280) je obsah v jednom sloupci šířky asi 560 px, dlaždice Přehledu po 4 v řadě s osiřelou poslední řadou (Nákupy, Rutiny), spodní lišta roztažená přes celou šířku s ikonami daleko od sebe.
- Dlaždice a lišta na Přehledu: mezi hláškou „1 rutina…“ a dlaždicemi chybí mezera (bez 12 px, kterou mají karty).

## 7. Shrnutí nejdůležitějších zjištění

1. Stejná informace je na 3 až 5 místech (shrnutí, rutiny, soutěže, úkoly); Přehled je z velké části dlaždice a karta Čísla, které opakují Dnes a Víc.
2. „Nákupní seznam 58“ jsou úkoly a svatební poznámky, ne nákupy; v Nákupech chybí Rohlík a skutečný seznam.
3. „Dnes“ nemá kalendář a z „4 věcí na dnešek“ jsou 3 prošlé; úkoly z Dnes a zítra a Domácnosti nejdou odškrtnout.
4. Dlaždice Úkoly, Soutěže, Rutiny vedou na záložku Víc, takže název stránky neodpovídá dlaždici; záložka Víc je složená z 12 úkolů, 5 projektů a celé karty Soutěže (3471 px, 4 obrazovky).
5. Automatické kontroly jsou jinak zelené (kontrast, písmo, dotyk, přetečení, tmavý režim bez nálezů); 2 nálezy mezer v CSS a 3 chyby načtení skriptu (service worker) v konzoli.
