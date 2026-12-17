# Rozhodnutí: Domov (přestavba)

Drobnosti jedním řádkem. U zadání, směru, architektury a odchylek od Smaragdu všech 5 polí.

## <datum> · <co>
- **Varianty:**
- **Podle čeho:** <ID pravidla / cíl zadání / VKUS>
- **Námitka kritika:**
- **Jak ověřeno:** <měření, test, snímek>
- **Rozhodl:** vedoucí / Vojta

## 2026-12-16 · Domov je první zakázka továrny, velikost L
- **Varianty:** zkušební zakázka LEGO hlídač, pak Domov / rovnou Domov
- **Podle čeho:** Vojtovo rozhodnutí (iMessage 16. 12. 9:54, „3. Domov“)
- **Námitka kritika:** — (rozhodl Vojta)
- **Jak ověřeno:** retrospektiva po zakázce posoudí, co továrna chybí, protože neprošla zkušební zakázkou
- **Rozhodl:** Vojta

## 2026-12-16 · Zadání: co rozhodl produkťák sám (Vojtovi jen 5 otázek)
- **Varianty:** ptát se Vojty na všechno / rozhodnout drobnosti a ptát se jen na směr
- **Podle čeho:** produktak.md (nejvýš 5 otázek), VKUS (pravidla Přehledu a dlaždic zůstávají, nesouhlas jen jako otázka 3)
- **Rozhodnuto:** bez přepínače Vojta/Anička se „čí věc“ píše do obsahu (štítek V/A/oba, „Vojta: 12 úkolů“); výdělek knih a soutěží zůstane vidět v jejich dlaždici (VKUS 13. 12. „nevidím knihy“), karta Čísla jako samostatná karta zanikne; Rohlík a Home Assistant mimo rozsah; rozložení pro široké displeje a šablony obrazovek jako žádost do relace Design systém (Smaragd dnes říká „zvláštní desktopové rozvržení zatím neděláme“)
- **Námitka kritika:** čeká na B0
- **Jak ověřeno:** DIAGNOZA-TEST.md oddíly 5–6, server.py prehled(), README Smaragdu
- **Rozhodl:** produkťák, Vojta může přebít

## 2026-12-16 · Brána B0: zadání pustit s úpravou
- **Varianty:** zadání podle produkťáka / rozdělit na A (mobil) + B (široké) / jedno zadání, stavba po etapách
- **Podle čeho:** PB6 (štíhlost), PB9, VKUS 13. 12., Vojta 16. 12. (všechny velikosti zařízení)
- **Námitka kritika:** přeplácané (zápis do Připomínek, úklid dat, nový zdroj), cíle kolidují s VKUS, chybí ochrana dat a Aničky
- **Jak ověřeno:** zápis do Připomínek a úklid dat vyřazeny; přidán cíl „datový kontrakt“ (diff /api/prehled) a Aniččin průchod; kolize s VKUS jako otázka 1 pro Vojtu; drátěný náčrt Přehledu se skutečnými daty před B1. Rozdělení A/B nepřijato: struktura pro všechny velikosti najednou, stavba po etapách.
- **Rozhodl:** vedoucí

## 2026-12-16 · Zadání schváleno, otázky 1a 2a 3a
- **Varianty:** otázka 1 Přehled = Dnes (ano / ne / obojí ve variantách); 2 „používanost“ (zbytek limitů Claude / podíl rutin / otevírání appky / pryč); 3 nákupní seznam jen na nákupy (ano / ne)
- **Podle čeho:** Vojta, iMessage 16. 12. 19:16 („Otázky: 1. A 2. A 3. A“, přeposlala Minie, ověřeno v chatu)
- **Rozhodnuto:** Přehled je zároveň Dnes (dnešek a co čeká nahoře, pod tím dlaždice projektů s číslem; záložka Dnes a karta Čísla zaniknou, výdělek v dlaždici); „používanost“ = zbytek limitů Claude jedním řádkem u stavu Minie; nákupní seznam jen na nákupy, rozdělení se přesune až po OK Vojty i Aničky
- **Námitka kritika:** B0 (viz výše)
- **Jak ověřeno:** —
- **Rozhodl:** Vojta

## 2026-12-16 · Otevřené po Vojtově odpovědi
- Smaragd 1.2 (OK k pravidlům rozložení), otázka 4 (převést Domov na 1.2 v této zakázce) a otázka 5 (model skládačky) zatím bez odpovědi. Fáze 1 jede dál, mapa a náčrt se dělají podle návrhu 1.2; stavba širokých rozložení čeká.
- Simulátory: Vojta je má v úkolníčku, do té doby testy bez Z2.

## 2026-12-16 · Fáze 1: mapa obrazovek a navigace (4 cíle)
- **Varianty:** a) Přehled · Dnes · Nákupy · Domácnost · Víc (dnes) b) Přehled · Úkoly · Nákupy · Domácnost · Projekty c) **Přehled · Úkoly (Doma / Vojta) · Nákupy · Projekty**; Soutěže, Majetek a Stav Minie jako obrazovky 2. úrovně
- **Podle čeho:** 1a (Dnes zaniká), ZADANI cíle „každý úkol ≤ 2 klepnutí“ a „jeden domov“, 1.2 kap. 6 (3–5 cílů, hloubka 2), VKUS 13. 12. (bez přepínače osob → přepínač Doma/Vojta si pamatuje volbu na zařízení), review č. 4 (Víc je odkladiště). Domácnost jako cíl se vrátí až s ovládáním HA. Soutěže nejsou v liště, protože podle 1a mají dlaždici s výdělkem.
- **Námitka kritika:** přepínač Doma/Vojta je filtr obsahu (druh seznamu), ne identita, takže 13. 12. neporušuje; volba pamatovaná na zařízení ho ale dělá skrytým profilem a „Vojta“ je jméno osoby. Popisky „Doma · Pro Vojtu“ (shodně s kartou na Přehledu). Skrytí „Couple goals 2022“ přidat do otázky pro Aničku.
- **Jak ověřeno:** OBSAH.md oddíl 3, přechody pro všechny hlavní úkoly ≤ 2 klepnutí; inventura 41 řádků má domov nebo důvod vyřazení
- **Rozhodl:** produkťák, Vojta může přebít

## 2026-12-16 · Pořadí Přehledu: Dnes a Pro Vojtu nad dlaždicemi (odchylka od návrhu 1.2)
- **Varianty:** a) podle 1.2: souhrn, hláška, dlaždice, Čeká, Dnes b) **podle 1a: souhrn, hláška, Dnes, Pro Vojtu, dlaždice**
- **Podle čeho:** Vojtova odpověď 1a („nahoře dnešek, prošlé a co čeká na tebe, pod tím dlaždice projektů“) má přednost před neschváleným 1.2; hlavní úkol 1 (co dnes čeká); VKUS 13. 12. „nechci překlikávat“ zůstane splněno, protože se vše vejde nad ohyb (po B1 674/679 px). Na menších oknech spadne pod ohyb jen 2. řada dlaždic (týdenní projekty), denní Knihy/Soutěže/LEGO jsou v 1. řadě.
- **Námitka kritika:** pořadí je oprávněné (1a má přednost), výpočet ne: `.obrazovka` ve Smaragdu 1.1 má dole 84 px + safe area (lišta 60 + 24), náčrt počítá 12 → ~713 px, přetečení ~10. Navíc na 360 × 780 a v Safari spadnou Rodokmeny a Budovy pod ohyb, což VKUS 13. 12. („rovnou dlaždici“) i R11 1.2 nechtějí. Pojistku „úkoly Vojty 1 řádek“ (−27 px) udělat výchozí.
- **Jak ověřeno:** výpočet z tokenů v OBSAH.md oddíl 4, po B1: 674 px obsahu z 679 (s odsazením 84), bez hlášky 615; skutečné měření v B2
- **Rozhodl:** produkťák podle 1a; správci DS podnět upravit pořadí v šabloně Přehled na „Dnes a Čeká před dlaždicemi, pokud se vše vejde“

## 2026-12-16 · Dlaždice projektů: 5 + Všechny, Kč jen u Knih a Soutěží (odchylka od 1.2)
- **Varianty:** a) podle 1.2 bez čísel b) každá dlaždice své číslo (dnes, nesouměřitelné) c) **jediný druh čísla = získáno v Kč; dlaždice bez výdělku (LEGO, Rodokmeny, Budovy) bez čísla**
- **Podle čeho:** 1a (výdělek v dlaždici), VKUS 13. 12. „nevidím knihy“, 1.2 kap. 8 (souměřitelný údaj), review č. 2. LEGO výdělek v datech nemá (jen potenciální zisk), proto bez čísla. Knihy ukážou skutečných 0 Kč (`knihy.penize.vydelano`). Pořadí podle četnosti: Knihy, Soutěže, LEGO, Rodokmeny, Budovy, Všechny. Majetek a Náhledy jsou v Projektech.
- **Námitka kritika:** oprávněné (jedna jednotka Kč, skutečných 0 Kč u Knih je poctivé). Ověřit šířku: vnější displej skládačky 344 → obsah 320, 3 × 104 + 2 × 8 = 328 se nevejde, dlaždice spadnou do 2 sloupců a 3 řad (+71 px). V B2 minmax snížit nebo počítat s tím.
- **Jak ověřeno:** /api/prehled 16. 12. 19:18 (soutěže `ziskano_kc` 2 950, knihy `vydelano` 0, LEGO bez realizovaného zisku)
- **Rozhodl:** produkťák; pravidlo 1.2 „všechny nebo žádná“ navrhnout upravit na „jeden druh čísla, dlaždice bez něj je bez čísla“

## 2026-12-16 · Majetek: vlastní obrazovka 2. úrovně, bez dlaždice na Přehledu
- **Varianty:** a) dlaždice na Přehledu + karta (dnes) b) **řádek v Projektech → obrazovka Majetek (šablona Seznam, obsah dnešní karty)** c) vnořený projekt (stránka v projekty/majetek/ zatím neexistuje)
- **Podle čeho:** Víc zaniká a Projekty mají jen jeden typ řádku (karta s rozbalovači tam nepatří); data se mění zřídka (prehled.json z 13. 12., 0 návrhů prodeje), takže na Přehled nepatří; nejvýš 6 dlaždic. Až vznikne projekty/majetek/index.html, stane se z obrazovky vnořený projekt.
- **Námitka kritika:** bez námitky; Majetek je na 2 klepnutí, týdenní četnost to unese.
- **Jak ověřeno:** /api/prehled `majetek` (43 věcí, 6 k ověření), ls projekty/majetek (bez index.html)
- **Rozhodl:** produkťák

## 2026-12-16 · Limity Claude: 1 řádek ve Stavu Minie, nové pole `limity`; spotřeba z rozhraní pryč
- **Varianty:** a) **nové nepovinné pole `limity` z hlídače limitů, řádek jen když data jsou** b) počítat v appce z `spotreba` (to je podíl rutin, ne zbytek limitů)
- **Podle čeho:** 2a, ZADANI datový kontrakt (smí přibýt pole), review č. 7 (žargon). Stav/kapacita.json ani stav/limity.json dnes neexistují, takže bez opravy hlídače řádek nebude vidět. Pole `spotreba` v API zůstává.
- **Námitka kritika:** kontrakt drží (jen přidané nepovinné pole), ale hlídač limitů dnes kapacita.json ani limity.json nepíše, takže 2a by se dodalo jako neviditelný řádek. Opravu hlídače předat Minie hned a do B5 mít ověřený řádek, jinak je 2a nesplněné.
- **Jak ověřeno:** ls ~/minie/stav 16. 12. 19:18, skripty/hlidac_limitu.py (cesty souborů)
- **Rozhodl:** produkťák; chybějící soubor předat Minie mimo zakázku

## 2026-12-16 · Jedna hláška na Přehledu pro upozornění i rutiny
- **Varianty:** a) dvě hlášky (dnes) b) **jedna hláška, 1 řádek: když je problém 1, jeho text, když víc, „n věcí potřebuje pozornost“; vede na Stav Minie**
- **Podle čeho:** 1.2 šablona Přehled (nejvýš 1 hláška na 1 řádek), diagnóza 6 (dva vzhledy hlášky)
- **Námitka kritika:** souhlas. Hláška má ukázat text z dat zkrácený (`Záloha na GitHub: domov: chybí klíč…`), ne přeformulovaný („Záloha nefunguje“), appka nemá data parafrázovat.
- **Jak ověřeno:** dnešní data: 1 upozornění, 0 rutin → po B1 text z dat zkrácený „Záloha na GitHub: domov: chybí klíč…“
- **Rozhodl:** produkťák

Drobnosti: Couple goals 2022 v Domově skrýt; TV Sony a soundbary z Nákupů pryč (TV čeká na otázku 1); kalendářní položka shodná s připomínkou se ukáže jednou; časy aktualizace jen ve Stavu Minie a v hlášce, když jsou data starší než 3 h; přepínač na Úkolech výchozí „Doma“, pamatuje se na zařízení.

## 2026-12-16 · Brána B1: pustit s úpravou
- **Varianty:** pustit / pustit s úpravou / vrátit k přepočtu náčrtu
- **Podle čeho:** ZADANI (1 obrazovka na 390 × 844, čísla nelžou, odkaz X → X, datový kontrakt, Anička), VKUS 13. 12., PB1, PB9, návrh 1.2 R11
- **Námitka kritika:** (1) náčrt 701/703 nepočítá spodní odsazení `.obrazovka` (24 místo 12) → ~713, nevejde se; pojistku úkolů na 1 řádek udělat výchozí (~686). (2) „Po termínu 3“ obsahuje 1 položku ze seznamu Nákupy („Naplánovat návštěvu výstavy“), odkaz ale vede na Úkoly › Doma, kde jsou 2 → číslo lže; počítat jen Domácí práce + Opravit, nebo odkázat na oba domovy. Totéž číslo je na Přehledu 2× (souhrn i řádek Dnes). (3) řádek limitů bez opravy hlídače nikdy neuvidíme. Přepínač Doma/Pro Vojtu je filtr obsahu, ne profil: ok. Odchylky od 1.2 (pořadí, dlaždice bez čísla) oprávněné.
- **Jak ověřeno:** komponenty.css (`.obrazovka`, `.ukol`, `.karta`), /api/prehled 16. 12. 19:24 (Domácí práce 2 prošlé, Nákupy 1 prošlá, upozornění „Záloha na GitHub…“), skripty/hlidac_limitu.py a ls stav/ (kapacita.json ani limity.json nejsou)
  - **Zapracováno produkťákem (OBSAH.md v3):**
    - Náčrt je přepočítaný s odsazením 84 px + safe area: rozpočet bez rolování je 679 px a obsah má 674 px. Dlaždice končí na 662 z 703 viditelných.
    - Úkoly Pro Vojtu mají 1 řádek jako výchozí (−27 px).
    - Dlaždice mají na kompaktní třídě pevně 3 sloupce, takže na 320 px obsahu (vnější displej skládačky) zůstanou 2 řady. Na 360 × 780 jsou všechny dlaždice nad lištou (konec 662 z 680).
    - „Po termínu“ počítá jen Domácí práce + Opravit (dnes 2), stejně jako cíl odkazu Úkoly › Doma › Po termínu. Na Přehledu je jen jednou, souhrn je bez čísla a prošlá položka z Nákupů je jen v Nákupech.
    - Limity jsou závislost na Minie (oprava hlídače) s ověřením řádku do B5.
    - Přepínač má popisek „Doma · Pro Vojtu“.
    - Couple goals 2022 jsou v otázce 3 pro Aničku.
    - Hláška ukazuje text z dat zkrácený třemi tečkami.
    - Výšky jsou zatím výpočet z tokenů; skutečné měření bude v B2.
- **Rozhodl:** kritik B1, vedoucí potvrdí

## 2026-12-16 · Smaragd 1.2 schválen, Domov se převede v zakázce
- **Varianty:** Smaragd 1.2 OK / změny; převést Domov v zakázce / hned; testovací skládačka doma
- **Podle čeho:** Vojta, iMessage 16. 12. 19:27 („2. Ok 3. ano 4. Nemáme, nevadí“, ověřeno v chatu)
- **Rozhodnuto:** pravidla rozložení 1.2 platí, správce DS je zapisuje do Smaragdu (jen přidání, ostrý Domov se nemění); Domov přejde na 1.2 v této zakázce; skládačku ani dvoudisplejový telefon nemáme, skládačky a pant se testují v emulátoru a prohlížeči (Z1, Z2 až po simulátorech)
- **Námitka kritika:** — (rozhodl Vojta)
- **Jak ověřeno:** —
- **Rozhodl:** Vojta

## 2026-12-16 · Řádek limitů: bez dat se skryje
- **Varianty:** čekat na data / řádek se bez pole `limity` skryje
- **Podle čeho:** Minie 16. 12.: hlídač limitů nikdy neběžel (rutina cz.minie.limity neschválená, stav/limity.json a kapacita.json neexistují, data mají jít ze statusline v settings.json – rozhoduje Vojta)
- **Rozhodnuto:** řádek se navrhne a postaví tak, aby se bez dat skryl (žádné „—“ ani prázdné místo). Otázka 2a zůstává do B5 otevřená; když data nebudou, B5 to uvede jako nesplněné kvůli vnější závislosti, ne jako chybu zakázky.
- **Námitka kritika:** —
- **Jak ověřeno:** v B3/B4 test s chybějícím polem `limity`
- **Rozhodl:** vedoucí

## 2026-12-16 · Brána B2: pustit s úpravou
- **Varianty:** A Karty / B Jeden seznam / C Rozcestník; designér doporučuje A + z C Úkoly vedle sebe od 840 px. Varianty se liší strukturou (Přehled A×C, Úkoly A×B, široká A×C), volba je skutečná. B je ale oslabená: na 2,2 obrazovky ji dostalo pořadí „Doma nad Pro Vojtu“ a nesbalené oddíly, což jde opravit. Odmítá se tedy kvůli parametru, ne kvůli struktuře, a přitom je to jediná varianta bez přepínače (námitka B1, VKUS 13. 12.). Komu ublíží: A Aničce na sdíleném tabletu (skrytý stav přepínače) a všem ve dnech s víc věcmi dnes; B Vojtovi denně na telefonu (jeho seznam ~1 obrazovku dole); C Vojtovi každé ráno (+1 klepnutí, mizí karta Pro Vojtu, proti VKUS 13. 12. „nechci překlikávat“ a „nechej to tam“). Kritik by vybral A + C, ale jen po měření níže, jinak C.
- **Podle čeho:** ZADANI (1 obrazovka, ≤ 2 obrazovky, všechny třídy zařízení), PB8, PB9, Smaragd 1.2 (střední = přesně 2 sloupce, šablona Přehled, karta × řádek, akce ke kartě obrysově), VKUS 13. 12., CLAUDE.md bod 12
- **Námitka kritika:** (1) Doporučení A stojí na rezervě 24 px změřené na datech jednoho dne (1 dnešní věc, 1 hláška) jen na 390 v Chromiu bez safe area. Když budou dnes 2 věci (šablona dovoluje 2 řádky, +~44 px), A přeteče a pojistka −8 px to nespasí. Před výběrem změřit A s 2 dnešními věcmi a hláškou na 390 × 844 a 360 × 780 (PB9). (2) Střední třída 600–839 (iPad na výšku 820 ze ZADANI, Duo) není navržená ani změřená v žádné variantě. Hranice „od 840“ v doporučení nechá iPad na výšku s přepínačem v 1 sloupci, ale 1.2 chce na střední přesně 2 sloupce. Vedle sebe dát od 600, nebo střední výslovně navrhnout. (3) Kolize se Smaragdem 1.2, které designér nepojmenoval: akce v záhlaví jako holý odkaz (1.2: „akce ke kartě obrysově v kartě“), karta Dnes v A i B míchá `.radek` jen ke čtení s `a.radek` (1.2: v jednom seznamu jeden typ řádku), široký Přehled C (Dnes | dlaždice) jde proti šabloně „dlaždice přes celou šířku“. Všech 8 odchylek musí projít relací Design systém s Vojtovým OK před B3. (4) Otázek je 7. TV Sony a rozdělení seznamu nejsou otázky směru: rozdělení je mimo zakázku a Vojta ho rozhodl ve 3a, Aniččina otázka 4 ho opakuje. Aniččina otázka 2 odkazuje na písmena variant, která neviděla, a „abys věděla, co dělá“ navádí k B. Vojtovi nechat jen otázku 1, Aničce otázky 1, 2 (neutrálně) a 3.
- **Jak ověřeno:** SMER.md (tabulka měření, odchylky), náčrty domov-a/b/c/index.html (karta Dnes `.radek` + `a.radek prosle`, `.akce-karty`, `@media 600/840`), README Smaragdu 1.2 (Rozložení, šablona Přehled, Karta × řádek × dlaždice), VKUS.md, PLAYBOOK PB8 a PB9, ZADANI cíle. Kritik sám neměřil.
- **Rozhodl:** kritik B2, vedoucí potvrdí, směr vybírá Vojta

## 2026-12-16 · Směr: varianta A (Karty)
- **Varianty:** A Karty / B Jeden seznam / C Jen čtení
- **Podle čeho:** Vojta, iMessage 16. 12. 20:07 („Pojdme A“, ověřeno v chatu); doporučení recenzenta, kritika B2 a vedoucí
- **Rozhodnuto:** A – Přehled s kartou Dnes, kartou Pro Vojtu (odškrtnutí 1 klepnutím) a dlaždicemi 3×2; Úkoly na telefonu s volbou Doma · Pro Vojtu, od 600 px vedle sebe; štítky V / oba z B
- **Námitka kritika:** rezerva výšky malá (17 px na 390, 2 px na 360 v PWA) – hlídat v B3 a B4 měřením
- **Jak ověřeno:** Vojta viděl jen popis a Náhledy (přílohy nedorazily); B4 ověří na skutečných datech
- **Rozhodl:** Vojta

## 2026-12-16 · Otázky pro Aničku zodpověděl Vojta
- **Varianty:** otázky 1–3 pro Aničku (co používá; jen domácí práce, nebo i Vojtovy; Couple goals 2022)
- **Podle čeho:** Vojta ve skupině Doma 16. 12. 20:08: „1. Anička to ještě nepoužívá 2. Stačí jen společné věci 3. Ne“ (ověřeno v chatu)
- **Rozhodnuto:** 1) Anička Domov zatím nepoužívá; cíl „Anička neztratí, co používá“ se mění na „Aniččin budoucí průchod: společné věci do 2 klepnutí“. 3) Couple goals 2022 Domov neukazuje (v Připomínkách zůstává). 2) Čtu jako odpověď za Aničku: jí stačí společné věci, tedy výchozí volba Úkolů je Doma a Přehled ukazuje společné nahoře. Vojtova karta Pro Vojtu ze směru A (vybráno 20:07) zůstává. Minie ve skupině napsala „V úkolech budou jen společné věci“ – širší výklad by rušil Pro Vojtu, proto ho Vojtovi dám k potvrzení se Smaragdem 1.3.
- **Námitka kritika:** —
- **Jak ověřeno:** potvrzení výkladu bodu 2 u Vojty
- **Rozhodl:** Vojta (výklad bodu 2 potvrdil 21:24, viz níže)

## 2026-12-16 · Smaragd 1.3 schválen, výklad „společné věci“ potvrzen
- **Varianty:** 1) zapsat 1.3 / chci změny; 2) Úkoly otevřou Doma a Pro Vojtu zůstane / Pro Vojtu z Domova pryč
- **Podle čeho:** Vojta, iMessage 16. 12. 21:24 „1. Ano 2. ano“ (ověřeno v chatu), návrh navrhy-ds/smaragd-1.3.md v2 (a0c3538)
- **Rozhodnuto:** správce DS zapíše Smaragd 1.3 přesně podle návrhu (O1, O2+O3, O4, O5, O6, O7 ikona rodokmen, O8, O9). Úkoly se otevírají na Doma, karta Pro Vojtu na Přehledu zůstává.
- **Námitka kritika:** zapracována v návrhu v2 (130 % písma, 320 px)
- **Jak ověřeno:** po zápisu: ostrý Domov beze změny, náhled 1.3 nad skutečným Smaragdem
- **Rozhodl:** Vojta

## 2026-12-16 · Featury Domova: schváleny 1, 2, 4, 5
- **Varianty:** 5 featur z FEATURY.md (schválit / zamítnout)
- **Podle čeho:** Vojta v appce Minie, doslova „1. Ok 2. Ok 3. Nechápu - co to je? 4. Ok ok 5. Ok“ (předala Minie)
- **Rozhodnuto:** 1, 2, 4, 5 schváleny. 3 čeká, Minie ji vysvětluje. Pořadí stavby podle kritika: 4 → 5 (→ 3) po B4 přestavby; 1 → 2 od 24. 12. (pravidlo 11; Vojta se ptal proč, případná výjimka je na něm)
- **Námitka kritika:** úpravy „Kritik:“ ve FEATURY.md jsou součástí zadání stavby
- **Jak ověřeno:** akceptační kritéria ve FEATURY.md
- **Rozhodl:** Vojta

## 2026-12-16 · Featura 3 schválena, pravidlo 11 zrušeno
- **Podle čeho:** Vojta v appce Minie, doslova „Pravidlo zruš, rutiny poběží a budeme je přidávat“ a k trojce „ok“ (předala Minie)
- **Rozhodnuto:** všech 5 featur schváleno. Pořadí stavby po B4 přestavby podle užitku: 1 → 4 → 3 → 5 → 2. Rutina pro 1 jde schvalovači hned, jak bude hotová (dál jen přes schvalovani/ a Vojtův kód).
- **Rozhodl:** Vojta

## 2026-12-17 · Celé znění úkolů, Smaragd 1.4 schválen, stavba
- **Varianty:** 2) úkoly Pro Vojtu celé / 2 řádky; 3) zapsat Smaragd 1.4 / chci změny
- **Podle čeho:** Vojta přímo v relaci Továrna 17. 12. ráno: „Celé“ a „Ano“ (na otázky 2 a 3 z ranní zprávy)
- **Rozhodnuto:** úkoly se v Úkolech ukazují celé (bez `.na-dva-radky`; na Přehledu v kartě Pro Vojtu zůstává zkrácení s celým zněním o úroveň dál). Smaragd 1.4 (D1–D4, D6 po posouzení správcem; D5 odmítnuto) se zapíše spolu s úpravou app.css Domova (podmínka kritika). Začíná fáze 4: nový Domov se staví vedle ostrého a přepne se až po B4/B5.
- **Rozhodl:** Vojta

## 2026-12-17 · Stavba A: otázky z vývoje (postaveno nejjednodušeji ze Smaragdu)
- **Q1 Víceřádkový úkol s celým zněním (pro správce DS, návrh D7):** po rozhodnutí „celé“ mají úkoly v Úkolech › Pro Vojtu až 7 řádků. Smaragd `.ukol` má `align-items: center`, zaškrtávátko u 1. řádku dává jen `.ukol:has(> .na-dva-radky)`. Postaveno beze změny: zaškrtávátko je svisle uprostřed textu. Návrh: zaškrtávátko u 1. řádku pro každý víceřádkový `.ukol` (např. `.ukol { align-items: flex-start; padding-block: … }`). Dlouhé cesty v textu appka láme přes `<wbr>` za / . _ - (bez CSS), jinak přetékaly na 600 px o 35 px.
- **Q2 Kalendář v kartě Dnes:** náčrt bral jen položky s časem; dnešní data mají jen celodenní „A: práce u Lenky“. Postaveno: celodenní položky jsou v Dnes bez času, předpona osoby se píše jménem („Anička: práce u Lenky“), „A+V:“ se vynechá. Vedoucí potvrdí, nebo celodenní položky vynechat.
- **Q3 Offline a ustupování:** offline hláška na Přehledu v kroku 2 ustoupí stejně jako hláška o problému (jako v náčrtu) a souhrn dostane „· offline“. Bez toho by při 130 % na 390 i 360 dlaždice přetekly (684 px).
- **Rozhodl:** vývojář (nejjednodušší varianta), čeká na vedoucí

## 2026-12-17 · Brána B4: pustit s úpravou
- **Rozhodnutí jednou větou:** nový Domov A (app-a/, 664 ř. app.js, sw.js beze změny kromě domov-v18) nahradí ostrý app/ skriptem prepni.sh; server.py jen přidá nepovinné `limity`.
- **Ověřeno:** `node --check` app.js, sw.js, test.js OK; kontrola.py na app-a/ bez nálezů; /api/prehled 200, všech 19 starých klíčů na místě, `limity` = null (stav/limity.json chybí, formát limity-statusline.sh sedí s limity()); náhled domov-nova/ 200 a shodný s app-a/; ikony 180/192/512, favicon, ikony.svg, písma 200; /test.js v kořeni dnes 404, po přepnutí se načte jen s ?test=1 (app.js:652). Prohlížeč jsem nepoužil.
- **Námitka 1 – přepnutí je bezpečné, ale návrat a zdroj pravdy ne úplně:** záloha, kontrola v18 > v17 a atomické `mv` jsou v pořádku (prepni.sh:8–16); SW se po přepnutí registruje z / se scope / (app.js:662), maže jen domov-* (sw.js:13), síť napřed, takže telefony se starou PWA dostanou nový index a app.js hned při 1. načtení se sítí; localStorage `domov-data` má stejný tvar {cas, d} jako starý app.js:612; start_url /#/prehled starých instalací přepíše app.js:653. Když ale po přepnutí zůstane app-a/ vedle app/, další oprava půjde do špatné složky; zaloha-pred-a/ není v .gitignore. Návrat (prepni.sh:4) funguje i se starým v17 (SW se porovnává po bajtech), ale je to `rm -rf` bez kontroly. Úprava: po přepnutí commit app/ a smazat app-a/ (nebo nasad-nahled.sh brát z app/), zaloha-pred-a/ do .gitignore, návrat raději `git checkout <commit před přepnutím> -- app` a na konci prepni.sh ověřit `curl /sw.js | grep domov-v$nova`.
- **Námitka 2 – XSS: dnes nezneužitelné, ale escapování spoléhá na typ dat:** texty úkolů, hlášek, soutěží, majetku a md jdou přes esc() (app.js:167,177,193,258,374,393,431,453); `<wbr>` se vkládá až po esc a entity neobsahují / . _ - (app.js:189), aria-label bez wbr. Neescapované jsou jen hodnoty brané jako čísla: o.vyhrano (app.js:406), t.hrano/t.vyhrano (408), win_rate (409), mnozne(k.nalezeno, l.deals, mj.polozek, pocet) (350–358, 433), lim.* (456–457), a `id`/`data-klic` z k.kategorie (436 → 264), plus 5 znaků casZ() z export_cas/s.cas (326, 416, 463). Zdroje jsou dnes skripty s čísly (ověřeno na živých datech), LEGO a knihy ale berou data z webu. Úprava (malá): `Number(x)||0` u čísel a esc() u `klic` v skupina().
- **Námitka 3 – zápisy a výkon v pořádku, offline start po přepnutí neověřen:** jediný zápis je POST /api/ukol beze změny (app.js:558), server kontroluje Origin a JSON (server.py:655–660), nový zapisovací endpoint nepřibyl; odškrtnutí offline se vrátí (569). Výkon: 42 kB JSON, 7 obrazovek přes innerHTML jen při změně dat (625), na telefonu bez problému. SW a start bez sítě se v náhledu ověřit nedají (STAV.md) – ověřit v B5 na skutečném telefonu s nainstalovanou starou PWA: 1. spuštění se sítí → v18 aktivní, staré domov-v17 pryč, pak režim letadlo → appka startuje z cache.
- **Q1–Q3:** Q1 nechat na správci DS (D7), postaveno správně beze změny Smaragdu; Q2 souhlas (starý Domov kalendář ukazoval taky, app/app.js:126); Q3 souhlas.
- **Verdikt:** pustit s úpravou (námitky 1 a 2 před spuštěním prepni.sh, námitka 3 v B5).
- **Rozhodl:** kritik B4, vedoucí potvrdí

## 2026-12-17 · Opravy po B4/B5 (vývojář): co zůstalo
- **F3 dlaždice:** popisek „Rodokmeny“ → „Rodokmen“ (dlaždice, Projekty, nadpis rámečku; data a server beze změny). Vejde se na 360 a 720 při 100 % (75 px z 81/78). Při 130 % na 390/360/768 se „Rodokmen“ dál zkrátí (97 px z 91/86) a na 600 px jsou dlaždice úzké pro všechny popisky (58 px textu: při 100 % „Rodokmen“ a „Všechny“, při 130 % i „Soutěže“, „Budovy“). Bez vlastního CSS to dál nejde; možnosti pro vedoucí / správce DS: „Předci“ (45 px, vejde se všude kromě 600 při 130 %), nebo Smaragd: název dlaždice `.dlazdice.male` na 2 řádky místo `.na-radek`. Celý název je vždy v cíli (nadpis Rodokmen).
- **Recenze 1 (R12, podnadpis na 600 při 130 %):** vyřešeno bez změny Smaragdu: `.hlavicka` je v `.mrizka` s `.vlevo` (od 600 px jen levý sloupec), totéž popisek Majetku. smaragd-1.5.md (D8) proto nevzniká. Vedlejší účinek: na široké (≥ 840) je hlavička nejvýš 720 px, Obnovit tedy není u pravého okraje obsahu 1 040.
- **Recenze 3:** celé znění zapsáno do DETAIL oddíl 2. Úkoly · Pro Vojtu jsou při 130 % na 360 2,5 obrazovky (390: 2,2), tedy nad cílem „≤ 2 obrazovky“; jde o důsledek rozhodnutí „Celé“.
- **F5, F9 beze změny:** F5 = D5 odmítnuto (tis. Kč), F9 = záměr DETAIL (úroveň 2 svítí na Projektech).

## 2026-12-17 · F3 Rodokmen při 130 %: mez, přepnutí ostrého Domova
- **Rozhodnuto:** popisek „Rodokmen“ se při 130 % zkrátí třemi tečkami (plný název v aria-label) – mez přijatá už ve Smaragdu 1.3 (O4). Opravy po B4/B5 hotové, ostrý Domov se přepíná prepni.sh (návrat `./prepni.sh --zpet`).
- **Rozhodla:** vedoucí; výsledek schvaluje Vojta

## 2026-12-17 · Featura 1 postavena: otázky z vývoje (nejjednodušší varianta ze Smaragdu)
- **Q4 Termín u `.ukol`:** Smaragd má `.vpravo` jen v `.radek`; v `.ukol` by bez nového CSS nestál vpravo. Postaveno: termín za textem jako `<span class="slabe"> · 15. 12.</span>`, štítek „po termínu“ / „zapisuji“ za ním. Pro správce DS: `.ukol > .vpravo` (D9?).
- **Q5 Řádky bez id v jednom seznamu:** položky z kalendáře v Doma › Dnes a položky, které starší export nezná, jsou `.ukol` s vypnutým zaškrtávátkem (jeden typ řádku v seznamu); klepnutí řekne proč toastem. Smaragd nemá vzhled vypnutého `.ukol input`, takže vypadá stejně jako zapnuté.
- **Q6 Zapnutí featury:** odškrtávání se v appce ukáže, až (1) schvalovač nainstaluje cz.minie.pripominky a (2) rutina při 1. běhu ověří AppleScript id = ZCKIDENTIFIER (stav/pripominky-overeni.txt „ano“). Do té doby ostrý Domov vypadá jako dřív. Kritérium 3 (opakované připomínky) se tím neověří samo: první den ho musí projít Vojta s testovací opakovanou připomínkou.
- **Q7 Chyba bez opakování:** FEATURY má jen text „Zkusím to znovu za 15 minut…“. Konečná chyba (položka nenalezena, víc shod, 3 neúspěšné pokusy) má „Odškrtni to prosím v Připomínkách.“, aby hláška nelhala (PB3).
- **Rozhodl:** vývojář, čeká na vedoucí

## 2026-12-17 · Featura 1: pojistka opakovaných, Q5 → D9 (postaveno)
- **Podle čeho:** rozhodnutí vedoucí 17. 12. (Q4, Q6, Q7 přijaty, jak jsou postavené).
- **Pojistka:** opakovanost z databáze Připomínek (entita REMCDRecurrenceRule v ZREMCDOBJECT, ZREMINDER4; jen čtení), v datech `opakovana: true`. Server ji odmítne 400, appka ukáže vypnuté zaškrtávátko, rutina ji nezapíše. Odemyká `~/minie/stav/pripominky-opakovane-ok` (založí vedoucí po Vojtově testu kritéria 3). Export bez údaje o opakování = vše zamčené.
- **Q5:** Smaragd vzhled vypnutého `.ukol input` nemá → D9 v `navrhy-ds/smaragd-1.5.md`; zatím jen `disabled`.
- **Stav rutiny:** Vojta poslal kód k první žádosti (8:27), schvalovač v 8:33 nainstaloval starší verzi bez údaje o opakování. Ověření id při 1. běhu: „ano, 2/2 shod“, povolení Automatizace funguje. Dokud nepřijde kód k druhé žádosti (pripominky-2, 8:33), jsou v appce zamčené všechny položky (82/82).
- **Rozhodl:** vedoucí, postavil vývojář

## 17. 12. 2026 · Featura 3 a 5 (vývojář)
- **Výhra v den termínu v Dnes přímo ze statistik, ne přes kalendář** (vedoucí nechala na volbě). Důvod: méně závislostí (konektor Kalendáře, ranní souhrn, čerstvost kalendar-tyden.json, které se dnes nově bez dnešního souboru nepočítá), pokryje i „uplatnit do“ a nevznikne zdvojení akce a výhry. Relace proto akci do STALKING nezakládá (odchylka od FEATURY 5.2 a kritéria 5.4).
- **Id výhry** = `RRRR-MM-DD_S-RRMMDD-NN` (datum výhry a ID soutěže z listu Výhry, jinak pořadí řádku).
- **Na vás ve vlastní mřížce za odpovědí**, odpověď pak v levém sloupci (bez úkonů zůstává rozložení po přestavbě A). Pořadí Celkem / Brzy / Kdo hraje jsem neměnila (schválené v B5).
- **„ze včerejška“** je štítek v řádku `.slabe` pod nadpisem bloku, ne v `.oddil` (ten má verzálky).
- **Otázka:** položka pro oba v obou kartách prodlužuje obrazovku (nejhorší den 3,1 / 3,5 obrazovky). Zkrátit na 3 + Všechny?

## 17. 12. 2026 · Featura 2: Přidat na nákup (vývojář)
- **Vrátit u přidání = nová operace `zrusit`** (FEATURY 2.4 zná jen `pridat`, kritérium 5 ale Vrátit chce). Dokud řádek čeká ve frontě, server ho z ní vyjme a do Připomínek se nic nedostane. Když ho rutina už vzala, zapíše se `zrusit` a rutina právě přidanou položku **odškrtne** podle id z odpovědi AppleScriptu (rutina nic nemaže, popis žádosti „nic nemaže“ platí). Kritérium 5 „nezanechá nic“ je tedy splněné jako „nic nesplněného“.
- **Zapnutí pole:** nové pole `/api/prehled.pripominky_pridat` (FEATURY 2.4 říká „nic nového navíc“). Bez něj by server přijímal přidání, které dnes nainstalovaná rutina (verze z 8:33) zahodí jako neplatný řádek. Pole se ukáže, až rutina po schválení ohlásí `umi` v `stav/pripominky-zapis.json`.
- **„AppleScript v textu“ = 400** i když text jde jen přes argv: server i rutina odmítnou `" \ « » ¬` zpětný apostrof a slova `do shell script`, `tell application`, `run script`, `osascript`, `on run`, `end tell`. V nákupu nemají co dělat, je to druhá pojistka.
- **Duplicita = 409** (ne 400), aby appka odlišila toast duplicity od chyby. Rutina navíc nepřidá nesplněnou se stejným názvem (AppleScript porovnává bez velikosti písmen).
- **Pole vedle tlačítka:** Smaragd nemá pole s akcí na jednom řádku. `.radek` zarovnává na účaří (tlačítko o 5 px výš než pole), proto zatím `form.hlavicka-pod` (flex, na střed). Návrh D13 v `navrhy-ds/smaragd-1.5.md`.
- **Právě přidané** jsou `.ukol` s vypnutým zaškrtávátkem (jeden typ řádku v Nákupech); klepnutí řekne „Ještě se to zapisuje do Připomínek. Odškrtnout půjde potom.“
- **Rozhodl:** vývojář, čeká na vedoucí

## 17. 12. 2026 · Soutěže 3 + Všechny (vývojář, odpověď na otázku výše)
- Na vás (Aničko, Vojto) a K uplatnění: 3 + „Všechny n“ pod kartou (`.tlacitka`, stejně jako Výhry a Brzy výsledky, schválené v B5).
- **Cíl ≤ 2 obrazovky nesplněn:** nejhorší den 390 3,1 → 2,8; 360 3,5 → 3,1 (130 %: 3,8 → 3,3 a 4,1 → 3,7). Měření v STAV.md Domova.
- **Otázka (vedoucí / Vojta), co dál, odhad na 390 v nejhorší den (chybí ~675 px):**
  1. „Všechny n“ do záhlaví karty (`.karta > h2 > .tlacitko`, pravidlo Smaragdu pro kartu) místo `.tlacitka` pod ní u všech 5 karet: ~−280 px. Platilo by i pro Přehled, kde je to dnes taky pod kartou.
  2. Kdo hraje, Po týdnech a Celý přehled od Minie do jednoho sbaleného „Podrobnosti“: ~−200 px.
  3. Brzy výsledky jen v listu (řádek s počtem v kartě Celkem): ~−230 px.
  1 + 2 + 3 dá ~1,95 obrazovky na 390.

## 17. 12. 2026 · Soutěže do 2 obrazovek (rozhodla vedoucí, postavil vývojář)
- **Rozhodla vedoucí:** všechny tři možnosti z otázky výše.
  1. „Všechny n“ v záhlaví karty (`.karta > h2 > .tlacitko`, Smaragd 1.3 O1) u Aničko, Vojto, K uplatnění a Výhry. Popisek „Všechny 6“ (≤ 12 znaků). Soutěže nemají zaškrtávátka, riziko z B3 (nález 4) tu není. Mezera záhlaví → 1. řádek je 8 px u všech karet, s tlačítkem i bez něj (Celkem). Záhlaví má 20–22 px, na 360 při 130 % 24 px, nic se nezalomilo.
  2. Kdo hraje, Po týdnech a Celý přehled od Minie jsou v jednom sbaleném `details` „Podrobnosti“ (podnadpisy `h3`, Celý přehled dál jako vnořené `details`; odstup `h3` řeší D10).
  3. Brzy výsledky jsou jen v listu. Na obrazovce zůstal řádek-odkaz „Brzy výsledky · 5 ›“ v kartě Celkem.
- **Měření nejhoršího dne (`?test=1&souteze=nejhorsi&vyhry=1`, prohlizec.js, obrazovek = výška / okno):** 390: 1,95 (130 %: 2,35), 360: 2,14 (130 %: 2,58). Cíl ≤ 2 na 390 při 100 % je splněný. Tabulka je v STAV.md Domova.
- Commit Domov bcd9dd6, cache domov-v27.
