# Recenze: Domov (přestavba, směr A Karty)

## 2026-12-17 · brána B5 · postavený nový Domov (`~/kod/domov/app-a`, náhled `/projekty/tovarna/domov-nova/`) proti DETAIL.md a náčrtům `navrhy/detail/`
Automatické kontroly: **všechna [A] zelená** (`kontrola.py` bez nálezů; `prohlizec.js` zelený na všech změřených kombinacích). Jediný měřený nález je [R] R12 při 600 px a písmu 130 %.

**Jak jsem měřila:** vlastní nová záložka, `iframe` přesné velikosti, `prohlizec.js` přes `contentWindow.eval`, k tomu vlastní měření středu okna (text přes `Range.getClientRects()` oříznutý předky s `overflow`, ovládací prvky přes `getBoundingClientRect`). Emulaci okna jsem neměnila, záložku jsem zavřela. Živá data (`/api/prehled`, čtení), v testovacím režimu `?test=1` se nic nezapisuje.
- **Živá data, plná matice:** šířky 360, 390, 600, 700, 768, 839, 1024, 1280 × světlý a tmavý × 100 % a 130 % × 8 obrazovek (Přehled, Úkoly · Doma, Úkoly · Pro Vojtu, Nákupy, Projekty, Soutěže, Majetek, Stav Minie) = 512 měření.
- **Stavy `hodne` a `hlaska`:** všech 8 šířek, 4 kombinace režim × písmo, 8 obrazovek. `nejhorsi`: 600 px a více úplně, 390 a 768 znovu. `chyba`: 360, 600, 768, 839. `offline`: 360, 768. `prazdny` a `nacitani`: 390, 768. Stavy `chyba`, `offline`, `prazdny`, `nacitani` na 700, 1024 a 1280 jsem neměřila.
- **R11:** Přehled, spodní hrana dlaždic, mez z pokynu (679 na 390 × 844, 664 na 360 × 780; v prohlížeči bez safe area přes `?rozpocet=`).
- Neměřeno: T1 (LCP), skutečná safe area, Duo a skládačka v emulátoru (Z2), projekty v rámečku (obsah je mimo zakázku), klávesnice a čtečka (P5 jen z CSS a kódu).

## Nálezy

| # | Pravidlo | Kde | Co vidím | Důkaz | Záv. | Náprava |
|---|---|---|---|---|---|---|
| 1 | R12 | Přehled, Nákupy, Majetek; hlavička, řádek podnadpisu; **jen 600 px a písmo 130 %**, světlý i tmavý, ve všech stavech dat | Podnadpis (jeden řádek přes celou šířku hlavičky) přejde přes střed okna. Při 100 % a na 700, 768, 839 px (všechny obrazovky, všechny stavy) nic. | Střed 300 px. Přehled „čt 17. 12. · 2–6 °C, převážně oblačno“ 28–326; Nákupy „58 položek · jen ke čtení · stav z …“ 28–332 (u `hodne` 100 položek 28–343); Majetek „43 věcí · 6 k ověření · stav z …“ 24–311 (u `hodne` 24–322). Přečnívá 11 až 43 px, text je celý viditelný, ohyb by ho rozdělil. Náčrt (DETAIL oddíl 9b) to měřil jen bez zvětšeného písma. | **2** (výchozí 3, sníženo: jen nejužší střední šířka 600 + zvětšené písmo, jde o 1 řádek podnadpisu, ne o ovládání ani hlavní informaci; mimo ni 0 nálezů ve 440 měřeních) | Omezit podnadpis na levou polovinu (`max-width` ≈ 50 % − půl mezery, zalomit na 2 řádky), nebo od 600 px dát podnadpis do levého sloupce. Hlavičku řeší Smaragd (`.hlavicka`), takže návrh pro správce DS. Opravit před nasazením (dvojka s opravou). |
| 2 | U1 (stav systému), R11 | Přehled na 360 × 780 při 130 % písma (a obecně pokaždé, když podnadpis nepojme „· n upozornění“) | Když se dlaždice nevejdou, hláška zmizí a souhrn „· 1 upozornění“ se do řádku nevejde, takže **na Přehledu není vidět žádné upozornění** (např. „Rohlík mě odhlásil“). Nic nenaznačí, že problém existuje; Stav Minie je až v Projektech. Na 360 při 100 % (krok 1) a na 390 hláška zůstává. | 360 × 780, `stav=hlaska`, `pismo=130`, `rozpocet=664`: krok 2, spodek dlaždic 619, `data-souhrn` zůstal „čt 17. 12. · 2–6 °C, převážně oblačno“ (kód `ustup()` vrací text, když `scrollWidth > clientWidth`). Totéž `nejhorsi`, `hodne`, `offline`. Odpovídá DETAIL oddílu 0 („jen když se vejde“), ale ztráta jediného alarmu na úvodní obrazovce je mezera ve Smaragdu 1.3. | **2** | Když se „· n upozornění“ nevejde, nechat v souhrnu místo počasí jen „n upozornění“ (a datum), ať alarm nikdy nezmizí. Návrh pro správce DS (pořadí ustupování). |
| 3 | O1, R8, R4 (+ odchylka od náčrtu) | Úkoly · Pro Vojtu (390, 360, 768) | Řádky ukazují **celé znění úkolu** (až 284 znaků) včetně příkazů a cest („v účtu správce sudo cat /Users/hub/minie/sprava/simulatory.sh, pak sudo bash …“). Náčrt `domov.html#ukoly-vojta` i DETAIL oddíl 2 mají jen **název** (`.na-dva-radky`, celé znění v `aria-label`). Sekce je proto delší než v DETAILu. | Živá data, 390 × 844: Pro Vojtu **1,6 obr.** (DETAIL 9b: 1,21), při 130 % **2,2 obr.**; 360 × 780: 1,8 (130 %: 2,2). Ve stavu `hodne` je to 1,0 až 1,2 díky sbalení skupin. Text řádku `span` 284 znaků. Vzorový případ 2026-12-11 (sudo v rodinné appce). Pozn.: DETAIL oddíl 13, otázka 1 doporučuje celé znění, takže jde možná o rozhodnutí, které ROZHODNUTI nečtu; v DETAILu ale není zapsané. | **2** | Buď se vrátit k názvu a celé znění dát do `details` nebo listu zespodu po klepnutí na text (checkbox zvlášť), nebo rozhodnutí zapsat do DETAIL.md a technické části úkolů přesunout do sbaleného „Postup“. |
| 4 | O1 | Stav Minie, řádek Trezor | „Trezor (lokální model)“ je technický popis v rodinném rozhraní. | `innerText` obrazovky `#minie`: „Trezor (lokální model) · stále · běží“. Ostatní texty bez žargonu (v rozbalených skupinách nejsou názvy `cz.minie.*`, API, Sonnet ani launchd). | 1 | Napsat jen „Trezor“ nebo „Trezor · běží“. |
| 5 | R4 / U1 | Přehled, hláška (390) | Hláška se zkrátí na jeden řádek: „Rohlík mě odhlásil. Přihlas se v appc…“, tedy druhá polovina (co dělat) je za třemi tečkami. První věta sama stačí, celé znění je ve Stavu Minie. | Snímek 390 × 780, `stav=hlaska`; `a.hlaska` > `span.na-radek`. | 1 | Beze změny, pokud je záměr „1. věta stačí sama“ (DETAIL, Text hlášek, bod 3); jinak 2 řádky. |
| 6 | R11 | Přehled 360 × 780, 130 %, živá data | Spodek dlaždic je **664 px při mezi 664** (rezerva 0 px), na 390 × 844 při 130 % 664 z 679 (rezerva 15). Splněno, ale bez rezervy. Reálnou safe area a lištu výrobců Androidu jsem neměřila. | `H.dole`: 548/619 (první řada/spodek) při 100 %, 587/664 při 130 %; při jakékoliv hlášce 130 % pomáhá krok 1 nebo 2. | 1 | V B4 ověřit na skutečném Androidu (DETAIL oddíl 13, bod 4). |
| 7 | R7 | Přehled a seznamy na 840–871 px | Na široké hranici má obsah 1 sloupec (karty pod sebou, dlaždice 3 pod 3) vedle panelu 256 px; dva sloupce až od 872. Zdokumentováno (DETAIL oddíl 0, práh 872) a Smaragd to dovoluje. | 840 × 900: karty 288–808 (jeden sloupec), `dole` dlaždic 717. | 1 | Beze změny, jen pro vědomí. |

**Kognitivní průchod**
- *Co dnes čeká a co hoří (Přehled):* vím, co dělat (číst odshora): souhrn → hláška → Dnes → Pro Vojtu → dlaždice. Vidím odpověď bez rolování na 390 × 844 i 360 × 780 ve všech stavech. Poznám, že je problém (oranžová hláška se šipkou). Zarazím se jen na 360 při 130 %, kde hláška zmizí bez náhrady (nález 2).
- *Odškrtnout úkol:* checkbox 44 px, řádek se přeškrtne, toast „Odškrtnuto“ + „Vrátit“. Poznám, že se povedlo. Offline vrátí checkbox a řekne proč.
- *Najít, co koupit (Nákupy):* hlavička říká „58 položek · jen ke čtení“, řádky vypadají jako řádky, ne jako úkoly. Beze zmatku.
- *Ověřit, že Minie běží:* Projekty › Stav Minie, jedna zelená věta „Vše běží · kontrola 7:59“, detaily sbalené. Čisté.
- *Projít seznam úkolů Vojty (Úkoly · Pro Vojtu):* zarazím se na dlouhých návodech s příkazy (nález 3).

**Přehled pravidel [A] (měřeno)**
| Pravidlo | Výsledek |
|---|---|
| P1 kontrast | 0 chyb, světlý i tmavý, 100 % i 130 %, všech 8 šířek, 8 obrazovek. |
| P2 dotyk | 0 malých cílů; Obnovit 44 × 44 i na 360 při 130 %; „Všechny úkoly n“ od posledního úkolu 12 px (po D2 ve Smaragdu 1.4). |
| P3 písmo | 0 prvků pod 12 px (130 % také). |
| P4 názvy | 0 ovládacích prvků bez názvu (ikonová tlačítka mají `aria-label`). |
| R2 / R10 přetečení | 0 vodorovného přetečení na 360, 390, 600, 700, 768, 839, 1024, 1280. Obsah na 1280: panel 256 + obsah 960 (≤ 1 040), na 768 dvě karty se středem v mezeře (376–392, střed 384). |
| R11 (Přehled) | 390 × 844 (mez 679): živá data 619 / 664 (130 %), `hlaska`, `nejhorsi`, `hodne`, `offline` 665 při 100 %, **672 při 130 % (krok 1)**, chyba 531 / 599, prázdný 311 / 350, načítání 499 / 527; tmavý režim stejně. 360 × 780 (mez 664): živá 619 / **664**, ostatní stavy 621 (krok 1) a 619 (krok 2), chyba 531 / 599, prázdný 311 / 350. **Všude v mezi, dlaždice celé nad ohybem.** |
| R13 | 4 cíle navigace, 839 px dole (lišta 59 px), od 840 px panel 256 vlevo; viditelných `.tlacitko.hlavni` 0 (nejvýš 1). |
| K1 / O1 (`kontrola.py`) | bez nálezů (hex, emoji, `alert()`, mezery mimo škálu). |
| R12 (posouzení, měřeno) | 600 px × 130 %: nález 1. 700, 768, 839 px a 600 px při 100 %: **0 textů a ovládacích prvků přes střed** ve všech stavech. Karta s jediným obsahem (`prazdny`, `nacitani`) má pozadí přes střed, text a ovládání ne (v souladu s pravidlem). |

**Pravidla [R] po jednom (bez nálezu):** R1 a R9 (4 šablony `data-sablona` sedí: prehled, seznam, detail, projekt), R3 (žádné plné zelené tlačítko, jen „Zavřít“ v listu), R5 (3 úrovně), R6 (4 cíle, Zpět vlevo nahoře, úroveň 2 svítí na Projektech), K2 (`a.radek` se šipkou = odkaz, `label.ukol` = odškrtnutí, `.radek` bez šipky v Doma = jen čtení), K3 (jedno číslo na dlaždicích, „získáno Kč“, ostatní bez čísla), K4, O2 (úzké mezery, „550 Kč“), O3 (prázdný, načítání, chyba, offline pro všechny obrazovky), O4 (počasí přeloženo), P5 (`:focus-visible` a `prefers-reduced-motion` jsou globálně ve Smaragdu, jen čtení kódu).

**Dobře (nerozbít):**
- Přehled se vejde pod 679 / 664 px ve všech stavech a ustupuje měřením po vykreslení, ne podle šířky okna.
- Na 700, 768 a 839 px nejde přes střed žádný text ani ovládání na žádné obrazovce (dlaždice 3 | 3 ve dvou sloupcích, hláška a hledání vlevo).
- Jednotný řádek podle významu: odkaz se šipkou, úkol s checkboxem, čtení bez prvku; chyba je vždy v kartě, výpadek dat se nevydává za prázdno.

**Verdikt:** **PROŠLA** (všechna [A] zelená, žádná 3–4). Dvojky 1, 2 a 3 mají mít opravu nebo zapsaný důvod: nález 1 (R12 na 600 px při 130 %) a nález 2 (ztráta upozornění na 360 při 130 %) jsou návrhy pro správce DS, nález 3 vyžaduje Vojtovo rozhodnutí (celé znění úkolů).
