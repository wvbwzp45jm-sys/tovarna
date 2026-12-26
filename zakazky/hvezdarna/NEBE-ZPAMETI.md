# Celé nebe zpaměti (Mirasky, zadání 26. 12. 2026)
Podklad: ~/kod/vyzkum/prilezitosti/kola-appek/2026-12-25-kolo2/MIRASKY.md bod 4 a mirasky-navrhy-2.jpg (čtvrtý sloupec, Vojta schválil). Vzor hraní: jedno souhvězdí za druhým na jedno prázdné nebe, bez času a bez trestu.

## Hra
1. Hráč dostane kus nebe jen s hvězdami: bez čar, bez jmen, bez zvýrazněných cílů. Karta dole: „Zpaměti: 4 souhvězdí“, „Tady jich znáš ještě pět. Nic se nepočítá na čas a kdykoli jde skončit.“, tlačítka „Ukaž mi další hvězdu“ a „Pro dnešek stačí“.
2. Táhne prstem od hvězdy ke hvězdě v pořadí, jaké chce, a začne kterýmkoli souhvězdím. Hra pozná, kterou správnou čáru nakreslil, a ta zůstane. Čára, která do žádného obrazce nepatří, jen tiše zmizí: žádný křížek, červená, ztráta ani počítání chyb.
3. Celý obrazec se rozsvítí, dostane jméno a karta se aktualizuje. Pak se pokračuje dál, nebe se posouvá prstem jako mapa.
4. „Ukaž mi další hvězdu“ rozsvítí jednu hvězdu: pokračování rozkresleného obrazce, jinak první hvězdu nejbližšího známého. Jde to kolikrát chce, nic to nestojí a nikde se to nevyčítá.
5. „Pro dnešek stačí“ kdykoli. Závěr ukáže celé nakreslené nebe a jednu větu („Zpaměti jsi nakreslil/a…“ bez rodu: „Dnes zpaměti: Orion, Býk, Vozka“). Žádné procento, známka ani řada dní.
6. Hrají se jen souhvězdí, která hráč už celá nakreslil, a právě na jeho zapnuté obloze. Vstup se ukáže od pěti takových, která leží na sousedním kusu nebe.
7. Příště může pokračovat od prázdna. Nejlepší dosavadní počet se jen tiše pamatuje: „Nejvíc zatím: 6“. Rozehrané se po zavření appky neztratí.

## Pravidla
- Světlo nedává (jinak by se to hrálo kvůli světlu) a do opakování ani do postupu souhvězdí nic nezapisuje. Pole, která to ukládá, jsou jen v meta.zpameti.
- Vstup jeden: na mapě vedle „Je čas zopakovat“, tichý řádek. Žádné upozornění, žádné vyskakování.
- Přepínač NEBE_ZPAMETI = false ve vydani.js, zapnuté jen ve zkušebním sestavení, Developer to umí vypnout. Vypnuté = hra jako dnes.
- Neposílá ven, nic neodchází z telefonu, žádný čas.
- Čáry podle dat hry (stejné varianty obrazců, jaké hráč kreslil). Dvě souhvězdí se společnou hvězdou se nesmějí plést.
- Čtečka a klávesnice: „Ukaž mi další hvězdu“ musí stačit k dokončení i bez přesného tahu (druhé klepnutí na nabídnutou hvězdu ji spojí).
