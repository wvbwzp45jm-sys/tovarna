# Mirasky: soupis všeho hotového pro průchod 12 hráčů

Stav kódu: `~/kod/mirasky` commit 3313b8e (21. 12. 2026). Sestaveno jen čtením kódu, hra se při tom nespouštěla. Skutečný kód má přednost před STAV, TEST, PREMIUM a ONBOARDING.

| | Počet | P | S | T |
|---|---|---|---|---|
| Obrazovky, listy, překryvy (O) | 54 | 22 | 26 | 6 |
| Funkce (F) | 107 | 52 | 46 | 9 |
| Stavy (S) | 54 | 22 | 29 | 3 |
| **Celkem** | **215** | **96** | **101** | **18** |

**Jak číst tabulky**
- Čísla O, F, S jsou trvalá. Nová položka dostane další volné číslo, nic se nepřečíslovává.
- `id` ve sloupci Kód je z `hra/index.html`, `funkce :řádek` je `hra/hra.js`, jiný soubor je uvedený jménem. Řádky se můžou posunout, id a jména funkcí drží.
- „Uloženo“ znamená klíč `sit:mirasky:postup` v localStorage: `{stav, meta, ulozeno}`.
- **P** = v prohlížeči, **S** = v prohlížeči jen simulací (napsáno jak), **T** = jen na telefonu.
- **Návštěva N** = návštěva onboardingu: nová se počítá, když od konce předchozí uplynou aspoň 4 h (`meta.obNavsteva`). Návrat po víc než 15 min otevře nový kousek, ale číslo návštěvy nezvedne.
- **[náhled]** = v release hráč neuvidí. **[vývoj]** = jen vývojářské menu.
- „Připravit uložení“ = před otevřením upravit uložený postup, viz Jak testovat.

## Spuštění a tah: obrazovky

| Č. | Název | Odkud, podmínky | Kód | Splněno, když | Ověřitelné |
|---|---|---|---|---|---|
| O01 | Načítání | každé otevření | `faze` nacitani, start :144 | text „Načítám oblohu“, pak `<html data-spusteno="1">` | P |
| O02 | Tah: souhvězdí | první otevření rovnou; pak Další kousek nebo „Spojit …“ na mapě | `#scena`, `#pas`, zacniTah :480 | `#scena[data-druh=zaklad]`, jméno a kousek v `#nazev`, `#radek` | P |
| O03 | Tah: celý obrys nanovo | karta „Zmapovat znovu“, denní souhvězdí, ukázka balíčku | nakresliZnovu :442, nakresliDenni :469 | v `#radek` text klíče `znovu_hud` | P |
| O04 | Tah: Mlhovina | za čekání na kousek, od 3. dne s otevřenou skupinou 2, ne ±3 dny kolem úplňku | `#scena[data-druh=mlhovina]`, `#tl-jen` | v `#radek` „n/z · souhvězdí“ | S: připravit uložení (den, skupina 2) a posun času; [vývoj] Play Nebula |
| O05 | Tah: Expozice | po koupi montáže, večer 20–4 h | `#scena[data-druh=expozice]`, posunExpozici :611 | název „Expozice“ a stupně oblouku | S: připravit uložení (`montaz`) a večerní hodinu; [vývoj] Play Exposure |
| O06 | Roj | po tahu, ±2 dny kolem maxima roje, skupina 2 otevřená, Slunce pod −6° | zacniRoj :1060, `#tl-preskocit` | název roje, „n z 8“, konec po 15 s | S: posun času na maximum roje |
| O07 | Oslava | po každém tahu souhvězdí | oslav :1137 | animace, klepnutí přeskočí, pak `#vysledek` | P |
| O08 | Vyvolání snímku | 4–12 h po Expozici | `#vyvolani`, ukazVyvolani :2968 | snímek `#vv-snimek`, čísla `#vv-cisla` | S: posun času |
| O09 | Výsledek | po tahu | `#vysledek`, ukazVysledek :1356 | `#v-nazev`, `#v-cisla`; sbalený, rozbalený `#v-vice`, skrytý tahem dolů | P |
| O10 | Diagnostický blok | start hry selže | `#diag` | blok s chybou místo prázdné obrazovky | S: zablokovat `data.json` |
| O11 | Chyba uložení | poškozený postup | `#chyba`, ukazChybu :2980 | nadpis „Poslední návštěva se neuložila“ nebo „Postup nejde načíst“ | S: poškodit klíč `postup` |

## Mapa a souhvězdí: obrazovky

| Č. | Název | Odkud, podmínky | Kód | Splněno, když | Ověřitelné |
|---|---|---|---|---|---|
| O12 | Mapa „Kam teď?“ | po Dobrou noc, zavření karty, otevření bez kousku | `#mapa`, ukazMapu :1746 | dlaždice `#m-volby`, tlačítko `#m-spojit` | P |
| O13 | Souhvězdí (atlas) | Menu → Souhvězdí, mapa → Všechna souhvězdí | `#atlas`, ukazAtlas :2197 | skupiny `#a-skupiny`, počet v nadpisu | P |
| O14 | Karta souhvězdí | výsledek „Otevřít kartu“, atlas, album, Dnešní noc | `#karta`, ukazKartu :2015 | `#k-nazev`, stav `#k-stitek` | P |
| O15 | Karta obrazce jiné oblohy | karta na Čínské obloze (zdarma) nebo na koupené obloze | `#karta`, ukazKartu :2015 | původní jméno `#k-puvodni`, licence ve zdrojích | P |
| O16 | Karta Messierova objektu | atlas po 88/88, hotový objekt; nebo výsledek „Otevřít kartu“ | `#karta.messier`, messier.js karta() | Co to je, Jak ho najít, Příběh, Zdroje, fotka `#k-mfoto` | S: připravit uložení 88/88 |
| O17 | Dnešní noc | mapa `#m-noc`, od návštěvy 2 | `#noc`, obnovNoc :1788 | nejvýš co je dnes vidět, Měsíc, událost | S: posun času (návštěva 2) |
| O18 | Rychlý kvíz: otázka | začátek návštěvy 3 a dál, 3+ hotová souhvězdí, jednou denně | `#kviz`, kvizOtazka :3392 | „Které souhvězdí to je?“ nebo „Kde je …?“, 3 možnosti | S: posun času a 3 hotová; [vývoj] Quiz now |
| O19 | Rychlý kvíz: výsledek | po 3 otázkách | `#kz-vysledek`, kvizVysledek :3443 | „Kvíz: n ze 3“, světlo | S: jako otázka |
| O20 | Profil | avatar vpravo nahoře | `#profil`, obnovProfil :2932 | přezdívka, 12 avatarů, postup | P |
| O21 | Album „Tvá mapa oblohy“ | Profil → album, od návštěvy 2 | `#album`, obnovAlbum :2903 | karty `#al-karty`, milníky, filtr | S: posun času (návštěva 2) |
| O22 | Za světlo (vylepšení) | Menu nebo mapa `#m-svetlo` | `#vylepseni`, obnovVylepseni :2588 | řádky s cenou, u neaktivních důvod | P |

## Oblohy: obrazovky

| Č. | Název | Odkud, podmínky | Kód | Splněno, když | Ověřitelné |
|---|---|---|---|---|---|
| O23 | Obchod Oblohy | mapa `#m-obloha` „Obloha: … · změnit“, od návštěvy 2 | `#oblohy`, obchod.js obnovOblohy | oddíly Tvoje a Další oblohy | S: posun času (návštěva 2) |
| O24 | Detail: Řecké mýty (aratos-ovidius) | Oblohy → řádek | `#balicek`, obchod.js ukazDetail | náhled, popis, ukázka, obsah, zdroje | S: posun času (návštěva 2) |
| O25 | Detail: Ptolemaios | Oblohy → řádek | `#balicek` | jako předchozí, 48 obrazců | S: posun času (návštěva 2) |
| O26 | Detail: Moje noc | Oblohy → řádek | `#balicek` | bez náhledu a bez ukázky | S: posun času (návštěva 2) |
| O27 | Detail: Slavné noci | Oblohy → řádek | `#balicek` | v obsahu 4 noci, bez ukázky | S: posun času (návštěva 2) |
| O28 | Detail: Hvězdy Solné mělčiny (svet-1) [náhled] | Oblohy → řádek; v release skryté, čeká na kontrolu jmen | `#balicek`, `#bl-ceka` | „Čeká na kontrolu“, koupě zamčená | S: kopie s atrapou |
| O29 | Detail: Celé nebe [náhled] | Oblohy → karta `#ob-cele`; v release skryté, dokud svet-1 čeká | `#balicek`, oblohy.js celeNebeVidet | 5 obloh a věta slibu | S: kopie s atrapou |
| O30 | Seznam Slavné noci | mapa `#m-mojenoc` na obloze slavne-noci | `#slavne`, obnovSlavne :1695 | 4 noci: Apollo přistání, První krok, Halley 1910, Zatmění 1999 | S: kopie s atrapou nákupu |
| O31 | Formulář Moje noc | mapa `#m-mojenoc` na obloze moje-noc | `#mojenoc`, otevriMojiNoc :1646 | datum, čas, obec, „Ukázat“ | S: kopie s atrapou nákupu |

## Menu, nastavení a listy: obrazovky

| Č. | Název | Odkud, podmínky | Kód | Splněno, když | Ověřitelné |
|---|---|---|---|---|---|
| O32 | Menu | tlačítko `#tl-menu`, Zpět při tahu | `#menu` | Souhvězdí, Za světlo, Jak hrát, Nastavení, vydavatel | P |
| O33 | Jak hrát | Menu → Jak hrát | `#jak` | kreslené ukázky | P |
| O34 | Nastavení | Menu → Nastavení | `#nastaveni`, obnovNastaveni :2730 | všechny přepínače | P |
| O35 | Jazyk | první tah `#tl-jazyk`, Nastavení | `#jazyk`, obnovJazyky :2877 | 20 jazyků, vybraný označený | P |
| O36 | Soukromí | Nastavení → Soukromí | `#soukromi` | na webu věta klíče `soukromi_web` | P |
| O37 | Zdroje a licence, verze | Nastavení → Titulky | `#titulky`, titulkyZMd :2862 | seznam zdrojů, `#n-verze` | P |
| O38 | Napsat vývojářům | Nastavení `#n-napsat` | `#zpetna`, ukazZpetnou :2680 | kategorie a text, poděkování | P |
| O39 | Náhled sdílení | výsledek nebo Profil → Sdílet | `#sdileni`, sdilejOblohu :3300 | obrázek `#sh-obrazek` | P |
| O40 | Vlastní otázka na upozornění | Dobrou noc v návštěvě 1 | `#zadost`, zkusUpozorneni :2501 | „Mám ti dát vědět?“ | S: `?sit-upoz=1` |
| O41 | Souhlas s reklamou (zástupce) | návštěva 2, po výsledku dokončeného kousku, po klepnutí na Další kousek nebo Dobrou noc | `#souhlas`, ukazSouhlas :1326 | Souhlasím, Odmítnout, Spravovat možnosti | S: posun času (návštěva 2) |
| O42 | Souhlas: Spravovat možnosti | v souhlasu `#sh-moznosti` | `#sh-volby` | přepínač osobní reklamy, Uložit volby | S: posun času (návštěva 2) |
| O43 | Vývojářské menu | v náhledu hned; v release po 7 klepnutích na verzi do 3 s | `#vyvojar`, vyvojar.js | anglické menu | P |
| O44 | Hláška (toast) | po akcích | `#toast`, toast :99 | text, zmizí sama nebo klepnutím | P |
| O45 | Ovládání pohledu (kapsle) | mapa a tah | `#pohled`, `#pv-vetsi`, `#pv-mensi`, `#pv-sever` | změna zvětšení, návrat na sever | P |
| O46 | Minimapa | při tahu od návštěvy 2 | `#minimapa` | malá obloha v rohu | S: posun času (návštěva 2) |
| O47 | Santa na obloze | 20.–26. 12., 18–4 h, souhvězdí stupně 2+, jednou za rok | `#santa` :1604 | klepnutí: „+25 světla“ | S: večerní čas; stupeň 2 připravit |
| O48 | Místo pro reklamu na kartě [náhled] | odemčená karta, návštěva 2+, po souhlasu; web release nic | `.reklama-misto`, mistoReklamy :1125, reklama.js | v náhledu „Ad 320×50“ | S: kopie s atrapou |
| O49 | Skutečný banner 320×50 | totéž v appce | banner.js, plugin KartaReklama | testovací reklama drží místo, při rolování se neposune mimo | T |
| O50 | Skutečná reklama za světlo | Jasná noc v appce | sit-sdk adaptery/native.js | testovací reklama přes celou obrazovku | T |
| O51 | Systémový souhlas UMP a iOS ATT | návštěva 2 v appce | souhlasNativni :1304 | formulář Googlu, na iOS dotaz na sledování | T |
| O52 | Systémový dialog upozornění | po „Povolit upozornění“ v appce | pozadejUpoz :2493 | dialog systému až po vlastní otázce | T |
| O53 | Systémová výzva k hodnocení | appka, dokončené souhvězdí, návštěva 2+, 1× za 14 dní, 10 min po reklamě nebo nákupu klid | vyzvaHodnoceni :1283, vyzva.js | okno obchodu; systém ho nemusí ukázat | T |
| O54 | Systémový list sdílení | Sdílet v appce | odesliObrazek :3311 | otevře se list systému s obrázkem | T |

## První spuštění a tah: funkce

| Č. | Název | Odkud, podmínky | Kód | Splněno, když | Ověřitelné |
|---|---|---|---|---|---|
| F01 | První tah bez návodu | čistá instalace | zacniTah :480, `#napoveda` | „Začni na zářící hvězdě“, uložené `stav.n` ≥ 1 | P |
| F02 | Spojení hvězd tahem | tah prstem | dokonciTah :1036 | uložené `stav.postup[id]` vzroste | P |
| F03 | Více tahů na jeden kousek | zvednout prst a pokračovat | zvednutiPrstu :991 | spojené zůstanou, „Pokračuj od …“ | P |
| F04 | Přichycení k hvězdě | tah blízko hvězdy | prichyceni :971 | čára skočí na hvězdu | P |
| F05 | Stačí | `#tl-staci` při tahu | staci :1026 | výsledek i s neúplným kouskem | P |
| F06 | Podržení hvězdy 1,5 s spojí kousek | podržet hvězdu (přístupnost) | `drzeniHotovo`, dokonciTah :1036 | celý kousek spojený, bez přesnosti | P |
| F07 | Strop tahu 30 s | kreslit 30 s | konecTahu :1032 | tah se sám uzavře | P |
| F08 | Nápověda po 8 s nečinnosti | nekreslit | umistiNapovedu :1016 | text a prstenec na hvězdě | P |
| F09 | Kde jsou? | posunout výřez, `#tl-kde` | :922 | výřez se vrátí na kousek | P |
| F10 | Šipka na hvězdy mimo obraz | zvětšit, část kousku mimo | `#sipka-mimo`, sipkaMimo :3245 | šipka s počtem dalších | P |
| F11 | Dalekohled (kruh za prstem) | souhvězdí stupně 4–5 | `#tl-dalekohled` :921 | zvětšený kruh | S: připravit uložení se skupinou 4 |
| F12 | Přesnost a hvězdičky | po tahu | hvezdicky :1110 | 1★ od 40 %, 2★ od 70 %, 3★ od 90 % | P |
| F13 | Překážka: letadlo | stupeň 2+, náhodně | scena.js, parametry.json | letadlo přeletí | S: připravit skupinu 2, opakovat |
| F14 | Překážka: vláček družic | stupeň 3+, Slunce −18 až −6° | scena.js | řada světel | S: skupina 3 a čas soumraku |
| F15 | Překážka: mraky | stupeň 4+ | scena.js | mraky přes hvězdy | S: skupina 4 |
| F16 | Překážka: mlha | stupeň 5 | scena.js | mlha u obzoru | S: skupina 6 |
| F17 | Mlhovina: hlazení a hledání skrytých hvězd | v Mlhovině | konecMlhoviny :1044 | výsledek „n z z“, uložené světlo | S: jako obrazovka Mlhovina |
| F18 | „Jen hvězdy“ místo Mlhoviny nebo Expozice | `#tl-jen` | :923, jadro.js jenHvezdy | začne obyčejný tah | S: jako Mlhovina |
| F19 | Expozice: tah kolem pólu | v Expozici | konecTahu :1032, jadro.js kvalitaOblouku | snímek se uloží, vyvolá se za 4–12 h | S: jako obrazovka Expozice |
| F20 | Roj: chytání meteorů | v roji klepat | konecRoje :1083 | chyceno ve výsledku `#v-roj` | S: posun času |

## Gesta a klávesnice: funkce

| Č. | Název | Odkud, podmínky | Kód | Splněno, když | Ověřitelné |
|---|---|---|---|---|---|
| F21 | Zvětšení dvěma prsty | mapa i tah | mapaDotyk :710, nebeDotyk :788 | obraz se zvětší, tah se nezruší | S: syntetické dotyky |
| F22 | Otočení mapy dvěma prsty | mapa | mapaDotyk :710 | `#pv-sever` se objeví | S: syntetické dotyky |
| F23 | Posun a dvojklep | mapa | mapaDotyk :710 | posun, zvětšení a návrat | P |
| F24 | Výběr souhvězdí klepnutím do mapy | mapa | klepNaMapu :2147 | dlaždice se změní | P |
| F25 | Klávesnice na obloze | + − šipky [ ] 0 | posluchač keydown v hra.js | pohled reaguje | P |
| F26 | Klávesnice v dlaždicích výběru | šipky v `#m-volby` | :1887 | výběr se posune, v arabštině obráceně | P |
| F27 | Tah listu dolů a nahoru | úchyt listu | tahListu :2337 | list se sbalí, rozbalí nebo zavře | P |
| F28 | Zpět prohlížeče | kdykoli | zpetWebu :3025, zpet :3008 | zavře horní vrstvu, na mapě odejde | P |

## Postup, výsledek a mapa: funkce

| Č. | Název | Odkud, podmínky | Kód | Splněno, když | Ověřitelné |
|---|---|---|---|---|---|
| F29 | Další kousek | výsledek, připravený kousek | `#tl-noc`, hratDal :1542 | nový tah | P |
| F30 | Dobrou noc | výsledek | dobrouNoc :1575 | mapa, „Hvězdy budou přibývat …“ | P |
| F31 | Zásobník kousků (3, po 45 min) | čekat | jadro.js dopln | `stav.zasobnik`, štítek `#m-kousky` | S: posun času |
| F32 | Dokončení souhvězdí | spojit všechny kousky | dokonciNavstevu :1227 | „Hotovo: …“, `J.hotovo` | P |
| F33 | Odemčení karty | dokončit s přesností 40 %+ | :1246 | `meta.odemcene[id]`, „Otevřít kartu“ | P |
| F34 | Zmapovat znovu a odemknout | hotové, ale zamčené | `#v-znovu`, zmapuj :2118 | karta odemčená | P |
| F35 | Osobní rekord souhvězdí | zmapovat znovu lépe | `meta.rekordy`, `#k-rekord` | rekord na kartě se zvýší | P |
| F36 | Součet hvězdiček | Profil od návštěvy 2 | `#p-hvezdicky`, obnovProfilStat :2890 | součet z rekordů | S: posun času (návštěva 2) |
| F37 | Výběr dalšího souhvězdí | mapa, dlaždice | ukazVyber :1880, `#m-spojit` | `stav.vybrane`, tah začne | P |
| F38 | Ukázat na obloze | karta `#k-ukazat` | ukazKartu :2015 | mapa se zvýrazněným souhvězdím | P |
| F39 | Světlo z tahu | každý kousek | jadro.js dokonci | `stav.svetlo`, `#svetlo-n` | P |
| F40 | Koupit další skupinu | Za světlo, 3 hotová pro skupinu 2, dál 5 | obnovVylepseni :2588, jadro.js kup | `stav.otevrene` přibude | S: připravit uložení, nebo hrát dlouho |
| F41 | Koupit dalekohled (6 úrovní) | Za světlo, od 60 světla | jadro.js kup | `stav.dalekohled`, kratší čekání | P |
| F42 | Koupit montáž | Za světlo, od 4. dne, 250 světla | jadro.js kup | `stav.montaz` | S: posun času a světlo |
| F43 | Nabídka výměny za světlo ve výsledku | návštěva 2, jednou | obnovVymenu :1445, `#v-vymena` | otevře Za světlo | S: posun času (návštěva 2) |
| F44 | Jasná noc: světlo ×2 za reklamu | výsledek, po souhlasu, online, nejvýš 3 denně | `#tl-jasna`, jasnaPovolena :1513 | světlo se zdvojí, zbývá n | S: atrapa reklamy 1,2 s v režimu mock |
| F45 | Nabídka hudby | web, 1. hotové souhvězdí | `#v-hudba`, `#tl-hudba` | `meta.nastaveni.hudba` true | P |
| F46 | Denní souhvězdí | mapa `#m-denni`, návštěva 2+ | denni.js, nakresliDenni :469 | `meta.denni`, „hotovo“ | S: posun času (návštěva 2) |
| F47 | Série denních souhvězdí | denní dva dny po sobě | denni.js zapocti | „série n“ na mapě | S: posun o dny |
| F48 | Kvíz: odpověď a +5 světla | v kvízu | kvizOdpoved :3418 | „Přesně tak.“ nebo „Skoro. Tohle je …“ | S: jako obrazovka Kvíz |
| F49 | Kvíz: bonus za 3 ze 3 | všechny správně | kviz.js svetlo | celkem +20 světla | S: jako obrazovka Kvíz |
| F50 | Kvíz: Rovnou hrát | `#kz-preskocit` | kvizKonec :3458 | tah začne, `kvizStav.preskoceno` | S: jako obrazovka Kvíz |
| F51 | Dnešní noc: co je vidět | obrazovka Dnešní noc | noc.js, viditelnost.js | seznam a časy sedí s kartou | S: posun času (návštěva 2) |

## Souhvězdí, album a Messier: funkce

| Č. | Název | Odkud, podmínky | Kód | Splněno, když | Ověřitelné |
|---|---|---|---|---|---|
| F52 | Hledání souhvězdí | atlas, od návštěvy 3 | `#a-hledat`, ukazHledani :2173 | výsledky i podle aliasů a jmen hvězd | S: posun času (návštěva 3) |
| F53 | Filtr v atlasu | `#a-filtr` | ukazAtlas :2197 | seznam se zúží | P |
| F54 | Kalendář rojů | atlas dole | `#a-roje`, atlas.js katalogRoju | seznam rojů s datem | P |
| F55 | Karta: příběh, jména z jiných kultur, fotky, zdroje | odemčená karta | nactiKarty :1905, textyKaret :1911 | `#k-podrobnosti` | P |
| F56 | Milníky alba 10, 25, 50, 88 | album | atlas.js milniky | milník splněný | S: připravit uložení |
| F57 | Filtr alba | `#al-filtr` | obnovAlbum :2903 | karty se zúží | S: posun času (návštěva 2) |
| F58 | Messier: atlas a výběr objektu | po 88/88, `#a-messier` | messier.js atlas() | „Příště zahraješ …“, `stav.messierVybrany` | S: připravit 88/88; [vývoj] Messier atlas now |
| F59 | Messier: hraní objektu | po 88/88, na začátku návštěvy | messier.js | M7, M44, M45 tahem, ostatní Mlhovinou; počet n z 110 | S: připravit 88/88 |
| F60 | Messier: vrstva na mapě | po 88/88 | messier.js vrstva() | značky 4 typů, příští v kroužku | S: připravit 88/88 |
| F61 | Messier: fotka s kreditem | karta s fotkou, online | messier.js karta() | fotka, autor a licence (M56 fotku nemá) | S: připravit 88/88 |

## Oblohy: funkce

| Č. | Název | Odkud, podmínky | Kód | Splněno, když | Ověřitelné |
|---|---|---|---|---|---|
| F62 | Přepnout oblohu (Čínská obloha zdarma) | Oblohy → řádek | prepniOblohu :279 | hra se načte znovu, `meta.obloha` | S: posun času (návštěva 2) |
| F63 | Postup zvlášť pro každou oblohu | přepnout tam a zpět | oblohy.js prepni | počty zůstanou, světlo je společné | S: posun času (návštěva 2) |
| F64 | Ukázka zdarma | detail `#bl-ukazka` (Řecké mýty, Ptolemaios) | obchod.js ukazka, zacniUkazku :1216 | „Ukázka hotová: … Nic se neuložilo.“ | S: posun času (návštěva 2) |
| F65 | Koupit balíček atrapou [náhled] | detail `#bl-koupit` | obchod.js koupit, oblohy.js koupitAtrapou | „Koupeno: …“, `meta.vlastnene` | S: kopie s atrapou a přepínač Mock purchases |
| F66 | Hrát na této obloze [náhled] | po koupi | obchod.js koupit | obloha se přepne | S: kopie s atrapou nákupu |
| F67 | Koupit Celé nebe [náhled] | detail Celé nebe | oblohy.js vlastni | odemkne všech 5 obloh | S: kopie s atrapou nákupu |
| F68 | Obnovit nákupy | Oblohy dole `#ob-obnovit` | obchod.js obnovit | v release „Obchod teď nejde zastihnout …“ | S: posun času (návštěva 2) |
| F69 | Moje noc: hledání obce a datum | formulář Moje noc | hledejObec :1665, mojenoc.js | obloha té noci, datum v HUD | S: kopie s atrapou nákupu |
| F70 | Slavné noci: výběr noci | seznam Slavné noci | obnovSlavne :1695 | obloha té noci, u zatmění Slunce | S: kopie s atrapou nákupu |
| F71 | Skutečný nákup a obnovení | v kódu zatím není | – | dokud není hotové, zapsat „nejde koupit“ | T |

## Profil, sdílení a přenos: funkce

| Č. | Název | Odkud, podmínky | Kód | Splněno, když | Ověřitelné |
|---|---|---|---|---|---|
| F72 | Přezdívka a avatar | Profil | obnovProfil :2932 | zůstane po obnovení, avatar nahoře | P |
| F73 | Sdílet jedno souhvězdí | výsledek `#v-sdilet` | sdilejOblohu :3300 | obrázek 1080×1350, stáhne se PNG | P |
| F74 | Sdílet celou oblohu | Profil `#p-sdilet` | sdilejOblohu :3300 | obrázek s celou mapou | P |
| F75 | Přenos: vytvořit a zkopírovat kód | Profil `#p-prenest` | :2947 | kód `SIT1.…`, „Kód je ve schránce“ | P |
| F76 | Přenos: načíst kód | Profil `#p-vstup`, `#p-nacist` | :2954 | náhled, Potvrdit, postup se přepíše | S: druhé úložiště na jiném portu |
| F77 | Přenos mezi dvěma telefony | appka na dvou zařízeních | sit-sdk profil.js | postup sedí na druhém telefonu | T |

## Nastavení: funkce

| Č. | Název | Odkud, podmínky | Kód | Splněno, když | Ověřitelné |
|---|---|---|---|---|---|
| F78 | Zvuky | `#n-zvuky` | nastavZvuk :3053 | `meta.nastaveni.zvuky` | P |
| F79 | Hudba | `#n-hudba`; web vypnutá, appka zapnutá | nastavZvuk :3053 | `meta.nastaveni.hudba` | P |
| F80 | Vibrace: přepínač | `#n-vibrace` | hapt :3060 | `meta.nastaveni.vibrace` | P |
| F81 | Omezit pohyb | `#n-pohyb` | `meta.nastaveni.pohyb` | animace zmizí, hláška drží do klepnutí | P |
| F82 | Velikost písma | `#n-pismo`: podle telefonu, 100, 130, 160 % | nastavPismo :122 | změní se hned a zůstane | P |
| F83 | Tlačítka pohledu | `#n-tlacitka` | obnovPohled :664 | + a − na obloze | P |
| F84 | Vypnout kvíz | `#n-kviz` | obnovNastaveni :2730 | kvíz už nepřijde | P |
| F85 | Zen | `#n-zen` | zen :1113 | zmizí přesnost, hvězdičky, rekordy a série | P |
| F86 | Poloha telefonu | `#n-poloha` | zjistiPolohu :2419 | věta se šířkou, `meta.poloha` | S: povolit falešnou polohu |
| F87 | Polokoule | `#n-polokoule` | zmenSirku :2440 | obloha se přepočítá | P |
| F88 | Zeměpisná šířka po 5° | `#n-sirka` | `meta.sirkaRucne` | obloha a texty podle šířky | P |
| F89 | Začít s mou oblohou | `#n-prepocet`, když se šířka změnila | prepocitejOblohu :2467 | hláška s novou oblohou | P |
| F90 | Upozornění: hlavní přepínač | `#n-upoz` | :2785 | `meta.upozorneni.zap` | S: `?sit-upoz=1` |
| F91 | Upozornění: 3 druhy (obloha, roj, tma) | `#n-upoz-obloha`, `-roj`, `-tma` | :2790 | `meta.upozorneni.typy` | S: `?sit-upoz=1` |
| F92 | Tichá nabídka upozornění | „Obloha počká“ v návštěvě 3 po předchozím „Teď ne“ | nabidkaUpoz3 :2509, `#v-upoz` | přepínač se ukáže jednou | S: `?sit-upoz=1` a posun času |
| F93 | Změna jazyka | `#jazyk` | zvolJazyk :134 | celá hra hned, klíč jazyka uložený | P |
| F94 | Statistiky zapnout a vypnout | `#n-stat` | obnovStatistiky :2702 | souhrn `#n-stat-souhrn` | P |
| F95 | Poslat statistiky a vzkazy | `#n-poslat` | obnovStatistiky :2702 | sdílení nebo text, nic se neposílá samo | P |
| F96 | Smazat statistiky | `#n-smazat` | obnovStatistiky :2702 | souhrn prázdný | P |
| F97 | Uložit vzkaz vývojářům | list Napsat vývojářům | `#zv-odeslat` | `meta.vzkazy` | P |
| F98 | „Jak se ti hraje?“ [náhled] | Nastavení `#n-zpetna`, mapa `#m-zpetna` od 3. dne | hodnotit :2673 | v náhledu anglická hláška, v release skryté | S: kopie s atrapou |

## Systém a telefon: funkce

| Č. | Název | Odkud, podmínky | Kód | Splněno, když | Ověřitelné |
|---|---|---|---|---|---|
| F99 | Automatické uložení a záloha | po každém kousku | uloz :297 | klíče `postup` a `zaloha` | P |
| F100 | Plán upozornění (48 h, ticho 22–7) | odchod z hry | naplanujUpozorneni :2558, upozorneni.js | `meta.upozPlan` | S: `?sit-upoz=1`, číst uložení |
| F101 | Doručení upozornění a otevření hry z něj | appka, zavřená hra | sit-sdk adaptery/native.js | přijde ve slíbený čas, otevře hru bez kvízu | T |
| F102 | Zvuk a hudba uchem | appka i telefon | zvuk.js | tóny tahu, nálady, tichý režim, cizí hudba nepřestane | T |
| F103 | Vibrace v ruce | spojení hvězdy, odemčení | hapt :3060 | jemné, vypínatelné | T |
| F104 | Zpět na Androidu | tlačítko a gesto | zpet :3008 | zavře vrstvu, na mapě odejde, tah se neztratí | T |
| F105 | Velikost písma a pohyb podle telefonu | nastavení systému | systemovePismo :116 | hra se přizpůsobí i za běhu | T |
| F106 | Poloha ze systému | Nastavení → poloha v appce | zjistiPolohu :2419 | systémový dialog a správná šířka | T |
| F107 | Opravdové prsty: dva prsty a držení jednou rukou | telefon | nebeDotyk :788 | tah nezačne omylem, cíle trefí palec | T |

## Návštěvy a návrat: stavy

| Č. | Název | Odkud, podmínky | Kód | Splněno, když | Ověřitelné |
|---|---|---|---|---|---|
| S01 | První spuštění | čisté úložiště | novaHra :287 | rovnou tah, řádek Jazyk, žádný souhlas | P |
| S02 | Návštěva 2 | 4+ h od konce předchozí | dalsiNavsteva :2541 | minimapa, Dnešní noc, denní, Oblohy, album; kvíz ne | S: posun +5 h |
| S03 | Návštěva 3 a další | další 4+ h | dalsiNavsteva :2541 | hledání, kvíz | S: posun +5 h |
| S04 | Návrat do 15 min | skrýt a vrátit se | pokracuj :3043 | tah pokračuje přesně tam | P |
| S05 | Návrat po 15 min až 4 h | pryč uprostřed tahu | pokracuj :3043 | kousek se uzavře, spojené zůstane | S: posunout hodiny stránky při skrytí |
| S06 | Obnovení stránky uprostřed tahu | reload při tahu | start :144 | dokončené kousky zůstanou, spojené čáry rozdělaného kousku zůstanou (od opravy 1) | P |
| S07 | Hovor nebo zamčení displeje uprostřed tahu | telefon | pauza :3035 | tah i zvuk pokračují správně | T |
| S08 | Den bez hraní | vynechat den | denni.js | žádný trest ani výčitka, série pokračuje (Vojta 20. 12.: bez trestu; opraveno po D1) | S: posun +48 h |

## Postup: stavy

| Č. | Název | Odkud, podmínky | Kód | Splněno, když | Ověřitelné |
|---|---|---|---|---|---|
| S09 | Kousek připravený | zásobník 1–3 | pripraveno :1553 | „Spojit …“ aktivní, štítek počtu | P |
| S10 | Zásobník prázdný | odehrát 3 kousky | nastavNoc :1557 | „Obloha počká“ a čas | P |
| S11 | Vybráno, ale kousek čeká | vybrat bez kousku | obnovSpojit :1872 | „Vybráno · další kousek za n min“ | P |
| S12 | Kousek dokončený jen zčásti | Stačí po pár hvězdách | `vysl.cast` | výsledek bez hvězdiček, pokračuje se zbytkem | P |
| S13 | Skupina zavřená | atlas, skupina 2+ | otevrene :1846 | „Skupina je zatím zavřená.“ | P |
| S14 | Málo světla na nákup | Za světlo | duvodNakupu :2580 | tlačítko neaktivní a důvod | P |
| S15 | Vše z otevřených skupin hotovo | dohrát skupinu | vseSpojeno :1544 | hláška a nabídka další skupiny | S: připravit uložení |
| S16 | Všech 88 hotovo | poslední souhvězdí | ukazMapu :1746 | „Celý atlas 88 z 88“, Messier | S: připravit uložení |
| S17 | Karta zamčená | nezmapované nebo pod 40 % | ukazKartu :2015 | vysvětlení, jak odemknout | P |
| S18 | Karta odemčená | hotové s 40 %+ | ukazKartu :2015 | příběh, jména, fotky | P |
| S19 | Karta bez textu v jazyce hráče | jazyk bez překladu, karty jiných obloh | textyKaret :1911 | text anglicky, ne prázdno | P |
| S20 | Prázdné album | návštěva 2 bez hotového souhvězdí | `#al-prazdne` | „Zatím je prázdná …“ a cesta ven | S: posun času (návštěva 2) |
| S21 | Hledání bez výsledku | atlas, nesmysl | prazdneHledani :2190 | „Nic takového nemám. Zkus jiné jméno.“ | S: posun času (návštěva 3) |
| S22 | Zen zapnutý | Nastavení | zen :1113 | výsledek bez čísel, po vypnutí se vrátí | P |
| S23 | Kvíz přeskočený třikrát | přeskočit 3× | kviz.js nabidnout | jen každá 3. příležitost, jednou „Kvíz vypneš v Nastavení“ | S: posun o dny |

## Obchod, souhlas a reklama: stavy

| Č. | Název | Odkud, podmínky | Kód | Splněno, když | Ověřitelné |
|---|---|---|---|---|---|
| S24 | Release: cena nejde načíst | Oblohy v release | `#bl-cena-nejde` | „– Cenu teď nejde načíst“, Koupit neaktivní | S: posun času (návštěva 2) |
| S25 | Obloha čeká na kontrolu [náhled] | svet-1 | `#bl-ceka` | důvod, koupě zamčená | S: kopie s atrapou |
| S26 | Štítky Hraješ, Zdarma, Koupeno | Oblohy | obchod.js stitekEl | štítek u řádku; Koupeno jen [náhled] | S: posun času (návštěva 2) |
| S27 | Ukázka přerušená obnovením | reload v ukázce | `mirasky-ukazka-balicku` v sessionStorage | postup hráče beze změny | S: posun času (návštěva 2) |
| S28 | Nečitelná obloha | chybný soubor oblohy | pouzijOblohu :254 | hra spadne na základní oblohu, nic se neztratí | S: zablokovat `oblohy/<id>.json` |
| S29 | Souhlas odložený | zavřít bez volby | `souhlasOdlozen` :1326 | v téže návštěvě se neptá, příště ano | S: posun času (návštěva 2) |
| S30 | Souhlas odmítnutý | Odmítnout | `meta.reklamaOsobni` false | hra běží dál, nic se neztratí | S: posun času (návštěva 2) |
| S31 | Reklama přeskočená | zavřít reklamu dřív | `#tl-jasna` :1526 | hláška bez trestu, bez světla | S: `?sit-reklama=skipped` |
| S32 | Reklama není k dispozici | – | `#tl-jasna` :1526 | hláška, nabídka zmizí | S: `?sit-reklama=unavailable` |
| S33 | Upozornění odmítnuté v otázce | „Teď ne“ | zkusUpozorneni :2501 | zeptá se už jen přepínačem v návštěvě 3 | S: `?sit-upoz=1` |
| S34 | Upozornění zakázané v systému | zákaz v systémovém dialogu | `meta.upozorneni.zakazano` | hra to vysvětlí a dál se neptá | T |

## Chyby a offline: stavy

| Č. | Název | Odkud, podmínky | Kód | Splněno, když | Ověřitelné |
|---|---|---|---|---|---|
| S35 | Offline během hry | síť vypnutá po načtení | jasnaPovolena :1513 | hra jede, Jasná noc zmizí | S: vypnout síť po načtení |
| S36 | Offline: karta a fotky | otevřít kartu bez sítě | nactiKarty :1905 | text náhradní, fotka zmizí, hra nespadne | S: vypnout síť po načtení |
| S37 | Offline: Oblohy a Soukromí | otevřít bez sítě | `soukromi_offline` | srozumitelná věta | S: vypnout síť po načtení |
| S38 | Letadlový režim od startu | appka bez sítě | dist/native | celá hra se spustí | T |
| S39 | Poškozené uložení se zálohou | – | nactiPostup :203 | načte zálohu a řekne to | S: poškodit klíč `postup` |
| S40 | Poškozené uložení bez zálohy | – | nactiPostup :203 | řekne to, zmíní kód z Profilu | S: poškodit `postup` a smazat `zaloha` |
| S41 | Chybný kód přenosu | vložit nesmysl | :2954 | „Kód nejde přečíst …“ | P |

## Přístupnost, jazyky a obloha: stavy

| Č. | Název | Odkud, podmínky | Kód | Splněno, když | Ověřitelné |
|---|---|---|---|---|---|
| S42 | Omezit pohyb v Nastavení | přepínač | `meta.nastaveni.pohyb` | bez animací, oslava klidná | P |
| S43 | Omezit pohyb v systému | nová hra | novaHra :287 | přepínač zapnutý od začátku | S: emulace prefers-reduced-motion |
| S44 | Písmo 130 a 160 % | Nastavení | `.velke-pismo`, `html.pismo-velke` | nic uříznuté, tlačítka vidět | P |
| S45 | Písmo 200 % z telefonu | systém | systemovePismo :116 | totéž; hra sama nabízí nejvýš 160 % | S: kořenové písmo 200 %, viz Jak testovat |
| S46 | Arabština (RTL) | jazyk ar | sit-sdk i18n.js | zrcadlené rozložení, šipky, listy | P |
| S47 | 20 jazyků | jazyk hráče | texty/*.json | žádný klíč ani angličtina navíc | P |
| S48 | Názvy a popisy obloh jen cs a en | Oblohy v jiném jazyce | obchod.js jazykTextu | anglický text s `lang=en` | S: posun času (návštěva 2) | <!-- D4: podmínka už nenastává, názvy obloh jsou přeložené -->
| S49 | Úzký displej 320–360 | šířka | hra.css | nic se nepřekrývá | P |
| S50 | Tablet a šířka na počítači | 600, 840, 1024 px | hra.css | listy vedle oblohy | P |
| S51 | Nízký displej a na šířku | výška pod 700 px | hra.css | hlavní tlačítko vidět | P |
| S52 | Jižní polokoule a rovník | Nastavení | `#n-polokoule` | jiná první skupina, texty sedí | P |
| S53 | Nesetmí se (vysoká šířka v létě) | šířka 65–70°, červen | viditelnost.js stav svetlo | věta místo času | S: posun času a šířka |
| S54 | Úplněk a nov | – | noc.js mesic | Dnešní noc a tmavá noc sedí | S: posun času |

## Jak testovat

### Spuštění: dvě pevné kopie, ne živý repozitář
V `~/kod/mirasky` pracují další agenti, `hra/server.py` by hráčům měnil hru pod rukama. Vedoucí připraví před dávkou jednou:

```
D=<vlastní dočasná složka>
mkdir -p $D/release && cp -R ~/kod/mirasky/dist/mirasky-hra/. $D/release/
cp -R ~/minie/projekty/design-system $D/release/design-system
cp -R $D/release $D/atrapa
sed -i '' 's|<head>|<head><meta name="mirasky-atrapa" content="1">|' $D/atrapa/index.html
python3 -I -m http.server 18801 --bind 127.0.0.1 --directory $D/release
```

- **release** = co uvidí hráč na webu: limit kousků zapnutý, vývojářské menu skryté, žádné atrapy. Tady běží celý průchod.
- **atrapa** = jen pro položky [náhled] a placené oblohy. Nákup navíc chce v uložení `meta.flagy.nakupAtrapa: true`. Limit i skryté vývojářské menu zůstávají jako v release.
- `dist/mirasky-hra` bylo sestavené 21. 12. ve 23:28, po commitu 0bf7d43. Před dávkou ověř, že je novější než poslední commit hry, a commit zapiš do záznamu.
- Kopii jsem zkusila spustit a soubory server vydal. V prohlížeči ověřená není, to udělá první hráč.
- **Nepoužívat:** náhled v Domově (sestavení „nahled“: limit vypnutý, vývojářské menu hned vidět) a `dist/native` (teď je sestavené jako debug).

### Vlastní úložiště pro každého hráče
- Každý hráč má vlastní port: `http://localhost:18801/` až `18812`. Port je součást původu, takže localStorage se nemíchá.
- `127.0.0.1:8765` je zakázané (skill uzivatelsky-test: sdílí úložiště s Domovem).
- **`<jméno>.localhost`, které skill dovoluje, tady nestačí:** sit-sdk ho bere jako neznámý portál. Zmizí reklama, přenos kódem i přezdívka, a hráč by hlásil falešné chyby.
- Čistá instalace = smazat jen klíče začínající `sit:mirasky:`, `sit:_sit:` a `mirasky` na vlastním portu, a v sessionStorage `mirasky-ukazka-balicku` a `mirasky-po-ukazce`. Nikdy celé úložiště na sdíleném původu.

### Klíče
| Klíč | Obsah |
|---|---|
| `sit:mirasky:postup` | `{stav, meta, ulozeno}` |
| `sit:mirasky:zaloha` | předchozí postup |
| `sit:_sit:mirasky:jazyk` | zvolený jazyk |
| `sit:_sit:profil` | přezdívka, avatar |
| `sit:_sit:mirasky:upoz-povoleno` | atrapa povolení upozornění |

Zápis má zpoždění 1 s, před čtením počkej.

### Posun času mezi návštěvami
1. Hráč skončí návštěvu tak, jak by skončil doopravdy (Dobrou noc, nebo zavření).
2. Na stejném portu otevři stránku bez hry, například `/parametry.json`. Kdyby hra zůstala otevřená, úpravu by přepsala.
3. V `sit:mirasky:postup` zvyš `meta.ladeni.posunH` o hodiny (`+5` = nová návštěva a plný zásobník, `+24` = den). Ostatní pole neměň, hlavně nenastavuj `meta.ladeni.odemceno`.
4. Otevři hru znovu. Posun platí i v release a hráč nevidí nic navíc.

- Čas během otevřené hry (návrat po 15 min) tímhle nejde. Podstrč hodiny stránky (`Date`) při skryté záložce.
- Mezi tahem a výsledkem čas neposouvej, zkreslí to, co hráč vidí.
- Čas se posouvá jen dopředu.
- **Připravit uložení** (skupiny, 88/88, světlo) dělej na zvláštním portu a do záznamu napiš „připravený stav“. Není to poctivá cesta hráče.

### Jazyk, místo, šířka, písmo, offline
- **Jazyk:** `?lang=tr` platí jen pro to otevření. Trvale zapiš klíč jazyka před startem, nebo ho nech hráče zvolit. Volba přes klíč schová řádek „Jazyk: …“ při prvním tahu, proto u čisté instalace raději `?lang`.
- **Místo:** hra bere časové pásmo prohlížeče, takže všichni začnou jako v Praze. Fatma, Dewi, Kenji: emulace pásma, nebo šířka v Nastavení (a poznamenat). `?tz=` funguje jen s `?test=1`, ten hráčům nepatří.
- **Šířka:** podle persony 360, 390, 412, 430; k tomu 320 a tablet. Okno má jen 768 px na výšku, takže nízké displeje jsou vidět i nechtěně.
- **Písmo:** Nastavení nabízí 100, 130 a 160 %. Jaroslav má 200 %: před začátkem nastav `document.documentElement.style.fontSize = "200%"` a třídu `pismo-velke`; po změně jazyka nebo nastavení zkontroluj, že drží. Skutečných 200 % je v seznamu pro telefon.
- **Omezit pohyb v systému:** emulace `prefers-reduced-motion` před prvním spuštěním.
- **Offline:** vypni síť až po načtení. Web nemá service worker, obnovení bez sítě tedy selže. V appce jsou soubory uvnitř, tam se to týká jen telefonu.
- **Reklama:** na `localhost` běží atrapa 1,2 s. `?sit-reklama=watched|skipped|unavailable`.
- **Upozornění:** web je bez `?sit-upoz=1` nenabízí a schová i kartu v Nastavení. S parametrem projde otázka i plán, nic se nedoručí.

### Co by hráč v release neviděl a musí zůstat vypnuté
- `?test=1` (hra stojí a ukládá jen do paměti), `?ukazka=1` (tlačítko Další návštěva), `?ladeni=1` (debug bez limitu).
- `meta.flagy.limit`, `meta.flagy.messier`, `meta.ladeni.odemceno` v uložení nesmí být.
- Vývojářské menu jen pro položku O43, a to až na konci průchodu: zapíše se natrvalo do uložení.

## Podle kódu nejspíš rozbité

Opravy 21. 12. ve 23:30 jsou u jednotlivých bodů, `dist/mirasky-hra` je sestavené po nich (0bf7d43). Čísla řádků hra.js platí pro 3313b8e. Body 1 a 2 jsem ověřila spuštěním modulu sit-sdk v Node, ostatní jsou jen z čtení kódu a hráč je má potvrdit.

1. **Přenos na nový telefon odmítne správný kód.** Když se na novém telefonu cokoli uloží až po vytvoření kódu, `importCode` vrátí `older` a hra napíše „Kód je ze starší verze, nejde načíst.“ Tlačítko Potvrdit zůstane schované, takže to nejde obejít. (sit-sdk profil.js, hra.js :2957) **Potvrzeno a opraveno 21. 12.: 18dde76 (náhled řekne, že se tu hrálo až po vytvoření kódu, přepíše se až po Načíst a přepsat).**
2. **Náhled přenosu vždy ukáže 0 z 88.** Hra čte `r.preview.save`, sdk ho v náhledu nevrací. Hráč uvidí „Načte se …, 0 z 88 souhvězdí. Tvůj postup tady se přepíše.“ (hra.js :2958) Kdyby ho vracelo, počítala by i rozdělaná souhvězdí. **Potvrzeno a opraveno 21. 12.: 12e9cb8.**
3. **Upozornění nejde zapnout v Nastavení od návštěvy 2.** `#n-upoz` volá `zkusUpozorneni()`, ta ale mimo návštěvu 1 hned skončí. Přepínač skočí zpět bez vysvětlení a zmizí i pozdější tichá nabídka. Text přitom slibuje Nastavení. (hra.js :2785, :2502) **Potvrzeno a opraveno 21. 12.: 5c04e51 (vypnutí nově zruší i naplánovaná upozornění).**
4. **Po 88/88 nejde Messier spustit z mapy ani z výsledku.** Další kousek i `#m-spojit` potřebují nehotové souhvězdí. Objekt začne jen při novém otevření. (hra.js :1542, :1872) **Potvrzeno a opraveno 21. 12.: 771bd3a.**
5. **„Jen hvězdy“ bez nehotového souhvězdí.** V Messierově Mlhovině vznikne tah bez hvězd a ven vede nejspíš jen Menu. (jadro.js jenHvezdy, hra.js :923) **Potvrzeno a opraveno 21. 12.: b25840f (bez nehotového souhvězdí je tlačítko skryté).**
6. **Soukromí si odporuje s reklamou.** Text `soukromi_2` říká „Reklamu pustíš jen sám … Jinak žádnou neuvidíš“, ale odemčená karta má v appce od návštěvy 2 banner. **Potvrzeno a opraveno 21. 12.: cd19c0b (upravený text, reklama beze změny).**
7. **Release: nic placeného nejde koupit.** Skutečný nákup chybí, 4 balíčky mají „Cenu teď nejde načíst“, neaktivní Koupit a pro Moje noc a Slavné noci ani ukázku. **Neopraveno, rozhodnutí o záměru.**
8. **Z tahu nevede přímá cesta na mapu.** „Tvá obloha“ (`#mn-obloha`) a „Pokračovat“ (`#mn-pokracovat`) v menu jsou skryté a žádný kód je neodkryje. Zbývá Menu → Souhvězdí → zpět; ověřit, jestli se tím neztratí spojené hvězdy rozdělaného kousku. **Neopraveno, rozhodnutí o záměru.**
9. **Výpadek sítě se pamatuje do obnovení stránky.** Karty, seznam obloh, obce i zdroje si uloží prázdný výsledek. Po návratu sítě pořád „Takovou obec v seznamu nemám.“ nebo prázdná karta. (nactiKarty :1905, textyKaret :1911) **Potvrzeno a opraveno 21. 12.: b9c0ebb.**
10. **Při dosažení 88/88 může probliknout „Přijde v aktualizaci“**, protože se na načtení Messieru nečeká. (hra.js :1265) **Potvrzeno a opraveno 21. 12.: 3df9af0.**
11. **Drobnosti:** datum roje „d. m.“ a čas zálohy ve 24 h ve všech jazycích (:385, :2987); 2. pád souhvězdí v cs a pl ve větách mlhoviny a roje (už je ve STAV.md); dlouhá jména Messieru se v HUD ořezávají (už ve STAV.md). **Datum roje a čas zálohy opraveno 21. 12.: 0bf7d43**, ostatní zůstává.

## Z výchozího výčtu ve hře není nebo je jinak

- **Rekordy:** nemají vlastní obrazovku. Jsou na kartě (`#k-rekord`) a jako součet v Profilu.
- **Offline:** žádné oznámení. Text `offline_stav` je přeložený, ale kód ho nepoužívá. Hráč pozná jen to, že zmizela Jasná noc.
- **Výzva k hodnocení:** jen systémové okno v appce. „Jak se ti hraje?“ je v release schované, protože chybí ID obchodů.
- **Zpětná vazba:** neodešle se, zůstane v telefonu a hráč ji pošle ručně z Nastavení.
- **Skutečný nákup a obnovení nákupů:** nejsou hotové.
- **Kvíz typu C** („klepni na oblohu“): text existuje, otázka ne.
- **Celé nebe a Hvězdy Solné mělčiny:** v release skryté, dokud druhá čeká na kontrolu jmen.

Všechno ostatní z výčtu ve hře je.

## Jen v náhledu nebo ve vývojářském menu, v release ne

- Koupě atrapou, ceny balíčků, Celé nebe, svet-1, vzorky svet-ukazka a vzor-test.
- Rámeček „Ad 320×50“, „Jak se ti hraje?“ s hláškou „Store review page (after release)“.
- Vývojářské menu: limit, posun času, Restart onboarding, návštěva 2 a 3, Quiz now, Messier atlas now, skupiny, Reset. Karty Mechanics a Skies chybí i v release po odemčení.

## Kontrolní seznam pro telefon (T)

- [ ] **O49 Skutečný banner 320×50:** testovací reklama drží místo, při rolování se neposune mimo
- [ ] **O50 Skutečná reklama za světlo:** testovací reklama přes celou obrazovku
- [ ] **O51 Systémový souhlas UMP a iOS ATT:** formulář Googlu, na iOS dotaz na sledování
- [ ] **O52 Systémový dialog upozornění:** dialog systému až po vlastní otázce
- [ ] **O53 Systémová výzva k hodnocení:** okno obchodu; systém ho nemusí ukázat
- [ ] **O54 Systémový list sdílení:** otevře se list systému s obrázkem
- [ ] **F71 Skutečný nákup a obnovení:** dokud není hotové, zapsat „nejde koupit“
- [ ] **F77 Přenos mezi dvěma telefony:** postup sedí na druhém telefonu
- [ ] **F101 Doručení upozornění a otevření hry z něj:** přijde ve slíbený čas, otevře hru bez kvízu
- [ ] **F102 Zvuk a hudba uchem:** tóny tahu, nálady, tichý režim, cizí hudba nepřestane
- [ ] **F103 Vibrace v ruce:** jemné, vypínatelné
- [ ] **F104 Zpět na Androidu:** zavře vrstvu, na mapě odejde, tah se neztratí
- [ ] **F105 Velikost písma a pohyb podle telefonu:** hra se přizpůsobí i za běhu
- [ ] **F106 Poloha ze systému:** systémový dialog a správná šířka
- [ ] **F107 Opravdové prsty: dva prsty a držení jednou rukou:** tah nezačne omylem, cíle trefí palec
- [ ] **S07 Hovor nebo zamčení displeje uprostřed tahu:** tah i zvuk pokračují správně
- [ ] **S34 Upozornění zakázané v systému:** hra to vysvětlí a dál se neptá
- [ ] **S38 Letadlový režim od startu:** celá hra se spustí
