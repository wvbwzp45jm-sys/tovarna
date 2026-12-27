# Mirasky: Cesty po nebi (27. 12. 2026)
Vojta 27. 12. v Domově: „Ano, až po Zimním nebi a novém kvízu“. Obojí je v main od 25. 12., může se stavět. Přepínač `CESTY`, zatím jen testeři, obchodní verze ho nenese.
Podklad: `~/kod/vyzkum/prilezitosti/cesty-po-nebi/` (README.md pravidla, zdroj.html hratelná zkouška, ukoly.json, cesty.jpg). Pravidla hvězd (3★, 2★, 1★), nápověda po omylu a „pustit do prázdna nic nestojí“ platí odtud. Tady je jen to, co je pro hru jinak.

1. **Doma u stolu.** Žádný text neposílá hráče ven a nic není podmíněné pohledem na skutečnou oblohu.
2. **Obtížnost roste sama:** se šipkou → bez šipky → delší cesty. Hráč nic nepřepíná. Další stupeň po třech cestách aspoň za 2★. Cesta za 3★ se příště ukáže na pootočeném nebi a bez šipky; delší cesty (šestiúhelník) se pootočí nejdřív napotřetí.
3. **Kde je:** nejvýš jedna nová cesta denně, po hotovém souhvězdí na výsledku nebo jako řádek v „Kam teď?“, nikdy obojí naráz. Nahoře na mapě zůstává jen jedna věc. Nejdřív od třetí návštěvy. Používá jen hvězdy souhvězdí, která hráč už má.
4. **Odměna:** jen hvězdy cesty a rozsvícené souhvězdí, žádné světlo. Ceny, rozvrh ani opakování se nemění.
5. **Cesty:** asi 25, sever i jih (Jižní kříž → jižní pól). Skript u každé spočítá odchylku směru z katalogu hry, nad 15° cesta neprojde. Oblouk oje → Arcturus je křivka, označit. Zimní šestiúhelník při pootočení nesmí chytat Canopus. Text je jedna krátká věta.
6. **Obrazovka jen s nezbytným:** úkol jednou větou, nebe, po trefě jméno, hvězdy a jedna věta. Odejít jde kdykoli.
7. **Bez kreslení:** čtečka a klávesnice vybírají ze tří hvězd, hodnocení stejné. Při písmu 200 % se před kreslením nesmí rolovat.
8. **Technika:** líný soubor `cesty.js` s vlastními texty (vzor `hvezda.js`, `kvizhra.js`), hra.js má strop 280 kB a je skoro plný, nesmí se zvednout. Kreslení a chytání hvězd z toho, co hra už má. Texty ve 20 jazycích. Žádný nativní soubor ani balíček. Uložená hra beze ztráty, s vypnutým přepínačem hra přesně jako dnes (test).
