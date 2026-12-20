# Rozhodnutí: Hvězdárna

Drobnosti jedním řádkem. U zadání, směru, architektury a odchylek od Smaragdu všech 5 polí.

## 2026-12-18 · Rozhodnutí Vojty převzatá z předávky Výzkumu
Převzato z `~/kod/vyzkum/prilezitosti/idle-s-novym-pravidlem/PREDAVKA-HVEZDARNA.md` (oddíly 1, 7 hlavička a 11) a z rozhodnutí Síť her, na která předávka odkazuje. Doslovné citace v uvozovkách. Rozhodl: Vojta.

| # | Co | Rozhodnutí Vojty | Zdroj |
|---|---|---|---|
| H1 | Nápad a prototyp | „Hvězdárna jako nápad se mi líbí, hrála se mi hezky.“ | PREDAVKA oddíl 1, 11 (odpověď 0) |
| H2 | Převzetí do stavby | „Vyzkoumej ještě příhodný název (který funguje ve storu) a začni stavět.“ = převzetí. Předávka: skóre 68 je pásmo rozbor, výjimku z bran G2/G3 Výzkumu zapisuje vedoucí sem (viz níže). | PREDAVKA hlavička, oddíl 1, kritik bod 8 |
| H3 | Obloha podle hráče | „Souhvězdí bude muset odpovídat lokaci uživatele, jeho jazyku/státu, aby tam byla správná lokace a správný kontext.“ | PREDAVKA oddíl 1 |
| H4 | Sbírka a odemykání | „Musíme sesbírat všechny souhvězdí, uživatel si to bude postupně odemykat v tierech/skupinách.“ | PREDAVKA oddíl 1 |
| H5 | Další mechaniky | „Chtělo by to ještě vymyslet další 2–3 mechaniky ‚kreslení‘, ať ta hra není pořád repetitivní.“ Výzkum: 2 ve v1 (Mlhovina, Expozice), třetí (Meteory) ve v1.1. | PREDAVKA oddíl 1, 4 |
| H6 | Pilot sítě | První hra sítě je Hvězdárna (zakázka zvlášť), portály i mobil zároveň. | sit-her ROZHODNUTI 13 (V13) |
| H7 | Druhá hra a pořadí | Druhou hru pro mobil vybere Výzkum; mezitím Továrna staví jádro a Hvězdárnu jako appku 1. | sit-her ROZHODNUTI 14 (D14) |
| H8 | Platformy | „podporujeme hry mezi sebou iphone a android hned spolu“: Android i iOS zároveň, appky zůstávají i při slabé bráně. | sit-her ROZHODNUTI 15 (D15) |
| H9 | Účty a klíče | Účty a platby (Play, Apple, AdMob, Firebase, portály) zakládá Vojta; podpisový klíč vytvoří Továrna na Macu mimo git, záloha ve Vojtově správci hesel. | sit-her ROZHODNUTI 2, 9, 16 |
| H10 | Zveřejnění jména a adresy (DSA) | „Ano beru.“ | sit-her ROZHODNUTI 17 |
| H11 | Právní kontrola | „Před ostrým vydáním“; uzavřený test jen se zkušební reklamou. | sit-her ROZHODNUTI 3, 18 |
| H12 | Testeři | 12 testerů × 14 dní zajistí Vojta. | sit-her ROZHODNUTI 10 |
| H13 | Vlastní web | Zatím ne (síť mód jen jako rozhraní). | sit-her ROZHODNUTI 1 |
| H14 | Schvalování zadání | Vojta chce schvalovat zadání vždy (zkrácená B0 ne). | sit-her ROZHODNUTI 19 |

**Otevřené u Výzkumu (čeká na Vojtu, neptat se znovu):** 1 název (doporučeno Mirasky), 2 kontrola jmen a textů v jazycích, 3 peníze ve v1 (doporučeno jen „jasná noc“, bez nákupů). PREDAVKA oddíl 11.

## 2026-12-18 · Výjimka z bran G2/G3 Výzkumu
- **Co:** Hvězdárna jde do stavby se skóre 68 (pásmo rozbor), bez ROZBOR a VALIDACE.
- **Varianty:** a) stavět hned podle H2; b) nejdřív rozbor a validace.
- **Podle čeho:** Vojta 18. 12. „začni stavět“ (H2); kritik předávky bod 8.
- **Námitka kritika:** výjimku zapsat; levná ověření přesunuta do kroku 0 (audit klíčových slov, prototyp mechanik na 5 lidech).
- **Jak ověřeno:** krok 0 a kritéria přijetí C v ZADANI.
- **Rozhodl:** Vojta (produkťák zapsal podle předávky, vedoucí potvrdí).

## 2026-12-18 · Zadání (návrh produkťáka, čeká na B0)
- **Varianty:** otázky 1 a 4 v PRIJEM-POZNAMKY.md (d), doporučené volby a)
- **Podle čeho:** PREDAVKA-HVEZDARNA oddíly 1–11, kritik předávky 18. 12., SOUHVEZDI, MECHANIKY, sit-her ZADANI a ROZHODNUTI 1–24
- **Námitka kritika:** B0 18. 12. pustit s úpravou, body 1–6 (a pokyn vedoucí 1–7) zapracovány, viz Drobnosti po B0
- **Jak ověřeno:** B0 kritik; Vojta
- **Rozhodl:** vedoucí, Vojta schválí (H14)

## Odpovědi Vojty na otázky Výzkumu (18. 12., předal Výzkum)
- **Kontrola jmen v jazycích:** a) AI překlad s kontrolou druhým modelem, rodilí mluvčí až po vydání.
- **Nákupy ve v1:** a) ve v1 jen dobrovolná reklama „jasná noc“, nákupy později.
- **Název:** otevřený (Vojta se ptá, jestli je Mirasky univerzální). Bundle ID na názvu nezávisí, stavbu neblokuje.
- **Zdroj:** zpráva relace Výzkum 18. 12.; Vojtova slova jsou v její relaci.

## Drobnosti po B0 (produkťák, 18. 12.)
- **Bez kreseb postav ve v1:** jen čáry a hvězdy ze skutečných dat. Důvod: obrázky IAU/S&T jen jako vzor, ilustrace Stellaria pod Free Art License (copyleft), generická AI grafika proti VKUS. Kdyby je designér chtěl, jde to přes nový zápis a vlastní kresbu. (kritik B0 bod 2)
- **Spouštěč Mlhoviny:** od 3. dne **a zároveň otevřený tier 2**, ne pevný záložní objekt. Varianty: a) tier 2 *(zvoleno)*; b) pevný objekt (např. M42). Proč a): Zvěrokruh má v každé lokaci Střelec (Laguna) nebo Býka (Plejády), takže mlhovina leží vždy v souhvězdí, které hráč má, a platí pravidlo předávky „mechaniky přidávají kousky jen odemčeným souhvězdím“; pevný objekt by v jarních měsících padl do zamčeného tieru. Cena: Mlhovina přijde až s tierem 2, proto se „tier 2 do 3. dne“ přepočítá skriptem už v kroku 1. (kritik B0 bod 1)
- **Fáze 2 (B2) neotevírá mechaniky, tiery, rytmus ani ekonomiku:** ty jsou dané zadáním; varianty směru se liší strukturou a navigací (PB8). (kritik B0 bod 2)
- **Hvězdy:** CC0 z Wikidata jen při 100 % pokrytí hvězd z čar, jinak HYG a zveřejnění odvozeného souboru; na místo zveřejnění se Vojty zeptat až podle výsledku dotazu v kroku 1. (kritik B0 bod 4–5)
- **Měření:** podle SH-22 bez analytiky; cíle mechanik jen z kroku 0 a testů. Otázka d2 z příjmu vyřazena. (kritik B0 bod 5)
- **Pilot M1** na vertikálním řezu po kroku 1, nečeká na krok 0. (kritik B0 bod 6)
- **Překlad a nákupy** podle odpovědí Vojty (výše) promítnuty do ZADANI.

## 2026-12-18 · Oddíl 4d (zvuk, animace, obchody) a schválení
- **Co:** Výzkum na Vojtovo přání doplnil PREDAVKA oddíl 4d (podklady ZVUK-ANIMACE- a OBCHODY-2026-12-18.md); promítnuto do ZADANI se zdrojem [P4d].
- **Zpráva Vojtovi ke schválení zadání odešla v 7:32 ještě bez 4d.** 4d je Vojtovo vlastní doplnění, proto se **schválí spolu se zadáním, pokud v odpovědi nenapíše jinak**.
- **Pro Vojtu:** založit YouTube kanál pro video do Google Play.
- **Čekající otázky Výzkumu 4–7 (neptat se znovu, čeká na Vojtu):**
  - 4 hudba: a) procedurální v kódu, 0 $ *(doporučeno)* · b) rovnou balík 5–30 $;
  - 5 zvuk při prvním spuštění: a) zapnutý potichu *(doporučeno)* · b) vypnutý;
  - 6 název v obchodech: a) „{NAME}: Constellation Idle“ + „Connect the Stars Before Sleep“ *(doporučeno)* · b) jen „{NAME}“ + „Calm Constellation Idle“;
  - 7 věk v App Store: a) ručně 13+ *(doporučeno)* · b) podle dotazníku (nejspíš 4+).
- **Zdroj:** PREDAVKA-HVEZDARNA.md oddíl 4d a 11; pokyn vedoucí 18. 12.

## Odpovědi Vojty na otázky Výzkumu 4–7 a název (18. 12., předal Výzkum)
- **Název:** Mirasky. V obchodech „Mirasky: Constellation Idle“, podtitul „Chart Your Sky Before Sleep“ (od 19. 12., dřív „Connect the Stars Before Sleep“).
- **Hudba:** procedurální v kódu, 0 $ (záložní placený balík se nekupuje).
- **Zvuky a animace:** podle 4d ok.
- **Zvuk při prvním spuštění:** zapnutý potichu.
- **Věk:** Vojta „4+ cílíme“, je v rozporu se Sítí her (13+, mimo Families). Výzkum doptává, jestli jde o hodnocení obsahu, nebo o cílení na děti pod 13 (Families, certifikované SDK, COPPA). **Do odpovědi se věk nemění.**
- **Zdroj:** zpráva relace Výzkum 18. 12.
- **Věk (upřesněno 18. 12.):** Vojta „Ajo, tak 13+“. Platí 13+ jako u celé Sítě her: App Store ručně 13+, Google Play cílová skupina 13+, mimo Families. Rozpor vyřešen, ZADANI Sítě her beze změny. Zdroj: relace Výzkum.

## Otázky d) 1 a 2 (18. 12., předal Výzkum)
- **Doslova:** „1B 2B – cílíme na škálu rovnou“.
- **Krok 0 (1b):** nové mechaniky zkusí jen Vojta a Anička.
- **Lidová jména (2b):** už ve v1, ve všech jazycích z 20, kde je podložený zdroj s vhodnou licencí; kde zdroj chybí, jméno se vynechá (nevymýšlí se). Pokud by to v1 výrazně zvětšilo, zeptat se Vojty.
- **Stále čeká:** schválení zadání (B0) a OK k instalaci JDK a Android nástrojů (otázky 1 a 4 ze zprávy 7:32).

## B0 schválena (18. 12. 7:49)
- **Rozhodnuto:** zadání Mirasky (Hvězdárna) včetně 4d schváleno; OK k instalaci JDK a Android command-line tools do uživatele hub (bez sudo, bez účtu).
- **Zdroj:** Vojta, DM 18. 12. 7:49, doslova „1Ano2Ok“. Ověřila vedoucí.
- **Dál:** krok 1 (data, jádro hry ve webu) souběžně s M1 krok 1 Sítě her (sit-sdk proti mocku, testovací mini hra); fáze 2 Směr Mirasky.

## Ladění ekonomiky po simulaci kroku 1 (18. 12., rozhodla vedoucí)
- **Rozhodnuto:** cíle ZADANI (tier 2 do 3. dne, Montáž 4.–5. den, atlas 9–15 měsíců, Expozice přednostně večer) zůstávají; mění se parametry, ne mechaniky. Přijímám návrhy 1 (tier 2 od ≥ 3 souhvězdí tieru 1), 2 (Montáž od 4. dne), 4 (pořadí řádků rytmu, doladit v kroku 2 tak, aby základní tahy ≥ 45 %) a 5 (Expozice před tierem 3 → aktuální cíl). Návrh 3: tempo atlasu zpomalit na 9–15 měsíců parametry (počet hvězd za návštěvu / cena dalších tierů), ověřit simulací v kroku 2.
- **Proč:** cíle jsou Vojtovy (předávka), simulace ukázala, že je současné parametry nesplní; mechaniky B2 neotevírá.
- **Dopad:** licence: HYG se nepoužívá, otázka na zveřejnění dat odpadá. Lidová jména ve v1 podle pokrytí Wikidata (CS 11/17; Kuřátka a Tři králové chybí, nedoplňujeme bez zdroje).
- **Kdo:** vedoucí Továrny; Vojtovi se ukáže v předání kroku 2.

## Rostoucí obtížnost přes nové prvky (18. 12., uživatel v relaci Továrna)
- **Rozhodnuto:** tempo atlasu (9–15 měsíců) se nemá řešit jen čísly. Mechaniky se smí postupně ztěžovat a přidávat prvky: hledání na větší ploše oblohy, pozorování dalekohledem (přiblížení slabších hvězd) apod. Začít lehce, obtížnost přidávat postupně (po tierech / dnech).
- **Zdroj:** zpráva uživatele v relaci Továrna 18. 12.: „Můžeme klidně ztížit postupně mechaniky, přidat nějaké prvky apod. Nutnost hledat na větší ploše, koukat dalekohledem apod. Začneme lehce a postupně přidáváme obtížnost“.
- **Dopad:** ruší omezení „B2 neotevírá mechaniky“ pro křivku obtížnosti; designér ji zahrne do variant směru, krok 2 ji ověří simulací (tier 2 do 3. dne a lehký začátek musí zůstat).

## Realistická obloha (18. 12., uživatel v relaci Továrna)
- **Rozhodnuto:** obloha co nejrealističtější (skutečné polohy, jasnosti a barvy hvězd, Mléčná dráha, přirozený soumrak a atmosféra). Ve v1 jedno pozadí a jedna reálná obloha; kupovaná pozadí až do budoucna. Ovládání a UI prvky zůstávají ve Smaragdu, jen obloha je realistická scéna (canvas), ne stylizace Smaragdu.
- **Zdroj:** zpráva uživatele 18. 12.: „obloha ať je co nejvíc realistická… teď jedno pozadí a jedna reálná obloha. Prvky zůstávají ve smaragdu, ale obloha je reál“.
- **Dopad:** varianty směru se liší UI a křivkou obtížnosti, ne stylem oblohy. Mléčná dráha a barvy hvězd potřebují zdroj s licencí (ověří vývojář dat).

## Překážky na obloze (18. 12., uživatel v relaci Továrna)
- **Rozhodnuto:** obtížnost mohou zvyšovat i překážky na obloze: „vláček“ satelitů, oblačnost, mlha, letadla, sezónně Santa (Vánoce) apod. Přibývají postupně podle křivky obtížnosti.
- **Zdroj:** zpráva uživatele 18. 12.: „Mechaniky může ztěžovat "vláček" spacex satelitů, oblačnost, mlha, letadla, santa apod“.
- **Poznámka vedoucí:** ve hře a v obchodech bez značek a log (ne „SpaceX“ ani „Starlink“, jen „vláček satelitů“). Realismus oblohy platí i pro překážky (Santa je jediná nadsázka, sezónní).

## Meteorický roj jako bonusová událost (18. 12., uživatel v relaci Továrna)
- **Rozhodnuto:** meteorický roj je bonusová událost (odměna, ne překážka). Realisticky podle skutečných rojů a jejich dat (Perseidy, Geminidy, Kvadrantidy…), radiant ve správném souhvězdí.
- **Zdroj:** zpráva uživatele 18. 12.: „A meteorický roj jako bonusová událost“.
- **Otevřené:** předávka měla Meteory až ve v1.1. Jestli roj patří do v1, nebo v1.1, se rozhodne na B2 podle odhadu práce (designér uvede v SMER.md).

## B2: směr C · Mapa tvé oblohy (18. 12. 11:34)
- **Co:** směr Mirasky je varianta C: tah hned po otevření, minimapa v HUD, výsledek a atlas na mapě skutečné oblohy nad hráčem, mapa jako domov mezi návštěvami.
- **Varianty:** A Okno do noci (atlas jako seznam), B Hvězdárna (úvod před každým tahem), C Mapa tvé oblohy (doporučila designérka, kritik i vedoucí).
- **Podle čeho:** H3, H4 (sbírka 88 a „tvoje obloha“ mají místo na obrazovce), tah 0 klepnutí od otevření, mapa nese křivku obtížnosti (hledání na větší ploše, mraky, roj).
- **Námitka kritika:** C je nejdražší (+2–3 dny proti A) a mapa na 320 px je malá. Záloha: A s mapou ve v1.1, rozhodne kontrolní bod spotřeby.
- **Jak ověřeno:** kritik B2 „pustit s úpravou“, všech 9 úprav zapracováno (578e97d). Volba doslova: „Jdeme variantou C“ (uživatel v relaci Továrna, 18. 12. 11:34).
- **Meteorický roj (rozhodla vedoucí podle SMER):** ve v1 v malé podobě (8 rojů, jen klepání, světlo a záznam v atlasu, 15 s, přeskočitelný). První kandidát k odsunutí do v1.1, když kontrolní bod spotřeby ukáže přetažení.
- **Dál:** fáze 3 Detail (designér, DETAIL.md), krok 2 herní jádro a simulace křivky (vývojář), data pro realistickou oblohu (Mléčná dráha, hvězdy do 6,5 mag, kalendář rojů), odchylky O-1, O-2, O-4, O-5, O-6, O-7 ke správci DS (změna Smaragdu jen po Vojtově OK).

## B3 prošla (18. 12.)
- **Co:** detail směru C (DETAIL.md, 35 stránek) prošel B3 na druhé přeměření (recenzent, cee84cf); nález 3 (R12, slupka přes ohyb) a 6 dvojek opraveny (ee448e2, minie 7ce75f2).
- **Zbývá:** #16 překlady ar/ja listů a slupky v kroku 3 před B5; kruh Expozice srovnat s vodítkem (alfa 0,7, tah 2 px); po Vojtově rozhodnutí o Smaragdu 1.7 přesunout toasty a listy na 704–839 px do počáteční půlky (D23 se změnila na levou). Podle kritika 1.7: v Mirasky posílat na koncovou stranu jen `.list-pozadi.nad-scenou` a `.pas` (generuj.py ř. 361), modální listy (Menu, Jak hrát, Atlas) nechat podle D23.
- **Čeká na Vojtu:** DETAIL oddíl 9 (po 88 souhvězdích, kdy souhlas s reklamou, Santa) a Smaragd 1.7.

## Detail, oddíl 9: odpovědi (18. 12.)
- **Doslova:** „1. B 2. Na druhé session v appce, reklamy se zapnou až později 3. A“ (uživatel v relaci Továrna).
- **1 Po 88 souhvězdích:** b) přijde nový cíl (ne jen pokračování). Jaký, navrhne designérka v DETAIL.md (bez nákupů, v rámci realistické oblohy); když půjde o novou mechaniku, ukáže se Vojtovi.
- **2 Souhlas s reklamou (UMP → ATT):** při druhé návštěvě v appce, ne při první. Reklama „jasná noc“ se zapne až potom, první návštěva je bez reklamy i bez dialogů.
- **3 Santa:** a) 25 světla jednou za rok, až po tahu.

## Krok 2: rozhodnutí vedoucí k návrhům vývojáře (18. 12.)
- **Rytmus „Mlhovina nejdřív 36 h po předchozí“:** přijato. Bez něj žádné ze 120 pořadí řádků nesplní zároveň základ ≥ 45 % a večerní Expozici. Jde o parametr rytmu, ne o novou mechaniku.
- **Tier 2 ve 3. dni 35/36 (Singapur, březen, start ve 22:00 → 4. den):** přijato jako okrajový případ. Přetékání kousku (změna mechaniky) se nedělá, kritérium se znovu ověří v kroku 0 na skutečném hraní.
- **Slabé hvězdy do 6,0 a 6,5 mag:** platí podle vývojáře (realistická obloha). DETAIL (4,5–5,0 a 5,5) se srovná s ním.
- **Rozptyl Mlhoviny 4,0× (mimo pásmo 1,8–2,5×):** ladit v kroku 0 podle skutečných hráčů, zatím beze změny.
- **Jména souhvězdí HI 14 a ID 3:** zdroj CC BY-SA nepoužívat (pravidlo licencí). Doplní se AI překladem s kontrolou druhým modelem v kroku 3.
- **Roje:** SDA a CAP mají maximum o 3 dny dřív než IMO 2027. Data maxim přepočítat pro každý rok ze sluneční délky (fakt, ne převzatý text). Orionidy a Leonidy zatím chybí, protože není zdroj radiantu s komerční licencí. Do B4 je dohledat (fakta z odborné literatury, s citací), jinak ve v1 6 rojů.
- **Ověření oblohy:** proti Astropy nejvýš 0,008° ve výšce a 0,061° v azimutu (1 800 srovnání). Hra nepočítá refrakci (až 0,19° u obzoru): přijato, rozdíl je pod velikostí hvězdy na displeji.

## Nový cíl po 88 souhvězdích a Smaragd 1.7 (18. 12.)
- **Doslova:** „1.A pak C. B jako možnost kdyby si to chtěl někdo projít. 2a všude“ (uživatel v relaci Továrna).
- **Cíl po 88:** nejdřív a) druhý atlas Messier (110 objektů, bez nové mechaniky), potom c) obloha z 8 skutečných hvězdáren (nová mechanika postupu, schválena). b) „88 podruhé dalekohledem do 6,5 mag“ jako volitelný režim pro toho, kdo chce.
- **Verze (rozhodla vedoucí):** atlas trvá 9–15 měsíců, ve v1 tedy stačí náčrt mapa-88 s ohlášením dalšího cíle. a) přijde v aktualizaci nejpozději 8 měsíců po vydání, c) a b) po ní. Vývojář drží datový model atlasu obecný (katalog objektů, ne jen 88 souhvězdí).
- **Smaragd 1.7:** schválen celý: ikony menu a profil, list na střední šířce od 704 px v počáteční půlce, všechny výjimky Mirasky (O-1, O-2, O-4, O-5, O-7, Jak hrát jako 4 řádky). V Mirasky zůstává `D23 = True`.

## Kontrola oblohy lidmi zatím ne (18. 12.)
- **Doslova:** „Nic nepřipravuj, zatím to kontrolujeme automaticky s internetem“ (uživatel v relaci Továrna).
- **Platí:** žádná prosba hvězdárně ani kroužku. Obloha se ověřuje automaticky proti nezávislým zdrojům (Astropy, kalendář IMO, další veřejné katalogy) jako součást testů v každém kroku.

## První hraní v telefonu: přání (18. 12. odpoledne, uživatel v relaci Továrna)
- **Doslova:** „1. Noční obloha - chci zoomovat a chci otáčet. 2. Proč si nemůžu otevřít další znamení? 3. Každé znamení má mít svou bohatou kartu - popis, historie, astronomické fotky, význam pro jiné kultury (sdílení a škálování mezi jazyky)“.
- **1 Přiblížení a otáčení oblohy:** na mapě i na nebi dvěma prsty přiblížit (pinch) a otočit, jedním prstem posun mimo tah. Tah jedním prstem zůstává; gesta se nesmí plést s tahem (tah začíná jen na hvězdě aktuálního kousku). Navrhne designérka, postaví vývojář.
- **2 Další souhvězdí:** odpověď čeká na upřesnění (viz relace); dnes je kousek za návštěvu a další návštěva až po pauze.
- **3 Karta souhvězdí:** ke každému z 88 (a později Messier) bohatá karta: popis, historie, astronomické fotky, význam v jiných kulturách. Texty jednou, sdílené ve všech 20 jazycích (AI překlad + kontrola druhým modelem). Fotky jen s licencí pro komerční použití (např. ESO, NASA, NOIRLab CC BY nebo PD), texty vlastní z ověřených faktů (ne převzaté CC BY-SA), kultury jen ze zdrojů s vhodnou licencí a bez NC/ND (pravidlo ZADANI). Rozsah a odhad dní předloží designérka a vývojář; zařazení do v1 nebo aktualizace rozhodne Vojta podle odhadu.

## Tempo je moc pomalé, přidat notifikace (18. 12., uživatel v relaci Továrna)
- **Doslova:** „To je moc dlouhé, lidi tak dlouho nevydrží, smažou to. Pracuj s notifikacema taky.“ (reakce na vysvětlení: kousek za návštěvu, další návštěva po pauze, „příště za asi 8 h“, atlas 9–15 měsíců).
- **Co se mění:** cíl atlasu 9–15 měsíců a dlouhé čekání mezi návštěvami se ruší. Nový rytmus: víc hraní v jedné návštěvě a kratší čekání; konkrétní varianty (délka atlasu, čekání, počet tahů za návštěvu) s doporučením předloží designérka s vývojářem po simulaci, rozhodne Vojta.
- **Notifikace:** zpět do rozsahu v1 (ZADANI je měl mimo rozsah). Lokální notifikace bez serveru v appce (Capacitor Local Notifications), na webu jen tam, kde to platforma umí (iOS jen nainstalovaná PWA). Žádost o povolení až po první dokončené návštěvě, ne při startu. Typy: obloha je připravená, roj dnes v noci, jasná noc. Nejvýš 1 denně, ticho 22:00–7:00 podle místního času hráče, vypnutí v Nastavení.
- **Dopad:** sit-sdk potřebuje `notifications` (minor verze rozhraní, ROZHODNUTI Sítě her 24), ekonomika a simulace kroku 2 se přepočítají.
- **Upřesnění (18. 12.):** „Čekačka může být, ale ne tak dlouhá“. Čekání mezi návštěvami zůstává jako mechanika, jen kratší; varianty ho nemají rušit.

## Ukázka bez čekání a výběr souhvězdí (18. 12., uživatel v relaci Továrna)
- **Doslova:** „v ukázce dělejme že tam nic není, chci to testovat víc. Zároveň mi není na první dobrou jasné, jak si vyberu další znamení“.
- **Ukázka:** náhled v Domově běží s `?ukazka=1`: „Dobrou noc“ posune herní čas o 8 h a hned začne další návštěva (mirasky, ověřeno na Macu). Ve hře pro obchody se to nezapíná.
- **Výběr souhvězdí:** dnes hra vybírá sama a hráč to nepozná. Designérka navrhne, jak si hráč vybere další souhvězdí (z mapy nebo atlasu) a jak je to poznat napoprvé.
- **Karta souhvězdí, zdroje (rozhodla vedoucí):** kultury psát vlastními slovy z literatury s citacemi, CC BY-SA a NC/ND nepoužívat; fotky jen ESO a ESA/Webb (CC BY 4.0), NOIRLab a ESA/Hubble až po ověření licence; celé souhvězdí kreslit z dat hry, fotky jen k objektům. Odhad 88 karet asi 15 dní (vývojář, 3326bf7).

## „Tvoje obloha“ podle polohy telefonu (18. 12., uživatel v relaci Továrna)
- **Doslova:** „Your sky - budeme brát podle Geo telefonu“.
- **Co:** mění ZADANI (GPS mimo rozsah, poloha z časového pásma). Obloha a „dnes nad tebou“ se počítají z polohy telefonu.
- **Podmínky (vedoucí):** jen hrubá poloha (Android `ACCESS_COARSE_LOCATION`, iOS „přibližná poloha“, web Geolocation s nízkou přesností), zaokrouhlit na 1° a uložit jen v zařízení, nikam neposílat. Žádost o povolení s vysvětlením až v kontextu (při první mapě nebo v Nastavení), ne při startu. Bez povolení nebo při chybě platí dnešní výpočet z časového pásma a ruční volba. Do obchodů: popis použití polohy (iOS `NSLocationWhenInUseUsageDescription`, Google Data safety: přibližná poloha, jen v zařízení). Kontrola soukromí před vydáním to zahrne.
- **Dopad:** sit-sdk nebo hra potřebuje `location` (na webu Geolocation API, v appce Capacitor Geolocation); tiery „tvoje obloha“ se přepočítají z polohy (pásmo po 10° zůstává pro tiery, přesná poloha jen pro vykreslení oblohy).

## Rytmus, upozornění a název (18. 12., uživatel v relaci Továrna)
- **Doslova:** „A, B,A“ (otázky: rytmus a/b/c, kdy žádat o upozornění a/b, název „Tmavá noc“ a/b).
- **Rytmus:** A: 2–3 kousky za návštěvu, 1 kousek za 45 min, atlas asi 5–7 týdnů (čísla potvrdí simulace vývojáře).
- **Žádost o upozornění:** b) po první dokončené návštěvě (při „Dobrou noc“).
- **Název:** upozornění na tmavou oblohu se jmenuje „Tmavá noc“, „Jasná noc“ zůstává reklamě.
- **Vedoucí:** aby nepřišly dvě žádosti naráz, žádost o polohu se přesouvá na první otevření mapy (ne na konec 1. návštěvy); obě žádosti mají vlastní vysvětlení před systémovým dialogem.

## Světlo za přesnost, animace, Smaragd 2.1 (18. 12., uživatel v relaci Továrna)
- **Doslova:** „Počet lightů je za přesnost nakreslení. Dodělej animaci když to nakreslíš dobře-špatně, animace škáluj. Smaragd 2.1 ok“.
- **Světlo:** odměna za tah se odvíjí od přesnosti nakreslení (spojené hvězdy, odchylka čáry, přesné tahy), ne jen od počtu hvězd. Vzorec navrhne vývojář, ekonomiku ověří simulace rytmu A.
- **Animace výsledku:** po tahu animace podle přesnosti, plynule škálovaná (od nepovedeného po perfektní: intenzita, délka, částice, zvuk). Respektovat Omezit pohyb, strop návštěvy 60 s.
- **Smaragd 2.1:** schválen podle doporučení: 1a ikona `minus` do sady (D32), 2a všechny výjimky Mirasky (skleněná kapsle +, −, sever 44 px, kompas, obrázky s kreditem v kartě, souhvězdí v kartě). Ověřila vedoucí, zpráva v relaci Továrna.

## B5 po kroku 4 prošla (18. 12. večer)
- **Co:** hratelná ukázka po kroku 4 (rytmus A, světlo a animace podle přesnosti, výběr souhvězdí, gesta, poloha, upozornění, 5 karet, ukázka bez čekání) prošla B5. Trojky #1 a #2 opraveny a ověřeny retestem; N1 (R13) opraven v 3ee2ecd s měřením prohlizec.js 6/6 (390 a 720, cs/ar/ja), jak tester podmínil.
- **Zbývá:** #8 nereprodukováno; minimapa bez otočeného výřezu; jména hvězd jen latinkou; #13 fotky celého souhvězdí (rozhodnutí: zatím kreslit z dat); 83 dalších karet souhvězdí (~15 dní); kontrola překladů rodilými mluvčími (data/preklady/KONTROLA.md); upozornění na webu bez serveru nedoručí (až appka).

## Poloha bez ptaní (18. 12. večer, uživatel v relaci Továrna)
- **Doslova:** „Proč se ptát? Rovnou to zjisti prostě. vem si ty data“ (odpověď na otázku z uživatelského testu: kdy ukázat dialog o poloze).
- **Co:** hra se na polohu sama neptá. Polohu bere bez dialogu z časového pásma a regionu zařízení (pásmo po 10°, jak bylo v zadání), což na oblohu stačí. Pokud už systém polohu povolil (Permissions API `granted`, v appce povolené dříve), hra si ji vezme tiše. Přesná poloha se dá zapnout v Nastavení. Systémový dialog jde vyvolat jen odtud.
- **Proč ne GPS rovnou:** prohlížeč i Android/iOS vždy ukážou vlastní systémový dialog, nejde ho přeskočit. Poloha podle IP by poslala data ven, což porušuje „nic neodchází“.
- **Jak ověřeno:** uživatelský test kolo 1, kde všechny 3 persony dialog po souhlasu s reklamou rušil.

## B5 noc 19. 12. prošla po opravách (rozhodla vedoucí)
- **Co:** brána B5 nočních změn (UT1, UT2, zvuk, minimapa, šipka, feedback/analytika, karty dávka 2) prošla po opravách v mirasky c69c72e.
  - [A] R13 u souhlasu: prohlizec.js 6/6 (cs, ar, hi × 390, 720), jediné hlavní tlačítko.
  - Ukázka dá Mlhovinu, Expozici i roj do 16 návštěv pro 5 startovních dat.
  - Dvojky jsou opravené, jedničky opravené až na #8.
- **#8:** technická příloha exportu zpětné vazby zůstává anglicky. Je pro vývojáře a pochází ze sdíleného sit-sdk, takže překlad nemá přínos.
- **Neověřeno:** světlý režim, 320 a 360 px u B5, Z2 simulátory (čeká na skripty, které spustí Vojta), Z3 skutečný dotyk.

## Návrh: Jižní kříž v 1. skupině pro jižní start (19. 12., vývojář, UT3 B7) — NÁVRH, rozhodne vedoucí
- **Stav:** neimplementováno. Kritérium tieru 1 v ZADANI (N) je pevné: „tvoje“ a v sezóně (sd ≤ 3 h, doplnění ≤ 6 h od hvězdného času ve 21:00 dne prvního spuštění), řazení podle jasných hvězd. Crux (RA 12,5 h) je pro start v prosinci a lednu mimo sezónu (sd ~8 h), proto ho Sydney 15. 1. dostane až v pozdější skupině. Cas na severu je v 1. skupině jen proto, že je v sezóně, ne jako výjimka. Pevný test ZADANI „tier 1 splňuje kritérium“ by výjimka porušila.
- **Návrh odchylky:** pro |φ| ≥ 15° jih přidat do 1. skupiny Crux jako 9. souhvězdí (nebo místo posledního z 8), když je „tvoje“, bez ohledu na sezónu. Obdobně pro sever nic (Cas, UMa jsou kolem pólu v tieru 3). Dopad: změna obloha.js a data/tiery.py (parita), úprava pevného testu tierů. Odhad 1 h.
- **Alternativa bez odchylky:** nechat pravidla a v hledání (UT3 B5) a v atlasu Jižní kříž snadno najít, což je hotové.

## Přepočet 1. skupiny při změně oblohy (19. 12., vývojář, UT3 B6)
- Při změně pásma o víc než 10° (ruční šířka, polokoule, poloha telefonu) proti pásmu 1. skupiny: když hráč v 1. skupině dokončil nejvýš 1 souhvězdí, přepočítá se všech 8 skupin pro novou oblohu. Jinak se jako dřív (DETAIL 11.6) přeskupí jen zavřené a Nastavení nabídne „Začít s mou oblohou“, který přepočítá všechny skupiny. Hotová souhvězdí zůstávají hotová vždy.
- Odchylka od ZADANI („Tiery se spočítají při prvním spuštění a zamknou“) je jen pro tento případ, na pokyn vedoucí z UT3.

## Rozhodnutí vedoucí k UT3 (19. 12. noc)
- **Crux v 1. skupině na jihu: ne.** Platí pravidlo 1. skupiny ze ZADANI (v sezóně, s testem). Crux je pro jižního hráče v „Kolem tvého pólu“. Najde se hledáním a přes „Ukázat na obloze“. Vrátíme se k tomu, pokud skuteční jižní testeři potvrdí totéž co Mia.
- **Přepočet 1. skupiny při změně oblohy o víc než 10°** (nejvýš 1 hotové souhvězdí): přijato jako výjimka z „tiery se zamknou“. Jde o opravu chybného startu, ne o cestování.
- **Natočení souhvězdí podle skutečné oblohy** (sever i jih): přijato.
- **Písmo v rem ve hře (O-mirasky-16):** jde o odchylku od Smaragdu (px), proto musí projít relací Design systém a Vojtovým OK. Ve hře zůstává jen v náhledu, dokud to nebude rozhodnuto. Návrh: Smaragd 2.2 s rem a velikostmi podle systému. Připraví správkyně DS.

## Smaragd 2.2 zaveden, O-mirasky-16 ukončena (19. 12., správkyně DS)
- Vojta schválil Smaragd 2.2 v chatu („Ano, přijmout“, ověřila vedoucí). Zavedeno do `~/minie/projekty/design-system/`: škála `--vel-*` v rem, šedý text nejméně `--vel-s`, odznak a iniciály v em, hlavička karty se zalamuje, popisek lišty nejvýš 18 px. Návrh a měření: `navrhy-ds/smaragd-2.2.md`.
- **O-mirasky-16: ukončena.** Převod škály a minimum 14 jsou teď ve Smaragdu. Úkol pro vývojáře: v `hra/hra.css` odstranit vlastní blok `:root { --vel-*: …rem }` a převzít tokeny ze Smaragdu. Pravidla 14 px pro `.cislice span` a `.pole small` jsou teď v DS. Hra si nechá jen svá vlastní pravidla (`.jasna .slabe`, `figure.foto small` a odsazení v rem). Vzhled se tím nezmění, hodnoty jsou stejné.

## Jméno balíčku (19. 12.)
- Vojta: „Balíček OK“, appId cz.sitter.mirasky platí pro iOS i Android.

## Karta jako odměna (Vojta, 19. 12.)
- Detaily v kartě souhvězdí jsou vidět až po správném nakreslení, karta je odměna. Před nakreslením jen název, náhled a kdy/kde je vidět.
- **Provedení (vývojář, 19. 12.):** karta se odemkne, když tah dokončí souhvězdí s aspoň 1 hvězdičkou (přesnost ≥ 0,40, stejný práh jako `PRAHY_HVEZD[0]`). Zamčená karta (Atlas, hledání, mapa, výsledek) ukazuje název, siluetu, pruh kousků, „kdy je dnes vidět“, tlačítka Spojit a „Ukázat na obloze“ a výzvu „Spoj celé souhvězdí aspoň na jednu hvězdičku…“. Nejjasnější hvězdu, příběh, fotky, kultury ani zdroje nezobrazí. Okamžik odemčení na výsledku: štítek „Odemčená“ u řádku karty, zvonek s hlasitostí a délkou podle přesnosti, vibrace od 0,7. Souhvězdí dokončená ve starších uloženích zůstávají odemčená.

## Návrh: dokončení souhvězdí pod 1 hvězdičkou (19. 12., vývojář) — NÁVRH, rozhodne vedoucí
- **Dá se to.** Kousek se započítá, když tah spojí všechny hvězdy, přesnost na to vliv nemá (jen na světlo a hvězdičky). Poslední kousek s přesností pod 0,40 tedy souhvězdí dokončí a karta zůstane zamčená. Hotové souhvězdí přitom nejde nakreslit znovu (tlačítko Spojit se u hotového skrývá), takže zamčená zůstane navždy.
- **Varianty:**
  - A) Kousek se započítá až od 1 hvězdičky, pod tím je to jako neúplný tah (zkusit znovu). Jednoduché a sjednotí „správně“ všude. Dopad: jádro jadro.py a jadro.js s paritou, tuning světla.
  - B) U hotového souhvězdí se zamčenou kartou nabídnout „Nakreslit znovu a odemknout“ (jeden tah celého obrysu, bez světla). Dopad: nový druh plánu, texty ve 20 jazycích.
  - C) Odemknout i pod 0,40, protože dokončení samo stačí. To je proti pokynu.
- **Doporučení:** A. Teď platí přísné pravidlo z pokynu, bez únikové cesty.
- **Rozhodla vedoucí (19. 12.): B.** Hra má pravidlo „prohrát nejde“ a v UT3 třesoucí se ruka (Jaroslav) chválila, že tah odpouští, proto A ne. Kousek se dál započítá při spojení všech hvězd. Když souhvězdí skončí pod 0,40, výsledek i karta nabídnou „Nakreslit znovu a odemknout“: jeden tah celého obrysu bez světla, opakovat lze kdykoli a odemčení přijde při ≥ 0,40. C ne, karta zůstává odměnou za správné nakreslení (Vojta).

## Prémiové oblohy ze známých děl (Vojta, 19. 12., návrh, čeká na volbu)
- **Doslova:** „Premium features - za platby - souhvězdí a mapy oblohy ze známých děl, filmů a her -> typicky z pána prstenů nebo třeba z Duny/MassEffectu apod.“
- **Překážka:** Pán prstenů, Duna i Mass Effect jsou chráněná díla a značky (Tolkien Estate / Middle-earth Enterprises, Herbert Estate / Legendary, EA / BioWare). Jejich souhvězdí, jména a mapy bez licence prodávat nesmíme, licence jsou drahé a malému studiu je obvykle nedají.
- **Varianty:**
  - A) Volná díla: mýty a eposy (Homér, Ovidius, Gilgameš, Kalevala, Tisíc a jedna noc), obloha Julese Vernea a H. G. Wellse, Burroughsův Barsoom (ověřit stav práv po zemích).
  - B) Skutečné historické oblohy: čínská, arabská, polynéská navigační, egyptská, inckých „temných souhvězdí“ a Ptolemaios. Data už částečně máme z karet.
  - C) Vlastní fantasy a sci-fi světy Sítě her: originální oblohy „ve stylu“ bez převzatých jmen a tvarů.
  - D) Oblohy událostí: noc přistání Apolla 11, narození, svatby (zadá hráč datum a místo).
  - E) Licence u držitele práv (jen dotaz, bez závazku). Dlouhé a nejisté.
- **Platby:** nákup v aplikaci (App Store / Google Play) potřebuje placený vývojářský účet. Ten je v plánu na týden 2.
- **Rozhodl Vojta (19. 12.): „ABCD - udělej výzkum, připrav to dneska v noci“.** E (licence) ne. Výzkum: výzkumná relace → VYZKUM-PREMIUM.md. Příprava v noci: designérka balíčky a obrazovka obchodu, datový model „obloha“ obecný (katalog), vzorky obsahu. Platby až s placeným účtem (týden 2).

## Onboarding: upozornění v 1. a 3. návštěvě (19. 12., designérka) — NÁVRH, rozhodne vedoucí
- **Rozpor:** rešerše onboardingu (doporučení 5) chce žádost o upozornění až ve 3. návštěvě, platné rozhodnutí 18. 12. („A, B, A“) ji dává k „Dobrou noc“ po 1. návštěvě. Souhlas s reklamou je podle Síť her 30 ve 2. návštěvě na výsledku.
- **Sjednocení:** platí rozhodnutí 18. 12. (1. návštěva, vlastní list před systémovým dialogem). Cíl rešerše se splní tím, že každá žádost je v jiné návštěvě a přijde po vlastní akci hráče. Kdo v 1. návštěvě řekne „Teď ne“, dostane ve 3. návštěvě poslední tichou nabídku jako přepínač v listu „Obloha počká“, bez okna. Ve 2. návštěvě se na upozornění neptáme. Na webu bez PWA vůbec.
- **Podrobnosti:** ONBOARDING.md, oddíl 2 a kroky 1.9 a 3.3.
- **Rozhodla vedoucí k onboardingu (19. 12.):**
  - Návrh designérky je přijat. Upozornění se nabídnou v 1. návštěvě u „Dobrou noc“ se skutečným časem dalšího kousku. Po „Teď ne“ přijde jedna tichá nabídka ve 3. návštěvě, pak už nic.
  - Souhlas s reklamou zůstává ve 2. návštěvě. Nová návštěva se počítá od 4 h, ne od 15 min.
  - Odlišuje se to od rešerše (3. návštěva), protože Vojta chce notifikace kvůli tempu. Zprávu „za světlo se nic neplatí“ přeformulovat, ať platí i s prémiovými oblohami.
  - 48 dp jde jako návrh do relace Design systém.

## Dalekohled (Vojta, 19. 12.)
- Doslova: „K čemu je vlastně telescope?“, pak volba „B“: dalekohled zůstává nabízený, ale jednou větou a malou ukázkou řekne přesně, co udělá, s konkrétním účinkem v číslech (o kolik víc hvězd, od kdy slabé hvězdy a kruh za prstem).
- K tomu: list zespodu musí jít vždy skrýt (Vojta: „Bottom sheet nelze skrýt“).

## Rychlý kvíz při návratu (Vojta, 19. 12.)
- Doslova: „když se vrátíš do appky, tak ti to dá rychlý kvíz z těch co už máš vyplněné - přiřaď souhvězdí, učí tě to jak vypadají.“
- Návrh: designérka (QUIZ v ONBOARDING/DETAIL), pak vývojář.

## Všechny spojnice vždy (Vojta, 19. 12.)
- Doslova: „Někdy tam nejdou spojit všechny spojnice … Vždycky by měl uživatel spojit úplně všechny dots tak jak to souhvězdí má. nesmí se stát, že tam je samotná hvězda.“
- Data: žádná hvězda bez spojnice (ověřeno na 88). 33 souhvězdí potřebuje víc tahů (And 4, Ara a Cen 3, …). Chyba je tedy v mechanice tahu nebo v rozdělení na kousky, ne v datech.

## 19. 12.: příznaky a vývojářské menu (Vojta)

- **Příznaky** jsou v `meta.flagy`, výchozí hodnoty v `hra/parametry.json › flagy` podle sestavení. Release je obchod a web. Debug je debug build appky, `?ladeni=1` nebo `sestav_native.py` bez `MIRASKY_RELEASE=1`. Nahled je náhled v Domově.
- **`limit`** řídí zásobník, čekání 45 min a „Obloha počká“. Do vydání je vypnutý v debug i v náhledu a v release je zapnutý. Pro build do obchodu je nutné `MIRASKY_RELEASE=1`.
- **Výjimka z 20 jazyků:** vývojářské menu je jen anglicky (ladicí nástroj, `lang="en" dir="ltr"`). V debug ho je vidět vždy, jinak se odemkne 7 klepnutími na verzi v Titulcích. Používá jen komponenty Smaragdu (`.spinac`, `.tlacitko`, `.karta`) a nemá hlavní tlačítko.

## Ikona (Vojta, 19. 12.)
- Doslova: „B“, směr okno do vlastní oblohy (navrhy/ikona/b-*). Ikona je bez kočky. To je odchylka od README Smaragdu (Větve značky), jde do relace Design. Finální ikonu a splash dělá designérka až po jejím závěru.

## Po UT kole 4 (rozhodla vedoucí, 19. 12.)
- Vývojářské menu je v náhledu dostupné přes Nastavení › Developer.
- Souhlas s reklamou ve 2. návštěvě až po oslavě, tedy po klepnutí na výsledku.
- Na jihu se při přepnutí přepočítají skupiny, první souhvězdí musí být nad obzorem.
- Čísla na kartě (2/14, 0/13) se nepodařilo zreprodukovat. Ověří UT kolo 5.
- **Kvíz (73af242):**
  - Typ C (mapa) je odložený, místo něj typ A.
  - Výjimky po otevření z upozornění a při čtečce zatím nefungují, appka příznak nenastavuje. Doplnit s nativním mostem.
- **Ikona B schválena (Vojta, Smaragd 2.3.1):** ikona hry do obchodu je bez kočky, kočka je na splashi a v menu. Čára souhvězdí je --oci.

## Redesign listů a výběru (Vojta, 19. 12.)
- Doslova: „redesign bottom sheetů a mechanik výběru konstalací karet apod. Je to na mě mega nepřehledné a nechápu co se po mě kde chce. Nech si to vyzkoumat továrnou a navržené řešení implementuj.“
- Postup: audit a rešerše vzorů (designérka + Impeccable), návrh REDESIGN-LISTY.md, kritik, implementace (vývojář), UT kolo 5. Vojta chce rovnou implementovat, další OK nečeká.

## Navigace a sloveso (Vojta, 19. 12.)
- Vojta doslova „Ano vše ano“ (v relaci Výzkum) na návrh VYZKUM-NAVIGACE.md:
  - navigace **V1 „Rohy a jedno menu“**, bez spodní lišty;
  - hlavní sloveso **Zmapovat / Chart** ve 20 jazycích (navrhy/navigace/SLOVESO.md);
  - list výběru „Kam teď?“ a živý pohled se jmenuje „obloha“;
  - podtitul v obchodech „Chart Your Sky Before Sleep“ (nahrazuje „Connect the Stars Before Sleep“).
- Body D-n1 až D-n4 (značka v HUD, sklo HUD, avatar, mapa dole) jdou přes relaci Design. Do jejího OK jsou jen v CSS hry.

## Audit 20. 12.: hodnocení a série (Vojta, 20. 12., „1 a, 2 a“)
- **Hvězdičky podle přesnosti** pro všechny, režim Zen bez čísel jako volba. Nic se neodečítá.
- **Denní souhvězdí se sérií bez trestu:** vynechaný den sérii nesmaže, jen ji neprodlouží.
- Ostatní části auditu (B, hledání, album, „Dnešní noc“, E, F) tím schválené nejsou.
- **Zbytek auditu schválen (Vojta, 20. 12., „A ano zařaď“):** jazyk podle telefonu, hledání, album a „Dnešní noc“, velikost písma, drobnosti. Pořadí: audit-d, c9, b, c, e, f. 48 dp a nové komponenty alba jdou napřed přes relaci Design.
- **Odkazy ve zdrojích jsou klikací (Vojta, 20. 12.).** Na herním portálu zůstává jen text.

## Prémiové balíčky a Celé nebe (Vojta, 20. 12., předala hlavní Minie, zapsáno v ~/minie/data/ukoly-vojta.md)
- **„ok 1 2“:** Řecké mýty I (59 Kč) = 12 celých postav podle Arata a nové karty podle Ovidia a Hygina. Moje noc (89 Kč) = planety a Měsíc ve správné fázi pro datum, čas a místo.
- **Čínská obloha bude zdarma.** Před vydáním zůstává kontrola licence CC BY-SA právníkem.
- **„Celé nebe“ zúžit:** Vojta řekl „jsem s tím v pohodě“, je to výklad, ne výslovné ano. Návrh textu níž, do hry zatím nedávat.
  - Dnes: „všechny oblohy vydané v Mirasky“ (slibuje i budoucí).
  - Návrh: „Všech 5 placených obloh z této nabídky. Pozdější oblohy v ceně nejsou.“ Seznam obloh vypsat přímo pod cenou.
- Není to souhlas s vydáním, platbami ani zakládáním účtů. Nákup zůstává atrapa jen ve vývojové verzi.
