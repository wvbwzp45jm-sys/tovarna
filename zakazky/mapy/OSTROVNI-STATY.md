# Mapemo: ostrovní státy po ostrovech (zadání 26. 12. 2026)
Vojta 26. 12. přes Minii: „Sporné hranice můžou být čárkovaně. Ok. Ostrovní státy - kresli největší ostrovy a skládej zemi dohromady, rozhodni do kdy to dává největší smysl.“
Které ostrovy a kolik určí Výzkum (tabulka a tvary). Hra se připraví předem na zkušebních datech. Staví se po světadílech (SVETADILY.md), na stejné větvi.

## Hra
1. Stát se kreslí po ostrovech, od největšího. Jeden tah = jeden ostrov. Karta řekne, který je na řadě a kolikátý („Honšú, 1 ze 4“).
2. Hotový ostrov zůstane na papíře na svém místě a ve svém měřítku a pomáhá odhadnout další. Kde má další ležet, hra neukazuje; hráč ho umístí sám.
3. Hodnotí se tvar každého ostrova a to, jak sedí poloha a velikost vůči už nakresleným. Známka je jedna za celý stát až na konci, vážená podle velikosti ostrovů. Po jednotlivém ostrově jen klidná odezva, žádné hvězdy.
4. Drobné ostrůvky se na konci doplní samy, bez hodnocení, tišší barvou.
5. Rozdělaný stát jde kdykoli přerušit a dokončit později, i po zavření appky a druhý den. Nedokončený nemá známku a nepočítá se jako nakreslený, ale nikde se nevyčítá.
6. Opakování vrací celý stát; smí začít znovu od největšího.
7. První země nového hráče ostrovní stát být smí, jen když má nejvýš dva ostrovy, jinak dostane náhradní.

## Pravidla
- Hra už umí dvoudílné tvary (`casti`, Spojené království): rozšířit je, ne stavět vedle. Dnešní dvoudílný tvar a jeho uložené výsledky se nesmějí změnit.
- Čárkovaný úsek hráč obtáhne, ale nehodnotí se (viz SVETADILY.md bod 5). Platí i pro ostrov rozdělený mezi státy.
- Přepínač jen pro testery, ostré sestavení nic nenese. Strop startu 1150 kB.
- Zapnuté smí být jen tvary bez `ceka` a bez úseku `rozhodnuto: false`. Vojtovo „ano“ čárkovaným hranicím do dat zapisuje Výzkum, ne hra.
