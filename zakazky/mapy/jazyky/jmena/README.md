# Jména míst Mapema v nových jazycích

**Staženo 2026-12-30 z Wikidat** (CC0, `wbgetentities`: jen štítky, krátký popis a názvy článků) pro 947 míst, která ve hře už jsou. Povolil Vojta 30. 12. 2026 ve 22:08 přes Minii: „Ano, z Wikidat“. Žádné jiné soubory.
Rodilý mluvčí jména nečetl.

`stahni.py` → `polozky.json`, `wikidata.json`; `sestav.py` → `jmena/<jazyk>.json` (tvar pro `skripty/jazyky.py` ve hře), `chybi.json`, `jiny-zdroj.json`, `rozdily.json`. Ruštinu, nizozemštinu a obě čínštiny má hra od Výzkumu, tady nejsou.

## Odkud je které jméno
1. Země: Unicode CLDR 49, krátká podoba.
2. Řeky, ostrovy a města: štítek Wikidat v daném jazyce.
3. Když chybí: společné jméno Wikidat pro všechny jazyky (jen latinka), název článku Wikipedie, Natural Earth. Každé takové jméno je v `jiny-zdroj.json`.
4. Nad tím `rucne.json` s důvodem u každého. Část je z vlastní znalosti a je tak označená.
5. Co nemá žádný zdroj, je v `chybi.json`. **Nic se nedomýšlí**, hra tam ukáže anglické jméno, dokud se nerozhodne jinak.

## Sporná místa podle našich pravidel, ne podle Wikidat
- Palestina a Západní Sahara jen jménem, Tchaj-wan bez dovětku.
- Kosovo: v latince albánská jména jako v němčině, polštině a italštině. Hotové pro 1. dávku.
- Ukrajina: ruské tvary nahrazené přepisem z ukrajinštiny (Luhansk, Chernihiv). Zavedená jména (Kijev, Harkov, Lavov) zůstávají jako v češtině. Hotové pro 1. dávku.
- Ve 2. až 5. dávce tahle pravidla **ještě použitá nejsou**.

## Stav
Míst je 1 052 (211 tvarů, 841 měst). „Rozdíl“ = štítek se liší od článku nebo Natural Earth. U 1. dávky jsem prošla ty nápadné, zjevné chyby jsou v `rucne.json`.

| Dávka | Jazyk | Bez zdroje | Náhradní zdroj | Rozdíl | Ručně |
|---|---|---|---|---|---|
| 1 | uk | 3 | 1 | 27 | 4 |
| 1 | ms | 50 | 85 | 24 | 22 |
| 1 | ro | 41 | 33 | 31 | 21 |
| 1 | el | 24 | 14 | 70 | 8 |
| 1 | hu | 9 | 54 | 14 | 15 |
| 1 | sv | 1 | 17 | 20 | 15 |
| 1 | pt-PT | 9 | 24 | 72 | 17 |
| 1 | he | 25 | 12 | 28 | 4 |
| 1 | da | 12 | 22 | 16 | 13 |
| 1 | fi | 9 | 34 | 24 | 14 |
| 1 | nb | 5 | 22 | 20 | 14 |
| 1 | sk | 100 | 66 | 15 | 15 |
| 1 | hr | 84 | 108 | 19 | 18 |
| 1 | sl | 41 | 55 | 29 | 18 |
| 2 | ca | 8 | 22 | 14 | 0 |
| 2 | sr | 73 | 2 | 29 | 0 |
| 2 | az | 81 | 131 | 64 | 0 |
| 2 | bg | 83 | 0 | 20 | 0 |
| 2 | sq | 139 | 211 | 121 | 0 |
| 2 | ka | 126 | 0 | 19 | 0 |
| 2 | bs | 174 | 285 | 19 | 0 |
| 2 | lt | 4 | 6 | 34 | 0 |
| 2 | hy | 86 | 0 | 72 | 0 |
| 2 | mk | 196 | 2 | 15 | 0 |
| 2 | lv | 25 | 32 | 32 | 0 |
| 2 | et | 44 | 85 | 30 | 0 |
| 2 | is | 165 | 238 | 31 | 0 |
| 2 | gl | 97 | 146 | 13 | 0 |
| 3 | bn | 128 | 56 | 61 | 0 |
| 3 | fil | 183 | 356 | 51 | 0 |
| 3 | sw | 121 | 217 | 6 | 0 |
| 3 | am | 648 | 0 | 9 | 0 |
| 3 | my | 679 | 0 | 24 | 0 |
| 3 | ta | 179 | 0 | 94 | 0 |
| 4 | uz | 131 | 230 | 61 | 0 |
| 4 | fa | 6 | 6 | 180 | 0 |
| 4 | kk | 396 | 3 | 28 | 0 |
| 4 | km | 821 | 1 | 10 | 0 |
| 4 | si | 203 | 1 | 44 | 0 |
| 4 | ky | 561 | 6 | 30 | 0 |
| 4 | lo | 799 | 0 | 5 | 0 |
| 4 | mn | 435 | 12 | 68 | 0 |
| 5 | af | 143 | 236 | 11 | 0 |
| 5 | zu | 271 | 461 | 8 | 0 |
| 5 | eu | 58 | 77 | 13 | 0 |
| 5 | rm | 285 | 467 | 4 | 0 |
| 5 | ga | 63 | 105 | 20 | 0 |

## Jména z vlastní znalosti, ověřená 31. 12.
`over_rucne.py` je porovnal s už staženými Wikidaty (stejné místo v tomhle, blízkém nebo jiném jazyce latinkou), nic se nestahovalo. „Potvrzeno“ znamená, že přesně stejný tvar někde je, ne že ho v tomhle jazyce potvrdil rodilý mluvčí. Výsledek je u každého jména v `rucne.json`.

| Jazyk | Celkem | Potvrzeno | Bez druhého zdroje | Která |
|---|---|---|---|---|
| sv | 3 | 0 | 3 | Demokratiska republiken Kongo, Republiken Kongo, Kyjiv |
| da | 19 | 17 | 2 | Den Demokratiske Republik Congo, Vestpapua |
| nb | 11 | 11 | 0 |  |
| fi | 11 | 11 | 0 |  |
| hu | 18 | 15 | 3 | Kelet-Malajzia, Nyugat-Malajzia, Nagy-Britannia |
| ro | 52 | 48 | 4 | Republica Democrată Congo, Krîvîi Rih, Malaysia de Vest, Statele Unite |
| pt-PT | 7 | 6 | 1 | Salónica |
| hr | 94 | 90 | 4 | eMalahleni, Arvajher, Čojbalsan, Zapadna Malezija |
| sl | 48 | 42 | 6 | Demokratična republika Kongo, Krivi Rih, eMalahleni, Arvajher, Sühbatar, Šri Lanka |
| ms | 60 | 56 | 4 | eMalahleni, Côte d’Ivoire, Republik Dominican, Türkiye |
| celkem | 323 | 296 | 27 | |

Změněno na doložený tvar: Ulaangom (hr, sl), Chinggis (hr). Zbytek zůstává: běžná jména zemí a pravidelný přepis, anglický tvar by se mezi ostatní nehodil.
