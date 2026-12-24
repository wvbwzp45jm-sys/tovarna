# Mirasky 24. 12., balík A2: bez dalekohledu, spodní ovládání, ceny ve zkušební verzi

Zdroj: ZIVE-ZADANI.md (8631be2) a Vojta 24. 12. přes Minii. Hned po balíku A, před stupni obtížnosti. Dva commity.

## 1. Dalekohled ze hry pryč, dole jen „Celé souhvězdí“
- Vzhled a chování: `navrhy/spodni-ovladani.md`, ale **bez dalekohledu**: kapsle má jen tlačítko „Celé souhvězdí“ (kruh 64 px) a je vidět jen po hráčově posunu, přiblížení nebo otočení. Jinak dole nic. „Kde jsou?“ končí (klíč `kde_jsou` zrušit, nový `cele_souhvezdi` do 20 jazyků).
- Dalekohled nejde zapnout ani vidět v žádném stupni ani za mlhy. Vojta pro něj vymyslí novou funkci, proto **uschovat, ne zahodit**: kreslení, ikona a texty mimo sestavení do `~/kod/mirasky/odlozene/dalekohled/` s krátkým README (odkud to je, jak to vrátit, poslední commit s ním). Do balíčku appky se to nesmí dostat, test na to.
- Projít všechny texty, nápovědy, „Jak hrát“, nabídku za světlo, statistiky, obchod a popis pro App Store: na dalekohled nikde neodkazovat. Výjimka jen věta o vráceném světle a věty na kartách o skutečném dalekohledu na nebi (triedr u mlhovin apod.), ty zůstávají.
- Noční fotka hvězd zůstává.

## 2. Ceny ve zkušební verzi
- TestFlight je sestavení debug. Dnes je cena vidět jen se zapnutým `flagy.nakupAtrapa`. Nově je atrapa ve zkušebním sestavení zapnutá sama, vypne ji jen výslovné `false` z přepínače v Developeru (`nakupAtrapa !== false`). Pravidlo mít na jednom místě: čte ho `hra/obchod.js`, `hra/vyvojar.js` i `hra/hra.js`.
- V Oblohách i v Detailu balíčku viditelně: „Zkušební verze: ceny jsou jen na ukázku, nic se neplatí.“ (20 jazyků). Prvky ze Smaragdu, nic nového.
- „Koupit“ oblohu odemkne zdarma, hned se dá hrát a zůstane po novém spuštění. Platí i pro Celé nebe.
- Balíček, který čeká (`ceka`), zůstává neprodejný.
- **Ostrá verze:** nic z toho. Test na release: žádná cena z indexu, žádná věta, koupě nic neodemkne, obloha „koupená“ ve zkušební verzi se v ostré nepočítá, i když je v uložení nebo v přenosovém kódu, a hra přitom nespadne a postup na té obloze neztratí.
- Skutečný obchod nenapojovat, žádná ID produktů.
- Známá mez: ceny jsou v dolarech z indexu, skutečné částky dá až obchod.
