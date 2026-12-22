# Jaroslav B (70, Android 390, písmo 200 %, třes, nedůvěra)

Sestavení 35d588b, release port 18802, atrapa 18902, cs. Písmo 200 % simulováno vloženým stylem. Tahy a podržení syntetickými událostmi. Snímky: `../snimky/jaroslav-b/`.
Po zhuštění kontextu je rozlišení „našel“ (část A) sestavené ze snímků a poznámek; sporné položky mají „ne“.

## Část A, po krocích
0. Pozn.: skok hvězd v kroku 2 vyvolal `resize` od zkušebního nástroje při doteku; jestli ho vyvolá dotek na telefonu, je neověřeno (jen telefon).
1. Start: rovnou tah Kasiopeja. Nahoře „Kasio… kousek …“, nevím, co hraju (snímek 01, 20). Nápověda leží přes hvězdu (02).
2. První tah od hvězdy: hvězdy po doteku uskočí asi o 144 px, nic se neuloží a čára zůstane viset (03, 04, 21). Dvakrát netrefil, to je jeho práh odchodu. Dál jako kontrola.
3. Výsledek: štítek „Karta odemčená“ přes nadpis (05); „přesnost“ useknutá (06, 23). Dobrou noc a sdílení jsou až po tažení nahoru, o tom netuší.
4. Mapa: list sbalený, vidět jen useknuté „Kam“ a žádné tlačítko (07). Druhé místo, kde by skončil. Číslo se hvězdou nahoře pochopil až z „+99 světla“.
5. 2. a 3. návštěva: minimapa přes uvítání (08), souhlas s reklamou obsahuje text pro vývojáře (13), kvíz jasný.
6. Cíl „co se dá koupit“: Oblohy a detaily srozumitelné („Světlo se za peníze koupit nedá“ uklidní). Cena „–“ a „Cenu teď nejde načíst“, neaktivní „Koupit za –“ vypadá klepnutelně (10). Stránka jde posouvat do stran (09). „Ukázka“ nevypadá jako tlačítko (12). Moje noc: z popisu pochopil, co dělá.

Skončil by (pokud skok nastane i na telefonu): u prvního tahu, jinak u sbalené mapy. Vrátil by se: spíš ne bez pomoci vnučky.
Pomáhá mu: podržení hvězdy, velká hlavní tlačítka, žádná reklama před souhlasem.
Cíle: změřené hlavní cíle jsou aspoň 44 px (avatary 44,6 px s mezerou 8 px; přepínače mají klepnutelný celý řádek). Nález pod 44 px nemám.

## Chyby
| položka | co se stalo | jak zopakovat | závažnost | důkaz |
|---|---|---|---|---|
| F01/F02 | Upřesněno: hvězdy rozdělaného tahu uskočí dolů asi o 140 px (horní hvězda y 156→296) po jakékoli události `resize` okna, pak tah po starých místech selže a zůstane zubatá čára | otevřít kousek, vyvolat `resize` (otočení, rozdělená obrazovka, klávesnice, lišta prohlížeče), táhnout; stejně při 100, 130, 160 i 200 % | vážná (blokuje, jen když přijde během prvního kousku) | 03, 04, 21, 37, 38 |
| O42 | „Možnosti reklam“ vyšší než obraz, bez posunu; Odmítnout vše nedosažitelné | návštěva 2, Spravovat možnosti | vážná | 17 |
| S39 | Useknuté (nečitelné) uložení: tiše nová hra, záloha se nepoužije, žádné hlášení | do `sit:mirasky:postup` dát `{xx`, záloha platná (2×) | vážná (v praxi vzácné; další uložení zálohu přepíše, odvozeno z kódu) | 25 |
| S12, S05 | „zbytek počká“, ale částečný kousek se neuloží; totéž po 15+ min. Komentář v kódu (Vojta 19. 12.) říká, že je to záměr: rozhodnout text nebo soupis | Stačí po 2 hvězdách | vážná | stav uložení |
| O01/O02 | Název souhvězdí v záhlaví useknutý na pár písmen | každý tah při 200 % | vážná | 01, 20 |
| F08, O03, F64 | Nápovědy a texty leží přes hvězdy, minimapu, +/- a tlačítko Dalekohled | tah, ukázka, Zmapovat znovu | vážná | 02, 08, 11, 19, 28 |
| O09 | „Karta odemčená“ přes nadpis výsledku | dokončit souhvězdí | vážná | 05 |
| O41 | Na webu text „Tady se v appce ukáže formulář Googlu… Zástupce…“, proti textu v Soukromí | návštěva 2 | vážná | 13 |
| O12 | Sbalená mapa ukazuje jen useknuté „Kam“ | Dobrou noc / Ukázat na obloze | vážná | 07 |
| S51, S50 | Na šířku hlavní tlačítko mimo obraz a list překrývá lištu s menu (nejde klepnout) | 844×390, 840×700, 1024×768; 600×900 v pořádku | vážná | 26 |
| O44 | Hláška drží do klepnutí, jde s hráčem na další obrazovky a zakrývá obsah | Sdílet, Napsat, Za světlo | drobná | 15, 18, 24 |
| O24-O27 | Detail oblohy se posouvá do stran (dlouhé adresy) | Oblohy, detail | drobná | 09 |
| O27 | Ve zdrojích vývojářské „overeni.py → overeni.json“ | Slavné noci, detail | drobná | text stránky |
| F44, F12, O20, F46 | Useknuté: Jasná noc „navíc“, „přesnost“, „zmapov…“, „Série: 1“ | 200 % | drobná | 22, 23, 27 |
| F11 (tlačítka tahu) | „Kde jsou?“ a „Stačí“ se zalomí po písmenech svisle, řada 317 px přes půl oblohy | 200 %, kousek od 4. stupně, po tahu | vážná | 29 |
| O08 | „7 h 60 min“ místo 8 h | vyvolání snímku | drobná | 30 |
| S44 | Záhlaví ořízne „kousek …“ / „Celý obrys · bez sv…“ | 320 px, nebo 390 px a 160 % ve hře | drobná | snímek obrazovky |
| F52 | Jména hvězd hledání nenajde | atlas, „Vega“ | drobná | text |
| F54 | Roje bez seznamu s daty | atlas dole | drobná | text |
| F38 | Ukázat na obloze u hotového Berana: mapa bez něj, bez vysvětlení | karta, Ukázat | drobná | 16 |
| F95 | „Soubor se stáhl. Pošli ho tomu, kdo ti hru dal.“ v release | Poslat statistiky | drobná | text |
| S37 | Offline Oblohy prázdné bez vysvětlení (i bezplatná Čínská) | offline, Oblohy | drobná (jednou, offline simulací) | text |
| O10 | Chybový blok až po cca 20 s „Načítám oblohu“ | blokovat data.json | drobná (jednou) | text |

## Záměr nebo vzhled (názor persony)
- „Ukázka: …“, „Spravovat možnosti“, „Jasná noc ×2“, „Rovnou hrát“ vypadají jako text, ne jako tlačítka.
- Po výsledku bez hvězdiček není vidět jiná cesta než „Zmapovat znovu“. Podržení dá 0 hvězdiček a kartu neodemkne, text to u podržení neříká.
- Z tahu se na mapu a Oblohy jde jen oklikou přes Menu, Souhvězdí, Zpět.
- „Dnešní obloha (IAU)“, „K0-IIIa“, „13 % · +1“, „1 z 8“ nechápe.
- Vývojářské menu si v release otevře kdokoli 7 klepnutími na verzi (soupis to tak popisuje).

## Skok hvězd (přesně)
- Žádný prvek nemění výšku a dotek sám nic neposune; tah bez `resize` při 200 % projde (Kasiopeja dokončena, +95).
- Posun dělá obsluha `resize` v `hra.js` (řádek 181): volá `vycentruj()`, které dá těžiště kousku do 2/3 výšky, ale první zarámování v `pripravTah()` ho nevolá (komentář „Vojta 19. 12.“). Proto se po `resize` obloha posune a nápověda přeskočí nahoru.
- 130 a 160 % nastavené ve hře i 100 %: totéž. Dřívější tvrzení „při 100 % ne“ bylo chybné (čtení nepřekresleného plátna).

## Dojezd (atrapa, připravené stavy, většinou bez vloženého 200 %)
- Důkazy v JSON z dojezdu jsou na připraveném stavu, i když to u řádku není napsané.
- Recepty: `../STAVY.md`.
- Série (S08): po pauze se nenuluje, jen nepřičte; v kódu je to záměr („série jen roste“), soupis říká „začne znovu“: upravit soupis, nebo hru.
- Neověřeno zůstává mimo T: F07 (30s strop tahu ve skrytém panelu neběží), F34 a F35 (nepodařilo se připravit opakované zmapování).
- Meze: Jasná noc, upozornění, reklama, sdílení, schránka, offline, chybějící překlad a omezení pohybu jsou zkoušené s atrapou nebo podvrženým rozhraním prohlížeče.
