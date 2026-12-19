# Výzkum: ikona Mirasky: Constellation Idle (19. 12. 2026)

Návrhy jsou v `navrhy/ikona/`. Na každý koncept připadá `X-ikona.svg`, `X-mono.svg`, `X-1024.png` a `X-512.png`, srovnání je v `prehled.png`. Všechna PNG jsou neprůhledná (ověřeno přes `%[opaque]` = True). Jde o validační koncepty, finální ikonu dělá Továrna.

## Konkurence, klišé a volné místo
Ikony jsem prošla v Google Play (vyhledávání „constellation game“, „connect the stars“, „star idle“, „night sky relaxing game“, „constellation puzzle“) a přes iTunes Search API.
- **Velcí hráči:** Auralux (fialová planeta + nápis), Star Walk 2 (Velký vůz z bílých bodů, hory), Constellation Map (žluté 5cípé hvězdy spojené čarou), Flutter Starlight (zelená můra na tmavém, 1M+), Night Light (srpek měsíce jako žárovka).
- **Nové puzzle hry:** Starline (tenká klikatá čára s oranžovým koncovým bodem na tmavém tyrkysu), Lumira (tyrkysové body a čáry, oranžový kroužek), Galaxy a StarSign (zlaté jiskry a čáry, kometa), Constellation – Star Puzzle a Constellation Catcher (souhvězdí s nápisem).
- **Klišé:** tmavě modrá nebo fialová obloha, zlatá 5cípá hvězda, „schéma“ z tenkých čar a bodů (má ho asi polovina ikon), srpek měsíce jako symbol spánku, kometa a nápis přes ikonu.
- **Volné místo:** smaragdovou na noční modré nemá nikdo. Chybí také gesto prstu (silný tah místo tenkého schématu) a motiv „vlastní obloha z domova“.

Zdroje: https://play.google.com/store/search?q=constellation%20game&c=apps&gl=US&hl=en · https://itunes.apple.com/search?term=constellation+game&entity=software&limit=15 · https://www.pocketgamer.biz/research-finds-that-app-icon-optimization-can-boost-user-numbers-by-up-to-25 · https://splitmetrics.com/?p=18702 · https://splitmetrics.com/cases/ciliz-improves-conversion-with-splitmetrics-agency/ (čisté pozadí přineslo +26 %, Nanobit +18 %, Ciliz +19 %; čísla pocházejí od prodejců A/B testů).

## Pravidla platforem
- **iOS 26:** vrstvená ikona z Icon Composeru (pozadí a 1–3 vrstvy popředí, Liquid Glass) ve variantách výchozí, tmavá, čirá a tónovaná. Systém sám ořízne rohy a přidá sklo, takže dodáváme plochý čtverec 1024 bez průhlednosti. **Před finálem to ověřit v aktuálním HIG** (https://developer.apple.com/videos/play/wwdc2025/220, https://developer.apple.com/icon-composer/).
- **Android:** adaptivní ikona má 108 × 108 dp, přičemž bezpečná zóna je kruh 66 dp uprostřed (asi 61 %). Maska může být kruh, squircle a další tvary. Od Androidu 13 potřebuje i monochromní vrstvu pro tematické ikony (https://developer.android.com/develop/ui/views/launch/icon_design_adaptive).
- **Google Play:** 512 × 512 PNG, 32bit, do 1 MB, bez stínu a bez zaoblení (https://developer.android.com/distribute/google-play/resources/icon-design-specifications).
- **Pro všechny tři koncepty platí:** jeden hlavní tvar, žádný text, žádná 5cípá ani zlatá hvězda a žádný měsíc. Podklad je `--noc` #121A2A a klíčový obsah leží v kruhu 61 %. Mimo tento kruh přesahuje jen dekor: začátek tahu u A a rohy parapetu u B, oba stále uvnitř kruhové masky (67 %).

## Tři koncepty
| | **A · Tah prstu** | **B · Okno do vlastní oblohy** | **C · Zavřené oko a sen** |
|---|---|---|---|
| Motiv | silný oblouk zleva dole doprava nahoru, ke konci se zužuje a končí krémovou hvězdou s kroužkem dotyku (bříško prstu); na začátku tahu je tlumená hvězda a vpravo dole čeká další | klenuté okno se světlým rámem a jemnými příčkami, v něm 3 smaragdové hvězdy spojené čarou, dole teplý parapet (sodíková lampa ze Studia) | spodní víčko s řasami, nad ním malé souhvězdí ze 3 krémových bodů jako myšlenka před spaním |
| Tokeny | `--noc`, `--oci`, `--oci-zariva`, `--text` Studia #EEE6D3, `--srst-svetla` | `--noc`, `--plocha-2` Studia #222E46, `--linka` Studia #2C3852, `--srst-svetla`, `--sodik`, `--oci-zariva`, tmavá `--hlavni` #5BD38E | `--noc`, `--oci-zariva`, #EEE6D3, `--srst-svetla` (čáry na 70 %) |
| Proč se liší | místo schématu gesto, tlustý a hladký oblouk (ne lomená čára jako u Starline), smaragd místo zlaté, kroužek dotyku místo komety | jediný tvar oblouku okna, mezi ikonami plnými hvězd ho nikdo nemá | spánek bez srpku měsíce |
| Při 29 px | zelený oblouk s jasným bodem v kroužku, čte se nejlépe | světlý oblouk s oranžovou linkou, souhvězdí uvnitř splývá | zelený „úsměv“ s řasami a 3 tečky, čitelné |
| Mono | plný tah, kroužek a hvězda drží i ve 29 px | obrys okna, parapet a body, čitelné | nejtenčí z trojice, ve 29 px na hraně |

Všechny tři jsou od sebe na první pohled odlišné: A je diagonála s bodem, B svislý oblouk na vodorovné lince, C vodorovná křivka s tečkami nad ní. V řádku výsledků hledání (64 px) vedle tří generických ikon (modrá se zlatou hvězdou, srpkem a tenkým schématem, všechny jsem kreslila sama) vyčnívají všechny tři hlavně díky barvě.

## Doporučení
**A · Tah prstu.** Přímo ukazuje jádro hry (táhneš prstem po hvězdách), nejlépe se čte při 29 px a v mono a nejvíc se vzdaluje klišé. Je také nejjednodušší rozložit do vrstev Icon Composeru: pozadí, tah, hvězda s kroužkem. B dává silnější příběh („tvoje obloha z okna“), ale při malé velikosti se ztrácí obsah okna. C je nejslabší ve 29 px a v mono.

## Rizika
- **Odchylka od Smaragdu:** README (Větve značky) říká, že ikona her ze Studia bere znak, tedy kočku na sodíkově oranžové. Ikona bez kočky je proto odchylka. Je potřeba ji nejdřív probrat v relaci Design systém a dát Vojtovi ke schválení, stejně jako výjimky O-x.
- **Podobnost s cizími ikonami:** před finálem projet vybraný koncept zpětným hledáním obrázků (Google Lens, TinEye). U A hlídat tvar „r“, otazník, kometu a logo Starline, u B klenbu, náhrobek a zvon, u C loga spánkových appek se zavřeným okem.
- **Tmavá plocha:** na tapetě s barvou #121A2A ikona splyne s okolím. Na iOS to řeší tmavá varianta, na Androidu maska. Zvážit o odstín světlejší podklad (`--plocha` Studia #1A2438), pokud to schválí relace Design systém.
- **Kontrola:** PNG jsou vykreslená vnitřním SVG rendererem ImageMagicku (Chrome headless v sandboxu nešel spustit) a vypadají správně. Finál vyexportovat z Icon Composeru nebo Figmy.
- **A/B test:** vybraný koncept ověřit přes Store listing experiments na Google Play a Product Page Optimization na App Store, nejlépe proti B.

## Co zbývá designérce Továrny
1. **iOS:** v Icon Composeru rozložit koncept do vrstev (pozadí `--noc`, tah, hvězda s kroužkem), nastavit Liquid Glass a připravit varianty výchozí, tmavá, čirá a tónovaná (pro tónovanou slouží `X-mono.svg`).
2. **Android adaptivní:** připravit `ic_launcher_background` (plná `--noc`) a `ic_launcher_foreground` 108 dp s obsahem v 66 dp, k tomu `monochrome` z `X-mono.svg`. Ověřit na kruhové masce, squircle a v tematickém režimu na zařízení.
3. **Ikona upozornění Androidu:** bílá silueta 24 dp, zjednodušená (u A jen tah a hvězda bez kroužku).
4. **Splash:** nahradit zástupnou kočku (STAV.md) motivem ikony na `--noc`, iOS LaunchScreen a Android 12+ SplashScreen API (ikona v kruhu 240/160 dp).
5. **Store:** Play 512 (`X-512.png`), App Store 1024 bez alfa kanálu (`X-1024.png`), zpětné hledání obrázků a A/B test.

## Volba Vojty (19. 12.)
Vojta: „B okno“. Další krok: odchylka „ikona hry bez kočky Studia“ jde do relace Design systém a ke schválení Vojtovi. Pro designérku: u B na 29 px splývá souhvězdí v okně, proto zjednodušit na 3 větší hvězdy a silnější rám.

## Finál B (19. 12., Smaragd 2.3.1)
Soubory jsou v `navrhy/ikona/final/` a vytváří je `navrhy/nastroje/ikona_final.py`.

**Úpravy proti b-ikona:**
- největší hvězda je 4cípá jiskra r 104, dvě hvězdy jsou body r 46 (dřív 3 stejné kruhy);
- čára 32, rám okna 56 místo 40, parapet o 8 px širší;
- bez příček;
- čára souhvězdí `--oci` #2FB565 (v b-ikona už byla, #5BD38E tam nebyl);
- bez písma.

**Výstupy:**

| Platforma | Soubory | Poznámka |
|---|---|---|
| iOS | `ios-ikona.svg` a `-1024.png` (8 bit, bez alfa) | výchozí |
| | `ios-tmava` | pozadí tmavé `--pozadi` #0E1418, sklo okna Studio `--plocha-2` |
| | `ios-tonovana` | mono na průhledné ploše, tón dodá systém. Mono je vlastní kresba: body o 8 menší, čára 24. |
| | vrstvy `ios-vrstva-1-pozadi`, `-2-okno`, `-3-souhvezdi` | pro Icon Composer |
| Android | `ic_launcher.xml` (adaptive-icon) | |
| | `ic_launcher_foreground.xml` a `ic_launcher_monochrome.xml` | VectorDrawable 108 dp, obsah zmenšený na 0,86, rohy parapetu v kruhu 66 dp |
| | `ic_launcher_background.xml` | `--noc` |
| | `android-*-432.png` | |
| Play | `play-512.png` | |
| Splash | `splash-ikona` | Android 12+, obsah v kruhu 2/3 |
| | `splash-znacka.svg` | branding 200 × 80 dp, znak Minie |
| | `splash-ios.png` 1170 × 2532, `splash-android.png` 1236 × 2745 | motiv na `--noc`, motiv na polovinu šířky, malá kočka 40 bodů dole jako značka vydavatele |

**Náhled:** `nahled.html` a `nahled-velikosti.png` ukazují velikosti 180, 48 a 29 na světlé #FFFFFF a tmavé #0E1418 ploše, kruhovou masku a mono.

**Kontrola `/impeccable` proti Smaragdu** (inline, bez launcheru):
- **Barvy:** všechny hex jsou tokeny: `--noc`, `--pozadi` tmavá, Studio `--plocha-2` a `--linka`, `--srst-svetla`, `--sodik`, `--oci`, `--oci-zariva`, Studio `--text`; ve znaku `--srst`, `--text` a `--tlapky`. Android monochrome je #FFFFFF, protože barvu systém ignoruje.
- **Text:** v ikoně ani ve splashi není písmo.
- **Hlavní tvar:** je jeden, klenba na lince.
- **29 px:** čte se okno, oranžová linka a 3 zelené body. Souhvězdí už nesplývá.
- **Mono:** obrys, linka a body jsou čitelné i ve 29.
- **Znak Minie** je jen na splashi, ne v ikoně (README › Ikona hry do obchodu).
- **Riziko:** tmavá varianta na tmavé tapetě splývá okrajem (viz Rizika výše), okno ale zůstává vidět.

**Ještě zbývá:**
- vrstvy projít v Icon Composeru (Liquid Glass) a na zařízení (kruh, squircle, tematický režim);
- zpětné hledání obrázků;
- ikona upozornění 24 dp.

**Kritika** (6 připomínek), co se změnilo:
1. 3 stejné kruhy připomínaly symbol Sdílet nebo molekulu. Teď je jedna jiskra a dva body: na 29 px se čte hvězda v okně. Test na 2–3 lidech bez kontextu zbývá do UT.
2. Příčky na malých velikostech nepracovaly, proto jsou pryč.
3. Tmavá varianta má světlejší sklo (`--plocha-2`). Na zařízení ji ještě ověří Icon Composer.
4. Mono má vlastní kresbu.
5. Splash má motiv na polovinu šířky. Barva nebe hry místo `--noc` je otázka pro vývojáře, až se ukáže přechod do scény.
6. Ikona bere tokeny Studia a navíc jen tmavé `--pozadi` u tmavé varianty iOS. Barvu tmavé ikony určuje systém, ne větev.
