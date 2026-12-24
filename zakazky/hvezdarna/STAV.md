# Stav: Mirasky (Hvězdárna)

## 2026-12-18 · Krok 1: data a ekonomika (vývojář)

Repo `~/kod/mirasky`, commit `eff47f3` (nepushnuto). Herní jádro ještě není, tahle část jsou data, výpočet oblohy (Python i JS pro hru) a simulace. Testy: `python3 -I -m unittest discover -s testy -t testy` → **41 testů OK, 4 očekávaná selhání** (kritéria ZADANI, která s parametry ze ZADANI nevyjdou, viz Simulace).

### Co prošlo (kritéria A)
- **Data:** 88 souhvězdí; všech 697 HR z čar je ve hvězdách (Wikidata, 100 % poloh); jména ve 20 jazycích bez prázdných (u 17 souhvězdí zatím anglický zástupce, viz Jména); `mirasky-data.json` 210 KB (gzip 70 KB) < 300 KB; žádný zdroj NC/ND ani BY-SA.
- **Tiery, pevný test 15. 1. 2027 21:00:** každé z 88 právě jednou, tier 1 splňuje kritérium, Praha má Ori, Tau, Aur, Sydney Ori a CMa, Praha nemá v 1–6 Cru/Oct/Men, Sydney nemá v 1–6 UMi/Cas/Cep, Singapur má „Nejjasnější hvězdy“ místo „Kolem tvého pólu“, po změně pásma se tiery nepřehází (mění se jen „dnes nad tebou“).
  - Tier 1 (pořadí hraní od nejkratšího tahu): Praha Ari, Cam, Aur, Per, Tau, Cet, Gem, Ori · Sydney Hyi, Ari, Lep, Pup, CMa, Gem, Ori, Eri · Singapur Ari, Aur, Per, Pup, CMa, Gem, Ori, Eri.
- **3 lokace × 12 dat:** pokaždé 88 jednou, tier 1 podle kritéria, negativní kontroly Prahy a Sydney platí po celý rok; spouštěč Mlhoviny najde mlhovinu v tierech 1–2 ve všech 36 případech (Sgr a Tau jsou vždy v tieru 1 nebo 2), před 3. dnem a bez tieru 2 nic; Expozice má pól (Praha sever proti hodinám, Sydney jih po směru, Singapur náhradní bod).
- **JS = Python:** `hra/obloha.js` dává ve všech 36 případech stejné tiery, štítek, mlhovinu i pól jako `data/tiery.py`.
- **Rytmus (30 dní, 36 oblohy):** nikdy 2× po sobě stejná nová mechanika, žádná Mlhovina ±3 dny kolem úplňku, základ od 2. týdne 55–67 %.

### Předpoklady, které ZADANI neurčuje (N, zapsané v kódu)
Šířka se před výpočtem zaokrouhlí na pásmo po 10° (Praha 50, Sydney −30, Singapur 0), aby šlo tiery spočítat jen z uloženého pásma. Tier 3 = střed souhvězdí cirkumpolární (δ·sgn φ ≥ 90 − |φ|). Tier 4/5 = „tvoje“ s ≥ 5 body, dělené sd ≤ 6 h. Tier 7 = ≥ 6 bodů. Bez pásma i regionu výchozí šířka 45° s. (hráč změní ručně). „Body“ = různé hvězdy čáry, „tah“ = body čar včetně návratů. Uvnitř každého tieru od nejkratšího tahu (i v tieru 1; kritérium rozhoduje jen o výběru).
Postřeh pro B2: Praha má tier 4 jen se 3 souhvězdími a v „Druhá polokoule: velká“ jsou i Lep, CMa a Hya, protože pravidlo „≥ 80 % hvězd nad 20°“ je z 50° s. š. přísné.

### Licence a zdroje
| Co | Zdroj | Licence |
|---|---|---|
| Hvězdy: polohy, V, B−V | Wikidata, dotaz na všech 9 110 HR | CC0 |
| Čáry 88 souhvězdí | ConstellationLines (van der Sluys), commit 158ea7c, soubor `.dat` (CSV v témže commitu nemá druhou čáru Cru) | CC BY 4.0 |
| Hranice IAU (jen při sestavení) | VizieR VI/49 `constbnd.dat` (B1875) přes zrcadlo CfA; cdsarc 18. 12. vracel 404 | CDS, s poděkováním |
| Mlhoviny | Wikidata (polohy, jména), přiřazení k souhvězdí podle VI/49, tvary procedurálně | CC0 |
| Jména hvězd (324) | IAU WGSN | CC BY podle hlavičky souboru (formální licenci IAU jsme nenašli) |
| Pásmo → šířka | IANA tz 2026f (zone1970.tab + backward) | public domain |
| zh-hans u 74 jmen | OpenCC TSCharacters (převod ze zh-hant) | Apache 2.0 |

- **Hvězdy:** CC0 varianta platí. Hvězdy čar mají 100 % poloh ve Wikidata, takže **HYG se nepoužívá a není co zveřejňovat** (otázka d3 pro Vojtu odpadá). Jasnost V: 686 z 697 z Wikidata, 1 z WGSN (δ Vel), 5 z Gaia G ve Wikidata (přibližně V), **5 hvězd bez jasnosti** (HR 4058 γ2 Leo, 4844 β Mus, 5704, 7592, 8386; Wikidata ani SIMBAD nemají V u soustavy, jen u složek). Hra je nakreslí výchozí velikostí. Kritérium tieru 1 to nemění, hraniční je jen β Mus (asi 3,0 mag). Pozadí: 8 881 z 9 110 HR má V (97,5 % ≥ 95 %), v datech 2 862 hvězd do 5,5 mag.
- **Kontrola hranic:** 694 z 697 hvězd čar leží podle VI/49 ve svém souhvězdí (3 sdílené hvězdy, např. Alpheratz), všech 35 mlhovin souhlasí s polem „souhvězdí“ ve Wikidata.
- **Mlhoviny:** katalog v1 má 35 oblastí tvorby hvězd po celé obloze (M42, M43, M78, NGC 1977, M8, M20, M17, M16, M45, NGC 7000, IC 5070, Rozeta, NGC 2264, Carina, NGC 3603, Tarantule, Srdce, Duše, NGC 281, IC 1396, Kalifornie, IC 405, NGC 1333, NGC 6334, NGC 6357, IC 4628, IC 2944, NGC 6188, NGC 346, IC 2177, NGC 7635, IC 4604, NGC 6559, NGC 3576, NGC 6820). Bez obrázků třetích stran. Typy z Wikidata jsou místy chybné (NGC 6559 a NGC 346 mají „galaxy“), proto ve hře nejsou. Licenci by podle ZADANI měl ještě potvrdit Výzkum.

### Jména souhvězdí ve 20 jazycích
Přímo z Wikidata: EN, ZH-Hant, ES, FR, DE, JA, KO, RU, IT, TR, AR, TH, VI, PL, NL, CS po 88. PT-BR: 25 vlastních, 63 z `pt`. ZH-Hans: 14 vlastních, 74 převodem ze zh-hant přes OpenCC (kontrola na 16 jménech, která mají obojí: 14 shodných, Aqr 宝瓶座 vs. 水瓶座 jsou obě běžná jména, u Dor má Wikidata v zh-hans tradiční znaky). **Chybí:** HI 14 (Crt, Crv, LMi, Lac, Men, Mic, Nor, Oct, Pyx, Ret, Sex, Sge, Vol, Vul), ID 3 (Pup, Pyx, Ret). Zatím mají anglického zástupce se značkou `chybi`, doplní se v kroku 3 (AI překlad + kontrola).

### Lidová a tradiční jména (Vojta 2b: všude, kde je podložený zdroj)
Zdroj: štítky a aliasy 17 asterismů a skupin ve Wikidata (CC0; Velký vůz, Plejády, Hyády, Orionův pás a meč, Pegasův čtverec, Kůzlata, Srp, Severní kříž, Klenák, Falešný kříž, Diamantový kříž, Letní, Zimní a Jarní trojúhelník, Zimní šestiúhelník, Uhelný pytel). Aliasy s katalogovými čísly jsou vyřazené. Celé to trvalo méně než den, odhad navíc tedy není potřeba.

| Jazyk | Asterismů se jménem (z 17) | Lidových aliasů | Souhvězdí s jménem |
|---|---|---|---|
| EN | 17 | 6 | 19 |
| IT | 15 | 5 | 19 |
| NL | 16 | 4 | 19 |
| ES | 14 | 13 | 16 |
| RU | 14 | 8 | 18 |
| FR | 13 | 11 | 18 |
| JA | 13 | 21 | 18 |
| DE | 12 | 8 | 16 |
| AR | 12 | 9 | 17 |
| CS | 11 | 1 | 16 |
| KO | 11 | 5 | 18 |
| TR | 11 | 0 | 14 |
| PT-BR | 10 | 1 | 13 |
| PL | 10 | 4 | 13 |
| ZH-Hant | 9 | 1 | 13 |
| ZH-Hans | 7 | 0 | 12 |
| TH | 7 | 5 | 10 |
| VI | 6 | 0 | 11 |
| ID | 5 | 0 | 5 |
| HI | 4 | 2 | 2 |

Pozor na kvalitu: štítky Wikidata nemají u každého jména citaci a část z nich jsou popisná jména (Letní trojúhelník), ne lidová. Skutečně lidová jsou hlavně Velký vůz, Großer Wagen, Siebengestirn, Regengestirn, すばる/昴/六連星, 北斗七星, कृत्तिका, الثريا, Kohlensack. **České „Kuřátka“ a „Tři králové“ ve Wikidata nejsou, proto ve v1 chybí** (nevymýšlím). Kontrolu druhým modelem navrhuji v kroku 3 spolu s jmény.

### Simulace (bot „průměrný“, 3 návštěvy 7:00, 13:00, 22:00, 3 lokace × 12 dat)
Předpoklady, které ZADANI neurčuje: souhvězdí je hotové, když má spojené všechny hvězdy; hvězdy z jedné návštěvy jdou do jednoho souhvězdí (varianta: přebytek přeteče do dalšího); bot hraje nejnovější otevřený tier; přesný tah s p = 0,5; Mlhovina ani Expozice kousky nepřidávají (varianta: Expozice přidává). Světlo nikdy nebrzdí: návštěva dá asi 90 světla, takže ceny tierů nic neurčují.

| Kritérium ZADANI | Výsledek s parametry ZADANI | Stav |
|---|---|---|
| Tier 2 nejpozději 3. den | 31/36 do 3. dne, nejpozději 4. den (Sydney 2–3, Singapur 1–3). Když hráč začne až ve 22:00: 18/36, nejpozději 5. den. S přetékáním: 36/36 (začátek 7:00), 32/36 (22:00) | **neprojde** |
| Mlhovina od 3. dne | 3.–4. den, vždy objekt v tieru 1–2 | projde |
| Montáž 4.–5. den | koupitelná už 2. den (stojí 250, světla je dost) | **neprojde** |
| Tier 3 do 14. dne | 5.–8. den | projde |
| Celý atlas 9–15 měsíců | 68–73 dní (asi 2,3 měsíce) | **neprojde** |
| Rytmus: po 20:00 přednostně Expozice | Expozice skoro vždy ráno | **neprojde** |
| Rytmus: ostatní kritéria | viz výše | projde |

**Návrhy úprav parametrů (mechaniky jsem neměnila, rozhodne vedoucí nebo Vojta):**
1. **Tier 2 za „≥ 3 dokončená souhvězdí tieru 1“**, cena 100 beze změny (cena nic neurčuje, protože světla je dost). Pak je tier 2 hotový do 3. dne ve 36/36 případech ve všech čtyřech variantách (začátek 7:00 i 22:00, s přetékáním i bez); Mlhovina přijde 3. den. Mírnější „≥ 4“ stačí jen s přetékáním (bez něj a se začátkem ve 22:00 vyjde 31/36). Ostatní tiery dál ≥ 5.
2. **Montáž:** a) nabízet ji až od 4. dne (stejně jako Mlhovinu od 3. dne): koupě 4. den ve 36/36; nebo b) cena 1 000 místo 250: koupě 4.–5. den ve 36/36.
3. **Atlas:** souhvězdí mají dohromady 699 hvězd a základní tah jich dá 5–7, takže atlas trvá asi 2,3 měsíce. Na 9–15 měsíců je potřeba zhruba 4–6× pomalejší postup. Jde to přes parametry (méně hvězd v tahu, číslo pro „mimo sezónu pomaleji“, které ZADANI nemá, nebo ceny tierů, které by brzdily, až když se zvýší řádově) nebo přes mechaniku (souhvězdí se dokončuje víckrát). Je to otázka na designéra nebo Vojtu, ne na mě.
4. **Rytmus večer:** v tabulce ZADANI platí řádek 3 („předchozí byla nová → základ“) dřív než řádek 4 (večerní Expozice). Po Mlhovině ve 13:00 je proto večer základ a Expozice padá na ráno. Varianta „řádek 4 před 3“ dá večerní Expozici v 95 %, ale základ klesne na 33–48 % (pod 45 %). Doladí se v kroku 2.
5. **Expozice → tier 3 (riziko 6 vs. 8 tierů):** tier 3 se otevře 5.–8. den (s návrhem 1 už 3.–5.), Expozice od 4. dne. Kdyby Expozice přidávala kousky aktuálnímu cíli, otevře se tier 3 o den dřív (4.–6. den). Doporučuji: do otevření tieru 3 přidávat aktuálnímu cíli, potom tieru 3. Rozhodne krok 2.

### Co nefunguje nebo chybí
- 5 hvězd čar bez jasnosti (viz Licence), HI 14 a ID 3 jména souhvězdí, česká lidová jména Kuřátka a Tři králové.
- Mlhovinu ani Expozici zatím nikdo nehrál; jejich odměny v simulaci jsou jen podle vzorců ZADANI.
- Simulace „Rozptyl dovednosti“ (dobrý a ledabylý bot, 200 oblohy) a „Návrat do 60 s“ potřebují herní jádro, jsou v kroku 2.
- Pro ROZHODNUTI: návrhy 1–5 výše a předpoklady výpočtu tierů (pásmo po 10°, výchozí šířka 45°).

## 2026-12-18 · Krok 2: herní jádro, obloha, simulace (vývojář)

Repo `~/kod/mirasky`, commity `cebf474` (data), `ca8c99d` (výška a azimut, ověření), `0fa5e9e` (jádro, simulace, scéna); nepushnuto. Testy: `python3 -I -m unittest discover -s testy -t testy` → **54 testů OK, 1 očekávané selhání** (tier 2 při startu ve 22:00, viz níže). `kontrola.py hra` bez nálezů.

### Co je hotové
- **Jádro** `data/jadro.py` (reference) a `hra/jadro.js` (hra), parametry v jednom `hra/parametry.json`. Rytmus podle tabulky ZADANI, plán návštěvy, tah (tolerance 28 px, strop 30 s, přesný tah ×2), Mlhovina (mřížka prachu, skryté mladé hvězdy, jádro ×2), Expozice (oblouk kolem pólu, kvalita 0,5–1, vyvolání ráno do 8 h), světlo, nákupy (tier 2 od ≥ 3 dokončených, Montáž od 4. dne, dalekohled), „Jen hvězdy“. Expozice před tierem 3 přidává aktuálnímu cíli, potom tieru 3 (ROZHODNUTI).
- **Křivka obtížnosti, 5 stupňů podle tierů** (DETAIL 4): 1 celé vodítko, 2 vodítko jen k další hvězdě, 3 nebe 1,75× s posunem z prázdného místa, 4 dalekohled jako přepínač a slabé hvězdy do 6,0 mag, 5 nebe 2× bez vodítka, do 6,5 mag, opar. Překážky: letadlo (od 2), vláček satelitů bez značek (od 3, jen Slunce −18° až −6°), mraky (od 4, mrak 120 px při 40 px/s zakryje hvězdu nejvýš 4,4 s), opar (5), Santa jen 20.–26. 12. 18–4 h, 1× za rok, až po tahu. Nejvýš 1 překážka na návštěvu.
- **Meteorický roj v1:** 8 rojů, ±2 dny kolem maxima, Slunce pod −6°, radiant nad obzorem (výpočet výšky), od tieru 2; 15 s, 8 meteorů, Přeskočit; nabídne se jen, když se vejde do 60 s; záznam `KOD-rok` v atlasu.
- **Parita JS = Python:** `test_parita` přehraje 4 oblohy × 21 dní × 3 návštěvy ze simulace (dobrý a ledabylý bot) v JS a porovná plán, vyhodnocení gest, světlo a celý stav po každé návštěvě; záznam obsahuje základ, Mlhovinu, Expozici, vyvolání, letadlo, Santu a roj. Shoda na 1e-9 (V8 a libm se liší v posledním bitu u goniometrie, rozhodnutí ne). Navíc výška a azimut 50 hvězd a rozbalení dat.
- **Minimální hra** `hra/index.html` + `hra.js` (smyčka, vstup) + `scena.js` (kreslení). UI (HUD, pás 64 px, list „Za světlo“, Dobrou noc) jen ze Smaragdu (`data-vetev="studio"`), barvy canvasu z tokenů přes `getComputedStyle`. `?test=1&datum=2027-12-10-7` krokuje smyčku přes `window.mirasky.krok(ms)`. Ověřeno v prohlížeči: 45 návštěv od 10. 12. 2027 prošlo základem, vyvoláním, Mlhovinou, Expozicí, letadlem, vláčkem, mraky, Santou a roji GEM a URS; tier 4 a stupeň 4 s dalekohledem 12. den.

### Simulace (3 lokace × 12 dat, návštěvy 7:00, 13:00, 22:00; atlas 2 roky hry na oblohu)
| Kritérium | Průměrný | Dobrý | Ledabylý | Stav |
|---|---|---|---|---|
| Tier 2 do 3. dne | 1.–3. den, 36/36 | 1.–3. | 1.–3. | projde |
| … při startu ve 22:00 | 35/36, Singapur březen 4. den | stejně | stejně | **neprojde 1/36** |
| Montáž 4.–5. den | 4. den, 36/36 | 4. | 4.–5. | projde |
| Mlhovina od 3. dne | 3. den | 3. | 3. | projde |
| Tier 3 do 14. dne | 4.–6. den | do 6. | do 7. | projde |
| Atlas 9–15 měsíců | 9,4–13,2 (medián 12,3) | stejně | stejně | projde |
| Základ od 2. týdne ≥ 45 % | 59–68 % | 59–68 % | 59–71 % | projde |
| Expozice přednostně večer (≥ 50 % po 20:00) | 60–100 % | 60 % a víc | 57 % a víc | projde |
| 2× po sobě stejná nová / Mlhovina ±3 dny u úplňku | 0 / 0 | 0 / 0 | 0 / 0 | projde |
| Návštěva ≤ 60 s | max 53,2 s | 53,2 | 53,2 | projde |
| Rozptyl dobrý : ledabylý (200 oblohy) | základ 2,33×, Mlhovina 4,0×, Expozice 1,96× | | | projde u základu (1,8–2,5); Mlhovina nad pásmem |

Postřeh: tempo je dané časem (hvězdy za hodinu), ne dovedností, takže všichni tři boti dokončí atlas stejně rychle; dovednost mění jen světlo. Světla je pořád dost, ceny nic nebrzdí.

**Návrhy parametrů (ROZHODNUTI 18. 12. dovolilo zpomalit atlas „počtem hvězd za návštěvu / cenou tierů“ a doladit pořadí rytmu; potvrdí vedoucí):**
1. Přírůstek 0,25 + 0,125 × dalekohled hvězd/h (ZADANI 0,5 + 0,25), strop 1,0 (ZADANI 2,0), v tahu 3–5 (ZADANI 3–7), první návštěva 8 (ZADANI 5, aby první tah dokončil nejmenší souhvězdí). Dalekohled úroveň 0–6 a ceny beze změny.
2. Slabé hvězdy souhvězdí (mimo čáry, v hranicích IAU) ve stupni 4 do 6,0 mag, ve stupni 5 do 6,5 mag. **Odchylka od DETAIL** (tam 4,5–5,0 a 5,5): s DETAIL hodnotami a přírůstkem 3–5 trvá atlas jen 5,1–7,8 měsíce (změřeno); se stropem 6 hvězd a 6,0/6,5 by to bylo 8,3–11,6. Rozhodne vedoucí s designérkou (jde o to, kolik slabých hvězd hráč v dalekohledu hledá).
3. Rytmus: pořadí řádků podle ZADANI (vyvolání, večerní Expozice, „po nové základ“, Mlhovina, Expozice) a **nové pravidlo: Mlhovina nejdřív 36 h po předchozí**. Bez něj vychází základ 33–48 % (pod 45 %) nebo večerní Expozice jen 29 %; prošla jsem všech 120 pořadí řádků, žádné nesplní obojí. Vyvolání je podle ZADANI „vyvolání + základ“, v jádře je to přídavek k základnímu tahu.
4. Tier 2 při startu ve 22:00 (1/36): přebytek kousku nepřechází do dalšího souhvězdí (předpoklad z kroku 1). Přetékání by to vyřešilo, je to ale změna mechaniky, proto jen návrh; test je `expectedFailure`.

### Ověření proti nezávislým zdrojům
- **Výška a azimut proti Astropy 6.0.1 (BSD, jen v `~/kod/mirasky/.venv`):** 50 nejjasnějších hvězd × Praha, Sydney, Singapur × 15. den každého měsíce 2027 ve 21:00 místního času = 1 800 srovnání: největší rozdíl výšky **0,008°**, azimutu 0,061° (pod 85° výšky); tolerance 0,2°. Hraniční případy tierů (maxAlt kolem 20° a kolem hranice cirkumpolárnosti; maximum a minimum výšky přes celý hvězdný den po minutě): Praha 31 hvězd, Sydney 39, Singapur 18, největší rozdíl **0,156°** (tiery počítají s J2000, Astropy s polohou k datu). Test `testy/test_obloha_nezavisle.py`, výsledky `data/vystup/overeni-astropy.json`.
- **Obzor zvlášť:** 24 případů s výškou do ±1°: hra a Astropy (geometricky) se liší nejvýš o 0,006° a vždy se shodnou na tom, jestli je hvězda nad obzorem. S refrakcí Astropy zvedne hvězdy až o 0,19°, 3 z 24 by pak byly nad obzorem. Hra refrakci nepočítá (obloha je geometrická).
- **Roje proti kalendáři IMO 2027** (stažen jen pro srovnání, není v repu ani ve hře; `overeni/roje-proti-imo-2027.json`):

| Roj | Maximum hra / IMO | Radiant rozdíl | Zdroj ve hře |
|---|---|---|---|
| QUA Kvadrantidy | 4. 1. / 4. 1. | 0° | NASA MEO 2018 |
| LYR Lyridy | 23. 4. / 23. 4. | 0° | Wikidata |
| ETA η Akvaridy | 6. 5. / 6. 5. | 3,0° | Wikidata |
| SDA jižní δ Akvaridy | 28. 7. / **31. 7.** | 0° | NASA MEO 2018 |
| CAP α Kaprikornidy | 28. 7. / **31. 7.** | 3,4° | Wikidata |
| PER Perseidy | 13. 8. / 13. 8. | 0° | NASA MEO 2018 |
| GEM Geminidy | 14. 12. / 14. 12. | 0° | NASA MEO 2018 |
| URS Ursidy | 22. 12. / **23. 12.** | 1,3° | NASA MEO 2018 |

  SDA a CAP mají maximum o 3 dny dřív než IMO (NASA 2018 uvádí 28. 7.), URS o 1 den; okno roje je ±2 dny, takže hra je ukáže 26.–30. 7., IMO maximum 31. 7. mine. Oprava by potřebovala zdroj s komerční licencí pro data IMO; to jsem nenašla, proto beze změny.
- **Kontrola okem:** `overeni/obloha-Europe-Prague-2027-01-15-2100.png` (celá obloha 900 × 900, zenit uprostřed, sever nahoře, východ vlevo, hvězdy do 6,5 mag podle barvy, čáry, Mléčná dráha) a `overeni/obloha-Europe-Prague-2027-01-15-2100.md` (20 nejjasnějších nad obzorem s výškou a azimutem: např. Sírius 17,3° / 147,4°, Capella 81,8° / 115,8°, Rigel 31,1° / 168,5°). Pozice Prahy 50,1° s., 14° v.; člověk porovná se Stellariem nebo otočnou mapou.

### Licence nových dat
| Co | Zdroj | Licence |
|---|---|---|
| Hvězdy do 6,5 mag (8 287), B−V, souhvězdí podle hranic | Wikidata (HR), hranice VI/49 | CC0; VI/49 jako v kroku 1 |
| Mléčná dráha | ESO/S. Brunier, eso0932a (zmenšeno na 240 × 60, jas, výřez \|b\| ≤ 45°; úpravy uvedené v Titulcích) | CC BY 4.0, komerční použití dovoleno, uvést „ESO/S. Brunier“ |
| Maxima a radianty 5 rojů (QUA, SDA, PER, GEM, URS) | NASA Meteoroid Environment Office, Meteor Shower Forecast 2018 (NTRS 20170012378) | public domain (dílo vlády USA) |
| Radianty LYR, ETA, CAP, jména rojů | Wikidata | CC0 |
| Ověření (není ve hře) | Astropy (BSD), IMO kalendář 2027 | jen lokální srovnání |
Celé texty v `data/licence/`, řádky v `data/vystup/TITULKY.md`.

### Co nefunguje nebo chybí
- **Jména souhvězdí HI 14 a ID 3:** Wikidata nemá štítky ani hi/id články (hindština má jen Pup, indonéština nemá Pup, Pyx, Ret); seznamy na hi/id Wikipedii jsou CC BY-SA, a to potřebuje rozhodnutí vedoucí. Zůstává „chybi“ (anglický zástupce).
- **Roje:** Orionidy a Leonidy nejsou, volný zdroj s RA radiantu a komerční licencí jsem nenašla, místo nich CAP a URS. Jména rojů chybí v řadě jazyků (nejvíc th 8, tr a id 7, hi 6), zatím anglicky. SDA a CAP maxima o 3 dny dřív než IMO, radiant ETA a CAP o 3° jinak.
- **Hra je minimální:** chybí mapa (domov), minimapa, atlas, šipka „2 další“ u okraje (ve stupni 3–5 je asi 10 % cílů mimo výřez, hráč posune nebe), dvojí klepnutí na oddálení, podrž prst, zvuk, haptika, texty v dalších jazycích, ukládání přes `sit-sdk`, reklama „jasná noc“ (v jádře je, ve scéně tlačítko není). Mléčná dráha a obloha k okamžiku jsou v datech a ověřené, ve scéně se zatím kreslí jen okolí souhvězdí.
- Mlhovinu, Expozici a roj zatím nikdo nehrál, jen boti a skript v prohlížeči.
- Pro ROZHODNUTI: návrhy 1–4 výše; refrakce u obzoru ano/ne.

## 2026-12-18 · Krok 3: obrazovky, hratelná verze, 20 jazyků, roje (vývojář)

Repo `~/kod/mirasky`, commity `20b60b5` (data: roje, překlady jmen) a `8ce2503` (hra); nepushnuto. Testy: **55 OK, 1 očekávané selhání** (tier 2 ve 22:00 z kroku 2), parita JS = Python drží i s novým výpočtem rojů. `kontrola.py hra`: jen K1 6× = paleta O-mirasky-1 (schválená výjimka).

**Hra:** http://127.0.0.1:8765/projekty/tovarna/mirasky-hra/ (Domov → Náhledy → „Mirasky · hra“), přes Tailscale http://100.71.171.78:8765/projekty/tovarna/mirasky-hra/. Build: `python3 -I hra/sestav_web.py` (dist/ a náhledy, 656 KB, bez CDN). Vývoj: `python3 -I hra/server.py` → http://localhost:18791/hra/, `hra/velikosti.html` ukáže 390 a 720 px vedle sebe (emulace se nemění).

### Co je hotové
- **Obrazovky podle DETAIL (směr C):** otevře se rovnou tah; HUD minimapa 56 + název/řádek + Menu; tah s vodítky podle stupně, posun nebe, dvojklep oddálí, „Kde jsou?“, šipka „N dalších“, dalekohled jako přepínač, podrž prst 1,5 s (bez ×2), překážky, duch prstu 3 s a nápověda po 5 s jen na první návštěvě, „Nové:“ řádek místo dialogů. Mlhovina, Expozice, ranní vyvolání, roj (Přeskočit). **Výsledek na mapě** (věta se skutečnou barvou a směrem hvězdy, číslice, pruh skupiny, Jasná noc, Dobrou noc), **mapa jako domov** (skutečná obloha nad hráčem pro jeho pásmo a čas, Mléčná dráha, stavy souhvězdí, radiant dnešního roje, popisky po klepnutí), **atlas po skupinách** (zvýraznění na mapě, zavřené s cenou a podmínkou, „uvidíš v …“), Menu, Za světlo, Nastavení (přepínače, polokoule, Jazyk, Soukromí, Titulky), Jazyk (20, nativní jména), Profil (přezdívka, 12 obrázků souhvězdí, přenos kódem s náhledem), Jak hrát (4 řádky s náhledy), načítání, poškozené uložení (záloha / začátek). RTL (ar) zrcadlí HUD a listy, obloha ne. Ověřeno na 390 × 844 a 720 × 840 (list zespodu / panel v koncové polovině podle Smaragdu 1.7) a 1024 × 768.
- **sit-sdk** (`~/kod/sit/sdk/src`, kopíruje se do buildu): uložení `postup` + `zaloha`, jazyk, pauza/resume (> 15 min = nová návštěva, jinak „Pokračuj od X“), registerAudio, rewarded reklama, profil a přenos. **Souhlas:** první návštěva bez dialogů a reklam; druhá po tahu zástupce UMP → ATT jen na iOS → výsledek; Jasná noc až potom, 3× denně, offline skrytá, zhlédnuto/přeskočeno/nedostupné jako toast.
- **Atlas obecně:** `hra/atlas.js` vrací katalog `{id, polozky, skupiny, hotovo}`, souhvězdí a roje přes stejné rozhraní; Messier jde přidat jako další katalog.
- **20 jazyků:** `hra/texty/*.json` (196 klíčů). cs ručně, 19 jazyků AI překlad (Sonnet), pak kontrola druhým modelem (Opus): 31 oprav ve 12 jazycích (skládané věty, „montáž“, plurály, ATT text). Strojově ověřeno: stejné klíče a zástupné symboly. **Jména bez zdroje** (HI 14 a ID 3 souhvězdí, roje, mlhoviny) v `data/preklady/`, v datech `jmZdroj: "překlad"`, v Titulkách řádek; nejistá jména v `data/preklady/KONTROLA.md`.
- **Roje:** maximum se počítá pro každý rok ze sluneční délky (`maximum_roje`, Meeus kap. 25, J2000); u rojů NASA 2018 je λ spočtená z času maxima. **Orionidy** (λ 208,0°, radiant 95° +16°, ZHR 20) a **Leonidy** (λ 235,27°, 152° +22°, ZHR 15) z: Rendtel J. (ed.), *2025 Meteor Shower Calendar*, IMO INFO(3.1-24), International Meteor Organization 2024, s. 16–17 a tab. 5. Test: Leonidy 2025 vycházejí 17. 11. 17:37 UT (IMO: kolem 18 h). Ve v1 je 10 rojů.

### Co nefunguje nebo není ověřené
1. **Tailscale adresa neověřená:** curl ze sandboxu vrací 502 (proxy) a otevření v prohlížeči čekalo na schválení v appce. Na 127.0.0.1:8765 hra běží celá (ověřeno i skutečným tahem myší). Mimo localhost sit-sdk přejde do nejpřísnějšího režimu: hraje se a ukládá lokálně, ale **Jasná noc se neukáže** (reklama nedostupná). Na telefonu je uložení vázané na adresu.
2. **Nová návštěva po 15 minutách:** kdo otevírá hru každých 15 min, dostane další tah (hvězdy přibývají časem, takže jen pár hvězd). K posouzení v kroku 0.
3. **Mlhoviny:** 363 jmen ve 19 jazycích zůstává v záložní podobě (katalogové označení nebo anglické jméno), překlady jsou jen tam, kde se liší.
4. **Zvuk** je jen tichý tón při spojení hvězdy, hudba zatím není (přepínač existuje). Haptika není napojená.
5. Pauza přes skutečné přepnutí aplikace ověřená jen v kódu a v mocku (`pause`/`resume`), ne na telefonu.
6. Rodilí mluvčí: hindská jména souhvězdí a rojů, indonéské Pup, Pyx, Ret, přepisy rojů v th, tr, id, ar (KONTROLA.md).
7. README v repu zatím popisuje stav kroku 2.

## 2026-12-18 · Karta souhvězdí: zdroje (vývojář, jen návrh a vzorek, nic ve hře)

Vzorek je v `~/kod/mirasky/data/karty/`: `obsah-vzorek.json` (obsah jednou), `texty/cs.json` a `texty/en.json`, `fotky-vzorek.json` (rešerše fotek), `kultury-zdroje.json` (rešerše kultur).

### Datový model (sdílený mezi jazyky, obecný katalog)
- **Obsah jednou** (`obsah.json`): `polozky["katalog/id"]` = `{katalog, id, fakta{plocha_deg2, poradi_velikosti, ptolemaios, viditelnost}, objekty[], kultury[{kultura, jmeno v originále, zdroj[]}], fotky[id], zdroje[id]}`, k tomu společné tabulky `fotky{id: zdroj, kredit, licence, rozmery}` a `zdroje{id: citace}`. Katalog `souhvezdi` (88) a `messier` (110) mají stejný tvar položky, Messier jen jiná fakta (typ, vzdálenost, souhvězdí).
- **Texty po jazycích** (`texty/<jazyk>.json`): pod stejným klíčem `katalog/id` jen `najdi`, `historie`, `mytus`, `kultury{kultura: věta}`, `fotky{id: popisek}`. Kredit a licence se nepřekládají (jsou v obsahu), čísla doplňuje hra z faktů.
- **Hra** napojí kartu na stávající `atlas.js` (katalog → položka → karta), titulky a kredity fotek se generují ze stejných dat jako dnešní TITULKY.md.

### Fotky (pravidlo: CC BY nebo PD, bez SA, NC a ND)
- **Použitelné:** ESO (CC BY 4.0, komerčně ano, kredit celý, ověřeno na eso.org/public/copyright), ESA/Webb (CC BY 4.0, ověřeno), NOIRLab (CC BY 4.0, stránka botům vrací 403, ověřit v prohlížeči), ESA/Hubble (CC BY 4.0, také 403, ověřit), NASA (PD jen vlastní snímky, nenaznačovat podporu, bez log).
- **Nepoužitelné:** širokoúhlé snímky souhvězdí od Akiry Fujiiho na ESA („Copyright ESA, all rights reserved“, ne CC BY).
- **Vzorek (14 fotek, všechny CC BY 4.0):**
  - **Ori:** ESO/Y. Beletsky paranal_orion_cc_8bit, ESO/G. Beccari eso1723a (M 42) a ESO/DSS2 eso1304c.
  - **UMa:** NOIRLab/Adam Block M 81 + M 82, NOIRLab M 101 a Webb weic2410c (M 82). NOIRLab je zatím neověřený.
  - **Cas:** ann15018a (S. Skibicki, přes ESO, ověřit licenci třetí strany) a Webb weic2330a (Cas A).
  - **Sco:** ESO/Y. Beletsky ats, ESO eso1003a (NGC 6334) a eso1604d (Rho Oph, spíš Hadonoš).
  - **Cru:** ESO/Y. Beletsky yb_southern_cross_cc, ESO/S. Brunier crux_pano_1_2 a eso0940d (Klenotnice).
  - Přesné URL, kredity a velikosti souborů jsou ve `fotky-vzorek.json`.
- **Mezery:** u slabých jižních souhvězdí volných širokých snímků skoro není. **Návrh:** celé souhvězdí ukázat vlastním vykreslením z dat hry (bez licence a stejně jako nebe ve hře) a fotky dávat jen k objektům (mlhoviny, galaxie, hvězdokupy). U souhvězdí bez objektu bude karta bez fotky.

### Texty a kultury
- **Popis, historie a mýtus** jsou vlastní slova z faktů. Citace: IAU (plochy, hranice 1930), Ptolemaios, Eratosthenes, Hyginus, Ovidius a Allen 1899 (vše volná díla), Kunitzsch & Smart 2006, Ridpath 2018, Sun & Kistemaker 1997, Menten 2007. Žádný text CC BY-SA. Vzorek pro Ori, UMa, Cas, Sco a Cru je v cs a en (zatím ověřený jen proti mé znalosti; před vydáním projít citace, hlavně Sah–Usir, Crux „kolem 1600“ a Hyginus u Kasiopeji).
- **Kultury:**
  - Stellarium sky cultures (ověřeno 40 ze 64): čisté CC BY je jen `indian_nakshatras`.
  - CC BY-SA: čínská, japonská, maorská, havajská a další (k rozhodnutí vedoucí).
  - NC/ND: arabské, mayská, řecká, babylonská. GPL: aztécká, inuitská, korejská.
  - Wikidata (CC0) má 28 čínských domů a nakšatry, ale bez vazby na souhvězdí, takže mapování na 88 je ruční.
  - **Návrh:** kultury psát vlastními slovy z literatury s citací (fakta nejsou chráněná), jména v originále z Wikidata, CC BY-SA nepoužívat.
- **Postup pro 20 jazyků:** stejný jako u textů hry. cs + en píše a ověřuje vývojář proti citacím, AI (Sonnet) přeloží 18 jazyků, druhý model (Opus) zkontroluje věcnost a gramatiku, strojová kontrola klíčů a čísel a jména v originále se nepřekládají. U hi, th, ar a id doporučuji vzorek pro rodilého mluvčího.

### Velikost dat a doručení
- **Texty:** vzorek 1,4 KB na kartu a jazyk (cs, en). Plná karta ~1,5–2 KB, ve hi a th ~2,5× víc kvůli UTF-8. 88 karet ≈ 130–330 KB na jazyk, gzip 40–100 KB. Všech 20 jazyků ≈ 3,5 MB, gzip ~1 MB. **Offline, načíst jazyk až při prvním otevření karty.**
- **Fotky:** 88 × ~2,5 = ~220 fotek. Plná 1080 px WebP ~120–200 KB, celkem ~35 MB. Náhled 400 px ~20 KB, celkem ~4,4 MB. **Načítat až na vyžádání** z vlastního hostingu s cache. Offline karta ukáže náhled, pokud už je v cache, jinak vlastní vykreslení souhvězdí.
- **Do buildu jen texty** (~1 MB gzip). Messier přidá ~110 fotek (~18 MB na vyžádání) a ~60 KB textu na jazyk.

### Odhad pro všech 88 (vývojář; UI navrhuje designérka)
| Práce | Dny |
|---|---|
| Datový model, sestavení z faktů (data hry, IAU plochy), kontroly a titulky | 1,5 |
| Výběr fotek a ověření licencí (~220, hlavně ESO, NOIRLab, Webb), zmenšení a náhledy | 4 |
| Texty cs + en pro 88 (najdi, historie, mýtus) s ověřením citací | 4 |
| Kultury (2–3 na souhvězdí, vlastní slova, jména z Wikidata) | 2 |
| 18 jazyků: AI překlad, kontrola druhým modelem, strojové kontroly | 1 |
| Karta ve hře (obrazovka, galerie, kredity, načítání fotek, offline) | 2,5 |
| **Celkem** | **~15 dní** (Messier později ~+8) |

## 2026-12-18 · Rytmus A/B/C (vývojář, simulace; ve hře zatím beze změny)

Skript `data/rytmus.py` (výsledky v `data/vystup/rytmus-abc.json`) simuluje zásobník kousků z DETAIL 11.4 na 3 lokacích × 12 datech × 3 botech. Instalace je v 18:00 a 1. den je den instalace. První návštěva dá celé první souhvězdí. Bot si vybírá souhvězdí sám (11.3): nejbližší nedokončené z otevřených skupin, přednostně dnes nad obzorem. Dovednost tahu je převzatá z `ekonomika.py`. Délka návštěvy = otevření + tahy kousků (+1,5 s mezi nimi) + výsledek + Dobrou noc + nákupy. Mlhovina a Expozice za čekání nečerpají zásobník (u B ano). Když hráč nemá co spojit, vždy může hrát mechaniku.

**Boti se liší i četností:**
- dobrý přijde vždy, když je zásobník plný (7–23 h);
- průměrný 4× denně (7:30, 12:30, 18:30, 22:00);
- ledabylý 2× denně a každý 3. den vynechá.

Rozpětí cílů ze zadání je počítané na průměrného hráče.

**Hlavní zjištění:**
- **Odhad ~185 kousků v DETAIL neplatí pro dnešní stupně 4–5.** Čáry mají 699 hvězd, což při kousku 3–7 dává 139 kousků a při 3–5 dává 175. Slabé hvězdy ve stupních 4 a 5 ale zvednou počet kousků na 462 (do 6,0 mag) až 549 (6,0/6,5 mag).
- Tempo určuje kapacita zásobníku × počet otevření, ne délka čekání. Průměrný hráč najde zásobník plný skoro vždy, proto má B při 45 a 60 min stejný výsledek.
- Světlo nebrzdí: ceny skupin ×0,5 i ×0,25 dávají stejné časy.

| Varianta | Parametry | Kousků | Atlas: dobrý / **průměrný** / ledabylý (dny, medián a rozpětí) | Souhvězdí 1. / 3. / 7. den (průměrný) | Návštěva medián / max, % nad 60 s | 1. den celé 1. souhvězdí |
|---|---|---|---|---|---|---|
| A návrh DETAIL | zásobník 3, 45→30 min, kousek 3–7, jen čáry | 139 | 6 / **13** / 35 | 1–3 / 12–18 / 38–51 | 47 / 63 s, 1 % | 36/36 |
| B návrh DETAIL | zásobník 5, 20→15 min, 3–7, jen čáry | 139 | 4 / **10** / 26 | 1–4 / 15–27 / 52–67 | **77 / 104 s, 71 %** | 36/36 |
| C návrh DETAIL | zásobník 2, 90→60 min, 3–7, jen čáry | 139 | 10 / **18** / 52 | 1–3 / 8–12 / 25–32 | 35 / 47 s, 0 % | 36/36 |
| **A navrhuji** | zásobník 3, 45→30 min, kousek 3–7, slabé hvězdy do 6,0 mag ve stupni 4 i 5, ceny ×0,5 | 462 | 16,5 (15–18) / **42,5 (38–47) = 6 týdnů** / 126 (110–139) | 1–3 / 12–18 / 22–32 | 48 / 100 s, 15 % | 36/36 |
| **B navrhuji** | zásobník **3**, 30→20 min, kousek 3–5, jen čáry, ceny ×0,5 | 175 | 6 / **19 (19–20) = 2,7 týdne** / 55 | 1–4 / 6–12 / 21–31 | 46 / 74 s, 1 % | 36/36 |
| **C navrhuji** | zásobník 2, 90→60 min, 3–7, slabé 6,0/6,5 mag (jako dnes), ceny ×0,5 | 549 | 44 (34–47) / **86 (67–92) ≈ 2,8 měsíce** / 254 | 1–3 / 8–12 / 20–26 | 34 / 71 s, 1 % | 36/36 |

**Poznámky:**
- **Návštěva do 60 s:** návrh B (zásobník 5) ji nesplní, proto navrhuji zásobník 3. U A nad 60 s skončí 15 % návštěv: jsou to návštěvy se 3 kousky po 7 hvězdách, s nákupem nebo s mechanikou. DETAIL u A sám počítá s „1–2 min“; když má platit 60 s, pomůže kousek 3–5 (pak je potřeba víc slabých hvězd, aby atlas trval 5–7 týdnů).
- **Rozptyl mezi hráči je velký (1 : 2,5 : 7).** Ten, kdo chodí vždy při plném zásobníku, má A za 2,5 týdne, ledabylý za 4 měsíce. Brzdu pro časté hráče dává jen interval.
- **1. den** má průměrný hráč při instalaci v 18:00 hotová 1–3 souhvězdí (DETAIL čeká 3–4, to platí pro instalaci dopoledne).

## Krok 4 (18. 12., vývojář)

Commity v ~/kod/mirasky (nic nepushnuto): 1546892 (body 1–4 a 9), 5917de9 (5), 8a68c69 + 6f05ba5 (6, 7), 7c3728d + 74b4697 (8). Testy 55 OK, sestavení esbuild do náhledu (1,85 MB kvůli fotkám), kontrola bez nových nálezů (K1 9× jsou staré mir-barvy a ✓). Ověřeno ve vlastní záložce přes velikosti.html (390 a 720 px, cs a ar) a v sestavené verzi na :8765.

| Bod | Stav | Poznámka |
|---|---|---|
| 1 Rytmus A | hotovo | zásobník 3, 45→30 min, kousek 3–7 hvězd, první návštěva celé souhvězdí, mechanika jen za čekání, slabé hvězdy st. 4–5 do 6,0 mag, ceny ×0,5; parita Python↔JS. Hra: „Další kousek“ v téže návštěvě, mapa ukazuje čas do dalšího kousku, staré uložení dostane 1 kousek. |
| 2 Světlo za přesnost | hotovo | přesnost = spojené/n × (0,5 blízkost + 0,25 pořadí + 0,25 plynulost); světlo = hvězdy × (3 + 17·p^1,5). Simulace 30 dní: dobrý 0,95 → 18,7/hvězdu, průměrný 0,83 → 16,0, ledabylý 0,25 → 5,2; poměr dobrý:ledabylý v testu 2–4. |
| 3 Animace | hotovo | p plynule mění záři, délku 0,7–2,2 s, 0–56 částic, 1–4 tóny, vibrace od 0,9; hodnocení 4 stupně. Omezit pohyb: 0,5 s bez částic a pulzu. Návštěva s kouskem max 38 s. |
| 4 Výběr 11.3 | hotovo | klepnutí na souhvězdí v mapě → řádek se stavem a „Spojit X“; „Další: X · změnit“; stav.vybrane v jádře. 3 návrhy po 1. návštěvě jsou zatím jen věta „Co spojíš dál?…“, ne 3 karty. |
| 5 Gesta 11.1 | hotovo na mapě | posun, pinch 1–6× s otočením (start 12°, přichycení ±6°), dvojí klepnutí, klávesnice; kapsle O-12 52×96/140 px, minus ze Smaragdu, sever ve vlastní sadě. **Nedodělané:** gesta na nebi (zoom 0,5–4× a spínač kapsle na nebi), otáčení okrajem mapy. |
| 6 Poloha 11.6 | hotovo | žádost při prvním vlastním otevření mapy, 1°, tiché obnovení 1× denně jen s udělenou polohou, spínač v Nastavení. **Nedodělané:** přepočet skupin při změně pásma o 10° (jen toast). |
| 7 Upozornění 11.5 | hotovo bez doručení | žádost po 1. návštěvě, znovu po 3 dnech; plán 48 h v hra/upozorneni.js (roj > tmavá noc > obloha, 1 denně, ticho 22–7, medián hodiny, 3 ignorovaná pozastaví), texty 20 jazyků. Doručení jen přes navržené sit.notifications: návrh zapsán jako ROZHODNUTI Sítě her 28 (minor 1.2.0), rozhraní nezměněno. Na webu bez serveru (Web Push) se nedoručí nic. |
| 8 Karta 11.2 | hotovo pro vzorek | Ori, UMa, Cas, Sco, Cru; 8 fotek (ESO 6, ESA/Webb 2), eso0940d nešla stáhnout, NOIRLab a třetí strany vyřazeny. Texty jen cs/en (jiné jazyky ukážou en zleva doprava). Odemykání: vše vidět hned (doporučení a). |
| 9 Ukázka | hotovo | tlačítko „Další návštěva“ na mapě v ?ukazka=1 posune čas o plný zásobník. |

Další drobnosti: Atlas na 704–839 px odsazený var(--okraj) jako Menu (32/32 px změřeno v LTR i RTL na 720). Nové texty (výběr, karta, poloha, kapsle, hodnocení) jsou jen cs a en, ostatních 18 jazyků padá na en: potřebují překlad.

## Po uživatelském testu 1 (18. 12., vývojář)

Commit 1e04d1a v ~/kod/mirasky (nepushnuto). Testy 57 OK, sestaveno do náhledu, kontrola hra K1 9× (stará základna), data/karty bez nálezů. Dialog o poloze beze změny (rozhoduje Vojta).

| Signál | Oprava |
|---|---|
| 1 Jeden úsek „dokončí“ souhvězdí | Oslava kreslí jen spojené úseky, zbytek kousku zůstane čárkovaně. Místo „Spojeno.“ je „2 z 7 hvězd · dotáhni zbytek“, ve výsledku „Žirafa · 2 z 7 hvězd…“, buňky 2/7, přesnost „–“. Logika B5 #1 beze změny. |
| 2 Souhlas v 1. návštěvě | Příčina: podmínka byla „ne první kousek“, takže se souhlas ukázal po „Další kousek“ ještě v 1. návštěvě. Nově počítadlo návštěv meta.navstevy (otevření appky, návrat po > 15 min, ukázka). Souhlas až od 2. návštěvy. Staré uložení s odehraným kouskem se při otevření počítá jako 2. návštěva. „Spravovat možnosti“ otevře volby (spínač „Reklamy podle zájmů“, Uložit volby / Odmítnout vše). |
| 3 Škála přesnosti | 1–3 hvězdičky: ★ od 0,40, ★★ od 0,70, ★★★ od 0,90. Prahy jsou podle simulace: dobrý hráč má medián 0,95 (★★★), průměrný 0,83 (★★), ledabylý 0,25 (bez hvězdičky). Hvězdičky jsou vlastní symbol #hvezda, ne znak ★, kvůli kontrole K1. Osobní rekord za souhvězdí (nejlepší celý tah) je v meta.rekordy a v kartě jako „Tvůj rekord: ★★★ (100 %)“. |
| 4 Dokončení bez odezvy | Výsledek „Hotovo: Beran · +1 na tvé obloze“, první buňka „1/88 Tvá obloha +1“, pruh skupiny „13 % · +1“. Mapa a atlas se počítají ze stavu, takže +1 mají hned. Oslava je o 0,8 s delší a má +40 částic, s Omezit pohyb zůstává 0,5 s bez částic. |
| 5 Konec návštěvy | „Dobrou noc · další kousek od 18:45“ podle herního času. Tlačítko dělá to, co je na něm napsané. Toast zmizí při přechodu na jinou obrazovku (kromě úplně čerstvého). „Další kousek za N min“ se ukáže jen tehdy, když kousek opravdu není připravený. |
| 6 Drobnosti | „změnit“ otevře seznam všech souhvězdí, která dnes jdou začít. Tah, který začne do 44 px od hvězdy kousku (1,6 × tolerance), se na ni přichytí a nebe se neposune. Jazyky jsou seřazené podle vlastního jména. cs akuzativ („Spojit Kasiopeju“, „Velkou medvědici“, 21 tvarů zkontrolováno). ar: 191 arabských jmen hvězd ze štítků Wikidat (CC0, nový krok stahni.py wd-jmena-hvezd), z karet zmizela latinka v závorkách, بنات نعش místo المغرفة الكبرى, veta_tier_1 „في موضع عالٍ“. |

Měření (velikosti.html, cs a ar, 390 a 720 px, prohlizec.js): výsledek po 1. návštěvě, mapa, výsledek neúplného tahu, volby souhlasu, karta s rekordem. Všechno zelené: 1 hlavní tlačítko (na mapě s návrhy 0), bez přetečení, malých dotyků, kontrastu a emoji. Po „Dobrou noc“ žádný toast.

Otevřené:
- Nové texty v 18 jazycích zkontroloval Sonnet (zvlášť ar, ja, zh, hi, th): 6 oprav v de, nl, pl, es, it, pt-BR, commit ef86d60.
- U hvězd, kde Wikidata nemají arabský štítek (142 ze 333), zůstává v ar latinka.
- Syntetické tahy je potřeba ověřit na telefonu.

## Poloha bez ptaní (18. 12. večer, vývojář)

Commit f0b5670 v ~/kod/mirasky (nepushnuto). Testy OK, kontrola K1 9×.
- Vlastní dialog o poloze je pryč (minimapa, menu „Tvá obloha“, odložená žádost po tahu). Klíče zadost_poloha_* jsou smazané ze všech 20 jazyků.
- Základ je obloha z časového pásma a regionu (pásmo po 10°). Při spuštění, nejvýš 1× denně: když `permissions.query` vrátí `granted` a hráč spínač nevypnul, hra vezme polohu tiše (1°, jen v zařízení). Neúspěšný tichý pokus nic nemění.
- Systémový dialog vyvolá jen spínač „Podle polohy telefonu“ v Nastavení. Vypnutí uloží `vypnuto` a hra pak nebere polohu ani tiše.
- sit polohu zatím nemá, proto hra volá `navigator.geolocation`, které funguje na webu i ve WebView Capacitoru. Když sit dostane API pro polohu, stačí vyměnit jedno místo v hra.js.
- DETAIL 11.6 má nový odstavec „Bez ptaní“ a pořadí žádostí je upravené.
- Ověřeno na 390 px v cs (localhost:18791): 1. návštěva → minimapa během tahu → mapa, Menu → Tvá obloha → mapa. Žádná žádost, meta.poloha zůstává null.

## Noc 1: zvuk a hudba (vývojář)

Commit e0dac06 (nepushnuto). Testy 58 OK (nový test_zvuk), kontrola K1 9×.
- **hra/zvuk.js** (vše syntézou, 0 souborů):
  - Hudba: 2 pady (detunované trojúhelníky přes low-pass), dron D2+A2 s pomalým LFO, řídké zvonky. Akord se mění po 8–16 s.
  - 3 nálady: Základ, Mlhovina (teplejší pily, nižší filtr, jádro filtr otevře) a Expozice (silnější dron). Mezi nimi crossfade 3 s.
  - Noční mix 20–5 h: −3 dB, méně zvonků, víc dronu.
  - Dozvuk z šumu generovaného v kódu, master low-pass 5,5 kHz. Hudba 40 %, efekty 60 %.
- **12 SFX z tabulky ZVUK-ANIMACE 2:**
  - Každá další spojená hvězda zazní o stupeň výš v D dur pentatonice, jasnější hvězda hlasitěji. Mimo pořadí o oktávu níž a tišeji, žádný chybový zvuk.
  - Dokončení je arpeggio a nádech, neúplné jen nádech. Mlhovina: hlazení šumem a pásmovou propustí, odhalená hvězda, jádro. Expozice: oblouk s výškou podle úhlu, vyvolání jako „rozbřesk“.
  - Dále odemčení/nákup, tiché UI cvaknutí a Dobrou noc (3 tóny dolů a hudba za 4 s utichne).
  - Nejvýš 6 hlasů, ±2 dB a ±10 centů náhody.
- **Pravidla:**
  - AudioContext vzniká až po dotyku. `navigator.audioSession.type = "ambient"` (iOS 17+ respektuje tichý režim a cizí hudbu).
  - Při pauze ze sit `suspend()`, obnovu dělá sit (registerAudio). Spínače Zvuky (efekty) a Hudba v Nastavení platí hned.
  - Posuvníky hlasitosti nejsou, protože Smaragd nemá komponentu range: návrh pro relaci Design systém.
- **Výchozí stav (návrh, zapsaný v kódu):**
  - Appka (sit.platform.mode native): hudba i efekty zapnuté potichu, jak rozhodnuto ve 4d.
  - Web: jen efekty, hudba vypnutá, dokud ji hráč nezapne. Důvod: prohlížeč tichý režim telefonu obvykle nerespektuje a hra běží vedle jiných záložek, což byla Terezina poznámka. Stará uložení dostala hudbu podle nového výchozího stavu (meta.zvukV), protože dřív hudba nebyla a „true“ nebylo volbou hráče.
- **Haptika:**
  - Volám `sit.haptics?.impact('light'|'soft')`, `.notification('success')`, `.selection()`. **Požadavek na native agenta:** prosím tohle API v sit (podle stylu návrhu 28).
  - Bez sit.haptics jen `navigator.vibrate` 10 ms / 2× 15 ms po aktivaci stránky. Na selection a soft na webu nic. Žádné Heavy.
- **Ověřeno (localhost:18791, 390):**
  - Bez dotyku `ctx` null. Po skutečném klepnutí `running` a nálada zaklad po zapnutí Hudby.
  - Tah přes 3 hvězdy dal 3 hlasy, konzole bez chyb. Na webu je hudba výchozí vypnutá.
  - Poslech nikdo neprovedl: kvalitu hudby („nezní lacině“) musí posoudit člověk.

## Noc 2: minimapa s otočeným výřezem (vývojář)

Commit d2dff8f (nepushnuto). Testy 60 OK (nový test_vyrez: inverze projekce v Pythonu i JS, zpáteční chyba < 0,05° a shoda Py↔JS na 1e-6), kontrola K1 9×.
- Nová funkce `radecZProjekce` (jadro.js a jadro.py, parita) je inverze gnómonické projekce souhvězdí.
- Minimapa v nebeských fázích (tah, roj, oslava, vyvolání, souhlas) kreslí výřez displeje: 40 bodů obvodu → svět → ra/dec → alt/az → projekce mapy. Limetkový obrys s 12% výplní, oříznutý kruhem. Body pod obzorem jsou přitažené na −30°.
- Výřez se otáčí s nebem (gesto o 48° výřez otočí), mění se s přiblížením i posunem a protože je to skutečný obvod, není to obdélník. Ověřeno zvětšeným snímkem minimapy (720, cs) před otočením a po něm.
- prohlizec.js na tahu: cs 390 a 720, ar 390 a 720 zelené. Minimapa je v ar vpravo nahoře (318/632 px).

## Noc 3: šipka „N dalších“ a zbytek „Hra je minimální“ (vývojář)

Commit 812781b (nepushnuto). Testy 60 OK, kontrola K1 9×.
- **Šipka:**
  - Dřív se ukázala jen při větší ploše výřezu (stupeň 3–5). Teď ji vidíš kdykoli během tahu základu, když jsou nespojené hvězdy kousku mimo displej, tedy i po přiblížení nebo otočení gesty.
  - Je to tlačítko (44 px). Klepnutí posune nebe na zbylé hvězdy, a když se nevejdou, oddálí (nejvýš na výchozí měřítko). Otočení zůstane.
  - Ověřeno v ar na 390 a 720: po přiblížení 4× a otočení o 0,39 rad šipka ukáže „← 6 أخرى“. Klepnutí vrátí 0 hvězd mimo (měřítko 1,00 a 1,23) a celý tah pak spojí 6/6. Kontrola v prohlížeči zelená.
- **Stav seznamu „Hra je minimální“ (oddíl krok 2):**
  - mapa (domov), minimapa (teď s výřezem), atlas, dvojí klepnutí, podrž prst, ukládání přes sit-sdk, Jasná noc, texty ve 20 jazycích a Mléčná dráha ve scéně: hotovo dřív;
  - zvuk a haptika: hotovo v noci 1, haptika čeká na sit.haptics od native agenta;
  - šipka: hotovo teď. Ze seznamu nic dalšího nechybí.
- Požadavek agenta karet do kódu hry jsem ve STAV.md nenašla.

## Zpětná vazba a analytika (18. 12. noc, vývojář)

Commity: ~/kod/sit 2dee0bf (sit-sdk 1.3.0, testy 58/58) a ~/kod/mirasky 317706a (testy 60 OK, kontrola K1 9×). Nic není pushnuté. Návrh rozhraní je zapsaný jako ROZHODNUTI sítě 29 (necommitnuto) a čeká na vedoucí.
- **sit-sdk 1.3.0** (jen jádro sdk/src/analytika.js a sit.js, native adaptér beze změny):
  - `sit.analytics`: pevný seznam 10 událostí, data jen čísla, true/false a krátké kódy, bez textu, ID zařízení a reklamního ID. Náhodné ID instalace se dá smazat.
  - Lokální fronta má nejvýš 500 položek. `transport.enabled = false` a endpoint je jen místo v configu, ven nic neodchází. V portálu je analytika vypnutá. `consent` se v native řídí podle UMP.
  - `sit.feedback`: hodnocení 1–5, kategorie like/annoy/idea, text do 500 znaků, jen lokálně. `exportText` a `share` použijí Web Share, jinak stažení souboru. Žádný server.
- **Mirasky, události:**

  | Událost | Data |
  |---|---|
  | `visit` | číslo návštěvy, den hry |
  | `retention` | D1 a D7, počítané lokálně od instalace |
  | `mechanic` | druh, stupeň |
  | `play` | přesnost, hvězdičky 0–3, spojeno/z, neúplný, sekundy, světlo; u Mlhoviny a Expozice jejich čísla |
  | `complete` | skupina, počet hotových |
  | `leave` | obrazovka, sekundy návštěvy, číslo návštěvy (při pauze) |
  | `ad_offer` / `ad_watch` | Jasná noc a výsledek |
  | `purchase` | položka, cena ve světle |
  | `feedback` | hodnocení |

- **UI:**
  - Menu → „Jak se ti hraje?“ otevře list s 5 hvězdičkami (44 px, vlastní symbol), přepínačem Líbí se mi / Štve mě / Nápad, nepovinnou větou a tlačítkem Uložit. „Uložit“ je obyčejné tlačítko, ne hlavní, protože list leží nad obrazovkou, která svoje hlavní tlačítko už má.
  - Od 3. dne hry je na mapě v rozbalovacím listu nenápadný řádek. Po odeslání zmizí na 14 dní. Nikdy to není vyskakovací okno.
  - Nastavení → karta „Statistiky hraní“: co se sbírá, spínač (vypnutí zároveň smaže statistiky), souhrn „N záznamů · M hodnocení“, „Poslat zpětnou vazbu vývojářům“ (text s hlavičkou platforma · jazyk · návštěvy · den hry, Web Share nebo stažení) a „Smazat statistiky“. V portálu se místo spínače ukáže věta, že se tam statistiky nesbírají.
- **Texty:** 21 klíčů v 20 jazycích. Sonnet přeložil, Opus zkontroloval: chybnou proměnnou v pluralu „hodnocení“ v 17 jazycích jsem opravila a ve slově „tahy“ v ja/zh dala „线/線“ místo „kroků“.
- **Ověřeno (localhost:18791, cs a ar, 390 a 720, prohlizec.js):**
  - Všechno zelené: list zpětné vazby, mapa s řádkem, Nastavení. Každá obrazovka má 1 hlavní tlačítko, bez malých dotyků a kontrastu.
  - Řádek na mapě v den 0 chybí a v den 3 je vidět.
  - Uložení dalo toast a záznam. Sdílení (navigator.share v testu podvržený) poslalo text s hlavičkou, hodnocením a souhrnem událostí.
  - Vypnutí spínače dalo „0 záznamů“.
- **Otevřené:**
  - Text exportu je v SDK česky, protože je pro vývojáře.
  - Odesílání čeká na Vojtovu volbu služby a na kontrolu soukromí (27, 18).
  - Návrh 29 potvrzuje vedoucí.

## Android a iOS (18. 12. noc, vývojář M2)
**Projekt:** Capacitor 9.2 v `~/kod/mirasky` (commity 869c97c, 709162d). `appId` **cz.sitter.mirasky** je NÁVRH, finální jméno balíčku a předponu sítě rozhodne Vojta (sit-her ROZHRANI 3.5: předpona podle jména vývojáře v Play). `webDir` = `dist/native` (`python3 -I skripty/sestav_native.py`: web build + Smaragd do `/design-system/`, protože index.html ho odkazuje absolutně; bez toho by appka neměla styly ani ikony). Pluginy: app, haptics, local-notifications, preferences, status-bar, @capacitor-community/admob 9.1. Jen na výšku, iOS jen iPhone. minSdk 26, compileSdk a targetSdk 37 (výchozí Capacitoru, Play chce ≥ 36).
**AdMob:** jen testovací App ID a rewarded ID Googlu (Android manifest, iOS Info.plist `GADApplicationIdentifier`), `NSUserTrackingUsageDescription` zatím anglicky (20 jazyků s textem hry v B), `SKAdNetworkItems` jen Google. Žádný účet.
**Ikona a splash:** ZÁSTUPCI ze Smaragdu (ikona Studia: oranžová, kočka; adaptivní ikona Androidu = kočka na #F2992E; splash = kočka srst-světlá na --noc #121A2A). **Pro designérku:** skutečná ikona a splash Mirasky (1024 px iOS bez průhlednosti, adaptivní foreground 108 dp s bezpečnou zónou 66 dp, monochromatická ikona Androidu 13+, malá ikona upozornění Androidu – zatím výchozí).

**Ověřeno**
- `./gradlew assembleDebug` → `android/app/build/outputs/apk/debug/app-debug.apk` (19 MB), balík cz.sitter.mirasky, v APK `public/hra.js` se sit-sdk a `public/design-system/`. Oprávnění z pluginů: INTERNET, VIBRATE, POST_NOTIFICATIONS, **SCHEDULE_EXACT_ALARM** (local-notifications; Play ho omezuje – před vydáním odebrat přes `tools:node="remove"`, upozornění nejsou na minutu), AD_ID a READ_BASIC_PHONE_STATE (AdMob; do Data safety).
- Hra s native adaptérem v prohlížeči přes falešný most Capacitoru (viz sit/STAV.md M2): start, tah, haptika přes plugin, uložení do Preferences, pokračování po restartu, 2× Zpět = konec.
- `npx cap sync ios` projde (SPM, 6 pluginů).

**Neověřené a proč**
- **Emulátor Androidu v sandboxu nejde:** stáhla jsem emulator 37.3.10 a AOSP obraz `system-images;android-36;default;arm64-v8a` (oba licence android-sdk-license, SHA1 sedí), AVD `mirasky36` je připravené. `qemu-system-aarch64-headless` ale hned při startu spadne na SIGILL (`EXC_BAD_INSTRUCTION` v `init_cache_info`, instrukce `mrs x9, ctr_el0`), ještě před virtuálním strojem; `-accel-check` hlásí Hypervisor.Framework OK. adb navíc chce `~/.android` (obejito `HOME=~/kod/nastroje/android-home`). Obrazy google_apis a playstore chtějí `android-sdk-arm-dbt-license` → nebrala jsem. V AOSP obrazu bez Google Play bude reklama `unavailable`.
- **iOS build v sandboxu nejde:** xcodebuild nedosáhne na CoreSimulatorService, SwiftPM spouští `sandbox-exec` pro manifest (vnořený sandbox nejde) a binárky GoogleMobileAds 13.13.0 a UMP 3.1.0 stahuje přes URLSession, který proxy sandboxu neprojde (ani mirror na 127.0.0.1 nebo file://). Binárky jsem stáhla curlem a SHA256 sedí s Package.swift Googlu (`~/kod/nastroje/spm-binarky`).
- Tah, uložení po restartu, Zpět a haptika na skutečném WebView a pluginech; ATT/UMP formulář; upozornění.

**Pro Vojtu (Terminál, jako hub, mimo sandbox, bez sudo, nic se neodesílá):**
1. `bash ~/kod/mirasky/skripty/ios-simulator.sh` – web build, `cap sync ios`, xcodebuild pro simulátor bez podpisu, boot nejnovějšího iPhonu, instalace, spuštění, snímek, restart, snímek, klíče `sit:` z UserDefaults před a po restartu.
2. `bash ~/kod/mirasky/skripty/android-emulator.sh` – APK, emulátor `mirasky36`, instalace, spuštění, tah (2 swipe ve spodních 2/3), snímky, Zpět 1× a 2×, restart, `CapacitorStorage.xml` před a po, logcat.
Výstupy: `~/kod/tovarna/zakazky/hvezdarna/snimky/` (ios-*/android-*: png, log, klíče). Ráno je vyhodnotím ze snímků a logů. Když emulátor spadne i mimo sandbox na SIGILL, je to emulátor 37.3.10 na macOS 27 a zkusíme jinou verzi.

**Pro vývojáře hry (nesahala jsem na hra/):**
- Hra na `pause` s důvodem `back` nic neukáže (první Zpět na Androidu je „naprázdno“, druhé appku zavře). Navrhuji: `back` = zavřít otevřený list, jinak otevřít menu; zavřené menu a další Zpět = konec.
- V native se ukazují vlastní zástupci UMP a ATT (`ukazSouhlas`), sdk ale už volá skutečné UMP a ATT → v appce by byly dvakrát. V native zástupce vynechat (`sit.platform.mode === 'native'`).

## Po uživatelském testu 2 (19. 12., vývojář)

Commity v ~/kod/mirasky: cc33388 (A), 855a195 (B4), e64aee8 (B5, B6), d2c4d9b (B7–C15), ac0d526 (překlady), 7d54b70 (vrstva souhlasu, avatary). Nic nepushnuto. Testy 63 OK, kontrola hra/ K1 9× (beze změny).

**A. Blokující**
- **A1 NaN světla.** Příčina: `slouc` v hra.js slučoval tahy bez `presnost`, takže `svetloZaTah(n, undefined)` dalo NaN. NaN pak prošel do `stav.svetlo` a `kup` tiše vracel false. Oprava:
  - jádro má `sloucTahy`/`slouc_tahy` (parita) s přesností váženou počtem nově spojených hvězd;
  - pojistky: `cistaPresnost` (NaN, chybějící a mimo 0–1 → 0), zisk NaN → 0 a uložení s NaN se opraví na 0 (`migruj` i `dokonci`);
  - nákup, který nejde, řekne proč;
  - test `testy/test_slouc.py` a `slouc_test.mjs` (Python i JS).
- **A2 prázdná obrazovka po „Další kousek“ při 8/8.** `zacni` vrátí `zaklad` s `cil = null`, když jsou otevřené skupiny hotové. Oprava: „Další kousek“ se nabízí, jen když je cíl. Jinak se ukáže mapa s větou, a když jde další skupina koupit, otevře se nabídka.
- **A3 ukázka.** „Další návštěva“ skáče na další návštěvu podle rytmu (6:30 → 20:30, vždy aspoň plný zásobník). Za čekání nejdřív zahraje mechaniku, která je na řadě. Ověřeno simulací ve hře (`mirasky.dohraj/ukazka/kup` v test API), start 18. 12. 19:00, nákupy hned, jak jdou: Mlhovina v 5. návštěvě (den 3), roj Ursid v 7. (den 4), Expozice v 8. (den 4), vyvolání v 10.

**B. Silné signály**
- **B4 souhlas** podle ROZHODNUTI 30:
  - jen ve 2.+ návštěvě, na výsledku po dokončeném kousku (ne po neúplném, ne po zavření tahu menu nebo mapou, ne po návratu do appky);
  - souhlas leží nad listem výsledku;
  - první úroveň: Souhlasím / Odmítnout, pod nimi jemné „Spravovat možnosti“;
  - v native se zástupce hry přeskočí (`sit.platform.mode === "native"`) a Jasná noc se tam řídí jen UMP/ATT v sdk.
- **B5 otevřený kousek.** Po zvednutí prstu zůstane kousek otevřený a počítá se dál jen spojené:
  - poslední spojená hvězda (kotva) pulzuje;
  - dřívější tahy zůstanou vidět;
  - výřez se vycentruje na zbytek i s kotvou;
  - nápověda „Pokračuj od X“, a když hvězda nemá jméno, „od zvýrazněné hvězdy“;
  - výsledek přijde po všech hvězdách nebo po vedlejším „Stačí“;
  - strop 30 s platí na jeden tah a nečinnost kousek nezavírá. **Odchylka od DETAIL 1** („nečinnost 30 s uzavře tah“), podle rozhodnutí vedoucí k bodu 2.
- **B6 tah mimo hvězdu.** Jeden prst během kousku nikdy neposouvá nebe:
  - začátek se přichytí ke kotvě nebo další hvězdě v pořadí do 88 px, k ostatním do 44 px;
  - jinde začne tah od prstu;
  - posun jen dvěma prsty nebo od okraje (24 px);
  - klepnutí nic nespojí ani neotevře, dvojí klepnutí přiblíží.
- **B7:** Jak hrát má větu o hvězdičkách a světle a první výsledek jednou řádek „Hvězdičky = přesnost tahu. Světlo otvírá nové skupiny souhvězdí.“ Podmínky skupin jsou celé věty: „Otevře se, až dokončíš 3 souhvězdí z předchozí skupiny (hotovo 1)“.
- **B8:**
  - když zbývají kousky, je vedle „Další kousek“ vedlejší „Dobrou noc“;
  - Jasná noc je pod tlačítky, jemná a menší;
  - čas je jen jeden a relativní („Další kousek za 43 min.“), „od 2:30“ zmizelo.
- **B9 Sdílet:** PNG 1080×1350 s nápisem „Moje obloha N/88“ a souhvězdím, bez přezdívky, polohy a data. Jde přes Web Share se souborem, jinak se stáhne. Tlačítko je na výsledku celého souhvězdí a v profilu (poslední dokončené souhvězdí).

**C. Obsah a astronomie**
- **C10 barvy.**
  - Nový zdroj `wd-spektra` (Wikidata P215, CC0) → `data/zdroje/wikidata-spektra-hvezd.json` → `barvyHvezd` v datech (331 hvězd se jménem). Výsledky: Capella, Sadalsuud a Procyon žluté, Deneb Algedi bílý.
  - Záloha B-V má hranice tříd (0,30 / 0,82 / 1,40).
  - Řádek titulků je doplněný.
  - Karty (data/karty) barvy uvádějí shodně, např. „žlutavá Capella“.
- **C11:**
  - věta pro skupinu 1 se řídí skutečnou výškou teď: vysoko nad 50°, nad obzorem, nízko, nebo pod obzorem s časem východu (krok 15 min);
  - „dnes večer“ zmizelo a `veta_tier_1` je odstraněný ze všech jazyků.
- **C12 Jungfrau:** nápověda pokračování brala u hvězdy bez jména jméno souhvězdí (`jmenoHv(i) || jmenoS(cil)`), v de „Jungfrau“. Teď je tam neutrální věta.
- **C13:** atlas má u zavřené skupiny, kterou jde koupit, „Otevřít za N světla“. Když nákup nejde, řekne proč.
- **C14:** Nastavení → Zeměpisná šířka po 5° (70° s. až 60° j.). Volba vypne polohu telefonu a při jiném pásmu přeskupí zavřené skupiny. Ze Smaragdu je použitý `.pole select`, posuvník Smaragd nemá.
- **C15:** „Poslat vývojářům“ jde v pořadí Web Share (text) → schránka s toastem „Zkopírováno. Pošli to tomu, kdo ti hru dal.“ → až nakonec soubor.
- **Navíc:** avatary v profilu se na 360 px vejdou (auto-fill), dřív se 6. sloupec ořízl (Priya).

**Texty:** 32 nových nebo změněných klíčů je přeložených do 19 jazyků (Sonnet), placeholdery jsou zkontrolované skriptem. Ručně jsem prošla en, de, ar a hi.

**Ověření (localhost, vlastní záložka, harness velikosti + vlastní iframe 360×780, emulace beze změny):**
- cs, hi a ar na 390, 720 a 360: výsledek 1. návštěvy, otevřený kousek se Stačí a kotvou, výsledek po Stačí (2/7, +10 světla) a souhlas po celém kousku ve 2. návštěvě (ar);
- profil (ar, 360);
- v plném okně: sdílený obrázek, atlas, nákup s důvodem a ruční šířka.

**Zbývá nebo k rozhodnutí:**
- Šipka „↑ 1 další“ se na 720 px ukáže i u hvězdy v horní třetině displeje (je to pravidlo šipky z noci 3). Vysoký kousek se nevejde, protože výřez nejde oddálit pod výchozí měřítko.
- Roj se v ukázce nabízí po každém kousku, dokud trvá (stávající chování).
- Návrh M2 agenta pro `pause` s důvodem `back` (Zpět na Androidu) jsem nedělala, není v zadání.
- Obsah pro Indii (Priya) a karta s magnitudou a spektrální třídou (Jonas) patří agentovi karet. Spektrální třídy už v datech jsou ve zdroji.

## Karty dávka 2 (19. 12. v noci, vývojář karet)

Commity v ~/kod/mirasky (nepushnuto): ea373ee (obsah cs/en a fotky), b278e1a (překlad 18 jazyků), 716e40a (indická obloha), ea5f36f (kontrola Sonnetem), 69896cc (citace v karty.json), poslední záznam stažení. Testy OK, `kontrola.py data/karty` bez nálezů.

**Co je hotové**
- **20 nových karet, celkem 25.** Zvěrokruh Ari, Tau, Gem, Cnc, Leo, Vir, Lib, Sgr, Cap, Aqr, Psc (Sco už byl) a severní Cyg, Lyr, Aql, Per, And, Peg, Aur, CMa, Boo. Každá má cs a en (Jak ho najít, historie, mýtus, 2–3 kultury) a 18 jazyků přes AI překlad. Sonnet překlady zkontroloval (zvlášť ar, ja, zh, hi a th) a opravil 68 míst v 16 jazycích. Strojová kontrola klíčů, struktury, čísel katalogů (M, NGC, HIP…), prázdných řetězců a záměny písma prošla ve všech 20 jazycích.
- **Citace:** `data/karty/obsah-vzorek.json` → `data/karty/obsah.json`. Položky mají pole `tvrzeni`, celkem 622 tvrzení: každé má zdroj, URL a doslovnou citaci do 25 slov. Citace skript porovnal se staženými stránkami. Do hry se toto pole nekopíruje.
  - Zdroje: Allen 1899, Hyginus (latinsky Bunte 1875 a OCR z archive.org, theoi.com vrací 403), Wikipedie jako zdroj faktů (texty jsou vlastní, ne převzaté), stránky ESO a ESA/Webb a Wikidata.
  - Jména v originále (čínské domy, nakšatry, rāśi, arabská jména) jsou ze štítků Wikidat, s Q-id a jazykově neutrálním přepisem (IAST, pinyin).
  - `karty.json` nově nese i `zdroje{id: plná citace}`.
- **Fotky: 25 nových, ve hře 33.** Všechny jsou ESO s kreditem „ESO…“ nebo ESA/Webb, CC BY 4.0, a u každé je ověřené pole Constellation. Bez fotky jsou **Ari, Cnc, And a Boo**: ESO ani Webb tam vhodný snímek nemají, karta se kreslí z dat. Lib a Cap mají jen hvězdné pole (DSS2).
- **Fakta:** plochy jsou z Wikidat (P2046), pořadí velikosti z 88 ploch, viditelnost z dat hry a hranic IAU pro 50° s. š. (Sgr jen část).
- **Z UT (Indie):**
  - UMa: Saptarishi (IAST Saptarṣi), Mizar je Vasištha a Alkor Arundhatí; svatební zvyk je doložen jen přes Wikipedii.
  - hi „Jak ho najít“ u UMa začíná सप्तर्षि.
  - Rāśi jsou u všech 12 znamení zvěrokruhu. Sco má nově indickou kulturu (Vṛścika, nakšatra Jyeṣṭhā).
  - **Cas bez indické kultury:** jméno शर्मिष्ठा je jen štítek Wikidat a jeho původ nemá zdroj.
- **Ověřeno v prohlížeči:** vlastní záložka, iframe 390 px na `…/mirasky-hra/?ukazka=1`, emulace beze změny, z localStorage jsem měnila jen jazyk hry a pak ho vrátila. Prošla jsem cs (Beran, Býk, Perseus) a ar (الحمل, الثور, حامل رأس الغول). Všechny oddíly jsou vidět, fotky se načtou a kredity sedí, nic nepřetéká (scrollWidth 390), ar je RTL. Do náhledu a dist jsem zkopírovala jen `karty.json`, `karty/` a `titulky.md`.

**Požadavky na vývojáře hry (kód hry jsem neměnila)**
1. **Orion, pás v kresbě karty (UT):** kresba je vlastní, z dat. Pás v ní je (čára 1948–1903–1852), ale na plátně 308 × 193 px se tři hvězdy slijí do jednoho shluku. Návrh: vyšší plátno karty, minimální velikost hvězdy podle magnitudy a případně zvýraznit asterismy z `data.asterismy` (Orionův pás). Fotka paranal_orion je obrácený Orion nad VLT a popisek to říká.
2. `k_bez_karty` ve 20 jazycích pořád vyjmenovává jen 5 karet: přepsat obecně.
3. Oddíl „Zdroje a licence“ ukazuje jen id (`wp-en-aries`). Plné citace jsou v `karty.json` → `zdroje`.
4. `lang` u jména kultury: arabská jména jsou nově arabským písmem s přepisem, takže `ar-Latn` nesedí (stačí `ar`). U `egypt` je jméno latinkou.
5. `karty.json` má teď 934 KB (25 karet × 20 jazyků). Pro 88 karet ho rozdělit po jazycích a načítat až při otevření karty (viz odhad výše).
6. Volitelně nové klíče kultur `kultura_*` (Mezopotámie u zvěrokruhu, Japonsko). Dnes hra umí jen 7 klíčů, proto babylonské kořeny jsou jen v historii.

**Co zbývá ověřit nebo dodělat**
- **Rodilý mluvčí:** ar (hvězdy bez štítku Wikidat jsou psané bayerovsky), hi (ययाति, देवयानी…), th (přepisy), ru (Зубенешамали), id a tr (střídají se latinské a domácí tvary jmen) a zh-Hant (mísí se tchajwanské a pevninské přepisy).
- 5 vzorových karet (Ori, UMa, Cas, Sco, Cru) zatím nemá `tvrzeni` po jednotlivých tvrzeních, citace mají jen nové indické věty.
- Karta s magnitudou a spektrální třídou (Jonas) v této dávce není.
- Fotky pro Ari, Cnc, And a Boo, až bude ověřený NOIRLab.

## Fronta po UT2: požadavky karet, Zpět, šipka (19. 12., vývojář)

Commit ~/kod/mirasky 09e9cdb (nepushnuto). Testy OK, kontrola hra/ K1 9×.
- **Karty po jazycích (5):**
  - `hra/karty_rozdel.py` dělá z `data/vystup/karty.json` soubory `karty-data/zaklad.json` (35 KB) a `karty-data/<jazyk>.json` (35–80 KB). Volá ho build i vývojový server (mezipaměť `dist/dev-karty-data`, přegeneruje se, když je karty.json novější).
  - Hra načte základ a texty jednoho jazyka až při otevření karty, en je záloha.
  - `karty.json` se do buildu už nekopíruje. Agent karet dál zapisuje jen `data/vystup/karty.json`.
- **Zdroje (3):** v kartě je úvodní věta a seznam plných citací ze `zdroje`.
- **lang (4):** jazyk jména v kultuře se určuje podle písma: arabské → `ar`, dévanágarí → `sa` (u indické kultury), čínské znaky → `zh`. Latinka podle kultury: `ar-Latn`, `zh-Latn`, `sa-Latn`, `egy-Latn`, `akk-Latn`.
- **Kultury (6):** přibyly klíče `kultura_mezopotamie` a `kultura_japonsko` ve 20 jazycích. U neznámého klíče se ukáže jen jméno bez nadpisu.
- **k_bez_karty (2):** text je obecný ve 20 jazycích.
- **Orion (1):**
  - poměr stran kresby se řídí souhvězdím (0,75–1,6), Orion je 3 : 4;
  - kotouč a záře hvězdy mají nejvýš 2/5 vzdálenosti k sousední hvězdě, takže pás jsou tři hvězdy;
  - asterismy v datech nemají hvězdy, takže zvýraznění pásu nejde bez dat od agenta karet.
- **Hlavní hvězda (Jonas):** karta ukazuje „Nejjasnější hvězda Rigel: magnituda 0,1, spektrální třída B8Ia.“. Třídy jsou z Wikidat P215 jako `spektraHvezd` v datech (331 pojmenovaných hvězd). Bez jména hvězdy se řádek neukáže.
- **Zpět na Androidu** (návrh M2):
  - na `pause` s důvodem `back` se zavře horní list nebo obrazovka (u žádosti „Ne“) a `back` se zruší přes `gameplayStart()`, jinou cestu sdk nemá;
  - když nic otevřené není, otevře se menu a další Zpět zavře appku;
  - menu zavřené klepnutím `back` zruší;
  - souhlas se Zpět nezavírá;
  - v mocku s `?test=1` simuluje Zpět Escape, takže vlastní Escape hry tam neběží;
  - ověřeno: karta → zavřít → menu → klepnutím zavřít → menu → konec.
- **Šipka „N dalších“:** nahoře se za „mimo“ počítá jen to, co je pod HUD, ne celá horní třetina.
- **Ověřeno** na 390 a 720 v cs a ar: Orion, Beran (zh, sa, ar), karta bez textů (Lep) a Zpět.

## Po uživatelském testu 3 (19. 12., vývojář, mirasky 412a44b)

**A. Silné signály**
1. **Písmo podle systému.** Smaragd má škálu v px (tokeny.css `--vel-*`, README „Nikdy pod 12 px“), ne v rem. Hra ji proto v hra.css převádí na rem se stejnými hodnotami při kořeni 16 px. Výchozí vzhled se nemění a zvětšení písma ji zvětší. Šedé popisky pod čísly a u polí mají 14 místo 12, popisky na mapě a plátně taky 14 a rostou s kořenem (`pismo()` v kresleni.js). Odsazení pod HUD je v rem.
   - **Odchylka O-mirasky-16** (rem místo px a 14 pro `.cislice span` a `.pole small`): návrh pro relaci Design systém. Lepší by bylo dát rem přímo do Smaragdu.
   - **Ověřeno:** kořen 125 % a 150 % na 390 px v cs, ar a hi, obrazovky tah, výsledek (i rozbalený), menu, Nastavení (nahoře i dole) a Jak hrát. prohlizec.js 42/42 zelených. Při 150 % je písmo 24 px a HUD 30 px.
   - **Native:** dynamické písmo zatím není napojené. iOS WebView potřebuje `font: -apple-system-body` na kořeni nebo nastavení textZoom z appky, Android WebView `textZoom`. Zapsáno, nedělala jsem to.
2. **Vyměnit za světlo.**
   - Tlačítko je „Vyměnit · {cena} světla“ ve 20 jazycích. Bez ✦: ten znak spadá do rozsahu emoji kontroly K1 a jednotka všude jinde je „světla“.
   - Věta „Světlo získáváš hraním. Nic se tu neplatí penězi.“ je v Za světlo i v Jak hrát. Toast po výměně říká „Vyměněno“.
3. **Sdílení.**
   - Z profilu: obrázek celé oblohy, mapa jako ve hře. Hotová souhvězdí jsou zvýrazněná s popisky a mapa ukazuje hodinu v příštích 24 h, kdy je jich nad obzorem nejvíc. Nahoře „Moje obloha N/88“ a „Severní / Jižní obloha / Obloha u rovníku“, bez šířky a polohy.
   - Z výsledku: dokončené souhvězdí.
   - Před sdílením je vždy náhled se Sdílet a Zavřít. Je mimo `.scena`, aby ležel i nad Profilem.
4. **Čísla a texty jedním zdrojem.**
   - „kousek X z Y“ se počítá jednou na začátku návštěvy (`plan.kk`) a záhlaví i výsledek ho jen čtou. Orion 1, 2, 3 ze 3 sedí na obou místech.
   - Šířka se bere z `sirkaHrace()`: ruční přesně, poloha telefonu na 1°, jinak pásmo. Atlas při ruční 35° ukazuje 35°.
   - „Podle časového pásma“ je jen v Nastavení, když šířka opravdu je z pásma.
   - Směr je všude `smerT()` z azimutu na 8 směrů (dřív návrhy a karta 4 směry). Karta dál říká směr v čase nejvyšší výšky („nejvýš ve 22:00 nad severem“), záhlaví směr teď. Obojí je ze skutečného azimutu, jen v jiném čase.

**B. Jedna persona**
5. **Hledání v atlasu:**
   - podle jmen ve 20 jazycích, asterismů s aliasy (Velký vůz, Big Dipper, Saptarishi, Plough) a aliasů souhvězdí z Wikidata (skos:altLabel, CC0: Southern Cross, サザンクロス, Great Bear, Cruzeiro do Sul);
   - aliasy jsou v novém souboru data/vystup/aliasy-souhvezdi.json (hra: aliasy.json). Načtou se až při hledání, protože mirasky-data.json by jinak přesáhl 300 kB (test);
   - „Pluh“ v datech není: česká lidová jména Vůz, Kuřátka a Tři králové jdou, „Pluh“ by musel do dat.
6. **Změna oblohy o víc než 10°** (ruční šířka, polokoule, poloha telefonu) proti pásmu 1. skupiny:
   - když je v 1. skupině hotové nejvýš 1 souhvězdí, přepočítá se všech 8 skupin. Praha → 35° J: 1. skupina z Ari, Cam, Aur, Per… je teď Hyi, Ari, Lep, Pup, CMa, Gem, Ori, Eri;
   - jinak se přeskupí zavřené skupiny a Nastavení nabídne „Začít s mou oblohou“;
   - hotová souhvězdí zůstávají hotová. Zapsáno v ROZHODNUTI.
7. **Crux v 1. skupině na jihu: jen návrh v ROZHODNUTI, neimplementováno.** Pevné kritérium tieru 1 ze ZADANI to neunese, Crux je v lednu mimo sezónu. Rozhodne vedoucí.
8. **Hudba.** Na webu po 1. dokončeném souhvězdí jednou nenápadné tlačítko „Zapnout hudbu“ ve výsledku, žádný popup. Bez ♪, protože ten znak spadá do rozsahu emoji kontroly K1.
9. **Soukromí a reklama** je stránka se 3 větami a tlačítkem Možnosti reklam (jen kde ho SDK nabízí). Na webu je pod tím věta, že souhlas řeší stránka.
10. **Drobnosti:**
   - po zvednutí prstu zůstane kotva, případně další hvězda, aspoň 15 % od okraje;
   - hlavička s Zpět je přilepená na všech celých obrazovkách (karta ověřena po posunu o 600 px);
   - list jde stáhnout dolů za úchyt (jen do 599 px). Zavře se vlastním tlačítkem, takže platí stejné kroky jako při klepnutí. Ověřeno na menu;
   - „Pokračuj od…“ se přesune nahoru pod HUD, když by ležel přes hvězdu nebo čáru kousku;
   - Titulky se vykreslují z markdownu jako odstavce (Co, zdroj s odkazem, licence), bez úvodu souboru, „Sestaveno skriptem“ a cest v `…`.
11. **Data:**
   - **Soustavy:** složky do 72″ se sečtou do jedné jasnosti a karta řekne „soustava hvězd, dohromady magnituda …“. Změnilo se to u 4 karet:

     | Souhvězdí | Dřív | Teď |
     |---|---|---|
     | Crux | Mimosa 1,26 | Acrux 0,68 |
     | Cen | Rigil Kentaurus 0,02 | −0,26 |
     | CVn | Cor Caroli 2,9 | 2,81 |
     | Mon, Vol | beze změny (beze jména) | beze změny |

   - **Acrux:** literatura uvádí 0,76, naše složky z Wikidata (1,30 a 1,58) dávají 0,68. Rozdíl je v datech.
   - **Vel:** hvězda bez jména IAU se přeskočí, karta dál ukazuje Alsephinu.
   - **Viditelnost:** nikde není pevně Praha, viditelnost se počítá s `stav.misto.delka` z časového pásma (Sydney 151°). Pražská délka u Mii byla artefakt testu: hra startovala s pražským pásmem a jih se přepínal ručně.
   - **Orion na jihu:** kousek se teď kreslí natočený jako na obloze (zenit nahoře). Úhel se bere z projekce mapy: sever souhvězdí proti směru k zenitu.

     | Souhvězdí | Místo | Natočení |
     |---|---|---|
     | Orion | Praha | −26° |
     | Orion | Sydney | −146° (vzhůru nohama) |

     Natočený kousek se vejde do 84 % šířky a 60 % výšky. 49 návštěv na 390, 360 a 720 px mělo všechny hvězdy uvnitř a nad pásem tlačítek.
   - **V testovacím režimu** posun UTC bere prohlížeč, ne `tz` v URL. Sydney se proto ověřovalo časem, při kterém je obloha stejná.

**Ověření prohlizec.js**
- Nové obrazovky na 390, 720 a 360 px v cs, ar, hi a en: hledání v atlasu, Nastavení po přepnutí na jih, Titulky, Soukromí a náhled sdílení. 72/72 zelených.
- Za světlo v cs, en a ar na 390 px zelené, 1 hlavní tlačítko.
- Testy 65 OK, kontrola hra K1 9× (beze změny).

**Neověřeno:** skutečný Web Share na telefonu, dynamické písmo v native, stáhnutí listu skutečným prstem (jen syntetické události).

## Karty dávka 3 (vývojář karet, 19. 12.)

**Hotovo:** 15 nových karet, celkem 40. Sever: UMi, Cep, Dra, Her, Oph, CrB, Del. Jih (Sydney): Cen, Car, Vel, Pup, Eri, PsA, Lep, Tuc. Asi 445 tvrzení s citací v data/karty/obsah.json. Jména kultur jsou z Wikidat (CC0), kde tam jsou.
- **Fotky:** 20 nových (ESO a ESA/Webb, CC BY 4.0, prošly povolena_fotka), celkem 53. Bez fotky jsou UMi, Dra a CrB, protože nemají vhodnou CC BY fotku ESO ani Webb.
- **Texty:** cs a en napsané z citací, pak AI překlad do 18 jazyků a kontrola druhým modelem (Sonnet, asi 73 oprav, nejvíc es 25, ru 16, ko 8). Strojová kontrola klíčů, katalogových čísel, prázdných řetězců a míchání písem je bez nálezů. vi: Aqr sjednoceno na „Nam Ngư“ (stejně jako PsA).
- **Build:** sestav_karty.py → karty 40, fotek 53. Náhled a dist mají karty.json, karty/, titulky.md a karty-data/ (přes hra/karty_rozdel.rozdel, soubor jsem neměnila).
- **Ověřeno v prohlížeči:** localhost, vlastní záložka, iframe 390 px, emulace beze změny. cs: Cefeus, Kentaur, Tukan. ar (rtl): Tukan, Lodní kýl, Kentaur. Všechny 4 oddíly, fotky načtené, scrollWidth 390, nic nepřetéká. Nastavení oblohy jsem vrátila na Sever, jazyk na cs (původní hodnota).
- **Commity (nepushnuto):** fcba60b, 839bf26, 86bbbe4.

**Mezery a otázky:**
- Vel nemá arabskou kulturu, protože zdroje se rozcházejí (λ Vel vs γ Vel). Jméno „False Cross“ je anglicky, stejně jako u vzorku Cru.
- Polynéská jména u Del nemají Wikidata ID, jsou jen z citovaného zdroje.
- CrB: o výbuchu T CrB nevíme, jestli už nastal, takže na kartě není.
- Cru vlajky má jméno česky (z dřívějška).
- Pro rodilé mluvčí: ar, hi, th, ja, ko (jména souhvězdí a přepisy kultur).

## Onboarding kroky 1–5 (vývojář, 19. 12.)

**Hotovo podle ONBOARDING.md a rozhodnutí vedoucí.** Commity v ~/kod/mirasky (nepushnuto):
- 359c68a: krok 1, neutrální věty a čas se dnem;
- fe58336: krok 2, zvýraznění čerstvého souhvězdí a věta „Světlo se za peníze koupit nedá.“;
- 5a81d15: krok 3, postupné nápovědy;
- 3f555de: krok 4, návštěva od 4 h a upozornění v 1. návštěvě, tichá nabídka ve 3.;
- 02c5062: krok 5, lokální trychtýř T1–T8.

**Neověřeno:** Android v emulátoru a na telefonu (systémový dialog upozornění, 48 dp, souhlas ve 2. návštěvě), iOS na telefonu (prázdná obrazovka se pořád řeší). Upozornění na webu jsem zkoušela jen přes mock (`upoz=1`).

**Otevřené:** návrh 48 dp čeká na relaci Design systém (navrhy-ds/smaragd-2.3-dotyk.md). SDK v ~/kod/sit (consent.request, bez UMP a ATT při startu) je necommitnuté a musí ho commitnout vedoucí.

## Spojnice: skutečná příčina a oprava (vývojář, 19. 12.)

**Příčina.** Data jsou v pořádku, chyba byla v mechanice. Hra neznala hrany, jen hvězdy:
1. „Spojeno“ znamenalo, že se tah hvězdy jen dotkl. Kousek se dokončil, když byly dotčené všechny hvězdy, ať už spojnice nakreslená byla, nebo ne.
2. Vodítko (tečkovaná čára) a přesnost vedly hvězdy po sobě podle indexu (k → k+1). U rozvětvených souhvězdí to nejsou skutečné hrany: u And vede hrana 2–4, ne 3–4.
3. Kousky (`kousky()`) dělily hvězdy jen podle počtu, takže hrana mohla vést do dřívějšího kousku. Příklad je Cyg 4–7: hvězdy 4 a 5 mají hranu jen ke hvězdám 3 a 2 z prvního kousku. V kousku pak stály samotné, bez spojnice, a hra k nim chtěla „nakreslit“ čáru.
4. Neúplný tah (Stačí, 30 s, minimapa) přičetl počet dotčených hvězd, ne které to byly. Ve výsledku pak mohla zůstat hvězda bez čáry.

`sloucTahy` ani přichycení příčinou nebyly.

**Oprava (jadro.js i jadro.py, parita):**
- Hrany se berou z čar (`hranyCar`). Hrana patří kousku své pozdější hvězdy, takže se nikdy nerozdělí. Hranice kousků se posunou, aby každá hvězda měla v kousku hranu.
- Cíle kousku jsou nové hvězdy plus kotvy, tedy už svítící konce hran z dřívějších kousků.
- `prechodyTahu` spojí hranu, když tah vede z poslední potvrzené hvězdy. Dotyk cizí hvězdy cestou nevadí a přednost má nespojená hrana.
- `kousekHotov` pustí kousek dál až se všemi hranami. Neúplný kousek nic nepřidá a počká.
- Po zvednutí prstu hra ukáže zbylé hrany tečkovaně a pulzující hvězdu. „Pokračuj od zářící hvězdy“ se ukáže jen poprvé a po 8 s nečinnosti znovu.
- Ladicí můstek posílá zbylé tahy a `android-emulator.sh` jede po jednom tahu.

**Test:** `test_hrany.py` + `hrany_test.mjs` projdou všech 88 souhvězdí a 139 kousků. 40 kousků potřebuje víc tahů, nejvíc 3 (Ori 2). Zkouší se tah po rozkladu (Euler, nejmenší počet), náhodné pořadí a směr, začátek u prostřední hvězdy a začátek uprostřed hrany. Kontroluje se, že dokonci přidá postup jen za celý kousek. Prohlížeč na 390 px: Cru (2 tahy) a And a Ori (4 tahy, celý obrazec přes „Nakreslit znovu“) v cs a ar se dokončí, mezitím je všechno zelené.

**Otevřené:**
- Slabé hvězdy mimo čáry (`sx`, stupně 4–5 s dalekohledem) jsou dál samostatné cíle bez spojnice a jsou to samostatné kousky za obrazcem, po staru. Tvoří asi 80 % hvězd tierů 4–8 (3265 proti 699). Kdyby z nich přestaly být cíle, atlas by trval 2,5 týdne místo 5–10, takže ekonomika potřebuje rozhodnutí (Vojta / vedoucí).
- Hvězdy blíž než 2 × tolerance (Sgr) jsou na 335 px nerozlišitelné, takže jejich hrana se může spojit „zadarmo“.
- Android emulátor: adb ze sandboxu nejde. Skript jede po tazích, první souhvězdí (Ari) je ale jednotahové, a vícetahový případ v emulátoru tak nevyzkouší.

## Karty: citace Ori/Cas/Cru a licence fotek (vývojář karet, 19. 12.)

- **Citace:** Ori má 32 tvrzení, Cas 20 a Cru 20, každé s doslovnou citací (commit bf8415e). Odvozené údaje jsou v poznámkách karet: u Orionu „nad jihem“, u Cru příklady míst.
- **Licence fotek (rozhodnutí koordinátora 19. 12.):** pravidlo je „CC BY nebo PD, bez SA, NC a ND“. Povolené zdroje fotek jsou ESO (kredit začíná ESO), ESA/Webb a nově ESA/Hubble (esahubble.org, CC BY 4.0, https://esahubble.org/copyright/). Kredit se uvádí doslovně.
  - Filtr povolena_fotka v data/stahni.py teď pouští i ESA/Hubble a stahuje z cdn.esahubble.org thumb700x.
  - Text u karty (k_zdroje_uvod, 20 jazyků) zní „Fotky ESO, ESA/Webb a ESA/Hubble …“.
  - Řádek fotek v TITULKY.md (přes sestav.py) uvádí i ESA/Hubble.
- **Beran:** přidaná fotka potw1945a (NGC 772, Constellation: Aries), kredit „ESA/Hubble & NASA, A. Seth et al.“. Popisek je ve 20 jazycích s citací ze stránky ESA/Hubble. Druhým modelem ho nikdo nekontroloval, je to jedna věta.
- **Pro vývojáře hry:** komentář v hra/hra.js:1389 pořád říká „fotky jen ESO a ESA/Webb“. Neměnila jsem ho.

## Karty dávka 4 (vývojář karet, 19. 12.)

- **Rozsah:** 12 karet (Cet, Cam, Lyn, Lac, Mon, Crt, Ser, CMi, CVn, Com, LMi, Sex), celkem jich je teď 52. Mají asi 350 tvrzení s doslovnou citací.
- **Fotky:** 20 nových z ESO, ESA/Webb a ESA/Hubble, celkem 74. Lac, Crt, CMi a Sex mají jen 1 fotku.
- **Překlad:** AI překlad do 18 jazyků, pak kontrola Sonnetem (asi 70 oprav, včetně popisku Berana).
- **Commity:** 1a24e38 a bf20905.
- **Mezery:** Mon, Cam a Sex mají jen čínskou kulturu. Polynéská jména u Crt a Com jsou jen z en Wikipedie. Čínská jména hvězd v ja a zh model ověřil z paměti.
- **Mon:** čtvrtá řeka je „Si“ (podle Ridpatha), klasický výčet 四瀆 má 濟.
- **Pro rodilé mluvčí:** hi (jména Lac, Crt, LMi a Sex nemají štítek ve Wikidatech) a th (přepisy).

## Karty dávka 5 (vývojář karet, 19. 12.)

12 nových karet (Vul, Equ, Tri, Sct, Sge, CrA, Dor, Vol, Col, Hor, Ind, Mus), celkem je jich teď 64. Mají asi 350 tvrzení s citacemi a 20 nových fotek, celkem 94. Equ fotku nemá.

Překlady jsou ve 20 jazycích a druhý model (Sonnet) v nich opravil 45 míst. Commity jsou 420980e a 2d92f3f.

**Opraveno v datech karet:**
- Ser má v datech karty „z_cr“ opravené na „celé“. V hranicích VI/49 je zapsaný jako Ser1/Ser2.

**Ověření v prohlížeči (390 px, cs a ar):**
- Kartu ve hře nešlo otevřít, protože od 19. 12. se karty odemykají až po dokončení souhvězdí a stav hry je uzavřený v bundlu.
- Proto jsem texty ověřila v dočasné stránce, která skládá kartu stejně jako ukazKartu a používá CSS hry. Byly to Dor, Hor a Vul v cs i ar.
- Všechny čtyři oddíly se zobrazily, fotky se načetly v šířce 308 px, scrollWidth je 390 a nic nepřetéká.

**Mezery:**
- Hor, Ind, Mus a Sct mají jen čínskou kulturu.
- Arabská jména u CrA jsou jen přepisem, bez Wikidat.

**Požadavek pro vývojáře hry:** ladicí přepínač, který odemkne kartu jen v náhledu, třeba `?karta=Dor`. Pak půjde ověřit i skutečná obrazovka karty.

## Karty dávka 6 (vývojář karet, 19. 12.)

12 nových karet (Phe, Ara, Gru, Pav, Lup, Hya, Cae, Cir, For, Nor, Pic, Pyx), celkem jich je 76. Mají asi 370 tvrzení s citacemi a 22 nových fotek, celkem 116.

**Překlady:** ve 20 jazycích, druhý model (Sonnet) opravil asi 85 míst. Nejvíc v tr, kde nahradil latinská jména souhvězdí tureckými. Dál zh-Hant (tchajwanské tvary) a it (Norma je „la Squadra“, protože „Regolo“ je v it Regulus).

**Commity:** fd9b433, 80e9892.

**Ověření na 390 px:** stejně jako minule v dočasné stránce se styly hry. Prošly karty Hya, For a Cae v cs i ar. Žádná nepřetéká a fotky se načetly.

**Mezery:**
- Cae nemá žádnou kulturu, protože jsem nenašla ověřenou, a oddíl „Na jiných oblohách“ se u ní nezobrazí.
- Ara, Nor a Pic mají jen jednu kulturu.
- Nor má jedinou fotku, z ESA/Hubble.
- U Pyx se zdroje rozcházejí: Ridpath uvádí 天廟, zh Wikipedie 天狗.

## Karty dávka 7 (19. 12., 18:49–19:37)
- 12 karet (Tel Ant Aps Men Mic Oct Scl Hyi TrA Cha Crv Ret), cs/en s ověřenými citacemi, 21 fotek (ESO, ESA/Webb, ESA/Hubble), 18 jazyků AI + kontrola Sonnetem. Commity v ~/kod/mirasky: 6da8691, 7162e10.
- 390 px (cs, ar) Oct, Crv, Men: bez přetečení.
- Pokrytí: kartu má všech 88 souhvězdí, 137 fotek. Bez fotky: And, Boo, Cnc, CrB, Dra, Equ, UMi. Bez kultury: Cae. Jen 1 kultura: Ant Ara Cam Cha Cir Hor Ind Lac Men Mic Mon Mus Nor Pic Ret Scl Sct Sex Tel.
- Ke kontrole: Aps (potw2415a) a Mic (potw2350a) mají v kreditu ESA/Hubble i DECam/NOIRLab/DES data; filtr pustil (ESA/Hubble, CC BY 4.0). Rodilý mluvčí: th Mensa, hi přepisy, ko/vi Tiantian a Changsha v pinyinu, tr latinská jména jako u Hor/CrA.

## 2026-12-20 · Formát oblohy v1 (vývojář hry → agent karet, dohodnuto)

**Dohoda (01:13, commit 17b0d31):** platí formát vývojářky obsahu z `~/kod/mirasky/STAV.md` (`data/oblohy/<id>/obloha.json`: verze, typ, balicek jako kód, jmeno s orig, text, tvrzeni, hvezdy_navic s HIP). `data/oblohy.py` bere i plochý tvar níže, oba stejně kontroluje. Odpovědi na její 3 otázky jsou tamtéž.

Prémiové oblohy jsou katalog obrazců nad **stejnými hvězdami** jako hra. Zdroj jedné oblohy je jeden soubor `~/kod/mirasky/data/oblohy/<id>.json`. Hra ho dostane přes `python3 -I data/oblohy.py` jako `hra/oblohy/<id>.json` a v seznamu `hra/oblohy/index.json`. Kontrolu dělá `python3 -I data/oblohy.py --kontrola <soubor>`, vypíše chyby a skončí kódem 1.

```json
{
  "format": 1,
  "id": "cina",                       // a-z, 0-9, pomlčka; „iau“ je vestavěná
  "druh": "katalog",                  // katalog (vlastní čáry) | udalost (Moje noc: čáry z „zdedit“) | svet (vlastní svět)
  "zdedit": null,                     // "iau" = převzít obrazce IAU (Moje noc); jinak null
  "nazev": {"cs": "Čínská obloha", "en": "Chinese sky"},     // cs a en povinně, ostatní jazyky volitelně (jinak en)
  "popis": {"cs": "…", "en": "…"},
  "licence": {"spdx": "CC-BY-SA-4.0", "kredit": "Stellarium, skyculture chinese", "url": "https://…", "poznamka": ""},
  "balicek": {"kod": "B", "cena_usd": 3.99},   // jen pro atrapu nákupu, žádné SKU; null = zdarma
  "udalost": null,                    // u druh=udalost: {"rok_od": 1550, "rok_do": 2650}
  "skupiny": [["jiao", "kang"], ["di"]],      // pořadí otevírání (jako skupiny IAU), první skupina je otevřená
  "obrazce": [
    {"id": "jiao",                    // a-z, 0-9, pomlčka; unikátní v rámci oblohy
     "jmena": {"cs": "Roh", "en": "Horn", "zh-hans": "角"},   // cs a en povinně
     "cary": [[5056, 5107]],          // lomené čáry, čísla HR (Yale BSC), každá čára aspoň 2 hvězdy
     "karta": {"cs": {"text": "…"}, "en": {"text": "…"}},   // volitelné, text karty v jazycích
     "zdroje": [{"nazev": "…", "url": "…", "citace": "≤ 25 slov"}]}   // volitelné
  ]
}
```

- **Hvězdy jsou čísla HR.** Musí být v tabulce hry, tedy hvězdy čar IAU a pozadí do 6,5 mag. HIP ze Stellaria je potřeba převést na HR (Wikidata P528 má obojí). Hvězdu mimo tabulku kontrola vypíše jako chybu.
- **Obrazec** musí mít aspoň 2 hvězdy. Id obrazců a skupin musí sedět: každý obrazec je právě v jedné skupině.
- **Moje noc:** `druh: "udalost"`, `zdedit: "iau"`, `obrazce: []`. Datum a místo zůstávají v telefonu, do souboru nepatří.
- **Postup** si hra vede ke každé obloze zvlášť. Světlo, kousky a dalekohled jsou společné.
- **Nákup** je jen atrapa za vývojářským přepínačem: žádné SKU, StoreKit ani Billing.
- Vzorek formátu: `data/oblohy/vzor-test.json` (3 obrazce nad hvězdami IAU, jen pro testy).

## Pozastavený spouštěč plánu (20. 12. 9:5x, kvůli restartu Macu)
Na pokyn Minie (Vojta 9:50) jsem smazala cron 3595d772. Obnovit až na pokyn Minie, a to přes CronCreate s rozvrhem `1,11,21,31,41,51 * * * *` (každých 10 min, recurring) a tímhle promptem:

```
Spouštěč plánu Továrny, každých 10 minut (Vojta 19. 12.). Rozpočet limitů je schválený (data/navrh-limity-roadmapa.md), rozhoduje brána skripty/rozpocet.py.

1. Jedním příkazem Bash (python) přečti ~/minie/data/tovarna-plan.json. Položka je splatná, když:
   - stav je "plan" a
   - (kdy ≤ teď) NEBO (má "po", ta je "hotovo" a kdy je prázdné nebo ≤ teď).
2. Když žádná splatná není, skonči úplně potichu: bez textu, bez get_usage a bez zpráv.
3. Pro každou splatnou položku:
   a) Zavolej get_usage a pak `python3 ~/minie/skripty/zapis_limity.py <5h %> <5h resetsAt> <týden %> <týden resetsAt>`.
   b) Spusť `python3 ~/minie/skripty/rozpocet.py smi tovarna <položka.limit>`. Když vrátí "smi": false, nezačínej, nastav pozn „čeká na rozpočet: <duvod>“ a zkus to příště. Placené kredity nikdy.
   c) Jinak spusť `rozpocet.py start tovarna`, pak práci podle pole "zadani" (SendMessage agentovi s id v zadání). Když agent dělá jinou věc, pošli mu to jako další v pořadí. Nastav stav "bezi" a "spusteno".
4. Když agent ohlásí hotovo:
   - nastav stav "hotovo" a "skutecne_min";
   - zavolej get_usage a zapis_limity.py;
   - spusť `rozpocet.py konec tovarna`.
5. Zápis pythonem pod zámkem: fcntl.flock na ~/minie/data/tovarna-plan.json.lock, znovu načíst, .tmp, os.replace. Přestav přehled (bash ~/kod/tovarna/zakazky/hvezdarna/prehled/sestav.sh, kopie do ~/minie/projekty/tovarna/nahledy/). Commit `git commit -- data/tovarna-plan.json` v ~/minie.
6. Vojtovi sama nepiš, ani na iMessage (~/minie/CLAUDE.md bod 13, 21. 12.). Otázku, žádost o schválení nebo důležitý výsledek (třeba zastavení kvůli rozpočtu) pošli přes SendMessage hlavní Minie: co potřebuješ, možnosti, doporučení, do kdy. Otázku zapiš i do ~/minie/data/ukoly-vojta.md, sekce 0.
```

Stav při pozastavení:
- audit-a: stav „bezi“, opravy z auditu poslané vývojáři a5f57055f65b85621 v 9:44 a před restartem nedokončené. Po restartu zkontrolovat git log v ~/kod/mirasky.
- premium-1-2: čeká na rozpočet.
- audit-b až audit-f: čekají na Vojtovo OK.

### Kde skončil audit-a (zastaveno 20. 12. v 9:47 na pokyn Minie)
- Commit žádný, HEAD v ~/kod/mirasky je pořád 0b34edb. Rozdělaná práce je necommitnutá v hra/hra.js (10 řádků), nezahazovat.
- Bod 1 (po dokončení kousku se nic neděje): rozepsaný. Nová funkce dokonciOslavu(), časová pojistka u oslavy a přeskočení klepnutím. Netestováno a nezkontrolováno, diff před pokračováním přečíst.
- Body 2–5: v hra.js po nich není žádná změna, začít od začátku.
- Necommitnuté jsou i data/vystup/pokryti.json a simulace.json (původ neověřený, před commitem zjistit) a project.pbxproj (DEVELOPMENT_TEAM, NIKDY necommitovat).
- iOS a Android public změnu nemají. Na konci sestav_native.py, cap copy, kontrola_native.py a testy.
- V ~/minie/data/tovarna-plan.json má audit-a pořád stav „bezi“ a v rozpocet.py je otevřený start. Po obnovení poslat vývojáři pokračování, po dokončení `rozpocet.py konec tovarna`.

### Obnoveno po restartu (20. 12. 9:52, pokyn Minie)
- Spouštěč plánu běží znovu jako cron a6cf96a6, stejný rozvrh i prompt. Žije jen v téhle relaci, po dalším ukončení aplikace ho obnovit znovu.
- Vývojář a5f57055f65b85621 pokračuje v audit-a od bodu 1.

### audit-a hotovo (20. 12.)
- Commity 3e325a0 a de37a52, 101 testů OK, web, iOS a Android složky shodné, náhled v Domově přestavěný.
- Ověřeno v prohlížeči na 375×700: výsledek po celém souhvězdí i po kousku do 4 s, vodítko u prvního tahu, seznam, karta a „Kam teď?“ říkají totéž, „Ukázat na obloze“ u Býka.
- Neověřeno: telefon, písmo 200 %, návrat po delší pauze, stará hláška při změně jazyka.

### premium-1-2: část nezávislá na rozhodnutí hotová (20. 12., 1f52150)
- Výpočet Měsíce v data/oblohy/moje-noc/mesic.py (do hry nezapojený), odchylka od Astropy do 0,0028°. Čtyři kontrolní zatmění jsou zapsaná z paměti, před vydáním porovnat s katalogem NASA.
- Ostrá verze neumí balíček koupit ani použít. Pro obchod VŽDY sestavit s MIRASKY_RELEASE=1, výchozí sestavení je vývojové a atrapu nákupu má.
- Obsah obou balíčků čeká na Vojtu (PREMIUM.md K11). Položka premium-1-2 nemá v plánu čas, spouštěč ji sám nerozjede. Po OK nastavit kdy.
- Pro právníka: VSOP87 a koeficienty Měsíce (ELP-2000/82, výběr J. Meeus).
- Náhled v Domově se sestavuje přes `python3 -I hra/sestav_web.py`, nekopírovat ho z dist ručně (ztratí značku náhledu a s ní atrapu).

### Na vědomí: výzkum nových mechanik kreslení (20. 12.)
- Vojta chce víc mechanik kreslení a spojování a silnější začátek. Výzkum běží v noci 21. 12. (1:44), zadání ~/kod/vyzkum/prilezitosti/idle-s-novym-pravidlem/ZADANI-MECHANIKY-HOOK-2026-12-20.md.
- Do Vojtova rozhodnutí neměnit „Mlhovinu od 3. dne“ ani pořadí v první návštěvě a neladit onboarding. Audit d, c9, b, c, e, f běží dál podle plánu. U audit-b dělat řádek „Jazyk: … ›“ při prvním spuštění jen malý, bez zásahu do pořadí kroků.
- **Mlhovina a Expozice se v náhledu nikdy neobjeví** (nález Výzkumu 20. 12., potvrzeno v jadro.js `zacni`: zásobník ≥ 1 = vždy základní tah, bez limitu je pořád plný). Ostrá verze limit má. Náprava = položka plánu mechaniky-nahled (tlačítka ve vývojářském menu).
- K ověření: 1. návštěva v ostré verzi dá podle simulace Výzkumu 2 kousky, ONBOARDING.md počítá se 3. Nechat na Vojtovo rozhodnutí o začátku hry.
- **Zjednodušená Mlhovina už v první návštěvě:** podle Výzkumu ji Vojta 20. 12. schválil („Ano“, vyzkum 7df73ff). Plná Mlhovina zůstává od 3. dne a tieru 2. Ve hře zatím nic neměnit, čeká se na prototyp a předávku od Výzkumu. Do ROZHODNUTI.md zapsat až s předávkou, po ověření Vojtovy odpovědi.
- **Smaragd 2.4.3 zapracovaný (20. 12.):** mezery mezi tlačítky v listech a dialozích 12 px, web i iOS/Android sestavení. Dvojice tlačítek na kartě se u některých jmen zalomí na dva řádky, necháváme. Starší chyba od Designu: některá dlouhá tlačítka jsou širší než řádek (8 případů na 390 px, 175 na 320 px), patří k audit-e (písmo).
- **Smaragd 2.4.2 „HUD hry“ (Vojta 20. 12. přes Design):** D-n1 a D-n2 jsou schválené, vlastní záložní pravidla skla z hra.css smazaná. Šedý druhý řádek ve značce zůstává: scéna je vždy tmavá, v nejhorším odhadu (záře Mlhoviny) má 5,3:1. Kdyby se pod HUD dostala světlá plocha (Měsíc v balíčku Moje noc, světlé pozadí), dát `#radek` barvu `--text`.
- **Ke kontrole:** nejvýš 4 skleněné prvky naráz. HUD má 2, s listem a ovládáním mapy jsou 4, toast by byl pátý. Neověřeno.
- **Testy zrychlit:** celá sada trvá ~27 s v jednom procesu, rozdělit na souběžné skupiny.
- **Přestavění hry před ▶ (ověřeno 20. 12.):** krok je v obou projektech od 1309c82 (Xcode: první fáze „Mirasky: přestavět hru“, Android: `preBuild` závisí na `mirasky_prestavet_hru`). Skript spuštěný s holým prostředím opravil schválně podvrženou starou verzi v obou appkách za 1 s. Samotný build v Android Studiu od přidání kroku nikdo nepustil (poslední apk je z 19. 12. 16:40).
- **Mechaniky v náhledu a audit D (20. 12., b91d81b a 7dec339):** vývojářské menu má „Play Nebula“ a „Play Exposure“ (jen debug a náhled, nic se neukládá). Hvězdičky už podle odchylky počítala hra dřív, vzorec ani prahy se neměnily, jen je hlídá test. Nový přepínač Režim Zen v Nastavení (výchozí vypnuto) po tahu schová hvězdičky, procenta i čísla, světlo a rekordy se počítají dál.
- **Mlhovina v záběru (20. 12., 2405a60):** plocha s prachem je celá mezi HUD a nápovědou na každé obrazovce, v běžné hře i z vývojářského menu. Vzhled prachu, pravidla a odměny beze změny.
- **Audit C9, denní souhvězdí (20. 12., 6fde401):** řádek „Dnešní souhvězdí“ v listu „Kam teď?“ od 2. návštěvy. Celý obrys bez světla a bez kousku, nemění postup, u nehotového ani kartu a rekord. Série jen roste, vynechaný den ji nezruší, v Zenu je schovaná. Pravidla v hra/denni.js, uložení v meta.denni.
- **Audit B, jazyk a místo (20. 12., e43eeac):** jazyk = ruční volba > telefon > angličtina (dělal to už sit-sdk), ?lang platí jen pro to jedno otevření. V 1. kousku malé „Jazyk: … ›“ pod nápovědou, zmizí s prvním tahem. Karta: věta, jak souhvězdí vychází na šířce hráče (výpočet z hvězd), a kultura hráčova jazyka první (zh, ar, hi).
- **Otevřené:** 50 a víc textů karet dál mluví o střední Evropě, Japonsko a Korea v kulturách chybí (nejsou zdroje v datech). Je to práce pro karty, ne pro hru.
- **?test=1 bez ulozit=1 dřív zapisovalo** do uložené hry, od e43eeac jen do paměti. Uložená hra v náhledu na 8765 je od 20. 12. přepsaná zkouškami vývojáře (seed 1), původní stav obnovit nejde.

## Audit C bez série (20. 12. 2026, 17:14–17:26)
- 44f1b13 hledání (hra/hledani.js), 70c0402 album a statistiky v profilu, 3d36aa7 „Dnešní noc“ (hra/noc.js, hra/zatmeni.js). Album, statistiky i „Dnešní noc“ až od 2. návštěvy; hledání dál od 3. jako dřív.
- Sklo: od šířky 600 px je na mapě i s hláškou 5 prvků (HUD 2, lupa, list „Kam teď?“, hláška). Vyvolá to „Ukázat na obloze“ u souhvězdí pod obzorem. Na 390 a 320 px jsou 4. Neopraveno, jen zapsáno.
- Společný výpočet viditelnosti bere noc pevně 17:00–6:00, v létě tak karta i „Dnešní noc“ píšou „vidět 17:00“ za světla. Neopraveno.
- Album čeká na posouzení Designu: snimky/album-2012/. Při písmu 200 % se ve filtru krátí „Zmapované“ na „Zmap…“.
- Zatmění jsou v datech jen do roku 2030.

## Skutečná tma (20. 12. 2026)
- hra/viditelnost.js počítá noc podle Slunce 6° pod obzorem v místě hráče (J.vyskaSlunce). Nález „noc pevně 17:00–6:00“ z auditu C je tím vyřešený. Polární den: věta k_svetlo, denní souhvězdí se vybírá ze všech otevřených.
- Zbývá: v noci, kdy se mění letní čas, jsou časy po změně o hodinu vedle (posun se bere jeden pro celou noc).
- **Letadla letí plynule (Vojta 20. 12.):** překážky mají vlastní hodiny `prelet`, zvednutí prstu ani další kousek se stejnou překážkou je nenuluje; po přeletu 5 s klid a další. Test `testy/prelet_test.mjs`.
- **Vojtovy připomínky 20. 12. večer (5fa568b):** hotové body 2–6, 8, 9. Velké body rozložené v `PRIPOMINKY-2012.md`, Výzkum V1–V5, Továrna T1–T4.
- **Výzkum V1–V5:** noci 21.–23. 12., výběr pro Vojtu ráno 23. 12. (rezerva 25. 12.). Do rána 22. 12. v náhledu NEMĚNIT čekání a světlo (zmrazeno na 5fa568b), jinak napsat Výzkumu. Proto odložen bod 13 z audit-f.

## Rychlejší start webu (20. 12. 2026, a0b2ff4)
- Měřeno skripty/mereni_startu.py (150 ms na požadavek, jedna linka 1,6 Mbit/s, bez komprese a s no-cache jako server Domova; CPU Macu bez zpomalení). „Před“ = 5fa568b jen se značkami měření.
- První otevření: připraveno 6,04 → 4,00 s, první tah 6,04 → 4,00 s, obloha 6,06 → 4,04 s; staženo 795 → 689 kB do startu.
- Opakované otevření (304): připraveno 1,41 → 0,53 s.
- Změny: preload data, parametrů, binárních souborů a textů (en + odhad jazyka hráče), hra.js první s vysokou prioritou, svazek zmenšený 375 → 266 kB (jména zůstávají). Časy posledních 5 startů jsou ve vývojářském menu.
- Neměřeno: první obraz (panel prohlížeče byl skrytý, paint se nezapisuje), CPU zpomalené 4–6×, telefon a appka iOS a Android (PB14).
- Zbývá: gzip nebo brotli a ETag na serveru Domova (relace Domov). Pořád to omezuje přenos: 689 kB zabere na 1,6 Mbit/s asi 3,5 s.

- 20. 12. 22:40 Design k zalomení tlačítek (9e0c37c, hra.css `.tlacitko:not(.ikonove)`): směr dobrý, patří do Smaragdu 2.4.5, ptá se Vojty. Pravidlo zatím nechat a nic na něm nestavět. Při ano: Design ho převezme s opravenou výškou (`padding-block: max(0px, (var(--dotyk) - 1lh - 2*var(--linka-sila))/2)`, protože při 200 % je dnes 63 px místo 47) a my ho z hra.css smažeme. Při ne: vrátit.
- 20. 12. Vojta k zalomení tlačítek do Smaragdu: „Ano chci“. Předáno Designu. Až pošle 2.4.5, smazat pravidlo z hra.css a přeměřit.

- **Výzva k hodnocení (21. 12., Továrna):** nová nativní závislost @capacitor-community/in-app-review 9.0.0 (MIT, peer @capacitor/core >= 9), zapsaná přes `cap update` do CapApp-SPM/Package.swift a do Android capacitor.settings.gradle a capacitor.build.gradle (Play Review 2.0.2). **Potřebuje nový build na zařízení** (Xcode a Android Studio). Bez buildu appka volání přeskočí, protože plugin není k dispozici. Pravidla jsou v hra/vyzva.js: výzva po dokončeném souhvězdí, od 2. návštěvy, ne 10 min po reklamě nebo nákupu, nejvýš 1× za 14 dní, na webu nikdy.
- 21. 12. 01:15 Výzva k hodnocení a8d4a99 (in-app-review 9.0.0, nový build na zařízení). Řecké mýty I: obloha 8154507, karty dodá agent karet. Otevřené: svet-ukazka se při data/oblohy.py vygeneruje znovu (výstup z 0b34edb není commitnutý), rozhodnout, zda do buildu; HUD „Řecké mýty · 2 z 12“ podle PREMIUM.md chybí.

## Čínská obloha zdarma (Továrna, 21. 12.)
- cina-ukazka je ve hře zdarma (Vojta 20. 12.): bez balíčku a zámku, v novém seznamu Oblohy (řádek „Obloha: … · změnit“ na mapě od 2. návštěvy) se štítkem Zdarma, i v release.
- Licence CC BY-SA 4.0: kredit (Stellarium, Karrie Berglund / Digitalis, Sun Shuwei, tým Stellaria, mapy HK Space Museum) a odkaz na licenci na každé kartě obrazce a v titulcích; upravená jména a texty jsou pod stejnou licencí (share-alike), zapsáno v titulcích.
- **Před vydáním zkontroluje právník** (LICENCE.md v data/oblohy/cina-ukazka: verze 4.0 podle starého info.ini, DRM obchodů vs. 2.a.5.C, volné zveřejnění souboru hra/oblohy/cina-ukazka.json, VOP appky).
- Citace, ZDROJE.md, KONTROLA-PODOBNOSTI.md a LICENCE.md v buildu nejsou (test_oblohy.test_do_hry_nejdou_cizi_texty).
- 天狼 (jedna hvězda) do hry nejde, hra hrát obrazec z jednoho bodu neumí; ve zdroji zůstává.

## Ptolemaios: čáry podle popisu v katalogu (Továrna, 21. 12. 02:55, commit 5218535)
- cary.py má TAHY: ruční tahy podle pořadí částí těla u Ptolemaia (Peters a Knobel 1915, latinské popisy), u každého obrazce důvod. Upraveno 12: cep boo peg and tri ari cnc lep argo crt crv cen. Ostatních 36 jsem prošla na náhledu s čísly, tam čáry v pořadí katalogu sedí.
- Pegas: uzavřený čtverec 1–2–4–3, Alpheratz (P 315) je i hlava Andromedy (SDILENE).
- Test: žádné čáry se nekříží (všech 48), ruční tahy jsou ve hře, čtverec je cyklus. 202 testů.
- Snímky: snimky/ptolemaios-cary-pred.svg, ptolemaios-cary-po.svg, ptolemaios-cary-po-cisla.html.
- Pojistka Peters a Knobel jako skript zatím není.

## Celé nebe, balíček 6, jen mechanika (Továrna, 21. 12. 03:00, commit 8dae4bc)
- Atrapové ID `cele-nebe` (kód V, 9,99 USD atrapou). `OB.vlastni` pustí každou oblohu s balíčkem, když je v `meta.vlastnene` cele-nebe. Platí jen tam, kde je povolená atrapa. Skutečné ID obchodu není.
- index.json má `celeNebe` {id, nazev, balicek, slib, slibHotovy} a žádný seznam obloh. Obsah skládá hra (`OB.obsahCelehoNebe`) z položek indexu s balíčkem. data/oblohy.py nepustí oblohu s kódem V nebo s id cele-nebe.
- Slib: klíč `cele_nebe_slib` v textech záměrně není a `slibHotovy` je false. Náhled ukazuje „TEXT ČEKÁ NA VOJTU“ a release kartu ani nákup neukáže. Až Vojta rozhodne: napsat klíč ve 20 jazycích a `slibHotovy: True` v CELE_NEBE (data/oblohy.py).
- Testy (test_cele_nebe.py, cele_nebe_test.mjs): odemyká všechny dnešní placené oblohy i nově přidanou, v release nic, jiný balíček neodemyká ostatní, obsah se rovná indexu, viditelnost release/náhled. Celkem 205 testů.
- 03:01 doplněk (commit 6aa5fe0): obsahCelehoNebe vynechá ukazka: true i v náhledu (obsah: aratos-ovidius, moje-noc, ptolemaios, slavne-noci), test hlídá.
- 03:02 sestavení se všemi 48 kartami (commit f9534ac, karty f100389), zdroje la-fasti a brown1885, 205 testů. Po kritikovi a Poháru sestavit znovu.
- 21. 12. 03:06 Ptolemaios: kritika (overeni/kritika-ptolemaios.md) „pustit s úpravou“, agent karet opravuje. Do detailu balíčku přidat větu, že mýty jsou z Hygina a Ovidia jako u Řeckých mýtů I (vývojář s textem detailu). Po opravách znovu sestavit (vývojář).
- 03:19 sestavení po kritice (commit 16ac22c; karty 6b444d6, citace 6a037ed), věta „Příběhy jsou z Hygina a Ovidia…“ v popisu balíčku cs/en (cary.py). Popis zatím žádná obrazovka nezobrazuje. 205 testů.

- 21. 12. 03:50 premium-detail (5d51f26): obchod Oblohy (Tvoje / Další oblohy s miniaturou, cenou z atrapy obchodu, bez spojení „–“ a „Cenu teď nejde načíst“; Celé nebe; Obnovit nákupy; patička), Detail balíčku (náhled vedle čáry Základního nebe, popis, Koupit za {cena}, ukázka zdarma 1 souhvězdí bez uložení, Co uvidíš navíc, Co je uvnitř, Zdroje a licence). Ptolemaios: ceka "licence", v náhledu koupě zamčená, v release se nenabízí. Kód v hra/obchod.js (líný modul mimo svazek startu). 212 testů. Ověřeno v náhledu 375/320 px a 160 %.

- 21. 12. 04:06 premium-5 svet-1 (457d279 generátor, cb183e3 sestavení): 12 obrazců ve 2 skupinách z tvary.py podle zadani.json agenta karet, 0 společných čar a tvar ≥ 0,08 od IAU i všech obloh (LICENCE.md), HIP v DOMLUVA.md. Index ceka "kontrola": v release se nenabízí, dokud nejsou karty a kroky 3, 4, 7. 221 testů, náhled 375 px (detail, ukázka Brodařova lampa).

- 21. 12. 04:11 T CrB (6dc3e6a): HR 5958 měla V 2,0 z Wikidat (BSC má taky 2,00, vzplanutí 1866); OPRAVY_JASU v data/sestav.py dává klidový jas z Hipparcosu (I/239, HIP 78322, Vmag 10,08), hvězda je pod mezí pozadí a hra ji nekreslí (8286 hvězd). Jiné novy v katalogu nejsou. Miridy v maximu nahlášené koordinátorce, neopravené. 223 testů.

- 21. 12. 04:15 kontrola uložené hry po 6dc3e6a: uložení z verze před opravou (3 zmapovaná souhvězdí, 3 rekordy, 310 světla) načtené v nové verzi, album, profil, rekordy a karty (Dnes vidět, hlavní hvězda) shodné. Uložení indexy hvězd neobsahuje.

## 21. 12. 2026, vývojářka: svet-1 podle karet (d9fa359)
- Id přejmenovaná podle karet. Do zdrojů přibyl allen1899. Jméno, název, popis a legenda jsou převzaté ze svet.json, karty se slučují z karty.json.
- Nové pravidlo v podobnost.py: se známým asterismem nejvýš 2 společné hvězdy; s obrazcem IAU je zakázaný jen stav, kdy má víc než 2 společné hvězdy a zároveň víc než polovinu hvězd obrazce. Pravidlo je i v tvary.py, LICENCE.md a test_svet_1.
- Přegenerované jsou Hrablo, Rákos (kruh zvětšený z 22° na 28°), Plochý člun a Solný krab. Nová HIP jsou v DOMLUVA.md. Karty těchto čtyř obrazců je potřeba upravit (agent karet).
- Ve 4 skupinách prošlo 224 testů, native build je shodný. Náhled na 375 px: detail balíčku ukazuje stav „Čeká na kontrolu jmen“ a zdroj Allen.
- Otevřené: svet-1 a svet-ukazka mají v obchodě stejný název „Hvězdy Solné mělčiny“.
- 04:43, c40a363: sestavené karty z 24b4fe2. Ve 4 skupinách prošlo 224 testů. V náhledu na 375 px jsem otevřela karty Rákos, Plochý člun a Brodařova lampa (Movlet = Sírius); texty v „Jak ho najít“ sedí na nové hvězdy.
- 04:55, eb07db6: id sebrud→rugdal a kesbyl→dyrnal. Jména jsou ze svet.json, kelbod je teď Soumar. Opravy karet z 26e1fcf jsou sestavené. Ve 4 skupinách prošlo 224 testů. V náhledu na 375 px jsem otevřela karty Dyrnal a Soumar. `ceka` zůstává „kontrola“ (TMview, WIPO, právník). Balíček 5 je z mé strany hotový.

## 21. 12. 2026, vývojářka: druhý atlas Messier, krok 1 (5c18f08)
- Data: `data/messier.py` z Wikidata (CC0, `stahni.py wd-messier`), výstup `data/vystup/messier.json`. Obsahuje 110 objektů: 12 mlhovin, 40 galaxií, 29 kulových a 29 otevřených hvězdokup. Souhvězdí jsou ověřená podle hranic VI/49 a nic nehlásí. V TITULKY je nový řádek.
- Hraní: tahem bez čar se hrají M7, M44 a M45 (mají aspoň 3 hvězdy katalogu hry), ostatních 107 Mlhovinou. Příští objekt je ten vybraný v atlasu, jinak nejjasnější nehotový aspoň 15° nad obzorem.
- Hra: `hra/messier.js` se načítá líně po 88 z 88 nebo přes vývojářské menu (Messier atlas now). Přidává druhou vrstvu mapy se 4 typy kresby a kroužkem kolem příštího objektu, druhý seznam v atlasu a text „Nový cíl… · n z 110. Příště …“.
- Vývojářské menu je přesunuté do líného `hra/vyvojar.js`. hra.js má teď 278,7 kB z 280 kB.
- Ověřeno: 231 testů ve 4 skupinách, shoda web/iOS/Android. Náhled na 375 px: skutečná cesta přes 88 z 88, M44 a M45 zahrané tahem přes pointer události, M42 zahraná hlazením.
- Otevřené: velikost chybí u 38 objektů, 7 jasů je nejistých, chybí část vlastních jmen v zh a hi. Karta Messieru je zatím jen zástupná (krok 2).

## Úkol: 2. pád jména souhvězdí v cs a pl (zapsáno 21. 12., zatím neřešit)
Texty mlhovina_radek, roj_napoveda, ms_radek a novy_cil_m dosazují {souhvezdi} v 1. pádu, takže v cs vznikne „v souhvězdí Labuť“ a v pl „w gwiazdozbiorze Łabędź“. Je to starší chyba dat, ne nových textů. Řešení: buď pole s 2. pádem v datech souhvězdí (cs, pl), nebo formulace „souhvězdí: {souhvezdi}“. Nález z kontroly překladů Messieru (overeni/preklady-messier-1.md).

## 21. 12. Messier: opravy po kroku 1 (commit 1ab3e05)
- HUD: v nadpisu jen „M 42“, vlastní jméno na začátku podřádku. Na 375 px má podřádek jen 128 px, takže za jménem se „v souhvězdí … · 0 z 6 hvězd“ ořízne výpustkou (měřeno ve 20 jazycích). Stejně se ořezávala už dřív samotná mlhovina_radek v 16 jazycích. Čeká na rozhodnutí.
- Karta se u Messiera nenabízí (ani „Nakreslit znovu a odemknout“).
- Jména: doložená z Wikidata (alias, štítek zh) a názvů článků Wikipedie, oddíl messier v data/preklady; opravy po kontrole v messier_opravy. Bez jména v jazyce anglické, jinak jen kód.
- M 24 má typ „oblak“ (ms_typ_oblak, 20 jazyků, nezkontrolované).
- Kandidáti fotek: messier-fotky-kandidati.md (110 objektů, nic staženo).

## 21. 12. HUD a kolo 2 (commity 4760322, 826024a)
- 4760322: varianta b (počet první). 826024a ji nahradil podle Designu: nový klíč mlhovina_hud „{n}/{z} · {souhvezdi}“, u Messieru „{n}/{z} · jméno“. mlhovina_radek má zpět původní pořadí a je v aria-label podřádku a ve větě výsledku mlhoviny.
- Měřeno na 375 px: počet je vidět vždy. Delší jména Messieru se ořezávají, například v cs 11 z 20, ve vi/ru/es/it/pt-BR/tr všechna, v zh 0.
- zh M104 草帽星系 (alias ve Wikidata). ko ms_typ_oblak beze změny: 항성운 není doložené, článek 메시에 24 používá 별 무리.
- Fotky: agent aa91e0010667e24b9 vybírá 1 fotku na objekt s ruční kontrolou licence do data/fotky-messier.json (necommitnuté). Test je připravený v $TMPDIR/test_fotky_messier.py.

## 21. 12. Karty Messier dávka 1 (commit 7e76392)
- data/messier.py: jasy podle DOMLUVA.md (M97 None, výběr dalšího bere chybějící jas jako nejslabší). Karty z data/karty/messier/karty.json jen oddíly → data/vystup/messier-karty/{cs,en}.json (líně), v messier.json karta:true a zdroje. Tvrzení a citace do buildu nejdou.
- Pozor: messier.py čte karty.json z pracovní kopie. Agent karet tam má rozpracovanou dávku 2 (44 karet, necommitnuto), proto jsem messier.py po jejím objevení znovu nespouštěla. Vložené jsou jen karty dávky 1 (22).
- Hra: po dohrání objektu s kartou se karta odemkne a nabídne „Otevřít kartu“ (mlhovina i tah). Atlas: hotový objekt s kartou otevře kartu. Obrazovka karty má třídu .messier (v hra.css skryje kresbu, kousky, údaje a tlačítka souhvězdí). Nový klíč k_co_je ve 20 jazycích (nezkontrolovaný). Texty karet jsou jen cs/en, ostatní jazyky ukazují en s lang=en.
- Náhled 375 px: M42 dohraná přes dohraj() → Otevřít kartu → Co to je / Jak ho najít / Příběh / Zdroje; M57 karta i zdroje OK.
- Fotky: výběr hotový (109/110, M56 bez fotky), ale zápis do data/fotky-messier.json hlídač agentovi zablokoval. Soubor leží v /private/tmp/claude-502/s/607269533638/scratchpad/fotky-messier.json, do repa jsem ho nekopírovala (čeká na rozhodnutí uživatele).

## 21. 12. Karty Messier dávka 2 (commit 4205d9e)
- data/messier.py čte karty jen přes git show HEAD:data/karty/messier/karty.json, pracovní kopii (rozpracované dávky 3 a 4) nečte. Ve hře 44 objektů s kartou. Další dávky: commit agenta karet, pak znovu python3 -I data/messier.py a hotovo4.

## 21. 12. Fotky v kartách Messieru (commit 3dad64e)
- messier.py: z data/fotky-messier.json do messier.json pole foto {stranka, src (náhled screen z cdn.eso.org, cdn.esahubble.org, cdn.esawebb.org, storage.noirlab.edu), kredit, licence}. Všech 109 src ověřeno HEAD dotazem (200 image/jpeg), nic staženo.
- Karta: figure.foto (stávající rozvržení z hra.css) nad řádkem s typem, kredit „Foto: <kredit s odkazem na stránku> · CC BY 4.0“. Obrázek se načte až při otevření karty; onerror figuru odstraní. Obrazovka karty Messieru přesunutá do messier.js (rozpočet hra.js 279,7 kB z 280).
- messier.py má volbu --karty <commit>; commit je sestavený s --karty ed64fe0 (dávky 1–2, 44 karet). Dávka 3 (4b51fb1, včetně M56) je commitnutá, ale nevložená, čeká na pokyn.
- Náhled 375 px: M42 OK (1280 px), M31 fotka je mozaika přehlídky s černými zubatými okraji (k výměně?), M56 jen řádek s typem; chybná adresa fotky → zůstane jen řádek.

## 21. 12. Dávka 3 karet a M31 (commit 644cce7)
- Dávka 3 (4b51fb1) ověřená skripty agenta karet (scratchpad/messier/gen/over.py a ng.py, kopie spuštěná nad `git show 4b51fb1:…karty.json`): citace 483 z 483, šestislovné shody 0. Vloženo: python3 -I data/messier.py --karty 4b51fb1, ve hře 66 objektů s kartou.
- M31: noao-m31 (NOIRLab, „T.A.Rector and B.A.Wolpa/NOIRLab/NSF/AURA“, CC BY 4.0, 8175×8292). Stránka i podmínky NOIRLab přečtené, náhled bez zubatých okrajů.

## Hosté, které hra kontaktuje kvůli fotkám Messieru (soukromí, rozhoduje Vojta)
Při otevření karty Messieru se načte náhled fotky přímo z CDN instituce (IP adresa hráče a User-Agent):
- cdn.eso.org (ESO)
- cdn.esahubble.org (ESA/Hubble)
- cdn.esawebb.org (ESA/Webb)
- storage.noirlab.edu (NOIRLab)
Odkaz v kreditu vede (jen po klepnutí) na www.eso.org, esahubble.org, esawebb.org, noirlab.edu. Nic jiného karta Messieru nekontaktuje (texty karet jsou ve hře).

## 21. 12. Krok 2 atlasu hotový (commit a0739fb)
- Dávka 4 (7c497e3) ověřená skripty agenta karet nad git show 7c497e3: citace 921/921, šestislovné shody 0. Vloženo --karty 7c497e3, karty má všech 110 objektů. Náhled 375 px: M87 a M102 (karta, fotka, kredit) OK.
- Otevřené: jas M97 (null, chybí ověřený pramen), hindská jména galaxií a mlhovin (ověřit rodilým mluvčím, 10 objektů bez hi jména), soukromí fotek (hosté výše, rozhoduje Vojta), texty karet jen cs a en (18 jazyků ukazuje en), k_co_je a ms_typ_oblak bez kontroly druhým modelem, M56 bez fotky, 17 fotek pod 1600 px, 2. pád souhvězdí v cs/pl (samostatný úkol), dlouhá jména v HUD se ořezávají (podnět varianta c pro Design).

## 21. 12. reklama-sdk (commit 6941a44)
- Google WebView API for Ads podporuje jen AdSense, Google Publisher Tag a IMA HTML5 (developers.google.com/admob/ios/browser/webview/api-for-ads, …/android/browser/webview/api-for-ads), AdMob ne. Navíc chce obsah z URL sítě, Capacitor načítá lokálně.
- Proto vlastní plugin KartaReklama: iOS v ios/App/App/CapacitorView.swift (MiraskyBridgeViewController, BannerView nad WKWebView v obalu s ořezem), Android KartaReklamaPlugin.kt (Next-Gen ads-mobile-sdk 1.7.0 jako @capacitor-community/admob 9.1, AdView v FrameLayout nad WebView). JS hra/banner.js (líně): poloha místa a výřezu, posun při rolování (rAF), schování při překrytí menu/dialogem, odstranění po zavření karty.
- Jen testovací ID (iOS …/2934735716, Android …/6300978111). Reklama až od 2. návštěvy, po meta.souhlas a po rozhodnutí UMP (sit.consent.status.ads ≠ unknown); npa podle souhlasu. Web a náhled: atrapa „Ad 320×50“, banner.js se nenačte.
- Neověřeno: překlad Swift/Kotlin (PB14). swiftc -parse prošlo (syntaxe). Kotlin v app modulu spoléhá na vestavěný Kotlin AGP 9 (modul admob pluginu má .kt bez pluginu kotlin-android). import GoogleMobileAds v cíli App jde přes CapApp-SPM tranzitivně, ověří až build.

## ptolemaios-pk (21. 12., 08:32), commity 17efb2b a DOMLUVA
- Ptolemaios stojí na Peters & Knobel 1915, Catalogue II (archive.org cu31924012300491, sken n72–n94), CDS (Verbunt a van Gent) se nepoužívá.
- data/oblohy/ptolemaios/pk1915.tsv: 1 028 řádků (pořadí, Inf., velikost P&K, HR podle BSC, způsob, strana skenu). cary.py čte jen ji.
- Ztotožnění:
  - 864 hvězd podle polohy A. D. 100 (3 katalogy OCR);
  - 20 hvězd podle Kat. III a Flamsteeda;
  - 139 hvězd ručně ze skenu.
  - Neztotožněné: 482, 716, 717, 788 a 542 (mimo BSC).
  - Velikosti tam, kde se OCR neshodlo (348), jsem přečetla ze skenu.
- Změny obrazců jsou v DOMLUVA.md. Karty se měnit nemusí.
- Ptolemaios už nemá ceka, takže je ke koupi i v release. LICENCE.md a TITULKY jsou přepsané.

## 21. 12. Celé nebe = pevně 5 obloh (commit 3313b8e)
- Rozhodnutí Vojty 21. 12.: Řecké mýty I, Moje noc, Ptolemaiovo nebe, Slavné noci, Hvězdy Solné mělčiny. Pozdější oblohy v ceně nejsou. Nahrazuje mechaniku z 8dae4bc (odemykala každý placený balíček).
- Seznam id je jen v data/oblohy.py (CELE_NEBE.obsah) → index.json celeNebe.obsah, hra, obchod i vývojářské menu čtou odtud. Sestavení (data/oblohy.py i hra/sestav_web.py) spadne na id, které chybí, opakuje se nebo není placené.
- cele_nebe_slib je ve 20 jazycích, slibHotovy true. Překlady kromě cs nečetl druhý model ani rodilý mluvčí.
- Release: karta i nákup Celého nebe jsou skryté, dokud není k mání všech 5 (dnes čeká svet-1, „kontrola“). Test pro 4 z 5 i 5 z 5. Nákup je dál jen atrapa.
- Vývojářské menu padalo na id „dv-H.sestaveni“ a „dv-H.ted“ (chyba z dřívějška), opravené a hlídané testem.
- 244 testů ve 4 skupinách, padá jen test_jasy_a_karty_v_datech (rozpracované překlady karet Messier). hra.js 279,8 kB z 280, skoro bez rezervy.
- Snímky: snimky/cele-nebe-5/ (cs a de, 390 a 320 px, release bez karty).
- Otevřené: jména obloh jsou jen cs a en, takže v němčině a dalších jazycích je „The Whole Sky“ a anglický výčet. Náčrt navrhy/premium/1-oblohy.html a ROZHODNUTI.md (20. 12.) mají ještě starý stav.
- **Náhled Domova přestavuje jen `python3 -I hra/sestav_web.py` (bez `--bez-nahledu`).** `sestav_native.py` ho nepřepisuje. Po každé změně hry pustit obojí a ověřit čas `nahledy/mirasky-hra/hra.js` (21. 12.: oprava 5914e78 se do Domova napoprvé nedostala).

## 2026-12-21 23:35 · Messier ve 20 jazycích, opravy ze soupisu
- Karty Messieru: překlady v data/karty/messier/preklady/<kód>.json (commitnout dřív, než se pustí data/messier.py, čte z gitu). Kontroly v overeni/preklady-messier-2-*.md, tam jsou i seznamy pro rodilé mluvčí.
- Sestavení 23:30 z 35d588b (web, iOS, Android, náhled Domova), kontrola_native OK. V sestavené webové verzi otevřená karta M12 ve všech 20 jazycích, texty sedí s daty. Na telefonu nezkoušeno.
- Testy: 262 z 262. Souběžně: `ls testy/test_*.py | xargs -n1 basename | xargs -P4 -I{} python3 -I -m unittest discover -s testy -p {}`.
- hra.js 279,7 kB z 280: další změna musí jít do líně načítaného modulu.
- Průchod ut12: pevné kopie release a atrapa podle SOUPIS.md „Jak testovat“, každý hráč vlastní port na localhost.

## 2026-12-21 23:57 · Fotky Messieru ve hře, WebP, strop 50 MB
- fac1611, 65f6795, a7b5ca4: 109 náhledů (720 px) a 137 fotek karet ve WebP (data/fotky_webp.py, kvalita po fotkách), zvětšení po klepnutí, text soukromí ve 20 jazycích, 272 testů. Karta nejde na cizí server, observatoř se kontaktuje až při zvětšení.
- Odhad stažení 42,4 MB z 50. Z toho 18 MB na kód appky je z debug APK, zpřesnit podle AAB (NATIVNI_CAST ve skripty/sestav_native.py).
- Archiv iOS ze sandboxu relace NEJDE (CoreSimulatorService, SwiftPM permissionDenied). TestFlight proto přes schválenou rutinu nebo Terminál.
- Nové texty v 19 jazycích ještě nečetl druhý model (jmena-jazyky).

## 2026-12-22 1:10 · Průchod 12, dávka 1 hotová
- Tereza B, Jaroslav B, Fatma B: záznamy pruchod-12/zaznamy, matice `python3 -I pruchod-12/matice.py`, chyby pruchod-12/CHYBY.md, recepty na stavy STAVY.md.
- Běží ut12-o0 (opravy z D1, vývojářka); na konci připraví dist/pruchod-d2 pro dávku 2 (3:55; Kenji A, Dewi B, Lukas B: porty 18804–18806, atrapa +100, Sonnet, ZADANI-HRACE.md, jen složku kopie změnit na pruchod-d2 a přidat STAVY.md a CHYBY.md s úkolem ověřit opravy).
- Potom velikost-build (AAB), jen když nikdo nesestavuje a nehraje. Žádost schvalovači pro TestFlight vložit až po 7:00. Souhrn Minii v 6:40.

## 2026-12-22 4:20 · TestFlight připravený
- Skript ~/minie/skripty/testflight.sh (zmer | nahraj), staví z commitnutého HEAD v ~/kod/nastroje/testflight, výsledek ~/minie/stav/testflight.json, log ~/minie/logy/testflight-*.log. Bez klíče jen změří.
- Sestavení je debug (Vojta 19. 12.), pro obchod MIRASKY_RELEASE=1. testFlightInternalTestingOnly = nejde poslat do App Storu.
- Podpis v cloudu s klíčem App Manager podle fór Applu někdy hlásí „Cloud signing permission error“, pak role Admin.
- Žádost: ~/minie/schvalovani/testflight.txt.navrh, po 7:00 přejmenovat na testflight.txt. Archiv ani nahrání zatím neproběhly.

## 2026-12-22 4:50 · Jména v jazycích hotová (mirasky 0c42fd2, b4f3b87, cb95187, 835e676)
- Oblohy, Celé nebe, Slavné noci, obrazce a zdroje ve 20 jazycích; souhvězdí domácí v es, pt-BR, tr; id má doložených jen 17, zbylých 71 latinsky. Zdroj Wikipedie, data/preklady/KONTROLA.md. Rodilý mluvčí nečetl.
- NEHOTOVÉ: dlouhé příběhy obrazců u placených obloh jsou jen cs a en, ostatním se ukáže angličtina. Před prodejem mimo cs/en rozhodnout.
- Nativní části nejsou přestavěné (padá test_native_shoda), přestaví ut12-o1. hra.js 285 270 B z 286 720.
- data/sestav.py při běhu zkracuje data/licence/CC-BY-4.0_ESO.txt: necommitovat, opravit v o1.

## 2026-12-22 5:15 · Opravy z dávky 2 hotové, běží dávka 3
- mirasky 28471e9 až c2cf164 (316 testů, hra.js 285 397 B). Kopie dist/pruchod-d3. Texty: 20 jazyků × 5 šířek × 4 velikosti písma, 0 useknutých na startu, tahu, mapě, menu a výsledku; karty, Nastavení a obchod neměřené.
- Změna: objekt Messier bez doloženého jména ukazuje v nelatinkových jazycích jen kód (dřív anglické jméno).
- D3: Tereza A 18807, Fatma A 18808, Dewi A 18809. Otázky pro Vojtu: CHYBY.md 13, 15, 19, 31, 32, 33, 46.

## 2026-12-22 7:30 · Opravy z dávky 3 hotové (mirasky b2efb2c až db6eb66, 331 testů)
- Automat na texty: ~/kod/mirasky/skripty/mereni_textu.py (20 jazyků × 8 oken × 4 písma, všechny obrazovky). Zbývá 52 drobných zlomů slov, 0 useknutých ani přetékajících.
- Kopie dist/pruchod-d4. D4: Jaroslav A 18810, Kenji B 18811, Lukas A 18812 (atrapa +100). Pak ut12-o2.
- Žádost TestFlight odeslaná schvalovači 7:04, čeká na kód od Vojty.

## 2026-12-22 9:35 · Všech 12 hráčů hotových, závěrečné opravy (mirasky ad85cbc, 349 testů)
- Vojta 22. 12. (přes Minii): ano „Zmapovat znovu“, rekord za celé souhvězdí, věta o kvízu, překlad příběhů (plán pribehy-jazyky); ztlumení ve hře NE (jen Nastavení); drobné kousky samo přiblížit s animací (navrhy/drobne-kousky.md, po TestFlightu). Přilepené tlačítko na šířku: dnešní stav do odpovědi.
- Rekord: meta.celky, vážený průměr kousků podle počtu hvězd. Starší vícekouskové rekordy nejdou dopočítat, neukazují se.
- Rutina cz.minie.testflight zapnutá 8:47, běží 2:30 z HEAD. Commity 8964f31 až c900e85 samostatně nestavět (řádky na špatném místě, srovnáno v 347fe7d). Otisky projektu sedí.
- Ověřuje nezávislý hráč na dist/pruchod-o2 (18820, atrapa 18920): zaznamy/overeni-o2.md.
- 10:00 ověřeno nezávislým hráčem, do TestFlightu ano. Doopravené 82 a 83, HEAD e3057ec, 350 testů. Zbývá 84, otázka 85, 18 položek jen na telefonu.
- Vojta 22. 12. večer: hvězdičky jen za celé souhvězdí (navrhy/hvezdicky-za-celek.md, po TestFlightu); přilepené tlačítko na šířku zůstává, výjimka jen pro Mirasky.
- 22. 12. 21:52: první build Mirasek v TestFlightu, 20261222.2150 z e3057ec, appka 39,9 MB, zabalená 27,2 MB (Android 28,1). Klíč má roli Admin (App Manager na podpis v cloudu nestačil). Nahrání jde spustit i změnou ~/minie/stav/testflight-spustit. Změna testflight.sh, project.pbxproj nebo pluginů = nový kód od Vojty, slučovat. NATIVNI_CAST snížit až s dalším commitem hry (drobné kousky).
- 22. 12. 22:12: přiblížení drobných kousků hotové (mirasky d40bf3c, 359 testů, video ~/minie/data/hlaseni/mirasky-priblizeni.mp4), do TestFlightu 2:30. Běží hvězdičky za celek (vývojářka a2049e8bb324e6a22), pravidlo odemčení karty čeká na Vojtu. Ověřit po telefonu: ve vyšších stupních přejezd u 319 z 381 kousků.
- 22. 12. 22:35: hvězdičky jen za celé souhvězdí hotové (mirasky 2cf0e08), přiblížení podle Designu (e61d6b6), 363 testů. HEAD jde do TestFlightu 2:30. hra.js má jen 232 B do stropu. Odemčení karty se přepne v presnostKarty (hra.js), čeká na Vojtu.
- Vojta 22. 12. večer: karta se odemyká podle celého souhvězdí (celek ≥ 40 %), kdo na celku hvězdičku už má, tomu se odemkne. První návštěva, světlo a obtížnost čekají na Výzkum. Animace se nepřeskakují, při meteorech zůstává nakreslené souhvězdí. Ranní souhrn Minii do 7:00.
- 22. 12. 22:45: výběr ze tří hotový (mirasky 3a7da25). Pořadí vývojářky a2049e8bb324e6a22: karta podle celku, doladění, meteory bez přeskakování, vyznačený start kousku. Commity jen do 2:15, vše stojí v 7:00. Ekonomika a kousky podle EKONOMIKA-SVETLA.md až po Vojtově volbě.
- Budoucí funkce (Vojta 22. 12.), nestavět, čeká na Výzkum a pak na Vojtu: astrologický základ v kartách, horoskop z data narození, obloha dne narození (navazuje na Moje noc, datum jen jednou). Plán: astrologie.
- 22. 12. večer: karta podle celku hotová (mirasky 0703e7f), doladění od Designu (981b92e), 368 testů. Běží meteory, pak start kousku.
- 22. 12. 22:55: meteory a animace bez přeskakování hotové (mirasky 3b5ebb2, 8afa1c3, 370 testů), videa mirasky-meteory.mp4 a mirasky-priblizeni.mp4 v ~/minie/data/hlaseni. Běží vyznačený start kousku. Ráno do 7:00 souhrn Minii, 7:10 vše zastavit.
- 22. 12. 23:00: živé zadání je ZIVE-ZADANI.md (píše jen hlavní Minie, má přednost). PLATÍ stavíme, ČEKÁ a VÝZKUM ne. Pořadí prvních souhvězdí stavět jako samostatný seznam, který jde měnit (dnes se počítá podle sezóny a šířky a ukládá do stav.tiery[0]), spolu s první návštěvou.
- 22. 12. 23:15: hotový start kousku (mirasky 2b2b3fd), doladění meteorů (3cf7e29), oslava před meteory (43ce8eb), 75 z 75 testovacích souborů OK. Nic neběží, HEAD 43ce8eb jde do nočního TestFlightu ve 2:30. hra.js má 68 B rezervy. V 6:20 kontrola a ranní souhrn Minii do 7:00.
- 23. 12. 7:15 před převozem Macu: nic neběží, mirasky HEAD 43ce8eb (= build 20261223.0230). Po 14:00: 1) CronList, když chybí spouštěč, obnovit ho (prompt kolem řádku 765), 2) git status v mirasky, tovarna, minie, 3) ranní volby od Minie (ZIVE-ZADANI.md), 4) 14:40 navrhy/doladeni-23-12.md. Vývojářka a2049e8bb324e6a22 nemusí po restartu existovat, pak zadat nové.
- 23. 12. 7:48: na přání Vojty malá verze do TestFlightu, mirasky 98ca0b4 (nahrání spouští Minie). Po 14:00 prohlédnout ve hře.
- 23. 12. 14:10 po převozu: spouštěč běží, repa v pořádku, ranní verze 98ca0b4 prohlédnutá ve hře (jeden kruh, tlačítka při oslavě schovaná). Zadání navrhy/kresli-vse.md má vývojářka a2049e8bb324e6a22, pak doladeni-23-12.md. Náhled mirasky-snimek (18795) schválený.
- 23. 12.: Výzkum potvrdil ceny A i pro strop 8 čar. Zadání navrhy/svetlo-ceny.md, na řadě po kresli-vse. Vzhled cen navrhuje Design.
- 23. 12.: Design poslal varianty spodního ovládání Minii (mirasky-ovladani-0 až -5.jpg). Čeká na Vojtu, nestavět.
- 23. 12.: rozdělení na kousky hotové a ověřené (IAU 159 kousků, v rozmezí Výzkumu). Převod her: rozdělané se nedaruje, nakreslené čáry zůstanou.
- 23. 12. 14:20: kresli-vse hotové (7b547d4, f563a3f), 76 souborů testů OK u mě znovu. Další: svetlo-ceny.md, nová vývojářka.
- 23. 12. 14:50: příběhy všech placených obloh přeložené a zkontrolované (5b82e1a, b4411b7), zapojení po cenách a přenosovém kódu. TestFlight 20261223.1419 = f563a3f.
- 23. 12. 15:02: ceny a konec čekání hotové (493c15c, 77 souborů testů OK i u mě). Dodělává se: vždy tři v nabídce i u prvních pěti, skrytá koupě dalekohledu do Vojtova rozhodnutí, přenosový kód. Pak hlásit Minii pro TestFlight.
- 23. 12. 15:38: 4a1b0aa hotové (vždy tři, výsledek, dalekohled se neprodává, přenosový kód), 77 OK i u mě, nahlášeno Minii pro TestFlight. Běží zapojení příběhů. Zbývá: 640×360 při 200 % nápověda přes jméno (fr, de, ru, pl, nl).
- 23. 12. 15:50: příběhy ve 20 jazycích ve hře (5e570aa), vzkazy vývojářům mimo přenosový kód (e167886), 78 OK i u mě. V TestFlightu je 20261223.1538 z 4a1b0aa, novější commity vezme noc. Čínská obloha zdarma je mimo cs a en dál anglicky. Běží doladění (vývojářka a3f59e1d2477b68cd).
- 23. 12. 16:02: doladění hotové (3755e9b), opravené ztráty při návratu po 15 min během oslavy a roje, 79 OK i u mě. Práce bez čekání došla; dál Vojtova rozhodnutí do 28. 12. a připomínky z telefonu.
- 23. 12. 16:07: běží navrhy/novy-uzivatel.md (Vojta přes Minii, hned). Po hotovém commitu poslat Minii hash a snímek, nahraje sama.
- 23. 12. 16:20: Začít jako nový uživatel hotové (5c4086e, 80 OK i u mě), posláno Minii k nahrání. Před vydáním zavřít 7 klepnutí na verzi v ostré verzi (rozpor ROZHODNUTI 19. 12. × ZIVE-ZADANI 23. 12., platí živé zadání).
- 23. 12. 17:4x: na pokyn Minie vypnutý spouštěč plánu (a6cf96a6), nic nečeká na čas kromě cina-plna. Na ni je jednorázové buzení 994e28ab (11. 1. 2027 1:02, jen v téhle relaci, po restartu obnovit). Spouštěč zapnout znovu, až Minie napíše Vojtovy volby: CronCreate, rozvrh a prompt výš (kolem řádku 765).

## 23. 12. večer: zkouška z telefonu a karty rojů (Továrna, 97fc902, 7d8d784, 2a6078f)
Zadání: ZIVE-ZADANI.md verze 4, oddíl Meteory a animace.
- **Zvuk na iPhonu (97fc902):** zvuk se po zaseknutí sám obnoví (po dotyku i po návratu do hry), hudba je hlasitější. Developer → Sound ukazuje stav a má zkušební tón. Na iPhonu ani v simulátoru **neověřeno**, skutečná příčina ticha není jistá.
- **Meteory:** nejvýš jednou za večer (poledne až poledne), po prvním celém dokresleném souhvězdí, jen v době roje. Letí až za okraj displeje.
- **Noční fotka hvězd:** nový název a popis ve 20 jazycích, bez zámku na 4. den, cena 250. Od 7d8d784 jde nastavit každý večer jednou i bez Mlhoviny a nevyzvednutou fotku nová nepřepíše. V uložené hře se dál jmenuje `montaz`.
- **Karty 10 rojů (2a6078f):** `hra/rojkarta.js` (líný modul), texty `hra/roje-karty/<jazyk>.json`. Otevře je tlačítko roje nahoře (meteory pod kartou stojí) a řádek v Atlasu, kde jsou teď všechny roje podle data. Jazyk bez textů dostane angličtinu.
- **Maxima rojů podle IMO 2027** v `data/sestav.py` (`IMO_2027`). Jižní Delta Aquaridy a Alfa Capricornidy jsou o 3 dny později než dřív.
- **Překlady karet rojů (13008e8):** všech 20 jazyků, 81 testů OK, stažení odhadem 30,3 MB. Rodilý mluvčí je nečetl, nejméně jistá je thajština a vietnamština.
- **K opravě v datech hry:** jména rojů nejsou jednotná. nl má Kvadrantidy jako „Boötiden“, pt-BR jednotné číslo, zh-Hans dvě jména Vodnáře (水瓶座 a 宝瓶座), ko a vi míchají tvary.

## 24. 12. ráno: klepnutí na čínskou oblohu nic neudělalo (Továrna, a082c3e)
- **Příčina:** sdk zapisuje se zpožděním a po klíčích, v appce každý přes most. Hra načetla stránku znovu hned po `uloz()`, zapsala se jen `zaloha`, `postup` s novou oblohou ne. S prázdnou hrou a na webu to nebylo vidět. Zopakováno na release sestavení s napodobeným mostem Capacitoru.
- **Oprava:** `hra/prepnuti.js` (`naDisk` zapíše a ověří čtením, `prepniOblohu` pak teprve načítá znovu). Stejně opravena ukázka balíčku, Restart onboarding a Reset save. **Pravidlo:** před `location.reload()` vždy `naDisk`, hlídá `testy/test_prepnuti.py`.
- Každý nezdar řekne „Teď se to nenačetlo“, po přepnutí hláška „Čínská obloha (ukázka) · Hraješ“ pod HUD.
- 82 testů OK. Na iPhonu **neověřeno**; Restart onboarding, Reset save a ukázka po opravě v prohlížeči nezkoušené.

## 24. 12.: deset voleb, balík A (vývojářka, 73a4243)
- a29dd9e hvězdy kresleného souhvězdí vidět vždy (nejmíň 2,5 px, krytí 0,55, `parametry.json` `hvezda`), 42e23b0 konec vylepšení dalekohledu a vrácené světlo (značka `stav.vraceno`), 73a4243 Mlhovina po třech celých souhvězdích (`mlhovina.odSouhvezdi`).
- 84 testů OK, hra.js 285 804 B. V prohlížeči ověřeno na 320 px. Na iPhonu ne, překlady nečetl rodilý mluvčí.
- Vada do A2: `.toast.nahore` při dvouřádkovém HUD zakrývá jméno souhvězdí.
- Další v pořadí: `navrhy/volby-24-12-a2-ovladani-ceny.md` (běží), pak b-stupne, c-navsteva, d-kukatko, e-znameni.

## 24. 12.: balík A2 (vývojářka, eaef74f), předáno Minii pro TestFlight
- 21d561b dalekohled pryč (uschovaný v `odlozene/dalekohled/`), v rohu jen „Celé souhvězdí“; d635c77 ceny ve zkušební verzi (`atrapaZap` v hra/oblohy.js); eaef74f měkký prach (`hra/mlhovina.js`, líný modul).
- 87 testů OK, hra.js 285 138 B. V prohlížeči ověřeno na 390 a 320 px, na šířku, arabsky, německy při 200 %. Na iPhonu ne.
- Zbývá: překryv šipky s nápovědou při 200 %, „kousek 5 ze 5“ u první oblohy (obojí v balíku B). Umělí hráči balíky A a A2 nehráli, pustit se stupni.
- Vydání 1.0: `navrhy/vydani-1-0.md`.

## 24. 12.: souběžná stavba 1.0
Vojta: 1.0 s nákupy i reklamou, vydat dřív; „Jak se ti hraje?“ jen v Nastavení; Čína a Vietnam mimo první vlnu. Cíl: hra hotová 28. 12. (odhad), zkouška nákupu čeká na smlouvu.
| Celek | Vývojářka | Kde |
|---|---|---|
| stupně | ab0e77f9c92626865 | ~/kod/mirasky |
| první návštěva | ababe0ca24d1b99a9 | ~/kod/mirasky-prace/navsteva |
| Kukátko | a3ec143193253c682 | ~/kod/mirasky-prace/kukatko |
| nákupy, reklama, Xcode | a359ef7741fb83ac8 | ~/kod/mirasky-prace/obchod (větev xcode-1-0 až po schválení) |

Přenos do hlavního repa dělá jen Továrna (fetch z kopie a cherry-pick), pořadí stupně → obchod → návštěva → Kukátko, po každém celá sada. Potom ověření v prohlížeči a umělí hráči (Praha, Buenos Aires, Sydney).
- **Přechod z TestFlightu:** nahraný je eaef74f (build 20261224.0829), stejná kopie je v `~/kod/mirasky/dist/overeni-a2`. Před předáním spojené verze: uložení z ní (rozdělané i dokončené souhvězdí, koupená obloha, čínská obloha, Mlhovina, Noční fotka, světlo) načíst novou verzí na stejné adrese, porovnat postup, světlo, rekordy a nákupy, a přidat je do `testy/stara_ulozeni.json`.
- Reklama potvrzená Minií: tichý řádek v 1. návštěvě (snímek pro Vojtu), 320 × 50 na kartě do 1.0; bez reklamy nesmí zůstat prázdné místo.
- Kontrola jmen svet-1 pro 1.1: `~/minie/data/hlaseni/mirasky-kontrola-jmen.md`.
- **24. 12. 8:50, stupně (balík B) hotové, e7fdf4d** (586721f, 2ca25a8, e7fdf4d; 88 z 88 testů). V prohlížeči ověřeno: stupně 1 až 5, pomoc po 6 s, ústupek o stupeň, přepínač Vždy s čarami, 320 px německy 200 %, na šířku arabsky. Zmrazená kopie dist/overeni-b.
- **Přechod eaef74f → e7fdf4d ověřený v prohlížeči:** 4 hotová souhvězdí, rozdělaný Orion s jednou čárou, světlo 372, karty, rekordy i opakování beze změny. Koupená obloha, čínská obloha, Mlhovina a Noční fotka zbývají do trvalého testu.
- **Vydavatelství, pět bodů (Minie 24. 12.)** ověřeno v kódu a předáno obchodní vývojářce: poloha jde vypnout `coarseLocationCollectionEnabled` (Google Mobile Ads 13.13.0); proužek je napsaný, má jen testovací ID; AdMob.initialize běží při každém startu (sit-sdk native.js); Možnosti reklam vidí jen EHP; chybí vypínače sestavení.
- **Umělí hráči stupňů (Maya 11 en, Alena 58, Tomáš 34; dist/overeni-b):** všichni kreslili ve všech zkoušených stupních a hráli by dál. Opravuje se před nahráním: špatná čára svítí jako správná, těžší opakování ukazuje plný obrys, pomoc po 2 chybách mimo kousek nepřijde. Prověřuje se: částka opakování (slib 52, výsledek 90), stupeň 5 má u Lva méně hvězd než 4. K rozhodnutí později: „Stačí“ → tentýž kousek.
- **Vydavatelství, osm bodů (24. 12.)** zadané obchodní vývojářce, cíl 31. 12.: poloha (iOS i Android Next-Gen vypnout sběr, na Androidu přepínač polohy skrýt), AdMob až po odpovědi, zkušební ID zastaví ostré sestavení, odkaz na zásady (adresa chybí), vypínače nákupy / reklama / čínská obloha, Android bez nákupů kolem 8. 1. **Čínská obloha v 1.0: rozpor** mezi Vojtou 21. 12. (ukázku nechat) a pokynem, který Vydavatelství připisuje Minii (ani ukázku); čeká na potvrzení Minie, výchozí zapnuto.
- **První návštěva (balík C) hotová v kopii navsteva** (308fccf, e397a27), v prohlížeči prošla: Vůz, Kasiopeja, Kříž, Canopus na dva tahy, 320 px 200 %, na šířku arabsky (kopie dist/overeni-c). Vývojářka spojuje se stupni a opravuje: uříznutý obzor na šířku, čáry přes popisky. Umělí hráči Praha, Buenos Aires a Sydney až na spojené verzi. Odchylka od zadání: věta o Orionu a Siriovi jen když je Sirius nad obzorem.
- **Čínská obloha: rozhodnuto (Vojta 24. 12. přes Minii, „Ano, dej si za feature flag“).** V obchodním sestavení vypnutá a její data v balíku vůbec nejsou, ve vývojové a zkušební verzi zapnutá, uložený postup zůstává, zapnutí = jen přepínač, hlídá test. Zadáno obchodní vývojářce. Plná obloha (cina-plna, 11. 1.) odložená bez termínu do vyjasnění licence, buzení 994e28ab zrušené. Platí místo řádku o rozporu výš.
- **Kukátko (balík D) hotové v kopii kukatko** (fac2772, 93c747a, e09734b; 88 z 88 souborů s testem místa v dočasné složce). V prohlížeči prošlo: karta → Co je vedle?, duch prstu, dva nálezy naráz, 6 ze 6, uložení po novém načtení, 320 px německy 200 %, na šířku arabsky (kopie dist/overeni-d). Při přenosu opravit titulky prvních dvou commitů (chybí prázdný řádek). Běží tři umělí hráči.
- **Návštěva + stupně spojené v kopii navsteva** (492b966 až 1f38179; hra.js 285 683 B; 89 z 90 souborů, padá jen test místa bez ../sit, řeší 130b6dd). V prohlížeči opraveno: obzor, popisky, Ukaž mi a dvě věty při 200 % (dist/overeni-e). Běží umělí hráči Praha, Buenos Aires, Sydney.
- **Kukátko, nálezy hráčů Dana a Ruth (čeká se na Petra):** chybí „To jsou všichni sousedé.“, když poslední tah najde dva; zelená tečka po 5 s je nejasná; znovu rozsvícený starý soused vypadá jako nový; 568×320 při 200 % + klávesnice odroluje jméno; Tab na kartě jde na prvky schované pod kartou (ověřit, jestli starší chyba); tah začatý na textu neposune nebe; Achernar v textu, i když není na obrazovce.
- V main už fbaf816 (trvalý test přechodu) a opravy stupňů 6afaba6, 6e56378, e794d9d, 8e4fed8; čeká se na zprávu vývojářky.
- **Kukátko, třetí hráč (Petr, znalec):** „sousedé“ není pravda, je to šest nejbližších souhvězdí, ne ta, která hraničí (Jižní kříž, Malá medvědice, Orion). Seznam zůstává, texty se mění na „Blízko: 2 z 6“ (odchylka od podkladu Výzkumu, živé zadání mluví o „sousedství“). Devět oprav zadáno vývojářce Kukátka (a3ec143193253c682).
- **Stupně hotové: 8444c9c**, 89 z 89 testových souborů, v prohlížeči ověřen tah vedle (zhasne), správné pokračování, stupně 3, 4 a 5 (dist/overeni-f). K nahrání do TestFlightu. Okolní nebe při kreslení bylo od začátku špatně (stupně × hodiny, chyběly hvězdy u 47 souhvězdí), ukázka ~/minie/data/hlaseni/mirasky-nebe-byk.jpg.
- Opakování: slib světla platí pro dosavadní hvězdičky, horší výsledek dá míň (Býk 33 místo 52). Nechávám, zmíněno Minii.
- **Návštěva, umělí hráči Praha, Buenos Aires, Sydney: dohráli všichni.** Vysoká: karta Havrana píše „jaro, nejlépe květen“ i na jihu; hra neřekne, proč je tam jih. Opravy zadány vývojářce návštěvy (ababe0ca24d1b99a9), texty stupňů vývojářce stupňů (ab0e77f9c92626865).
- **Noční fotka hvězd v 1.0 zůstává** (ZIVE-ZADANI ř. 46; odpověď Vydavatelství 24. 12.). Opravit pro jih před 1.0: `jak_3` „Opiš oblouk kolem Polárky.“ je pevné pro všechny (hra/index.html:249), `kresliExpozici` kreslí v pólu jasnou hvězdu i na jihu (hra/scena.js:231). Zadat po návratu vývojářky návštěvy.
- **Kukátko opravené a prošlé v prohlížeči (922e777, 6b299cb):** „Blízko: 2 z 6“, závěr vždy, tah z textu, klávesnice na šířku při 200 %, nebe se na jihu nezastaví. Vrácené dvě drobnosti (uříznutý počet v němčině na 320 px, uříznutý návod na šířku) a k tomu Noční fotka na jihu (`jak_3`, jasná hvězda v jižním pólu). Dělá a3ec143193253c682.
- **TestFlight: 8444c9c nahraný 24. 12. po 9:13** (log testflight-20261224-0913: Uploaded App). Další drobnosti stupňů hotové: 01c1605, 81eacd9, 41e75ce, 7de6a96 (89 z 89). Opravuje se: po „Stačí“ svítí na mapě celé souhvězdí, i když je hotová jen jedna čára.
- **První návštěva po hráčích hotová v kopii navsteva (f2e8cce, 4580752, 1b6de27, ec85912; hra.js 285 863 B):** v prohlížeči ověřeno: nepovedený tah poradí, „Nebe se otáčí kolem tohohle místa“, tři strany trojúhelníku, Acrux při 320 px a 200 %. Texty „Jak ho najít“ jen severně od 23,44°, jinde výpočet (na jihu tím zmizel popis tvaru, případně 1.1). Zbývá umělým hráčům ve spojené verzi: ohlášení „Nejdřív tohle, pak Hydrus.“ a stržení světla jednou, odemčená karta Havrana v Buenos Aires.
- Čeká se na obchod (a359ef7741fb83ac8), pak spojení: stupně → obchod → návštěva → Kukátko. Pozor na hra.js: stupně +140 B proti 8444c9c.
- **Stupně hotové: 837afff** (na mapě limetkou jen uznané čáry; 89 z 89 podle vývojářky, projít při spojení).
- **Kukátko a Noční fotka hotové (1a0f691, 764c661; hra.js 285 832 B, +5 B přijato):** v prohlížeči ověřeno 320 px de a ar při 200 %, 568×320 en, Sydney křížek v jižním pólu místo hvězdy, „Opiš oblouk kolem nebeského pólu.“ Po spojení dát vědět Vydavatelství, že jižní snímek Noční fotky může vzniknout.
- Ke spojení chybí už jen obchod (a359ef7741fb83ac8).
- **SPOJENO 24. 12.: všechny čtyři části v ~/kod/mirasky-prace/spojeni** (sloučení 834659c, e056c8b, 68fc694 + oprava tiché věty), 101 z 101 testových souborů včetně přechodu z eaef74f, hra.js 283 kB. Nalezeno při spojení: ostré sestavení by zahodilo Kukátko (úklid nechával jen moduly volané z hra.js), opraveno; tichá věta o reklamě byla vidět až po rozbalení, opraveno. V prohlížeči (dist/overeni-k) prošlá celá první návštěva Praha, zaplacení 45 jednou, výsledek 320 px de 200 %, na šířku ar.
- Běží závěrečné zkoušky (Buenos Aires, zkušený hráč, obchod a reklama). Potom `git pull --ff-only` do ~/kod/mirasky a hash Minii. **Do hlavního repa až po nich**, noční běh ve 2:30 bere HEAD. Nativní změny (CapacitorView.swift, KartaReklamaPlugin.kt) jsou jen syntakticky zkontrolované, poprvé se přeloží při nahrávání.
- Větev `xcode-1-0` (712a6d6, kopie obchod) čeká na žádost pro schvalovač.
- **ZVUK 24. 12. (3ba643a, nad 837afff, v ~/kod/mirasky i ve spojeni): příčina NENÍ potvrzená, čeká na Vojtův iPhone.** Zkušební sestavení má relaci „playback“ (hraje i v tichém režimu, může zastavit cizí hudbu), obchodní dál „ambient“; zvuk zakládá jen touchend/click/keydown, efekty už ho nezakládají. Developer → Sound: stav, úroveň výstupu v dB, důvody pauzy, tón A (playback) a B (ambient). Vyhodnocení: A ano, B ne = tichý režim/ambient; ani jeden, ale úroveň není „silence“ = tlumí telefon nebo relace appky; „silence“ = hra zvuk nevyrábí. O ostré verzi rozhodne Vojta.
- Buenos Aires ve spojené verzi: bez chyb, strženo jednou. Nízké: věta o jihu až na obrazovce hledání, v „Co je vedle“ po prvním nálezu žádný směr dál, věta o reklamě po každém souhvězdí (4×).
- **ZVUK uzavřený (Vojta 24. 12. „Zvuk funguje“):** 7a08795 v ~/kod/mirasky (89/89) a a7baa58 ve spojeni (101/101). Relace zase „ambient“ všude. Zůstalo: zvuk zakládá jen touchend/click/keydown, efekty ho nezakládají, Developer → Sound (úroveň výstupu, důvody pauzy, tóny A a B). Do TestFlightu 3ba643a nešla.
- **PŘECHOD MEZI KOUSKY (živé zadání v6), nepostavený, čeká na odpověď Minie k reklamě.** Místo zásahu: `dokonciNavstevu` v hra/hra.js po `slav(vysl)`: nedokončené souhvězdí (ne cast, ne cele, ne znovu) → místo `ukazVysledek()` rovnou další kousek jako `tl-noc` (`novaNavsteva`), pohled plynule z DRO.zpet na DRO.zacni, bez skoku `novyVyrez`. Uložení, světlo i počty dělá `J.dokonci` + `uloz()` už před tím, beze změny. Výsledek po kousku dnes nese navíc: Jasnou noc (×2 za kousek, 3 denně), souhlas s reklamou ve 2. návštěvě, dárek Santa (klepnutí), výsledek roje, vysvětlení světla. Santa a souhlas přenést na nejbližší výsledek celého souhvězdí.
- **PŘECHOD MEZI KOUSKY HOTOVÝ, NENÍ v ~/kod/mirasky** (Minie 24. 12.: volba A, rozhodla ona, Vojta může změnit): `ebac335` v ~/kod/mirasky-prace/zvuk (nad 7a08795, připravené k fast-forwardu), ve spojeni `5ac8feb` (102/102). `DRO.prejezd()` v hra/drobne.js, řada světla `rada`/`zRady()` v hra/hra.js; přepnutí na B = `JASNA_ZA_RADU = false`. Limit reklam `JASNA_ZA_DEN`. Cestou opraveno: mezi tahem a oslavou na okamžik problikla mapa. Messier zůstává po staru.
- **Simulace reklamy (5 min denně, dny do celé oblohy, dnes → A 3×):** 1★ 31,9 → 29,2 (+9,1 %), 2★ 21,1 → 19,0 (+10,9 %), 3★ 17,6 → 15,5 (+13,8 %); 20 min 0 až 5 %. Hráč, který už dnes šetří reklamu na celé souhvězdí: 1 až 4 %. A s limitem 2×: −2,0 / +0,5 / +3,5 %. B 3×: +5,4 / +7,3 / +9,5 %. Přes 10 %, proto nahrání čeká na Minii.
- **Kontrola obchodu ve spojeni (HEAD `7ae5044`, 102/102):** všech 7 nálezů opraveno a sloučeno (dvojí nákup při čekání, klepnutí skrz hlášku, věta o Googlu, Obnovit na detailu, mezera proužku 8 s, zalomení DE, text u Celého nebe). Vysoká zůstává adresa zásad soukromí (Vojta).
- **24. 12. 10:00: `ebac335` přenesený do ~/kod/mirasky** (Minie: varianta A, 3 reklamy denně, 90/90 testů i test_misto), do TestFlightu nahrává Minie. Verze 1.0 (`7ae5044` ve spojeni) zůstává v kopii, dokud ji neprojdou umělí hráči (běží: nová hráčka i na šířku, pokročilý s pády). Moje zkouška pádu: světlo i hotový kousek zůstaly ve dvou případech (přejezd, začátek dalšího kousku). Mlhovina po pádu může přijít dřív než další kousek, protože začíná nová návštěva; pak hra pokračuje správným kouskem.
- **24. 12.: verze 1.0 = `c5a258e` (spojeni), 103/103 testů.** Dva umělí hráči, žádná chyba stupně 4. Opraveno: Jasná noc zůstane po návratu z karty, světlo z reklamy nepropadne při odchodu, dvojí klepnutí, čára z jiného kousku není chyba (nová věta ve 20 jazycích), chyba a schované tlačítko ve Snímku z noci, dvojité souhvězdí po otočení v oslavě, uříznutý první kroužek a Noční fotka na šířku, „4 z 4“ u nedokončeného kousku, české předložky.
- **Zbývá z nálezů (nic neblokuje):** Noční fotka má tři jména (Noční fotka hvězd, Expozice, Snímek z noci) a nákup neříká, že začne až další večer; slib „+124 světla“ při opakování je nejvyšší možný, lišta to neříká; nová návštěva uprostřed souhvězdí zmenší nabídku Jasné noci o dřívější kousky; při malém světle je orámovaná jiná volba než na tlačítku; „Tažením nahoru“ nereaguje na tah od textu; M 31 na šířku malá plocha; karta Orionu neříká, kdy přijde; „Pokračuj od Regulus“ bez skloňování; dlaždice „8 h“ bez popisku; tvrdý pád do 1 s po tahu vezme kousek.
- **24. 12.: 1.0 (`c5a258e`) je v ~/kod/mirasky a v TestFlightu, build 20261224.1048.** Žádost pro schvalovač (`xcode-1-0-b`, 92df260) je připravená, podat až po Vojtově OK k textům, po zapnutí hned přenést větev.
- **Další verze `b79ce1b` (spojeni), 103/103:** Noční fotka má jedno jméno ve 20 jazycích, u výměny stojí „Začne při příští návštěvě“ (může přijít i týž večer, proto ne „až další večer“), lišta při opakování píše „až N světla“. Do ~/kod/mirasky až na pokyn Minie.
- **24. 12.: Swift z `xcode-1-0-b` (92df260) zůstává NEPŘELOŽENÝ.** Zkušební `xcodebuild` pro simulátor sandbox zastavil už u balíčků (`permissionDenied`, bez přístupu ke CoreSimulator), ke Swiftu se nedostal. Neobcházet; ověří ho až sestavení mimo sandbox.
- **24. 12.: `b79ce1b` přenesený do ~/kod/mirasky (103/103), do TestFlightu jde v nočním běhu 2:30.** Větev `xcode-1-0-b` posazená na něj: `68fb632` (dřív 92df260, obsah stejný), 104/104, všechny tři otisky v připravené žádosti sedí. Překlad Swiftu dobrovolně spustí Vojta.
- **24. 12.: žádost pro schvalovač podána** (texty odsouhlasil Vojta, poloha bez věty o reklamách). Větev `xcode-1-0-b` = `d18ca00` (b79ce1b + 729ac73 souhlas podle pravidel + projekt Xcode + texty), 104/104. **Po schválení hned `git fetch ~/kod/mirasky-prace/obchod xcode-1-0-b` a `merge --ff-only` do ~/kod/mirasky, mimo 2:15–3:00**, hash Minii. Pozor: v hlavním repu je v project.pbxproj necommitnutý DEVELOPMENT_TEAM, ff ho může odmítnout; řádek předtím odložit a po přenosu vrátit, nikdy necommitovat. Pravidla a podklady: soukromi-obchody-1-0.md.
- **24. 12. 11:20: schváleno a přeneseno.** ~/kod/mirasky HEAD je projekt 1.0 (nákupy, texty žádostí, souhlas podle pravidel) + oprava testu, 104/104. Nový skript nahrávání je zapnutý. Swift nákupů se poprvé přeloží až při nahrání.
- **24. 12.: `34c48f9` je v TestFlightu, build 20261224.1121. Swift nákupů (ObchodPlugin.swift) se přeložil bez chyby.** Nákup, formulář Googlu a žádost Applu na telefonu dál neověřené.
- **Příští verze Mirasek:** vyměnit hvězdičku za společnou ze sady Smaragdu (Vojta 24. 12., Design napíše odkud).
- **Hvězdička je ve Smaragdu 2.4.7:** `#hvezda` (prázdná, obrys) a `#hvezda-plna`. Při výměně v Miraskách smazat místní symbol a poslat Designu snímky.
