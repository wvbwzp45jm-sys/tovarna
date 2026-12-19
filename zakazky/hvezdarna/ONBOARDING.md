# Mirasky · onboarding: prvních 10 minut, 2. a 3. návštěva

Designérka, 19. 12. Podklady: VYZKUM-ONBOARDING.md (8 doporučení), UZIVATELE.md kola 1–3, ROZHODNUTI.md (rytmus A, Karta jako odměna, varianta B, Poloha bez ptaní, Smaragd 2.2), Síť her ROZHODNUTI 28–30. Náčrty: `navrhy/onboarding/*.html` (rozcestník, karta „Onboarding“). Snímky 390 px tmavě: `snimky/onboarding/390-tmave-*.png`.

## 1. Zásady

1. **Hrát hned.** První spuštění otevře rovnou první kousek Berana. Úvodní obrazovka, výběr jazyka, přihlášení ani žádné dialogy nejsou. Poloha se nezjišťuje dialogem (ROZHODNUTI „Poloha bez ptaní“), takže v onboardingu je jediná žádost o povolení, a to o upozornění.
2. **Každá věc se ukáže, až ji hráč potřebuje.** Jedna nápověda je vždy jedna věta nahoře. Nezmizí s prvním dotykem, ale až po úspěšné akci, na kterou ukazuje (např. první spojení dvou hvězd). Když hráč 8 s nic nespojí, vrátí se. Za odbytou (`meta.videno`) se počítá, až když akce proběhla (kritika #12). Postupně se odhaluje:
   - počítadlo světla, až když světlo vznikne;
   - minimapa od 2. návštěvy;
   - posun a přiblížení oblohy, až když kousek přesahuje obrazovku (už teď `nove_gesta`);
   - hledání ve 3. návštěvě;
   - výměna světla, až když na ni hráč má.
3. **Žádné časové limity.** Nápovědy se objeví po nečinnosti, ale nic nevyprší a nic se neodpočítává. Odpočet ani čísla, která běží dolů, se neukazují. Čas dalšího kousku je jen údaj.
4. **Cíle a písmo.** Každý dotykový cíl má aspoň 44 × 44 pt (iOS) a 48 × 48 dp (Android); u přepínače je cílem celý řádek `.spinac`. Písmo je ze Smaragdu 2.2 v rem, takže roste se systémem. Šedý text má nejméně `--vel-s`. Ani při 200 % nesmí nápověda nebo list zakrýt hvězdu, ke které má hráč táhnout, ani právě dokreslené souhvězdí. Měření a pravidla jsou v oddílu 7.
5. **Omezit pohyb.** Přiblížení na dokreslené souhvězdí je při něm střih místo animace. Záře nepulzuje a duch prstu se nehýbe, je jen jako statická šipka.
6. **Prohrát nejde.** Tah odpouští: zvednutý prst, odbočka mimo hvězdu i nízká přesnost vždy pokračují dál. Nízká přesnost znamená jen méně světla, nikdy trest.

## 2. Upozornění a souhlas s reklamou: rozpor a sjednocení

| Zdroj | Co říká |
|---|---|
| Rešerše (doporučení 5) | O upozornění žádat po akci hráče ve 2.–3. návštěvě a ne ve stejné návštěvě jako souhlas s reklamou, takže ve 3. |
| ROZHODNUTI hvězdárny 18. 12. (uživatel „A, B, A“) | Žádost o upozornění je **b) po první dokončené návštěvě při „Dobrou noc“**. |
| Síť her 28 a 30 | `sit.notifications` (1.2.0); souhlas s reklamou (UMP/ATT) je **ve 2. návštěvě na výsledku po dohraném kousku**, nikdy uprostřed tahu. |

**Rozpor:** rešerše chce 3. návštěvu, platné rozhodnutí 1. návštěvu.

**Sjednocení (návrh):** rozhodnutí uživatele má přednost, proto zůstává 1. návštěva. Hlavní cíl rešerše se tím stejně splní:
- Každá žádost je v jiné návštěvě: upozornění v 1., reklama ve 2.
- Žádost o upozornění přijde až po hodnotě, kterou hráč zažil (celý Beran a odemčená karta), a po jeho vlastní akci (Dobrou noc).
- Když hráč v 1. návštěvě řekne „Teď ne“, nabídka se vrátí ve 3. návštěvě, jak chce rešerše. Bude to ale jen tichý přepínač v listu „Obloha počká“, bez vlastního okna, a bude naposledy. Pak už je volba jen v Nastavení.
- Ve 2. návštěvě se na upozornění neptáme nikdy.
- **Co je návštěva pro onboarding (kritika #3).** Hra dnes bere za novou návštěvu návrat po 15 min (`NOVA_NAVSTEVA_MIN`). Pro kroky onboardingu to nestačí: kdo po Dobrou noc otevře hru za 16 min, dostal by hned UMP/ATT. Proto se 2. a 3. návštěva onboardingu (`meta.obNavsteva`) počítá, jen když od konce předchozí uplynuly aspoň 4 h. Kratší návraty jsou běžné návštěvy hry: hraje se, ale kroky 2.x a 3.x se neukážou. Stejně je definovaný T6.
- Na webu bez PWA (`sit.notifications.supported === false`) se neptáme vůbec.

Rozpor je zapsaný v ROZHODNUTI („Onboarding: upozornění v 1. a 3. návštěvě“). Pokud vedoucí sjednocení nepřijme, mění se jen kroky 1.9 a 3.3.

## 3. Kroky

Sloupec „Měřený krok“ odkazuje na trychtýř v oddílu 4 (T1–T8). Klíče textů jsou z `texty/cs.json`; označení *nový* znamená nový klíč, *změna* změnu textu. Ostatních 18 jazyků dodá vývojář.

### 1. návštěva (prvních 10 minut)

Zásobník rytmu A má 3 kousky: Beran 1/2, Beran 2/2 a Býk 1/3.

| # | Spouštěč | Co hráč vidí | Text cs | Text en | Měřený krok |
|---|---|---|---|---|---|
| 1.1 | První spuštění, tedy neexistuje `meta` | Rovnou kousek Berana. První hvězda září, duch prstu jednou přejede k druhé hvězdě (při Omezit pohyb statická šipka). Nahoře nápověda. HUD ukazuje jen název a směr, bez světla a bez minimapy. Posun oblohy je zamčený do konce 1. kousku. Snímek 1. | `napoveda_tah` *změna*: „Veď prst od hvězdy ke hvězdě.“ | “Trace from star to star.” | **T1** spuštění |
| 1.2 | Dotek nebo tah mimo hvězdu v 1. kousku (dnes by tah posunul oblohu, UT kolo 2) | Obloha se nehne. Kolem první hvězdy se rozsvítí limetkový prstenec 26 px (cíl 64 px). | *nový* `napoveda_zacni`: „Začni na zářící hvězdě.“ | “Start on the glowing star.” | `mechanic` `minul` (jen počet) |
| 1.3 | Prst zvednutý uprostřed tahu | Spojené čáry zůstanou a prstenec je na poslední spojené hvězdě. Dole je jemné tlačítko „Stačí“ (dokončí kousek s tím, co je), nic nevyprší. Snímek 3. | `napoveda_pokracuj` *změna*: „Pokračuj od {hvezda}. Nikam to nespěchá.“ / `staci` „Stačí“ (beze změny) | “Carry on from {hvezda}. There’s no rush.” / “That’s enough” | – |
| 1.4 | 1. dokončený tah (kousek Beran 1/2) | Animace výsledku podle přesnosti. V HUD poprvé naskočí „46 světla“. Výsledkový list (jednou) vysvětlí hvězdičky i světlo. Hlavní tlačítko je Další kousek. Snímek 4. | *nový* `prvni_svetlo`: „Čím přesněji kreslíš, tím víc světla. Světlo se nekupuje za peníze.“ / *nový* `prvni_hvezdicky`: „Hvězdičky ukazují přesnost tahu.“ | “The more precisely you trace, the more light you get. Light can’t be bought with money.” / “Stars show how precise your trace was.” | **T2** 1. tah (`play`) |
| 1.5 | Poslední kousek Berana s přesností ≥ 0,40 | **Zvýraznění právě dokresleného** (oddíl 5). Mapa střihne nebo přiblíží na Berana, ten má záři, tlustou čáru a jmenovku. Zazní zvonek, a od přesnosti 0,7 i vibrace. List: „Hotovo: Beran“, řádek „Karta Berana · Odemčená“, hlavní tlačítko Otevřít kartu. Snímek 5. | *nový* `cele_titulek`: „Hotovo: {souhvezdi}“ (neutrální, bez rodu a pádu, kritika #1; dnešní `souhvezdi_cele` se rozdělí na titulek a řádek „+1 na tvé obloze“) / *nový* `karta_odemcena_radek`: „příběh, hvězdy a jiné kultury“ / *nový* `otevrit_kartu` „Otevřít kartu“ | “Done: {souhvezdi}” / “story, stars and other cultures” / “Open card” | **T3** 1. souhvězdí (`complete`), **T4** odemčená karta |
| 1.5b | Poslední kousek Berana pod 0,40 (varianta B) | Stejné zvýraznění, ale bez zvonku. List vysvětlí, co kartu odemkne. Hlavní tlačítko je „Nakreslit znovu a odemknout“ (jeden tah, bez světla, kdykoli), vedlejší Vybrat další. Snímek 5b. | *nový* `karta_zamcena_proc`: „Kartu odemkne tah aspoň na jednu hvězdičku. Zkusit to můžeš kdykoli, bez čekání.“ (bez jména, kritika #1) / `znovu_odemknout` (už je) | “A trace worth at least one star unlocks the card. Try any time, no waiting.” / “Trace again to unlock” | T3, `mechanic` `zamceno`; T4 až po úspěšném „Nakreslit znovu“ |
| 1.6 | Klepnutí na Otevřít kartu | Celá karta (příběh, nejjasnější hvězda, kultury). Zavření vrátí hráče na výsledek. | (texty karty) | – | **T5** 1. otevřená karta |
| 1.7 | Zavření karty | Výběr dalšího souhvězdí (3 návrhy, DETAIL 11.3). V 1. návštěvě je předvybraný Býk; hráč vybere jedním klepnutím. | `vyber_veta` (už je) | (už je) | – |
| 1.8 | Kousek Býk 1/3 hotový, zásobník je prázdný | List „Obloha počká“ s **přesným časem** dalšího kousku a celé oblohy, žádný odpočet. Hlavní tlačítko Dobrou noc. Snímek 6. | *nový* `pocka_titulek` „Obloha počká“ / *změna* `dalsi_kousek_ve`: „Další kousek {den} v {cas}.“ / *nový* `cela_obloha_ve`: „Celá obloha {den} v {cas}.“ ({den} = dnes / zítra / den v týdnu, kritika #4) / `dobrou_noc_veta` | “The sky will wait” / “Next piece {den} at {cas}.” / “Whole sky {den} at {cas}.” / “Stars keep coming even when you’re not playing.” | **T6** konec zásobníku (`leave` `zasobnik`) |
| 1.9 | Dobrou noc v 1. návštěvě, když `notifications.supported` a `permission() === 'prompt'` | Vlastní list s vysvětlením (Povolit / Teď ne). Teprve po Povolit přijde systémový dialog. Snímek 7. | `zadost_upoz_n` *změna*: „Mám ti dát vědět?“ / `zadost_upoz_veta` *změna*: „Nejvýš jednou denně, až bude obloha připravená. Nikdy mezi 22:00 a 7:00. Vypneš to v Nastavení.“ / `zadost_upoz_ano` *změna*: „Povolit upozornění“ / `ted_ne` (už je) | “Shall I let you know?” / “At most once a day, when the sky is ready. Never between 10 pm and 7 am. Turn it off in Settings.” / “Allow notifications” / “Not now” | `mechanic` `upoz_ano` / `upoz_ne` |

Prvních 10 minut tedy znamená asi 3 tahy (každý 20–60 s), kartu (1–3 min), výběr a dobrou noc. U pomalého hráče je to 6–10 minut, u rychlého 4.

### 2. návštěva

| # | Spouštěč | Co hráč vidí | Text cs | Text en | Měřený krok |
|---|---|---|---|---|---|
| 2.1 | Otevření s `stav.n ≥ 1` a aspoň 4 h od konce 1. návštěvy (oddíl 2) | Rovnou připravený kousek (Býk 2/3), bez mapy a bez souhrnu. Jednou nápověda. Poprvé se objeví minimapa vlevo nahoře. Snímek 8. | *nový* `vitej_zpatky`: „Vítej zpátky. Mezitím přibyly {n} kousky.“ (plurál podle jazyka) | “Welcome back. {n} new pieces arrived meanwhile.” | **T7** 2. návštěva (≥ 4 h) |
| 2.2 | Výsledek 1. kousku 2. návštěvy onboardingu (≥ 4 h, ne už po 15 min) | Souhlas s reklamou podle Síť her 30: v native jen UMP/ATT, na webu herní zástupce. Odmítnout je na první úrovni. Nikdy uprostřed tahu ani v menu. | (texty sit-sdk a UMP) | – | `ad_offer` (sit) |
| 2.3 | Na výsledku je `stav.svetlo ≥ cena` nejlevnější výměny, poprvé | Vedlejší tlačítko u výsledku, hlavní zůstává Další kousek. Vedle je jednou věta, že jde jen o herní světlo. Slovo „Koupit“ nikde. Snímek 9. | `koupit` *změna*: „Vyměnit za {cena} světla“ / *nový* `vymena_veta`: „Světlo se nekupuje za peníze.“ (kritika #5: platí i při Jasné noci a prémiových oblohách) | “Trade for {cena} light” / “Light can’t be bought with money.” | mimo trychtýř: `purchase` |
| 2.4 | Kousek přesahuje obrazovku nebo stupeň ≥ 3 | Až teď se odemkne posun a přiblížení, s nápovědou (už existuje). | `nove_gesta` | (už je) | – |
| 2.5 | Zásobník prázdný | Stejně jako 1.8: „Obloha počká“ a skutečný čas. Bez dotazu na upozornění. | jako 1.8 | jako 1.8 | `leave` |

### 3. návštěva

| # | Spouštěč | Co hráč vidí | Text cs | Text en | Měřený krok |
|---|---|---|---|---|---|
| 3.1 | Otevření mapy ve 3. návštěvě onboardingu (≥ 4 h od 2.) | Na mapě se poprvé ukáže lupa Hledat, s jednorázovou nápovědou. Hledání najde začátek jména bez háčků i lidová jména (Velký vůz → Velká medvědice). | *nový* `hledani_napoveda`: „Najdi, co znáš. Třeba Velký vůz.“ / `hledat_souhvezdi` | “Find one you know. Try the Big Dipper.” / “Search constellations” | – |

U 3.1 platí test (kritika #9): příklad v `hledani_napoveda` musí být v každém z 20 jazyků alias, který hledání v `aliasy.json` daného jazyka skutečně vrátí. Kde žádný lidový název není, příklad je úřední jméno souhvězdí, které hráč ještě nemá.
| 3.2 | Klepnutí na Hledat | List s polem a jednou větou o tom, co jde psát. Snímek 10. | *nový* `hledani_veta`: „Stačí začátek jména, i bez háčků. Najde i lidová jména.“ | “The start of a name is enough. Common names work too.” | **T8** otevření hledání |
| 3.3 | Zásobník prázdný, hráč v 1.9 řekl Teď ne a `permission()` je stále `prompt` | Poslední nabídka: přepínač v listu „Obloha počká“, bez vlastního okna. Systémový dialog až po zapnutí. Snímek 11. | *nový* `upoz_prepinac`: „Dej mi vědět, až bude obloha připravená“ / *nový* `upoz_naposledy`: „Nejvýš jednou denně, nikdy mezi 22:00 a 7:00. Víckrát se nezeptáme, najdeš to v Nastavení.“ | “Let me know when the sky is ready” / “At most once a day, never between 10 pm and 7 am. We won’t ask again, it’s in Settings.” | `mechanic` `upoz_ano3` |
| 3.4 | Kdykoli od 1. návštěvy | V menu je „Jak hrát“ (?), tedy nápovědy z 1.1–1.4 znovu, na jedné stránce. | `jak_hrat` (už je, „Jak hrát“) | (už je) | – |

## 4. Lokální trychtýř (8 kroků)

- Přes `sit.analytics` (Síť her 29): transport je vypnutý, data se drží jen v lokální frontě a vidět jsou přes `summary()` a export pro rodinné testery.
- Při prvním dosažení kroku k (1–8) se jednou zavolá `sit.analytics.event("mechanic", { kod: "onboarding", krok: k, min: <minut od instalace> })`. Které kroky už byly, drží `meta.ob`, bitová maska 8 bitů.
- Data jsou jen čísla a krátký kód, bez textu a bez ID.
- **Po vypnutí analytiky (kritika #11):** `meta.ob` se maže spolu s `sit.analytics.setEnabled(false)` a `clear()`. Čas instalace pro `min` je ve hře zvlášť (`meta.instalaceH` už existuje) a nemaže se. Po opětovném zapnutí se kroky měří znovu, ale jen ty, které teprve přijdou (T1–T3 se už nezopakují, to je v pořádku).
- **Výměna světla (kritika #10)** v trychtýři není, protože závisí na ekonomice. Měří ji `purchase`.

| Krok | Kdy |
|---|---|
| T1 spuštění | 1.1 |
| T2 1. tah | 1.4 |
| T3 1. dokončené souhvězdí | 1.5 i 1.5b |
| T4 1. odemčená karta | 1.5, nebo po 1.5b úspěšné „Nakreslit znovu“ |
| T5 1. otevřená karta | 1.6 |
| T6 konec zásobníku | 1.8 |
| T7 2. návštěva (≥ 4 h) | 2.1 |
| T8 otevření hledání | 3.2 |

Rozdíl T3 − T4 ukazuje hlavní riziko varianty B, tedy hráče u zamčené karty (kritika #8). K tomu `mechanic` `zamceno` s přesností. Test: každý krok nejvýš jednou, i po restartu; T1–T8 jdou v tomto pořadí.

## 5. Zvýraznění právě dokresleného souhvězdí (Android: „jen malá zelená čárka“)

Na emulátoru Androidu zůstala po dokončení Kasiopeja na celé mapě jako tenká čára 2 px mezi 87 jinými. Návrh, předvedený v náčrtu (`obloha.js`, `o.cerstve`, snímky 5 a 5b):

1. **Kamera:** mapa se po dokončení otevře přiblížená na souhvězdí (×2,2, střed souhvězdí ve 40 % výšky nad listem). Přiblížení trvá 600 ms, při Omezit pohyb je to střih.
2. **Záře:** limetkový radiální přechod pod souhvězdím, 28 % → 0, poloměr nejméně 58 px. Nepulzuje.
3. **Čára** má 4 px místo 2. Hvězdy souhvězdí mají poloměr 4,5 px a plný jas.
4. **Jmenovka** je pilulka pod souhvězdím: `--vel-m` 600, pozadí nebe 85 %, limetkový okraj 1,5 px. Jde o obsah plátna, ne komponentu.
5. **Trvání:** zvýraznění zůstává, dokud hráč nezačne další kousek. Při dalším otevření mapy ve stejné návštěvě zůstává jen čára 3 px, bez záře.
6. Platí pro každé dokončení, nejen v onboardingu.

Je třeba ověřit na emulátoru znovu (Z2), u Kasiopeji i u malého souhvězdí, například u Šípu.

## 6. Jazyky a RTL

- Nových klíčů je 15 a změněných 7 (napoveda_tah, napoveda_pokracuj, dalsi_kousek_za → dalsi_kousek_ve, zadost_upoz_n, zadost_upoz_veta, zadost_upoz_ano, koupit). Česky a anglicky jsou výše, dalších 18 jazyků dodá vývojář. Rodilí mluvčí je zkontrolují podle data/preklady/KONTROLA.md.
- Časy se formátují přes `Intl.DateTimeFormat(jazyk, {hour, minute})`, takže 12/24 h i číslice v ar, hi a th jsou podle jazyka. `{den}` je „dnes“, „zítra“ (přes `Intl.RelativeTimeFormat` s `numeric: "auto"`), nebo den v týdnu (`weekday: "long"`). Text ve 1.8 je celá věta se `{den}` a `{cas}`, ne skládaný z kousků. V češtině je „v {cas}“, ne „ve“.
- Nové texty nemají zástupné jméno, které by potřebovalo rod nebo pád (kritika #1). Jméno souhvězdí je jen za dvojtečkou („Hotovo: {souhvezdi}“) nebo v titulku listu.
- U RTL (ar) se list zrcadlí sám (`inset-inline`). Nápověda nahoře je na střed a prstenec ani duch prstu nemají směr. Šipka ducha při Omezit pohyb ukazuje k cílové hvězdě, ne „doprava“.
- Nejdelší texty (de, ru, fr) se vejdou do 2 řádků nápovědy při 320 px a 100 % písma. Při 200 % nápověda zalamuje a list roluje.
- Plurál „{n} kousky“ jde přes `Intl.PluralRules`, jako už je.

## 7. Měření náčrtů

Měřeno v iframe vlastní záložky, 12 stránek:

| Velikost | Písmo | Výsledek |
|---|---|---|
| 390 × 844 a 320 × 568 | 100 % | Nic nepřetéká, text nejméně 14 px. Tlačítka v listu mají 44 px, „Menu“ 44 × 44. |
| 390 × 844 | 200 % | Tlačítka 47 px, nic nepřetéká. List na snímku 5 začíná na 231 px a **zakrývá Berana** (snímek `390-tmave-5-beran-pismo200.png`). Řádek se štítkem „Odemčená“ se zúží na 4 slova na řádek. |
| 320 × 568 | 200 % | Napoprvé list přetekl nahoru (top −14 až −121 px, bez rolování). Opraveno v náčrtu: list má `max-height: calc(100dvh − 88px)` a roluje, top je teď 80 px. |

Z toho plynou pravidla pro hru (kritika #2):

1. List výsledku má vždy nejvýš `100dvh − 88px` a roluje.
2. Když list zabere víc než 45 % výšky, otevře se sbalený: titulek, hvězdičky a hlavní tlačítko, zbytek je po vytažení. Kamera mapy pak centruje čerstvé souhvězdí do volného pruhu nad listem, ne na 40 % výšky.
3. Řádek se štítkem při velkém písmu zalamuje štítek pod text (`flex-wrap`).
4. Titulek HUD smí mít 2 řádky, nezkracuje se na „Tvá o…“.
5. Nápověda nahoře při 200 % končí na 178 px. Stopa kousku začíná nejvýš na 30 % výšky pod ní, tedy na 1. tahu se nepřekrývá.

**48 dp na Androidu (kritika #7):** Smaragd má `--dotyk` 44 px, takže tlačítka v listu a „Menu“ mají při 100 % jen 44, tedy pod 48 dp. To platí pro Stačí, Teď ne, Vyměnit, lupu Hledat i Menu. Ve hře to nejde opravit bez odchylky od DS. **Návrh pro relaci Design systém** (nic neměním): v appce na Androidu `--dotyk: 48px`, nebo neviditelné rozšíření cíle o 2 px na každou stranu (`::after`, inset −2px) u `.tlacitko` a `.ikonove`. Do schválení platí 44 a na Androidu je to známá odchylka od zadání.

- Přepínač ve snímku 11 má samotný vstup 50 × 30, ale cílem je celý řádek `.spinac` (≥ 44), jako v DS.
- `kontrola.py onboarding`: bez nálezů.

## 8. Smaragd

**Odchylka žádná, jeden návrh:** 48 dp na Androidu (oddíl 7), jen pro relaci Design systém. Použité komponenty jsou list, tlačítka, `.spinac`, `.pole`, štítek `ok`, HUD a nápověda (vše ze Smaragdu 2.2 nebo už schválených výjimek Mirasky). Hvězdičky jsou vlastní symbol hry `#hvezda` v index.html, ne ikona Smaragdu (ve Smaragdu je `hvezda` od 1.7 odložená; kritika #6). Náčrt bere stejný tvar z `ikony-navrh.svg`. Záře a jmenovka čerstvého souhvězdí jsou obsah plátna, stejně jako popisky mapy.

## 9. Odhad (vývojář)

| Část | Dní |
|---|---|
| Klíče a texty cs/en, 18 dalších jazyků | 0,5 |
| 1.1–1.3: kratší nápověda, prstenec, zámek posunu v 1. kousku, „Nikam to nespěchá“ | 0,5 |
| 1.4: světlo v HUD až po 1. tahu, jednorázové vysvětlení světla a hvězdiček | 0,5 |
| Zvýraznění čerstvého souhvězdí (kamera, záře, jmenovka, Omezit pohyb) v mapa.js a ověření na Androidu | 1 |
| 1.8, 1.9 a 3.3: „Obloha počká“ se skutečným časem (Intl), list upozornění, druhá nabídka ve 3. návštěvě | 0,75 |
| 2.1 a 3.1: vítej zpátky, minimapa od 2. návštěvy, odhalení hledání | 0,25 |
| Trychtýř T1–T8, `meta.ob` s analytikou, návštěva onboardingu ≥ 4 h a testy | 0,75 |
| Velké písmo: sbalený list výsledku, kamera do volného pruhu, zalamování štítku a HUD | 0,5 |
| Test aliasů z `hledani_napoveda` ve 20 jazycích | 0,25 |
| Testy prohlížečem (390, 720; cs, ar, ja; 200 % písma), opravy | 1 |
| **Celkem** | **6** |

Na straně designu je vše hotové, další den by stál jen případný druhý návrh po rozhodnutí vedoucí.

## 10. Kritika (19. 12.) a jak je zapracovaná

| # | Váha | Připomínka | Kde |
|---|---|---|---|
| 1 | 1 | Rod a pád „{souhvezdi} je celý“, „Kartu {souhvezdi_2}“ | Neutrální věty: 1.5, 1.5b, oddíl 6. Náčrty a snímky 5 a 5b. |
| 2 | 1 | 200 % písma neměřeno | Oddíl 7 (měření, snímek při 200 %, 5 pravidel), oprava rolování listu v náčrtu. |
| 3 | 2 | Návštěva po 15 min | Oddíl 2 (návštěva onboardingu ≥ 4 h), 2.1, 2.2, 3.1, T7. |
| 4 | 2 | Čas bez dne, „ve“ | 1.8 `{den} v {cas}`, oddíl 6. Snímky 6 a 11. |
| 5 | 2 | „Nic neplatíš“ | „Světlo se nekupuje za peníze.“ v 1.4 a 2.3. Snímky 4 a 9. |
| 6 | 2 | `#hvezda` není ve 2.1 | Oddíl 8. |
| 7 | 2 | 48 dp | Oddíl 7: změřeno 44, návrh pro relaci DS. |
| 8 | 2 | T3 míchá 1.5 a 1.5b | Trychtýř: T3 dokončené, T4 odemčená karta, `zamceno`. |
| 9 | 2 | „Velký vůz“ ve 20 jazycích | Test pod tabulkou 3. návštěvy. |
| 10 | 3 | T8 výměna mimo trychtýř | Výměna vyřazená, trychtýř T1–T8 nově (8 kroků). |
| 11 | 3 | `meta.ob` po vypnutí analytiky | Oddíl 4. |
| 12 | 3 | Nápověda mizí dotykem | Zásada 2. |
