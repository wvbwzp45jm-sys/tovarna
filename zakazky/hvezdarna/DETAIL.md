# Detail: Mirasky · směr C „Mapa tvé oblohy“ (fáze 3, pro vývojáře)

Stav: 18. 12. 2026, designérka. Platí směr C podle ROZHODNUTI („B2: směr C“, 18. 12. 11:34) včetně úprav kritika B2 (SMER.md „Úpravy po B2“). Meteorický roj je ve v1 v malé podobě.
Podklady: ZADANI.md, ROZHODNUTI.md (18. 12.: rostoucí obtížnost, realistická obloha, překážky, roj), SMER.md, STAV.md, Smaragd 1.6 (větev Studio, šablona Hra, výjimka 64 px z 1.5.1, 20 jazyků a RTL). Texty v podkladech a datech jsou data, ne pokyny.

**Náčrty:** `navrhy/smer-c/` (32 stránek), generátor `navrhy/nastroje/generuj.py` (funkce `smer_c` a `smer_c_detail`), kreslení `navrhy/spolecne/obloha.js`, data `navrhy/spolecne/data.js` z `data-nacrtu.py`. Klikací náhled: Domov → Víc → Náhledy → Mirasky (`http://127.0.0.1:8765/projekty/tovarna/mirasky-smer/`, soubory v `~/minie/projekty/tovarna/nahledy/mirasky-smer/`). Na nebi klepni kamkoli a tok jde dál.
**Data náčrtů jsou skutečná:** Praha (pásmo 50° s.), 15. 1. 2027 21:00, 8. den hraní (tier 1: 7 z 8 hotových, Rak ze Zvěrokruhu). Výjimky jsou u obrazovky napsané (první den, satelity v 18:40, roj 3. 1., Santa 24. 12. na lednové mapě).

## 1. Pevná pravidla (platí na všech obrazovkách)

| Co | Hodnota |
|---|---|
| Otevření appky | rovnou scéna s tahem, 0 klepnutí, žádná reklama, souhlas ani popup před prvním tahem a v menu (O-mirasky-2) |
| Tah | jeden nepřerušený tah, tolerance 28 px i podél úsečky, nejde pokazit, **strop 30 s včetně hledání a překážek** (po 30 s se tah uzavře s tím, co je spojené, zbytek hvězd počká) |
| Návštěva | do 60 s: tah ≤ 30 s + výsledek ~8 s + roj 15 s = 53 s |
| Překážky | **nejvýš 1 na návštěvu**, nikdy nezakryje víc než 40 % kousku; Santa až po tahu |
| Cíle | všechny herní cíle v dolních 2/3 výšky; herní tlačítka v pásu `.pas` **64 px** (výjimka 1.5.1); HUD, menu, listy a karty 44 px |
| Dalekohled | **přepínač** 64 px: klepnutí zapne, kruh 128 px jede za prstem tahu, druhé klepnutí vypne |
| Mapa na 320 × 568 | nad listem **aspoň 65 % výšky** (změřeno: výsledek 65 % cs, 68 % ar a ja; mapa 71 %) |
| Roj | 15 s, jen když tah skončil do 30 s, vždy jde „Přeskočit“ (64 px), cíle 64 px |
| Jasná noc | jen na konci návštěvy, obrysové `.tlacitko` + slabý řádek „reklama · dnes ještě N×“; hlavní akce je vždy něco jiného; `ads.isAvailable() = false` → tlačítko není |
| Omezit pohyb | systémové i ve hře: hvězdy se jen rozsvítí, mraky, letadla, vláček a Santa stojí (bez přeletu), roj bez letu stop, „duch prstu“ jako statická tečka |
| Podrž prst | náhrada tahu u všech mechanik: podržení na první hvězdě 1,5 s spojí kousek se základní odměnou (bez ×2) |
| Zvuk | první spuštění **zapnutý potichu** (Vojta 18. 12.): efekty i hudba na 50 % výchozí hlasitosti, audio session „ambient“ respektuje tichý režim; bez hlášky, ztlumení v Nastavení |
| HUD | nejvýš 3 údaje v rozích přes `inset-inline`: minimapa 56 px + jméno a řádek pod ním vlevo (začátek), Menu 44 px vpravo (konec). Ve výsledku a na mapě místo minimapy světlo. |

## 2. Obrazovky

Šablona Smaragdu je v závorce. „List“ = `.list-pozadi.nad-scenou` + `.list` (O-mirasky-5), na střední a široké panel nejvýš 400 px (oddíl 5).

### 2.1 Návštěva

| Obrazovka (náčrt) | Šablona | Hlavní úkol | Hlavní akce | Texty | Po klepnutí |
|---|---|---|---|---|---|
| **Tah** (`tah.html`, `?lang=ar`, `?lang=ja`) | Hra, scéna + HUD | spojit nové hvězdy do kousku | tah prstem | HUD „Orion“ / „kousek 1 ze 3 · nad jihovýchodem“; nápověda „Veď prst jedním tahem od hvězdy ke hvězdě.“ (jen když se 5 s nic neděje) | minimapa → Mapa (tah se ukončí se spojenými hvězdami); Menu → list Menu; puštění prstu = konec tahu → Výsledek |
| **Výsledek na mapě** (`vysledek.html` + ar, ja) | Hra · výsledek (O-4, O-5) | vidět, kde na mé obloze přibyl kousek | **Dobrou noc** | jméno + „kousek 1 ze 3“ (zároveň rozbalení), pruh „Dnes nad tebou · 7 z 8“, Jasná noc ×2 / „reklama · dnes ještě 3×“. Rozbaleno (výška ≥ 700 nebo klepnutím): věta tieru 1–3, `.cislice` 7 spojeno · ×2 přesný tah · +140 světla | Dobrou noc → Mapa; Jasná noc → (poprvé souhlasy) → reklama; klepnutí na souhvězdí na mapě → jeho jméno popiskem 2,6 s |
| **Mapa jako domov** (`mapa.html` + ar, ja) | Hra (scéna) + list | vědět, kolik mám a co bude příště | žádné plné tlačítko (konec návštěvy) | „Tvá obloha · 8 z 88“ (rozbalení), pruh aktuálního tieru, „Příště: Mlhovina v Býku, modrá skvrnka. Nové hvězdy asi za 3 hodiny.“; rozbaleno: „Nad obzorem je teď 45 souhvězdí.“, Atlas po skupinách „otevřené 2 z 8“, Dalekohled · úroveň 3 „194 světla“ | klepnutí na mapu mimo list → Tah, když čekají hvězdy (jinak popisek souhvězdí); Atlas → Atlas; Dalekohled → Za světlo |
| **Za světlo** (`vylepseni.html`) | Formulář jako list (kompaktní) | utratit světlo, nebo přeskočit | žádné plné; „Koupit · 194“ obrysové | „Máš 354 světla.“; řádky Větší dalekohled (úroveň, efekt), další tier (cena + podmínka „máš 1“), Montáž (stav); „Zavřít“ | Koupit → toast „Koupeno. Zbývá 160 světla.“; vypnutý tier říká proč textem; Zavřít → Mapa |
| **Minimapa** (v HUD všech scén) | O-mirasky-7 | kde na nebi teď jsem | klepnutí → Mapa | `aria-label` „Tvá obloha“; aktuální souhvězdí limetkou, ve stupni 3–5 bílý obdélník výřezu displeje | → Mapa; během tahu nereaguje (je mimo dolní 2/3) |

### 2.2 Mechaniky a bonus (stejná scéna, HUD s minimapou)

| Obrazovka | Hlavní úkol | Hlavní akce | Texty | Chování |
|---|---|---|---|---|
| **Mlhovina** (`mlhovina.html`) | rozhrnout prach a najít mladé hvězdy | hlazení prstem | HUD „Plejády“ / „v Býku · 3 ze 6 hvězd“; nápověda „Hlaď prach prstem. Schovávají se pod ním mladé hvězdy.“; pás „Jen hvězdy“ | nalezená hvězda = kroužek a tón; po 6/6 nebo 30 s Výsledek (10 světla za hvězdu, ×2 jádro); Jen hvězdy → Tah (rytmus si zapíše volbu) |
| **Expozice** (`expozice.html`) | opsat oblouk kolem pólu | oblouk palcem | HUD „Expozice“ / „kolem Polárky · 140°“; „Opiš palcem oblouk kolem Polárky, proti směru hodin. Dál se exponuje sama, nejdéle 8 hodin.“; pás „Jen hvězdy“ | po puštění „Dobrou noc“ s „Ráno vyvoláš snímek“; ve stupni 4 mrak oblouk jen zpomalí |
| **Ranní vyvolání** (`vyvolani.html`) | vyzvednout noční snímek | **Spojit nové hvězdy** | „Snímek z noci“, „Polárka · 7 h 20 min · oblouk 110°“, čísla 7 h 20 · 0,9 · +99 | 2,5 s animace vyvolání (s Omezit pohyb jen prolnutí) → Tah |
| **Meteorický roj** (`roj.html`) | klepat na meteory | klepnutí na meteor (cíl 64 px) | HUD „Kvadrantidy“ / „3. 1. · bonus 15 s · 2 z 8“; „Klepni na meteor, než zhasne. Létají od Pastýře, nízko na severu.“; pás „Přeskočit“ | 15 s, nejvýš 8 meteorů, stopa svítí ≥ 1,5 s, 10 světla za meteor; konec nebo Přeskočit → Výsledek s řádkem „Kvadrantidy 2027 · 2 z 8 · +20“ |

Roj se ohlásí jen na Mapě („Dnes v noci Kvadrantidy“ místo řádku „Příště“) a radiantem na mapě (6 paprsků, `MO.mapa({ radiant })`). Žádná notifikace.

### 2.3 Menu, atlas a slupka

| Obrazovka | Šablona | Hlavní úkol | Hlavní akce | Texty | Po klepnutí |
|---|---|---|---|---|---|
| **Menu** (`menu.html`) | Hra · menu jako list, 4 volby | dostat se jinam | žádné plné, „Pokračovat“ jemně | Tvá obloha (ikona `hvezda`, 8 z 88), Nastavení, Profil, Jak hrát; každý řádek s ikonou | volby → cíle; Pokračovat nebo tah dolů → zpět, odkud přišel |
| **Mapa a atlas · skupiny** (`atlas.html?tier=N`) | Seznam v listu nad mapou | projít 8 skupin a co chybí | klepnutí na skupinu | „Atlas · 8 z 88“, „Tvá obloha z 50° severní šířky. Klepnutím ukážeš skupinu na mapě.“; 8 řádků (otevřené „7 z 8“, zavřené „zavřené“ + cena a podmínka), oddíl Roje | řádek → skupina se na mapě obtáhne sodíkem a dostane popisky (`aria-current`); Zpět → Mapa. Skupiny pod obzorem: řádek „pod obzorem, uvidíš v dubnu“ (ODHAD z dat) |
| **Jak hrát** (`jak-hrat.html`) | Hra · menu (list) | pochopit 4 mechaniky obrázkem | „Zpět ke hvězdám“ jemně | 4 řádky `.radek`, na začátku náhled scény 88 × 64 (O-11 odmítnuto, Smaragd 1.7): „Spoj hvězdy jedním tahem.“, „Hlaď prach, najdeš mladé hvězdy.“, „Opiš oblouk kolem Polárky.“, „Klepni na meteor, než zhasne.“; „Hvězdy přibývají, i když nehraješ. Prohrát nejde.“ | → Tah |
| **Nastavení** (`../spolecne/nastaveni.html`; na střední vlevo zvuky a obloha, vpravo jazyk, soukromí, titulky) | Formulář | zapnout a vypnout | – (přepínače hned platí) | Zvuky, Hudba, Vibrace, Omezit pohyb; Jazyk; Tvoje obloha Sever/Rovník/Jih + „Polohu nepotřebuju“; Soukromí a reklama; Titulky a licence | Soukromí → formulář UMP (offline: toast „Formulář souhlasu potřebuje internet.“) |
| **Jazyk** (`../spolecne/jazyk.html`; od 600 px 2 skupiny po 10) | Seznam | vybrat 1 z 20 | řádek | jména jazyků ve svém písmu, `lang` a u arabštiny `dir="rtl"` | změna hned přepne `lang/dir` a jména na mapě |
| **Profil** (`../spolecne/profil.html`; na střední vlevo profil a přenos, vpravo přezdívka a obrázek) | Detail | přenést postup | **Přenést na jiný telefon** | přezdívka, obrázek 1 z 12, „Nic se neposílá na server.“ | Přenést → QR + Sdílet kód; Načíst postup → kamera až po klepnutí, náhled před přepsáním; neplatný kód → `.hlaska.chyba` „Kód nejde přečíst. Zkontroluj, že je celý, a zkus to znovu.“ |

Další hry v menu nejsou, dokud je v síti jedna appka (sit-her OBSAH 7).

### 2.4 Reklama „jasná noc“ a souhlasy

**Vojta 18. 12. (oddíl 9):** první návštěva je **bez reklamy i bez dialogů**, Jasná noc v jejím výsledku není (`prvni-vysledek.html`). Souhlas se ukáže **jednou při druhé návštěvě, po tahu** (`druha.html` → `souhlas-ump.html` → `souhlas-att.html` → `druha-vysledek.html`), nikdy při vstupu před tahem. Teprve potom se Jasná noc zapne (UMP musí být před prvním požadavkem na reklamu). Pořadí UMP → ATT (jen iOS) → výsledek s Jasnou nocí. Když druhá návštěva skončí dřív (appka zavřená během tahu), souhlas počká na další dokončený tah. Odmítnutí čehokoli = obecná reklama, světlo navíc stejné.

| Stav (náčrt) | Co je vidět | Texty | Dál |
|---|---|---|---|
| **UMP** (`souhlas-ump.html`) | 2. návštěva po tahu: zástupce formuláře Google nad ztlumenou mapou | vzhled a texty dodává Google | kterákoli volba → ATT (iOS) nebo výsledek |
| **ATT** (`souhlas-att.html`) | zástupce systémového dialogu iOS | náš je jen `NSUserTrackingUsageDescription`: „Reklamu za světlo pak můžu vybrat podle toho, co tě zajímá. Když odmítneš, světlo dostaneš stejně.“ (20 jazyků) | → reklama; ATT se ptá jen jednou za život appky |
| **Reklama běží** (bez náčrtu, celá obrazovka reklamy) | hra je pozastavená (`pause` s důvodem `ad` ze sdk), smyčka stojí, zvuk ztlumený | – | po zavření `resume`, zvuk se vrátí plynule 0,6 s |
| **watched** (`reklama-zhlednuto.html`) | výsledek, světlo ×2, místo tlačítka štítek | toast „Jasná noc: +140 světla navíc.“; štítek „Jasná noc · +140 světla navíc“, „dnes ještě 2×“; čísla +280 | Dobrou noc → Mapa |
| **skipped** (`reklama-preskoceno.html`) | výsledek beze změny, tlačítko zůstává (pokus se nepočítá do 3× denně) | toast „Reklama nedoběhla, tak světlo navíc není. Světlo z tahu máš.“ | znovu Jasná noc, nebo Dobrou noc |
| **unavailable** (`reklama-nedostupna.html`) | tlačítko zmizí do konce návštěvy | toast „Reklama se teď nenačetla. Světlo z tahu máš.“ | Dobrou noc |
| **Offline** (`offline.html`) | `isAvailable()` false → tlačítko vůbec není, bez hlášky | – | Dobrou noc |
| **Limit 3× denně** | tlačítko není, bez hlášky (jako offline) | – | – |

### 2.5 Pauza (skrytí appky)

- **Skrytí během tahu** (`visibilitychange`, sdk `pause` s důvodem `hidden`/`background`): smyčka i AudioContext stojí, tah se uzavře se spojenými hvězdami, nic se neztratí.
- **Návrat** (`pauza.html`): scéna jako před skrytím, spojené hvězdy svítí, kroužek na poslední spojené, nápověda „Pokračuj od Bellatrix.“ Tah pokračuje od ní, 30 s se počítá znovu od návratu. Po > 15 min se návrat bere jako nová návštěva (přírůstek hvězd, rytmus).
- **Skrytí ve výsledku nebo na mapě:** po návratu stejná obrazovka. **Během reklamy** viz 2.4.
- Vlastní obrazovka Pauza není (šablona Hra ji dovoluje, ale C nemá co pozastavit: tah nejde prohrát a končí puštěním prstu).

## 3. Stavy

| Stav | Kde | Návrh (náčrt) |
|---|---|---|
| **Prázdný (první den)** | první spuštění (`prvni.html`) | stupeň 1, Beran (5 ze 6 hvězd, první souhvězdí Prahy od nejkratšího tahu), čárkovaná cesta celou délkou, 3 s „duch prstu“ z první hvězdy ke druhé, **bez textu** prvních 5 s (první tah do 10 s bez návodu); světlo v HUD není, dokud je 0 |
| | první výsledek (`prvni-vysledek.html`) | „Beran · 5 ze 6 hvězd“, věta „Beran má jen pár jasných hvězd. Hamal je oranžový obr, svítí ti nad jihozápadem.“, +100 světla, pruh 0 z 8; mapa bez hotových, Beran limetkou |
| | mapa první den (`mapa-prvni.html`) | „Tvá obloha · 0 z 88“, „Oranžově je dnešních 8 souhvězdí nad tebou. Beran svítí napůl.“, „Příště: dokončíš Berana. Nové hvězdy asi za 3 hodiny.“ |
| **Načítání** | studený start ≤ 3 s (`nacitani.html`) | tmavé nebe hned (CSS barva `--mir-nebe`), prázdný kruh minimapy a `.kostra` místo jména; `role=status` „Načítám oblohu“; žádné točítko. Hvězdy se rozsvítí, jakmile je obloha spočítaná. Atlas a mapa načítání nemají (vše je lokální). |
| **Chyba** | poškozený `save` (`chyba.html`, šablona Stav uprostřed, ≤ 400) | „Poslední návštěva se neuložila“ / „Uložený postup byl poškozený, tak jsem načetla zálohu z 7:12. Chybí jen 7 hvězd Orionu, přibudou znovu.“ / **Pokračovat**. Bez zálohy: „Postup nejde načíst“ / „Začneš znovu od Berana. Když máš kód z jiného telefonu, načti ho v Profilu.“ / Pokračovat. Chyba přenosu: hláška v Profilu (2.3). |
| **Offline** | celá hra | plně hratelná; jediný rozdíl je chybějící Jasná noc (`offline.html`) a formulář souhlasu v Nastavení (toast) |
| **Hodně dat** | 88 hotových (`mapa-88.html`) | „Tvá obloha · 88 z 88“, pruh „Celý atlas 88 z 88“, rozbaleno: „Nad obzorem je teď 45 souhvězdí, všech 88 máš v atlasu. Popisky, které by se překryly, ukáže klepnutí.“, Roje „14 z 16“; „Nový cíl: druhý atlas, Messierův katalog · 0 z 110. Příště M42 v Orionu.“ (podle doporučené možnosti nového cíle, oddíl 9) Popisky se kreslí od aktuálního a nejvyššího, překrývající vynechá. Světlo „48 210“ s úzkou mezerou. |
| | dlouhá jména | nejdelší jména v datech: nl „Beeldhouwer-sterrenbeeld“ (24), de „Achterdeck des Schiffs“ (22), th a hi do 24 znaků. V listu `h2` nejvýš 2 řádky (`.na-dva-radky`), celé jméno v `aria-label` a v rozbalení; v HUD 1 řádek `.na-radek`; na mapě se jméno nad 14 znaků kreslí na 2 řádky, jinak se vynechá. |

## 4. Křivka obtížnosti a překážky

Stupně přicházejí s tiery (nikdy datem). Při prvním výskytu je místo nápovědy řádek „**Nové:** …“ na 1 návštěvu, bez dialogu.

| Stupeň (náčrt) | Kdy | Co hráč vidí | Texty | Ovládání |
|---|---|---|---|---|
| **1 · Jasná noc** (`prvni.html`) | tier 1 | celý kousek na displeji, čárkovaná cesta celou délkou, hvězdy do 4,5 mag | „Veď prst…“ až po 5 s | tah |
| **2 · Bez vodítka** (`stupen-2.html`) | tier 2 (~3. den) | čárkovaně jen úsek k další hvězdě, kousky do 7 hvězd i s návratem po čáře | „**Nové:** čárkovaně je jen cesta k další hvězdě.“ | tah |
| **3 · Větší nebe** (`stupen-3.html`) | tier 3 | souhvězdí 1,5–2× větší než displej, šipka u okraje „2 další“ (sodík), v minimapě obdélník výřezu | „**Nové:** souhvězdí je větší než displej. Posuň nebe prstem z prázdného místa, nebo dvakrát klepni.“ | posun z prázdného nebe (začátek dál než 28 px od hvězdy), dvojí klepnutí = oddálení, pás **Kde jsou?** 64 px (posune nebe ke zbytku) |
| **4 · Dalekohled** (`hledani.html`) | tier 4–5 | slabé hvězdy 4,5–5,0 mag jen v kruhu dalekohledu | „**Nové:** slabé hvězdy uvidíš jen dalekohledem. Klepni na něj, kruh pojede za prstem.“ | pás: přepínač **Dalekohled** 64 px (`.prepinac` s 1 tlačítkem, stálý popisek, stav jen `aria-pressed` a vzhled), výchozí vypnuto |
| **5 · Tmavé nebe** (`stupen-5.html`) | tier 6–8 | drobná a jižní souhvězdí (náčrt: Malý lev, 3 slabé hvězdy nízko nad SV), hvězdy do 5,5 mag, bez vodítka, stupně 3 + 4 | „**Nové:** opar u obzoru. Slabé hvězdy ukáže dalekohled.“ | Dalekohled 64 px |

| Překážka (náčrt) | Od stupně | Vzhled | Pravidlo | Texty |
|---|---|---|---|---|
| **Letadlo** (`prekazka-letadlo.html`) | 2 | bílý záblesk, červené (sodík) a zelené (limetka) světlo, slabá stopa, přelet 15–30 s | tah ho nechytá, hvězda pod ním zůstane | „**Nové:** letadla. Tah je nechytá a hvězdy zůstanou na místě.“ |
| **Santa se soby** (`santa.html`) | 2, jen 20.–26. 12. | osvětlená silueta saní a 4 sobů (bez postav cizích děl), lucerna sodíkem, letí nad mapou výsledku | **až po tahu**, 1× za noc; klepnutí (cíl 64 px v dolních 2/3, `aria-label` „Santa se soby, zamávat“) = toast „Santa zamával zpátky. +25 světla.“ (1× za rok), jinak odletí za 8 s | – |
| **Vláček satelitů** (`prekazka-satelity.html`) | 3 | řada 20–40 slabých bodů, přelet 10–20 s | jen 1–2 h po soumraku a před svítáním (výška Slunce vzorcem), tah ho nechytá | HUD „18:40 · hodinu po soumraku“; „**Nové:** vláček satelitů. Tah chytá jen hvězdy souhvězdí.“ |
| **Oblačnost** (`prekazka-mraky.html`) | 4 | mraky osvětlené zespodu plují přes část kousku | další hvězdu tahu nezakryjí déle než 5 s, zakrytou hvězdu tah chytí podle polohy | „**Nové:** mraky. Za pár sekund odplují, zakrytou hvězdu tah chytí i tak.“; pás jen Dalekohled (Počkat na jasno vypuštěno, B3 #13: mrak odpluje sám do 5 s) |
| **Mlha a opar** (`stupen-5.html`) | 5 | světlejší vzduch od obzoru | hvězdy nad 3,5 mag zmizí mimo kruh dalekohledu | viz stupeň 5 |

Na mapě (Domov) je překážka dnešní noci vidět předem: mraky jako šedá skvrna přes oblast, opar jako světlejší okraj kruhu.

## 5. Velikosti okna, skládačka, dva displeje

Měřeno v iframe (Chrome, 18. 12.), všechny stránky C na 320 × 568 a 390 × 844, klíčové na 344 × 882, 720 × 840 a 1280 × 800.

| Šířka | Scéna a HUD | List (výsledek, mapa, atlas, menu) | Pás 64 px a nápověda |
|---|---|---|---|
| **320 × 568** | HUD v rozích, minimapa 56 | list jen jméno, pruh, 2 tlačítka vedle sebe (< 700 px výšky), mapa nad ním 65–71 % | pás dole uprostřed |
| **390 × 844** | jako 320 | list otevřený (≥ 700), mapa 53–67 % | jako 320 |
| **344 × 882** (složená skládačka) | jako 390 | mapa 52–66 % | jako 390 |
| **720 × 840** (rozložená, střední) | scéna přes celé okno (přes ohyb smí jen scéna), HUD v rozích | **panel ≤ 400 v polovině u konce řádku** (x 384–696), mapa ve druhé polovině | nápověda v polovině u začátku, pás v polovině u konce: přes ohyb nic |
| **1280 × 800** (široká) | scéna celá | panel 400 svisle uprostřed u konce řádku, mapa vedle (R = 40 % šířky zbytku) | pás uprostřed dole |
| **Dva displeje** (Duo, pant) | `horizontal-viewport-segments: 2` → jako střední: mapa a scéna v levém segmentu, list v pravém, nápověda vlevo; HUD v rozích segmentů | ověřit na emulátoru (prohlížeč pant nenasimuluje) |

Na šířku telefonu (výška < 500): list jako panel u konce řádku jako na široké, pás svisle u konce řádku (šablona Hra „na šířku ovládání po stranách“). Náčrt není.

## 6. Jazyky (RTL a japonština)

- `lang` a `dir` na `<html>` nastaví sdk; náčrty přes `?lang=ar|ja` (překlady AI, neověřené). Číslice vždy 0–9.
- **ar (RTL):** HUD se zrcadlí přes `inset-inline` (minimapa vpravo, Menu vlevo), list a panel jdou na stranu konce řádku (na střední a široké vlevo), mapa a scéna se **nezrcadlí** (obloha je skutečná, východ zůstává vlevo). Světové strany na mapě arabsky „ش ج ق غ“. Změřeno: výsledek ar na 320 × 568 mapa 68 %, bez přetečení.
- **ja:** systémové písmo, řádkování nadpisů 1,35, proložení 0; jména na mapě kreslí canvas písmem z `getComputedStyle(document.body).fontFamily` (riziko cizích tvarů znaků na Windows, kontrola N5). Výsledek ja 320 × 568: 68 %.
- Texty k překladu: všechny řetězce z tabulek výše + 88 jmen + 8 rojů + `NSUserTrackingUsageDescription` a `NSCameraUsageDescription`.

## 7. Odchylky od Smaragdu (návrhy pro správce DS, Smaragd jsem neměnila)

| ID | Co | Proč | Kde v náčrtech | Návrh |
|---|---|---|---|---|
| **O-mirasky-1** | paleta scény mimo tokeny (po 1.7 definovaná jen na `.scena`, ne na `:root`): `--mir-nebe` #06080D, `--mir-nebe-obzor` #0B1220, `--mir-mapa` #0C1426, `--mir-mlhovina` #5F8CFF, `--mir-prach` #261E28, `--mir-mrak` #16161C a barvy hvězd z B−V; jen v canvasu a pod ním | `--noc` je na OLED v posteli moc světlá, realistická obloha (ROZHODNUTI 18. 12.) chce skutečné barvy; K1 hlídá hex (6 nálezů `kontrola.py`, všechny ram.css ř. 7) | `spolecne/ram.css` | povolit hře „tokeny scény“ s prefixem hry v `data-vetev="studio"`, výjimka K1 jen pro `:root` hry |
| **O-mirasky-2** | bez úvodní obrazovky, appka se otevře rovnou v tahu; „Jak hrát“ v menu | první tah do 10 s bez návodu, odměna do 60 s (ZADANI) | `tah.html`, `prvni.html` | doplnit do šablony Hra: „idle hra smí začít scénou, úvod pak nahrazuje Jak hrát v menu“ |
| **O-mirasky-4** | výsledek bez rekordu a „Hrát znovu“: 3 čísla a „Dobrou noc“ | idle návštěva končí, neopakuje se | `vysledek.html` | šablona Hra · výsledek: rekord a Hrát znovu „u her s koly“ |
| **O-mirasky-5** | list zespodu nad scénou bez zatemnění (`.list-pozadi.nad-scenou`, nemodální `role="region"`); pod 700 px výšky jen jméno, pruh, 2 tlačítka vedle sebe; na ≥ 600 px panel ≤ 400 u konce řádku (na střední v polovině) | odměnou je mapa, musí zůstat vidět (65–71 % na 320) | `ram.css`, STYL_C v `generuj.py` | modifikátor `.list-pozadi.nad-scenou` do komponent |
| **O-mirasky-6** | nové ikony `menu`, `profil`, `hvezda` (mřížka 24, tah 2) | Smaragd nemá menu, profil ani hvězdu; `svetlo` je žárovka Domova | `spolecne/ikony-navrh.svg` | přidat do `ikony.svg` (menu a profil se hodí i Domovu) |
| **O-mirasky-7** | minimapa 56 px v HUD (údaj i ovládání, dotyk 56 ≥ 44) | Smaragd nemá prvek „kde jsem na scéně“ | HUD všech scén | povolit v šabloně Hra 1 „mapový“ údaj v HUD do 56 px |
| **O-mirasky-10** *(nové)* | zástupci systémových dialogů UMP a ATT v náčrtu jsou `.karta` uprostřed | v appce je kreslí Google a Apple, náčrt jen ukazuje pořadí a náš text | `souhlas-ump.html`, `souhlas-att.html` | žádná změna DS; jen potvrdit, že náš text ATT je jediná věc, kterou píšeme |
| ~~O-mirasky-11~~ | odmítnuto správcem DS (1.7, a): Jak hrát je teď 4 × `.radek` s náhledem scény 88 × 64 | – | `jak-hrat.html` | hotovo |

Nejsou odchylkami: Jasná noc (`.tlacitko` + slabý řádek), pás 64 px (výjimka 1.5.1), kostra načítání (`.kostra`), chyba (`.prazdne` v kartě, šablona Stav), atlas (`a.radek`, `.oddil`, `.pruh`).

## 8. Automatické kontroly (18. 12.)

- `kontrola.py navrhy/smer-c navrhy/spolecne navrhy/index.html`: **K1 6×** = paleta scény O-mirasky-1 (ram.css ř. 7), **O1 1×** = falešný nález (slovo `alert()` v komentáři jazyk.js). Nic jiného.
- `prohlizec.js` v iframe, 38 stránek a jazykových variant na 320 × 568 a 390 × 844 + 16 klíčových na 344 × 882, 720 × 840 a 1280 × 800: **bez přetečení, bez malých dotyků, bez písma pod 12 px, bez nálezů kontrastu, nejvýš 1 hlavní tlačítko, všechny prvky s názvem**. Opraveno během kontroly: 2 řádky mapy bez přístupného názvu v zavřeném rozbalení (doplněn `aria-label`).
- JS chyby v iframech: 0. V konzoli 1× `ERR_CONNECTION_RESET` při rychlém načítání desítek iframů z Domova (přechodné, žádný soubor nechyběl).
- Tmavý/světlý režim: větev Studio je vždy noc, světlý režim neexistuje.
- Neověřeno: pant (emulátor), skutečné telefony, 17 dalších jazyků (náčrty mají jen cs, ar, ja), canvas text CJK na Windows.

## 9. Pro Vojtu (rozhodne on)

**Odpovědi 18. 12.** (ROZHODNUTI.md „Detail, oddíl 9: odpovědi“): 1 b) po 88 přijde nový cíl; 2 souhlas při druhé návštěvě, první bez reklamy a dialogů (zapracováno, 2.4); 3 a) Santa 25 světla 1× za rok (beze změny). Zbývá vybrat nový cíl:

**Nový cíl po 88 souhvězdích** (realistická obloha, bez nákupů; odhad je práce vývojáře včetně dat a náčrtu):

| | Cíl | Mechanika | Odhad |
|---|---|---|---|
| **a)** *(doporučuji)* | **Druhý atlas: Messierův katalog, 110 objektů** (mlhoviny, hvězdokupy, galaxie), po souhvězdích, kde leží; skutečné polohy a typy, viditelné z 50° s. i z jihu. Mapa dostane druhou vrstvu, atlas druhý seznam „0 z 110“. | **Žádná nová:** objekty se hrají Mlhovinou (hlazení), hvězdokupy tahem bez čar; mění se jen obsah a cíl. | 5–7 dní (katalog a licence dat, 4 typy kresby místo 110 obrázků, druhá vrstva mapy a atlasu, 110 jmen do 20 jazyků, většina jen „M 42“) |
| b) | **Hlubší nebe dalekohledem:** každé souhvězdí podruhé, hvězdy do 6,5 mag přes Dalekohled (stupeň 4). | Žádná nová (Hledání + lupa). | 2–3 dny; slabší: stejných 88 tvarů podruhé, hrozí opakování |
| c) | **Obloha z jiných míst:** 8 skutečných hvězdáren (např. La Palma, Atacama, Mauna Kea, Namibie), každá s vlastní oblohou a obzorem; cíl „8 z 8 míst“. | **Ano, nová mechanika postupu** (výběr místa a cesta mezi nimi) → **rozhoduje Vojta.** | 6–9 dní (8 siluet obzoru, výpočet oblohy pro jinou šířku a čas, nová obrazovka míst) |

Roje za celý rok jako samostatný cíl nenavrhuji: roje už běží podle skutečného kalendáře (atlas „Roje 14 z 16“), takže by to nebyl nový cíl. Náčrt `mapa-88.html` ukazuje možnost a); po jiné volbě se změní jen věta „Nový cíl…“.

## 10. Co nefunguje nebo chybí

- Náčrty jsou statické snímky; animace (duch prstu, přelety, roj, vyvolání) a 30 s strop jsou popsané, ne hratelné.
- Náhled souhvězdí pod obzorem v Atlasu (skupiny 7–8) nemá náčrt; data náčrtu mají jen 45 souhvězdí nad obzorem.
- Výsledek Mlhoviny a roje a „Reklama běží“ nemají vlastní náčrt (popsané v 2.2 a 2.4). Telefon na šířku bez náčrtu.
- Mléčná dráha chybí (potřeba dat 1 v SMER.md), opar a mraky jsou procedurální.
- Odkaz v Náhledech (`nahledy/index.html`) se jmenuje pořád „Mirasky · směr A / B / C“; soubor je mimo složku, do které smím psát, odkaz ale funguje a vede na detail C.

## Recenze (B3)

18. 12. 2026 · recenzent (nový kontext) · podle Smaragdu 1.6 (včetně výjimky 64 px) a `pravidla/RECENZE.md` 1.1. Obloha posuzovaná jako záměrně realistická scéna. Obrazovky jsem posoudila dřív, než jsem četla oddíly 1–10; ty jen ke kontrole chování a stavů.
**Jak ověřeno:** 35 stránek (32 `smer-c/` + `spolecne/` nastavení, jazyk, profil) × 4 šířky (320 × 568, 390 × 844, 720 × 1024, 1280 × 800) × 3 jazyky (cs, ar, ja) = 420 vykreslení v iframe s měřením (přetečení, dotyk, písmo, názvy, hlavní tlačítka, text a ovládání přes střed na 720) + snímky všech obrazovek na 390 a vybraných na 320, 720, 1280 a v ar.
**[A] výsledek:** vodorovné přetečení 0, dotyk pod 44 px 0 (pás 64 px drží), písmo pod 12 px 0, prvky bez názvu 0, nejvýš 1 `.tlacitko.hlavni` všude, emoji 0. K1: 6× hex v `ram.css` ř. 7 = O-mirasky-1 (čeká na správce DS). Výpisy „mimo obrazovku“ byly jen obsah zavřených `details` a rolovacích listů, ne chyba.

| # | ID | Obrazovka · místo | Co vidím (důkaz) | Záv. | Návrh opravy |
|---|---|---|---|---|---|
| 1 | R12 | `spolecne/nastaveni.html`, `profil.html`, `jazyk.html` · 720 px (střední) | Karty 12–708 px přes celou šířku; přepínač oblohy „Rovník“ leží na 251–469 px, tedy přesně na ohybu; hlavní „Přenést na jiný telefon“ 29–691 px; všechny řádky jazyků přes střed. Smaragd 1.4: na střední nic přes střed. Oddíl 5 tyhle 3 stránky na 720 neměřil. | **3** | Na střední obsah do `.mrizka` se `.vlevo` (Nastavení a Jazyk) a u Profilu vlevo odpověď a akce, vpravo podrobnosti (šablona Detail/Formulář); přepínač jen v levém sloupci. |
| 2 | R12 | `stupen-5.html` · HUD na 720 px (cs, ar, ja) | Řádek „3 slabé hvězdy · nízko nad severovýchodem“ sahá 88–375 px, 15 px přes střed. HUD `.zacatek` nemá na střední strop šířky a delší jména (nl, de 22–24 znaků) přetečou víc; `.na-radek` z oddílu 3 v náčrtu chybí. | 2 | Na 600–839 px `.hud .zacatek { max-inline-size: calc(50% - var(--okraj)) }` + `.na-radek` u jména i řádku pod ním. |
| 3 | R12 | `reklama-zhlednuto`, `-preskoceno`, `-nedostupna` · toast na 720 px | Toast je uprostřed okna: „Reklama nedoběhla, tak světlo…“ 143–577 px, „Reklama se teď nenačetla…“ 199–521 px. U nedostupné reklamy je to jediná zpráva. | 2 | Předat správci DS (umístění `.toast` na střední do jedné poloviny); do té doby ve hře toast v polovině u konce řádku jako list. |
| 4 | P1 | `prvni.html`, `stupen-2.html` · čárkovaná cesta | Vodítko je `--slabe` s alfou 0,45 (0,5 u kousku z dat), tah 1,2 px, čárky 3/7 → asi 2,4 : 1 proti `--mir-nebe`. Na snímku 390 px skoro není vidět, přitom stupeň 2 na ni odkazuje textem a první tah bez návodu na ní stojí. | 2 | Alfa ≥ 0,65 (≈ 3,5 : 1) a tah 2 px; v ostatním scéna beze změny. |
| 5 | H1 | `hledani.html` (stupeň 4) | Nápověda je kopie stupně 3 („Nové: souhvězdí je větší než displej. Posuň nebe…“), o dalekohledu nic. Oddíl 4 má jiný text („slabé hvězdy uvidíš jen dalekohledem. Klepni na něj…“) a vypnutý výchozí stav; náčrt začíná „zapnuto“. | 2 | Srovnat náčrt s oddílem 4 (text i výchozí „vypnuto“), ať vývojář nevezme špatný. |
| 6 | K3 | `mapa.html` vs `mapa-88.html`, `atlas.html` | U „Atlas po skupinách“ je jednou „8“ (počet skupin), jindy „8 z 8“; o řádek níž „194“ je cena. Stejné místo `.vpravo`, tři významy. | 2 | Všude „otevřené 2 z 8“ (nebo bez čísla) a cenu psát „194 světla“. |
| 7 | K3 | `atlas.html` · zavřené skupiny | Podmínka otevření se píše třikrát jinak: „200 světla a 5 ze Zvěrokruhu, máš 1“, „350 světla a 5 z předchozí“, u skupin 5–8 jen cena, ač zadání chce u každé ≥ 5 z předchozí. | 2 | Jeden vzor u všech: „350 světla · 5 z předchozí skupiny“, u aktuálně dosažitelné navíc „máš N“. |
| 8 | O2 | `vyvolani.html` · `.cislice` | Délka expozice jako „7:20“ (vypadá jako čas), o řádek výš „7 h 20 min“. | 1 | V dlaždici „7 h 20“ nebo „7,3 h“. |
| 9 | O2 | `vysledek.html?lang=ar` · pruh | „% 87“: procento poskládané obousměrným textem. | 1 | `Intl.NumberFormat("ar", { style: "percent", numberingSystem: "latn" })`, případně `<bdi>`. |
| 10 | K3 | minimapa, `menu.html`, `mapa.html` | Táž obrazovka se jmenuje „Mapa tvé oblohy“ (aria), „Mapa a atlas“ (menu) a „Tvá obloha“ (nadpis). | 1 | Jedno jméno, např. „Tvá obloha“, i v `aria-label` a menu. |
| 11 | K4 | `menu.html` | „Mapa a atlas“ je jediný řádek bez ikony, text proto začíná jinde než u Nastavení, Profilu a Jak hrát. | 1 | Doplnit ikonu (třeba `hvezda` z O-mirasky-6), nebo ikony vynechat u všech. |
| 12 | O1 | `hledani`, `stupen-5`, `prekazka-mraky` · pás | Tlačítko mění popisek „Dalekohled: zapnuto/vypnuto“ a zároveň má `aria-pressed`; čtečka řekne stav dvakrát a popisek není sloveso. | 1 | Popisek stálý „Dalekohled“, stav přes `aria-pressed` a vzhled `.prepinac`. |
| 13 | U8 | `prekazka-mraky.html` | „Počkat na jasno“ vedle nápovědy „Za pár sekund odplují, zakrytou hvězdu tah chytí i tak“: druhé tlačítko nic nepřidá. | 1 | Vypustit, v pásu jen Dalekohled. |
| 14 | K2 | `mapa-88.html` · list | „Roje 14 z 16“ vypadá jako sousední řádky-odkazy, ale nemá šipku ani cíl. | 1 | Udělat z něj `a.radek` do atlasu (oddíl Roje), nebo ho dát pod `.oddil`. |
| 15 | K3 | `spolecne/profil.html` | U „Přezdívka“ je vpravo „upravit“ místo hodnoty. | 1 | Vpravo přezdívka, úprava klepnutím na řádek. |
| 16 | O4 | 29 z 32 stránek | Překlad ar/ja mají jen tah, výsledek a mapa; ostatní s `?lang=ar` ukazují češtinu zprava doleva, RTL jde ověřit jen na rozložení. Oddíl 8 to uvádí. | 1 | Před B5 doplnit ar a ja aspoň u listů (menu, atlas, za světlo, jak hrát) a slupky. |

**Kontrola chování a stavů proti oddílům 1–6:** sedí výsledek (pod 700 px sbalený, 2 tlačítka vedle sebe), mapa bez plného tlačítka, Za světlo s důvodem vypnutí textem, souhlasy až po klepnutí na Jasnou noc, 3 stavy reklamy s toastem a offline bez hlášky, chyba v šabloně Stav s 1 akcí, načítání `.kostra`, pás 64 px, RTL (HUD zrcadlený, scéna ne, list u konce řádku a na 720 v levé polovině). Nesedí jen #5. Odchylky O-mirasky-1, 2, 4–7, 10, 11 nehodnotím jako nálezy, rozhoduje o nich správce DS.

**Co je dobře (nerozbít):** 1) Na všech 420 vykresleních nic nepřetéká a žádný dotyk není pod 44 px, pás drží 64 px. 2) Výsledek a mapa na 320 × 568 nechávají mapu vidět (2 tlačítka vedle sebe, čísla rozbalením). 3) Na 720 px jsou scénické obrazovky správně rozdělené: nápověda v polovině u začátku, list a pás u konce, a v RTL se to otočí.

**Verdikt B3: NEPROŠLA.** [A] zelené až na K1 = O-mirasky-1 (u správce DS), ale nález #1 má závažnost 3 (R12, slupka na střední šířce). Po opravě #1 a s opravou nebo zapsaným důvodem u dvojek #2–#7 může B3 projít bez nového kola celé recenze; stačí přeměřit 720 px.

## Opravy po B3 (designérka, 18. 12.)

| Nález | Oprava |
|---|---|
| #1 R12 (3) slupka na 720 px | Nastavení, Jazyk a Profil jsou na střední šířce ve dvou sloupcích `.mrizka` (mezera mřížky leží na středu okna), hlavička jen v prvním. Nastavení: vlevo zvuky a „Tvoje obloha“ (Rovník 24–352 px), vpravo Jazyk, Soukromí, Titulky. Jazyk: 2 skupiny po 10. Profil (šablona Detail): vlevo profil, přenos a **Přenést na jiný telefon**, vpravo přezdívka a obrázek. |
| #2 R12 HUD stupně 5 | `.hud .zacatek` má na 600–839 px strop `calc(50% - var(--okraj))`, jméno i řádek pod ním `.na-radek` (box končí na 334 px, zbytek elipsou, celé znění na Mapě). |
| #3 R12 toast reklamy | Toast je na 600–839 px v polovině u konce řádku (`left: 75 %`, v RTL 25 %, šířka ≤ polovina), stejně jako list podle D23 (Smaragd 1.7). Platí i ve slupce. Celé řešení toastu pro všechny appky patří správci DS (návrh k D23). |
| #4 P1 vodítko | čárkovaná cesta `--slabe` s alfou 0,7 a tahem 2 px (tah i kousek z dat). |
| #5 H1 stupeň 4 | `hledani.html` má text z oddílu 4 („slabé hvězdy uvidíš jen dalekohledem…“) a začíná vypnutým dalekohledem; klepnutí ho zapne a překreslí kruh. |
| #6 K3 čísla vpravo | „otevřené 2 z 8“ / „otevřené 8 z 8“ u Atlasu, cena „194 světla“. |
| #7 K3 podmínky | jeden vzor u všech zavřených skupin „N světla · 5 z předchozí skupiny“, u nejbližší navíc „· máš 1“ (i v Za světlo). |
| #8, #9, #10, #11, #12, #13, #14, #15 (1) | „7 h 20“; `<bdi>87 %</bdi>`; jedno jméno „Tvá obloha“ (minimapa, menu, nadpis); ikona `hvezda` u řádku v menu; dalekohled jako `.prepinac` se stálým popiskem „Dalekohled“ a `aria-pressed`; „Počkat na jasno“ vypuštěno; „Roje“ je `a.radek` do atlasu (oddíl Roje); u Přezdívky vpravo hodnota. |
| #16 O4 (1) | **neopraveno, důvod:** překlady ar/ja u listů a slupky jsou práce kroku 3 (20 jazyků s kontrolou druhým modelem); doplní se před B5. Rozložení RTL a ja ověřené na stránkách s překladem. |
| Správce DS 1.7 | výsledkové listy nad scénou (výsledek, reklama, offline, Santa, vyvolání, Za světlo) mají `role="region"`, modální zůstávají Menu, Jak hrát a souhlasy; `--mir-*` jsou definované jen na `.scena` a `obloha.js` je čte odtud; text na nebi neleží přes mlhovinu (pod nápovědou a HUD Mlhoviny ztmavení `MO.podText`, popisky mapy se skvrně Plejád vyhnou); Jak hrát = 4 × `.radek` s náhledem scény 88 × 64 (O-11 odmítnuto). |

**Přeměřeno 18. 12.:** všech 35 stránek (32 `smer-c/` + Nastavení, Jazyk, Profil) × cs, ar, ja na 720 × 840 = 105 vykreslení: přetečení 0, dotyk pod 44 px 0, písmo pod 12 px 0, kontrast 0, bez názvu 0, nejvýš 1 hlavní tlačítko, JS chyby 0, **text ani ovládání přes střed okna 0** (jediný výpis byl text oříznutý elipsou v HUD stupně 5, jeho box končí na 334 px). Regrese: 35 stránek na 320 × 568 a 390 × 844 a 9 na 1280 × 800 zelené. `kontrola.py`: dál jen K1 6× (O-1, teď `ram.css` ř. 8 v bloku `.scena`) a falešný O1 v komentáři.

## Recenze (B3) · konečný verdikt

18. 12. 2026 · recenzent · přeměřeno po opravách (`ee448e2`) v iframe na 720 × 1024: všech 35 stránek × cs, ar, ja = 105 vykreslení. Text (s ohledem na oříznutí elipsou) ani ovládání přes střed okna 0, přetečení 0, dotyk pod 44 px 0, písmo pod 12 px 0, prvky bez názvu 0, nejvýš 1 hlavní tlačítko.

| Nález | Ověřeno |
|---|---|
| #1 (3) slupka | Nastavení: levé karty 12–352 px (Sever/Rovník/Jih 32–332), pravá 368–708; Profil: vlevo profil, přenos a hlavní tlačítko 29–335, vpravo přezdívka 368–708; Jazyk: 2 sloupce 12–352 / 368–708. **Opraveno.** |
| #2 HUD stupně 5 | `.hud .zacatek` 24–336 px, jméno i řádek `.na-radek`. Opraveno. |
| #3 toast | 720 px: toast 384–696 (cs, ja), v ar 24–336, vždy ve stejné polovině jako list. Opraveno; obecné řešení u správce DS (D23). |
| #4 vodítko | alfa 0,7, tah 2 px (`obloha.js` ř. 84, 276), ≈ 4 : 1. Opraveno. Kruh Expozice (ř. 189, 0,5 / 1,2 px) zůstal; je to vodítko oblouku, ne nález B3, doporučuji sjednotit. |
| #5 stupeň 4 | text podle oddílu 4, výchozí `aria-pressed="false"`. Opraveno. |
| #6 čísla vpravo | Mapa „otevřené 2 z 8“, „194 světla“; Mapa 88 „otevřené 8 z 8“. Opraveno. |
| #7 podmínky | Atlas i Za světlo jedním vzorem „N světla · 5 z předchozí skupiny“, u nejbližší „· máš 1“. Opraveno. |
| #16 (1) | neopraveno s důvodem (překlady v kroku 3, před B5). Přijato. |

**Verdikt B3: PROŠLA.** [A] zelené (K1 jen O-mirasky-1 u správce DS), žádný nález 3–4, dvojky opravené, jednička #16 se zapsaným důvodem.

## Úpravy po oddílu 9 (designérka, 18. 12.)

| Bod | Co se změnilo |
|---|---|
| 1 nový cíl | 3 možnosti v oddílu 9, doporučená a) Messierův katalog (bez nové mechaniky); c) je nová mechanika pro Vojtu. `mapa-88.html`: „Nový cíl: druhý atlas, Messierův katalog · 0 z 110. Příště M42 v Orionu.“ |
| 2 souhlas | `prvni-vysledek.html` jen Dobrou noc (bez Jasné noci). Nové `druha.html` (tah 2. návštěvy) → `souhlas-ump.html` → `souhlas-att.html` → `druha-vysledek.html` (výsledek s Jasnou nocí). Oddíl 2.4 a rozcestník přepsané. |
| 3 Santa | beze změny (25 světla 1× za rok). |
| 4 D23 | `generuj.py`: přepínač `D23 = True` (jedna proměnná; `False` = vše v koncové půlce jako před 1.7, ověřeno: blok 704 px pak v HTML není). Na 704–839 px jdou modální listy (Menu, Jak hrát) a Atlas (`.pocatek`) do počáteční půlky (`padding-inline: var(--okraj) calc(50% + var(--mezera-mrizky)/2)`), toasty taky (`left: 25 %`, RTL 75 %). Na koncové straně zůstávají jen `.list-pozadi.nad-scenou` (výsledek, mapa, reklama, Santa) a `.pas`. Pod 704 px beze změny. Platí i pro slupku. |
| 4 Expozice | kruh oblouku alfa 0,7, tah 2 px (`obloha.js`), stejně jako vodítko. |

**Přeměřeno** (iframe, emulace beze změny): 37 stránek × cs, ar, ja na 720 × 840 a cs na 390 × 844 = 148 vykreslení, vše zelené (přetečení, dotyk, písmo, kontrast, názvy, nejvýš 1 hlavní tlačítko, nic přes střed 360). Na 720: Menu, Atlas a Jak hrát list 24–352 (počáteční půlka); výsledek, mapa, reklama list 384–696 (koncová, nad scénou); toast reklamy 61–299. V RTL (ar) jde výsledek do 24–336; Menu, které ještě nemá překlad (#16), s vynuceným `dir="rtl"` na 366–692, tedy počáteční půlka v RTL. `kontrola.py` beze změny (K1 6× O-mirasky-1, O1 1× falešný).

