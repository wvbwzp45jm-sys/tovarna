# Příjem: poznámky produkťáka · Hvězdárna

2026-12-18 · porovnání PREDAVKA-HVEZDARNA.md (a podkladů SOUHVEZDI, MECHANIKY, KRITIK) se `sablony/ZADANI.md`, se zakázkou Síť her (ZADANI, ROZHODNUTI 1–24, OBSAH.md, ROZHRANI.md v1.0) a s pravidly Továrny a Minie. Složku `zakazky/sit-her/` jsem jen četla.

## a) Co chybí nebo nesedí

### a1 · Vazba na Síť her
1. ~~sit-sdk ještě neexistuje, rozhraní není zmrazené~~ *nahrazeno po B0:* rozhraní je zmrazené v1.0 (SH-24). Hvězdárna staví rovnou proti `sit-sdk` v `mock` módu (`?test=1`), kritéria B jdou ověřovat hned, emulátory s AdMob až s jádrem M2.
2. **Jména rozhraní se rozcházejí.** Předávka píše `analytics.event()` a „návrat do 24 h“ od prvního buildu; sit-her OBSAH 4.4 má `events.emit()` s **pevným seznamem** (loading, gameplay, round_end, happy, promo_open, transfer) a v native módu **nic neodchází ze zařízení** (podmínka P10, Firebase Analytics vyloučené). Vlastní události Hvězdárny (návrat do 24 h, mechanika, „jen hvězdy“, rewarded na sezení) tam nejsou. Důsledek: z cílů oddílu 7 jde ve v1 změřit jen to, co dají konzole obchodů (instalace, D1, D7), zbytek jen v testech. *Po B0:* rozhodnuto SH-22 (MVP bez analytiky), cíle mechanik jen z kroku 0 a testů; otázka d2 vyřazena.
3. **Křížová propagace (rozhodnutí 15):** Hvězdárna je appka 1, katalog „Další hry“ je u ní prázdný a karta se podle SH-O 7 skryje. Kritérium „karta označená jako promo“ jde ověřit jen s testovacím katalogem. Chybí, kdo Hvězdárnu zapíše do `sit-katalog.json` (id appky, ikona, popisek ve 20 jazycích) pro další appky. Rozhodne vedoucí s produkťákem Sítě her.
4. **Přenos profilu (rozhodnutí 15, SH-O 4.1–4.2):** předávka profil a přenos jen zmiňuje. Chybí:
   - Hvězdárna při prvním startu převezme jazyk a nastavení ze sourozence (X1); postup se mezi hrami nepřenáší, jen identita.
   - **Velikost postupu:** přenos kódem/QR má strop ~2 kB, `save` ≤ 50 kB. Postup Hvězdárny (88 souhvězdí po kouscích, tiery, pásmo, světlo, vylepšení, stav závěrky a rytmu) se musí vejít do 2 kB po kompresi. Doplnit do kritérií B.
   - **Kamera pro sken QR** (SH-O 6, `NSCameraUsageDescription`): Hvězdárna slibuje „žádné oprávnění k poloze“, to platí, ale App Privacy a texty musí počítat s kamerou a Info.plist ve 20 jazycích.
   - Po přenosu na telefon v jiné polokouli zůstanou tiery zamčené podle původní oblohy (správně podle P4), ale „dnes nad tebou“ se přepočte. Uvést v textu přenosu.
5. **Slupka sítě** (Nastavení, Jazyk, Profil, Další hry) je v sdk; Hvězdárna má vlastní úvod, scénu, HUD a menu (šablona Hra). Předávka slupku nezmiňuje, mapa obrazovek ji ve fázi 1 musí započítat (2 klepnutí, B1).
6. **Portal mód:** hra je postavená na návratech po hodinách (idle), portálový hráč přijde jednou na 5–15 min. Pilot M1 ověří sdk, ne obchod; to je v pořádku, ale nesmí se z portálových čísel soudit hra. Ukládání přes CrazyGames data modul posílá pásmo šířky (10°) na server portálu; kritérium „mimo AdMob/UMP nic neodchází“ v portal módu upravit na „nic kromě sdk portálu“.
7. **Písmo:** Smaragd (Bricolage Grotesque) nemá CJK, arabské písmo, dévanágarí, thajštinu (azbuka neověřena). Systémová písma jsou odchylka od Smaragdu, kterou SH-O 5 posílá správci DS před fází 2. Kritérium „bez chybějících glyfů“ na tom závisí. Hvězdárna se přidá ke stejnému posouzení, ne zvlášť.

### a2 · Kritéria přijetí 4a
Předávka už dělí na „Továrna sama“ a „po krocích Vojty“ (kritik bod 4). Část „sama“ ale obsahuje věci, které sama neověří:
- **archiv iOS podepsaný** potřebuje certifikát z Vojtova Apple účtu a Xcode (instaluje Vojta nebo krok přes `~/minie/sprava/`) → přesunuto do C;
- **UMP souhlas** se zobrazí až se zprávou nastavenou v účtu AdMob (Z), testovací reklamy jdou s testovacím ID → reklamy do B, UMP do C;
- **výkon na nejlevnějším Androidu, „který má Továrna“:** Továrna žádný nemá, simulátory zatím nejsou (CLAUDE.md Továrny) → v B jen emulátor s profilem low-end, skutečné zařízení v C;
- **testovací nástroje portálů bez účtu:** není ověřeno, které jdou bez účtu vývojáře (Z) → ověřit v prvním týdnu M1;
- všechno, co volá sdk, čeká na zmrazené rozhraní a jádro M2, ne na Vojtu.
ZADANI proto dělí na **A** (Továrna sama hned), **B** (Továrna sama po sdk a jádru M2), **C** (po krocích Vojty).

Další mezery v kritériích:
- **Spouštěč Mlhoviny:** 4a kontroluje „mlhovinu v tierech 1–3“, ale Mlhovina se odemyká 3. den, kdy hráč má tier 1 a nejvýš tier 2 (tier 3 až do 14. dne). Kontrola musí hledat v tierech, které hráč 3. den skutečně má (ZADANI [T]).
- **Expozice → tier 3:** předávka (oddíl 8) říká, že Expozice přidává kousky souhvězdím tieru 3 („Kolem tvého pólu“). Expozice je od 4.–5. dne, tier 3 až do 14. dne. Buď Expozice smí přidávat do zamčeného tieru (pak nesedí odemykání za světlo), nebo do té doby přidává jinam. Rozhodne Továrna simulací ve fázi 1, zapíše do ROZHODNUTI.
- **Tier 2 do 3. dne** chce ≥ 5 dokončených souhvězdí tieru 1 ze 6 návštěv; tier 1 může obsahovat Ori nebo UMa na 2–3 kousky. Riziko, že kritérium ekonomiky nejde splnit; simulace to ukáže.
- **Ruční volba sever / rovník / jih** vs. „tiery se zamknou“: nevíme, jestli ruční změna přepočítá tiery. Návrh: přepočítá jen před dokončením prvního souhvězdí, pak jen „dnes nad tebou“. Rozhodne Továrna, zapíše.
- **Krok 0 a „první tah“** jsou správně v části po Vojtovi; chybí, jak se výsledek od 5 lidí sebere (prototyp ukládá jen do localStorage, nic se neodesílá). Návrh: prototyp po 7 dnech ukáže krátký kód se souhrnem, který hráč přepíše nebo vyfotí Vojtovi.

### a3 · Krok 0 v 4c
- **Blokuje zbytečně moc:** „před datovou pipeline“. Datový skript 88 souhvězdí a tiery nezávisí na tom, jestli baví Mlhovina; závisí na tom jen katalog mlhovin a krok 2. ZADANI [T]: krok 0 blokuje jen krok 2.
- **Kdo je těch 5 lidí a jak dostanou prototyp:** předávka „okruh, zajistí Vojta“, MECHANIKY počítala s Vojtou a Aničkou. Domov přes Tailscale vidí jen rodina, přílohy v iMessage se ztrácí (PB13), veřejný odkaz je zveřejnění (Hranice Továrny). → otázka d1.
- **Prototyp mechanik** se staví „nad dnešním prototypem“ (226 kB, vložená písma, Smaragd Studio). Je to jednorázová věc, ne základ kódu hry; kód hry začíná čistě v `~/kod/hvezdarna`.
- Krok 0a (audit klíčových slov v Google Play) je práce Výzkumu, ne Továrny; Továrna na něj nečeká kromě názvu.

### a4 · Data souhvězdí a licence
- **Hvězdy:** HYG v4 (CC BY-SA, copyleft na odvozený soubor) nebo CC0 přes Wikidata, pokud pokrytí hvězd z čar 100 % (po B0; pozadí ≥ 95 %). Ověření pokrytí je levné (jeden SPARQL dotaz) a rozhodne, jestli je vůbec co zveřejňovat. Má jít jako první úkol kroku 1. Místo zveřejnění u HYG → otázka d3, až podle výsledku dotazu.
- **Čáry:** ConstellationLines CC BY 4.0, v pořádku. Čísla HR z Yale BSC jen jako identifikátory (soubor BSC nepoužít).
- **Hranice IAU (VI/49):** v appce volitelné (ZADANI: mimo v1). Ale **předpočet je potřebuje**, aby se mlhovina přiřadila k souhvězdí (spouštěč „mlhovina v souhvězdí, které hráč má“), pokud to katalog mlhovin nemá jako pole. Licence CDS „s poděkováním“ je jen znalost (Z). Použít jen při sestavení, atribuce v Titulcích.
- **Mlhoviny:** zdroj poloh, tvarů a případných obrázků nezkoumaný (P4b). Kandidáti z obecné znalosti (Z, neověřeno): polohy z otevřených katalogů (např. OpenNGC, CC BY-SA), obrázky NASA (volné dílo) nebo ESA/ESO (CC BY 4.0), případně tvary kreslené procedurálně. Musí se rozhodnout před krokem 2; licenci zkontroluje Výzkum.
- **Kresby souhvězdí:** předávka o ilustracích postav (Orion jako lovec) mlčí. Obrázky IAU/S&T jen jako vzor, ilustrace Stellaria pod Free Art License (copyleft), vlastní AI kresby by šly proti VKUS („žádná generická AI grafika“). ZADANI [T]: ve v1 jen čáry a hvězdy. Kdyby designér ve fázi 2 chtěl postavy, jde to přes ROZHODNUTI a vlastní kresbu.
- **Jména:** Wikidata CC0 (Z), WGSN bez nalezené licence (fakta, uvést IAU). JA kana, HI/TH tradiční jména (Saptarishi). **BN** je v předávce u „IAU i tradiční jméno“, ale mezi 20 jazyky není → v ZADANI jen HI a TH.
- **Velikost < 300 KB** počítá s 88 větami × 20 jazyků (~150 KB); ve v1 jsou věty jen u tierů 1–3, takže rezerva je velká. Bez problému.

### a5 · 20 jazyků
- Předávka ani sit-her neříkají, **kdo texty píše, kdo překládá a kdo kontroluje**. Kontrola rodilými mluvčími je otázka 2 Výzkumu (neopakuji). Pro Továrnu navrhuji (rozhodne vedoucí): zdrojové texty CS a EN píše produkťák ve fázi 1 v `texty/<jazyk>.json` (formát SH-O 5) s rozpočtem délky `_max`; překlad do 18 jazyků dělá Továrna modelem podle glosáře (jména z Wikidata se nepřekládají); kontrolu dělá **nový agent bez historie** (PB5), automat hlídá klíče, délky a glyfy.
- **Listingy obchodů** (název, podtitul, klíčová slova, popis × 20 jazyků × 2 obchody) nemají vlastníka. ASO je Výzkum (NAZEV), text listingu Továrna? Navrhuji: klíčová slova Výzkum, texty Továrna, zveřejnění Vojta.
- Množná čísla přes `Intl.PluralRules` jsou v sdk; Hvězdárna má hodně čísel („3 hvězdy“, „zbývá 2 souhvězdí“), test musí projít všechny tvary (CS, PL, RU, AR mají víc tvarů).

### a6 · Šířka z časového pásma a soukromí
- Postup je dobrý: bez GPS, bez oprávnění, uložit jen pásmo po 10°. Ve webovém buildu (portál, Capacitor WebView) pásmo z `Intl.DateTimeFormat().resolvedOptions().timeZone`; `zone1970.tab` mapuje pásmo na souřadnice hlavního města.
- **Nesoulad:** SOUHVEZDI 6 říká „žádná položka Location v privacy labelu“, sit-her OBSAH 6 uvádí pro Data safety „přibližná poloha z IP (AdMob)“. Hvězdárna sama polohu nesbírá, ale štítek obchodu za appku včetně SDK AdMob ji mít bude. ZADANI [T] to tak píše.
- „Pásmo po 10°“ se ukládá v `save` a jde do kódu přenosu a v portal módu na server portálu (a1 bod 6). Nevadí, ale zásady soukromí to mají říct.
- Odhad šířky ±5–8° ve velkých státech, VPN pásmo neovlivní, `UTC` pásmo → záloha z locale. Hráči s `Etc/UTC` (častější na emulátorech) testovat zvlášť.

### a7 · Ostatní
- **Bundle ID / package name** se po vydání nedá změnit a název není rozhodnutý (otázka 1 Výzkumu). Návrh: id podle slugu (`…hvezdarna`) s prefixem sítě, nezávislé na názvu; prefix sítě a podpis jedním rozhodnutím pro síť (vedoucí se Sítí her).
- **Výkon:** stírací maska Mlhoviny na levných Androidech v Capacitor WebView je neověřená; řešit v kroku 2 nízkým rozlišením masky (už v P4a).
- **Strop spotřeby** (P4c) je jen informace bez dat o předchozích stavbách; kontrolní bod po kroku 1 stačí.

## b) Odchylky ZADANI od předávky
Od Vojtových rozhodnutí nikde. Proti textu předávky (v ZADANI značka [T]):
1. **Velikost L místo M (N):** podle pravidel Továrny je nový produkt L (2 platformy + portál, 88 souhvězdí, 20 jazyků, 3 gesta). Prakticky: B2 se 3 variantami směru a kritik k architektuře. Stavba po krocích 0–4 zůstává.
2. **Kritéria přijetí ve třech částech** (A, B, C místo dvou); přesunuté: archiv iOS a UMP do C, výkon na zařízení do C (v B jen emulátor), reklamy a portal mód do B.
3. **Spouštěč Mlhoviny** (po B0): od 3. dne a zároveň otevřený tier 2, kontrola v tierech 1–2 (předávka: od 3. dne, tiery 1–3); přepočet „tier 2 do 3. dne“ skriptem v kroku 1.
4. **Krok 0 blokuje jen krok 2**, ne datový skript a jádro.
5. **Krok 1 ve webovém buildu**, Capacitor až s jádrem M2 (předávka: „v Capacitoru na Androidu“). Důvod: jádro M2 se ověřuje na testovací mini hře (pojistka Sítě her) a Hvězdárna se na něj napojí v kroku 4.
6. **BN vypuštěna** z „IAU i tradiční jméno“ (není mezi 20 jazyky).
7. **Privacy:** místo „žádná Location v štítku“ „Hvězdárna sama polohu nesbírá, štítek podle sit-her (AdMob)“.
8. **Přidáno ze Sítě her** (předávka nemá): úkol 9 (profil a přenos), slupka sítě, postup do 2 kB, karta Další hry s testovacím katalogem.
9. **Bez ilustrací postav** ve v1 (předávka mlčí; zapsáno jako drobnost v ROZHODNUTI).
10. Analytika: místo `analytics.event()` jen události sdk (SH-22, MVP bez analytiky); cíle oddílu 7 převzaté beze změny, měří se jen konzole, krok 0 a testy.
Jinak 1:1: problém, uživatelé, úkoly, tiery, mechaniky, rytmus, ekonomika, módy, účty, kill kritéria, rizika, v1.1 a mimo rozsah.

## c) Velikost a pořadí vůči M1 a M2 Sítě her
**Velikost: L** (nový produkt), staví se v krocích 0–4 a každý krok má vlastní kontrolu. Odhad práce předávka nedává (N „M, zpřesnit po kroku 0“); hrubý odhad produkťáka (N): kroky 1–3 ~3–5 týdnů, krok 4 ~1–2 týdny po zmrazeném sdk, k tomu čekání na Vojtu (účty, 14 dní testu, review Apple). Zpřesní kontrolní bod po kroku 1.

**Hned, bez sit-sdk:**
- krok 0b: hrubý HTML prototyp Mlhoviny a Expozice (čeká jen na lidi, d1);
- ověření CC0 hvězd ve Wikidata, výběr zdroje mlhovin a licence (Výzkum);
- krok 1: datový skript (88, čáry, 2D projekce, tiery, tz → šířka), automatické testy tierů 3 lokace × 12 dat, základní tah ve webovém buildu;
- krok 2 po kroku 0: Mlhovina, Expozice, rytmus, ekonomika, boti a simulace;
- krok 3: texty CS + EN, 20 jazyků přes `texty/<jazyk>.json` ve formátu SH-O 5;
- vlastní tenká vrstva `hra → sit` s mockem (reklama 3 stavy, save, consent), aby šlo pak jen vyměnit.

**Proti `sit-sdk` v1.0 (zmrazeno, SH-24) v mocku hned:** `ads`, `consent`, `save/load`, `promo`, události, slupka sítě, portal mód, přenos profilu. **Čeká na adaptéry M1:** skutečné SDK portálů.
**Čeká na jádro M2:** Capacitor šablona, AdMob + UMP + ATT, podpis (klíč sítě), privacy manifest.
**Čeká na Vojtu:** lidé pro krok 0, účty, Xcode, testeři, název a známky, místo zveřejnění dat.

**Pořadí:**
1. Teď souběžně: M1 krok 1 (Bridge vs. adaptéry, rozhraní sdk) ‖ Hvězdárna krok 0b a krok 1. M1 a M2 do té doby jedou na testovací mini hře (pojistka B0 Sítě her), ne na Hvězdárně.
2. Hvězdárna krok 1 hotový → pilot M1 (bod 3) ‖ Hvězdárna kroky 2–3 ‖ M2 jádro.
3. ~~Pilot M1 po kroku 2~~ *nahrazeno po B0:* **pilot M1 na vertikálním řezu po kroku 1** (základní tah + „jasná noc“, portal mód, QA portálů bez Vojtových účtů). Nečeká na krok 0 (7 dní lidí) ani krok 2; Mlhovina a Expozice přijdou na portál dalšími buildy.
4. Až je jádro M2 ověřené na mini hře: Hvězdárna krok 4 jako **appka 1 M2** (AAB, TestFlight). Druhá appka až s druhou hrou (D14).

## d) Otázky pro Vojtu
Neopakuji otázky Výzkumu (název; kontrola jmen a nákupy už Vojta zodpověděl a, a). **Po B0 zbývají 1 a 4.** Otázka 2 vyřazena (SH-22), otázka 3 odložena: položí se, až dotaz na Wikidata v kroku 1 ukáže, že je co zveřejnit.

1. **Krok 0: kdo zkusí nové mechaniky.** Hrubý prototyp Mlhoviny a Expozice má 7 dní hrát 5 lidí; podle toho se mechaniky staví, nebo přepracují. a) 5 lidí z okruhu zajistíš ty, prototyp dostanou jako jeden HTML soubor (funguje offline, nic neodesílá), po týdnu ti pošlou krátký kód se souhrnem a odpoví na 3 otázky; datový skript a základ se staví mezitím *(doporučuji: nic nečeká a nic se nezveřejňuje)* b) jen ty a Anička (rychlejší, ale 2 lidé nejsou 5) c) krok 0 vynechat, mechaniky ověří až uzavřený test.
2. ~~**Co ve hře měřit.** Síť her teď ze zařízení neposílá nic (bez cookies a osobních údajů). Instalace, D1 a D7 dají obchody, ale cíle Hvězdárny jako „návrat do 24 h“, „zkusí obě mechaniky“ a „podíl reklam na sezení“ ne. a) ve v1 nic neodesílat, tyto cíle měřit jen v kroku 0 a v uzavřeném testu (souhrn v appce), po právní kontrole se vrátit *(doporučuji: drží soukromí a nic nebrzdí; tutéž otázku má Síť her, stačí odpovědět jednou)* b) přidat anonymní počty událostí bez ID zařízení.~~ *vyřazeno, SH-22*
3. *(odloženo po kroku 1)* **Kde zveřejnit odvozená data hvězd** (licence CC BY-SA to vyžaduje, jinak ji porušíme). a) Továrna nejdřív ověří volnou variantu z Wikidata (CC0); když pokryje 100 % hvězd z čar (a ≥ 95 % pozadí), nic zveřejňovat netřeba; jinak soubor na stránce vedle zásad soukromí na Firebase `*.web.app`, kterou stejně zakládáš *(doporučuji: žádný další účet ani veřejné repo)* b) veřejné repo na GitHubu.
4. **„Kontext podle jazyka a státu“ ve v1.** Psal jsi, že souhvězdí mají odpovídat lokaci, jazyku i státu. V1 dá: oblohu a pořadí podle šířky z časového pásma, jména souhvězdí ve 20 jazycích, lidová jména jen česká; lidová jména DE, PL, ES, JA jsou ve v1.1, čínská a indická obloha ve v2. a) tak to nech *(doporučuji: škrt kritika, aby pilot sítě nebyl moc velký)* b) lidová jména DE, PL, ES, JA už ve v1 (~+1 den textů a kontroly).

## Po B0 (18. 12.)
Kritik B0: pustit s úpravou. Zapracováno do ZADANI (značka [B0-n]) a ROZHODNUTI (Drobnosti po B0):
1. Spouštěč Mlhoviny = od 3. dne + otevřený tier 2 (zdůvodnění v ROZHODNUTI); přepočet tieru 2 v kroku 1.
2. Vráceno: „nic neodchází“ pro native (jen AdMob/UMP) i portal (jen sdk portálu) v kritériích A/B; riziko 6 vs. 8 tierů a Expozice → tier 3 v Rizicích; postup ≤ 2 kB a kamera QR v kritériích B a v řádku soukromí.
3. Bez kreseb postav jako drobnost v ROZHODNUTI; B2 neotevírá mechaniky ani tiery.
4. `sit-sdk` v1.0 zmrazené (SH-24): kritéria B proti mocku hned; odkazy 1–19 → 1–24.
5. Hvězdy čar 100 % z Wikidata, jinak HYG; VI/49 v tabulce licencí a Titulcích; kamera a pásmo šířky v zásadách soukromí.
6. Otázky: zbývají d1 a d4; d2 vyřazena (SH-22), d3 odložena; řádky o měření přepsány na „krok 0 a testy“.
7. Pilot M1 na vertikálním řezu po kroku 1.
Navíc: odpovědi Vojty Výzkumu (překlad a), nákupy a)) promítnuty do ZADANI.
