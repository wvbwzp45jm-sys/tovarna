# Mirasky: nové funkce (25. 12. 2026)
Návrhy Výzkumu: ~/kod/vyzkum/prilezitosti/kola-appek/2026-12-25/MIRASKY.md, obrázek ~/minie/data/hlaseni/mirasky-navrhy.jpg.
Vojta 25. 12. (přes Minii): „A továrně nezadávej tyhle ty věci, když to půjde ven, nebo když mají ten uživatel ven. To si necháme, až když to bude úspěšné. Teď spíš řešíme, aby to hráli doma.“

**Pravidlo pro všechno další:** texty ani odměny hráče neposílají ven a nic není podmíněné pohledem na skutečnou oblohu. Údaj „Kdy je vidět“ na kartě zůstává.

Pořadí: 5, pak 2, pak 3. Každé za vlastním přepínačem v hra/vydani.js, zapnuté testerům.

## 5 Nejdřív kreslit
Po otevření nové návštěvy se hned kreslí nebo vybírá souhvězdí. Kvíz se nabídne až na výsledku prvního hotového souhvězdí (nebo kousku) té návštěvy: vedlejší tlačítko „Tři rychlé otázky“, hlavní zůstává další souhvězdí. Kdo ho nechce, nic neztratí a nic mu nevyskočí. Odměna a pravidla kvízu (jednou za den atd.) se nemění. Když není co kreslit, nabídne se kvíz na mapě, aby nezmizel. Na výsledku nejvýš jedno zelené tlačítko a ne víc řádků nabídek než dnes (Okolí, Zaostři, Jasná noc: rozhodni pořadí, co se nevejde, počká).

## 2 Kde je na nebi?
Nová otázka v kvízu (v hra/kviz.js je pro ni připravené místo, otázka C). Jen hvězdy bez čar, „Kde je Orion?“, hráč ťukne na místo. Ptá se jen na souhvězdí, která už zmapoval. Výřez nesmí odpověď prozradit středem ani natočením; ve výřezu je víc souhvězdí. Trefa má rozumnou toleranci pro prst. Po odpovědi se správné souhvězdí obtáhne a rozsvítí. Správně = věta jen „Správně.“, žádné „Takhle vypadá venku“. Špatně = laskavá věta a ukázat, kde je; nic se nebere. Čtečka a klávesnice dostanou místo ní dnešní otázku. Omezený pohyb bez animace. Platí i jižní nebe a jiné oblohy, kde to dává smysl.

## 3 Zimní nebe
Šest jasných souhvězdí ročního období složí společný obraz. Počítají se i dvě hvězdičky. Podle nebe hráče (na jihu jiná šestice i období). Bez světla navíc, odměnou je obraz. Zadání se upřesní po 5 a 2.

## Nestavět
1 Viděno venku (až po úspěchu hry). 4 Cesty po nebi (zkoušku má Výzkum, ~/minie/data/hlaseni/mirasky-cesty.html, do hry až podle Vojty).
