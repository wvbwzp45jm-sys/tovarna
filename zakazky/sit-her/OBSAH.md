# Obsah: Síť her (platforma)

Fáze 1 · produkťák · 18. 12. 2026 · podle ZADANI.md (B0 schválena 18. 12. 7:13) a ROZHODNUTI.md 1–19. Rozhraní sdk je v ROZHRANI.md, rozhodnutí v ROZHODNUTI.md (20 Bridge vs. vlastní adaptéry, 22 analytika, 23 kill kritérium sdk, 24 zmrazení). Upraveno po kritikovi F1.

**Co je produkt:** `sit-sdk` (knihovna, kterou hra vloží) a k ní **sdílená slupka** sítě: několik obrazovek okolo hry (souhlas, nastavení, jazyk, Další hry, profil a přenos). Scénu, úvod, menu a HUD má každá hra svoje (šablona Hra). Slupka je v sdk, aby ji každá hra nestavěla znovu; vzhled bere z tokenů hry (větev `studio`), aby appky nevypadaly jako jedna šablona (Apple 4.3, ZADANI Rizika).

**Módy:** `portal` (CrazyGames, GameDistribution, GameMonetize), `native` (Android a iOS přes Capacitor), `mock` (vývoj a testy, `?test=1`). `web` jen jako rozhraní (odloženo, V1).

## 1. Hlavní úkoly a kritéria

Seřazeno podle četnosti. Kritérium je to, čím brána B4/B5 úkol ověří. „Klepnutí“ se počítá od úvodní obrazovky hry.

### Hráč na portálu (CrazyGames, GameDistribution, GameMonetize)
| # | Úkol | Kritérium ověření |
|---|---|---|
| P1 | **hrát hned, bez otázek** | od dokončení načtení k první hratelné scéně 0 dialogů sítě (souhlas řeší portál); `loading_done` hlášen portálu; test v QA nástroji každého portálu |
| P2 | **dostat odměnu za dobrovolnou reklamu** | tlačítko odměny je vidět jen při `ads.isAvailable('rewarded')`; po `watched` odměna, po `skipped` a `unavailable` žádná a hra pokračuje do 1 s; během reklamy hra stojí a je ztlumená (automatický test v `mock` se všemi 3 výsledky + ručně v QA nástroji CrazyGames a GameDistribution) |
| P3 | **vrátit se a pokračovat** | postup přežije zavření záložky; na CrazyGames u přihlášeného hráče i jiné zařízení (data modul); test: uložit, obnovit stránku, stav stejný |
| P4 | **hrát ve svém jazyce** | jazyk převzatý z portálu (CrazyGames `systemInfo.locale`) nebo prohlížeče; změna v Nastavení nejvýš 2 klepnutí; 20 jazyků bez přetečení na 320 × 568 (kontrola v `kontroly/`) |
| P5 | **ztlumit zvuk** | respektuje `muteAudio` portálu; vlastní přepínač nejvýš 2 klepnutí |

V portal módu **nic navíc**: žádné odkazy ven, Další hry, vlastní profil, přenos ani sběr údajů (ZADANI, úkol 2). Totéž ověří test: v `portal` módu je `promo.isSupported`, `user.canTransfer` a `capabilities.externalLinks` false.

### Hráč v mobilní appce sítě (Android i iOS)
| # | Úkol | Kritérium ověření |
|---|---|---|
| N1 | **zahrát si chvilku, i offline** | studený start → hratelná scéna; bez sítě hra jede, reklama vrací `unavailable` bez chyby na obrazovce (test v režimu letadlo na skutečném zařízení, PB2) |
| N2 | **rozhodnout o souhlasu a pak už neotravovat** | při prvním startu v EHP/UK/CH formulář UMP, na iOS pak systémový dotaz ATT (pořadí UMP → ATT); při dalších startech 0 dialogů; odmítnutí nezastaví hru; ověřit s UMP debug geografií EEA i mimo EEA |
| N3 | **změnit souhlas nebo si přečíst zásady** | Nastavení → Soukromí a reklama (2 klepnutí) otevře `showPrivacyOptionsForm`, když to UMP vyžaduje; odkaz na zásady na Firebase `*.web.app` |
| N4 | **dostat odměnu za dobrovolnou reklamu** | jako P2, s testovacími reklamami AdMob; interstitial nikdy při startu ani před první scénou (Google Ads policy), hra rozhoduje, kde (Hvězdárna interstitial nemá) |
| N5 | **hrát ve svém jazyce** | jazyk z `Device.getLanguageCode()`, jinak angličtina; ruční změna 2 klepnutí; arabština zprava doleva; žádné chybějící glyfy v CJK, AR, HI, TH (snímky 20 jazyků) |
| N6 | **najít další hru sítě** | Další hry nejvýš 2 klepnutí; seznam označený jako propagace; vlastní appka v něm není; klepnutí otevře listing v obchodě a **odkaz nese parametry kampaně** (Android `referrer`, iOS `ct`; test čte odeslanou URL); offline seznam vidět, otevření hlásí „Potřebuješ internet“. Podíl promo vs. organických instalací ukáže až konzole po vydání, do přijetí stavby se nepočítá |

### Hráč, který přechází mezi hrami sítě a přenáší profil
| # | Úkol | Kritérium ověření |
|---|---|---|
| X1 | **otevřít druhou hru sítě a být „ten samý hráč“** (stejné zařízení) | druhá appka při prvním startu převezme přezdívku, avatar a nastavení (jazyk, zvuk, haptika) bez klepnutí: Android přes podpisový provider, iOS přes App Group; test se 2 appkami na skutečném Androidu i iPhonu (kritérium M2 v ZADANI). Android jde hned (testovací mini hra + Hvězdárna), **iPhone až s placeným Apple účtem** (App Group, POTREBY-VOJTA #3) |
| X2 | **přenést postup hry na jiný telefon** (i Android ↔ iOS) | Profil → Přenést: QR a „Sdílet kód“; v nové instalaci Profil → Načíst: sken QR nebo vložit kód; výsledek `ok / neplatný / starší / jiná hra`; postup po přenosu shodný (porovnání `save` před a po) |
| X3 | **vědět, že je přenos bezpečný** | před přepsáním existujícího postupu potvrzení s náhledem (co se přepíše) a „Vrátit“ v toastu 5 s |

Mezi hrami se nepřenáší postup jiné hry ani odměny: **žádné odměny za instalaci nebo hraní jiné appky** (Apple 3.2.2, ZADANI úkol 2). Sdílí se jen identita sítě (přezdívka, avatar) a nastavení.

### Vývojář hry (Továrna) na `sit-sdk`
| # | Úkol | Kritérium ověření |
|---|---|---|
| V0 | **ověřit jádro M2 bez Hvězdárny** (pojistka B0) | testovací mini hra (`~/kod/sit/testovaci-hra`, 1 obrazovka, 1 tlačítko odměny, uložení čísla) běží jako 2 appky na Androidu: UMP s debug geografií EEA, testovací reklama AdMob se 3 výsledky, uložení přežije restart, X1 mezi oběma appkami; na iOS totéž po #3 v POTREBY. Hotovo dřív, než se jádro napojí na Hvězdárnu |
| V1 | **napojit novou hru** | ≤ 1 den od prázdné hry po běh v `mock` i `portal` (cíl ZADANI). **Měří se až u 2. hry sítě** (u pilotu se sdk teprve staví); třetí hra > 2 dny = kill kritérium → zjednodušit sdk nebo ubrat portál (ROZHODNUTI 23) |
| V2 | **vyzkoušet bez portálů a účtů** | `?test=1&sit-mod=mock&sit-reklama=watched|skipped|unavailable` nasimuluje portál, reklamu, offline a jazyk; `kontroly/` projde bez sítě |
| V3 | **jedním buildem na všechny portály** | stejný zip pro CrazyGames, GameDistribution a GameMonetize, mód podle domény při běhu (ZADANI M1); ověřeno nahráním do QA nástrojů |
| V4 | **přidat nebo opravit text ve 20 jazycích** | texty jen v `texty/<jazyk>.json`; kontrola hlásí chybějící klíč, delší než rozpočet `_max`, chybějící glyf; 0 textů v kódu (grep v kontrole) |
| V5 | **vydat hru jako novou appku** | jedna konfigurace `sit.appka.json` (id balíčku, jméno, AdMob ID, App Group, podpisový klíč z úložiště mimo git); podepsaný AAB a archiv iOS jedním skriptem; ~2,5 dne na appku (H12) |
| V6 | **přidat hru do Další hry** | jeden záznam v `sit-katalog.json` (id, jména ve 20 jazycích, ikona, odkazy obchodů); kontrola, že každá appka má katalog stejné verze |
| V7 | **splnit pravidla obchodů jednou** | privacy manifest, Data safety a App Privacy z jedné tabulky v sdk (oddíl 4); kontrola nahrání do App Store Connect bez varování (kritérium M2) |

## 2. Inventura (informace a akce)

Důležitost: A = bez toho nejde vydat, B = hlavní úkol, C = doplněk. Četnost u hráče.

| Položka | Zdroj dat | Kdo | Jak často | Důl. | Kde (obrazovka / API) |
|---|---|---|---|---|---|
| načítání a start hry | hra; hlášení portálu | hráč, portál | každé sezení | A | Hra úvod · `events` |
| pauza a ztlumení při reklamě | adaptér (portál / AdMob) | hráč | při reklamě | A | `events.on('pause')` |
| reklama za odměnu | portál / AdMob | hráč | 0–3× za sezení | B | herní scéna · `ads.show('rewarded')` |
| interstitial na přechodu | portál / AdMob | hráč | podle hry | C | hra · `ads.show('interstitial')` |
| souhlas EHP (UMP) | UMP formulář Google | hráč native | 1× + změna | A | systémový formulář · `consent` |
| ATT dotaz (iOS) | systém | hráč iOS | 1× | A | systémový dotaz · `consent` |
| změna souhlasu | UMP | hráč native | vzácně | A | Nastavení → Soukromí a reklama |
| zásady soukromí | Firebase `*.web.app` | hráč native | vzácně | A | Nastavení → odkaz (jen native) |
| jazyk | portál / zařízení / volba | hráč | 1× + změna | B | Nastavení → Jazyk · `i18n` |
| zvuk, hudba, haptika | volba | hráč | vzácně | B | Nastavení |
| postup hry | hra | hráč | průběžně | A | `save` |
| přezdívka a avatar | hráč (místně) / CrazyGames účet | hráč | 1× + změna | C | Profil |
| automatické převzetí profilu | sourozenec na zařízení | hráč native | 1× na appku | B | `user` (bez obrazovky, jen toast „Vítej zpět, …“) |
| přenos kódem / QR | hráč | hráč native | vzácně | B | Profil → Přenést / Načíst |
| Další hry | `sit-katalog.json` v binárce | hráč native | občas | B | Další hry (Seznam) · `promo` |
| karta Další hry ve výsledku | katalog | hráč native | nejvýš 1× denně | C | výsledek hry · `promo.shouldShowCard()` + `promo.list()` |
| události (start, scéna, konec kola) | hra | portál (jeho hooky), testy Továrny; **Výzkum je v MVP nedostane** (22) | každé sezení | B | `events.emit` (oddíl 4.4) |
| instalace organické / promo, D1, D7 | Play Console, App Store Connect, Install Referrer | Výzkum | měsíčně | B | mimo appku |
| texty 20 jazyků | `texty/*.json` | vývojář | při změně | A | `kontroly/` |
| konfigurace appky | `sit.appka.json` | vývojář | 1× na appku | A | build |
| jméno a odkazy hry v katalogu | `sit-katalog.json` | vývojář | 1× na appku | B | build |
| privacy manifest, Data safety, App Privacy | tabulka sdk | vývojář | 1× + změna SDK | A | build, konzole obchodů |
| „Hraješ“ u her v Dalších hrách | sourozenec na zařízení | hráč native | občas | C | Další hry |

**Vyřazeno nebo odloženo:**
- odměny a odznaky napříč hrami (riziko Apple 3.2.2 a Google, sit-her ROZBOR 9.1); vrátit se k tomu jen s výslovným pravidlem obchodu;
- žebříčky a odznaky Play Games / Game Center (ROZBOR 9.2: jen doplněk, pilot je nepoužije, P4 „nestavět API, které pilot nepoužije“);
- vlastní pre-prompt před ATT (další obrazovka, Apple zakazuje pobídky; ATT souhlas 35–38 % stejně nízký); znovu jen po datech;
- bannery (Hvězdárna je nepoužije, Smaragd šablona Hra: bez rolování a s minimem rušení);
- AdMob house ads (vyžadují Google Ads účet; karta Další hry stačí, ZADANI „doplněk“);
- přihlášení CrazyGames z naší výzvy (`showAuthPrompt`): CrazyGames nechce, aby byla hlavní výzvou; čteme jen přihlášeného hráče;
- katalog her na webu, CMP pro web (s webem, V1);
- přenos postupu mezi různými hrami (nedává smysl, přenáší se identita).

## 3. Mapa obrazovek

Obrazovky slupky jsou společné, každá má šablonu Smaragdu a jeden hlavní úkol. Herní obrazovky má hra (šablona Hra), sdk do nich dává jen vstupy.

| Obrazovka | Šablona | Hlavní úkol | Módy | Cesta od úvodu |
|---|---|---|---|---|
| Úvod hry (hry, ne sdk) | Hra · úvod | hrát (N1, P1) | vše | 0 |
| Herní scéna + nabídka odměny | Hra · HUD | dostat odměnu (P2, N4) | vše | 1 |
| Výsledek kola + nejvýš 1 karta Další hry | Hra · výsledek | hrát znovu | vše (karta jen native) | v toku hry |
| Nastavení | Formulář | ztlumit, změnit jazyk, změnit souhlas (P4, P5, N3, N5) | vše; „Soukromí a reklama“ a zásady jen native | 1 (ikona v rohu úvodu) |
| Jazyk | Seznam (20 řádků, aktuální první) | vybrat jazyk | vše | 2 |
| Další hry | Seznam, hlavička „Naše další hry“ + štítek „Propagace“ | najít další hru (N6) | native | 1 (obrysové tlačítko na úvodu nebo volba menu) |
| Profil | Detail | být ten samý hráč (X1); přezdívka, avatar | native; na CrazyGames jen jméno účtu v Nastavení | 1 (ikona v rohu úvodu) |
| Přenést postup | Formulář: QR + Sdílet kód | přenést na jiný telefon (X2) | native | 2 |
| Načíst postup | Formulář: Skenovat / Vložit kód, náhled, Potvrdit | přijmout postup (X2, X3) | native | 2 |
| Stavy: offline, reklama nedostupná, neplatný kód, prázdný katalog | Stav (nebo toast) | vysvětlit a pokračovat | vše | — |
| UMP formulář, ATT dotaz | systémové | rozhodnout o souhlasu (N2) | native | při startu |

Navigace: úvod hry nese nejvýš 2 ikonové akce v rozích (Nastavení, Profil) a 1 obrysovou „Další hry“ (native); menu pauzy má nejvýš 4 volby (Pokračovat, Nastavení, Další hry, Odejít). Každý hlavní úkol hráče je do 2 klepnutí (B1). Návrh vzhledu dělá designér ve fázi 2.

## 4. Co se ukazuje a co se ukládá

### 4.1 Profil sítě (jen native)
| Pole | Příklad | Kde je uložené | Sdílí se | Osobní údaj? |
|---|---|---|---|---|
| `id` profilu | náhodné UUID v4 | Preferences + App Group / provider | se sourozenci na zařízení, v kódu přenosu | pseudonymní ID, nikam se neodesílá |
| přezdívka | „Noční pozorovatel 4821“ (vygenerovaná, lze přepsat, max 24 znaků) | totéž | totéž | jen pokud ji hráč napíše jako jméno; v textu: „nepiš sem své jméno“ |
| avatar | 1 z 12 ikon | totéž | totéž | ne |
| nastavení | jazyk, zvuk, hudba, haptika | totéž | se sourozenci | ne |
| `hry` | seznam id appek sítě, které profil zná | totéž | se sourozenci | ne |

Na portálech profil nemáme: CrazyGames dává jméno přihlášeného hráče (`getUser`), jinde host. Nic z toho neukládáme mimo portál.

### 4.2 Postup hry
- `save` po hrách (jmenný prostor = id hry), JSON, cíl ≤ 50 kB (víc nepotřebuje žádná hra v trychtýři; ověřit limit CrazyGames data modulu při stavbě).
- Kde: CrazyGames data modul (u hosta sám padá do localStorage), GameDistribution a GameMonetize localStorage, native `@capacitor/preferences` (ne localStorage, ten iOS WebView umí smazat).
- Přenos: kód obsahuje `{verze, hra, profil, save, čas, kontrolní součet}`, zkomprimovaný, jako QR (do ~2 kB) a text. Není šifrovaný ani podepsaný klíčem (bez serveru nemá smysl); součet chrání jen proti překlepu.

### 4.3 Souhlasy
- Neukládáme je sami. UMP si drží TC string (`IABTCF_*` v UserDefaults / SharedPreferences), ATT drží systém, portály své. sdk jen čte stav pro `consent.status` a pro rozhodnutí, zda reklama smí být personalizovaná.
- Souhlas se **nesdílí** mezi appkami (je vázaný na appku a AdMob ID).
- Věk: appky 13+, mimo Families; žádná věková brána. `tagForUnderAgeOfConsent` a `tagForChildDirectedTreatment` false (ZADANI 13+), nastavitelné v konfiguraci, kdyby právní kontrola chtěla jinak.

### 4.4 Události (analytika)
- `events.emit()` má pevný seznam: `loading_start`, `loading_done`, `gameplay_start`, `gameplay_stop`, `round_end`, `happy`, `promo_open`, `transfer_export`, `transfer_import`.
- **Portal:** jen převod na hooky portálu (CrazyGames `loadingStart/Stop`, `gameplayStart/Stop`, `happytime`); GameDistribution a GameMonetize nic. Nic vlastního se neodesílá (portal mód).
- **Native:** v MVP nic neodchází ze zařízení. Instalace, D1 a D7 z Play Console a App Store Connect, promo vs. organické z parametrů kampaně v odkazech Dalších her (Install Referrer, App Store kampaňový token). Lokálně se počítají souhrny pro test (`?test=1`).
- **Rozhodnuto 22:** MVP bez analytiky, měří se jen konzole obchodů a portálů a testy; k analytice se vrátíme po právní kontrole před ostrým vydáním. Dopad: úkol 4 ZADANI (Výzkum čte analytiku) a H4 (podíl hráčů, kteří spustí druhou hru) v MVP změřit nejdou; mechaniky Hvězdárny jen testy (ROZHODNUTI 22, dopad).

## 5. Jazyky (top 20, i18n)

Seznam převzat z Hvězdárny (PREDAVKA-HVEZDARNA 4b, SOUHVEZDI 3), aby pilot a sdk měly jeden:
**EN, ZH-Hans, ZH-Hant, ES, PT-BR, FR, DE, JA, KO, RU, IT, TR, AR, HI, ID, TH, VI, PL, NL, CS.** Záložní jazyk EN.

- Texty mimo kód: `texty/<jazyk>.json` hry a `sit-texty/<jazyk>.json` slupky (~40 klíčů). Množná čísla přes `Intl.PluralRules`, čísla a data přes `Intl.NumberFormat` / `DateTimeFormat` podle jazyka (čeština dál s úzkou mezerou podle Smaragdu).
- Volba: ruční volba > uložená > portál (`systemInfo.locale`) / zařízení > prohlížeč > EN. Mapování regionálních kódů (`pt-PT` → PT-BR, `zh-HK/TW` → ZH-Hant).
- RTL: AR přepne `dir="rtl"` na slupce; hra řeší vlastní scénu (Hvězdárna: tah zrcadlit ne, texty ano).
- **Písma:** Bricolage Grotesque nemá CJK, arabské písmo, dévanágarí ani thajštinu (ani azbuku, ověřit). Návrh: pro tyto jazyky systémové písmo (`system-ui`, Noto na Androidu, San Francisco / PingFang / Geeza na iOS), nic nestahovat. **Je to odchylka od Smaragdu (písmo) → k posouzení správci DS před fází 2**, nemění se v zakázce.
- Kontrola v `kontroly/` (rozšíření je úkol stavby): chybějící klíč, délka nad `_max`, chybějící glyf (render do canvasu a porovnání s „tofu“), přetečení na 320 × 568 ve 20 jazycích (snímky).
- Listingy obchodů (20 jazyků × 2 obchody × appka) nejsou v sdk, jen šablona textů a generátor snímků (V5).

## 6. Soukromí: co sbíráme, ATT, UMP

**My (Továrna, Vojta):** nic na server (žádný server). Na zařízení: profil, postup, nastavení (4.1, 4.2).

**AdMob v appkách (Google jako třetí strana):** reklamní ID (AAID, IDFA jen po ATT), IP adresa, informace o zařízení, interakce s reklamou, diagnostika. Z toho:
| Formulář | Co vyplnit (návrh, ověří se při stavbě a v právní kontrole) |
|---|---|
| Google Data safety | podle návodu Google k Data safety pro Google Mobile Ads SDK: sbírá a sdílí ID zařízení nebo jiná ID, interakce v appce, diagnostika, přibližná poloha (z IP); účel reklama a analytika poskytovatele; šifrováno při přenosu. Mazání: **naše** data (profil, postup) jsou jen v zařízení a zmizí se smazáním appky; data, která dostal AdMob, spravuje Google podle svých zásad (odkaz v našich zásadách), smazáním appky nemizí |
| Apple App Privacy | stejné kategorie jako Data safety (podle návodu Google pro App Store): Identifiers (Device ID), Usage Data (Advertising Data, Product Interaction), Diagnostics, **Location: Coarse Location** (z IP, AdMob); „Used to track you“ Device ID a Advertising Data |
| Privacy manifest (`PrivacyInfo.xcprivacy`) | naše appka: `NSPrivacyTracking` true (kvůli AdMob s IDFA) **a k tomu `NSPrivacyTrackingDomains`** (domény sledování podle manifestu Google Mobile Ads SDK; bez ATT je iOS blokuje), `NSPrivacyCollectedDataTypes` shodné s App Privacy, důvod pro UserDefaults (`CA92.1`, u App Group `1C8F.1`); AdMob SDK a plugin pro sken QR nesou svůj manifest, ověřit při nahrání |
| Plugin pro sken QR | další nativní závislost (kamera, např. ML Kit barcode scanning, vybere vývojář): zapsat do tabulky štítků (obraz z kamery se nikam neposílá; ověřit, zda ML Kit sám nesbírá diagnostiku → pak do Data safety a App Privacy), `NSCameraUsageDescription` ve 20 jazycích, Android oprávnění `CAMERA` za běhu |
| Info.plist | `GADApplicationIdentifier`, `SKAdNetworkItems`, `NSUserTrackingUsageDescription` (20 jazyků, `InfoPlist.strings`), `NSCameraUsageDescription` (jen sken QR) |

**Pořadí při startu (native):** `consent.requestInfo` (UMP, každý start) → když je potřeba, `showConsentForm` → na iOS při stavu `notDetermined` `requestTrackingAuthorization` → přednačtení odměnové reklamy a událost `ads-ready`. Hra se spustí bez čekání na hráčovo rozhodnutí o souhlasu (limit 5 s jen na síť a SDK, ROZHRANI 3.1). Bez souhlasu reklamy nepersonalizované, hra jede dál. Kamera jen na klepnutí „Skenovat“.

**Portály:** souhlas a sběr řeší SDK portálu; my v portal módu nic nesbíráme. GameDistribution posílá `SDK_GDPR_*` události, sdk je jen předá do `consent.status`.

**Právní kontrola** (Vojta s Minie) před ostrým vydáním (D18); uzavřený test jen s testovacími reklamami AdMob.

## 7. Křížová propagace „Další hry“ (podle rozhodnutí 15)

Vojta 18. 12.: síť roste dál i při slabých číslech a **hry se navzájem podporují** (D15). Proto je karta v každé appce od první verze, ale jako doplněk, ne katalog (Apple 3.2.1(i), ZADANI úkol 2):
- **Jen native.** Na portálech nic (portal mód), na webu až s webem.
- **Zdroj:** `sit-katalog.json` přibalený do binárky (funguje offline); později volitelně stejný soubor z Firebase `*.web.app` jako data (ne kód, Apple 2.5.2). Vlastní appka se vyřadí, appky jiné platformy taky.
- **Kde:** obrazovka Další hry (z úvodu a menu) a nejvýš 1 karta na výsledku kola, nejvýš 1× denně. Nikdy při startu, v pauze kvůli reklamě ani jako celoobrazovková výzva.
- **Označení:** nadpis „Naše další hry“ a štítek „Propagace“ (Google: menu do obchodu musí být označené, ROZBOR 9.1).
- **Akce:** otevře listing v obchodě (Android `market://details?id=…&referrer=utm_source%3Dsit%26utm_campaign%3D<appka>`, iOS `https://apps.apple.com/app/id…?ct=<appka>`). Žádná tichá instalace, přesměrování ani odměna.
- **Hraješ:** u appek, které profil zná (4.1 `hry`), štítek „Hraješ“, řazené na konec.
- **Na začátku sítě** (1 appka) je katalog prázdný: obrazovka a tlačítko se skryjí (`promo.isSupported` je false, dokud katalog nemá jinou appku), žádná prázdná karta.
- Měření: `promo_open` lokálně, instalace přes parametry kampaně v konzolích (4.4). Očekávání ~2,5 % instalací (ROZBOR 9.3), není to motor růstu.

## 8. Otevřené pro další fáze
1. Písma pro CJK/AR/HI/TH a azbuku: správce DS (oddíl 5).
2. Analytika: rozhodnuto 22 (MVP bez ní), návrat po právní kontrole.
3. Vzhled slupky v různých hrách (aby appky nevypadaly jako šablona, 4.3): designér ve fázi 2, varianty se liší strukturou (PB8).
4. Limit velikosti CrazyGames data modulu a detekce domén portálů: ověřit v prvním týdnu stavby (ROZHRANI, rizika).
5. Předpona balíčků sítě pro akci `SIT_APP` (ROZHRANI 3.5) podle jména vývojáře v Play.
