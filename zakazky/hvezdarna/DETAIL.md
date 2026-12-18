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

## 11. Přání z telefonu (18. 12. odpoledne)

Podklad: ROZHODNUTI.md, oddíly „První hraní v telefonu: přání“, „Tempo je moc pomalé, přidat notifikace“ (s upřesněním „čekačka může být, ale ne tak dlouhá“), „Ukázka bez čekání a výběr souhvězdí“ a „Tvoje obloha podle polohy telefonu“. Zdroje ke kartě souhvězdí jsou ve STAV.md, oddíl „Karta souhvězdí: zdroje“. Náčrty jsou v rozcestníku v kartě „C · Přání z telefonu“. Smaragd je teď 2.0 (Sklo); náčrty berou živé tokeny a komponenty.

### 11.1 Přiblížení a otočení oblohy (mapa i nebe)

| Gesto | Co udělá | Kdy |
|---|---|---|
| 1 prst začne do 28 px od hvězdy aktuálního kousku, která je na řadě (na začátku kterákoli hvězda kousku) | **tah** | jen na nebi; rozhoduje první dotyk, ne pohyb |
| 1 prst začne jinde, pohyb > 8 px | posun | nebe i mapa |
| 2 prsty | přiblížení (pinch) a otočení zároveň; otočení se rozjede až po 12°, aby pinch neotáčel náhodou; v ±6° od severu se přichytí | nebe i mapa |
| 1 prst po okraji mapy (prstenec 32 px) | otočení jedním prstem jako u otočné mapy hvězd; náhrada vícebodového gesta (WCAG 2.5.1) | mapa |
| klepnutí na souhvězdí (< 8 px, < 300 ms; cíl je obal čar, nejméně 44 px) | výběr: zvýraznění a list se jménem, „Karta souhvězdí“ a „Spojit …“ (`mapa-pohled.html`) | mapa |
| dvojí klepnutí | střídá výchozí pohled a 2× přiblížení na místo klepnutí (nahrazuje dnešní „dvakrát klepni“ stupně 3) | nebe i mapa |

- **Tah má přednost:** jakmile tah začne, další prsty se ignorují a tah se nezruší. Pinch tah nikdy neukončí. U okraje (pás 48 px) se při tahu nebe samo posouvá, když je přiblížené nebo když je kousek větší než displej.
- **Meze:** nebe od „celé souhvězdí na displeji“ (nejméně 0,5×) do 4×. Mapa od 1× (celá polokoule) do 6× (Malý lev přes půl šířky). Posun nepustí okraj mapy dál než do středu displeje. Otáčení je volné o 360°. Popisky zůstávají vodorovně a při přiblížení přibývají (překrývající se dál vynechá). Velikost hvězd se s přiblížením nemění, roste jen jejich rozestup.
- **Zpět na sever a výchozí pohled:** kulaté tlačítko 64 px se střelkou `sever`, která ukazuje, kde je teď sever (otáčí se s pohledem). Je vidět jen tehdy, když se pohled liší od výchozího. Klepnutí vrátí pohled za 300 ms, při Omezit pohyb skokem. `aria-label` „Zpět na sever a výchozí pohled“.
- **+ a −:** na mapě vždy, ve sloupci 64 px u konce řádku pod HUD (`.pohled`, v náčrtu i se severem). Na nebi jen se spínačem v Nastavení „Tlačítka přiblížení a otočení“, který se sám zapne, když běží VoiceOver, TalkBack nebo Ovládání přepínači (`tah-pohled.html`). Na střední šířce je sloupec u ohybu v půlce s mapou, na široké vedle panelu listu.
- **Klávesnice (web, Android s klávesnicí):** `+` a `−` přiblížení, šipky posun, `[` a `]` otočení o 15°, `0` sever.
- **Omezit pohyb:** bez setrvačnosti posunu a bez animace návratu, kroky přiblížení skokem.
- **Ve stupních:**
  - stupeň 3 (větší nebe): pinch a posun nahrazují nápovědu „dvakrát klepni“, „Kde jsou?“ a šipka u okraje zůstávají;
  - stupeň 4–5 (dalekohled): kruh dalekohledu je v souřadnicích obrazovky (r 64 px) a na přiblížení nezávisí. **Přiblížení neukáže slabší hvězdy**, mez jasnosti se nemění (realisticky: zvětšení obrazovky není dalekohled). Stupeň 4 tak zůstává smysluplný.
  - minimapa v HUD ukazuje výřez jako otočený obdélník.
- **Kdy se to hráč dozví:** na nebi jednou řádkem „**Nové:** dvěma prsty nebe přiblížíš a otočíš. Tah začíná jen na hvězdě.“ (`tah-pohled.html`) při první návštěvě, kde je kousek větší než výchozí pohled, nejpozději ve stupni 3. Na mapě bez nápovědy: tlačítka + a − gesto ukazují sama.
- **Odhad:** vývojář 3–4 dny (rozhodování gesta, meze, otočení mapy i nebe, minimapa, tlačítka a klávesnice, Omezit pohyb, test na iOS, Androidu a webu).

### 11.2 Karta souhvězdí

**Šablona Smaragdu Detail** (`karta.html`, ar, ja; nezačaté souhvězdí v zavřené skupině `karta-nova.html`), obrazovka slupky jako Nastavení, ne list nad scénou. Pořadí:
1. `.hlavicka-pod`: zpět a jméno v jazyce hráče.
2. Odpověď: vykreslení celého souhvězdí z dat hry (hotové kousky limetkou, zbytek čárkovaně; bez licence a stejné jako nebe), stav „Kousek 1 ze 3“, kdy je dnes vidět („Dnes vidět 17:40–3:10, nejvýš ve 22:50 nad jihem“; časy přes `Intl`) a `.pruh` kousků.
3. Hlavní akce **„Spojit Orion“** (vybere souhvězdí, viz 11.3), vedle jemně „Ukázat na obloze“ (mapa přiblížená na souhvězdí). U zavřené skupiny nebo souhvězdí pod obzorem je jen „Ukázat na obloze“ a proč („Skupina Drobná na tvé obloze se otevře za 800 světla“, „Nad obzorem od března“).
4. Podrobnosti v oddílech: Jak ho najít · Co v něm uvidíš (fotky jen k objektům, 0–2 na kartu, s popiskem a kreditem; jasné hvězdy jako řádky) · Příběh (historie a mýtus) · Na jiných oblohách (2–4 kultury, každá jako řádek: kultura a jedna věta).
5. Sbalené `details` „Zdroje a licence“.

- **Na střední šířce** jsou dva sloupce `.mrizka`: vlevo odpověď a akce, vpravo podrobnosti. Hlavička je jen nad levým sloupcem.
- **Prázdné oddíly se neukazují** (pravidlo karty Smaragdu). Malý lev nemá fotku ani kultury, má jen „Novodobé souhvězdí, zavedl ho Hevelius 1687. Starší příběh nemá.“
- **Otevření:**
  - z atlasu: skupina → seznam souhvězdí (`atlas-skupina.html`) → karta;
  - z mapy: klepnutí na souhvězdí → list → „Karta souhvězdí“ (`mapa-pohled.html`);
  - z výsledku: řádek „Karta souhvězdí“ v rozbalení (`vysledek.html`).
- **20 jazyků a RTL:**
  - text v obrázcích žádný; fotky ani vykreslení souhvězdí se v RTL nezrcadlí (nebe je nebe), šipka zpět ano;
  - délky textů počítají s +40 % (de, fi), nadpisy smí na 2 řádky;
  - jména v originále (参, Sah) mají `lang`;
  - kredity fotek se nepřekládají, „Foto:“ ano;
  - čísla a časy jdou přes `Intl`;
  - ověřeno v náčrtu: ar (RTL) a ja. Délky karty jsou v oddílu Úpravy (11.6).
- **Odemykání (k rozhodnutí):**
  - **a) Vše vidět hned** *(doporučuji)*. Karta je encyklopedie a vodítko k hledání: hráč, který neví, co spojit dál, potřebuje vědět, co kde je. Přání „proč si nemůžu otevřít další znamení“ ukazuje, že zámky dnes vadí. Odměnou je osobní vrstva: tvoje kousky ve tvé barvě, datum dokončení a po Expozici tvůj snímek.
  - **b) Postupně:** kousek 1 odemkne Příběh, kousek 2 fotky, celé souhvězdí kultury. Je to silnější motivace, ale zamčený obsah u 88 karet pocit zámků posílí a karta pak nepomůže s výběrem.
- **Odhad:** ~15 dní podle vývojáře (STAV.md), z toho UI karty ve hře 2,5 dne a obsah, fotky a překlady ~12,5. Messier později ~+8 dní. Design karty je hotový v náčrtu.

### 11.3 Jak si hráč vybere další souhvězdí

**Kombinace: hlavně mapa, k tomu atlas a karta.** Hra drží jedno **vybrané souhvězdí**, do kterého jdou další kousky. Dnes vybírá hra sama a nevidí to nikdo.
- **Mapa:** souhvězdí, která můžeš začít (otevřená skupina, dnes v noci nad obzorem), svítí oranžově (sodík, jako dnešní tier). Klepnutí na souhvězdí ukáže list se jménem, stavem a hlavním tlačítkem „**Spojit Orion**“. Když je kousek připravený, začne tah hned, jinak se tlačítko změní na „Vybráno · další kousek za 38 min“.
- **Atlas → karta:** „Spojit …“ je hlavní akce karty.
- **Bez volby:** když hráč nic nevybere, hra dál navrhne sama (nejvýš nad obzorem z otevřené skupiny). Na mapě a ve výsledku je to vidět řádkem „Další: Býk · změnit“. Rozpracované souhvězdí se přepnutím neztratí.
- **První návštěva bez návodu** (`vyber.html`):
  - první tah dokončí celého Berana (nový rytmus, 11.4);
  - po Dobrou noc a žádosti o upozornění (11.5) ukáže mapa „Beran je celý · 1 z 88“ a větu „Co spojíš dál? Oranžová souhvězdí jsou dnes nad tebou, klepni na jedno na mapě nebo vyber tady.“;
  - pod tím jsou 3 návrhy jako řádky se jménem, počtem hvězd a směrem (snadné, střední, Orion jako velké lákadlo) a věta „První kousek je připravený hned.“;
  - volba tak hned vede ke hraní a hráč vidí, že vybírá on.
- **Realisticky:** vybrat jde jen souhvězdí, které je dnes v noci nad obzorem. Ostatní mají v kartě „Nad obzorem od března“.

### 11.4 Rytmus: čekání zůstává, jen kratší

**Rozhodnuto 18. 12. (ROZHODNUTI.md „Rytmus, upozornění a název“): varianta A.** Časy ověří simulace vývojáře.

Dnes: 1 kousek za návštěvu, další návštěva za ~8 h, atlas 9–15 měsíců. Nově je **zásobník kousků**, který se doplňuje časem. Návštěva spotřebuje, co je připravené. Mlhovina a Expozice zásobník nečerpají. Odhad: ~930 hvězd v čarách 88 souhvězdí (z 45 souhvězdí v datech, 476 bodů), kousek 3–7 hvězd, tedy ~185 kousků. Časy atlasu ověří vývojář simulací, s cenami skupin (tierů) přepočítanými tak, aby světlo nebrzdilo víc než čekání.

| | **A · Hodinová obloha** *(doporučuji)* | B · Rychlá noc | C · Klidná noc |
|---|---|---|---|
| Kousků v návštěvě | 2–3 (zásobník 3), 1–2 min | 4–5 (zásobník 5), 2–3 min | 1–2 (zásobník 2), do 1 min |
| Čekání | 1 kousek za 45 min, plno za 2 h 15 (Dalekohled zkracuje až na 30 min) | 1 kousek za 20 min, plno za 1 h 40 | 1 kousek za 90 min, plno za 3 h |
| Při čekání | karta, mapa s gesty a výběrem, atlas; **jedna mechanika (Mlhovina nebo Expozice) za čekání**, která kousky nečerpá a dá světlo (`cekani.html`) | karta, mapa, atlas (čekání je krátké, mechaniky čerpají zásobník jako dnes) | karta, mapa, atlas, mechaniky bez čerpání; navíc **Jasná noc nabije 1 kousek hned** (max 2× denně, místo ×2 světla; mění odměnu reklamy → Vojta) |
| 1. den (3–4 návštěvy) | celý Beran v 1. návštěvě, celkem 3–4 souhvězdí | 5–6 souhvězdí | Beran a 1–2 další |
| Celý atlas (odhad před simulací) | 5–7 týdnů | 2–3 týdny | 2–3 měsíce |
| Riziko | | rychle dohráno, slabší důvod se vracet, upozornění skoro zbytečná | čekání pořád působí dlouze |

**Proč A:**
- čekání trvá kratší dobu než pauza mezi dvěma běžnými otevřeními telefonu;
- návštěva má víc tahů a víc hraní, přitom zůstává pod 2 minutami;
- při čekání je co dělat bez reklamy;
- atlas trvá zhruba měsíc a půl, potom přijde druhý atlas Messier (oddíl 9).

**Pro všechny varianty platí:**
- první návštěva dá celé první souhvězdí (Beran, 6 hvězd, 2 kousky bez čekání);
- konec návštěvy říká konkrétní čas („Další kousek za 38 min“, bez upozornění „ve 21:40“), ne „za 8 h“;
- ukázka v Domově (`?ukazka=1`) přeskočí čekání.

**Náčrty podle A:**
- `prvni.html`: celý Beran, 6 hvězd;
- `prvni-vysledek.html`: „Beran · celý“, Dobrou noc → upozornění;
- `mapa-prvni.html`: „Tvá obloha · 1 z 88“, „Další: Býk. Kousek ve 21:45.“;
- `druha.html` a `druha-vysledek.html`: kousek Býka;
- `mapa.html`: „Další kousek ve 21:45“ místo „asi za 3 hodiny“, i v ar a ja.

### 11.5 Upozornění

- **Kdy se hra zeptá (rozhodnuto 18. 12.):** po první dokončené návštěvě, při Dobrou noc (`prvni-vysledek.html` → `notifikace.html` → `vyber.html`). Žádost o polohu se proto přesunula na první vlastní otevření mapy (11.6), takže žádné dvě žádosti nepřijdou naráz.
- **Naše obrazovka před systémovým dialogem:**
  - nadpis „Mám ti dát vědět, až přibudou hvězdy?“;
  - text „Nejvýš jednou denně a nikdy mezi 22:00 a 7:00. Vypnout to jde v Nastavení.“;
  - tlačítka „Dávej mi vědět“ (hlavní, teprve pak systémový dialog: iOS a Android 13+) a „Teď ne“ (jemné).
  - Na Androidu 12 a starším, kde je povoleno předem, se obrazovka ukáže taky a „Teď ne“ upozornění vypne.
- **Typy** (lokální, bez serveru; plánují se při odchodu z appky na 48 h dopředu a při otevření se přeplánují):
  - **Obloha je připravená:** když je zásobník plný a hráč nepřišel. Pošle se v jeho obvyklou hodinu (medián posledních 7 návštěv), když padne do povoleného okna, jinak nejpozději ve 21:30.
  - **Roj dnes v noci:** v den maxima hlavního roje (kalendář už ve hře), v 19:30, jen když je radiant po setmění nad obzorem.
  - **Tmavá noc** (název rozhodnut 18. 12.): nov ±1 den, nejvýš 1× měsíčně, ve 20:00; počítá se offline, bez počasí.
- **Nejvýš 1 denně** s pořadím roj > tmavá noc > obloha. Nic, když hráč appku ten den po 17:00 už otevřel. Po 3 ignorovaných upozorněních typu Obloha za sebou se tento typ pozastaví do další návštěvy. Ticho 22:00–7:00 v místním čase. Texty bez vykřičníků a bez „chybíš nám“.
- **Nastavení** (`nastaveni.html`): hlavní spínač Upozornění a 3 spínače typů s větou „Nejvýš jednou denně, nikdy mezi 22:00 a 7:00.“ Když systém upozornění zakázal, je hlavní spínač vypnutý a klepnutí otevře systémové nastavení. Na webu se sekce ukáže jen tam, kde to platforma umí (iOS jen nainstalovaná PWA), jinde chybí.
- **Když hráč nepovolí:** hra je stejná, nic se nezamyká. Na konci návštěvy je místo „Dám ti vědět“ přesný čas („Další kousek ve 21:40“). Po „Teď ne“ se naše obrazovka zeptá ještě jednou po 3 dnech, pak už nikdy; v Nastavení to jde zapnout kdykoli. Po zákazu v systémovém dialogu se hra sama neptá znovu.
- **Texty ve 20 jazycích** (AI, neověřené rodilým mluvčím; `{roj}` a `{cas}` doplní hra, čas přes `Intl`):

| Jazyk | Obloha je připravená | Roj dnes v noci | Tmavá noc |
|---|---|---|---|
| cs | Nové hvězdy jsou připravené. Spojíš je jedním tahem? | {roj} dnes v noci. Nejvíc meteorů po {cas}. | Dnes je nov, nejtmavší noc měsíce. Podívej se i ven. |
| en | New stars are ready. Connect them in one stroke? | {roj} tonight. Most meteors after {cas}. | New moon tonight, the darkest night of the month. Take a look outside too. |
| zh-Hans | 新的星星已经准备好了。一笔把它们连起来？ | 今晚{roj}。{cas}之后流星最多。 | 今晚是新月，一个月里最暗的夜晚。也去外面看看吧。 |
| zh-Hant | 新的星星已經準備好了。一筆把它們連起來？ | 今晚{roj}。{cas}之後流星最多。 | 今晚是新月，一個月裡最暗的夜晚。也去外面看看吧。 |
| es | Hay estrellas nuevas listas. ¿Las unes de un solo trazo? | {roj} esta noche. Más meteoros después de las {cas}. | Hoy hay luna nueva, la noche más oscura del mes. Mira también afuera. |
| pt-BR | Novas estrelas estão prontas. Vai ligá-las com um só traço? | {roj} hoje à noite. Mais meteoros depois das {cas}. | Hoje é lua nova, a noite mais escura do mês. Dê uma olhada lá fora também. |
| fr | De nouvelles étoiles sont prêtes. Tu les relies d’un seul trait ? | {roj} cette nuit. Le plus de météores après {cas}. | Nouvelle lune ce soir, la nuit la plus sombre du mois. Jette aussi un œil dehors. |
| de | Neue Sterne sind bereit. Verbindest du sie in einem Zug? | {roj} heute Nacht. Die meisten Meteore nach {cas}. | Heute ist Neumond, die dunkelste Nacht des Monats. Schau auch mal nach draußen. |
| ja | 新しい星が準備できました。ひと筆でつなぎますか？ | 今夜は{roj}。{cas}以降に流れ星が最も多くなります。 | 今夜は新月、月でいちばん暗い夜です。外の空も見てみましょう。 |
| ko | 새 별이 준비됐어요. 한 번에 이어 볼까요? | 오늘 밤 {roj}. {cas} 이후에 유성이 가장 많아요. | 오늘은 신월, 한 달 중 가장 어두운 밤이에요. 밖의 하늘도 봐요. |
| ru | Новые звёзды готовы. Соединишь их одним движением? | {roj} сегодня ночью. Больше всего метеоров после {cas}. | Сегодня новолуние, самая тёмная ночь месяца. Выгляни и на улицу. |
| it | Nuove stelle sono pronte. Le unisci con un solo tratto? | {roj} stanotte. Più meteore dopo le {cas}. | Stanotte c’è luna nuova, la notte più buia del mese. Guarda anche fuori. |
| tr | Yeni yıldızlar hazır. Onları tek çizgide birleştirir misin? | {roj} bu gece. En çok meteor {cas} sonrasında. | Bu gece yeni ay, ayın en karanlık gecesi. Dışarıya da bir bak. |
| ar | النجوم الجديدة جاهزة. هل تصلها بخط واحد؟ | {roj} الليلة. أكثر الشهب بعد {cas}. | الليلة محاق، أظلم ليلة في الشهر. ألقِ نظرة في الخارج أيضًا. |
| hi | नए तारे तैयार हैं। क्या उन्हें एक ही रेखा में जोड़ोगे? | आज रात {roj}। सबसे ज़्यादा उल्काएँ {cas} के बाद। | आज अमावस्या है, महीने की सबसे अँधेरी रात। बाहर भी एक नज़र डालो। |
| id | Bintang baru sudah siap. Hubungkan dalam satu tarikan? | {roj} malam ini. Meteor terbanyak setelah {cas}. | Malam ini bulan baru, malam tergelap bulan ini. Coba lihat ke luar juga. |
| th | ดาวดวงใหม่พร้อมแล้ว ลากเส้นเชื่อมในครั้งเดียวไหม | {roj} คืนนี้ ดาวตกมากที่สุดหลัง {cas} | คืนนี้เป็นคืนเดือนมืด มืดที่สุดของเดือน ลองออกไปดูข้างนอกด้วย |
| vi | Sao mới đã sẵn sàng. Nối chúng bằng một nét nhé? | {roj} đêm nay. Nhiều sao băng nhất sau {cas}. | Đêm nay trăng non, đêm tối nhất trong tháng. Hãy nhìn ra ngoài nữa nhé. |
| pl | Nowe gwiazdy są gotowe. Połączysz je jednym ruchem? | {roj} dziś w nocy. Najwięcej meteorów po {cas}. | Dziś nów, najciemniejsza noc miesiąca. Wyjrzyj też na zewnątrz. |
| nl | Nieuwe sterren staan klaar. Verbind je ze in één streek? | {roj} vannacht. De meeste meteoren na {cas}. | Vannacht is het nieuwe maan, de donkerste nacht van de maand. Kijk ook eens naar buiten. |

- **Odhad:** vývojář 2–3 dny (Capacitor Local Notifications, plánování a ticho, Nastavení, `notifications` v sit-sdk), rytmus a simulace 2 dny.

### 11.6 Poloha telefonu („Tvoje obloha“)

- **Kdy (upraveno 18. 12.):** jednou, při prvním **vlastním** otevření mapy (klepnutí na minimapu v HUD nebo „Tvá obloha“ v menu), ne na mapě, kterou hra ukáže sama po Dobrou noc. Náčrt `poloha.html` → `mapa.html`. Nikdy při startu a nikdy před tahem. Dokud hráč mapu sám neotevře, platí obloha z časového pásma.
- **Naše obrazovka před systémovým dialogem:**
  - nadpis „Ukázat oblohu přesně nad tebou?“;
  - text „Stačí mi přibližná poloha, zaokrouhlím ji na 1°. Zůstane jen v telefonu, nikam ji neposílám.“ a slabě „Bez polohy počítám oblohu podle časového pásma, teď 50° severní šířky. Změníš to v Nastavení.“;
  - tlačítka „Použít polohu“ (hlavní, pak systémový dialog s přibližnou polohou) a „Teď ne“ (jemné).
- **Text pro obchody:** iOS `NSLocationWhenInUseUsageDescription`: „Mirasky ukáže oblohu přesně nad tebou. Stačí přibližná poloha a zůstane jen v telefonu.“ Google Data safety: přibližná poloha, jen v zařízení, nesdílí se. Do 20 jazyků spolu s ostatními texty.
- **Kdo nepovolí:** obloha z časového pásma (jako dnes), hra je jinak stejná. Na mapě se nic nepřipomíná, hra se sama znovu nezeptá.
- **Nastavení** (`nastaveni.html`, karta Tvoje obloha):
  - spínač „Podle polohy telefonu“ s řádkem „Teď přibližně 50° severní šířky. Poloha zůstává jen v telefonu.“;
  - pod ním „Bez polohy ručně“ Sever, Rovník, Jih („Platí, když polohu vypneš nebo nepovolíš.“);
  - když systém polohu zakázal, otevře zapnutí spínače systémové nastavení.
- **Aktualizace:** poloha se zjišťuje při spuštění, nejvýš 1× denně, s nízkou přesností. Obloha se překreslí, když se poloha změní o víc než 1°. Skupiny „tvoje obloha“ se přepočítají jen při změně pásma po 10°, a to s toastem „Jsi pod jinou oblohou: 35° severní šířky. Nad tebou jsou nová souhvězdí.“ Hotové kousky zůstávají.

**Pořadí žádostí:**
- 1. návštěva: tah → výsledek → Dobrou noc → **upozornění** → výběr dalšího souhvězdí;
- 2. návštěva: tah → **UMP → ATT** → výsledek s Jasnou nocí → Dobrou noc → čekání;
- **poloha** přijde, až hráč poprvé sám otevře mapu.

Žádost tak nikdy nepřijde dvakrát po sobě a vždy až po hraní.

### 11.7 Odchylky od Smaragdu (pro správce DS, Smaragd jsem neměnila)

| ID | Odchylka | Proč | Kde | Návrh |
|---|---|---|---|---|
| O-mirasky-12 | `.pohled`: svislý sloupec kulatých tlačítek 64 px na scéně (+, −, sever) u konce řádku | ovládání pohledu nesmí ležet v pásu s herním ovládáním a na mapě je dole list; 64 px podle výjimky 1.5.1 | `mapa-pohled.html`, `tah-pohled.html` | (b) jen Mirasky, nebo rozšířit 1.5.1 („herní ovládání 64 px smí být i ve sloupci u okraje scény“) |
| O-mirasky-13 | ikony `minus` (dvojice k `plus`) a `sever` (střelka, v aplikaci se otáčí s pohledem) | + a − jako slova nefungují ve 20 jazycích a 64 px; sever ukazuje směr, který slovo neukáže | `spolecne/ikony-navrh.svg` | `minus` do sady (c), hodí se i jinde; `sever` (b) jen Mirasky |
| O-mirasky-14 | `figure.foto`: fotka 16 : 10 se zaoblením `-m`, pod ní tučný název, popis `.slabe` a kredit `small` | Smaragd nemá obrázek s popiskem a povinným kreditem (CC BY 4.0 chce kredit u fotky) | `karta.html` | (c) nová komponenta, využije ji i Domov (LEGO, knihy) |
| O-mirasky-15 | vykreslení souhvězdí (canvas) v kartě šablony Detail | je to kus scény jako minimapa (O-7), ne prvek UI; barvy scény `--mir-*` jsou jen v canvasu | `karta.html` | (b) jen Mirasky |

Délka karty se vejde do šablony Detail („celé nejvýš 3 obrazovky“), viz měření v 11.8. Žádnou odchylku tedy nepotřebuje.

### 11.8 Náčrty a měření

- **Nové náčrty:** `mapa-pohled.html`, `tah-pohled.html`, `karta.html` (cs, ar, ja), `karta-nova.html`, `atlas-skupina.html`, `vyber.html`, `poloha.html`, `cekani.html`, `notifikace.html`.
- **Změněné náčrty:**
  - `vysledek.html`: řádek Karta souhvězdí;
  - `atlas.html`: skupina 1 vede na seznam souhvězdí;
  - `prvni-vysledek.html` → poloha → výběr;
  - `druha-vysledek.html` → upozornění → čekání;
  - `nastaveni.html`: poloha, tlačítka pohledu, upozornění;
  - `obloha.js`: otočení mapy a nebe, portrét souhvězdí, zástupce fotky;
  - `ikony-navrh.svg`: `minus` a `sever`.
- **Měření** (iframe, emulace beze změny): 16 stránek × cs, ar, ja na 720 × 840, 16 na 390 × 844 a 9 nových na 320 × 568, celkem 73 vykreslení, vše zelené (přetečení, dotyk, písmo, kontrast, názvy, nejvýš 1 hlavní tlačítko, nic přes střed 360).
- **Na 720:**
  - listy nad scénou (výběr, čekání, mapa) 392–688, modální (poloha, upozornění) a atlas 32–348, sloupec `.pohled` v půlce s mapou;
  - v ar jde výběr na mapě do 32–328.
- **Délka karty Orion:** 2,95 obrazovky na 390 × 844 (ar 2,97, ja 2,97) a 2,05–2,10 na 720. Malý lev 1,54. Šablona Detail povoluje nejvýš 3 obrazovky, takže u jazyků s delšími texty (de, fi) může karta Orion vyjít přes 3. Proto: nejvýš 2 fotky, Příběh do ~60 slov, kultury nejvýš 4 řádky. Ověří se na plných textech od vývojáře.
- **kontrola.py:** beze změny (K1 6× O-mirasky-1, O1 1× falešný).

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

## Kontrola Smaragdu 2.0 Sklo (designérka, 18. 12.)

Hra bere živý `/design-system/` (2.0). V `~/kod/mirasky/hra/hra.css` zůstala pravidla z 1.7, opravila jsem je. Logiku hry jsem neměnila a náčrty (`generuj.py`, STYL_C a STREDNI_TOAST) mají stejná pravidla jako hra.

| Pravidlo | Před | Po |
|---|---|---|
| S5 rohy, S8 odsazení | `.list-pozadi .list` od 600 px s `--zaobleni-xl` a odsazením `--okraj`, přebíjelo sklo DS | modální listy přesně podle DS. List nad scénou (O-5) má na 600–839 rohy 32 a odsazení 8, od 840 boční list DS (28, 12). |
| list nejvýš 400 | ručně od 600 px | jen tam, kde to říká DS (boční list od 840) |
| toast `left: 75 %` a `:dir(rtl)` | fyzické posuny, na 600–703 toast ležel na listu | logicky `inset-inline-start`. 600–839: toast v počáteční půlce, při modálním listu nebo atlasu v počáteční půlce (704–839) v koncové. Od 840 vedle otevřeného bočního listu. |
| S2 sklo na skle | na telefonu toast u spodku přes sklo listu | při otevřeném listu je toast pod HUD (`top` 76 px) |
| atlas od 840 | `max-height: 52dvh` (pořadí pravidel) | boční list na plnou výšku |
| S1, S10 | | HUD, pás, karty a nebe nejsou sklo; naráz nejvýš list a toast |

- **Přeměřeno ve hře** (iframe, emulace beze změny; vrstvy výsledek, mapa, atlas, menu, Za světlo a Jak hrát s viditelným toastem) na 390, 650, 720 a 1024 px, také v RTL (ar). Nic přes střed na 600–839, nic nepřetéká, dotyk ≥ 44, toast nikde na listu.
- **Polohy na 720:** výsledek a mapa 372–712 (v RTL 8–348); atlas 8–348, Menu, Za světlo a Jak hrát 32–348 (v RTL zrcadlově); toast 32–348, při modálním listu nebo atlasu 372–688. Na 1024 jsou listy 12–412 nebo 612–1012 (28 px), toast vedle.
- **Náčrty:** 13 stránek × cs a ar × 390, 720 a 1024 = 78 vykreslení, vše zelené.
- **S9 kontrast skla (`--sklo-huste` 84 %, rozostření 22 px), změřeno z pixelů nebe pod listem:**
  - nad nejjasnějším místem tahu (hvězdy a Mléčná dráha po rozostření 131/130/128) má text 10,2 : 1 a slabý text 5,2 : 1;
  - nad mapou 12,9 a 6,6.
  - Jen teoreticky, nad plně bílou plochou větší než rozostření, by slabý text měl 3,8 : 1. Taková plocha na nebi není (Měsíc se nekreslí). Pokud přibude, navrhuji pro list nad scénou `--sklo-huste` 92 % (≈ 4,9 : 1), to je otázka pro správce DS.
  - Omezit průhlednost, vyšší kontrast a záloha bez `backdrop-filter` řeší DS.
- **Nález pro správce DS (Smaragd jsem neměnila):** na 704–839 px má modální list v `komponenty.css` jen horní rohy `--zaobleni-xl` (24) a leží na spodní hraně bez odsazení. S5 a S8 („list 32 na telefonu“, „list 8 px od okrajů“) tam blok skla nepokrývá. Hra tu jde podle DS.
- **Sestavení:** `python3 -I hra/sestav_web.py` (dist a náhled v Domově). Testy: 55, OK (1 očekávané selhání).

