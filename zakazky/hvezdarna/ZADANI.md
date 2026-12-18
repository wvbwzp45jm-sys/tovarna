# Zadání: Hvězdárna (pracovní název)

Velikost: L, stavba po krocích (viz PRIJEM-POZNAMKY.md, c; předávka navrhuje M) · Stav: návrh produkťáka 18. 12. 2026, B0 kritik: pustit s úpravou, úpravy 1–7 zapracované, čeká na Vojtu · Repo: `~/kod/hvezdarna` (nové), `sit-sdk` se vkládá z `~/kod/sit` [P4]
Podklady: `~/kod/vyzkum/prilezitosti/idle-s-novym-pravidlem/` (PREDAVKA-HVEZDARNA.md, KRITIK-PREDAVKA-HVEZDARNA-2026-12-18.md, SOUHVEZDI-, MECHANIKY-, NAZEV-2026-12-18.md, KONCEPTY.md oddíl 2, prototyp `prototyp/hvezdarna/index.html`, který Vojta hrál). Platforma: `zakazky/sit-her/` (B0 schválena 18. 12., ROZHODNUTI 1–24; rozhraní `sit-sdk` zmrazené v1.0, SH-24).

**Značky zdroje:** [P1]–[P11] = oddíl PREDAVKA-HVEZDARNA.md (4a, 4b, 4c zvlášť), [V0] = zadání Vojty 18. 12. v PREDAVKA oddíl 1 a 11, [K1]–[K9] = úprava kritika předávky (oddíl 10), [S] = SOUHVEZDI, [M] = MECHANIKY, [SH-xx] = rozhodnutí Síť her (ROZHODNUTI.md 1–24: V1–V13, D14–D19, SH-20 až SH-24), [SH-R] = sit-her ROZHRANI.md v1.0, [HV] = Vojtovy odpovědi Výzkumu v ROZHODNUTI.md této zakázky, [B0-n] = bod kritika B0 níže, [P4d] = PREDAVKA oddíl 4d (doplněn na Vojtovo přání 18. 12., podrobně ZVUK-ANIMACE- a OBCHODY-2026-12-18.md, jen podklad), [SH-Z] = sit-her ZADANI, [SH-O] = sit-her OBSAH.md (rozpracovaný, ne schválený). Text se zdrojem je převzatý 1:1, zkrácený bez změny obsahu. **[T]** = úprava produkťáka Továrny proti předávce, každá je v PRIJEM-POZNAMKY.md (b). **(N)** = návrh Výzkumu bez opory v datech, Továrna ho smí ladit v mezích kritérií přijetí [P1 hlavička].

## Problém
Hráči mobilních idle her chtějí klidnou hru na chvilku, ale lídři ničí krátké návštěvy vynucenými reklamami a popupy při otevření a v menu (63 % z 1 028 nízkých recenzí rušivé nebo vynucené reklamy, 14 % „nejde zavřít“). Hvězdárna je klidná hra „před spaním“ s pravidlem „chvilka“: odměna do 60 s, žádná reklama ani popup při vstupu a v menu, offline, jedna ruka. Jádro: za tvé nepřítomnosti se rozsvítí hvězdy a ty je jedním tahem spojíš do kousku skutečného souhvězdí tvé oblohy. [P1]

Vojta 18. 12.: „Hvězdárna jako nápad se mi líbí, hrála se mi hezky. … začni stavět. Souhvězdí bude muset odpovídat lokaci uživatele, jeho jazyku/státu … Musíme sesbírat všechny souhvězdí, uživatel si to bude postupně odemykat v tierech/skupinách. Chtělo by to ještě vymyslet další 2–3 mechaniky ‚kreslení‘, ať ta hra není pořád repetitivní.“ [V0]

Hvězdárna je **pilotní hra M1 Sítě her** (portály) a **první appka M2** (Android a iOS); `sit-sdk` se staví kolem ní. [P hlavička, SH-V13, SH-D14]

## Pro koho a kdy
| Kdo | Situace | Zařízení | Jak dlouho |
|---|---|---|---|
| Hráč klidných mobilních her (13+), unavený z reklam v idle hrách | před spaním v posteli, tmavá obrazovka | Android i iOS zároveň [SH-D15], na výšku, jedna ruka, bez zvuku | 30–60 s na návštěvu, ~3 návštěvy denně, ~2 min denně |
| Tentýž hráč přes den | fronta, cesta, ráno v posteli | totéž, offline | 30–60 s |
| Hráč z trhů bez jazyka lídrů (ID, VI, TH, AR, HI; 80–100 % lídrů chybí) | totéž; souhvězdí a jména podle jeho oblohy a jazyka | hlavně Android, levnější zařízení (N) | totéž |
| Hráč jiné hry sítě | přijde přes označenou kartu „Další hry“ | Android, iOS | totéž |
| Hráč na portálu (pilot M1) | CrazyGames, GameDistribution, GameMonetize | prohlížeč, mobil i desktop | sezení 5–15 min |
[P2]

## Hlavní úkoly (podle četnosti)
Úkoly hráčů; procenta a dny jsou designové cíle (N), ne naměřená data. [P3, K3]
1. **Otevřít hru a jedním tahem spojit hvězdy**, které přibyly za nepřítomnosti, do kousku souhvězdí (~3× denně, tah 10–20 s; od 2. týdne ~50 % návštěv).
2. **Zahrát novou mechaniku místo základního tahu**, když ji rytmus nabídne: Mlhovina nebo Expozice (od 3.–5. dne; od 2. týdne ~polovina návštěv). Může zvolit „jen hvězdy“.
3. **Utratit světlo za vylepšení, nebo přeskočit** (skoro každá návštěva, pár sekund).
4. **Přečíst krátkou větu o souhvězdí** a jeho jménu ve svém jazyce (po dokončení kousku; ve v1 jen tiery 1–3).
5. **Ráno „vyvolat“ snímek z noční expozice** (1× denně od 4.–5. dne, 3 s).
6. **Podívat se do atlasu:** co má, co je „dnes nad tebou“, kolik zbývá do dalšího tieru (občas).
7. **Pustit si dobrovolnou reklamu „jasná noc“** po tahu za dvojnásobek světla (občas; nikdy při vstupu).
8. **Jednorázově nebo vzácně:** první spuštění bez návodu, souhlas s reklamou (UMP, na iOS ATT), ruční volba oblohy sever / rovník / jih, karta „Další hry“. [P3]
9. **[T] Být v síti „ten samý hráč“:** při prvním startu převzít profil sourozence (jazyk, nastavení), přenést postup na jiný telefon kódem/QR (jen native). [SH-O úkoly X1–X3, SH-D15]

## V rozsahu (v1)
**Obloha a sbírka** [P4, S4]
- Všech **88 souhvězdí IAU** podle skutečných dat (čáry ConstellationLines, hvězdy HYG), v **8 tierech podle oblohy hráče**: 1 Dnes nad tebou (8), 2 Zvěrokruh, 3 Kolem tvého pólu (na rovníku |φ| < 15° „Nejjasnější hvězdy“), 4 Tvá obloha: další měsíce, 5 Tvá obloha: celý rok, 6 Drobná na tvé obloze, 7 Druhá polokoule: velká, 8 Druhá polokoule: drobná (pro sever 8a a 8b po 12). Uvnitř tieru od nejkratšího tahu; souhvězdí se 2–3 body jako bonus ke „spolubydlícímu“; nejdelší (Hya, Eri, Sgr, Cen, UMa, Ori) na 2–3 kousky. Tiery se spočítají při prvním spuštění a zamknou; při cestování se mění jen štítek „dnes nad tebou“.
- **Kritérium tieru 1 (N):** souhvězdí je „tvoje“ (≥ 80 % hvězd čáry má maxAlt ≥ 20°) a „v sezóně“ (sd ≤ 3 h od hvězdného času ve 21:00 dne prvního spuštění); řadit podle počtu hvězd čáry jasnějších než 3,0 mag sestupně, shoda = kratší tah; prvních 8. Méně než 8 → doplnit podle sd ≤ 6 h. Souhvězdí se 2–3 body do tieru 1 nepatří.
- **Poloha bez GPS:** šířka z časového pásma zařízení (tzdb `zone1970.tab`), záloha z regionu v locale; uložit jen pásmo po 10°; v nastavení ruční volba sever / rovník / jih (město až v1.1). Žádné oprávnění k poloze. [P4, S2]

**Mechaniky** [P4, M1, M3, K3]
- **Základní tah** jako v prototypu: jeden nepřerušený tah, tolerance 28 px i podél úsečky, nejde pokazit.
- **Mlhovina** (plošné hlazení, rozhrnutí prachu, mladé hvězdy; skutečné objekty, např. M42, Laguna, Severní Amerika, Carina, Rozeta; barevné filtry, ne bílá mlha; idle houstne hvězdami).
- **Dlouhá expozice** (oblouk palcem kolem pólu, obloha stojí, rostou stopy; doexponuje se za nepřítomnosti, max 8 h; ráno „vyvolání“). Sever: kolem Polárky proti směru hodin. Jih: kolem jižního pólu (přes Jižní kříž) po směru hodin. Rovník (|φ| < 15°, N): kolem pólu polokoule hráče u obzoru, stopy jako půloblouky; když se na 375 × 812 neosvědčí, smí Továrna vzít nebeský rovník v nadhlavníku a zapíše to do ROZHODNUTI.
- **Spouštěče (N), nezávislé na poloze a sezóně:** Mlhovina **od 3. dne a zároveň s otevřeným tierem 2 (Zvěrokruh)**, na první mlhovině katalogu v1 v souhvězdí tieru 1, pak 2 [T, B0-1]; katalog v1 musí mít mlhovinu se mladými hvězdami ve Střelci (např. Laguna M8) a v Býku (Plejády), takže ji najde každý hráč v každé lokaci a datu (Sgr a Tau jsou vždy v tieru 1 nebo 2); Expozice od 4.–5. dne koupí „Montáže dalekohledu“ kolem pólu viditelného z oblohy hráče. Nic se neodemyká konkrétním souhvězdím ani datem.
- **Rytmus, tabulka priorit (N)** — při otevření platí první řádek, který sedí:

| # | Podmínka | Návštěva |
|---|---|---|
| 1 | žádná nová mechanika ještě není odemčená, nebo hráč klepl na „jen hvězdy“ | základ |
| 2 | první návštěva mezi 4:00 a 12:00 a závěrka je otevřená | vyvolání (3 s) + základ |
| 3 | předchozí návštěva byla nová mechanika | základ |
| 4 | 20:00–4:00, Expozice odemčená, poslední nová mechanika nebyla Expozice | Expozice |
| 5 | Mlhovina odemčená, není ±3 dny kolem úplňku, poslední nová nebyla Mlhovina | Mlhovina |
| 6 | Expozice odemčená, poslední nová nebyla Expozice | Expozice |
| 7 | jinak | základ |

  Konec návštěvy ohlásí, co přijde příště, podle téže tabulky. [P4]
- **Společná pravidla tahů:** 10–30 s, cíle v dolních 2/3, nejde prohrát, bez zvuku plně hratelné, `prefers-reduced-motion` bez pohybu oblohy, náhradní ovládání „podrž prst“ (základní odměna). [P4]

**Idle ekonomika (vše N, ladí se simulací)** [P4, K1]
- Jediná měna **světlo**; „hvězdy“ jsou jen počet bodů v dalším tahu.
- Přírůstek: hvězd za hodinu = 0,5 + 0,25 × úroveň dalekohledu; v tahu 3 + ⌊hodiny × rychlost⌋, min 3, max 7; první návštěva 5.
- Světlo: základní tah 10 za spojenou, 3 za nespojenou, ×2 za přesný tah (9–140); Mlhovina 10 za nalezenou hvězdu (4–8 skrytých), ×2 za rozhrnuté jádro; Expozice ráno 15 × hodiny (max 8) × kvalita oblouku 0,5–1,0 (7–120).
- **„Jasná noc“ (rewarded):** jen na konci návštěvy po tahu, ×2 světla z návštěvy (včetně vyvolání), max 1× za návštěvu a 3× denně; odmítnutí nic nestojí.
- Vylepšení: Větší dalekohled úroveň 0–6 za 60 × 1,8ⁿ (60…2 041), +0,25 hvězd/h, strop 2,0; Montáž dalekohledu 250 (odemkne Expozici); další tier 2→8 za 100, 200, 350, 550, 800, 1 100, 1 500 a zároveň ≥ 5 dokončených souhvězdí předchozího tieru.
- Žádná prestiž, reset ani druhá měna; mimo sezónu jde souhvězdí dokončit pomaleji, nic nezmizí.

**Obsah a texty** [P4, S3]
- „Dnešní noc“: jeden řádek na úvodu spočítaný offline (fáze Měsíce, co je vysoko), bez odpočtu.
- Jen IAU souhvězdí, jména ve 20 jazycích (Wikidata) a jména hvězd IAU WGSN; krátká vlastní věta jen u tierů 1–3 (nekopírovat Wikipedii ani Stellarium); tiery 4–8 jen jméno; lidová jména jen česká (Kuřátka, Tři králové, Vůz). U HI a TH IAU jméno i tradiční jméno [T: předávka uvádí i BN, ta mezi 20 jazyky není]. Mýty opatrně.
- **Jazyky:** EN, ZH-Hans, ZH-Hant, ES, PT-BR, FR, DE, JA, KO, RU, IT, TR, AR, HI, ID, TH, VI, PL, NL, CS; CJK, arabské písmo, dévanágarí a thajština ze systému, AR zprava doleva. [P4, SH-O 5]
- **Překlad a kontrola [HV]:** v1 ve 20 jazycích s AI překladem a kontrolou druhým modelem (nový agent bez historie, PB5), u HI a TH IAU i tradiční jméno; rodilí mluvčí až po vydání podle trhů. Zdrojové texty CS a EN v `texty/<jazyk>.json`, automat hlídá klíče, délky a glyfy.
- **Ilustrace souhvězdí (kresby postav) ve v1 nejsou:** jen čáry a hvězdy ze skutečných dat (ROZHODNUTI, drobnost). [S1: obrázky IAU/S&T jen jako vzor]
- Offline, bez serveru, bez účtu.

**Síť her** [P4, SH-Z, SH-O]
- `sit-sdk` v1.0 [SH-R, SH-24]: `ads.show('rewarded')` jen po tahu, nikdy při vstupu a v menu, žádný interstitial; `consent` (UMP, na iOS ATT); `save/load` lokálně; `promo` pro označenou kartu „Další hry“; události jen z pevného seznamu sdk (hooky portálů), bez vlastní analytiky [SH-22; T: předávka `analytics.event()` a „návrat do 24 h“]; i18n přes sdk. Nestavět API, které Hvězdárna nepoužije.
- **[T] Slupka sítě** ze sdk (Nastavení, Jazyk, Profil a přenos, Další hry) podle SH-O; profil a přenos jen native; postup se vejde do kódu přenosu (QR do ~2 kB). [SH-O 4.1–4.2, 7]
- **Tři módy, jeden build, mód při běhu:** **native** (AdMob rewarded, UMP/ATT, Další hry, Titulky s klikatelným odkazem na data CC BY-SA); **portal** (vypnuto AdMob, Další hry, odkazy ven, vlastní analytika, vlastní UMP/ATT; „jasná noc“ přes SDK portálu; ukládání modulem portálu nebo lokálně; Titulky jen textem; myš i dotyk); **síť** jen rozhraní (web odložen, SH-V1). [P4, K5]
**Zvuk, haptika a animace** [P4d]
- **Hudba:** procedurální ambient ve Web Audio (pady, dron, řídké zvonky v pentatonice), 3 nálady podle mechaniky, denní a noční mix, hudba 40 % / efekty 60 %, audio session „ambient“ (respektuje tichý režim, nepřeruší hráčův zvuk). Žádná AI hudba. Záloha a sezónní hudba viz ROZHODNUTI (čekající otázka 4).
- **Zvuky:** 12 SFX syntézou v kódu, spojované hvězdy stoupají po pentatonice, žádný chybový zvuk.
- **Haptika:** `@capacitor/haptics` (Light, Soft) na Androidu i iOS; `navigator.vibrate` z prototypu ne (na iOS nefunguje).
- **Animace:** 12 animací s délkou a easingem (např. záblesk hvězdy 350 ms, vlna souhvězdí 1,6 s, ranní vyvolání 2,5 s, „Dobrou noc“ 1,2 s), každá s variantou „Omezit pohyb“. Canvas 2D ve dvou vrstvách, bez WebGL a Lottie; v klidu 20–30 fps; smyčka se zastaví po „Dobrou noc“, ve skryté appce a s omezeným pohybem. Pozadí skoro černé, obloha se celá neotáčí.

**Podklady do obchodů** [P4d]
- Texty EN hotové od Výzkumu (název „{NAME}: Constellation Idle“, podtitul, krátký a dlouhý popis, klíčová slova), ostatní jazyky AI překlad + kontrola druhým modelem [HV], klíčová slova pro každý trh zvlášť. Tvar názvu je čekající otázka 6 (ROZHODNUTI).
- **8 snímků** (první 6: tah přes Orion → souhvězdí tvé oblohy → návrat a „Dobrou noc“ → Mlhovina → Expozice → atlas x/88), titulky do 30 znaků, tmavé pozadí Smaragdu; iPhone 1320×2868 a 1284×2778, Google 1080×1920; 20 jazyků × 8 × 3 z demo stavů buildu (Playwright).
- **Video 24 s**, 886×1920, 30 fps, bez hudby, titulky dole, značka dotyku; demo režim přehraje uložené dotyky, titulky ffmpeg. Google chce video na YouTube (neveřejné), **kanál založí Vojta**.
- **v1 jen iPhone, bez iPadu.** Kategorie: Apple Games › Casual + Puzzle, Google Casual.
- Továrna vyrobí snímky, video a překlady; Vojta schválí texty, první 3 snímky a video a vyplní dotazníky v konzolích; listingy po vydání Vydavatelství.

- **Vzhled:** Smaragd, větev Studio, tmavý režim; jasně jiný než Void Bloom; slupka nesmí působit jako šablona (Apple 4.3). [P4, P8]
- **Platforma:** HTML5/Canvas, Capacitor pro Android i iOS zároveň, webový build pro portály. 13+, mimo Families. [P4, SH-D15]

## Cíl (měřitelný)
**Kritéria přijetí stavby** [P4a, K4; rozdělení do tří částí T, viz PRIJEM a2]

*A. Továrna ověří sama, bez sdk* (kontroly v repu, simulace, emulace v prohlížeči):
- **Data:** 88 souhvězdí, každé HR číslo z čar existuje v hvězdách, žádný z 20 jazyků nemá prázdné jméno; data v1 < 300 KB (bez písem a kódu); žádný zdroj NC/ND.
- **Tiery, pevný test** 15. 1. 2027 21:00 místního času, `Europe/Prague`, `Australia/Sydney`, `Asia/Singapore`: každé z 88 právě jednou; tier 1 splňuje kritérium; Praha má v tieru 1 Ori, Tau, Aur; Sydney Ori a CMa; Praha nemá v tierech 1–6 Cru, Oct, Men; Sydney nemá v 1–6 UMi, Cas, Cep; Singapur nemá „Kolem tvého pólu“, má „Nejjasnější hvězdy“; po změně pásma se tiery nepřehází.
- **Odemknutí:** 3 lokace × 12 dat (15. den měsíce 2027, 21:00): spouštěč Mlhoviny najde mlhovinu v tierech 1–2 [T, B0-1: předávka „v tierech 1–3“]; Expozice má pól (nebo náhradní bod na rovníku).
- **Krok 1, přepočet tieru 2 [T, B0-1]:** skript s ekonomikou základního tahu a botem „průměrný“ (3 návštěvy denně) ukáže, kdy se otevře tier 2, pro 3 lokace × 12 dat. Když později než 3. den, upraví se v kroku 1 cena tieru 2 nebo podmínka „≥ 5 dokončených“ a zapíše do ROZHODNUTI, ne až v kroku 2.
- **Rytmus:** simulace týdne (21 návštěv) a 30 dní: nikdy 2× po sobě stejná nová mechanika, ±3 dny kolem úplňku bez Mlhoviny, po 20:00 přednostně Expozice, „jen hvězdy“ vždy dostupné, základ ≥ 45 % od 2. týdne.
- **Ekonomika:** 30 dní, 3 návštěvy (7:00, 13:00, 22:00), bot „průměrný“: tier 2 nejpozději 3. den, Montáž 4.–5. den, tier 3 do 14. dne; celý atlas 9–15 měsíců.
- **Rozptyl dovednosti:** dobrý a ledabylý bot podle P4a, 200 oblohy na mechaniku, pevné seedy; poměr mediánu odměny 1,8–2,5× u každé mechaniky (pod 1,3× nebo nad 3× = nepřijato).
- **Návrat:** po simulovaných 8 h přírůstek, vylepšení a „Dobrou noc“ do 60 s; 0 reklam a 0 popupů před prvním tahem a v menu.
- **20 jazyků** bez přetečení na 320 × 568, bez chybějících glyfů v CJK, AR (RTL), HI, TH; snímky hlavních obrazovek ve 20 jazycích.
- **Jedna ruka:** cíle v dolních 2/3, 375 × 812 pravým i levým palcem (dosahová maska), poloměr Expozice se přizpůsobí.
- Tmavý režim, bez zvuku, reduced motion, „podrž prst“ u všech mechanik; offline (bez sítě) plně hratelné; žádné oprávnění k poloze.
- **Nic neodchází [P4a, B0-2]:** v mocku žádný síťový požadavek mimo vlastní soubory hry (kontrola síťových požadavků).
- **Licence v appce:** Titulky s HYG (CC BY-SA 4.0, jen pokud se použije, viz Účty), ConstellationLines (CC BY 4.0), IAU WGSN, Wikidata, tzdb, hranice VizieR VI/49 (Davenhall & Leggett 1989, CDS) [B0-4], zdroj mlhovin, písma (OFL) a celým textem licencí.

*B. Továrna ověří sama nad zmrazeným rozhraním `sit-sdk` v1.0 [SH-24]:* proti `mock` módu hned, v emulátorech s testovacím ID AdMob až s jádrem M2 [B0-3]:
- `ads.show()` se 3 stavy (zhlédnuto / přeskočeno / nedostupné), hra během reklamy pozastavená a ztlumená; `save/load` přežije restart a aktualizaci; karta „Další hry“ označená jako promo (s testovacím katalogem, se skutečným je u 1 appky skrytá [SH-O 7]); události podle sdk.
- **Přenos profilu [B0-2, SH-O 4.2]:** postup Hvězdárny po kompresi ≤ 2 kB (vejde se do QR), export a import v mocku dává shodný `save`; sken QR jen s oprávněním kamery, s textem `NSCameraUsageDescription` ve 20 jazycích, kamera se nežádá dřív, než hráč klepne na Načíst.
- **Portal mód:** týž build bez AdMob, Dalších her, odkazů ven a vlastní analytiky (kontrola DOM a síťových požadavků v mocku portálu); testovací nástroje portálů, které jdou spustit bez účtu.
- **Nic neodchází [P4a, B0-2]:** native: síťové požadavky jen AdMob a UMP; portal: jen SDK portálu (včetně jeho ukládání). Kontrola síťových požadavků v obou módech.
- **Výkon (N):** v emulátoru s profilem low-end tah ≥ 50 fps, studený start do 3 s, maska Mlhoviny v nízkém rozlišení.
- **Zvuk a smyčka [P4d]:** ve skryté appce stojí smyčka i zvuk (na `pause` s důvodem `hidden`/`background` ze `sit-sdk`, AudioContext přes `sit.game.registerAudio`) — kontrola: po `visibilitychange` 0 snímků a uspaný AudioContext; tichý režim telefonu se respektuje (audio session „ambient“; ověří se v C na zařízení); haptika `@capacitor/haptics` na Androidu i iOS (emulátor, zařízení v C).
- **Omezit pohyb [P4d]:** přepínač ve hře i systémové „Omezit pohyb“ (`prefers-reduced-motion`) přepnou všech 12 animací na klidné varianty a smyčku zastaví.
- **Snímky a video z demo stavů [P4d]:** jeden příkaz vygeneruje 8 snímků × 20 jazyků × 3 rozměry a video 24 s z demo stavů buildu, bez ruční práce.
- Podepsaný AAB sestavený lokálně (klíč sítě podle 4b).

*C. Po krocích Vojty* (Továrna připraví, ověří se po jeho kroku):
- **Krok 0, mechaniky na lidech:** hrubý HTML prototyp základu, Mlhoviny a Expozice hraje 5 lidí z okruhu 7 dní; přijato, když ≥ 3 z 5 chtějí obě nové mechaniky znovu a „jen hvězdy“ < 20 % nabídek. Jinak se mechaniky přepracují před krokem 2.
- **První tah:** ≥ 4 z 5 lidí, kteří hru neviděli, udělají první tah do 10 s bez textového návodu.
- UMP formulář a ATT s testovacími reklamami na skutečné appce AdMob [T: UMP potřebuje Vojtův účet AdMob]; archiv iOS podepsaný certifikátem z Vojtova Apple účtu a build v TestFlightu [T]; AAB v uzavřeném testu Google 12 × 14 dní.
- Privacy manifest a App Privacy projdou při nahrání do App Store Connect; Data safety v Play Console.
- Odkaz na zveřejněná data CC BY-SA funguje.
- Skutečný iPhone a Android: jedna ruka, výkon, ATT/UMP, přenos profilu se sourozeneckou appkou (až bude) [SH-Z kritéria M2].
- QA portálů, které vyžadují Vojtův účet. Vydání do produkce a App Store review se do přijetí nepočítají.

**Cíl po spuštění** [P7]
- 3 měsíce od vydání ≥ 120 organických instalací za měsíc (H9; od SH-D15 měřítko, ne podmínka).
- D1 ≥ 22 % (H10) a návrat do 24 h stejně; D7 cíl ≥ 6 %, ≥ 2,5 aktivního dne na instalaci.
- Medián ≥ 2 sezení za aktivní den, sezení 30–60 s.
- ≥ 60 % hráčů 7. dne zkusí obě nové mechaniky; „jen hvězdy“ < 20 % nabídek.
- Rewarded 1–2 % sezení; ARPDAU ≥ 0,8 centu při ≥ 50 DAU (H6).
- **Měření [SH-22, B0-5]:** MVP je bez analytiky. Instalace, D1, D7 a příjmy z konzolí obchodů a portálů; návrat do 24 h, sezení, mechaniky, „jen hvězdy“ a podíl rewarded **jen z kroku 0 a testů** (souhrn v appce, nic se neodesílá). K analytice se síť vrátí po právní kontrole.

**Ukončit / omezit, když** (appka se nestahuje [SH-D15]; „ukončit“ = žádný další obsah, rozhoduje Vojta) [P7]:
- H9 < 60 instalací/měs. po 3 měsících → nahlásit, žádný další obsah bez OK Vojty.
- D7 < 3,5 % nebo D1 / návrat do 24 h < 15 % (N) po ≥ 500 instalacích (N) → oprava rytmu a ekonomiky, nebo konec obsahu.
- < 30 % hráčů 7. dne zkusí novou mechaniku, nebo „jen hvězdy“ > 40 % → Mlhovinu případně nahradit Bludnou hvězdou.
- Rewarded < 0,5 % sezení nebo ARPDAU < 0,5 centu při ≥ 50 DAU → přehodnotit premium nebo nákup „bez reklam“.

## Účty, klíče a právo
[P4b, SH-V2, SH-V9, SH-D16–D18]
| Co | Kdo | Kde, záloha | Kdy |
|---|---|---|---|
| Repo `~/kod/hvezdarna`, předpočítávací skript, odvozená data | Továrna | Mac, git | od začátku |
| Hvězdy [B0-4]: Wikidata (CC0), když má **100 %** hvězd z čar (a pozadí ≥ 95 %); jinak HYG v4 (CC BY-SA 4.0) a odvozený soubor zveřejnit pod CC BY-SA | Továrna ověří dotazem SPARQL v kroku 1; místo zveřejnění se Vojty zeptá jen, když vyjde HYG | `~/kod/hvezdarna/data/` + případně veřejná kopie | ověření krok 1, zveřejnění před uzavřeným testem |
| Hranice IAU, VizieR VI/49 (Davenhall & Leggett 1989, CDS, „s poděkováním“, Z) [B0-4] | Továrna; jen při sestavení (přiřazení mlhovin k souhvězdí), atribuce v Titulcích | repo | předpočet |
| ConstellationLines (CC BY 4.0), Wikidata (CC0), IAU WGSN, tzdb (PD), Natural Earth (PD) | Továrna, atribuce v Titulcích | repo | předpočet |
| Data mlhovin (polohy, tvary, případně obrázky): zdroj a licence **nezkoumané**, jen výslovně komerční, NC/ND ne | Továrna vybere, Výzkum zkontroluje licenci (N) | repo | před krokem 2 |
| Písma Smaragdu (OFL, latinka + čeština); systémová písma pro CJK, AR, HI, TH | Továrna; odchylku písma posoudí správce DS [SH-O 5] | appka | v1 |
| Název a ochranné známky (USPTO, EUIPO, WIPO třídy 9 a 41, Google Play) | **Vojta** | – | před založením appky v obchodech |
| YouTube kanál pro video do Google Play (neveřejné video) [P4d] | **Vojta** založí | – | před listingem Google Play |
| Záložní ambient balík 5–30 $ (jen když procedurální hudba zazní lacině) [P4d] | platí Vojta, podle čekající otázky 4 | repo, licence v Titulcích | krok 2–3 |
| Play Console (osobní), Apple Developer, AdMob, Firebase, testeři, zveřejnění jména a adresy (DSA) | **Vojta** zakládá a platí | podle sit-her | před uzavřeným testem a TestFlightem |
| Podpisový klíč Android: stejný klíč u všech appek sítě (podpisový provider), sladit s Play App Signing, jedno rozhodnutí pro síť | Továrna vytvoří na Macu mimo git | záloha ve Vojtově správci hesel | před prvním AAB |
| iOS certifikáty, profily, App ID, App Group a Keychain skupina sítě | Vojta vydá ve svém Apple účtu, soukromý klíč Továrna na Macu mimo git | záloha ve správci hesel | před TestFlightem |
| Zásady soukromí, Data safety, App Privacy: Hvězdárna sama polohu nesbírá, jen lokální uložení; přibližná poloha z IP a další položky za AdMob/UMP/ATT podle sit-her [T, SH-O 6]; **kamera** jen pro sken QR přenosu; **pásmo šířky po 10°** je v `save`, tedy i v kódu přenosu a na portálu v jeho ukládání [B0-2, B0-4] | Továrna připraví text, správce údajů Vojta | Firebase `*.web.app` | před uzavřeným testem |
| Právní kontrola GDPR/COPPA | Vojta s Minie; uzavřený test jen se zkušební reklamou | – | před ostrým vydáním |

Továrna ani Výzkum účty nezakládají a nic neplatí. [P4b]

## Kroky a strop spotřeby
[P4c; úprava pořadí T, viz PRIJEM c]
0. **Levná ověření:** a) Výzkum: ruční audit klíčových slov v Google Play ve 3–5 jazycích; b) Továrna: hrubý HTML prototyp Mlhoviny a Expozice nad dnešním prototypem, 5 lidí z okruhu 7 dní (Vojta). **[T] Blokuje jen krok 2**, ne datový skript a jádro.
1. Vertikální řez: datový skript 88 + tiery 3 lokací + ověření hvězd z Wikidata + přepočet tieru 2 + základní tah a „jasná noc“ ve webovém buildu přes `sit-sdk` v1.0 (mock); Capacitor až s jádrem M2. [T: předávka „v Capacitoru na Androidu“]
   **Pilot M1 jede na vertikálním řezu po kroku 1** (portal mód, QA portálů bez účtu), nečeká na krok 0 ani krok 2 [T, B0-6]. Mlhovina a Expozice se na portál dostanou s dalšími buildy.
2. Mlhovina, Expozice, rytmus, ekonomika a simulace.
3. 20 jazyků a texty tierů 1–3.
4. Napojení na `sit-sdk` (3 módy), slupka sítě, AAB do testu Google, TestFlight, portálový build.
- **Kritická cesta:** jádro M2 (rozhraní `sit-sdk` je zmrazené v1.0, SH-24); lidé pro krok 0 a 12 testerů × 14 dní; podpisový klíč sítě před prvním AAB; Vojtovo ověření názvu; právní kontrola; review obchodů. [P4c]
- **Strop spotřeby Claude (informace, N):** stavba bez sdk nejvýš ~25 % týdenního limitu účtu Naoko v týdnu a celkem nejvýš ~1,5 týdenního limitu; placené kredity nikdy. Kontrolní bod po kroku 1 nebo při 50 % stropu: vedoucí přepočte zbytek, při přetažení návrh škrtu Vojtovi (kandidáti: texty tierů 1–3 jen EN a CS, náhradní bod Expozice na rovníku). [P4c]

## Mimo rozsah
- iPad (snímky i rozložení pro obchod), sezónní hudba (v1.1), AI hudba. [P4d]
- **Do v1.1:** Meteorický roj (třetí mechanika, kalendář rojů, ověřit licenci), věty tierů 4–8, lidová jména mimo CS, volba města, album Expozice. [P4, K9]
- **v2+:** čínská obloha a indické nakšatry (placený balíček); domorodé oblohy jen se svolením komunity a partnerem; al-Sufi (BY-ND) a kultury Stellaria NC/ND nikdy. [P4, S3]
- Bludná hvězda, Terminátor, Ostrost; celý Messier 110; hranice souhvězdí v appce a plná obloha do 6,0 mag (volitelné). [P4]
- Nákupy (bez reklam 2,99 $, balíček kultur 1,99 $): ve v1 jen dobrovolná reklama „jasná noc“, nákupy později, až je `sit-sdk` umí. [HV, P4, P6]
- Vlastní web sítě, notifikace, GPS, účty, cloud-save mimo portály, sdílený profil přes server, „Moje obloha 2027“. [P4]
- Stavba `sit-sdk` (zakázka Síť her). [SH-Z]

## Rizika
- **Pre-mortem:** po týdnu omrzí (→ krok 0, boti); nikdo ji nenajde (→ audit klíčových slov, ASO na volné dotazy); není důvod se vrátit (→ návrat do 24 h, ohlášení „co přijde příště“); příjem u nuly (krátké sezení, jen rewarded). [P8]
- Mlhovina je podobná Starry Sort (riziko střední); téma blízko Void Bloom → vzhled jasně jiný. [P8]
- **Licence:** zapomenout zveřejnit odvozený soubor HYG = porušení; HYG vychází z Hipparcosu (NC), riziko nízké, nulové = CC0 přes Wikidata (neověřeno); licence WGSN nenalezena; mlhoviny a roje nezkoumané. [P8, S6]
- Kvalita jmen v HI, TH, JA, AR, ZH bez rodilé kontroly do vydání (Vojta přijal, HV). [P8]
- Ekonomika: mobil sítě v roce 1 na nule, ARPDAU bez interstitialu pod středem sítě, idle čísla (N) neověřená hraním. [P6, P8]
- Mechaniky jsou z papíru: kruhové gesto u okraje pro levou ruku, Expozice na rovníku, výkon masky na starých Androidech. [P8]
- **6 vs. 8 tierů [P8, B0-2]:** MECHANIKY navrhuje 6 tierů podle mechanik, SOUHVEZDI 8 podle oblohy; platí 8 (Vojta: podle lokace). Expozice přidává kousky tieru 3, který se otevírá až do 14. dne, kdežto Expozice od 4.–5. dne → ve fázi 1 rozhodnout simulací, kam Expozice přidává do otevření tieru 3, a zapsat do ROZHODNUTI.
- Hrubá poloha ±5–8° ve velkých státech, ±1 h hvězdného času posune „dnes nad tebou“. [S6]
- Pilot obou M: zpoždění Hvězdárny zdrží M1 i M2 (pojistka: jádro M2 na testovací mini hře). Portálová sezení (5–15 min) neodpovídají „chvilce“. [P8, SH-Z]
- Apple 4.3 (appky sítě), pravidla Google o webview, podpisový klíč vs. Play App Signing. [P8]

## Co nevíme
[P8; doplněno T z příjmu]
- ASO v Google Play, obsazenost názvů, známky v EUIPO, WIPO, JPO, CNIPA, konotace názvu.
- Zda základ a 2 mechaniky baví déle než týden; zda se hráči vracejí bez notifikací; retence a ARPDAU jen s rewarded; zda ekonomika drží „atlas zhruba za rok“.
- Pokrytí CC0 varianty hvězd a štítků 88 × 20 ve Wikidata; zdroj a licence mlhovin.
- Jak Play App Signing dovolí sdílet klíč mezi appkami osobního účtu.
- Hodnota trhů ID, VI, TH, AR, HI.
- Konečný název (Vojta se ptá, zda je Mirasky univerzální; bundle ID na názvu nezávisí, stavbu neblokuje) [HV].

## Otázky pro Vojtu
- **Výzkum:** kontrola jmen = a), nákupy = a) (zodpovězeno, ROZHODNUTI); název zůstává otevřený u Výzkumu. [HV]
- **4d čekající (Výzkum, neptáme se):** 4 hudba, 5 zvuk při spuštění, 6 tvar názvu v obchodech, 7 věk 13+ (ROZHODNUTI).
- **Z příjmu:** PRIJEM-POZNAMKY.md, oddíl d), otázky 1 (krok 0) a 4 (kontext podle jazyka a státu). Zveřejnění dat hvězd až podle dotazu na Wikidata v kroku 1.

## Brána B0 (kritik)

### Kritik B0 · 18. 12. 2026
**Rozhodnutí jednou větou:** v1 = 88 souhvězdí v 8 tierech podle šířky z časového pásma, základ + Mlhovina + Expozice, 20 jazyků, offline, pilot M1 a appka 1 M2. **Verdikt: pustit s úpravou** (body 1–6 zapracovat před předložením Vojtovi).
1. **Spouštěč Mlhoviny visí na tieru 2, který 3. den nejspíš nebude.** Při 5/6/7 hvězdách za návštěvu (ekonomika) má hráč do konce 3. dne ~55 hvězd a návštěva s Mlhovinou kousek nepřidá; 5 dokončených souhvězdí tieru 1 chce zhruba stejně (hrubý přepočet, Z). Oprava [T] pak hledá jen v tieru 1 a ten nemá v jarních měsících pro Prahu (Leo, UMa, Vir, Boo…) žádnou mlhovinu s mladými hvězdami → test 3 lokace × 12 dat spadne. Když …, pak: Mlhovina se odemkne až náhodně později. Úprava: spouštěč „od 3. dne **a** tier 2 otevřený“ (zvěrokruh má vždy Sgr a Tau) nebo pevný záložní objekt; „tier 2 nejpozději 3. den“ přepočítat skriptem v kroku 1, ne až v kroku 2.
2. **Ztráty bez [T]:** (a) kritérium 4a „mimo AdMob/UMP nic neodchází“ v native módu zmizelo, vrátit do A/B („native: síť jen AdMob/UMP; portal: jen sdk portálu“); (b) riziko P8 „6 vs. 8 tierů, Expozice → tier 3“ je jen v PRIJEM a2, vrátit do Rizik; (c) postup ≤ 2 kB a kamera pro QR (PRIJEM a1.4 „doplnit do B“) chybí v kritériích B i v řádku soukromí. Deset odchylek v b) jinak sedí: L odpovídá CLAUDE.md (nový produkt), B2 ale nesmí znovu otvírat mechaniky a tiery; BN vypuštěna správně; bez kreseb postav je podložené (SOUHVEZDI 1: IAU/S&T jen vzor, Stellarium FAL copyleft, VKUS) a patří jako drobnost do ROZHODNUTI, ať ji Vojta vidí.
3. **Kritéria A/B/C** jsou ověřitelná. Pevný test tierů sedí se vzorci SOUHVEZDI 2 (15. 1. 21:00: LST ≈ 4,6 h → Praha Ori/Tau/Aur, Sydney Ori/CMa; negativní kontroly z deklinací platí). Zastaralé: rozhraní sdk je zmrazené v1.0 (SH-24), takže B jde stavět proti mocku hned a odkazy „ROZHODNUTI 1–19“ a PRIJEM a1.1 „nezmrazené“ opravit na 1–24.
4. **Licence:** Wikidata CC0, HYG BY-SA se zveřejněním, ConstellationLines BY, NC/ND vyřazené, mlhoviny jako blokér kroku 2: v pořádku. Rozpor: CC0 hvězdy při „≥ 95 % pokrytí“ vs. „každé HR z čar existuje“ → pro hvězdy čar musí být 100 %, jinak zbytek z HYG a copyleft zůstává. VI/49 (přiřazení mlhovin k souhvězdí) chybí v tabulce licencí a v Titulcích. **Soukromí:** pásmo po 10° bez oprávnění sedí; „přibližná poloha (AdMob)“ ve štítku je správná oprava SOUHVEZDI 6; do zásad doplnit kameru a pásmo v kódu přenosu a u portálu.
5. **Otázky d):** d2 vyřadit (SH-22, MVP bez analytiky) a podle 22 přepsat ř. 79 a 122: cíle mechanik jen z kroku 0 a testů. d1 nutná (lidi má jen Vojta), d4 nutná (výklad V0 „jazyk/stát“), obě jedním písmenem. d3 teď nutná není: zeptat se, až SPARQL ukáže, že je co zveřejnit (potřeba až před uzavřeným testem). Vojtovi tedy 2 otázky + 3 otevřené Výzkumu.
6. **Pořadí:** pilot M1 je v c) až po kroku 2, který čeká na krok 0 (7 dní lidí) → M1 visí na lidech pro mechaniky. Portálu stačí základní tah a „jasná noc“: pilot M1 pustit na vertikálním řezu po kroku 1. M2 na mini hře a Hvězdárna krok 4 až po ní sedí s pojistkou SH B0.
