# Rozhodnutí: Síť her (platforma)

Drobnosti jedním řádkem. U zadání, směru, architektury a odchylek od Smaragdu všech 5 polí.

## 2026-12-17/18 · Rozhodnutí Vojty převzatá z předávky Výzkumu
Převzato 1:1 z `~/kod/vyzkum/prilezitosti/sit-her/PREDAVKA.md`. Otázky Výzkumu jsou zkrácené, odpovědi doslovně podle předávky. Rozhodl: Vojta.

| # | Otázka Výzkumu (zkráceně) | Odpověď Vojty | Zdroj v PREDAVKA |
|---|---|---|---|
| 1 | Název a doména sítě | Doména zatím ne. MVP běží bez vlastní domény, vlastní web sítě počká. | „Odpovědi Vojty (17. 12.)“ č. 1 |
| 2 | Čí účty pro AdSense, portály a výplaty | OK: účty pro AdSense, portály a výplaty zakládá a spravuje Vojta. | „Odpovědi Vojty (17. 12.)“ č. 2 |
| 3 | Právní kontrola GDPR/COPPA: kdo a kdy | Právní kontrolu GDPR/COPPA udělá Vojta s pomocí Minie, před zapnutím reklam v EHP. | „Odpovědi Vojty (17. 12.)“ č. 3 |
| 4 | Jazyky MVP: EN + CS stačí? | Rovnou top 20 jazyků, škála je naše výhoda. Lokalizace se stává součástí základu (texty mimo kód, i18n v SDK, kontrola délek a písem), ne pozdějším doplňkem. | „Odpovědi Vojty (17. 12.)“ č. 4 |
| 5 | Poki u každé hry zvlášť, výchozí ne? | Poki nebrat (exkluzivita). „chceme Android a iOS“: síť musí vydávat i do mobilních obchodů; předávku doplnit o mobil. | „Odpovědi Vojty (17. 12.)“ č. 5 |
| 6 | Účet Google Play: osobní, nebo organizační s D-U-N-S? | Osobní účet. Otevřené: kdo bude 12 testerů na 14 dní (uzavřeno odpovědí 10). | „Odpovědi Vojty 6–9 (17. 12. večer)“ č. 6 |
| 7 | Pořadí | Portály → Android → iOS → vlastní web s doménou: ano. | „Odpovědi Vojty 6–9“ č. 7 |
| 8 | Jedna hub appka „Sada her“? | Spíš ne. „chceme spíše síť aplikací navzájem propojených“: samostatné appky propojené sdíleným SDK a křížovou propagací, každá dost odlišná (Apple 4.3, Google spam/repetitive content). | „Odpovědi Vojty 6–9“ č. 8 |
| 9 | Poplatky Apple 99 $/rok a Google 25 $ | Platí a účty zakládá Vojta, až přijde řada: ano. | „Odpovědi Vojty 6–9“ č. 9 |
| 10 | Okruh 12 testerů s Androidem na 14 dní | Ano: zajistí Vojta. | „Odpovědi Vojty 10–13 (18. 12.)“ č. 10 |
| 11 | Start mobilní sítě se 2 appkami | Ano: 2 appky, další po bráně (≥ 120 instalací na appku a měsíc). | „Odpovědi Vojty 10–13“ č. 11 |
| 12 | Hub „Sada her“ jako záložní plán | Ne: ani jako záložní plán. Síť jsou jen samostatné propojené appky. | „Odpovědi Vojty 10–13“ č. 12 |
| 13 | Převzetí do stavby (1a/1b/1c) | 1a, a mobily hned: portály (MVP-1) i mobilní síť zároveň, nečekat. První hra sítě je Hvězdárna (zakázka zvlášť, `prilezitosti/idle-s-novym-pravidlem/`). | „Odpovědi Vojty 10–13“ č. 13 |

Pozdější odpověď mění dřívější: 8 → 12 (hub ani jako záloha), 7 → 13 (portály a mobil zároveň, ne po sobě; iOS zůstává až po bráně podle PREDAVKA oddíl 4).

## 2026-12-18 7:11 · Odpovědi Vojty na otázky z příjmu (14–19)
Zdroj: DM Vojty 18. 12. 7:11, doslova „1. A / 2. Necháváme, postupně budujeme tu síť, a podporujeme hry mezi sebou iphone a android hned spolu / 3. Správce hesel / 4. Ano beru / 5. Před ostrým vydáním / 6. B“. Znění otázek: PRIJEM-POZNAMKY.md, „Zpráva pro Vojtu“ (1–5) a otázka 6 vedoucího o zkrácené B0. Rozhodl: Vojta.

| # | Otázka (zkráceně) | Odpověď Vojty | Výklad pro zakázku |
|---|---|---|---|
| 14 | Druhá hra pro mobil | 1. A | druhou hru vybere Výzkum podle hledanosti; mezitím jádro a Hvězdárna |
| 15 | Slabá brána a iOS | 2. „Necháváme, postupně budujeme tu síť, a podporujeme hry mezi sebou iphone a android hned spolu“ | appky zůstávají i při slabé bráně, síť roste dál, křížová propagace (karta Další hry); iOS hned spolu s Androidem. Odpověď 13 „mobily hned“ = Android i iOS. M2 = Android + iOS |
| 16 | Účty a klíče | 3. „Správce hesel“ (= a) | AdMob, Firebase a Play zakládá Vojta; podpisový klíč vytvoří Továrna na Macu mimo git, záloha ve Vojtově správci hesel |
| 17 | Zveřejnění jména a adresy (DSA) | 4. „Ano beru“ (= b) | zveřejnění bere předem, kontrola před zaplacením odpadá |
| 18 | Právní kontrola a test | 5. „Před ostrým vydáním“ (= a) | uzavřený test jen se zkušební reklamou, kontrola soukromí před ostrým vydáním |
| 19 | Zkrácená B0 (otázka vedoucího) | 6. B | Vojta chce zadání schvalovat vždy; týká se Továrny (pravidla), do zakázky jen tahle poznámka |

Pozdější mění dřívější: 15 mění 7 (iOS už ne až po Androidu) a bránu H9 z PREDAVKA oddíl 4 a 7 (už neruší další appky ani iOS).

## 2026-12-18 · Zadání (návrh produkťáka, čeká na B0)
- **Varianty:** otázky 1–5 v PRIJEM-POZNAMKY.md (d), doporučené volby a)
- **Podle čeho:** PREDAVKA oddíly 1–8 a odpovědi Vojty 1–13, kritik předávky 17. 12. večer a 18. 12., ROZBOR 9
- **Námitka kritika:** <doplní vedoucí po B0>
- **Jak ověřeno:** B0 kritik; Vojta
- **Rozhodl:** vedoucí, Vojta potvrdí

## Drobnosti (produkťák, 18. 12.)
- Kde se tělo PREDAVKA rozchází s pozdější odpovědí Vojty (hub v záloze, mobil až po 2 hotových hrách), platí odpověď Vojty; seznam v PRIJEM-POZNAMKY.md (b).
- Zakázka L se staví jako dvě M: sdk + portály a mobilní síť; od 18. 12. (15) je M2 Android + iOS, web není v žádné z nich (PRIJEM-POZNAMKY.md, c).
- 18. 12.: odhad M2 přepočten na ~6–8 týdnů (R9.6, R8.5), kritéria přijetí M2 doplněna o iOS, mobilní kill kritéria přepsána podle 15.

## B0 schválena (18. 12. 7:13)
- **Rozhodnuto:** zadání se změnami 14–19 a pojistkou účtu (H11) schváleno.
- **Zdroj:** Vojta, DM 18. 12. 7:13, doslova „A o“ jako odpověď na „Zadání se změnami a s touhle pojistkou schvaluješ? ano / ne“. Čteno jako „Ano“ (otázka byla jen ano/ne, nic jiného nebylo otevřené).
- **Kdo ověřil:** vedoucí v DM, upozornila Minie.
- **Dál:** fáze 1 Obsah, první krok Bridge vs. vlastní adaptéry a rozhraní sdk.

## 2026-12-18 · 20 · Bridge vs. vlastní adaptéry (první krok M1)
- **Co:** `sit-sdk` s vlastními adaptéry CrazyGames, GameDistribution, GameMonetize a native (Capacitor 9 + `@capacitor-community/admob` 9.1, UMP a ATT); Playgama Bridge jen jako možný další adaptér pro další portály (kill kritérium upravuje 23).
- **Varianty:** A) Bridge pod sdk, B) vlastní adaptéry *(zvoleno)*, C) mix Bridge + vlastní GameMonetize a native.
- **Podle čeho:** ZADANI M1 (3 portály, jeden build), M2 (stejné API pro native), P4 (nestavět API navíc); Bridge 2.5.3 nemá GameMonetize ani native a CDN adaptér za běhu nejde do appky (Apple 2.5.2). Podrobně ROZHRANI.md oddíl 1.
- **Námitka kritika:** F1 (ROZHRANI, konec): zdůvodnění pevné, ale kill kritérium „třetí hra > 2 dny → Bridge“ se vyprázdnilo → rozhodnutí 23.
- **Jak ověřeno:** npm balíček `@playgama/bridge` 2.5.3 rozbalený a prohlédnutý (seznam adaptérů), README Bridge, dokumentace CrazyGames v3, GD-HTML5 wiki, README GameMonetize, npm Capacitor a AdMob plugin (18. 12.). Prototyp nebyl potřeba.
- **Rozhodl:** produkťák, potvrdí vedoucí.

## 2026-12-18 · 21 · Rozhraní `sit-sdk` (návrh k zmrazení)
- **Co:** API podle ROZHRANI.md oddíl 3 (platform, game/events, ads se 3 výsledky, save, user + přenos, consent, i18n, promo); zmrazit před souběhem M1 a M2 (pojistka B0).
- **Varianty:** jedno API pro všechny módy s příznaky `isSupported` *(zvoleno)*, nebo zvláštní API pro portál a native.
- **Podle čeho:** ZADANI úkol 1 a 2, kritéria přijetí M1/M2, PREDAVKA-HVEZDARNA 4b (co pilot použije).
- **Námitka kritika:** F1: pustit s úpravou; zmrazit po doplnění 1a–e (verze API a schématu profilu, limit `init` jen na síť a SDK + `ads-ready`, obnova zvuku po reklamě, neznámá doména → přísný portal, `visibilitychange` a Zpět do `pause`) a 2 (`<queries><intent>` s akcí sítě). Vše zapracováno v ROZHRANI 3.0, 3.1, 3.2, 3.5, sjednoceno promo API.
- **Jak ověřeno:** mapování výsledků reklamy na každé SDK (ROZHRANI 3.3) z dokumentace; ověří se v prvním týdnu stavby v mock a QA portálů.
- **Rozhodl:** produkťák, zmrazí vedoucí.

## Drobnosti (produkťák, 18. 12., fáze 1)
- Jazyky sítě = seznam Hvězdárny (EN, ZH-Hans, ZH-Hant, ES, PT-BR, FR, DE, JA, KO, RU, IT, TR, AR, HI, ID, TH, VI, PL, NL, CS), záložní EN.
- Mezi hrami se sdílí jen identita (přezdívka, avatar) a nastavení; žádné odměny ani odznaky napříč hrami (Apple 3.2.2).
- Souhlas UMP se mezi appkami nesdílí; pořadí UMP → ATT → AdMob; bez vlastního pre-promptu ATT.
- Další hry: jen native, katalog v binárce, štítek „Propagace“, nejvýš 1 karta denně ve výsledku, skryté, dokud katalog nemá jinou appku.
- Analytika v MVP: nic neodchází ze zařízení, portálům jen jejich hooky; rozhodnuto 22.
- Písma pro CJK/AR/HI/TH: systémová, předat správci DS jako možnou odchylku (OBSAH 5).

## 22. Analytika v MVP (18. 12., rozhodla vedoucí)
- **Rozhodnuto:** MVP bez analytiky; měří se jen konzole obchodů (Play Console, App Store Connect, portály) a testy. K analytice se vrátíme po právní kontrole před ostrým vydáním.
- **Proč:** podmínka P10 (bez cookies a osobních údajů) vylučuje Firebase Analytics; Vojta rozhodl kontrolu soukromí před ostrým vydáním (18).
- **Dopad:** metriky mechanik Hvězdárny se v MVP měří jen testy a konzolemi.
- **Dopad na zadání (produkťák, po kritikovi F1):** úkol 4 ZADANI („Výzkum a Vydavatelství čtou anonymní analytiku“) v MVP odpadá, Výzkum dostane jen čísla z konzolí obchodů a portálů. H4 (podíl hráčů, kteří spustí druhou hru) v MVP změřit nejde; nejbližší náhrada je počet promo instalací z parametrů kampaně v konzolích. Obojí se vrátí s analytikou po právní kontrole.
- **Kdo:** vedoucí Továrny; Vojtovi se předloží spolu s právní kontrolou.

## 23. Kill kritérium sdk: zjednodušit nebo ubrat portál (18. 12., rozhodla vedoucí)
- **Co:** kill kritérium ZADANI „napojení třetí hry na `sit-sdk` trvá > 2 dny → zastavit rozvoj sdk a vydávat přes Playgama Bridge“ se mění na **„… > 2 dny → zjednodušit sdk (ubrat API, které hry nepoužívají) nebo ubrat nejdražší portál“**. ZADANI se tím nepřepisuje, platí tohle rozhodnutí.
- **Varianty:** a) ponechat Bridge jako únikovou cestu; b) zjednodušit sdk nebo ubrat portál *(zvoleno)*.
- **Podle čeho:** rozhodnutí 20 (Bridge nepokrývá GameMonetize ani native, ulehčil by jen CrazyGames a GameDistribution, tedy menší část práce na hru); cíl ZADANI „další hra na sdk ≤ 1 den“.
- **Námitka kritika:** F1 bod 3 (kritérium se vyprázdnilo, přepsat přes ROZHODNUTI, ne tiše v ZADANI).
- **Jak ověřeno:** měří se od 2. hry sítě (OBSAH V1); u 3. hry čas napojení v commitech.
- **Rozhodl:** vedoucí.

## 24. Rozhraní `sit-sdk` zmrazeno v1.0 (18. 12.)
- **Co:** ROZHRANI.md po úpravách kritika F1 je zmrazená verze `apiVersion 1.0.0`, `profileSchema 1`. Datum a commit jsou v hlavičce ROZHRANI.md.
- **Pravidlo:** **každá další změna rozhraní** (nová metoda, událost, pole, změna chování, zvýšení `profileSchema`) jde jen přes zápis do ROZHODNUTI.md s poli co, proč, dopad na hry a sourozence; přidání = minor verze, změna nebo odebrání = major a kritik. Tichá změna v kódu bez zápisu je nález závažnosti 3 v B4.
- **Proč:** pojistka B0 (souběh M1 a M2 nad jedním API), kritik F1.
- **Rozhodl:** vedoucí (pokyn 18. 12.), zapsal produkťák.

## 25. Doplnění chování `sit-sdk`, kde ROZHRANI v1.0 mlčí (18. 12., rozhodla vedoucí)
- **Co:** při stavbě M1 kroku 1 (`~/kod/sit`, commit 651db71) vývojář doplnil chování, které ROZHRANI nechávalo otevřené:
  1. `promo.open()` vrací `'offline'` (ROZHRANI) a ve všech ostatních případech, kdy listing neotevře, `'unavailable'`;
  2. `events.on()` vrací funkci pro odhlášení posluchače;
  3. `?sit-mod=` (jen lokálně a s `?test=1`) zná hodnoty `mock` a `portal` (= nejpřísnější `portal` + `unknown`);
  4. strop interstitial (60 s po startu, 1× za 120 s) platí i v `mock`, aby se hry testovaly proti pravidlům native;
  5. `user.exportCode()` vrací `qr: null`, QR kreslí slupka v M2;
  6. Zpět se v `mock` s `?test=1` simuluje klávesou Escape;
  7. `config.katalog` je interní místo pro katalog Dalších her v M2 (ROZHRANI: katalog v binárce).
- **Proč:** ROZHRANI tyto hodnoty a návratové typy neurčuje; bez nich nejde napsat kontraktní test ani testovací hru.
- **Dopad na hry a sourozence:** aditivní, žádná existující hodnota se nemění; hry, které je nepoužijí, nic nepoznají. Podle 24 minor: **apiVersion 1.1.0** (rozhodla vedoucí 18. 12.), `profileSchema` zůstává 1; hlavička ROZHRANI.md odkazuje sem.
- **Odloženo do M2:** komprese kódu přenosu (OBSAH 4.2, QR do ~2 kB) – zatím nekomprimovaný base64url s kontrolním součtem.
- **Rozhodl:** vedoucí (18. 12.), zapsal vývojář.

## 26. Slupka: hra smí začít bez úvodní obrazovky (18. 12., rozhodla vedoucí)
- **Co:** úvod s Nastavením a Profilem v rozích (OBSAH ř. 104–113) je výchozí, ale není povinný. Hra může začít rovnou hraním, pokud má Nastavení a Profil v menu, které je odkudkoli na jedno klepnutí.
- **Varianty:** úvod povinný pro všechny hry / úvod volitelný.
- **Podle čeho:** Vojta vybral u Mirasky směr C (18. 12. 11:34): tah hned po otevření, bez úvodu (odchylka O-2).
- **Námitka:** kritik Smaragdu 1.7 upozornil na rozpor se slupkou. Řeší ho tohle rozhodnutí; rozhraní `sit-sdk` se nemění.
- **Jak ověřeno:** Mirasky DETAIL.md: menu (list) obsahuje Nastavení i Profil.

## 27. Zpětná vazba od hráčů a analytika od začátku (18. 12., uživatel v relaci Továrna)
- **Doslova:** „Systém na sběr zpětné vazby od uživatelů + analytika od začátku. - zapiš si to pro další kola vývoje“.
- **Co:** mění rozhodnutí 22 (MVP bez analytiky). V dalších kolech mají všechny hry sítě od první verze: a) sběr zpětné vazby ve hře (krátký formulář nebo hodnocení v menu, bez účtu), b) analytiku událostí (návštěvy, tahy, odchody, D1/D7, reklama), aby šly měřit H4 a ekonomika.
- **Podmínky (vedoucí):** jen se souhlasem tam, kde ho zákon chce (UMP/ATT tok, souhlas při 2. návštěvě), bez osobních údajů, bez reklamního ID, data nejlépe na vlastním úložišti rodiny. Kontrola soukromí (rozhodnutí 18 bod 5) před ostrým vydáním platí dál. Volbu nástroje a místa pro data předloží Výzkum nebo vývojář s cenou; účet ani předplatné nezakládáme bez Vojty.
- **Dopad:** rozšíření `sit-sdk` o `feedback` a `analytics` → minor verze rozhraní podle 24 (zápis do ROZHODNUTI, kontraktní test). V Mirasky se přidá do kroku 4 spolu se slupkou sítě.

## 28. NÁVRH: rozhraní `notifications` v `sit-sdk` (18. 12., navrhl vývojář Mirasky, čeká na vedoucí)
- **Stav:** jen návrh. Rozhraní se nemění, dokud ho vedoucí nepotvrdí (24). Mirasky volá `sit.notifications?.…` volitelně, bez něj nic nedoručí.
- **Proč:** Mirasky DETAIL 11.5 a ROZHODNUTI hvězdárny 18. 12.: lokální upozornění (Obloha je připravená, Roj dnes v noci, Tmavá noc), nejvýš 1 denně, ticho 22–7, plánují se na 48 h dopředu při odchodu z appky. Plánování dělá hra (čistá funkce `hra/upozorneni.js`), doručení platforma.
- **Návrh (aditivní, minor → apiVersion 1.2.0, `profileSchema` beze změny):**
  - `sit.notifications.supported: boolean` – native (Capacitor Local Notifications): true; web: true jen v nainstalované PWA s Notification API (iOS 16.4+ z plochy); portály: false.
  - `sit.notifications.permission(): Promise<'granted'|'denied'|'prompt'>` – bez dialogu.
  - `sit.notifications.requestPermission(): Promise<'granted'|'denied'>` – systémový dialog; hra ho volá až po vlastní obrazovce.
  - `sit.notifications.schedule(list: {id: number, at: ISO string, title: string, body: string}[]): Promise<void>` – nahradí všechna dříve naplánovaná upozornění hry (idempotentní, volá se při pauze a otevření). Nejvýš 8 položek. SDK neposílá nic na server.
  - `sit.notifications.cancelAll(): Promise<void>`.
  - `sit.notifications.openSettings(): Promise<boolean>` – otevře systémové nastavení appky (native), na webu `false`.
  - událost `notification` `{id}` při otevření appky z upozornění (hra si podle ní nuluje počítadlo ignorovaných).
- **Web bez serveru:** PWA nemá plánované lokální notifikace (Notification Triggers API zrušeno), takže `schedule()` na webu jen uloží plán a doručí položku, jejíž čas uplynul, při příštím otevření nedoručí nic (ne zpětně). Skutečné doručení na webu by chtělo Web Push se serverem: mimo rozsah, rozhodne vedoucí.
- **Mock:** `supported` podle `?sit-upoz=1`, `schedule()` loguje do konzole a ukládá do `sit.notifications._plan` pro testy.
- **Dopad:** hry, které `notifications` nepoužijí, nic nepoznají. Kontraktní test: schedule nahrazuje, ne přidává; žádné volání sítě.
- **Rozhodne:** vedoucí; zapsal vývojář.

## 29. NÁVRH: rozhraní `analytics` a `feedback` v `sit-sdk` (18. 12. noc, navrhl vývojář Mirasky podle 27, čeká na vedoucí)
- **Stav:** návrh. Je v kódu jako apiVersion 1.3.0 (aditivní, minor podle 24), `profileSchema` beze změny. Hry, které nová rozhraní nepoužijí, nic nepoznají.
- **Proč:** rozhodnutí 27 (zpětná vazba a analytika od začátku) a PLAYBOOK. Rozhodnutí 22 tím v části „bez analytiky“ končí, kontrola soukromí (18) ale platí dál: **ven nic neodchází**.
- **`sit.analytics`:**
  - `enabled: boolean`: false v portálu (`mode: 'portal'`) a když hráč analytiku vypne;
  - `consent`: `granted`, `denied` nebo `unknown`: souhlas pro budoucí odeslání. Native podle UMP (stav `personalized` i `non-personalized` = tok proběhl, `granted`), portál `denied`, mock `granted`;
  - `transport: {enabled: false, endpoint}`: odesílání je vypnuté. `endpoint` je jen místo z `config.analytics.endpoint` a nic se nevolá. Zapne se až po volbě služby Vojtou a kontrole soukromí, a to novým rozhodnutím;
  - `event(název, data): boolean`: jen pevný seznam `visit`, `play`, `complete`, `leave`, `retention`, `mechanic`, `ad_offer`, `ad_watch`, `purchase`, `feedback`. Data smí obsahovat jen konečná čísla, true/false a krátké kódy `[a-z0-9_]{1,24}`, nejvýš 8 polí. Volný text, osobní údaje, ID zařízení ani reklamní ID tam nejsou. Čas je zaokrouhlený na minuty;
  - lokální fronta nejvýš 500 událostí (nejstarší odpadají) v úložišti hry;
  - `setEnabled(zap)`: vypnutí zároveň smaže frontu i ID instalace;
  - `clear()`: smaže frontu i náhodné ID instalace (16 hex, vzniká s první událostí);
  - `summary()`: `{count, byName, since, limit}`;
  - `export()`: `{game, apiVersion, installId, events}`.
- **`sit.feedback`** (funguje všude, i v portálu, protože je jen lokální):
  - `submit({rating, category, text})` (rating 1–5; category `like`, `annoy`, `idea` nebo null; text nejvýš 500 znaků): vrátí záznam, nebo `null` při neplatném hodnocení. Záznamů je nejvýš 50 a každý zapíše i událost `feedback` s hodnocením (bez textu);
  - `list()`, `clear()`;
  - `exportText({hlavicka})`: text pro rodinné testery, tedy zpětná vazba a souhrn analytiky, bez ID instalace;
  - `share({text, nazev, titulek})` → `shared`, `downloaded`, `cancelled` nebo `unavailable`: Web Share (soubor, nebo text), jinak stažení souboru. Žádný server.
- **Kontraktní test:** povrch a výčty v `test/pomocne/kontrakt.js`, `test/analytika.test.js` (čistá data, limit, smazání, vypnutí přežije restart, portál vypnutý, sdílení, žádné volání sítě) a test, že každý název je v tomto oddílu.
- **Dopad na hry a sourozence:** aditivní. Mirasky je první hra, která to používá (STAV hvězdárny „Zpětná vazba a analytika“). Ostatní hry mohou začít rovnou.
- **Rozhodne:** vedoucí, před ostrým vydáním Vojta (služba a endpoint, 27). Zapsal vývojář.

## 30. Potvrzení sit-sdk 1.2.0 a souhlas v Mirasky (19. 12. noc, rozhodla vedoucí)
- **Co:** návrh 28 (`notifications`) a `haptics` (impact, notification, selection; mimo native `null`) jsou přijaté jako minor verze 1.2.0. Na ně navazuje 1.3.0 (návrh 29 feedback/analytics), která je přijatá jen jako lokální, transport zůstává vypnutý až do rozhodnutí Vojty a kontroly soukromí (18).
- **Rozpor ROZHRANI 3.6 (UMP hned při startu) a Mirasky:** v Mirasky platí Vojtova odpověď „Na druhé session v appce“, tedy souhlas až ve 2. návštěvě. Uživatelský test kolo 2 navíc ukázal, že dialog uprostřed akce (tah, menu) je téměř důvod k opuštění. Souhlas se proto ukáže ve 2. návštěvě **až na obrazovce výsledku po dohraném kousku**, nikdy uprostřed tahu ani při otevření menu. „Odmítnout“ je na první úrovni vedle „Souhlasím“, pokud to UMP dovolí. ROZHRANI 3.6 dostane výjimku „hra smí odložit, sdk vyžádá před první reklamou“. V native se herní zástupce souhlasu vynechá a ukáže se jen skutečné UMP/ATT.
- **Před vydáním:** odebrat SCHEDULE_EXACT_ALARM (omezení Play), stačí nepřesné alarmy.
