# Mapemo: jazyky všech zemí, kde vyjde (30. 12. 2026)

**Zadání (Vojta 30. 12.):** „Chci všechny jazyky co jdou a všechny jazyky států ve kterých budeme appku mít dostupnout. Švédské popisky pro švédskou verzi Mapema“

## Závěr
- Vyjde ve **162 zemích** (App Store 160, jen Google Play Bangladéš a Etiopie). Úředních jazyků mají **107**. Zapnutých máme 14 a pokrývají aspoň jeden úřední jazyk ve 115 zemích, chybí ve **47**.
- Navrhuju přidat **51 jazyků v 5 dávkách**. Pak zůstanou bez úředního jazyka 4 země: Bhútán, Maledivy, Tádžikistán a Turkmenistán. 42 jazyků nenavrhuju, důvody jsou níže.
- **Rodilý mluvčí nečte nic.** Od 3. dávky je to skutečné riziko: v malých jazycích chyby sami nepoznáme.
- Brzdí to tři věci: velikost appky (už u 1. dávky), kód schvalovače pro iPhone (každá dávka) a písmo pro rumunštinu, řečtinu a azbuku.

## Dávky
Podle soupisu Vydavatelství z 31. 12. (`~/kod/studio/produkty/mapy/JAZYKY-OBCHODU.md`, 8c7bcea) ukáže App Store v našich zemích z dalších dávek jen katalánštinu, ruštinu a zjednodušenou čínštinu, Google Play 31 z 35 jazyků.

Lidé = miliony uživatelů internetu v našich zemích, strop trhu, ne odhad hráčů. Bez hvězdičky z podkladu Výzkumu, s hvězdičkou můj odhad.
Obchod: A = App Store umí stránku, G = Google Play umí stránku. Jména zemí: všude Unicode CLDR 49, máme v počítači. Jména měst: NE = Natural Earth už máme (506 z 691 starších měst), W = musí se stáhnout z Wikidat.

### 1. dávka: 16 jazyků z karty (asi 180 mil.)
| Jazyk | Lidé | Obchod | Písmo a směr | Města |
|---|---|---|---|---|
| ukrajinština | 27 | A G | azbuka, systémové | hotová i s kartami |
| nizozemština | 24 | A G | latinka | hotová i s kartami |
| tradiční čínština | 22 | A G | systémové | hotová i s kartami |
| malajština | 20 | A G | latinka | W |
| rumunština | 18 | A G | ș a ț v našem písmu chybí | W |
| řečtina | 10 | A G | systémové | hotová i s kartami |
| maďarština | 9 | A G | latinka | NE |
| švédština | 9 | A G | latinka | NE |
| portugalština (Portugalsko, Afrika) | 9* | A G | latinka | upravit z brazilské |
| hebrejština | 6* | A G | systémové, zprava doleva | hotová i s kartami |
| dánština | 6* | A G | latinka | W |
| finština | 5* | A G | latinka | W |
| norština | 5* | A G | latinka | W |
| slovenština | 4* | A G | latinka | hotová i s kartami |
| chorvatština | 4* | A G | latinka | W |
| slovinština | 2* | A G | latinka | W |

Nizozemština a tradiční čínština dostaly karty, 150 měst a chybějící texty 31. 12. večer.

### 2. dávka: zbytek Evropy a Kavkaz, 15 jazyků (asi 75 mil.)
| Jazyk | Lidé | Obchod | Písmo | Poznámka |
|---|---|---|---|---|
| ruština | 26 | A G | azbuka | Kazachstán, Kyrgyzstán; hra přeložená, chybí karty. Není to vydání v Rusku. Stránku App Store v ruštině uvidí jen Ukrajina a USA |
| katalánština | 8* | A G | latinka | |
| srbština | 7* | G | azbuka | |
| ázerbájdžánština | 8* | G | ə v našem písmu chybí | |
| bulharština | 5* | G | azbuka | |
| albánština | 4* | G | latinka | Albánie, Kosovo, Severní Makedonie, Černá Hora |
| gruzínština | 3* | G | systémové | |
| bosenština | 3* | jen ve hře | latinka | úprava chorvatštiny |
| litevština | 2* | G | latinka | |
| arménština | 2* | G | systémové | |
| makedonština | 1* | G | azbuka | |
| lotyština | 1* | G | latinka | |
| estonština | 1* | G | latinka | |
| islandština | 0,4* | G | latinka | |
| galicijština | 2* | G | latinka | |

### 3. dávka: velké jazyky Asie a Afriky, 7 jazyků (asi 200 mil.)
| Jazyk | Lidé | Obchod | Písmo | Poznámka |
|---|---|---|---|---|
| bengálština | 89 | G | systémové | Bangladéš je jen na Google Play; App Store ji ukazuje jen v Indii, kde nevycházíme |
| filipínština | 35 | G | latinka | hodně lidí tam hraje anglicky |
| svahilština | 27 | G | latinka | totéž |
| amharština | 12* | G | systémové | jen Google Play |
| barmština | 20* | G | systémové | |
| zjednodušená čínština | 12 | A G | systémové | Singapur; hra přeložená, chybí karty |
| tamilština | 4* | G | systémové | Srí Lanka, Singapur; App Store ji ukazuje jen v Indii, kde nevycházíme |

### 4. dávka: Střední a jihovýchodní Asie, 8 jazyků (asi 75 mil.)
uzbečtina 24 (jen ve hře), perština pro Afghánistán 5* (G, zprava doleva), kazaština 15* (G), khmerština 10* (G), sinhálština 9* (G), kyrgyzština 5* (G), laoština 5* (G), mongolština 3* (G). Města všude W.

### 5. dávka: jazyky dvojjazyčných zemí a poslední malé, 5 jazyků
afrikánština (Jižní Afrika, G), zulština (Jižní Afrika, stránku nemá ani na Google Play, jen ve hře), baskičtina (G), rétorománština (G), irština (jen ve hře). Skoro všichni umějí i jazyk, který už máme, přínos je malý.
Hindština a vietnamština: hra je má přeložené, úřední jazyk žádné naší země to ale není a dohromady přidají asi 3 mil. lidí. Zapnout je můžeme kdykoli po doplnění karet.

## Co nejde nebo nedoporučuju
| Jazyky | Proč |
|---|---|
| ajmarština, guaraní, čičevština, fidžijština, fidžijská hindština, tok pisin, hiri motu, bislama, nauruština, palauština, seychelská kreolština, svazijština, tsonga, venda, jižní ndebele, afarština, maledivština | CLDR nemá ani jména zemí a neumí je žádný z obchodů. Překlad bychom neměli podle čeho zkontrolovat |
| setswana, sotho, severní sotho, rwandština | CLDR jména zemí nemá, obchody je neumí |
| dzongkha, kečuánština, maorština, tongánština, malgaština, šonština, severní ndebele, xhoština, oromština, tigriňa, somálština | jména zemí v CLDR jsou, obchody je neumí a kvalitu překladu neumím zaručit. V těch zemích máme angličtinu, francouzštinu, španělštinu nebo amharštinu, kromě Bhútánu |
| turkmenština, tádžičtina, paštština | totéž, náhradní jazyk ale nemáme: Turkmenistán a Tádžikistán by zůstaly s ruštinou, Afghánistán s perštinou |
| kurdština (Irák) | CLDR 49 v počítači má kurmándží latinkou, v Iráku se úředně píše sorání arabským písmem |
| berberština, černohorština, nynorsk, lucemburština, maltština, velština | obchody je neumějí a lidé tam čtou jazyk, který máme nebo budeme mít |

Po 5 dávkách zůstanou bez úředního jazyka Bhútán a Maledivy (čeká je angličtina) a Turkmenistán a Tádžikistán (ruština, pokud ji mají v telefonu).

## Co je potřeba předem
1. **Kód schvalovače, pro každou dávku.** iPhone nabídne appku v jazyce telefonu, jen když je jazyk zapsaný v nativním projektu. Zapsaných je dnešních 14. Bez toho si Švéd musí jazyk přepnout v nastavení hry sám. Nahrávání do TestFlightu změnu projektu bez schválení zastaví.
2. **Jména měst: staženo 30. 12.** z Wikidat (`jmena/README.md`), povolil Vojta. V 1. dávce nemá zdroj asi 3 % jmen, nejvíc slovenština (100) a chorvatština (84). **Khmerština, laoština, barmština a amharština nemají zdroj u 60 až 80 % jmen**, kyrgyzština u poloviny. Tam by města zůstala anglicky, nebo by jména byla z hlavy.
3. **Velikost: vyřešeno 31. 12. ve větvi `jazyky-d1`.** Sestavení uloží vrstvy jazyků a karty zabalené (gzip pod stejným jménem) a hra je rozbalí vlastním kódem `app/zabalene.js`, takže to jde i na iOS 16.0 až 16.3. Zkušební sestavení s 24 jazyky kleslo z 37,1 na 21,8 MB, jazyk teď zabere asi čtvrt MB místo 0,9. Celá appka v iPhonu by s 1. dávkou měla mít asi 27 MB (odhad: k webové části připočtená dnešní nativní), do stropu 50 MB se vejdou i další dávky. Největší soubor (thajština, 265 kB) se na Macu rozbalí za 2 ms, na telefonu nezměřeno. Texty ovládání a vnitřní státy zabalené nejsou. Strop 50 MB hlídá `skripty/karty.py` až po zabalení.
4. **Strop 400 kB na jazyk** (bez karet): thajština má dnes nejvíc, v ostré verzi 265 kB. Barmština, khmerština, gruzínština, sinhálština, tamilština a bengálština ho mohou překročit, změřit na první.
5. **Písmo.** Naše písmo neumí ș, ț, ə, řečtinu ani azbuku. Celá řečtina a azbuka půjdou systémovým písmem jako dnes arabština. V rumunštině a ázerbájdžánštině by se písma míchala uvnitř slova, tam celý jazyk systémovým.

## Rozsah a odhad
Jeden nový jazyk je asi 355 tisíc znaků: věty, názvy a nápovědy k dílkům 115 tisíc, karty 210 tisíc (z toho města 172 tisíc), ovládání a ostatní 23 tisíc, zásady 5 tisíc.

**Změřeno na švédštině 30. 12.** (celý jazyk, 7 312 řádků, pět překladatelů a pět čtenářů, po částech souběžně):
- **Čas:** překlad a druhé čtení 10 minut, s nástrojem, vložením, zkouškami a obrazovkami 29 minut.
- **Limit:** asi 8 % pětihodinového okna a asi 1 % týdne. Ukazatel je v celých procentech a běží v něm i ostatní relace, takže týden je spíš 0,5 až 1,5 %. Podagenti spotřebovali 2,2 mil. tokenů.
- **Velikost:** 865 kB (karty 692 kB, zbytek 172 kB, strop 400 kB drží). Zabaleno gzipem 240 kB.
- **Oprav po druhém čtení je 110** (1,5 % řádků; 104 od čtenářů, 6 mých): 85 jazyk, 19 význam, 6 jméno. Žádný obrácený směr. Rodilý mluvčí nečetl.

**Změřeno na dánštině, norštině a finštině 31. 12.** (sedm překladatelů a sedm čtenářů na jazyk, jazyky přes sebe):
- **Čas:** překlad 5 až 6 minut, druhé čtení 1 až 2 minuty na část. Tři jazyky od přípravy po vložení 21 minut (1:37 až 1:58), dál jen celá sada zkoušek.
- **Limit:** pětihodinové okno 0 → 23 %, týden 71 → 74 % (běží v něm i ostatní relace), tedy zase asi 8 % okna a 1 % týdne na jazyk.
- **Oprav po druhém čtení:** da 108 (12 význam, 21 jméno, 75 jazyk), nb 127 (24 význam, 103 jazyk), fi 82 (26 význam, 3 jméno, 53 jazyk). Směr obrácený nikde, jeden obrácený vztah ve finském ovládání (opravený). Rodilý mluvčí nečetl.
- **Velikost:** da 854 kB, nb 847 kB, fi 869 kB (karty 686 až 706 kB, zbytek 161 až 163 kB, strop 400 kB drží).
- **Jména:** 12 dánských, 5 norských a 9 finských měst nemělo zdroj, doplněná z vlastní znalosti s důvodem v `rucne.json`. Štítky psané jiným písmem nebo míchaným (azbuka v latince) teď `sestav.py` vyřadí, týká se i ázerbájdžánštiny, uzbečtiny a svahilštiny.

**Změřeno na maďarštině, rumunštině a evropské portugalštině 31. 12.** (stejný postup):
- **Čas:** od přípravy po vložení tří jazyků 18 minut (3:07 až 3:25). Limit 23 → 45 % okna a 74 → 77 % týdne, tedy 7 % okna a 1 % týdne na jazyk.
- **Oprav:** hu 106 (26 význam, 3 jméno, 77 jazyk), ro 128 (25 význam, 7 jméno, 96 jazyk), pt-PT 94 (23 význam, 11 jméno, 60 jazyk). Směr obrácený nikde. Rodilý mluvčí nečetl, hlavně zásady soukromí by měl.
- **Velikost:** hu 879 kB, ro 888 kB, pt-PT 885 kB (karty 706 až 709 kB).
- **Jména ručně** (`rucne.json`): hu 51, ro 96, pt-PT 95, většinou zastaralé nebo dlouhé štítky. Z vlastní znalosti bez zdroje 18, 52 a 7.
- **Rumunština:** od dvaceti s „de“ (25 de țări), 2 až 19 bez; `preklad.py` tvar `few` skládá sám. Písmena ș a ț v našem písmu chybí, v prohlížeči se vykreslí čitelně, na telefonu ověřit.
- **Portugalština:** telefon z Portugalska a portugalské Afriky dostane pt-PT, dokud není zapnutá, brazilskou.

**Změřeno na chorvatštině, slovinštině a malajštině 31. 12.** (stejný postup):
- **Čas:** 4:07 až 4:32, tedy 25 minut i s přípravou jmen. Limit 45 → 67 % okna a 77 → 80 % týdne, tedy 7 % okna a 1 % týdne na jazyk (v tom i sedm slovinských překladatelů, které jsem omylem spustila před odpovědí brány a hned zastavila).
- **Oprav:** hr 82 (15 význam, 6 jméno, 58 jazyk, 3 délka), sl 70 (14 význam, 6 jméno, 50 jazyk), ms 179 (17 význam, 16 jméno, 146 jazyk). Směr obrácený nikde. Rodilý mluvčí nečetl.
- **Velikost v appce:** texty karet sl 688 kB, ms 718 kB, hr nezměřeno zvlášť (podobně), zbytek pod stropem 400 kB.
- **Jména ručně** (`rucne.json`): hr 134, sl 79, ms 146, z toho bez zdroje z vlastní znalosti 94, 48 a 60.
- **Množná čísla:** hr (1, 2 až 4, ostatní) a sl (i dvojné) jsou celá v `mnozna.json`, `preklad.py` je vloží místo řádků .one/.other. Pro slovenštinu, ukrajinštinu a hebrejštinu stačí přidat další záznam.
- **Pro rodilého:** zásady soukromí ve všech třech; hr „Züriško jezero“, řeka Sveti Lovro; sl „po spominu“ a „kotiček“; ms „ibu kota“ obrazně, slova nechaná anglicky (beaver).
- **Vnitřní státy** bere `zapis.py` ze švédštiny a přepíše je podle `zapis.json`: u každého dalšího jazyka vypsat rozdíly proti `sv.json`, ať nezůstane „Tasmanien“ nebo „Wien“.

**Změřeno na slovenštině 31. 12.:** celý jazyk (7 312 řádků) sedm překladatelů a sedm čtenářů. Limit 0 → 9 % okna a 85 → 86 % týdne. Oprav 45 (z toho 12 moje sjednocení), směr obrácený nikde. Slovák má do zapnutí slovenštiny češtinu. Pro rodilého: zásady soukromí, skloňování „Labe“, přepisy malých míst v Asii. Rodilý mluvčí nečetl.

**Změřeno na ukrajinštině 31. 12.:** celý jazyk (7 312 řádků), sedm překladatelů a sedm čtenářů, asi 15 minut. Limit 10 → 18 % okna a 86 → 87 % týdne. Oprav 112 (26 význam, 10 jméno, 76 jazyk), směr obrácený nikde. Počty obyvatel píše nástroj „близько 41 тис.“, čtyřmístná čísla bez mezery už zvládne také. Pro rodilého: zásady soukromí, přepisy malých míst (Гебн, Вишші-Брод, Девянішкес). Rodilý mluvčí nečetl. **Python s azbukou nepouštět přes standardní vstup**, dlouhý řádek spadne: uložit do souboru, spustit přes exec(open(…).read()).

**Změřeno na řečtině a hebrejštině 1. 1.:** oba jazyky celé (po 7 312 řádcích) asi za 25 minut. Limit 21 → asi 40 % okna a 87 → asi 90 % týdne. Směr obrácený nikde, zprava doleva se mapa nezrcadlí. Řečtina je největší jazyk (data 304 kB, strop 400 kB). Hebrejština oslovuje množným číslem, aby neměla rod; starý kód telefonu `iw` vede na `he`. Krátké hebrejské odstavce hlídá spodní mez 40 znaků, dva jsem musela rozepsat. Port Elizabeth a East London mají v obou jazycích staré jméno, karta říká nové. Pro rodilého: zásady soukromí, přepisy malých míst; el Αζαξιό, 7170 (Istanbul je řecky Κωνσταντινούπολη dodnes), he מפרץ שארק. Rodilý mluvčí nečetl.

**Změřeno na nizozemštině a tradiční čínštině 31. 12.** (část hry už přeložená, chybělo asi 5 800 řádků; šest překladatelů a šest čtenářů na jazyk):
- **Čas:** oba od přípravy po vložení asi 25 minut. Limit 6 → 20 % okna a 83 → 85 % týdne (běží v něm i ostatní relace), tedy 7 % okna a 1 % týdne na jazyk. Čínština nestála víc než latinka.
- **Oprav:** nl 102 (20 význam, 4 jméno, 78 jazyk), zh-Hant 62 (17 význam, 8 jméno, 37 jazyk). Směr obrácený nikde. Rodilý mluvčí nečetl.
- **Velikost před zabalením** (texty karet bez popisů fotek a bez odsazení, takže s čísly výš se nesrovnává)**:** nl karty 267 kB a zbytek 252 kB, zh-Hant karty 236 kB a zbytek 234 kB.
- **Postup:** `preklad.py hotovo <jazyk>` uloží, co hra přeložené má a angličtina se nezměnila; podklad vypíše jen zbytek. Hodí se i pro ruštinu a zjednodušenou čínštinu.
- **Čínská jména:** starší převod písma zkazil 15 měst (採 místo 采, 捨 místo 舍, 佈 místo 布, 於 místo 于, 範 místo 范), 14 mělo pevninskou nebo ruskou podobu (悉尼, 德累斯頓) a 3 města staré jméno před přejmenováním. Opravuje je `oprav_zh.py`. Zjednodušenou čínštinu projít stejně.
- **Pro rodilého:** zásady soukromí v obou jazycích; čínské přepisy malých míst v Africe, Střední Asii a na Filipínách.

| Dávka | Zbývá jazyků | Čas AI, odhad | Týdenní limit, odhad |
|---|---|---|---|
| 1 | 4 | 1 h | 4 až 6 % |
| 2 | 15 (1 jen karty) | 3 až 4 h | 16 až 22 % |
| 3 | 7 (1 jen karty) | 2 až 3 h | 9 až 13 % |
| 4 | 8 | 2 až 3 h | 11 až 16 % |
| 5 | 5 | 1 h | 5 až 7 % |

Odhad je z deseti jazyků latinkou, jazykům mimo latinku jsem přidala polovinu, u nich změřeno není nic. Dohromady 47 až 67 % jednoho týdne. Brzdí limit, ne čas. Do jednoho pětihodinového okna se vejde 8 až 11 jazyků. Limit 8 % v zastřešující položce nestačí.

## Jak se jazyk dělá
Nástroj `preklad.py` (podklad, kontrola, vloz), zadání `ZADANI-JAZYK.md` a `ZADANI-DRUHE-CTENI.md`, slovníček `SLOVNICEK-<jazyk>.md`, texty `prace/<jazyk>/`. Do seznamů hry ho zapíše `zapis.py <jazyk>` podle `zapis.json` (nezapíná). Hledání v hotovém překladu: `zbytek.py`. Kde se jazyk zapisuje: `nastaveni.js`, `karty.py`, `nastaveni-obrazovka.js`, `staty.js` (KRATCE), `pojistka.js`, `zasady.js`, jména vnitřních států, `jazyky_test.mjs`; `prepinace.js` (JAZYKY) až s celou dávkou a kódem schvalovače; k tomu seznamy v `native_test.py` a počty jazyků ve `federace_test.mjs` a `jen_nezbytne_test.mjs`.
1. Jména zemí z CLDR, měst z NE a Wikidat, ručně jen výjimky. 2. Ovládání, věty a dílky, karty. 3. Druhý průchod jiným čtenářem proti angličtině. 4. Kontrola úplnosti, množných čísel, délek a směru, celá sada. 5. Obrazovky na nejmenším telefonu. Do main jde až celá dávka.

## Nejisté
- Úřední jazyky jsem psala z vlastní znalosti (`seznam.py`), sporné drobnosti neověřené.
- Seznam App Storu je z automatického výpisu stránky Applu, seznam Google Play přímo ze stránky, obojí 30. 12.
- Jestli iPhone nabízí jako jazyk appky i malé jazyky (irština, bosenština, uzbečtina), jsem neověřila.

Zdroje: [App Store](https://developer.apple.com/help/app-store-connect/reference/app-information/app-store-localizations/), [Google Play](https://support.google.com/googleplay/android-developer/answer/9844778), Výzkum `JAZYKY.md` z 29. 12.
