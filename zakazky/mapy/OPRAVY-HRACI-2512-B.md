# Mapemo: druhá dávka oprav po umělých hráčích (25. 12. 2026)
Hráli Jaroslav, Kenji, Fatma, Tereza (hypotézy, váha 0; níž je jen to, co je chyba nebo to hlásili aspoň dva). Snímky `~/minie/data/hlaseni/mapemo-hraci/`. Stejná pravidla a meze jako `OPRAVY-HRACI-2512.md`. **Už opravené:** roztažená čára na výsledku.

1. **Jeden kus: lepší kilometry, ale méně hvězd nebo procent** (Kenji, Fatma, Tereza). „Vedle asi o 18 km. Předtím o 56 km.“ a přitom 1 hvězda místo 2. Procenta kusu a celé země nejsou totéž, takže se nesmí ukázat vedle sebe jako srovnatelná. U výsledku jednoho kusu nech jako hlavní zprávu kilometry a zlepšení; hvězdy a procenta tam buď nejsou, nebo je jasné, že platí jen pro kus. Hodnocení ani zápis do učení neměň. Když se kus zlepšil, výsledek nesmí působit jako zhoršení.
2. **Řádek o odemčené kartě** (Fatma, Tereza, Jaroslav). a) Po úplně prvním kreslení vypadá jako odkaz, ale nic nedělá: buď ať kartu otevře a Zpět vrátí na výsledek, nebo ať nevypadá klikatelně. Záměr „první návštěva nikam neodvádí“ platí, vyber jednodušší cestu. b) Na 390 × 844 i 360 × 800 je u dalších výsledků celý schovaný pod tlačítky: aspoň jeho první řádek musí být vidět bez posunu, i když se „Sdílet obrázek“ dostane až pod něj.
3. **Karta ukazuje „Tvůj rekord ★★☆“, i když hráč žádné hvězdy neviděl** (Kenji, Tereza). Po obtažení, kdy výsledek hvězdy záměrně neukazuje, je neukazuj ani na kartě.
4. **„Dnes už nic nečeká“ a hned pod tím „Tři nové tvary nejdřív nakresli zpaměti“ bez tlačítka** (Tereza). Když zpaměti jde kreslit dnes, má karta Dnes jedno tlačítko, které k tomu vede. Když nejde, věta o třech tvarech tam není.
5. **Chybová hláška při nenačtení** je v jazyce telefonu, ne v jazyce zvoleném ve hře (app.js kolem ř. 433). Uložený jazyk má přednost, když jde přečíst.
6. **Karta „Vrátí se zítra“** (Jaroslav, Fatma): není jasné, co se vrátí. Doplnit podmět, třeba „Česko si zopakuješ zítra“. Ve všech 20 jazycích.

Od Výzkumu (14 herních dnů, d152f0a; zápis `~/kod/vyzkum/prilezitosti/kola-appek/2026-12-25/MAPEMO.md`). Každý napřed ověř na současné verzi, a když už neplatí, jen to napiš:
7. **Atlas a závěr dne počítají jen Evropu.** Hráč s Českem, Mongolskem a Austrálií čte „Evropa · 1 ze 41 zemí“ a závěrečná mapa ukáže jen Česko. Když má hráč něco mimo Evropu, je vidět i počet za celý svět a závěr dne ukáže zemi, kterou dnes kreslil. Kdo má jen Evropu, nevidí změnu.
8. **Města na konci dne** nabídla Česko, i když si hráčka jako první vybrala Turecko. Přednost má země kreslená dnes a pak ta, kterou si hráč vybral sám (jen když města má).
9. **5. den dvakrát totéž pod sebou:** „Zítra se vrátí Řecko a Turecko“ a „zítra: Česko, Turecko, Řecko“. Nech jednu větu, která platí.

Od Dewi (d1b2816):
10. **Angličtina:** „You have 1 country so far“ a pod tím „They are yours to keep“. Věta musí sedět v jednotném i množném čísle ve všech 20 jazycích.
11. **Štítek stupně na výsledku** („Fewer dots“) vypadá jako tlačítko, ale nic nedělá. Na výsledku ať tak nevypadá.
12. **Přehled stupňů:** doporučuje „S tvarem/With dots“, i když hra sama právě zvolila těžší. Doporučení a volba hry musí vycházet ze stejného pravidla (zjisti, které platí, rozvrh neměň). K tomu interpunkce „every piece. · recommended“.

Od Lukase (d1b2816; rovná čára ve sdíleném obrázku už je opravená):
13. **Atlas další den tvrdí „minule to šlo jen s trochou pomoci“**, i když hráč tentýž den nakreslil zemi zpaměti na 3 hvězdy (84 → 96 %). Věta musí odpovídat poslednímu nebo nejlepšímu výsledku toho dne, ne prvnímu. Rozvrh opakování neměň, jen text.
14. **Se 2 hvězdami nejde nakreslit celou zem znovu na stejném stupni** („With dots“, „Two dots“ nabídnou jen těžší stupeň a procvičení kusu; „Draw it all again“ je jen u „No dots“). Dej ji tam jako třetí nenápadnou možnost, ne zelenou, nebo ji nabídni na kartě země. Hlavní tlačítko a jeho místo se nemění.

Jen zapsat: připomenutí příběhu z karty po opakování (nová funkce, k rozhodnutí spolu s pěti od Výzkumu, nestavět); první den bez hvězd je záměr; skok z obtažení na „Dva body“ druhý den zaskočí unavenou hráčku (zeptat se Výzkumu, neměnit); popisek malé nakreslené země v atlasu; „Tvůj atlas“ na sdíleném obrázku; dlouhý pokyn u jednoho kusu; „Jiný světadíl“ skočí doprostřed atlasu.; po kole „4 z 5“ ukazují města dál „0 z 15“ (počítají se dvě různá kola); tmavý vzhled a zvuk hned při prvním kreslení (rozhodnutí Vojty). Hranice pro 3 hvězdy se hráč nikde nedozví (zeptat se Výzkumu, neukazovat bez rozhodnutí).
