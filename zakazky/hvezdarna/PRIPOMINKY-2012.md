# Vojtovy připomínky 20. 12. večer: rozklad velkých úkolů

Vojta: „Větší úkoly pak naplánuj s výzkumnou továrnou, rozlož to.“ Drobnosti (body 2–6, 8, 9) jsou hotové v 5fa568b.

## Doslova
- **1** „Jak se ti hraje - je potřeba to pak navázat na hodnocení ve storech, žádné zůstane jen v telefonu.“
- **7** „Nebula je hodně slabá a easy mechanika. Je potřeba fakt vyzkoumat lepší mechaniky, vzít si příklad z jiných her.“
- **10** „Pořád je za mě dost zmatené pro uživatele to s těmi 30 minutami apod. kdy ten uživatel nemůže podle mě chápat, proč má čekat a na co vlastně čeká. Víc tohle otestuj s personama. A přidej aspoň další tři (rozdílné) hráče. A každého hráče chci 2x, jen s trochu jinou mentalitou, fakt jen lehce. Na konci teda bude 12 syntetických hráčů, 6 různých druhů, kdy se každý druh řeší 2 s lehce odlišnou charakteristikou.“
- **11** „Pořád je hodně zmatená práce se světlem, moc nechápu co si za to kupuju, kde si to kupuju. Když kliknu na světlo, měl bych dostat obchod, kde si mohu kupovat věci za světlo.“
- **12** „V každé kartě souhvězdí bude po prvním bloku reklamní prvek (programatic Ad) 320x50. Pak bude po každém druhém bloku.“

## Rozklad
| Krok | Kdo | Co vznikne | Závisí na |
|---|---|---|---|
| V1 Hráči | Výzkum | 6 druhů × 2 lehce odlišné mentality = 12 person, aspoň 3 druhy nové | – |
| V2 Test čekání a světla | Výzkum | všech 12 hraje verzi 5fa568b. Co si myslí, že se děje při čekání, na co čekají, co je světlo, co a kde se za něj kupuje. Doslovné odpovědi, počet z 12, kdo pochopil | V1 |
| V3 Návrh čekání | Výzkum | 2–3 varianty včetně „bez čekání“, s příkladem z jiných her; na 12 hráčích, doporučení | V2 |
| V4 Návrh obchodu za světlo | Výzkum + Design | co se kupuje, proč to hráč chce, ceny, jedno místo a jméno; klikací náhled po klepnutí na světlo | V2 |
| V5 Mechaniky místo slabé Mlhoviny | Výzkum | rešerše her, aspoň 3 hratelné nápady s rostoucí obtížností, test na 12 hráčích; navazuje na noc 1:44 | V1 |
| R | Vojta | vybere z V3, V4 a V5 | V3–V5 |
| T1 Reklama na kartě | Továrna | bod 12, jen testovací reklamy | start |
| T2 Hodnocení v obchodech | Továrna | bod 1 | T1 |
| T3 Stavba čekání a obchodu | Továrna | podle R | R |
| T4 Stavba mechaniky | Továrna | podle R | R |

## T1 Reklama na kartě (pro vývojáře)
- Místa: po 1. bloku, pak po každém druhém (po 3., 5., …). Rozměr 320 × 50, vždy předem rezervovaný, aby obsah neposkakoval; s odstupem od tlačítek kvůli omylem klepnutým reklamám.
- Napřed ověřit: banner `@capacitor-community/admob` 9.1 je podle známého chování nativní vrstva ukotvená k okraji, ne prvek v rolující stránce. Zjistit v jeho kódu, zda jde umístit do karty a kolik bannerů naráz dovolí; jinak vlastní nativní prvek, který se posouvá se stránkou. Ověřit pravidla AdMob pro víc bannerů na jedné obrazovce.
- Platí dál: první návštěva bez reklam, reklamy až po souhlasu (pravidlo 30), bez souhlasu nebo signálu se místo nevykreslí. Jen testovací ID, žádný účet se nezakládá.
- Web: místo jen v náhledu jako atrapa.

## T2 Hodnocení v obchodech (pro vývojáře)
- iOS: systémové okno hodnocení a řádek vedoucí na stránku recenze. Android: Play In-App Review a stránka v Google Play.
- Pravidla obchodů ověřit v jejich dokumentaci. Neptat se napřed na spokojenost a neposílat do obchodu jen spokojené. Proto vlastní hvězdičky ve hře nahradit přímo obchodem, vzkaz vývojářům nechat zvlášť.
- Odkaz potřebuje ID appky v obchodech, které ještě není. Do té doby stav „po vydání“ a řádek skrytý, ať nic nezůstane jen v telefonu.

### T1 zjištění (Továrna, 20. 12.)
- Plugin `@capacitor-community/admob` 9.1.0 (kód v node_modules): `showBanner` má jen `adSize`, `position` (TOP_CENTER / CENTER / BOTTOM_CENTER) a `margin`. Banner je nativní vrstva nad WebView ukotvená k okraji obrazovky (iOS: subview root view controlleru s konstantami k safe area; Android: RelativeLayout v CoordinatorLayout s gravitací). Nejde ho vložit do místa v rolující stránce a neposouvá se s ní.
- Naráz umí jen 1 banner: iOS drží jeden `bannerView` a před novým starý odebere (tag 2743243288699), Android stejně s jedním `mAdView`. Tři místa na kartě tedy pluginem nejdou.
- Pravidla AdMob: pevný limit bannerů na obrazovku není. Platí zákaz „víc reklam než obsahu“ (posuzuje se i přes několik obrazovek po sobě), zákaz plovoucího banneru přes obsah a odstup od klikacích prvků. Podle neoficiálních rad z fóra Googlu je rolující banner v pořádku, ale ne mnoho na jedné stránce. Před vydáním to ještě ověřit u podpory AdMob. Zdroje: support.google.com/admob/answer/6128877, support.google.com/publisherpolicies/answer/11169917, groups.google.com/g/google-admob-ads-sdk/c/mzwLnmvkCgQ.
- Hotové: pevná místa 320 × 50 v kartě (po 1., 3., 5. bloku, nikdy za posledním). Platí od 2. návštěvy a jen po souhlasu, jinak se místo nevloží. Zamčená karta je bez reklamy. Odstup od tlačítek je 32 px okraje. V náhledu a debug buildu je atrapa „Ad 320×50“. Ostrá cesta volá `sit.ads.banner.show({misto, sirka, vyska, placement})`. Když vrátí false nebo chybu, místo zmizí.
- Pro skutečné bannery v kartě je potřeba vlastní nativní prvek: kus Swiftu a Kotlinu, který vytvoří `BannerView`/`AdView` pro každé místo a posouvá ho podle polohy místa ve WebView. Druhá možnost je fork pluginu s více bannery a polohou v px. K tomu adaptér `sit.ads.banner` v sit-sdk.
- Otázka pro Vojtu: hráč s koupeným balíčkem reklamy zatím vidí. Má to tak zůstat?
