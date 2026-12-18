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
