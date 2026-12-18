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
