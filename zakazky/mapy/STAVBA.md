# Mapemo: stavba (24. 12. 2026)
Repo `~/kod/mapy`, appka v `app/`. Holá verze v `hra/` zůstává jako vzor chování (kreslení, výsledek, procvičení, opakování), neměnit. `jadro/` a `data/tvary.json` se nemění bez vedoucí. ES moduly bez knihoven a bundleru, jeden canvas pro papír. Smaragd: `~/minie/projekty/design-system/` (README, tokeny.css, komponenty.css, sestav.py); větev studio, tmavý režim, papír má vlastní barvy.

## Kroky
| | Co | Soubory (vlastník jediný) |
|---|---|---|
| A | Obrazovky a běh hry | `app/index.html`, `app/app.css`, `app/app.js`, `app/kresleni.js`, `app/atlas.js`, `app/prvni.js`, `app/vysledek.js`, `app/nastaveni.js`, `app/mesta.js`, `app/texty/{cs,en}.json`, `testy/app_test.mjs` |
| B | Obsah | `data/obsah.json`, `data/mesta.json`, `skripty/over_obsah.*`, `testy/obsah_test.mjs` |
| C | iPhone, Android, sestavení | `package.json`, `capacitor.config.json`, `ios/`, `android/`, `skripty/sestav_app.py`, `skripty/kontrola_native.py`, `sprava/`, `testy/native_test.*` |
| D | Ikona a vzhled | `navrhy/` (jen návrhy, žádný kód appky) |
| E | Zvuk, haptika, uložení, Developer | `app/zvuk.js`, `app/haptika.js`, `app/ulozeni.js`, `app/vyvojar.js`, `app/prepinace.js`, `testy/sluzby_test.mjs` |
| F | Spojení, umělí hráči, opravy, TestFlight | vedoucí |

## Rozhraní
- **`data/obsah.json`** `{ "<id tvaru>": { "jmeno": {cs,en}, "druh": "stat|reka|ostrov", "oblast": "stred|evropa|svet", "poradi": číslo od lehkých, "zeme": ["CZ", …], "blizko": ["<id>", …], "veta": {cs,en}, "kusy": [ { "jmeno": {cs,en}, "pomucka": {cs,en} }, … ] } }`. Kusů přesně tolik a ve stejném pořadí jako `useky` v tvary.json. Pomůcka = jedna věta do 90 znaků, která popisuje viditelný tvar kusu. `zeme` = regiony telefonu, pro které je tenhle tvar první.
- **`data/mesta.json`** `{ "<id tvaru>": [ { "jmeno": {cs,en}, "bod": [x, y] }, … ] }` v jednotkách papíru 340 × 480, zatím jen Česko.
- **`app/zvuk.js`** `vytvorZvuk({ registruj }) → { hraj(druh), odemkni(), nastav({ efekty, hudba, hlEfekty, hlHudba }) }`; druhy: `tah`, `krouzek`, `hotovo`, `hvezda`, `kus`, `konec`, `tuk`.
- **`app/haptika.js`** `vytvorHaptiku({ volej, zapnuto }) → { jemne(), uspech(), vyber() }`.
- **`app/ulozeni.js`** `vytvorUlozeni({ capacitor, okno }) → { nacti(), uloz(stav), hned(), smaz() }`; v appce @capacitor/preferences, v prohlížeči localStorage; verze stavu a převod; poškozený stav nikdy neshodí hru a nepřepíše zálohu.
- **Stav hry** `{ verze, odemceno (Developer: všechny tvary), uceni: <stav jadro/opakovani.js>, kresby: { "<id>": { "<i kusu>": [[x,y],…], den } }, nejlepsi: { "<id>": { "<stupeň>": procenta } }, nastaveni: { efekty, hudba, vibrace, jazyk }, prvni: { hotovo, krok }, statistika }`. Celé i s kresbami do 1 MB: kresby zjednodušit.
- **`app/prepinace.js`** `NAKUPY=false, REKLAMA=false, MESTA=true, VYVOJAR=true` (v obchodním sestavení false), jediné místo.
- **`app/vyvojar.js`** `otevri({ stav, uloz, restart, posunDen })`: začít jako nový uživatel (se zálohou a obnovením), posunout den, odemknout vše. Anglicky jako v Miraskách.
- **`skripty/sestav_app.py [výstup]`** složí `dist/app/` (web i native stejné soubory) a s `--jeden` jeden HTML soubor.
- Id prvků ve stránce mají předponu `m-`: sprite ikon Smaragdu má vlastní id (`hotovo`, `dnes`, `hra` …) a kolidoval by.

## Pravidla hry
- Papír se během tahu nepohne. Hotová kresba zůstává vidět. Po kousku pokračuje další na tomtéž papíru. Animace do 600 ms, výsledek smí být přeskočený klepnutím.
- Stupně jádra: 1 obkreslit, 2 a 3 s body, 4 slepá, 5 zpaměti. Kdo jen obkreslil, dostane před slepou ukázku.
- V atlasu nejsou tvary na jedné politické mapě: každý je samostatný list podle oblastí. Kus k zopakování vybledne na nejméně 35 % sytosti.
- Hranice z HRANICE-2026-12-24.md: žádná politická mapa v pozadí, sporná moře bez názvu, Čína ne, poloha se nechce, 13+.
- Commity jen vlastních souborů: `git add <soubory>` a `git commit -m … -- <soubory>`. Nic nepushovat, žádný xcodebuild, gradle ani simulátor.

## Po prvním TestFlightu: atlas světa (24. 12. 2026)
Surová Natural Earth leží v `~/kod/ne-data` (mimo repo). Krok **G Evropa, země** běží souběžně a dnešních 37 tvarů nemění: výstup jen `data/evropa/{tvary,obsah}.json`, `data/hranice.py`, `testy/hranice_test.py`, `data/kontrola/evropa.png`.
- **Hranice:** Krym patří Ukrajině, Tchaj-wan je samostatný stát, test hlídá obojí i sousedy. Ostatní sporné oblasti ve hře nejsou, dokud nerozhodne Vojta.
- Krok **H Světadíly a vrstvy** po TestFlightu: obsah `svetadil` + `vrstva` (země, řeky, města; později hory, jezera, ostrovy, kraje), `app/zamky.js` jediné místo pro zámek podle světadílu a vrstvy, výchozí vše odemčené. Uložený postup podle id tvaru se nesmí ztratit. Bez cen a nákupů.
- **Doplnění (Minie 24. 12.):** Ukrajina celá v mezinárodně uznaných hranicích, test hlídá i Doněckou, Luhanskou, Záporožskou a Chersonskou oblast. Spojené království i jako stát se Severním Irskem: dvě části, `casti` v datech, v kroku H je musí umět jádro (kreslení dvou obrysů, hodnocení, atlas). Ostrov Británie zůstává. Trpasličí státy až mezi města.
- **Krok G hotový (`ef9ac85`):** 20 zemí, 12 připravených (Francie, Belgie, Nizozemsko, Lucembursko, Dánsko = Jutsko, Norsko, Lotyšsko, Litva, Ukrajina, Řecko, Irsko, Spojené království), 8 s `ceka: true` čeká na Výzkum a Vojtu. Krok H musí `ceka` respektovat, rozdělit kódy FR, NL, GR, GB a přidat do `testy/vse.sh` `hranice_test.py` a `evropa_test.mjs`.
- **Evropa kompletní (`d92466e`):** 25 zemí, nic nečeká, testy ve `vse.sh`. Rusko má varianty v `navrhy/rusko/` (`7d873b9`), doporučená A (celé, bez Kaliningradu), čeká na výběr.
- **Krok H se staví v `~/kod/mapy-evropa`, větev `evropa`.** `~/kod/mapy` main zůstává na 37 tvarech pro první TestFlight; spojit až po jeho nahrání.
- **Kandidát pro první TestFlight:** `~/kod/mapy` e17c2ec, testy a pět umělých hráčů, otisky ve sprava/ sedí. Neposláno, čeká na Vojtovu appku u Applu.
- **Krok H hotový v `~/kod/mapy-evropa` větev evropa (`e8eb825`):** 63 tvarů, světadíly a vrstvy, Spojené království ze dvou částí, Rusko, `app/zamky.js` vše otevřené. Testy 8 z 8. Běží hráčka a kontrola zeměpisu. Do main spojit až po nahrání prvního TestFlightu.
- **První TestFlight nahraný:** `e17c2ec`, build 20261224.1322, Xcode i podpis prošly. **Pravidlo:** rutina ve 3:45 nahraje každý nový commit v `~/kod/mapy` main, proto tam jen hotové a otestované věci; rozdělané v `~/kod/mapy-evropa`. Změna projektu Xcode, nativních souborů nebo balíčků = nový kód od Vojty, Minii říct předem.
- **Společné funkce, část 1 hotová** v `~/kod/mapy-platforma` větev platforma (`13a3504`): písmo, omezený pohyb, verze a hash v Nastavení, zprávy, statistiky, licence, chyby, zkušební obchod a reklama, ostrý balík bez Developeru. vse.sh 8 z 8. Sloučení s Evropou: konflikt jen v textech (nechat oba bloky).
- **Část 2 (nativní, jedna verze = jeden kód od Vojty)** se staví tamtéž, do main až po dohodě s Minií.
- **Evropa:** bez Hotovo `0fe9d2e`, opravuje se hladká spojená kresba, pak hráči ev3 (cs) a ev4 (en-US).
- **Příští verze = Evropa + bez Hotovo + společné funkce část 1**, spojeno v `~/kod/mapy-evropa` větev evropa (`6126fb5`), projekt Xcode beze změny. Hráči: Dorothy (en-US, třes) 8/10, Vojtěch (rychlý) 7/10. Opravuje se 15 bodů, hlavní: řeky a Kuba se vyhodnotí v půlce, tlačítka mimo obrazovku při větším písmu, ťuknutí nezastaví odpočet. Pak krátká kontrola, main, hash Minii.
- **Nativní část připravená** (`~/kod/mapy-platforma` větev nativni, `95dee83`), vypnutá. Při sloučení: `npm install` v `~/kod/mapy`, nové otisky (`sprava/testflight-otisky.navrh.txt`) = kód od Vojty, konflikt `visibilitychange` v app.js. Před zapnutím nákupů poslouchat obchod od startu.
- **Main = `c7f23c0`, kandidát pro druhý TestFlight** (Evropa 63 tvarů, bez Hotovo, společné funkce část 1). Testy v čisté kopii 8 z 8, 107 + 14, nativní i hranice OK, otisky beze změny. Devět případů konce kreslení a první návštěva ověřené v prohlížeči. Tyhle opravy už hráči znovu nehráli. Vzhled (`~/kod/mapy-vzhled`) sloučit s `c7f23c0`.
- **Vzhled Vytištěný atlas hotový v `~/kod/mapy-vzhled` větev vzhled (`3b5f9c3`)**, sloučený s c7f23c0, vse.sh 8 z 8. Atlas s mapou, kreslení se sousedy (rozplynutí), výsledek, detail, konec dne. Čeká: hráči (sousedé ano/ne), Design, první návštěva, doladění obrysů na oddálené mapě. **Nativně chce** světlou úvodní obrazovku a `backgroundColor` (jinak při startu problikne tma): dát do jedné verze s nativní částí.
- **Design vzhled ve hře schválil** s úpravami: tloušťky podle měřítka, tišší sousedé, + − do řádku s počtem, u 3★ „Sedí“ místo „Skoro“ (NAVRH.md „Mapa v atlasu: konečné hodnoty“). Odloženo: výběr světadílu, lupa v nadpisu, vybledlé dlaždice. Světlá úvodní obrazovka nejpozději před obchodem. c7f23c0 ověřený i se Smaragdem 2.5.
- **Města postavená** (`~/kod/mapy-mesta`, větev mesta, `626184e`, nad 3b5f9c3): 584 měst, vse.sh 8 z 8. Portugalsko 13 (Azory a Madeira bez náhrady), jinak 15, Kypr 6, čtyři malé země 10. Prohlédnuto: Dánsko a Česko, vyhodnocení bez tlačítka. Zbývá hráč, kontrola zeměpisu, sloučení s novým vzhledem (konflikty app.js, texty, vzhled.js, app_test).
- **Karty:** konečné zadání od Designu (Smaragd 2.6, minie 9bca123), obrazovka se staví v `~/kod/mapy-karty` nad větví vzhled. Souhlas se stažením fotek řeší Výzkum s Minií, karty na něj nečekají.
- **Karty postavené** (`~/kod/mapy-karty`, 55d60a3, nad vzhledem 704f163), vypnuté přepínačem KARTY, dokud nebudou texty Evropy; do té doby zůstává dnešní detail. Zbývá volba stupně u kreslení, spojení s městy (bod města otevírá kartu). Velikost simulovaná: 9,4 MB (2 jazyky), 21 MB (20 jazyků, zdroje v každém jazyce zvlášť).
- **Vzhled** 704f163: vse.sh 8 z 8 v čisté kopii, hráč Pavel 8/10; ještě opravný commit (co se počítá jako nakreslené, ťuknutí v atlase, Začni tady), pak do main.
- **Města opravená** (`~/kod/mapy-mesta`, `36315c4`): 48 zemí, 691 měst (Výzkum ce62081), 8 bodů od hráčky Doroty, vse.sh 8 z 8. Rusko a Spojené království prohlédnuté, jména patří ke svým bodům. Čeká na opravný commit vzhledu, pak spojit (konflikty app.js, kresleni.js, texty, vzhled.js, app_test, vse.sh), znovu testy a hráč.
- **Nový vzhled a první návštěva v main: `f807ad8`** (24. 12.), vse.sh 8 z 8 v čisté kopii (node 14+122, native 14, hranice 20), starý postup z e17c2ec se načte celý, nativní soubory beze změny. Další: spojit s městy.
- **Karty dokončené** (`~/kod/mapy-karty`, `d478ca7`, sloučené s f807ad8), vse.sh 8 z 8, KARTY vypnuté. Volba stupně při kreslení, body Designu, skutečné fotky ve zkušebních kartách. **Při spojení s městy:** `sber()` v app/karty-data.js čte trefy podle pořadí, města je ukládají podle jména, jinak se karty měst neodemknou; bod na mapě měst má volat `A.otevriKartu`.
- **Fotky karet, při spojení karet s městy:** Prahu převzít z Výzkumu fc73e37. Česko a Vltava dostanou nové fotky: texty a fotky převzít jen SPOLU, nikdy nový popisek a autora ke starému snímku; když nové soubory ještě nejsou, staré smazat a oddíl se schová.
- **f807ad8 v TestFlightu jako build 20261224.1613** (24. 12.), Vojta zkouší, jestli se tvar vyhodnotí včas. Města: hráčka Jarmila 8/10, opravuje se ťuknutí na číslo, pak hash Minii.
- **Karty spojené s městy** (`~/kod/mapy-karty`, `9c158c7`, základ mesta 189eca8), vse.sh 8 z 8, KARTY vypnuté, konečné fotky vzorů s otiskem. Zbývá: odemčené karty v souhrnu kola, převzít poslední commit měst.
- Výzkum: vzory karet s foto.otisk v bb2606d, převzít při dalším kole karet (spolu s posledním commitem měst). Soubory karet měst podle českého jména v mesta.json.
- **Města v main: `af29c45`** (24. 12.), 48 zemí, 691 měst, vse.sh 8 z 8 v čisté kopii (node 14+139, native 14, hranice 20), nativní soubory beze změny. Hash předán Minii.
- **Karty kompletní** (`~/kod/mapy-karty`, `ee58492`, nad af29c45), vse.sh 8 z 8, KARTY vypnuté, mimo main. Do main až s texty Evropy, předtím hráč s kartami zapnutými. Volba stupně při kreslení přijde s nimi.
- **Nativní verze** (`~/kod/mapy-platforma`, nativni `1977f21`, nad af29c45, bez reklamy; s reklamou tag `nativni-s-reklamou`): vse.sh prošlo i vlastním spuštěním. Nákupy, upozornění, hodnocení vypnuté, světlá úvodní obrazovka. Swift ani Gradle nepřeložený. Čeká na Vojtovu výjimku a jeden kód.

## Karty: skutečná sada (24. 12. 2026 večer)
- Větev `karty` v ~/kod/mapy-karty, `bf2866c`: 303 karet a 99 fotek z ~/kod/vyzkum 5843991. KARTY=false, mimo main. Obchodní verze s vypnutými kartami je nenese (1,5 MB), vývojářská má 7,9 MB.
- Před zapnutím: rozhodnout o doložení (tvrzení jen z Wikipedie, vyzkum BEZ-DRUHEHO-ZDROJE.md), Vojtovo OK k podobě karty, přečtení textů, umělý hráč, celý průchod na finální sadě, sloučení s aktuálním main.

## Karty zapnuté (25. 12. 2026, Vojta: „Zapni“, předala Minie)
- main 5c037b9: 303 karet, 99 fotek, texty vyzkum d452404 (nálezy v KARTY-KONTROLA-TEXTU.md opravené u Výzkumu, nic se nevypustilo). Bez nativních změn. Umělá hráčka 7/10 na sestavení před úpravou seznamu měst.
- Další verze: zmínka po aktualizaci, že karty přibyly; jedno místo se všemi kartami; vysvětlení u měst bez karty na konci kola; slabší zdroje (Čojbalsan, Priština, Albánie bunkry, Ventas rumba, Dunaj, Arsenalna, Sicílie).

## Další verze (25. 12. 2026, zadání DALSI-2512.md)
- **Karty podruhé v main `ea81527`:** přehled všech karet, jednorázová zmínka po aktualizaci, věta u měst bez karty. Celá sada testů prošla na a8bf0b2, po něm jen řazení podle abecedy a testy karet. Bez nativních změn.
- Přenos a sdílení (`53fec38`) a příprava jazyků (`4e0f134`) spojené v `~/kod/mapy-spojeni`, větev spojeni (`4003b13`). Mimo main, čeká na testy a prohlídku.
- Onboarding (část 3) hotový ve větvi dalsi `bb557cf`: vse.sh čistý, Rusko mezi státy (41, chybělo omylem), snímky `~/minie/data/hlaseni/mapemo-onboarding/`. Teď část 4 tablet tamtéž. Slučování se spojeni má konflikty v app.js, atlas.js, navsteva.js, textech a vse.sh. **Start 1136 z 1150 kB, po sloučení hlídat.** Vzít i `ea81527`.
- **Od Vydavatelství přes Minii (25. 12.), do příští verze:** 1) zelený pruh na výsledku pletou s třetí čarou, hotovo ve větvi spojeni (ec8b562), Design vybral bez pruhu. 2) Americká angličtina: hra hotová ve větvi spojeni, karty sjednotí Výzkum nad várkou bc13022, převzít najednou. **Hash příští verze v main poslat Minii i Vydavatelství** (`local_be8e61cc-2732-4015-9ae3-fd063dc5af57`).
- Překlady do 18 jazyků běží v `~/kod/mapy-preklady` (větev preklady), zadání PREKLAD-ZADANI.md. Uložené: ru, ar, hi, ja, ko, zh-Hans, zh-Hant, th; de, fr, nl, es, it, pt-BR (po korektuře, haikový překlad měl chyby i ve směrech). Všech 18 hotových. Teď se doplňuje 20 nových a změněných textů onboardingu.
- **Spojená verze `e2bcc72` (větev spojeni, 25. 12.):** onboarding, sdílení, příprava jazyků, výsledek bez pruhu, přenos za vypnutým přepínačem. Start 1145 z 1150 kB. Chybí tablet, celé testy, umělí hráči. Překladům chybí 17 nových textů onboardingu.
- Karty z Výzkumu d5a474a převzaté ve větvi spojeni. Další várky brát přes `skripty/karty_prevzit.py`, převádí angličtinu na americkou.
- **Pozor:** `testy/zlate.mjs` je generátor, přepíše `hodnoceni_zlate.json`. Nikdy `node --test testy/*.mjs`, jen `bash testy/vse.sh` nebo `testy/*_test.mjs`.
