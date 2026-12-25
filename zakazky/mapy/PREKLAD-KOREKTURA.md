# Korektura překladů Mapema (25. 12. 2026)
Složka `~/kod/mapy-preklady`, větev preklady. Překládal slabší model; v předchozích jazycích měl v každém 9 až 18 věcných chyb a přes sto neobratností. Pravidla v `PREKLAD.md` a `PREKLAD-ZADANI.md` (oslovení, délky).

Předloha: `app/texty/en.json`, `app/karty-texty/en.json` a anglické i české `veta`, `kusy` (jmeno, pomucka) a části v `data/evropa/obsah.json` a `data/obsah.json`.

Přečti KAŽDÝ řetězec v `app/texty/<j>.json`, `app/karty-texty/<j>.json` a v `data/jazyky/<j>.json` oddíly vety, kusy, casti vedle předlohy, po dávkách, ne jen skriptem. Oprav přímo v souborech:
1. **Věcné chyby:** směr, pořadí, místo, počet. Nejdůležitější, pomůcka vede ruku.
2. Gramatiku, shodu, překlepy, anglicismy, doslovnosti, slovosled. Má to znít jako od rodilého mluvčího, krátce a hravě.
3. Jednotné oslovení a stejné slovo pro stejnou věc (kus, tah, inkoust, blednout, hvězda, karta, atlas, mapa).
4. Jména míst ve větách stejná jako v oddílech `tvary` a `mesta`; ty NEMĚŇ, podezřelá jen vypiš. Ostatní místa v podobě v jazyce běžné.

Dodrž: zástupné symboly {…}, klíče, tvary počtu, pomůcka do 90 znaků, jméno kusu do 40, tlačítka krátká. Na cizí jazyky nesahej, nic necommituj, testy ani kód neměň. Na konec `node --test testy/jazyky_test.mjs`; známý je jen pád „jména od Výzkumu“ (existuje fr.json).

Zpráva nejvýš 15 řádků: kolik opraveno v jazyce, kolik z toho věcných (3 příklady před a po), podezřelá jména, nejistoty, a výslovně, jestli jsi přečetl opravdu všechno.
