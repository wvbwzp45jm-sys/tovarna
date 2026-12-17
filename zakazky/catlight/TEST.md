# Test: Catlight: Blues Run Home

## 2026-12-16 · první cizí test (tester, hra viděna poprvé) · verze 12711f1
Úrovně: Z1 ano (vložený prohlížeč, iframe 390×844, 320×568, 844×390, 1280×800) · Z2 ne (simulátory se nezkoušely) · Z3 ne (skutečný telefon musí Vojta)

Jak jsem testovala: vlastní záložka, hra v `?test=1` (čas se posouvá jen `hra.tik`, protože v záložce na pozadí rAF stojí), klepnutí jako pointer události `touch` na canvas a tlačítka, klávesy Tab, Q, Esc a mezerník jako skutečné klávesy. `hra.bodDlazdice` jsem použila jen ke zjištění souřadnic dlaždic. Šipky se držet nedají (klávesa se pustí hned), proto jsou poslané jako událost se zdrženým tikáním. STAV.md a zprávu vývojáře jsem četla až nakonec.

| Hlavní úkol | Velikosti | Kroků | Výsledek |
|---|---|---|---|
| 1. První dojem, Úvod, Jak hrát, Hrát | 390×844 | 3 klepnutí | Úvod jasný (oči, název, věta, 3 tlačítka). Jak hrát: 5 řádků, text odpovídá hře. Po Hrát je první nápověda hned: „Klepni za bednu. Tam tě pes neuvidí.“ Pochopení do 30 s u věty nic nebrání. Skutečný čas čtení člověka neměřím. |
| 2. Úroveň 1 dohrána klepáním (dvě kočky přes vypínač, cesta A) | 390×844 | 13 klepnutí, 29 s herního času se znalostí | Prošlo, 2 z 3 hvězd, uloženo. Chycení: odvážné klepnutí do světla → „Viděl tě.“ → Znovu vrátí úroveň (čas 0, kočky na startu). Klepnutí ze startu rovnou na východ: kočka sama zajde do úkrytu, dojde ke kraji světla a zastaví se s hláškou „Ve světle tě uvidí…“ (dobré). Chyby K3, K4. |
| 3a. Úroveň 2 Skladiště | 390×844 | 6 klepnutí | Prošlo (17 s, 2 hvězdy). Hamlet shodí plechovku, obě kočky musí jít současně (Hamlet sám skončí 0,4 s před návratem psa). Hlášky odpovídají. |
| 3b. Úroveň 3 Rampa | 390×844 | 8 klepnutí | Prošlo až na 6. pokus (31 s, 2 hvězdy). Nápověda neumí říct, jak přesně časovat Cvaknout + Mňau. Chyba K2. |
| 4. Pauza, návrat, Výběr úrovní, hvězdy po obnovení | 390×844 | 5 | Pauza zastaví čas (tik nic nepohnul), Pokračovat i Esc fungují, Znovu úroveň vrátí start. Po novém načtení iframe sedí „1 · Cela 2 ze 3 hvězd“, úroveň 2 odemčená, úroveň 3 „Zamčeno · dohraj Skladiště“. `localStorage` klíč `catlight.v1` sedí. Po testu jsem klíč smazala. |
| 5a. 320×568 | 320×568 | | Žádné rolování, žádné přetečení, texty uvnitř. Pás v úrovni 3 na dva řádky, scéna ×1 (K6). |
| 5b. Na šířku | 844×390 | | Dva sloupce, scéna ×1,5, bez rolování, pás napravo. V pořádku. |
| 5c. Desktop s klávesnicí | 1280×800 | | Tab i Q přepínají (nápověda přejde na verzi pro klávesy: „Dojdi šipkami…“), Esc pauzuje a vrací, mezerník cvakne vypínač (brána se otevřela). Scéna ×3 s pásem vpravo dole. V pořádku. |
| 6. `?ovladani=a` | 390×844 | | Pohyblivý joystick se objeví pod prstem a kočka se hýbe, ale klepnutí ke cíli nefunguje a nápověda dál říká „Klepni…“. Chyba K1. |
| 7. Konzole, dotykové cíle, rolování | všechny | | Konzole bez chyb hry. Jediná hláška „An unknown error occurred when fetching the script“ je známá vlastnost vloženého prohlížeče (nejde zaregistrovat žádný service worker). Dotyk ≥ 44 px všude, žádné rolování. Cíle podle zadání ≥ 64 px nesplněny (K3). |

**Automatické kontroly:** `kontrola.py` jsem nespouštěla (zadání bylo hrát). `prohlizec.js` jsem vložila jako zkrácenou kopii stejné logiky (přetečení, dotyk < 44 px, písmo < 11,5 px, kontrast, hlavní tlačítka, názvy ovládání; bez emoji a nadOhybem) do iframe na Úvodu, Jak hrát, Úrovně, hře 1 a Pauze (390×844, 320×568), na hře 1 (844×390, 1280×800) a hře s `?ovladani=a`. Všude: žádné přetečení, 0 malých cílů pod 44 px, 0 malých písem, 0 kontrastů, 0 ovládání bez názvu. Výjimka: na Jak hrát jsou 2 viditelná `.tlacitko.hlavni` (K7). Rozměry v pásu (390×844): Pauza 78×44, Naoko a Hamlet 83×44 s mezerou 2 px, Akce a Mňau 88×50, Přepnout (A) 88×50. Velikost hry: hra.js 83 kB, hra.css 7 kB, index 2,5 kB, písma 118 kB, vše z vlastního origin (0 cizích požadavků). Service worker a offline v tomhle prohlížeči ověřit nejde.

**Chyby:**
| # | Kroky | Očekávané | Skutečné | Závažnost | Snímek |
|---|---|---|---|---|---|
| K1 | `?ovladani=a`, úroveň 1, klepnout na dlaždici za bednou podle nápovědy | Cíl A je joystick, nápověda by měla říkat „Táhni palcem…“ | Nápověda i Jak hrát říkají „Klepni…“, klepnutí kočku nepohne (v módu A je pointerdown joystick). Joystick je neviditelný, dokud se nedotkneš plátna. | 3 blokuje (jen varianta A, výchozí B nezasažen) | 2026-12-16-u1-ovladani-a-390.jpg, 2026-12-16-u1-joystick-390.jpg |
| K2 | Úroveň 3: Naoko k jističi, Cvaknout a Mňau, jak radí nápověda („Až pes půjde dole doleva…“) | Hamlet přejde tmou do 6 s | Okno je asi 1 s: když jsem cvakla, až pes dojel doleva (o 1,3 s později), Hamlet po 4 dlaždicích zastaví („čeká“, kočka se bojí kužele), tma vyprší, Naoko je u jističe viděna a oba chyceni. 5 neúspěchů (chycení 4×) než se povedlo, a to jen s druhým Cvaknout, o kterém nápověda neříká nic a po prvním cvaknutí píše pořád totéž. Kočky samy čekají na místě (např. (10,12), (10,14)), kam pes dohlédne, a hra nevaruje. | 2 vadí | 2026-12-16-u3-start-390.jpg, 2026-12-16-u3-konec-kapitoly-390.jpg |
| K3 | Změřit pás (390×844 a 320×568) | Akce, Mňau a Přepnout ≥ 64 px, mezery ≥ 8 px (zadání, P2) | Akce, Mňau, Přepnout 88×50, volby Naoko/Hamlet 83×44 (v 320 px 144×44) s mezerou 2 px. Vývojář to ví (STAV: 44 místo 64), ale zadání to chce. | 2 vadí | 2026-12-16-u1-start-390.jpg, 2026-12-16-u3-pauza-320.jpg |
| K4 | Úroveň 1: Hamlet do (1,7), pak klepnout na (1,11), kde stojí Naoko | Hamlet jde vedle Naoko | Klepnutí na dlaždici s druhou kočkou přepne na Naoko, Hamlet zůstane stát a hráč nic nezjistí (nápověda stará: „Přepni dole na Hamleta“). Podobně zastaralé nápovědy: „Přepni na Naoko“ při aktivní Naoko; „Klepni na východ“, když už obě stojí v E; pod překryvem Chycení „Dobře. Přepni dole…“. | 1 kosmetika | 2026-12-16-u1-chyceni-390.jpg |
| K5 | Úroveň 3 start: klepnout na jistič | Kočka jde tmou | Kočka čeká 11–12 s herního času s nápovědou „Kočka počká, až se pes otočí. Klepni znovu…“, aniž je vidět, na co čeká. Zkušený hráč pochopí, nováček si myslí, že se zasekla. | 1 kosmetika | |
| K6 | 320×568, úroveň 3 | Měřítko ×1,5 podle DETAIL | Scéna ×1 (192 px z 320), kočky asi 15 px, po stranách prázdno. Pás má 2 řádky. | 1 kosmetika | 2026-12-16-u3-start-320.jpg |
| K7 | Jak hrát, vložený prohlížeč | Jedno hlavní tlačítko | Pod listem zůstává viditelné DOM i „Hrát“ (2× `.tlacitko.hlavni`). Nezkoušela jsem, zda jde Tabem na skryté. | 1 kosmetika | 2026-12-16-jak-hrat-390.jpg |

**Neověřeno (mimo moje možnosti):** skutečný dotyk a Safari na iPhonu, multitouch, safe-area, PWA na ploše, offline (service worker se tu nezaregistruje), skutečný čas v reálném čase na iPhonu (60 fps), držení šipek, zvuk (neexistuje), `prefers-reduced-motion`.

**Porovnání se STAV.md (přečteno až na konci):** vše hlavní sedí. Rozdíl: STAV tvrdí, že Hamlet v úrovni 3 prochází v okně 11 z 11, mně se to povedlo jen při přesném cvaknutí do cca 1 s (pozdě o 1,3 s = prohra). STAV počítá s tím, že nápověda to říká, ale nápověda neříká přesný okamžik ani to, že po vyprchání tmy se musí cvaknout znovu.

**Tři věci, které by hráče na telefonu nejvíc štvaly:**
1. Úroveň 3: okno pro Cvaknout a Mňau je asi 1 s a nápověda ho neumí říct. Po chycení se to opakuje bez rady.
2. Nápověda občas lže (Přepni na Hamleta, když už ho má; Klepni na východ, když už jsou tam), a klepnutí na kočku se tiše změní na přepnutí.
3. Malé a těsné ovládání dole: Naoko a Hamlet 83×44 s mezerou 2 px, Akce 50 px vysoká a na 320 px malá scéna. Na iPhonu to Vojta pozná hned (11. 12. mu vadilo to samé).

Snímky: `~/kod/tovarna/zakazky/catlight/snimky/2026-12-16-*.jpg`

## Retest 17. 12. · vývojář po opravách K1–K7 · verze 534833c (cache catlight-8)
Úrovně: Z1 ano (vložený prohlížeč, vlastní záložka, iframe 390×844, 320×568, 844×390, `?ovladani=a`) · Z2 ne · Z3 ne (iPhone zkouší Vojta). Pozor: retest dělal vývojář, ne cizí tester.

Jak: `?test=1`, čas jen přes `hra.tik`, klepnutí jako PointerEvent `touch` na plátno a tlačítka (Mňau, Akce, Přepnout jen pointerdown, bez click). Hrát a jedno klepnutí do scény i skutečným klikem myší. Navíc simulace celé úrovně 3 v Node (falešný DOM, stejný hra.js) přes všechna načasování po 0,5 s.

| # | Co | Výsledek |
|---|---|---|
| K2 | Úroveň 3, cvaknutí jističe +0 / +1,5 / +2,5 s po otočení psa dole doleva, jedno cvaknutí, hned Mňau | 3 ze 3 (390×844), 3 ze 3 (320×568). Od zobrazení „Teď!“ také 3 ze 3 na obou. Simulace: jedno cvaknutí projde od −6,5 do +4,0 s (10,5 s z 20,7 s oběhu, dřív ~1 s); s druhým cvaknutím při „Tma končí“ projde 42 ze 42 načasování. |
| K2 | Nápověda po cvaknutí a po chycení | Po cvaknutí: „Tma! Teď Mňau…“, „Tma! Hamlet běží za Naoko.“, „Tma! Hamlet čeká, až pes přejde…“, „Tma končí. Cvakni jistič znovu…“. Chycení v úrovni 3 hned poprvé: „Naoko počká ve východu u jističe… Až půjde pes vpravo dolů, cvakni jistič a hned Mňau. Když tma končí, cvakni znovu.“ |
| K2 | Kočka čeká na místě, kam pes dohlédne | Naoko poslaná na (10,12): 3 s před chycením nápověda „Pozor, sem pes za chvíli dohlédne. Klepni do tmy jinam.“ a v pásu „pozor!“. Klepnutí na jistič z dálky vede Naoko do východu, kde ji pes nevidí. |
| K4 | Nápovědy | „Přepni na …“ jen při druhé kočce, při obou ve východu „Obě kočky jsou venku.“, pod Chycením „Pes tě viděl.“, přepnutí ukáže „Hraješ za Hamleta.“ |
| K1 | `?ovladani=a` | Joystick vidět v klidu vlevo dole (64, 706 na 390×844). Klepnutí do scény pošle kočku (Naoko za bednu), tah z joysticku i tažení jinde kočkou hýbe, Přepnout jen pointerdown přepne. Nápověda „Táhni palcem joystick a dojdi za bednu…“, Jak hrát popisuje joystick. Úrovně 1–3 dohrány. |
| K3 | Pás | Mezera Naoko–Hamlet 8 px, Akce–Mňau 8 px. 390: 80×44 a 88×50 (úroveň 3), 120×44 a 104×50 (úroveň 1). 320: 66×44, 79×50, 64×50 (úroveň 3, jeden řádek). A v úrovni 3: dva řádky, 145×44 / 96×44 (320), 176×44 / 117×44 (390). Nikde výpustka. 64 px čeká na O1. |
| K5 | Čekání kočky | Text: „Kočka čeká, pes by ji teď viděl. Až přejde, půjde sama. Klepni znovu, jestli spěcháš.“ |
| K6 | 320×568 | Úroveň 1 i 3 ×1,5. A v úrovni 1 ×1 (delší nápověda, 3 řádky), A v úrovni 3 ×1 (pás ve dvou řádcích). |
| K7 | Jak hrát | Jedno viditelné `.tlacitko.hlavni`, Úvod pod listem `inert`. |
| — | Úrovně 1–3 | Dohrány na 390×844, 320×568, 844×390 a 390×844 A, vždy 2 hvězdy (víčko jsem nesbírala), uloženo v `catlight.v1`. Konzole bez chyb. |

**Nově objevené a opravené:** ovládání A v úrovni 3 mělo na 390 px volby Naoko a Hamlet jen 32 px široké (tři sloty v jednom řádku). Teď pás na výšku ve dvou řádcích.

**Neověřeno:** skutečný iPhone (Safari, druhý prst na joysticku + tlačítko, zoom dvojklepem, lišta Safari), service worker a offline, `kontrola` prohlížečem (`prohlizec.js`) jsem znovu nespouštěla, rozměry jsem měřila přímo.
