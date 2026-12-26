# Mapemo: ostrovní státy po ostrovech (zadání 26. 12. 2026)
Vojta 26. 12. přes Minii: „Sporné hranice můžou být čárkovaně. Ok. Ostrovní státy - kresli největší ostrovy a skládej zemi dohromady, rozhodni do kdy to dává největší smysl.“
Které ostrovy a kolik určí Výzkum (tabulka a tvary). Hra se připraví předem na zkušebních datech. Staví se po světadílech (SVETADILY.md), na stejné větvi.

**Data a pravidla výběru:** ~/kod/vyzkum/prilezitosti/slepe-mapy/svetadily/ostrovy/ (SKLADANI.md, skladba.json, tvary, obsah), commit 2feb40b nebo novější. Obrázek: ~/minie/data/hlaseni/mapemo-skladani-ostrovu.jpg.

## Hra
1. Stát se kreslí po ostrovech, od největšího. **Každý ostrov má vlastní papír** (na společném by Jáva měla 8 bodů a nešla obkreslit). Karta řekne, který je na řadě a kolikátý („Honšú, 1 ze 4“).
2. **Malá mapa pod papírem** drží stát pohromadě: hotový ostrov na ní leží na správném místě a ve správném měřítku, nenakreslený je jen tečka, ten na řadě kroužek. Obrys nenakresleného se nikde neukáže. Před kreslením krátké přiblížení z malé mapy na ostrov (s omezeným pohybem jen výměna).
3. Hodnotí se tvar každého ostrova stejně jako dnešní ostrovy. Známka pro hráče je jedna za stát až na konci, vážená podílem rozlohy (`podil`). Po ostrově jen klidné „2 ze 4“ a nabídka dalšího nebo dokončit později.
4. Závěr: ostrovy sjedou na svá místa na velkém papíře, malé se doplní samy tišší barvou, bez hodnocení. Teprve pak se vybarví region na mapě a stát se počítá.
5. Rozdělaný stát jde dokončit kdykoli později, i druhý den. Nedokončený nikde nevyčítá.
6. Opakování plánuje celý stát, ne jednotlivé ostrovy.
7. První země hráče z ostrovního státu je jeho stát: začne největším ostrovem, první návštěva na něm smí skončit (OKOLI.md).

## Dva kroky
- **První:** Japonsko, Indonésie, Filipíny, Malajsie, Nový Zéland, Papua-Nová Guinea, Fidži, Kanada, Rovníková Guinea a samostatný Mauricius.
- **Druhý, samostatný commit:** Itálie, Řecko, Dánsko, Estonsko, které hra už má. Kdo je má hotové, má je hotové dál i se známkou a opakováním; ostrovy se mu jen nabídnou k doplnění. Kód země se přesune z kusu na stát a věty „jen pevnina bez ostrovů“ se vymění, obojí jen se zapnutým přepínačem. Spojené království zůstane, jak je.

## Pravidla
- Dvoudílný tvar na jednom papíře (`casti`, Spojené království) a jeho uložené výsledky se nesmějí změnit. Každý ostrov se kreslí a hodnotí dnešní cestou pro ostrovy, nová je jen vrstva státu nad nimi.
- Čárkovaný úsek hráč obtáhne, ale nehodnotí se (viz SVETADILY.md bod 5). Platí i pro ostrov rozdělený mezi státy.
- Přepínač jen pro testery, ostré sestavení nic nenese. Strop startu 1150 kB.
- Zapnuté smí být jen tvary bez `ceka` a bez úseku `rozhodnuto: false`. Vojtovo „ano“ čárkovaným hranicím do dat zapisuje Výzkum, ne hra.
