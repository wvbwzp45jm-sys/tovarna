# Test: Mirasky (Hvězdárna)

## B5 po kroku 4

**2026-12-18 · hratelná verze po kroku 4 · tester (Z1)**

- **Adresa:** http://127.0.0.1:8765/projekty/tovarna/mirasky-hra/?ukazka=1. Upozornění jsem ověřoval na `?test=1&upoz=1&datum=2026-12-18-21`, protože na webu bez PWA se hra podle 11.5 neptá.
- **Verze:**
  - zdroj `~/kod/mirasky` 74b4697 a k tomu necommitnuté změny vývojáře;
  - náhled `hra.js` se během testu přestavěl z md5 28ef4ff… na 4a0b3f7…, protože vývojář pracuje souběžně. Nálezy platí pro novější build, pokud není napsáno jinak.
- **Úrovně:** Z1 ano. Z2 ne (simulátory se nespouštěly). Z3 ne.
- **Jak:**
  - Hra běžela ve vlastní záložce v iframe 390 × 760, 720 × 760 a 1024 × 760. Výška je 760, protože panel prohlížeče měří 1024 × 768. Emulaci jsem neměnil.
  - Klepání byla skutečná kliknutí. Tahy přes hvězdy a pinch jsem simuloval syntetickými PointerEventy, protože nástroj umí táhnout jen rovně; u pinche jsem v iframe nahradil `setPointerCapture`.
  - Uložení `mirasky` v localStorage jsem před testem zazálohoval a po testu vrátil.
  - Snímky do `snimky/` jsem neukládal, protože commit má obsahovat jen TEST.md.

| Hlavní úkol | Velikosti a jazyky | Výsledek |
|---|---|---|
| Tah, animace podle přesnosti, světlo | 390 cs, 720 ar, 1024 ja | Prošlo. 100 % dalo „Dokonalý tah!“, záři a částice a +100 (5 hvězd). 83 % dalo „Přesně!“ a +111 (7 hvězd). 9 % dalo „Spojeno.“, krátkou animaci a +24. Čísla odpovídají vzorci 3 + 17·p^1,5. Vadou je, že se kousek započítá celý bez ohledu na spojené hvězdy (#1). |
| Rytmus A | 390 cs, 720 ar | Prošlo. Ve 2. návštěvě šly 3 kousky po sobě („Další kousek“ 2×, pak „Dobrou noc“). Mapa ukazuje „Další kousek za 45 min“. „Další návštěva“ v ukázce posune čas a hned začne tah. 1. návštěva byla Kasiopeja (1 kousek), takže „Další kousek“ v 1. návštěvě nešlo vyzkoušet (#16). |
| Výběr na mapě a Spojit | 390 cs, 720 cs | Prošlo. Klepnutí na Andromedu nebo Býka ukáže řádek se stavem a „Spojit …“. S připraveným kouskem začne tah hned, bez něj se ukáže toast „Vybráno · další kousek za 45 min“. Funguje i Spojit z karty a 3 návrhy po 1. návštěvě (jsou v novém buildu). Vady #2–#4, #7. |
| Kapsle +, −, sever a gesta na mapě | 390 cs | Prošlo. + přiblíží a ukáže sever. Pinch s otočením funguje, střelka se otáčí a popisky zůstávají vodorovně. Sever i klávesa `0` vrátí výchozí pohled. Prošly i dvojí klepnutí a klávesy `+`, `←`, `]`. Gesta na nebi a otáčení okrajem jsou podle STAV.md nedodělané, netestoval jsem je. |
| Žádost o polohu | 390 cs | Ze 2/3 cest prošlo. Menu → Tvá obloha ukáže naši obrazovku s texty podle 11.6. „Použít polohu“ při zakázané poloze v prohlížeči ukáže toast „Polohu se nepodařilo zjistit…“ a podruhé se hra neptá. Přes minimapu se ale nezeptá (#9). |
| Žádost o upozornění a Nastavení | 390 cs (`test=1&upoz=1`) | Prošlo. Po první Dobrou noc přijde obrazovka „Mám ti dát vědět…“ s texty podle 11.5. Po „Dávej mi vědět“ je v plánu 1 upozornění typu obloha na 21:00 další den (medián). Nastavení má sekci Upozornění se 3 spínači. V `?ukazka=1` na webu se hra neptá, což odpovídá 11.5. |
| Karty 5 souhvězdí | 390 cs, 720 ar, 1024 ja | Prošlo. Ori, UMa, Cas, Sco a Cru načetly 9 fotek (200, `naturalWidth` 700), všechny mají alt, popisek a kredit „Foto: … · CC BY 4.0“. Výška na 390 je 2,46–2,92 obrazovky (≤ 3). Karta bez obsahu (Andromeda) ukazuje větu „Podrobnosti … ještě píšu“. Na 720 má dva sloupce. Vady #10, #13, #14. |
| Atlas s rozbalením skupin | 390 cs | Prošlo. „Dnes nad tebou“ se rozbalí na 8 souhvězdí (✓ a „4 z 8“) a řádek otevře kartu. Zavřené skupiny ukazují cenu a podmínku. |

**Automatické kontroly:**
- `prohlizec.js` jsem pustil v iframe na 25 vykresleních (cs 390 a 720, ar 390 a 720, ja 1024; každé tah/mapa, mapa, atlas, karta, Nastavení). Všech 25 je zelených: žádné přetečení, malý dotyk, malé písmo, nízký kontrast, emoji ani prvek bez názvu a nejvýš 1 hlavní tlačítko.
- `kontrola.py` jsem nespouštěl. Vývojář v STAV.md hlásí K1 9× ze starých nálezů.
- Konzole hry: 0 chyb. Jediná chyba („setPointerCapture: No active pointer“) vznikla z mé syntetické události, ne ve hře.
- Síť: všech 90 požadavků vrátilo 200 nebo 304.

**Nálezy** (závažnost 0–4 podle pravidla/RECENZE.md):

| # | Záv. | ID | Kroky k reprodukci | Očekávané | Skutečné |
|---|---|---|---|---|---|
| 1 | 3 | U5, DETAIL 1 (ř. 14, 35) | Nová hra v `?ukazka=1`, 30 s nekreslit. Nebo během tahu klepnout na minimapu či Menu → Tvá obloha. Nebo táhnout ledabyle přes 3 ze 7 hvězd. | Tah se uzavře s tím, co je spojené, a zbytek hvězd počká. | Kousek se započte celý. Kasiopeja měla 0/5 spojeno, 0 % a +15 světla a je hotová. Vozka měla 0/4 a +12 a postup je 4 z 8. Andromeda byla hotová po 3/7. V `jadro.dokonci` je `postup += plan.kousek.length` a světlo se počítá ze `spojeno.length` (všech hvězd, ne spojených). Čekáním nebo klepnutím na minimapu se dá projít atlas bez kreslení. |
| 2 | 3 | U3, R3 | Během návštěvy otevřít mapu přes Menu → Tvá obloha nebo minimapu, když jsou kousky připravené („Připravené jsou 2 kousky.“). | Hlavní akce „Hrát“ nebo „Další kousek“. | Na mapě není žádné tlačítko ke hraní. Jediná cesta je najít souhvězdí na mapě a dát Spojit. Věta „klepni na jedno na mapě“ se ukazuje jen do 2. návštěvy. |
| 3 | 2 | K2 | Mapa bez vybraného souhvězdí, například po návratu z tahu přes minimapu. | Řádek „Karta souhvězdí“ je jen u vybraného souhvězdí. | Řádek „Karta souhvězdí ›“ je vidět, ale klepnutí nic neudělá. Závažnost je 2, ne výchozí 3, protože úkol neblokuje. |
| 4 | 2 | U1, K2 | Andromeda → Karta → „Spojit Andromeda“ bez připraveného kousku, pak Další návštěva, dohrát Andromedu a Dobrou noc. | Tlačítko se změní na „Vybráno · další kousek za …“ a hotové souhvězdí nejde vybrat. | Řádek „Andromeda · kousek 1 ze 2 · Spojit Andromeda“ zůstane i po dokončení. Klepnutí nastaví `vybrane = And` (hotové) a ukáže toast „Vybráno…“, ale „Další: Vozka“. |
| 5 | 2 | K3 | Dohrát 1. kousek Andromedy nebo Býka a podívat se na výsledek. | „Andromeda · kousek 1 ze 2“. | „kousek 2 ze 2“ (ar „جزء 2 من 2“): výsledek ukazuje následující kousek. Ve starém buildu totéž ukazoval HUD během 1. kousku, nový build opravil jen HUD. Atlas navíc počítá hvězdy („4 z 8“), jinde se počítají kousky. |
| 6 | 2 | O4, O1 | ja, dohrát kousek Býka a podívat se na větu ve výsledku. | Správná japonská interpunkce. | „Aldebaranは赤みを帯びて輝いています。, 南西の空.“ Věta se skládá přes `replace(/\.$/,"") + ", " + … + "."` a nepočítá s „。“ (ja, zh). Jména hvězd jsou latinkou. |
| 7 | 2 | R4, U1 (11.3) | 390 px, mapa → klepnout na souhvězdí. | Souhvězdí je zvýrazněné a na mapě vidět. | Po rozbalení listu má mapa průměr ~110–150 px a vybrané souhvězdí není poznat. Zvýrazněná je dál „Další“ (Vozka limetkou), ne vybrané. |
| 8 | 2 | U1 | ar 720: dohrát 1. kousek Býka, „Další kousek“, pak reload v ja na 1024 nebo 720. | Hotový kousek je nakreslený přes své hvězdy. | Plná čára má tvar mého tahu a leží ~120 px vedle hvězd. Nejspíš se kreslí stopa prstu v souřadnicích obrazovky, ne oblohy. Jistý si nejsem, proto závažnost nezvyšuji. |
| 9 | 2 | DETAIL 11.6 | Nová hra, po Dobrou noc Další návštěva, během tahu klepnout na minimapu v HUD. | První vlastní otevření mapy (minimapa nebo menu) ukáže žádost o polohu. | Minimapa je jen v HUD tahu a tam tah ukončí bez žádosti (`zkusPolohu` se volá jen mimo tah). Žádost přijde až přes Menu → Tvá obloha. |
| 10 | 2 | DETAIL 11.2 | Výsledek kousku Kasiopeji (má kartu). | V rozbalení výsledku je řádek „Karta souhvězdí“ a karta má `.pruh` kousků. | Řádek ve výsledku chybí a karta pruh kousků nemá, je tam jen „Zatím nespojené · 3 kousky“. |
| 11 | 1 | O4, K3 | Hra v en → Menu → Nastavení → Jazyk → Čeština → Zpět. | Vše česky hned. | „Jazyk English“, „Applies when location is off…“, „Based on your phone's time zone…“ a nápověda „Drag one finger…“ zůstanou anglicky do dalšího otevření. Věta „Platí, když polohu vypneš nebo nepovolíš.“ je pod spínačem polohy, 11.6 ji má u ruční volby. |
| 12 | 1 | R2 | 390, Nastavení nebo Karta. | Mezery 16 px. | Mezi sloupci `.mrizka` je 48 px (16 px margin karty + 16 px gap + 16 px margin). |
| 13 | 1 | ROZHODNUTI (karta: fotky jen k objektům) | Karty Sco, Cru a Ori. | Fotky jen k objektům. | `ats.jpg` (obloha nad Paranalem), oba snímky Jižního kříže a `paranal_orion` ukazují celé souhvězdí. Rozhodne vedoucí. |
| 14 | 1 | O4 | ar: mapa, karta Orion. | Náhradní anglický text izolovaný (`dir=ltr`). | „.Next piece in 13 min“ (tečka na začátku), „Visible tonight 6:10 م–5:10 ص, highest at 11:40 م in the الجنوب.“ Po překladu zmizí. Popisky na mapě ar se nahoře překrývají (ذات الكرسي). |
| 15 | 1 | P5 | Mapa přiblížit, klávesnicí stisknout sever. | Fokus zůstane na kapsli. | Tlačítko se skryje a fokus spadne na `body`. |
| 16 | 1 | K3, DETAIL 11.4 | Nová hra. | Podle náčrtů 1. návštěva Beran (6 hvězd, 2 kousky) a výsledek „Beran · celý“. | 1. návštěva je Kasiopeja (5 hvězd, 1 kousek) a výsledek „Kasiopeja · kousek 1 ze 1“. Se zapnutým upozorněním konec návštěvy dál ukazuje „Další kousek za 45 min“, ne „Dám ti vědět“. |

**Co je dobře** (nerozbít):
- animace a světlo za přesnost se plynule škálují;
- rytmus A s „Další kousek“ v téže návštěvě;
- gesta mapy (pinch s otočením, sever, klávesnice);
- obě žádosti mají vlastní obrazovku s texty podle 11.5 a 11.6;
- karty mají fotky s kredity a vejdou se pod 3 obrazovky;
- všechna [A] jsou zelená ve třech jazycích a na třech šířkách.

**Verdikt B5: NEPROŠLA.** [A] jsou zelená, ale nálezy #1 a #2 mají závažnost 3. #1 obchází jádro hry (souhvězdí se dá dokončit bez kreslení) a odporuje DETAIL 1. Dvojky #3–#10 potřebují opravu nebo zapsaný důvod. Po opravě #1 a #2 stačí krátký retest tahu, mapy a výběru.

### Opravy (vývojář, 18. 12.)

Commit `~/kod/mirasky` faa2556 (před ním 4416c16 gesta na nebi, 049181c návrhy, a1568ce pásmo, 03cc3fc překlady). Testy 57 OK, sestaveno do náhledu. Přeměřeno ve vlastní záložce přes velikosti.html na 390 a 720 px v cs, ar a ja: bez přetečení, kapsle nepřekrývá list.

| # | Stav | Co a jak ověřeno |
|---|---|---|
| 1 | opraveno | `dokonci` (Python i JS) přičte jen spojené hvězdy, světlo jen za ně, zásobník se bez spojené hvězdy nespotřebuje. Test `testy/test_tah_neuplny.py` (0, 3 z n, vše; Python i JS). Ve hře: 3 ze 4 → +3, nečinnost 35 s → +0 a 0 světla, minimapa během tahu → +0. Atlas trvá déle (test 5–10 týdnů), protože nespojené hvězdy počkají. |
| 2 | opraveno | na mapě s připraveným kouskem hlavní tlačítko „Další kousek“ (ne při 3 návrzích po 1. návštěvě, ne když je vidět „Spojit X“) |
| 3 | opraveno | řádek „Karta souhvězdí“ jen s vybraným souhvězdím |
| 4 | opraveno | hotové souhvězdí: řádek ukáže „Už je celé“, Spojit chybí; vybrané bez kousku má vypnuté tlačítko „Vybráno · další kousek za N min“ |
| 5 | opraveno | výsledek ukazuje právě hraný kousek, atlas počítá kousky jako jinde |
| 6 | částečně | ja „、“, zh „，“ a konec věty podle jazyka. Jména hvězd latinkou zůstávají: data mají jména jen z IAU WGSN (latinka), lokalizovaná jména hvězd jsou samostatná práce na datech. |
| 7 | opraveno | na mapě je zvýrazněné vybrané souhvězdí, na šířce < 600 px se list při výběru sbalí |
| 8 | nereprodukováno | hotové kousky kreslí `kresliKousek` z poloh hvězd, stopa prstu se po výsledku maže. Po reloadu v jiné šířce (cs 390 → ja 720) jsem posunutou čáru neviděla. Pokud se objeví znovu, prosím o snímek. |
| 9 | opraveno | žádost o polohu přijde i po minimapě nebo Menu → Tvá obloha během tahu (po ukončení tahu, nad mapou) |
| 10 | opraveno | výsledek má v rozbalení řádek „Karta souhvězdí“, karta má pruh kousků |
| 11 | opraveno (jazyk) | přepnutí jazyka hned přeloží Nastavení, kartu a smaže starou nápovědu; umístění věty pod spínačem polohy nechávám (ruční volba je hned pod ním) |
| 12 | ponecháno | mezery `.mrizka` jsou ze Smaragdu, změna patří do relace Design systém |
| 13 | k rozhodnutí vedoucí | fotky celého souhvězdí (ats, Jižní kříž, paranal_orion) |
| 14 | opraveno překladem | 18 jazyků doplněno (03cc3fc); jména souhvězdí na mapě ar jsou z dat |
| 15 | opraveno | po severu fokus zůstane na „+“ v kapsli |
| 16 | ponecháno | první souhvězdí volí jádro podle tieru 1 (nejkratší tah), Beran v náčrtech byl příklad; „Dám ti vědět“ při zapnutých upozorněních doplním s doručením (sit.notifications) |

### Retest po opravách (tester, 18. 12.)

- **Verze:** mirasky faa2556, náhled `hra.js` md5 d9e0e38….
- **Prostředí:** Z1, vlastní záložka, iframe 390 × 760 a 720 × 760, cs, ar a ja, jedna hra v `?ukazka=1`. Pro 1. návštěvu jsem hru 2× začala znovu (cs, ar).
- **Jak:** klepnutí byla skutečná, tahy a pinch syntetické jako minule. Emulaci jsem neměnila a localStorage jsem vrátila.

| # | Výsledek | Co jsem viděla |
|---|---|---|
| 1 | opraveno | 35 s bez tahu dalo 0 spojeno, +0 světla a postup 0, zásobník zůstal 1. Tah přes 3 z 5 hvězd Kasiopeji dal postup 3 a +28, zbylé 2 hvězdy přišly jako další kousek. Minimapa během tahu dala +0 a zásobník se nezměnil. |
| 2 | opraveno | Mapa otevřená během návštěvy ukazuje „Připravené jsou 2 kousky.“ a hlavní tlačítko „Další kousek“. Nový problém je v #N1. |
| 3 | opraveno | Řádek „Karta souhvězdí“ je jen u vybraného souhvězdí. |
| 4 | opraveno | U hotové Kasiopeji je „Už je celé“ a tlačítko Spojit chybí. Po Spojit bez připraveného kousku se ukáže toast „Vybráno · další kousek za 44 min“ a řádek zmizí. |
| 5 | opraveno | Výsledek ukazuje „Perseus · kousek 1 ze 2“ a pak „2 ze 2“, v ar „جزء 1 من 2“. |
| 6 | opraveno (ja) | Věta je teď „…輝いています、南東の空。“. V ar je pořád latinská čárka („الحمرة, في جهة“) místo „،“, závažnost 1. |
| 7 | opraveno | Na 390 se list při výběru sbalí a mapa má ~210 px. Jméno vybraného souhvězdí je tučně, ale překrývá ho stejné jméno z mapy („Kasiopeja“ 2×), závažnost 1. |
| 8 | nereprodukováno | Hotový 1. kousek Persea vede přes hvězdy, ani v další návštěvě se neposunul. |
| 9 | opraveno | Minimapa během tahu ukončí tah a nad mapou se ukáže žádost o polohu. |
| 10 | opraveno | Výsledek má řádek „Karta souhvězdí“ a karta pruh kousků („0 من 3“). |
| Gesta na nebi | prošlo | Pinch s otočením nebe přiblíží a ukáže sever. Druhý prst přidaný během tahu tah nezruší (2 ze 2 spojeno). Kapsle na nebi je skrytá a objeví se až po spínači „Tlačítka přiblížení a otočení“. V ar je kapsle vlevo a + přiblíží. |
| 3 návrhy | prošlo | Po 1. návštěvě se objeví věta a 3 řádky (cs: Kasiopeja, Perseus, Andromeda; ar: الحمل، الثور، المرأة المسلسلة) s počtem hvězd a směrem. Klepnutí hned spustí tah. |

**Nové nálezy:**

| # | Záv. | ID | Kroky | Skutečné |
|---|---|---|---|---|
| N1 | 2 ([A] červené) | R3, R13 | Mapa s připraveným kouskem, klepnout na otevřené souhvězdí. | Jsou vidět 2 plná zelená tlačítka, „Spojit Andromeda“ a „Další kousek“. Platí na 390 i 720 v cs, ar i ja (4 z 4 měření). Odporuje i popisu opravy #2 („ne, když je vidět Spojit X“). |
| N2 | 1 | U1 | 1. návštěva, 30 s bez tahu. | Výsledek „0 spojeno“ má tlačítko „Dobrou noc“, přestože je 1 kousek připravený. Mapa pak nabízí 3 návrhy. |

**Ostatní:** konzole bez chyb. Na všech měřených obrazovkách nic nepřetéká a žádný dotykový cíl není pod 44 px.

**Konečný verdikt B5: NEPROŠLA**, protože jediné [A] pravidlo (R13, nejvýš 1 hlavní tlačítko) je červené kvůli N1. Všechny trojky jsou opravené a dvojky #3–#10 jsou opravené nebo nereprodukované. Po opravě N1 (při viditelném „Spojit X“ skrýt nebo zjemnit „Další kousek“) bránu pustím bez dalšího kola, pokud vývojář přiloží měření `prohlizec.js` na mapě s výběrem (390 a 720).

### Opravy po retestu (vývojář, 18. 12.)

Commit `~/kod/mirasky` 3ee2ecd, testy 57 OK, sestaveno do náhledu.
- **N1:** „Další kousek“ se schová, když je vidět „Spojit X“ (nebo 3 návrhy). Bez výběru zůstává jako jediné hlavní tlačítko.
- **N2:** výsledek s 0 spojenými hvězdami má hlavní akci „Další kousek“, i v 1. návštěvě. Ověřeno nečinností 35 s na 390 i 720: tlačítko spustí nový tah.
- **Drobnosti:** v ar je ve větě výsledku arabská čárka „، “. Jméno vybraného souhvězdí kreslí jen mapa, popisek po klepnutí se pro vybrané nekreslí. Řádky ve sbaleném listu mapy mají `aria-label`, protože jinak je `prohlizec.js` hlásí jako bez názvu.

Měření `prohlizec.js` na mapě s vybraným souhvězdím (Vozka) a 2 připravenými kousky, ve vlastní záložce v iframe 390 × 844 a 720 × 840:

| Jazyk | Šířka | Spojit X | Další kousek | Hlavních tlačítek | Přetečení | Malý dotyk | Kontrast | Bez názvu | Zelené |
|---|---|---|---|---|---|---|---|---|---|
| cs | 390 | ano | skryté | 1 | ne | 0 | 0 | 0 | ano |
| cs | 720 | ano | skryté | 1 | ne | 0 | 0 | 0 | ano |
| ar | 390 | ano | skryté | 1 | ne | 0 | 0 | 0 | ano |
| ar | 720 | ano | skryté | 1 | ne | 0 | 0 | 0 | ano |
| ja | 390 | ano | skryté | 1 | ne | 0 | 0 | 0 | ano |
| ja | 720 | ano | skryté | 1 | ne | 0 | 0 | 0 | ano |

Mapa bez výběru (cs 390 a 720): „Další kousek“ je vidět, 1 hlavní tlačítko, zelené.

## B5 noc 19. 12.

**2026-12-19 · noční změny po uživatelském testu 2 · tester (Z1)**

- **Adresa:** http://localhost:8765/projekty/tovarna/mirasky-hra/?ukazka=1 (ne 127.0.0.1). Zdroj ~/kod/mirasky, verze podle STAV.md po UT2 (cc33388 až 7d54b70).
- **Úrovně:** Z1 ano, Z2 a Z3 ne. Prohlížeč byl v tmavém režimu (emulaci jsem neměnil), světlý režim se netestoval.
- **Jak:**
  - Vlastní záložka, hra v iframe 390, 720 a 1024 × 760, jazyky cs, ar (RTL), hi. Klíče hry (sit:*, mirasky*) jsem před testem zazálohoval a po testu obnovil (9 z 9).
  - Skutečná myš: neúplný tah (2 tahy z hvězdy na hvězdu), jednoprstový tah po prázdném nebi, Stačí, souhlas (Spravovat možnosti, Odmítnout, Odmítnout vše), přepínače zvuku a hudby, atlas, nákup skupiny, Nastavení, Sdílet, Poslat vývojářům.
  - Syntetické PointerEventy (nástroj umí táhnout jen rovně): obloukový tah Expozice, hlazení prachu Mlhoviny, klepání na meteory, pinch s otočením, jednotlivé tahy přes hvězdy v matici šířek × jazyků.
  - Testovací API (`mirasky.dohraj/nova/krok/kup`) jen na posun ukázkou. Roj jsem skutečným klikem nestihla (meteor žije 0,9 s), chycení 2 z 8 proběhlo syntetickým klepnutím.
  - Sdílet a Poslat vývojářům: v headless iframe není Web Share ani schránka, hra šla na stažení souboru. Stažení jsem zachytila v JS (blob přečten, nic nestaženo), ve Stažených není nic nového.

| Požadavek | Výsledek |
|---|---|
| Neúplný tah: kousek zůstane otevřený, kotva pulzuje, Stačí | Prošlo (cs, en). 2 ze 5 hvězd, nápověda „Pokračuj od Ruchbah.“, kroužek kotvy mění poloměr mezi snímky, Stačí uzavře s 2/5, +12 světla, přesnost „–“. Navazující tah spojil zbytek: 3/3, +50 světla, výsledek „Hotovo“. |
| Jeden prst neposouvá nebe | Prošlo, s výhradou #2. Tah po prázdném nebi nebe nepohnul (začal čáru od prstu). Pinch dvěma prsty přiblížil a otočil (s 1,67, rot 0,59 rad), minimapa i šipka „← 4 další“ drží. |
| Světlo NaN | Prošlo. Dva tahy v jednom kousku, Stačí, výsledky, nákupy a ~30 návštěv ukázkou: světlo vždy číslo (12, 62, 160, 1 929). |
| Souhlas | Prošlo. 1. návštěva: žádný (ani po neúplném, ani po celém kousku). 2. návštěva: po neúplném kousku ne, po otevření Menu během tahu ne, po dokončeném kousku ano, nad listem výsledku. První úroveň Souhlasím / Odmítnout + „Spravovat možnosti“. |
| Dobrou noc je vždy | Prošlo. Vedle „Další kousek“ i samotně. |
| Jeden čas | Prošlo. „Další kousek za 44 min.“ jen jednou, bez „od …“. |
| Vysvětlení světla a ★ | Prošlo. Řádek na prvním výsledku s hvězdičkami a v „Jak hrát“ odstavec o hvězdičkách a světle. |
| Sdílení PNG | Prošlo. 1080 × 1350 PNG, „Moje obloha 1/88“ + souhvězdí, bez jména, polohy a data. Toast „Obrázek se stáhl.“ |
| Barvy hvězd | Prošlo. Karty: Capella žlutavá, Betelgeuze oranžová, Rigel modrobílý, Antares červený, Vega bílá. Větu „Schedar svítí oranžově“ jsem viděla ve výsledku. |
| Výška nad obzorem | Prošlo. „je teď nad obzorem“ (Kasiopeja), „pod obzorem, vyjde kolem 14:00“ (Beran), `veta_tier_1` zmizelo. |
| Otevřít za N v atlasu | Prošlo s výhradou #5. |
| Šířka po 5° | Prošlo s výhradou #4. Výběr 27 hodnot, 70° s. až 60° j., přepíše polohu a přeskupí skupiny. |
| Zpětná vazba a statistiky | Prošlo. Spínač statistik, počet záznamů, Poslat vývojářům: Web Share → schránka (odmítnuta) → soubor `mirasky-zpetna-vazba.txt`. Smazat statistiky je přítomno (nemazala jsem). |
| Zvuk a hudba | Prošlo. Web: Zvuky zapnuté, Hudba vypnutá. Přepínače jsou nezávislé (zvuky false při hudbě true a naopak), hudba přepne náladu na „zaklad“ po zapnutí. Kvalitu zvuku nikdo neposoudil. |
| Minimapa a šipka N dalších | Prošlo. Výřez v minimapě je otočený podle pinche, šipka „→ 1 další“ a „← 4 další“ (cs), „→ 1 more“ (en). |
| Mlhovina, roj, Expozice do 16 návštěv | **Neprošlo u Mlhoviny, #1.** Roj v 6. návštěvě, Expozice v 10. (+ vyvolání, „Napoj nové hvězdy“), Mlhovina až ve 20. Každou mechaniku jsem zahrála: roj 2 z 8 chyceno, Expozice oblouk 135° kvalita 0,70 +85 světla, Mlhovina 4/4 mladé hvězdy, +80. |
| Poloha při 1. otevření mapy | Prošlo. Po první návštěvě a Dobrou noc se mapa otevřela bez dialogu a bez volání Geolocation i Permissions API (zachyceno hookem). |

**Automatické kontroly (`prohlizec.js`):**
- 9 kombinací jazyk × šířka (cs, ar, hi × 390, 720, 1024), na každé: úvodní tah, otevřený kousek se Stačí, výsledek, Tvá obloha, Nastavení (i po rolování dolů), Profil, Jak se ti hraje, Jak hrát. Všech ~80 měření je zelených (bez přetečení, malých dotyků, malého písma, kontrastu, emoji a prvků bez názvu, nejvýš 1 hlavní tlačítko).
- Výjimka: výsledek ve 2. návštěvě se souhlasem má `hlavniTlacitka` = 2 (#3). Platí na všech 5 měřených kombinacích (ar 390/720, hi 390/720, cs 1024).
- `kontrola.py` jsem nespouštěla (kód je v jiném repu, vývojář hlásí K1 9× ze staré základny).
- Konzole hry: 0 chyb. Zbylé dvě chyby v konzoli jsou z mé záložky (404 na neexistující velikosti.html a výjimka v mém pomocném skriptu po výměně iframu).

**Nálezy** (závažnost 1–4 podle pravidla/RECENZE.md):

| # | Záv. | ID | Kroky k reprodukci | Očekávané | Skutečné |
|---|---|---|---|---|---|
| 1 | 3 | DETAIL ukázky (do 16 návštěv, UT2 A3), U1 | `?ukazka=1`, nová hra dnes (19. 12.), hrát návštěvu za návštěvou přes „Další kousek“ / „Dobrou noc“ / „Další návštěva“, nákupy hned jak jdou. | Mlhovina, roj a Expozice do 16 návštěv. | Roj 6., Expozice 10., **Mlhovina 20. návštěva** (herní 27. 12. 6:30). Mlhovina se odemkla ve dne 3, ale `rytmus` ji drží, dokud je `kolemUplnku` (±3 dny kolem úplňku 24. 12.), takže do dalšího týdne se hráč k Mlhovině v ukázce nedostane. Vojta a Anička ukázku budou hrát právě teď. STAV uvádí 5. návštěvu (start 18. 12. 19:00 mimo okno úplňku). |
| 2 | 2 | B6, U3 | Nová hra, 390 × 760, cs nebo en. První tah: začít přímo na první hvězdě Kasiopeje (x = 19 px) a táhnout na druhou. | Tah se přichytí k první hvězdě (B6: do 88 px). | Začátek do 24 px od okraje se bere jako posun od okraje (`u_okraje` se vyhodnotí před přichycením), nebe se posune o vektor prstu a nic se nespojí (`tah` 0). Druhý pokus (hvězda už není u kraje) funguje. Je to první gesto hry. |
| 3 | 2 | R3, R13 [A] | Hra v 2. návštěvě, dohrát celý kousek, `prohlizec.js` na výsledku. | Nejvýš 1 viditelné `.tlacitko.hlavni`. | Pod modálem souhlasu zůstává „Dobrou noc“ / „Další kousek“ jako `.hlavni` a v modálu „Souhlasím“ také. `hlavniTlacitka` = 2 na 5 z 5 kombinací. Uživatel vidí jen jedno (spodní je zastíněné), takže závažnost 2. Oprava: spodnímu listu při souhlasu dát `inert` a třídu skrýt, nebo odlišit modál. |
| 4 | 2 | K3, U1 | Menu → Nastavení → Zeměpisná šířka → „35° jižní šířky“. | Popisek odpovídá volbě (35°). | Pod výběrem je „Podle časového pásma telefonu: 30° jižní šířky. Polohu nepotřebuju.“ a toast „Jsi pod jinou oblohou: 30° jižní šířky“. Hodnota je zaokrouhlená na pásmo 10° (`meta.prvniPasmo` −30) a text lže o zdroji (je to ruční volba). |
| 5 | 2 | U9, K2 (C13) | Nová hra, 1. návštěva dohrát, atlas po skupinách, u „Zvěrokruh“ klepnout na „Otevřít za 50 světla“ při 62 světla. | Tlačítko ukáže, co chybí, nebo je neaktivní. | Tlačítko vypadá aktivní. Toast říká „Ještě ne: nejdřív dokonči souhvězdí z předchozí skupiny.“, ale podmínka v atlasu je „dokonči 3 souhvězdí (hotovo: 1)“, tedy 2 další. Text toastu (`nelze_koupit_podminka`) nezná počet. U ostatních skupin je věta „Otevřeš ji za 100 světla, až dokončíš 5…“, u první jiná („Otevře se, až…“). |
| 6 | 1 | U8 | Expozice (10. návštěva), dokončit oblouk 135°, obrazovka „Fotka z noci“. | Na fotce je vidět oblouk. | Střed kružnic leží na spodním okraji obrázku, vidět je jen spodní půlka stop v tmavém rámu 216 × 84 px. Nejistá: nevím, jestli je to záměr kompozice. |
| 7 | 1 | K3 | Dohrát jen část Kasiopeje (Stačí), pak „Další kousek“. | „Kousek 2 ze 2“. | Záhlaví druhého kousku je „kousek 1 ze 1“. |
| 8 | 1 | O4 | Nastavení → Poslat vývojářům v en nebo cs. | Soubor v jazyce hry. | Soubor `mirasky-zpetna-vazba.txt` obsahuje „(bez zpětné vazby)“ a „analytika: 9 událostí“ česky i v en. Určeno vývojářům, proto jen 1. |
| 9 | 1 | K3 | Menu → Jak hrát (cs). | Texty u ikon stejně zarovnané. | Text u 1. ikony je vlevo dole, u ostatních vpravo. Ikony jsou 60 × 44 px a texty sedí dole. |
| 10 | 1 | K3 | Výsledek „Fotka z noci“ po Expozici. | Jednotná jednotka. | Dlaždice „0.7 / arc“ (kvalita) vedle „8 h“ a popisku „arc 135°“. Úhel a kvalita se jmenují stejně. |

**Co je dobře** (nerozbít):
- otevřený kousek: kotva, nápověda „Pokračuj od X“, Stačí a navazování po zvednutí prstu;
- souhlas až na výsledku ve 2. návštěvě, první úroveň s Odmítnout, a PNG ke sdílení bez osobních údajů;
- rodinné [A] kontroly zelené v cs, ar (RTL) i hi na 390, 720 i 1024.

**Nezkoušela jsem:** světlý režim, 320 a 360 px, Android a iOS (Z2), skutečný dotyk, žádost o upozornění po Dobrou noc, Profil a avatary (jen [A]), hudbu poslechem, okno 3 dny před úplňkem u jiných startovních dat.

**Verdikt B5: NEPROŠLA.** Všechny 3–4 z prvního kola jsou pryč (neúplný tah, NaN, souhlas, Dobrou noc, jeden čas, sdílení a poloha fungují), ale #1 (Mlhovina ve 20. návštěvě místo do 16, na dnešní datum) má závažnost 3 a [A] R13 je červené v modálu souhlasu (#3). Po opravě #1 (ukázka musí Mlhovinu spustit i kolem úplňku, nebo `?ukazka=1` úplněk ignoruje) a #3 stačí retest ukázky do Mlhoviny a jednoho měření `prohlizec.js` na souhlasu; dvojky #2, #4, #5 potřebují opravu nebo zapsaný důvod.

### Opravy (19. 12., vývojář, mirasky c69c72e)

| # | Oprava | Ověření |
|---|---|---|
| 1 | Ukázka nastaví `stav.ukazka`, rytmus pak Mlhovinu úplňkem nedrží (jadro.py i jadro.js, test `test_ukazka_uplnek` s parity v node). Mimo ukázku se nic nemění. | Simulace ukázky (dohrát, Další kousek, nákupy, další návštěva), první návštěva mechaniky: start 19. 12. 19:00 roj 4, Mlhovina 5, Expozice 8, vyvolání 11. Start 24. 12. 19:00 roj 3, Mlhovina 5, Expozice 8, vyvolání 11. Navíc 21. 12. 8:00 Mlhovina 6, Expozice 9. 10. 3. a 15. 6. 2027 Mlhovina 5, Expozice 8 (roj tehdy není). Vše do 16 návštěv. |
| 2 | Při stisku se nejdřív hledá hvězda (přichycení), posun od okraje jen když žádná není blízko. | Hvězda na x = 4,6 px (po posunu nebe od okraje): tah od ní začal (10 bodů), nebe se nepohnulo. |
| 3 (R13) | Pod souhlasem je `#vysledek` inert a „Další kousek / Dobrou noc“ ztratí třídu `hlavni`. Po odpovědi se obojí vrátí. „Odmítnout“ zůstává na 1. úrovni jako `tlacitko` (bez zelené), stejná velikost jako „Souhlasím“: 246 × 44 px, 15 px. | prohlizec.js na modálu souhlasu (2. návštěva po celém kousku), viz tabulka níže. Po Odmítnout: souhlas skrytý, inert false, tl-noc zase `tlacitko hlavni`. |
| 4 | Ruční šířka se ukládá (`meta.sirkaRucne`). Nastavení píše „Ručně zvolená šířka: 35° jižní šířky.“ (nový klíč `obloha_rucne`), toast „Jsi pod jinou oblohou: 35° jižní…“. Volba polokoule nebo polohy telefonu ruční šířku zruší. | −35° v Nastavení: věta, toast i výběr ukazují 35° J, po znovuotevření (s ukládáním) taky, `stav.misto.sirka` = −35. |
| 5 | V atlasu je „Otevřít za N světla“ neaktivní (disabled, průhlednost 0,45), když nákup nejde, a pod ním je důvod: „Ještě to nejde: dokonči ještě 2 souhvězdí z předchozí skupiny.“ (`nelze_koupit_podminka` s {n}, ICU plurál, 19 jazyků). Stejný důvod má toast ve vylepšeních. Všechny zavřené skupiny mají stejnou větu „Otevřeš za … světla, až dokončíš … souhvězdí z předchozí skupiny.“ | Nová hra, 1 hotové, 500 světla: tlačítko disabled, pod ním „dokonči ještě 2“. |
| 6 | Fotka z noci: pól uprostřed obrázku, oblouky jsou vidět celé. | Snímek po Expozici v ukázce (390). |
| 7 | Rozehraný kousek (Stačí) se počítá jako další kousek. | Beran 2 z 6 + Stačí, pak Další kousek: záhlaví „kousek 2 ze 2“. |
| 8 | Neopraveno, důvod: text exportu je technická příloha pro vývojáře z jádra sit-sdk (stejná pro všechny hry), hráč ho čte jen jako přílohu. Lokalizace by znamenala texty v jádru SDK. Necháno na rozhodnutí vedoucí. | — |
| 9 | Řádky Jak hrát s náhledem: text hned za náhledem a svisle uprostřed (`.radek:has(> .nahled-sceny)` v hra.css, design systém beze změny). | cs 390: všechny 4 texty začínají na x = 124 px a jejich střed je na středu náhledu. |
| 10 | Dlaždice ukazuje oblouk ve stupních stejně jako věta pod snímkem („198° / oblouk“), už ne kvalitu 0,7. | Snímek v ukázce: věta „oblouk 198°“, dlaždice „198° oblouk“. |

Měření prohlizec.js, modál souhlasu (2. návštěva, celý kousek, pod ním výsledek):

| Jazyk | Šířka | Hlavních | Přetečení | Malý dotyk | Malé písmo | Kontrast | Bez názvu | Zelené |
|---|---|---|---|---|---|---|---|---|
| cs | 390 | 1 (sh-ano) | ne | 0 | 0 | 0 | 0 | ano |
| cs | 720 | 1 (sh-ano) | ne | 0 | 0 | 0 | 0 | ano |
| ar | 390 | 1 (sh-ano) | ne | 0 | 0 | 0 | 0 | ano |
| ar | 720 | 1 (sh-ano) | ne | 0 | 0 | 0 | 0 | ano |
| hi | 390 | 1 (sh-ano) | ne | 0 | 0 | 0 | 0 | ano |
| hi | 720 | 1 (sh-ano) | ne | 0 | 0 | 0 | 0 | ano |

Testy 65 OK, kontrola hra K1 9× (beze změny), build prošel.

## Onboarding kroky 1–5 (19. 12.)

**Prohlížeč:** prohlizec.js na 390 a 320 px, 100 a 200 % v cs, ar a hi, 12 kombinací na každý krok. Všechny obrazovky jsou zelené a mají nejvýš 1 hlavní tlačítko. Prošly tyto obrazovky:
- tah s nápovědou a dotek mimo hvězdu;
- výsledek, karta, menu, nastavení, jak hrát;
- výměna, atlas s hledáním;
- žádost o upozornění (1.9), souhlas (2.2), Obloha počká s přepínačem (3.3).

**Ručně v prohlížeči:**
- 1. kousek: nápověda zmizí po spojení 2 hvězd a posun oblohy je zamčený;
- návštěva po 1 h se nepočítá, po 5 h ano;
- trychtýř T1–T8 se zapíše po jednom a vypnutí statistik ho smaže.

**Testy:** 70 OK. Nové jsou test_hledani_napoveda (příklad hledání ve 20 jazycích) a test_trychtyr. Kontrola hry K1 9× (beze změny), tajemství exit 0.

**Neověřeno:** Android emulátor (skript android-emulator.sh pouští Vojta), telefon Android a iOS.

## 19. 12.: redesign listů, kroky 1–5 (před UT kolem 5)

Skutečný tah myší (left_click_drag) v náhledu dist, 320 × 568, cs:
- výsledek sbalený → tah nahoru → plný; plný → tah dolů → sbalený; sbalený → tah dolů → skrytý (kapsle 72 px); kapsle → tah nahoru → sbalený. Vše prošlo.
- domov „Co spojíš teď?“: tah za nadpis dolů → skrytý, skutečné klepnutí na kapsli → zpět střední.
- klepnutí vedle: skutečné klepnutí na zatemnění nad menu menu zavřelo.
- systémové Zpět na webu: history.back() v iframu (popstate) zavřelo menu a rozbalený výsledek sbalilo. Na domově bez listu Zpět stránku opustí (záměr K12).
- prohlizec.js zelený po každém kroku: cs, ar, hi × 390/320 × 100/200 %.
Neověřeno: Android emulátor (adb ze sandboxu nejde), iOS gesto zpět.

## 19. 12.: opravy z UT5 (skutečné klepnutí a tah, computer left_click / left_click_drag, 390 × 700/844)
1. Menu otevřené skutečným klepnutím nad „Co spojíš teď?“: viditelný jen list menu. Klepnutí vedle ho zavřelo a výběr se vrátil.
2. Křížek menu: skutečné klepnutí menu zavřelo. Příčina: tah listu chytal ukazatel už při stisku, teď až po pohybu > 8 px.
3. Zpět prohlížeče v režimu portal/unknown (?sit-mod=portal, jako mia.localhost): history.back zavřelo menu i kartu. Dřív byl Zpět prohlížeče na neznámé doméně vypnutý.
4. Restart, pak en, Nastavení → Jih (klepnutí) → Zpět (klepnutí): první tah je Hydrus, ne Kasiopeja/Beran.
5. Po jižním tahu jsou Souhvězdí (klepnutí): Hydrus ✓ v otevřené skupině „Above you today 1 of 8“, nadpis 1 of 88. Karta „1 of 1, Fully connected“.
6. Výsledek: klepnutí na hlavičku → plný, další klepnutí → sbalený. Při 200 % na 390 × 760 jsou tlačítka přišpendlená dole (616–736 px).
7. Spojit: X má neprůhledný pruh a řádek Dalekohled pod ním nekouká (snímek).
8. Nápověda jmenuje hvězdu, je-li pojmenovaná (Andromeda: jen Alpheratz, jinak dál „zářící“). Kousek s hvězdami blíž než 20 px se zvětší. Netestováno skutečným tahem.
9. Při 200 %: karta ze Souhvězdí (klepnutí) začíná nahoře (scrollTop 0). „Spojit další souhvězdí“ je 41–349 px bez přetečení. V Nastavení nic nepřesahuje 390 px. Podnadpis tahu se nezalamuje.
10. „zásobník“ je pryč.
Doplněk: toast zmizel po tahu přes nebe, Dobrou noc (klepnutí) ukáže domov se skrytým listem a větou. Tvá obloha je z menu pryč. prohlizec.js zelený (cs/ar/hi × 390/320 × 100/200 %).

## 19. 12.: Andromeda (skutečný tah, left_click_drag, cs 390 × 700, datum 15. 10. 21:00)
- Nejmenší vzdálenost hvězd kousku po zvětšení je 20 px (Jaroslav měl 10–17 px).
- Tahy 0→1, 2→3, z vidličky 2→4, 4→5, 5→6 skutečnou myší: Andromeda spojená celá, výsledek „Kousek je spojený“.
- Po 1. tahu i při návratu k vidličce: „Pokračuj od hvězdy v zeleném kroužku.“ Kroužek (poloměr ≤ 45 % vzdálenosti k sousedce) a zelená šipka jsou jen nad hvězdou vidličky (snímek). Pojmenovaná hvězda se jmenuje („Pokračuj od Alpheratz…“).

## 19. 12.: redesign listů, kroky 8–10
- Krok 8, skutečné klepnutí: menu „Kam dál?“ má 4 volby. Nastavení → Jak se ti hraje? otevře list a křížek ho zavře (dřív list ležel pod Nastavením, protože .scena má position: fixed). Nastavení → Profil → Zpět vede zpět do Nastavení.
- Krok 9, skutečné klepnutí: domov cs → Nastavení → Jazyk → English → Zpět, Zpět, klepnutí vedle menu. Jazyk zůstal otevřený a domov je v angličtině („Connect: Camelopardalis“). HUD „3 pieces ready“.
- Krok 10: testy/test_listy.py (5 testů), celkem 87 OK. prohlizec.js zelený v cs, ar a ja × 390/720 × 100/200 % na stavech tah, výsledek, plný, domov, menu, Souhvězdí, karta, Za světlo a Nastavení.
- Neověřeno: Android emulátor (adb ze sandboxu nejde), iOS gesto zpět. Meteor zhasíná dál, Jak hrát to teď říká.

## 19. 12. Záběr celého souhvězdí a listy podle návrhů (a6fb4ce)
- Záběr: Hya, Eri, UMa, And, Dra, Her, Cen, Ori × 390x844/360x640 × 100/200 % × sever/jih: všechny hvězdy ve viditelném obdélníku (HUD+24 až nápověda/list−24), nápověda nahoru neuhýbá. testy/test_zaber.py (syntetické sady × rotace × 4 obdélníky) OK.
- Listy: snímky návrh/hra v snimky/navrh-hra-1912/ (1-vyber, 2-vysledek, 3-atlas, 4-karta). Výsledek bez šipky summary, list jde stáhnout dolů (skryty), 1. návštěva: Dobrou noc → „Co spojíš teď?“ se 3 náhledy a „Spojit: Žirafa“.
- Native: sestav_native + cap copy, kontrola_native OK (240 souborů), testy 89 OK.

## 19. 12. Navigace V1 „Rohy a jedno menu“ (853f6da)
- Překryvy (kapsle HUD, kapsle mapy, list, minimapa) a záběr: cs 390x844/360x640 × 100/200 % × domov/výsledek/tah ok; ar 390/360@200, cs 320x568 @100/200, ja 390@200, nl 360@200 ok. Hya, Eri, UMa, Dra, Cen na 390@100 a 360x640@200: celé v záběru.
- Avatar → Profil (celá obrazovka), klepnutí na světlo → toast, řádek Profil z Nastavení pryč. Kapsle mapy se pod 200 px oblohy schová.
- Snímky návrh/hra: snimky/navigace-v1-1912/. Testy 89 OK, kontrola_native OK (241 souborů).
- Podtitul „Chart Your Sky Before Sleep“: v repu žádná metadata obchodu nejsou; doplněn do manifest.webmanifest a meta description.

## 20. 12. Prémiové oblohy v1 (17b0d31)
- Prohlížeč (ulozit=1): IAU (Beran hotový, 98 světla) → atrapa koupě vzor-test → přepnutí: postup 0, světlo 98 zůstalo; Velký vůz zmapován (212 světla), karta s textem oblohy, atlas „1 z 3“-ne 88; zpět na IAU: Beran hotový, světlo 212, postup vzor-test uložený. Aratos (vzorek obsahu, necommitnutý) se načetl, zmapoval, karta s textem, bez chyb v konzoli.
- test_oblohy: geometrie všech 88 IAU přes model = data.json; kontrola formátu (NC/ND, ID produktu, HR mimo tabulku, HIP bez polohy, skupiny, 9 skupin); oba tvary zdroje; přepínání a společná ekonomika v node; žádné StoreKit/Billing v hra, android, ios.
- Parita: nabidka bere počet skupin ze stavu (JS i Python), test_parita OK. 95 testů OK, kontrola_native OK (244 souborů).
- Známé mezery: u jiné oblohy kvíz a mlhoviny dál odkazují na souhvězdí IAU (jména se dohledají), Dalekohled (slabé hvězdy sx) jen u IAU, Moje noc (událost) zatím jen formát a kontrola, výpočet data a místa ne.

- 20. 12. 9:55: podle PB14 jsem zkusila vypnout simulátory (`xcrun simctl shutdown all`), ze sandboxu to nejde, protože není spojení s CoreSimulatorService. Vojta je musí vypnout sám.

## 20. 12. Mechaniky v náhledu a audit D (b91d81b, 7dec339)
- Mlhovina i Expozice z vývojářského menu dohrané v prohlížeči (ukazatelem), stav hráče beze změny, potom běžný kousek. Webové release sestavení: karta skrytá, klik na tlačítka nic nespustí.
- Odchylka a přesnost (vlnitá čára): 3 → 0,96, 10 → 0,84, 18 → 0,70, 26 → 0,59, tedy ★★★ až ★.
- Zen na 375×700 v iframe: výsledek bez hvězdiček a čísel, rekord na kartě skrytý, světlo a rekord se uložily. 113 testů OK, kontrola_native OK (248 souborů).
- Neověřeno: telefon, MIRASKY_RELEASE=1 v nativním sestavení, zamčená karta v Zenu a řádek Atlasu v prohlížeči, překlady rodilým mluvčím.

## 20. 12. Mlhovina v záběru a denní souhvězdí (2405a60, 6fde401)
- Mlhovina 320×568, 375×700, 390×844 v iframe: 6 jazyků z menu a běžná Mlhovina s minimapou, plocha i skryté hvězdy celé mezi HUD a nápovědou. Stírání ukazatelem našlo všechny hvězdy ve všech třech velikostech.
- Denní souhvězdí v prohlížeči: 1. návštěva bez řádku, série 1 → 2 → po vynechaných dnech 3, postup, světlo, rekordy a karty beze změny. Výsledek 375×700 cs, 320×568 de a Zen.
- Posun hodin, pásmo, letní čas, poškozené a staré uložení: test_denni (node). Celá sada OK, kontrola_native OK (249 souborů).
- Neověřeno: telefon, skutečná změna pásma v zařízení, jiná obloha než IAU, RTL vzhled řádku, překlady rodilým mluvčím.

## 20. 12. Audit B (e43eeac)
- První spuštění bez uložených dat: řádek jazyka ar 375×700, de a en 320×568, záběr souhvězdí stejný jako bez něj. Výběr arabštiny během 1. kousku: stejný tah, nápověda přeložená, řádek pryč. Začátek tahu řádek skryje.
- Karta Orion a Jižní kříž arabsky (Tokio) a německy (Berlín), bez přesahu, v úložišti nic.
- test_misto: jazyk se skutečným i18n ze sit-sdk, výpočet pro 50° proti faktům z_cr všech 88 karet, Ósaka, Sydney, rovník. 125 testů ve 3 skupinách souběžně.
- Neověřeno: telefon, systémový jazyk v nativní appce, překlady rodilým mluvčím.

## Audit C bez série (20. 12. 2026)
- 135 testů ve 3 skupinách OK; kontrola_native shoda 253 souborů. Nové: test_hledani, test_album, test_noc (fáze Měsíce proti mesic.py do 0,1°, zatmění proti NASA).
- Prohlížeč, test=1: 390 a 320 px česky a arabsky, písmo 200 %, prázdné, částečné i plné album, návraty, Zen, 1. návštěva. Neověřeno: telefon, rodilí mluvčí.

## Skutečná tma (20. 12. 2026)
- test_tma: Praha 12 a 7, Sydney 12, Tromsø 6 a 12, Svalbard 12, Antarktida 12, rovník, půlnoc, letní čas, rychlost. Prohlížeč s test=1: Praha 7, Tromsø 6, Svalbard 12.

## Rychlejší start (20. 12. 2026)
- 148 testů ve 4 skupinách OK; nový test_start hlídá preload všech souborů ze start() a rozpočet startu (11 souborů, 702 kB, hra.js nejvýš 280 kB).
- Prohlížeč: uložená hra se po obnovení načte, náhled na 8765 s test=1 naběhne bez chyby.
