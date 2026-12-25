# Mapemo: opravy po prvních čtyřech umělých hráčích (25. 12. 2026)
Snímky `~/minie/data/hlaseni/mapemo-hraci/`. Pracuj v `~/kod/mapy-spojeni`, větev spojeni. Pravidla v `DALSI-2512.md` („Pravidla pro všechny části“). Start má 1145 z 1150 kB: přidej co nejmíň.

**Už opravené (nesahat):** úvodní výběr zůstával do dalších dnů; anglická věta „Czechia just get a quick refresh“.

## Opravit před main
1. **Nesplněný slib nové země (Jaroslav, vážné).** Den 1 slíbí „Zítra přidáš Slovensko“. Den 2 po opakování to slíbí znovu, den 3 a 5 karta Dnes nabízí jen Česko, které minule nesedělo. Pravidlo: slib „Zítra přidáš X“ smí zaznít jen v den, kdy hráč už novou zemi přidal, nebo první den. Když ji dnes ještě nepřidal a přidat jde, je na konci dne hlavní tlačítko „Přidat X“ a věta to neodkládá. I po slabém výsledku je nová země na titulní obrazovce atlasu na dosah, ale NE jako druhé tlačítko v kartě Dnes (Smaragd: jedna akce na kartu). Dej ji do vlastní karty hned pod Dnes, ze stávajících komponent. Na obrazovce je jen jedno zelené tlačítko (.hlavni): má ho Dnes, a jen když v Dnes akce není, nová země. Strop nových zemí za den a pravidlo tří tvarů čekajících na kreslení zpaměti nech být; když blokují, slib nezazní. Rozvrh opakování se nemění.
2. **Pořadí tlačítek na výsledku.** Hlavní (zelené) je vždy vpravo a na stejném místě, vedlejší vlevo. Dnes je jednou „Procvičit ten kus | Další“, jindy „Další | Procvičit“. Která akce je hlavní, neměň.
3. **Písmo 200 %, výsledek prvního kreslení:** řádek „Karta je odemčená: …“ je celý schovaný pod pevnými tlačítky. Ať je bez posunu vidět aspoň jeho začátek, nebo při velkém písmu tlačítka nestojí pevně.
4. **Jeden kus, výsledek:** malá mapka zakrývá jméno souseda („POLS“). Jméno pod mapkou nekreslit, nebo ho posunout.

## Texty
Nové klíče jen když to jinak nejde; potom do všech 20 jazyků (`app/texty/<j>.json`), ostatní jazyky podle slovníku, který už používají. Test jazyků to hlídá.

## Ověření
Test pěti dnů hráče se slabými výsledky (Jaroslav: 40 až 60 % pokaždé): do 3. dne má druhou zemi a slib se nikdy nezopakuje bez splnění. Prohlížeč 390 × 844 a písmo 200 % (`html{font-size:200%}`). Postup z TestFlightu beze změny (`testy/ulozeni_testflight.json`). Celé `bash testy/vse.sh`, přečíst CELÝ výpis. Commity česky, bez pushe.

## Jen zapsat, neopravovat
Ovál zpaměti odemkne kartu; první výsledek neukáže hvězdy; „Vrátí se zítra“ na kartě není jasné; „Jeden kus“ má o hodně lepší km, ale míň hvězd; „Jiný světadíl“ skočí doprostřed atlasu; Japonsko a velké země chybí (čeká na světadíly od Výzkumu); „dnes bez čáry“ a „čerstvý inkoust“ byly pro Jaroslava hádanka.

## Potom, mimo verzi z 25. 12. (Design, `~/minie/data/hlaseni/smaragd-obe-hry-2026-12-25.md`)
A1 až A4 podle seznamu. A5 upravené: rozkreslený tvar z dneška = jen „Dokreslit“; rozkreslený z dřívějška = jen „Zopakovat“ a dokreslit jde z tvaru v atlasu, aby odložená kresba neblokovala opakování. Na kartě toho tvaru je pak hlavní tlačítko „Dokreslit“, ne „Kreslit“ (Design souhlasí, 25. 12.).
