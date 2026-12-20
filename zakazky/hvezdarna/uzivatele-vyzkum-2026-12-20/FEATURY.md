# Mirasky · audit chybějících funkcí (Výzkum, 20. 12. 2026)

Podklad: ZADANI, DETAIL, STAV, ROZHODNUTI, PLAN-VEDOUCI, PREMIUM, ONBOARDING, KVIZ, SMER, UZIVATELE (kola 1–5), VYZKUM-*, `~/minie/data/tovarna-plan.json` a struktura `~/kod/mirasky/hra` (jen grep, hru jsem nespouštěla). Web: obchody a recenze konkurence, odkazy v tabulce. Dopady na D1, D7 a peníze jsou designové odhady (N), nic není naměřené. Odhad je v AI minutách (1 lidský den ≈ 8–10 AI min) a nepočítá s testy na skutečném telefonu ani se schvalováním.

## a) Co v Mirasky už je
- Tah přes skutečné souhvězdí tvé oblohy (88 IAU, 8 skupin podle polohy), přesnost → hvězdičky a světlo, „prohrát nejde“, Zmapovat znovu a odemknout.
- Mechaniky Mlhovina a Expozice, 8 meteorických rojů jako bonus, překážky (mraky, letadla, vláček satelitů), Santa.
- Karty souhvězdí (88, fotky ESO a ESA/Webb, kultury, citace) jako odměna, atlas s hledáním (aliasy ve 20 jazycích), minimapa, gesta, „Ukázat na obloze“.
- Rytmus A (zásobník, 45 min), lokální upozornění (Obloha připravená, Roj dnes v noci, Tmavá noc; nejvýš 1 denně, ticho 22–7), kvíz při návratu.
- Sdílení obrázku celé oblohy (Profil) a hotového souhvězdí, profil s přezdívkou a avatarem, osobní rekord v kartě.
- Hudba (procedurální ambient), 12 SFX, haptika (Capacitor), Omezit pohyb, písmo v rem, 20 jazyků s RTL.
- Prémiové oblohy (formát, obchod Oblohy, nákup zatím jen jako atrapa), rewarded „Jasná noc“, souhlas UMP/ATT ve 2. návštěvě.
- Android a iOS slupka (Capacitor: admob, haptics, local-notifications, preferences, app, status-bar). Na webu chybí service worker.

## b) Opakované nevyřešené nálezy z UT (kola 1–5)
1. **Malé cíle při velkém písmu a třesu.** HUD (+, −, sever, menu) zůstává na 44 px a hvězdy leží 10–25 px od sebe. Hlásili Layla (UT1) a Jaroslav (UT4, UT5). Zvětšení kousku na 20 px je hotové, ale 48 dp čeká na relaci Design a skutečným tahem to nikdo neověřil.
2. **Chybí přehled „moje sbírka“.** V atlasu není sekce Hotové a „Tvá obloha“ vypadla z menu. Hlásili Mia (UT4, UT5) a Jonas (UT2), Priya (UT2) chtěla mít čím se pochlubit. Sdílení je hotové, přehled ne.
3. **Soutěživý cíl.** Denní výzvu, žebříček a rekordy chtěli Daniel (UT1) a Priya (UT2, „s kamarádkami“). Hra má jen osobní rekord v kartě.
4. **Skutečný dotyk a native jsou neověřené** (všechna kola): systémové Zpět na Androidu (UT5), dynamické písmo v native (STAV po UT3), Web Share na telefonu, tah listu prstem.
5. **Jazyky:** latinka uvnitř arabštiny (UT1) a tenký indický obsah (UT2). Řeší plán `rodili`.
6. **Zpětná vazba nemá adresu.** Soubor se jen stáhne (Jonas UT2, Jaroslav UT3).
7. **Výjimky kvízu** po otevření z upozornění a při čtečce nefungují, protože chybí nativní příznak (ROZHODNUTI po UT4).

Vyřešené (beze stopy v UT5): souhlas uprostřed akce, jih začínající Kasiopejou, čísla na kartě, dva listy nad sebou, „zásobník“.

## c) Chybějící funkce

| # | Funkce | Proč (zdroj) | D1 / D7 / peníze | AI min | V plánu? | Smaragd | Soukromí a právo |
|---|---|---|---|---|---|---|---|
| 1 | **Červený noční režim** (celé UI i obloha do červena, jedno klepnutí v HUD nebo automaticky po 22:00) | Standard všech sky appek: [Sky Guide](https://space.com/sky-guide-stargazing-app-review), [Star Walk 2](https://play.google.com/store/apps/details?id=com.vitotechnology.StarWalk2Free), [Stellarium](https://www.stellarium-labs.com/stellarium-mobile-plus). Sedí na „před spaním“. | nízký / střední / 0 (ASO „night mode“) | 10–15 | ne | **k projednání v relaci Design** (nová paleta) | nic |
| 2 | **Widget na domovské a zamčené obrazovce:** „Dnes nad tebou: Orion“, fáze Měsíce, počet připravených kousků | [Sky Guide widget](https://apps.apple.com/cz/app/sky-guide/id576588894), Stellarium Moon widget; Capacitor přes App Group ([Capgo Widget Kit](https://capgo.app/docs/plugins/widget-kit/getting-started/), [widget-bridge](https://www.pkgstats.com/pkg:capacitor-widget-bridge)) | 0 / **vysoký** / nízký | 40–50 (Swift WidgetKit a Kotlin Glance zvlášť) | ne | k projednání (widget Smaragd nemá) | data jen v zařízení, Apple App Group |
| 3 | **Kalendář skutečných událostí** jako sezónní akce se sběratelnou kartou: zatmění Slunce 2. 8. 2027 (totalita Egypt, Španělsko, Maroko), polostínová zatmění Měsíce 20. 2., 18. 7. a 17. 8. 2027, úplňky a novy, konjunkce planet | [Star Walk 2 Astronomy Calendar](https://vitotechnology.com/apps/star-walk-2), [Sky Guide kalendář](https://apps.apple.com/nz/app/sky-guide/id576588894), týdenní akce [Pokémon Sleep](https://game8.co/games/pokemon-sleep), [ESA mapa 2027](https://www.esa.int/ESA_Multimedia/Images/2026/05/Total_solar_eclipse_2_August_2027_Global_map). Hra má zatím jen roje a Tmavou noc. | nízký / **vysoký** (D30) / střední (vhodné místo pro Moje noc, ale bez vyskakovací nabídky, PREMIUM) | 25–35 | částečně (roje jsou hotové, zatmění ne) | sedí | časy počítat vlastním výpočtem (fakta), nepřebírat tabulky EclipseWise ani texty |
| 4 | **Album „Moje obloha“:** sekce Hotové nahoře v atlasu, u každého souhvězdí datum, místo (jen polokoule), hvězdičky a snímek prvního zmapování | UT2 Jonas, UT4 a UT5 Mia; alba [Neko Atsume](https://en.wikipedia.org/wiki/Neko_Atsume) | střední / **vysoký** / 0 | 15–20 | ne (album Expozice je ve v1.1) | sedí (šablona Seznam) | snímek bez polohy, stejně jako sdílení |
| 5 | **Milníky sbírky** (8, 20, 44, 88) s odměnou: nový tón hudby, rámeček sdílené karty, věta „Máš celý zvěrokruh“ | [Pokémon Sleep Dex goals](https://bulbapedia.bulbagarden.net/wiki/Sleep_style) (7…150 s odměnou); UT1 Daniel: „nikam se nezapočítalo“ | střední / střední / 0 | 10 | ne | sedí | nic |
| 6 | **Týdenní cíl bez trestu** („tento týden 3 souhvězdí ze Zvěrokruhu“), bez série, kterou jde ztratit | UT1 Daniel (denní výzva); [Two Dots denní výzvy](https://dots.helpshift.com/hc/en/3-two-dots/faq/386-what-are-treasure-hunts); [Cozy Grove](https://www.vice.com/en/article/bvx9vw/cozy-grove-is-ok-telling-players-to-log-off-its-delightful) nehubuje za vynechaný den | střední / **vysoký** / nízký | 15–20 | ne | sedí | ne FOMO, ne odpočty (ZADANI) |
| 7 | **Úspěchy Game Center a Google Play Games**, volitelně žebříček přesnosti | UT1 Daniel, UT2 Priya; [capacitor-game-connect](https://github.com/openforge/capacitor-game-connect) (ověřit podporu Capacitoru 6+) | nízký / střední / nízký (zviditelnění v Play Games) | 25–30 a Vojta v konzolích | ne (blokuje `apple`) | systémové UI mimo Smaragd | přihlášení ke službě Apple a Google, upravit Data safety; 13+ |
| 8 | **Výzva kamarádovi bez serveru:** sdílená karta „Poznáš tohle souhvězdí?“ s odkazem nebo kódem na stejný kvíz a srovnání „mám 23/88“ | UT2 Priya, UT3 Mia a Jaroslav; Star Walk 2: „challenge your friends“ (kvízy) | střední (virální příchod) / nízký / 0 | 15 | ne | sedí | odkaz bez jména a polohy; deep link přes App Links a Universal Links potřebuje doménu |
| 9 | **„Podívej se nahoru“:** kompas podle orientace telefonu ukáže šipku k souhvězdí na skutečném nebi, bez kamery | Všechny sky appky mají AR ([Star Walk 2](https://apps.apple.com/us/app/star-walk-2-pro-sky-map-live/id892279069), [Sky Guide](https://apps.apple.com/in/app/sky-guide/id576588894)); Jonas UT2 (amatérský astronom); ZADANI úkol „Ukázat na obloze“ | střední (wow a snímek do obchodu) / střední / 0 | 30–40 | ne | k projednání (nová obrazovka) | iOS pohybový senzor chce povolení (DeviceOrientationEvent), bez kamery a bez polohy navíc |
| 10 | **Zen režim:** skrýt světlo, hvězdičky a přesnost, jen tah a hudba | [Alto's Odyssey Zen mode](https://amp.cbc.ca/lite/story/1.4559145) (bez skóre, vlastní hudba); UT1: přesnost jako výčitka (všechny 3 persony) | nízký / střední / 0 (rewarded se v Zen nenabízí) | 8–10 | ne | sedí | nic |
| 11 | **Časovač spánku:** hudba po „Dobrou noc“ zeslábne za 5, 15 nebo 30 min a obrazovka ztmavne | Slib „před spaním“ (ZADANI P2); Pokémon Sleep a Alto Zen spojují hru s usínáním | 0 / nízký / 0 | 5 | ne | sedí | nic |
| 12 | **Záloha postupu systémem:** Android Auto Backup a iCloud key-value (vedle kódu přenosu) | Recenze: [Neko Atsume](https://play.google.com/store/apps/details?id=jp.co.hit_point.nekoatsume) („switch devices you lose all progress“), [Tsuki](https://apps.apple.com/us/app/id1436776211) (reinstalace smazala roky) | 0 / střední (D30) / střední (chrání koupené oblohy) | 10 | částečně (přenos kódem je ve slupce, jen v appce) | nic vidět | záloha jde do účtu hráče; nákupy obnovit přes obchod (3.1.1) |
| 13 | **Žádost o hodnocení** (SKStoreReview a Play In-App Review) po 3. dobré návštěvě, nikdy v 1. a ne po reklamě | [Apple onboarding for games](https://developer.apple.com/app-store/onboarding-for-games/): nežádat před koncem onboardingu | 0 / 0 / nepřímo (ASO) | 3–5 | ne | systémové | nic |
| 14 | **Dorovnat přístupnost v native:** dynamické písmo (textZoom, -apple-system-body), cíle 48 dp, systémové Zpět, příznak čtečky pro kvíz | UT1, UT3, UT4, UT5 (b 1, 4, 7) | střední / střední / 0 | 20–25 | částečně (48 dp čeká na relaci Design) | 48 dp **k projednání v relaci Design** | nic |
| 15 | **Offline web** (service worker pro portály a PWA) | ZADANI „offline“, web teď service worker nemá | nízký / nízký / 0 | 5 | ne | nic vidět | nic |
| 16 | **Zpětná vazba odeslaná, ne stažená** (adresa nebo formulář) | UT2 Jonas, UT3 Jaroslav | 0 / 0 / 0 (kvalita) | 5–10 | ne | sedí | e-mail nebo endpoint = osobní údaje, doplnit zásady |

Zvažované, ale nedoporučené: AR s kamerou (povolení kamery a výkon na levných Androidech), skutečné žebříčky se serverem (účty, GDPR a 13+), Live Activity během zatmění (až po widgetu), soutěže na sociálních sítích.

## d) Doporučení

**v1 (8 položek, celkem asi 85–110 AI min):**
1. #14 přístupnost v native a 48 dp: dorovná opakované nálezy z UT a je podmínkou pro starší hráče.
2. #4 album Hotové: nejčastější nevyřešené přání z UT.
3. #5 milníky sbírky: levné, dají „započítalo se to“.
4. #1 červený noční režim: standard žánru. Paleta jde nejdřív do relace Design.
5. #3 kalendář událostí, menší verze: zatmění 2. 8. 2027 jako akce s kartou, úplněk a nov v řádku „Dnešní noc“, upozornění v rámci stávajícího limitu 1 denně. Zatmění je pro trhy AR a ES jedinečný moment.
6. #12 záloha systémem: chrání postup i koupené oblohy.
7. #13 žádost o hodnocení: skoro zdarma a pomáhá ASO.
8. #11 časovač spánku a #10 Zen režim: naplňují slib „před spaním“ a tlumí výčitku přesnosti.

**v1.1:** #2 widgety (nejsilnější pro D7, ale native ve Swiftu a Kotlinu), #6 týdenní cíl, #7 Game Center a Play Games (až s účtem `apple`), #8 výzva kamarádovi, #9 „Podívej se nahoru“, #16 zpětná vazba.

**Později:** #15 offline web podle portálů, Live Activity a widget během zatmění, AR s kamerou, žebříčky se serverem.

Neověřeno: Star Walk 2 widget doložený nemám, jen přání v recenzi. Stav pluginů (capacitor-game-connect, widget kity) pro Capacitor 6+ je potřeba ověřit na npm. Data zatmění Měsíce 2027 mám z jediného seznamu, před použitím je přepočítat.
