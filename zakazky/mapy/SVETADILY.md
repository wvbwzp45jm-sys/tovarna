# Mapemo: další světadíly (zadání 26. 12. 2026, Minie)
Data (jen čtení): ~/kod/vyzkum/prilezitosti/slepe-mapy/svetadily/README.md, jizni-amerika/ (11), severni-amerika/ (14, od 522ae50). Hranice: ../hranice/ROZHODNUTI-HRANIC.md. Afrika přijde dnes ve stejném tvaru, po částech: přidání dalšího světadílu smí stát jen složku dat a jeden řádek v seznamu.

## Pravidla (rozhodla Továrna podle pokynu Minie a Vojtova směru „tvůj světadíl zdarma“)
1. Přepínač DALSI_SVETADILY = false v prepinace.js. Testeři ho mají zapnutý (Developer panel ho umí vypnout, platí po restartu), ostré sestavení data ani kód nenese. Vypnuto = hra jako dnes.
2. Domácí světadíl = světadíl prvního tvaru hráče, u nového podle regionu telefonu. Je otevřený. Nové tvary z ostatních světadílů jsou zamčené. **Co je otevřené dnes (všech 63 tvarů), zůstává otevřené všem**, a co hráč nakreslil, mu zůstává vždy. Jediné místo pro zámek je dál zamky.js.
3. Zamčené je v atlasu vidět jen klidně: skupina světadílu s počtem a větou „Další světadíl. Zatím zamčený.“ Žádná cena, nákup, odpočet, reklama ani slib, kdy se otevře. Do nabídek, hádání, plánu a první návštěvy zamčené nesmí. Developer umí otevřít všechny.
4. Start: strop 1150 kB se nezvedá. Domácí světadíl hráče z Ameriky se načte před prvním tvarem, ostatní až po startu. Když se data nenačtou, hra běží jako dnes a rozdělaná ani uložená kresba se nezahodí.
5. Tvary s `ceka: true` se smějí hrát, až když umí hra **čárkovaný úsek**: na papíře i ve výsledku čárkovaně, s krátkým popiskem ze spory.json na výsledku, a do hodnocení (kusy, celkem, hvězdy) se nepočítá, ať hráč jede kudykoli nebo ho vynechá. Tah přes něj ale obrys normálně spojí.
6. Region US patří USA, u Mississippi ho odeber. Brazílie, Mexiko a Kuba jsou ve staré sadě, dostanou nové sousedy do „blizko“. „blizko“ na tvar, který není načtený nebo je zamčený, se tiše vynechá.
7. Grónsko se nikde nenazve státem ani nezapočítá mezi státy.
8. Úzká místa (Chile, záliv Nicoya, zátoka Samaná): projet simulovaným prstem se šumem (3, 6 a 10 jednotek) a šířkou papíru na 320 px; co nejde rozumně obkreslit, zůstane `ceka` a napsat proč.
9. Nové země zatím nemají karty ani města: nikde prázdné tlačítko, nula ani „0 z 0“. Mapa Evropy v atlasu zůstává, ostatní světadíly jako listy.

## Přepínání map v atlasu (Minie, 26. 12.)
Musí být hotové před zapnutím pro hráče, sloučení pro testery nezdržuje. Klepnutí na název světadílu pod mapou otevře seznam světadílů (list ze Smaragdu, s viditelnou šipkou u názvu). Otevřený přepne mapu, počet, „Celá …“ i Sdílet; zamčený je v seznamu se zámkem a počtem tvarů, mapa se neotevře. Volba se pamatuje, výchozí je domov. Po nakreslení země z jiného světadílu atlas ukáže její mapu. Data mapy se načtou až při přepnutí, chyba načtení nechá dnešní mapu. Kdo má otevřený jen jeden světadíl, seznam vidí taky.

## Izrael, Palestina, Sýrie (Výzkum 2008d71, 26. 12.)
Hranice jsou z vrstvy sporných území Natural Earth podle postoje EU. Převzít znovu svetadily/asie (tvary, obsah, obrysy, carkovane, sporne), vyprázdnit VYPNUTE a hlídání testem otočit, mapy Asie a Afriky vygenerovat znovu i s nimi, stejně i ostrovní varianty map. „Palestina“ bez slova stát. Ejn Gev a Latrun v textech nezmiňovat (asie/SPORY.md). Udělat až po sloučení ostrovních států, obě práce mění mapu Asie.
