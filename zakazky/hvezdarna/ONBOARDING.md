# Mirasky · onboarding: prvních 10 minut, 2. a 3. návštěva

Designérka, 19. 12. Podklady: VYZKUM-ONBOARDING.md (8 doporučení), UZIVATELE.md kola 1–3, ROZHODNUTI.md (rytmus A, Karta jako odměna, varianta B, Poloha bez ptaní, Smaragd 2.2), Síť her ROZHODNUTI 28–30. Náčrty: `navrhy/onboarding/*.html` (rozcestník, karta „Onboarding“). Snímky 390 px tmavě: `snimky/onboarding/390-tmave-*.png`.

## 1. Zásady

1. **Hrát hned.** První spuštění otevře rovnou první kousek Berana. Úvodní obrazovka, výběr jazyka, přihlášení ani žádné dialogy nejsou. Poloha se nezjišťuje dialogem (ROZHODNUTI „Poloha bez ptaní“), takže v onboardingu je jediná žádost o povolení, a to o upozornění.
2. **Každá věc se ukáže, až ji hráč potřebuje.** Jedna nápověda je vždy jedna věta nahoře a zmizí s prvním dotykem. Každá se ukáže jednou (`meta.videno`). Postupně se odhaluje:
   - počítadlo světla, až když světlo vznikne;
   - minimapa od 2. návštěvy;
   - posun a přiblížení oblohy, až když kousek přesahuje obrazovku (už teď `nove_gesta`);
   - hledání ve 3. návštěvě;
   - výměna světla, až když na ni hráč má.
3. **Žádné časové limity.** Nápovědy se objeví po nečinnosti, ale nic nevyprší a nic se neodpočítává. Odpočet ani čísla, která běží dolů, se neukazují. Čas dalšího kousku je jen údaj.
4. **Cíle a písmo.** Každý dotykový cíl má aspoň 44 × 44 pt (iOS) a 48 × 48 dp (Android); u přepínače je cílem celý řádek `.spinac`. Písmo je ze Smaragdu 2.2 v rem, takže roste se systémem. Šedý text má nejméně `--vel-s`. Ani při 200 % nesmí nápověda nebo list zakrýt hvězdu, ke které má hráč táhnout (nápověda je nahoře pod HUD, list dole).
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
| 1.4 | 1. dokončený tah (kousek Beran 1/2) | Animace výsledku podle přesnosti. V HUD poprvé naskočí „46 světla“. Výsledkový list (jednou) vysvětlí hvězdičky i světlo. Hlavní tlačítko je Další kousek. Snímek 4. | *nový* `prvni_svetlo`: „Čím přesněji kreslíš, tím víc světla. Za světlo se nic neplatí, jen se hraje.“ / *nový* `prvni_hvezdicky`: „Hvězdičky ukazují přesnost tahu.“ | “The more precisely you trace, the more light you get. Light is never paid for, it’s just for play.” / “Stars show how precise your trace was.” | **T2** 1. tah (`play`) |
| 1.5 | Poslední kousek Berana s přesností ≥ 0,40 | **Zvýraznění právě dokresleného** (oddíl 5). Mapa střihne nebo přiblíží na Berana, ten má záři, tlustou čáru a jmenovku. Zazní zvonek, a od přesnosti 0,7 i vibrace. List: „Beran je celý“, řádek „Karta Berana · Odemčená“, hlavní tlačítko Otevřít kartu. Snímek 5. | *nový* `cele_titulek`: „{souhvezdi} je celý.“ (dnes `souhvezdi_cele` „Hotovo: {souhvezdi} · +1 na tvé obloze“, ten zůstane jako druhý řádek; rod přes překlad celé věty) / *nový* `karta_odemcena_radek`: „příběh, hvězdy a jiné kultury“ / *nový* `otevrit_kartu` „Otevřít kartu“ | “{souhvezdi} is complete.” / “story, stars and other cultures” / “Open card” | **T3** 1. souhvězdí (`complete`) |
| 1.5b | Poslední kousek Berana pod 0,40 (varianta B) | Stejné zvýraznění, ale bez zvonku. List vysvětlí, co kartu odemkne. Hlavní tlačítko je „Nakreslit znovu a odemknout“ (jeden tah, bez světla, kdykoli), vedlejší Vybrat další. Snímek 5b. | *nový* `karta_zamcena_proc`: „Kartu {souhvezdi_2} odemkne tah aspoň na jednu hvězdičku. Zkusit to můžeš kdykoli, bez čekání.“ / `znovu_odemknout` (už je) | “A trace worth at least one star unlocks the {souhvezdi} card. Try any time, no waiting.” / “Trace again to unlock” | T3 (bez T4) |
| 1.6 | Klepnutí na Otevřít kartu | Celá karta (příběh, nejjasnější hvězda, kultury). Zavření vrátí hráče na výsledek. | (texty karty) | – | **T4** 1. karta |
| 1.7 | Zavření karty | Výběr dalšího souhvězdí (3 návrhy, DETAIL 11.3). V 1. návštěvě je předvybraný Býk; hráč vybere jedním klepnutím. | `vyber_veta` (už je) | (už je) | – |
| 1.8 | Kousek Býk 1/3 hotový, zásobník je prázdný | List „Obloha počká“ s **přesným časem** dalšího kousku a celé oblohy, žádný odpočet. Hlavní tlačítko Dobrou noc. Snímek 6. | *nový* `pocka_titulek` „Obloha počká“ / *změna* `dalsi_kousek_ve`: „Další kousek bude ve {cas}.“ / *nový* `cela_obloha_ve`: „Celá obloha bude připravená ve {cas}.“ / `dobrou_noc_veta` | “The sky will wait” / “Next piece at {cas}.” / “The whole sky will be ready at {cas}.” / “Stars keep coming even when you’re not playing.” | **T5** konec zásobníku (`leave` `zasobnik`) |
| 1.9 | Dobrou noc v 1. návštěvě, když `notifications.supported` a `permission() === 'prompt'` | Vlastní list s vysvětlením (Povolit / Teď ne). Teprve po Povolit přijde systémový dialog. Snímek 7. | `zadost_upoz_n` *změna*: „Mám ti dát vědět?“ / `zadost_upoz_veta` *změna*: „Nejvýš jednou denně, až bude obloha připravená. Nikdy mezi 22:00 a 7:00. Vypneš to v Nastavení.“ / `zadost_upoz_ano` *změna*: „Povolit upozornění“ / `ted_ne` (už je) | “Shall I let you know?” / “At most once a day, when the sky is ready. Never between 10 pm and 7 am. Turn it off in Settings.” / “Allow notifications” / “Not now” | `mechanic` `upoz_ano` / `upoz_ne` |

Prvních 10 minut tedy znamená asi 3 tahy (každý 20–60 s), kartu (1–3 min), výběr a dobrou noc. U pomalého hráče je to 6–10 minut, u rychlého 4.

### 2. návštěva

| # | Spouštěč | Co hráč vidí | Text cs | Text en | Měřený krok |
|---|---|---|---|---|---|
| 2.1 | Otevření s `stav.n ≥ 1` a nová návštěva | Rovnou připravený kousek (Býk 2/3), bez mapy a bez souhrnu. Jednou nápověda. Poprvé se objeví minimapa vlevo nahoře. Snímek 8. | *nový* `vitej_zpatky`: „Vítej zpátky. Mezitím přibyly {n} kousky.“ (plurál podle jazyka) | “Welcome back. {n} new pieces arrived meanwhile.” | **T6** 2. návštěva (`visit` n=2) |
| 2.2 | Výsledek 1. kousku 2. návštěvy | Souhlas s reklamou podle Síť her 30: v native jen UMP/ATT, na webu herní zástupce. Odmítnout je na první úrovni. Nikdy uprostřed tahu ani v menu. | (texty sit-sdk a UMP) | – | `ad_offer` (sit) |
| 2.3 | Na výsledku je `stav.svetlo ≥ cena` nejlevnější výměny, poprvé | Vedlejší tlačítko u výsledku, hlavní zůstává Další kousek. Vedle je jednou věta, že jde jen o herní světlo. Slovo „Koupit“ nikde. Snímek 9. | `koupit` *změna*: „Vyměnit za {cena} světla“ / *nový* `vymena_veta`: „Světlo se jen hraje, nic neplatíš.“ | “Trade for {cena} light” / “Light is just for play, you never pay.” | **T8** 1. výměna (`purchase`), pokud k ní dojde |
| 2.4 | Kousek přesahuje obrazovku nebo stupeň ≥ 3 | Až teď se odemkne posun a přiblížení, s nápovědou (už existuje). | `nove_gesta` | (už je) | – |
| 2.5 | Zásobník prázdný | Stejně jako 1.8: „Obloha počká“ a skutečný čas. Bez dotazu na upozornění. | jako 1.8 | jako 1.8 | `leave` |

### 3. návštěva

| # | Spouštěč | Co hráč vidí | Text cs | Text en | Měřený krok |
|---|---|---|---|---|---|
| 3.1 | Otevření mapy ve 3. návštěvě | Na mapě se poprvé ukáže lupa Hledat, s jednorázovou nápovědou. Hledání najde začátek jména bez háčků i lidová jména (Velký vůz → Velká medvědice). | *nový* `hledani_napoveda`: „Najdi, co znáš. Třeba Velký vůz.“ / `hledat_souhvezdi` | “Find one you know. Try the Big Dipper.” / “Search constellations” | – |
| 3.2 | Klepnutí na Hledat | List s polem a jednou větou o tom, co jde psát. Snímek 10. | *nový* `hledani_veta`: „Stačí začátek jména, i bez háčků. Najde i lidová jména.“ | “The start of a name is enough. Common names work too.” | **T7** otevření hledání |
| 3.3 | Zásobník prázdný, hráč v 1.9 řekl Teď ne a `permission()` je stále `prompt` | Poslední nabídka: přepínač v listu „Obloha počká“, bez vlastního okna. Systémový dialog až po zapnutí. Snímek 11. | *nový* `upoz_prepinac`: „Dej mi vědět, až bude obloha připravená“ / *nový* `upoz_naposledy`: „Nejvýš jednou denně, nikdy mezi 22:00 a 7:00. Víckrát se nezeptáme, najdeš to v Nastavení.“ | “Let me know when the sky is ready” / “At most once a day, never between 10 pm and 7 am. We won’t ask again, it’s in Settings.” | `mechanic` `upoz_ano3` |
| 3.4 | Kdykoli od 1. návštěvy | V menu je „Jak hrát“ (?), tedy nápovědy z 1.1–1.4 znovu, na jedné stránce. | `jak_hrat` (už je, „Jak hrát“) | (už je) | – |

## 4. Lokální trychtýř (8 kroků)

- Přes `sit.analytics` (Síť her 29): transport je vypnutý, data se drží jen v lokální frontě a vidět jsou přes `summary()` a export pro rodinné testery.
- Při prvním dosažení kroku k (1–8) se jednou zavolá `sit.analytics.event("mechanic", { kod: "onboarding", krok: k, min: <minut od instalace> })`. Které kroky už byly, drží `meta.ob`, bitová maska 8 bitů.
- Data jsou jen čísla a krátký kód, bez textu a bez ID.

| Krok | Kdy |
|---|---|
| T1 spuštění | 1.1 |
| T2 1. tah | 1.4 |
| T3 1. správné souhvězdí | 1.5, i 1.5b |
| T4 1. karta | 1.6 |
| T5 konec zásobníku | 1.8 |
| T6 2. návštěva | 2.1 |
| T7 otevření hledání | 3.2 |
| T8 1. výměna světla | 2.3 nebo později |

Kontrola, že kroky jdou nahoru, a test: T1–T8 se zapíšou každý nejvýš jednou, i po restartu; pořadí T7 a T8 se může prohodit.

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
- Časy se formátují přes `Intl.DateTimeFormat(jazyk, {hour, minute})`, takže 12/24 h i číslice v ar, hi a th jsou podle jazyka. Text ve 1.8 je věta se `{cas}`, ne skládaný z kousků.
- U RTL (ar) se list zrcadlí sám (`inset-inline`). Nápověda nahoře je na střed a prstenec ani duch prstu nemají směr. Šipka ducha při Omezit pohyb ukazuje k cílové hvězdě, ne „doprava“.
- Nejdelší texty (de, ru, fr) se vejdou do 2 řádků nápovědy při 320 px a 100 % písma. Při 200 % nápověda zalamuje a list roluje.
- Plurál „{n} kousky“ jde přes `Intl.PluralRules`, jako už je.

## 7. Měření náčrtů

- 12 stránek × 390 a 320 px v iframe: nic nepřetéká, žádný cíl menší než 44 px, žádný text pod 14 px.
- Přepínač ve snímku 11 má samotný vstup 50 × 30, ale cílem je celý řádek `.spinac` (≥ 44), jako v DS.
- `kontrola.py onboarding`: bez nálezů.

## 8. Smaragd

**Odchylka žádná.** Použité komponenty jsou list, tlačítka, `.spinac`, `.pole`, štítek `ok`, HUD a nápověda (vše ze Smaragdu 2.2 nebo už schválených výjimek Mirasky). Hvězdičky jsou herní symbol `#hvezda`, schválený ve 2.1. Záře a jmenovka čerstvého souhvězdí jsou obsah plátna, stejně jako popisky mapy.

## 9. Odhad (vývojář)

| Část | Dní |
|---|---|
| Klíče a texty cs/en, 18 dalších jazyků | 0,5 |
| 1.1–1.3: kratší nápověda, prstenec, zámek posunu v 1. kousku, „Nikam to nespěchá“ | 0,5 |
| 1.4: světlo v HUD až po 1. tahu, jednorázové vysvětlení světla a hvězdiček | 0,5 |
| Zvýraznění čerstvého souhvězdí (kamera, záře, jmenovka, Omezit pohyb) v mapa.js a ověření na Androidu | 1 |
| 1.8, 1.9 a 3.3: „Obloha počká“ se skutečným časem (Intl), list upozornění, druhá nabídka ve 3. návštěvě | 0,75 |
| 2.1 a 3.1: vítej zpátky, minimapa od 2. návštěvy, odhalení hledání | 0,25 |
| Trychtýř T1–T8 a testy | 0,5 |
| Testy prohlížečem (390, 720; cs, ar, ja; 200 % písma), opravy | 1 |
| **Celkem** | **5** |

Na straně designu je vše hotové, další den by stál jen případný druhý návrh po rozhodnutí vedoucí.
