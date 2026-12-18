# Příjem: poznámky produkťáka · Síť her

2026-12-18 · porovnání `~/kod/vyzkum/prilezitosti/sit-her/PREDAVKA.md` se `sablony/ZADANI.md` a pravidly Továrny a Minie.

## a) Co v předávce chybí nebo nesedí vůči šabloně

**Pole šablony**
1. **Hlavní úkoly po uživatelích:** předávka má 4 úkoly dohromady, z toho 3 pro vývojáře. Chybí úkoly hráčů jako sloveso + cíl (např. „přenést postup do další hry“, „najít další hru sítě“, „odmítnout reklamu/souhlas a hrát dál“), což potřebuje fáze 1 (OBSAH: karta Další hry, souhlasy, přenos kódem/QR). Doplní produkťák v OBSAH.md, není to otázka pro Vojtu.
2. **Kritéria přijetí stavby chybí.** Oddíl 7 má cíle a kill kritéria *po spuštění* (instalace, výplaty), ne „kdy je M hotové a předané“. „Vyjde na ≥ 3 portály“ navíc závisí na schválení portály a Vojtových účtech, ne na Továrně. Návrh pro B0 (rozhodne vedoucí): MVP-1 hotové = pilot běží v portal i síť módu z jednoho buildu, prošel testovacími nástroji/QA 3 portálů, `ads.show()` vrací 3 stavy, 20 jazyků bez přetečení na 320 × 568; MVP-2m hotové = 2 podepsané AAB v interním/uzavřeném testu, UMP souhlas a testovací reklamy AdMob, přenos profilu kód/QR mezi oběma appkami ověřený na skutečném Androidu (PB2).
3. **Rozpočet a limity Claude:** předávka uvádí týdny lidské práce (5–8 + 4–5, O), ne spotřebu limitů účtu (PB6). Chybí strop a kontrolní bod (např. po prvním kroku Bridge vs. vlastní adaptéry přepočítat). Rozhodne vedoucí.

**Peníze a účty (Pravidlo 1 Minie: nic neplatíme ani nezakládáme účty bez Vojty)**
4. Pokryto: portály, AdSense, výplaty [V2]; Google Play 25 $ a Apple 99 $/rok [V9]; osobní účet [V6]; testery [V10].
5. **Nepokryté účty:** AdMob (V2 jmenuje AdSense a výplaty, AdMob výslovně ne), **Firebase** (hosting zásad soukromí a app-ads.txt na `*.web.app`), případný účet analytiky (Továrna vybírá nástroj [P10]), Cloudflare Pages až s webem. Bez nich nejde MVP-2m vydat. → otázka 3.
6. **Podpisový klíč:** Play App Signing a jeden klíč pro všechny appky (provider) je v předávce „rozhodnout před první appkou“, ale ne kdo upload klíč vytvoří, kde leží a kdo má zálohu. Tajemství do gitu nepatří. → otázka 3.
7. **Výplaty a daně:** AdMob a portály chtějí platební profil, daňové údaje (W-8BEN) a bankovní účet; to je výhradně Vojta (Pravidlo 1, trezor), Továrna jen připraví seznam kroků. Předávka to nezmiňuje.

**Obchody**
8. **Google Play 12 testerů × 14 dní:** zajistí Vojta [V10]. Chybí *kdy*: test běží až s podepsaným buildem appky a účtem; 14 dní a H8 (≤ 6 týdnů do produkce) jsou na kritické cestě mobilu.
9. **Osobní účet Google Play a DSA/trader:** předávka ani rozbor to nečetly (ROZBOR 9.8 č. 9). Appka s reklamou je v EU pravděpodobně „obchodník“ a Google pak u listingu ukazuje kontaktní údaje vývojáře; u osobního účtu by šlo o Vojtovy osobní údaje. Neověřeno, ale rozhoduje se před zaplacením 25 $. → otázka 4.
10. **Ověření účtu Google** (totožnost, případně ověření zařízením s Androidem) a čas na něj v plánu chybí; neověřeno, ověří se při zakládání.
11. **Cílová verze API:** předávka cituje „API 36 do 31. 8. 2026“, to už je za námi; pro vydání v roce 2027 ověřit aktuální požadavek při stavbě (drobnost, rozhodne vývojář).
12. **iOS:** od 18. 12. součást M2 (D15). Chybí Xcode a simulátory na Macu (CLAUDE.md Továrny: „až budou nainstalované“) a Apple účet 99 $ (Vojta, V9); obojí je teď na kritické cestě M2.

**Právo a soukromí**
13. Kontrola GDPR/COPPA „před zapnutím reklam v EHP“ [V3] nemá termín vůči plánu. Mobil startuje hned [V13], takže kontrola je na kritické cestě první appky. → otázka 5.
14. **Zásady soukromí:** kdo je správce údajů (u osobního účtu Vojta jménem a kontaktem), kdo text napíše a kde je ve 20 jazycích, předávka neříká. Minie/Továrna mohou připravit návrh, zveřejnění je Vojtovo (Hranice Továrny: nic veřejného bez Vojty).
15. Data safety / App Privacy štítky: „jednou pro všechny“ [P4], v rozboru „znalost, neověřeno“ (ROZBOR 8.2). Ověří se při stavbě.

## b) Kde se ZADANI odchyluje od PREDAVKA
Od Vojtových odpovědí nikde. Od textu oddílů 4 a 7 předávky na čtyřech místech, protože tam zůstal stav před odpověďmi 12 a 13 (kritik 18. 12. je četl ještě bez nich):
1. **Záložní hub:** oddíl 4 má „Záložní hub Sada her (ROZBOR 8)“, brána „< 60 → záložní hub“, H9 „záložní hub nejvýš jako pokus“. Odpověď 12: hub ani jako záloha. ZADANI hub vyřadilo; co při < 60 místo něj, je otázka 2.
2. **Začátek mobilu:** oddíl 4 „mobilní síť začne, až jsou 2 hotové hry různých žánrů“ a kritik „mobil po 10–13 a výběru 2 her“. Odpověď 13: mobil hned, zároveň s portály. ZADANI: jádro mobilu se staví hned, 2 appky potřebují 2 hry, druhá není určena (otázka 1). Pořadí z odpovědi 7 (portály → Android) je odpovědí 13 nahrazeno souběhem.
3. **Sdílený profil:** oddíl 4 dává „sdílený profil a cloud-save“ mimo rozsah (MVP-2, až po H1), oddíly 3 a 4 (MVP-2m) přitom profil přenášejí kódem/QR a providerem. ZADANI to čte jako: mimo rozsah je profil přes server/účet a cloud-save mimo portály, místní přenos mezi appkami je v rozsahu. Kritik B0: není to výklad ani odchylka, „MVP-2“ v P4 je podle ROZBOR ř. 90 profil přes server a cloud-save; přenos kódem/QR je v P1, P3.2 a MVP-2m. Vojta to potvrzovat nemusí.
4. **Větev brány 60–120 „další hry do appek jako sady“** (P4, ROZBOR ř. 703): je to hub v malém, odpověď 12 ji ruší. ZADANI: při 60–120 nejvýš třetí appka, bez sad; Vojta potvrdí v otázce 2.

Jinak 1:1: problém, uživatelé, úkoly, MVP-1 a MVP-2m, cíle a kill kritéria, rizika, účty a peníze.

5. **Mobilní kill kritéria (P7) a brána (P4)** po odpovědi Vojty 2 z 18. 12. (D15): H9, H6, H10 a H12 už neruší další appky ani iOS, jen se měří a hlásí; iOS není „až po H9/H6“ (P4, V7), ale hned. H11 (varování Googlu, dvojí odmítnutí Apple) ZADANI nechává jako pojistku účtu s rozhodnutím Vojty. To je změna podle Vojty, ne vlastní odchylka.

## c) Rozdělení L na dvě M a pořadí
| Část | Obsah | Velikost (O, z PREDAVKA) | Závisí na |
|---|---|---|---|
| **M1 · sdk + portály** | rozhraní `sit-sdk` (ads, consent, user, save, promo, analytics, i18n), krok Bridge vs. vlastní adaptéry, adaptéry CrazyGames, GameDistribution, GameMonetize, portal/síť mód při běhu, kontrolní seznam portálů, pilot Hvězdárna | 5–8 týdnů | Hvězdárna (pilot); účty portálů (Vojta) až pro vydání |
| **M2 · mobilní síť Android + iOS** (od 18. 12., D15) | Capacitor šablona, adaptér `native` (AdMob + UMP + ATT), karta Další hry, přenos profilu kód/QR + provider + Keychain/App Group, privacy, Data safety, App Privacy a privacy manifest, app-ads.txt, podpis na obou platformách, měření instalací, 2 appky, uzavřený test 14 dní a TestFlight | ~6–8 týdnů (jádro 3–4, appky ~1, iOS review 2–3; R9.6, R8.5), M na horní hranici | rozhraní sdk z M1; 2 hry; účty Play, Apple, AdMob, Firebase, Xcode na Macu, testeři a právní kontrola (Vojta) |

Mimo obě M: vlastní web (MVP-0, s doménou) a appky 3 a další (síť roste dál po M2 jako samostatné drobné zakázky, D15).

**Pořadí (souběh podle V13, štíhle podle PB6):**
1. M1 krok 1 (1–2 dny): Bridge vs. vlastní adaptéry a **jedno rozhraní `sit-sdk`** včetně módu `native`. Bez něj by M2 stavěla vlastní API.
2. Pak souběžně: M1 adaptéry portálů s Hvězdárnou a M2 jádro (Capacitor, AdMob testovací reklamy, UMP) s Hvězdárnou jako první appkou. Současně Vojta zakládá účty (Play, Apple, AdMob, Firebase), instaluje Xcode a sbírá testery, ať 14 dní testu začne, jakmile je první podepsaný build.
3. Druhá appka, až bude druhá hra; podání s odstupem 2–4 týdny.
**Pojistka (kritik B0):** rozhraní sdk z kroku 1 zmrazit před souběhem a jádro M2 ověřit na testovací mini hře, ne až na Hvězdárně (Hvězdárna je pilot obou M i samostatná zakázka; když se zpozdí, stály by obě).

Každá M má vlastní B4 (kritik u L k architektuře rozhraní sdk na začátku).

## d) Otázky pro Vojtu
1. **Druhá hra pro mobilní start** (2 appky různých žánrů, zatím jen Hvězdárna): a) druhou vybere Výzkum z trychtýře podle auditu klíčových slov v Play, mezitím Továrna staví jádro a Hvězdárnu jako appku 1 *(doporučuji: odpověď 11 a PREDAVKA chtějí 2 odlišné žánry)* b) určíš ji ty teď.
2. **Slabá brána a iOS:** a) když první appky nedosáhnou 60 instalací měsíčně, zůstanou jako vizitka a další nepřibudou; při 60–120 jen třetí appka, žádné sady her v jedné appce; iOS až po ověření Androidu (H9 a H6), „mobily hned“ teď znamená jen Android *(doporučuji: pravidla předávky bez hubu, odpovědi 7 a 12)* b) jinak (iOS hned, nebo jiný plán).
3. **Účty a klíče navíc:** a) AdMob a Firebase (zásady soukromí, app-ads.txt) založíš ty spolu s Play Console; upload klíč pro podpis vytvoří Továrna na Macu mimo git a zálohu si uložíš do správce hesel, podpis appek drží Google (Play App Signing) *(doporučuji: Pravidlo 1, a bez klíče na Macu nejde build)* b) klíč vytvoříš a budeš držet jen ty.
4. **Osobní účet a zveřejnění tvých údajů:** appka s reklamou je v EU nejspíš „obchodník“ a Google u ní může ukázat tvé jméno, adresu a kontakt (neověřeno). a) Před zaplacením 25 $ to v Play Console zkontroluješ a když to tak bude, rozhodneš znovu (osobní, nebo jiná cesta) *(doporučuji)* b) přijímáš to předem.
5. **Právní kontrola a test:** a) uzavřený test běží jen s testovacími reklamami AdMob, kontrolu GDPR/COPPA s Minie uděláte před produkcí první appky *(doporučuji: test se nezdrží a skutečné reklamy v EHP nezapneme bez kontroly, odpověď 3)* b) kontrola ještě před uzavřeným testem.

## Zpráva pro Vojtu (návrh, odešle vedoucí)
Síť her přijata: jeden základ pro herní portály a samostatné hry na Android, obojí najednou, první hra Hvězdárna. Kritik zadání pustil s úpravami. Potřebuju 5 odpovědí, stačí třeba „aaaaa“:
1. Druhou hru do obchodu vybere Výzkum podle toho, co lidi hledají, do té doby stavíme základ a Hvězdárnu (a), nebo ji určíš ty (b)?
2. Když první hry v obchodě neprorazí, zůstanou jako vizitka a další nepřidáme; iPhone až po ověření Androidu (a), nebo jinak (b)?
3. Účet na reklamu a web se zásadami soukromí založíš ty spolu s Google Play; podpisový klíč vytvoříme na Macu a zálohu si dáš do správce hesel (a), nebo klíč jen u tebe (b)?
4. Google možná u her s reklamou zveřejní tvé jméno a adresu: před zaplacením 25 $ to zkontroluješ a pak rozhodneš (a), nebo to bereš předem (b)?
5. Test s 12 lidmi poběží jen se zkušební reklamou a kontrolu soukromí uděláme spolu před ostrým vydáním (a), nebo kontrola už před testem (b)?

## Odpovědi Vojty (DM 18. 12. 7:11)
Doslova: „1. A / 2. Necháváme, postupně budujeme tu síť, a podporujeme hry mezi sebou iphone a android hned spolu / 3. Správce hesel / 4. Ano beru / 5. Před ostrým vydáním / 6. B“. Zapsáno jako rozhodnutí 14–19 v ROZHODNUTI.md, zapracováno do ZADANI.

## Zpráva pro Vojtu 2 (návrh, odešle vedoucí)
Díky, zapracováno: síť roste dál i při slabších číslech, hry se navzájem propagují a iPhone jde hned s Androidem. Mobilní část se tím prodlouží zhruba na 6–8 týdnů.
Pro tebe z toho plyne: založit a zaplatit Apple Developer (99 $ ročně), nainstalovat na Mac Xcode z App Store pod svým Apple ID a na iPhonu pozvat zkoušející přes TestFlight (tam stačí pár lidí, 12 lidí na 14 dní chce jen Google).
Zadání se změnami takto schvaluješ? ano / ne
