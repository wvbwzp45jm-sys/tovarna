# Chyby z průchodu 12 hráčů

Řazení: závažnost × počet hráčů. Sloupec Stav: opravit / otázka / soupis / jazyky / hotovo (commit). Podrobný postup opakování je v zaznamy/<hrac>.md.

## D1 (Tereza B, Jaroslav B, Fatma B), sestavení 35d588b

| # | Závažnost | Hráči | Co | Rozhodnutí vedoucí | Stav |
|---|---|---|---|---|---|
| 1 | blokuje | 3 | „Stačí“ nebo přerušení nad 15 min v rozdělaném kousku: „zbytek počká“, ale neuloží se nic. | Pravidlo Vojta 19. 12. zůstává (kousek platí až se všemi hranami, jinak nic nepřidá a **počká**). Uložit spojené hrany rozdělaného kousku a příště od nich pokračovat; světlo a postup až po dokončení. | hotovo (eb388bc) |
| 2 | blokuje | 1 | Změna zeměpisné šířky smaže hotové souhvězdí (hra.js prepocitejOblohu, odZacatku). | Hotová zůstávají hotová vždy, jak slibuje text; nulovat smí jen nedokončená mimo novou 1. skupinu. Platí i pro polohu z telefonu. | hotovo (a13858d) |
| 3 | vážná | 1 | Každá změna velikosti okna během kousku (otočení, klávesnice, lišta) posune hvězdy asi o 140 px, čára zůstane na starém místě a tah selže. Písmem to není (původní zápis byl chybný). Na telefonu při prvním doteku neověřeno. | Zarámování před a po změně musí být stejné, rozdělaný tah se nesmí utrhnout. | hotovo (45986bd, 73a3d7f) |
| 4 | vážná | 3 | Nečitelné uložení: tiše nová hra, záloha se nepoužije. | Zkusit zálohu a říct to; poškozený soubor nepřepsat, dokud není jasno. | hotovo (e2b8367) |
| 5 | vážná | 3 | Bez sítě: karta „ještě píšu“, Oblohy prázdné, odkaz na Oblohy zmizí, přenos nic nedělá. | Říct pravdu „teď se nenačetlo, zkus to znovu“. V appce jsou soubory uvnitř, týká se hlavně webu. | hotovo (3b061cb) |
| 6 | vážná | 1 | Ukázka zdarma nemá cestu zpět, dá se dostat na mapu nekoupené oblohy a výsledek hlásí jiné souhvězdí. | Odchod z ukázky vždy vrátí na výchozí oblohu. | hotovo (b8b8ad2, 6bf4d24) |
| 7 | vážná | 1 | 200 %: „Možnosti reklam“ nejdou posunout, Odmítnout vše nedosažitelné. | List musí jít posouvat. Souhlas je sice jen zástupce, ale Odmítnout musí být dosažitelné. | hotovo (eb23eac) |
| 8 | vážná | 1 | 200 %: useknutý název v záhlaví, nápovědy přes hvězdy a tlačítka, „Karta odemčená“ přes nadpis, sbalená mapa „Kam“. | Opravit v rámci Smaragdu, bez změny vzhledu při 100 %. | hotovo (61bd421, 73a3d7f) |
| 9 | vážná | 1 | Na šířku je hlavní tlačítko mimo obraz a list překrývá menu. | Opravit. | hotovo (eb23eac) |
| 10 | vážná | 1 | Na webu text pro vývojáře v souhlasu s reklamou a ve zdrojích (overeni.py). | Do release nepatří. | hotovo (eb23eac) |
| 11 | vážná | 1 | tr: Zdroje česky, obchod anglicky, souhvězdí latinsky. | Jména jmena-jazyky; věty ve Zdrojích přeložit. | hotovo (0c42fd2, b4f3b87), ověřit v D3 |
| 12 | drobná | 1 | „Kousky už čekají“ i při 0; „přibyly N“ ukazuje celý zásobník; rok „2 027“; „13 %“ v tr; detail oblohy se posouvá do stran; „brnqyyh · Barranquilla“; „88 souhvězdí Základního nebe“; hlášky visí přes další obrazovky; pomlčka místo ceny. | | hotovo (16b5550) |
| 13 | drobná | 3 | Hledání nenajde jména hvězd, roje bez kalendáře. | Ověřit, zda to zadání slibuje; když ne, opravit soupis. | otázka |
| 14 | drobná | 3 | Série po vynechaných dnech pokračuje. | Text hry to slibuje, chyba byla v soupisu S08. | hotovo (soupis) |
| 15 | – | 1 | Tereza při první návštěvě nenašla Oblohy. | Záměr (od 2. návštěvy). | otázka |
| 16 | vážná | 1 | 840 a 1024 px: boční list na mapě a ve výsledku překryje světlo, profil i menu, klepnutí na menu nic neudělá (S50, Fatma B). | Stejná rodina jako 9, opravit spolu. | hotovo (eb23eac) |
| 17 | drobná | 1 | tr hledání „Koç“ vrátí Coma Berenices, Beran až podle latinského jména. | Hledání musí brát domácí jména; ověřit po jmena-jazyky. | hotovo (0c42fd2), ověřit v D3 |
| 18 | drobná | 1 | Chybový blok při nenačtených datech je česky v jiném jazyce a přijde až po 15–20 s. | Jazyk opravit, čas nechat. | hotovo (5d432b5) |
| 19 | drobná | 1 | Kdo přeskočí kvíz, nedozví se, že ho jde vypnout v Nastavení. | | hotovo (1ee8079) |
| 20 | vážná | 1 | 200 %: „Kde jsou?“ a „Stačí“ se lámou po písmenech svisle přes půl oblohy. | S bodem 8. | hotovo (61bd421) |
| 21 | drobná | 1 | „7 h 60 min“ místo 8 h. | S bodem 12. | hotovo (16b5550) |
| 22 | drobná | 1 | Ořez „kousek …“ v záhlaví na 320 px a při 160 %. | S bodem 8. | hotovo (61bd421) |

## D2 (Kenji A, Dewi B, Lukas B), sestavení 73a3d7f

| # | Závažnost | Hráči | Co | Rozhodnutí vedoucí | Stav |
|---|---|---|---|---|---|
| 23 | drobná | Dewi B | id: „Foto malam“ píše „8 h“, čte se jako 8 dní; jednotka hodin je v kódu napevno (Fatma B totéž v tr). | Jednotku brát z jazyka. | hotovo (c8e85bb) |
| 24 | drobná | Dewi B | Zapnutí a vypnutí polohy telefonu přepíše ručně zvolenou jižní polokouli na sever. | Po vypnutí vrátit ruční volbu. | hotovo (ac4c0da) |
| 25 | drobná | Dewi B | 18 nedrží v indonéštině: chybový blok je anglicky a ukazuje výpis chyby. | Ověřit postup z dewi-b.md; výpis chyby do release nepatří. | hotovo (c8e85bb) |
| 26 | drobná | Dewi B | 22 nedrží: při 160 % (en) useknuté „piece 2 of…“; id na 412 px useknuté „Seluruh garis · tanpa …“. | | hotovo (ba2c722) |
| 27 | drobná | Dewi B | Pod výsledkem tahu stojí stejná věta dvakrát. | | hotovo (c8e85bb) |
| 28 | drobná | Dewi B | Od 600 px text vybízí k vytažení panelu výsledku, ale panel vytáhnout nejde. | Na boční list jiná věta. | hotovo (c8e85bb, e4d89e0) |
| 29 | drobná | Dewi B | id: „kousek“ třemi různými slovy. | Sjednotit. | hotovo (e4d89e0) |
| 30 | drobná, jednou | Dewi B | Filtr „Hotové“ po změně polokoule 2 ze 4; čísla světla po Jasné noci nesedí; „mulai hari ke-4“ dvakrát. | Nejdřív zopakovat. | hotovo (c8e85bb) |
| 31 | – | Dewi B | Zvuk i vibrace jsou od začátku zapnuté, vypínají se až na třetí krok (hraje vedle spícího dítěte). | Záměr, k rozhodnutí. | zamítnuto (Vojta 22. 12.: zůstane jen v Nastavení) |
| 32 | vážná | Lukas B | Karta píše „Tvůj rekord ★★★ 100 %“, i když souhvězdí bylo dokončené na 1★: rekord je nejlepší jediný kousek (hra.js 1345). | Mění význam rekordu. Doporučení: počítat celé souhvězdí. | hotovo (e1c42d5) |
| 33 | vážná pro Lukase | Lukas B | Odemčené souhvězdí s 1–2★ nejde zmapovat znovu, hra neřekne, co bylo nepřesné. Místo, kde by skončil. | Soupis F35 „zmapovat znovu lépe“ s tím počítá, hra to nabízí jen u zamčených. Doporučení: nabídnout „Zmapovat znovu“ bez světla u všech hotových. | hotovo (13dd493) |
| 34 | vážná | Lukas B | de: hledání „Sti“ nabízí české aliasy (Štít, Štír) a „Triangulo estival“. | Hledat jen v jazyce hráče, latinsky a podle zkratky. | hotovo (4c3c819) |
| 35 | drobná | Lukas B | 21 drží jen zčásti: Snímek noci má dlaždici „7 h“ a popisek „8 h 0 min“. | Stejné zaokrouhlení. | hotovo (c8e85bb) |
| 36 | drobná | Lukas B | Dlaždice Přesnost: získané hvězdy šedé. | Barva získaných ze Smaragdu. | hotovo (ba2c722) |
| 37 | drobná | Lukas B | Po ruční volbě polokoule text tvrdí „podle časové zóny telefonu“; hláška „50,1°“. | | hotovo (ac4c0da) |
| 38 | drobná | Lukas B | „Celý obrys · bez světla“ useknuté i na 430 px (de). Stejná rodina jako 26. | | hotovo (ba2c722) |
| 39 | drobná | Lukas B | Řádek Jasné noci schovaný za tlačítkem Dobrou noc; dlaždice +160, řádek +80. | | hotovo (c8e85bb) |
| 40 | drobná | Lukas B | Prázdný filtr „Rozdělaná“ píše „To tu nemám, zkus jiné jméno“; „2 Spieltag“; ve statistikách pro odeslání zbytky češtiny; M 56 prázdný rámeček místo fotky; šipka v menu přesahuje při 320 px/160 %. | M 56 bez fotky: rámeček nezobrazit. | hotovo (c8e85bb, ba62703, 7a35948, ba2c722) |
| 41 | jednou | Lukas B | 200 %: štítek „Karta odemčená“ přes nadpis (8 drží do 160 %). | Zopakovat. | hotovo (ba2c722) |
| 42 | drobná | překladatelka | hi: souhvězdí Indián má z Wikidat „हिन्दी तारामंडल“ (hindština), nejspíš chyba. ar: v detailu oblohy špatný tvar po malých číslech („5 شكلًا“). hi soukromi_3 tečky místo „।“. | Doložit a opravit. | hotovo (4c3c819, e4d89e0) |
| 43 | vážná | Kenji A | ja, 320 px, 160 %: nadpis mapy „次はどこへ?“ stojí svisle po jednom znaku (2×). Stejná rodina jako 8 a 20, jen na mapě. | Hlídat i ostatní nadpisy v ja, zh, ko, th. | hotovo (ba2c722) |
| 44 | drobná | Kenji A | 200 %: „Mira…“ v záhlaví, šipka „ほ/か3個“ na dva řádky; 360 px oříznutý název v záhlaví. | S 26 a 38. | hotovo (ba2c722) |
| 45 | drobná | Kenji A | M 24 v japonském atlasu anglicky. | Zkontrolovat všech 110 jmen ve 20 jazycích. | hotovo (7a35948) |
| 46 | drobná | Kenji A | Prach v mlhovině je ostrý obdélník. | Vzhled. | otázka |

## D3 (Tereza A, Fatma A, Dewi A), sestavení c2cf164

| # | Závažnost | Hráči | Co | Rozhodnutí vedoucí | Stav |
|---|---|---|---|---|---|
| 47 | drobná | Fatma A, Tereza A | 39 nedrží na 360×740: štítek „Jasná noc · +N světla navíc“ je schovaný pod tlačítky a list nejde posunout (2×). | | hotovo (db6eb66) |
| 48 | drobná | Fatma A, Dewi A | tr a id, seznam Slavných nocí: Zdroje a licence mají české věty („staženo“, „dílo vlády USA, volné“), detail téže oblohy je turecky. | Projít všechny seznamy zdrojů ve všech jazycích. | hotovo (062b9fd) |
| 49 | drobná | Fatma A | Moje noc a Slavné noci: záhlaví na 360 px usekne datum a čas. | Změřit i tyhle obrazovky ve 20 jazycích. | hotovo (da7ed86) |
| 50 | drobná | Fatma A | Atlas Messier píše u M 40 „otevřená hvězdokupa“, je to dvojhvězda. | Věcná chyba, projít druh u všech 110 (M 24, M 40, M 73). | hotovo (b2efb2c, 0cd3407) |
| 51 | drobná | Fatma A | Seznam nocí: štítek „Hraješ“ zúží text hrané noci asi na půlku. | | hotovo (da7ed86) |
| 52 | – | Fatma A | Moje noc: v bezplatné obloze nejde vybrat město, jen šířka. | Záměr? | otázka |
| 53 | vážná | Tereza A | Dlouhý kredit fotky vyčnívá z karty (Rajka i při 390 px a 100 %); při 160 % se karty posouvají do stran (cs, de, ru). | Změřit všech 88 karet a 110 Messierů ve 20 jazycích, stejný automat jako u bodu 43. | hotovo (b48336f) |
| 54 | vážná | Tereza A, Dewi A | Na šířku (844×390, 780×360, 640×360; kousek asi 27×53 px) je kousek tak malý, že se skoro nedá tahat. | Kousek má vyplnit volnou plochu; vzhled na výšku neměnit. | hotovo (0743071) |
| 55 | drobná, jednou | Tereza A | Režim Zen nechává ve výsledku čísla („4 z 8“, „50 % · +1“, „dnes ještě 3×“). | Zopakovat. | hotovo (db6eb66) |
| 56 | drobná | Tereza A | 160 %: nadpisy se lámou uprostřed slova (de, ru). | Dělit slovníkem prohlížeče nebo zmenšit. | hotovo (b48336f) |
| 57 | drobná, jednou | Tereza A | „Kopírovat kód“ bez potvrzení. | Zopakovat i s odmítnutou schránkou. | hotovo (db6eb66) |
| 58 | – | Tereza A | Soupis říká, že spojená část kousku po obnovení zmizí; od opravy 1 zůstává. | Chyba soupisu. | hotovo (soupis) |
| 59 | vážná | Dewi A | Mapa vyzve „vyber souhvězdí“, ale nenabídne žádné ani tlačítko Zmapovat, když z otevřené skupiny není nic výš než 10° (ráno, ruční šířka 5° j., 0°, 50° j.). Cesta zůstává přes denní souhvězdí a atlas. | Hráč nesmí zůstat bez volby: nabídnout nejbližší, které vyjde, s časem, nebo nejvyšší z otevřených. | hotovo (9af4253, b2efb2c) |
| 60 | vážná (ja, zh) | Dewi A | Atlas: názvy svisle po znaku při 320 px a 130–160 %, ko a th při 160 %. | Stejná příčina jako 43, dodělat atlas. | hotovo (b48336f) |
| 61 | drobná | Dewi A | 41 a 8 nedrží při 200 %: štítek „Karta odemčená“ přes nadpis. 43 nedrží při 200 % a 320 px (ja nadpis mapy svisle). | Smaragd: zlomy při 200 % se nechávají jako známé omezení, překryv ale opravit. | hotovo (b48336f) |
| 62 | drobná | Dewi A | „Ukázat na obloze“ nechá Andromedu z půlky mimo obraz. | | hotovo (db6eb66) |
| 63 | drobná | Dewi A | Po dílčím kousku nápověda slibuje sdílení, které v panelu není. | | hotovo (db6eb66, b2efb2c) |
| 64 | drobná | Dewi A | Rovník se píše „0° severní šířky“. | „Rovník“. | hotovo (9954068, b2efb2c) |
| 65 | – | Dewi A | Karta čínské oblohy (ukázka) má příběh anglicky. | Známé: příběhy placených obloh jen cs a en. | schváleno (Vojta 22. 12.), ut12-o2; 65 zvlášť pribehy-jazyky |
| 66 | vážná? | vývojářka | První kousek Hydry má jen asi 6×10 px, i na výšku, protože celé souhvězdí zůstává v záběru (Vojta 19. 12.). | Ověřit v D4, jak se kreslí (přiblížení prsty?). Potom otázka. | schváleno a) (Vojta 22. 12.: „Přiblížit samo… nějakou hezkou animaci“), položka drobne-kousky; hotovo (d40bf3c) |
| 67 | drobná | vývojářka | Hláška „Všechno z otevřených skupin máš zmapované“ visí i přes další obrazovky. | Stejné pravidlo jako 12. | hotovo (8964f31, 347fe7d) |

## D4 (Jaroslav A, Kenji B, Lukas A), sestavení db6eb66

| # | Závažnost | Hráči | Co | Rozhodnutí vedoucí | Stav |
|---|---|---|---|---|---|
| 68 | drobná | Kenji B | 70° s. š. v červnu: „nesetmí se“, ale dlaždice mapy píšou časy viditelnosti (2×). | | hotovo (e4d9a2f, 347fe7d) |
| 69 | drobná | Kenji B | Atlas nabízí zvěrokruh „za 50 světla“ bez podmínky, obchod žádá 3 hotová souhvězdí (2×). | Atlas řekne i podmínku. | hotovo (f1149e8) |
| 70 | drobná | Kenji B | Po řetězu „další kousek“ mapa nezůstane na zmapovaném souhvězdí. | Zopakovat na čistém stavu. | hotovo (24f854d; zopakováno) |
| 71 | drobná, jednou | Kenji B | Zen po Jasné noci ukáže „+119“. | S 55. | hotovo (16275ea) |
| 72 | drobná, jednou | Kenji B | Filtr „Rozdělaná“ prázdný, i když byl Perseus zpola hotový. | Zopakovat. | hotovo (deeb53e; zopakováno po „Začít s mou oblohou“) |
| 73 | drobná | Kenji B | ja: název obchodu „ひかりで“ zní useknutě, dvě slova pro „kousek“; web na Androidu píše „App Storeでの“ u nákupu. | Obchod podle platformy ve všech jazycích. | hotovo (c30250d) |
| 74 | – | Kenji B | S48 v soupisu je zastaralý, názvy obloh jsou přeložené. | | hotovo (soupis) |
| 75 | drobná | Lukas A | de: popis oblohy Ptolemaios v seznamu končí uprostřed, „… im Almagest (2.“. Zkracuje se nejspíš na první tečce, „2. Jh.“. | Projít všechny popisy ve 20 jazycích. | hotovo (c30250d) |
| 76 | drobná, jednou | Lukas A | Popisek „Jungfrau“ na mapě uříznutý pravým okrajem při 360 px. | Popisky u kraje posunout dovnitř. | hotovo (7c5587e; zopakováno na přiblížené mapě) |
| 77 | drobná | Jaroslav A | „Celý obrys · bez svět…“ useknuté na 390 px (cs): 26/38 zčásti nedrží, automat ho minul. | Doplnit stav do automatu (denní souhvězdí, ukázka, Zmapovat znovu). | hotovo (403fd34, automat 7b6f027) |
| 78 | drobná | Jaroslav A | „↑ 1 další“, i když je vidět všech 5 hvězd Kasiopeje (640×360). | | hotovo (d1e4f78, 347fe7d) |
| 79 | drobná | Jaroslav A | 200 %: název useknutý na prvním tahu, hláška po reklamě přes dlaždici, popisky na mapě se překrývají. | Popisky na mapě řídit. | hotovo (403fd34, 16275ea, 7c5587e) |
| 80 | drobná | Jaroslav A | Web a Android píšou v detailu oblohy „nákup přes App Store“. | S 73. | hotovo (c30250d) |
| 81 | drobná | Jaroslav A | Pod chybou „Hra se nespustila“ dál svítí „Načítám oblohu“. | | hotovo (c900e85) |

## Ověření závěrečných oprav (nezávislý hráč, ad85cbc): do TestFlightu ano

| # | Závažnost | Hráči | Co | Rozhodnutí vedoucí | Stav |
|---|---|---|---|---|---|
| 82 | drobná | ověření | „Rozkreslená“ prázdná při rozdělaném prvním kousku (zbytek 72). | | hotovo (e3057ec) |
| 83 | drobná | ověření | „★★☆ 90 %“: procenta zaokrouhlená přes práh tří hvězd. | Procenta dolů. | hotovo (e3057ec) |
| 84 | drobná | ověření | Hláška o kvízu překryje nápovědu nového stupně; „Všechno z otevřených skupin…“ v Za světlo zakryje tlačítko, dokud nezmizí. | Po TestFlightu s drobnými kousky. | hotovo (d40bf3c) |
| 85 | – | ověření | Vícekouskové souhvězdí: výsledek ukáže ★★★ za poslední kousek, karta hned potom ★★ za celek. | Doporučení: při dokončení ukázat i celek. Mění výsledek, otázka po TestFlightu. | schváleno: jen za celek (Vojta 22. 12.), navrhy/hvezdicky-za-celek.md; hotovo (2cf0e08) |
| 86 | drobná | vývojářka | Výsledek německy na 320 px: nadpis „Fertig: Fuhrmann“ se překrývá se štítkem „Steckbrief freigeschaltet“. | Starší vada, plán dolad-po-prevozu. | hotovo (981b92e), štítek jde pod nadpis |
| 87 | ověřit | vývojářka | Android: systémové gesto zpět může přerušit tah u kraje displeje (setSystemGestureExclusionRects je nativní změna). | Zkusit na telefonu, sloučit s další nativní změnou. | telefon |
