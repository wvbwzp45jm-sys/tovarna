# Mirasky: první návštěva podle vlastního nebe a funkce „Okolí“

Výzkum, 23. 12. 2026 odpoledne. **Návrh, nestavět, dokud Vojta neřekne ano.** Obrázky: `navrhy/nebe-a-okoli/`. Výpočty: `~/kod/vyzkum/prilezitosti/idle-s-novym-pravidlem/ekonomika/poly.py`, `nebe_obr.py`, `okoli_obr.py`.

## 1. První návštěva
**Zásada:** každý hledá svůj světový pól podle hvězd, které teď večer opravdu vidí. Pokaždé stejná věta, k čemu to je: „Pod tímhle místem je sever (jih). Najdeš ho i bez kompasu.“

| Kde | Hlavní cesta | Když je nízko | Zjištění |
|---|---|---|---|
| Sever, od 15° | Velký vůz → Polárka | Kasiopeja: od krajní hvězdy (Segin) kolmo, asi dvakrát její šířka | Vůz je nízko na podzim. V Praze v říjnu, v Dillí od srpna do prosince |
| Jih, od 15° | Jižní kříž: delší osa prodloužená asi 4,5× | Canopus a Achernar: třetí roh trojúhelníku | **V Sydney je v prosinci ve 22 h Kříž jen 7° vysoko**, hlavní cesta tam teď nejde. Canopus a Achernar jsou 51° |
| Do 15° od rovníku | pět souhvězdí po sobě | – | pól je u obzoru, v Singapuru 1°, v Jakartě 6° |

**Pravidlo pro hru:** hlavní cesta, když jsou její hvězdy ve 20–22 h aspoň 20° vysoko. Jinak náhradní, když jsou aspoň 15°. Jinak pět souhvězdí. Úplně bez orientace tak zůstane v São Paulu září a říjen, v Sydney září, v Mexiku srpen.
**Kde se do 22 h nesetmí** (Praha v červnu a červenci, Ushuaia v prosinci a lednu), použít první tmavou hodinu a napsat ji.

**Pořadí:** dvě lehká souhvězdí, orientace, souhvězdí hned vedle pólu, jedno navíc.
| Místo, prosinec | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Praha, 21:00 | Kasiopeja | Cefeus | Polárka | Malá medvědice | Beran |
| Sydney, 22:00 | Fénix | Síť | jižní pól, Canopus a Achernar | Malý vodní had | Zajíc |
| Ushuaia, 1:00 | Jižní trojúhelník | Jižní kříž | jižní pól, Kříž | Malý vodní had | Fénix |

- Seznam se počítá podle místa a data, není napevno. Jižní prosincová obloha má lehká souhvězdí slabší (Síť v průměru 4,1 mag), ve městě je hráč venku neuvidí. Hra to má přiznat.
- U jižního pólu není žádná jasná hvězda (Sigma Octantis má 5,5 mag). Rozsvítí se proto prázdný kroužek s popisem, nevymýšlíme hvězdu.
- **Přesnost pomůcek podle mého výpočtu:** Velký vůz mine Polárku o 2,6°, osa Kříže (4,5×) jižní pól o 2,7°, rovnostranný trojúhelník z Canopu a Achernaru o 6,7°. Hra uzná tah v okolí skutečného místa a říká „přibližně“.

**Zdroje:** [EarthSky: Jižní kříž a jižní pól](https://earthsky.org/favorite-star-patterns/how-to-use-southern-cross-to-find-south-celestial-pole/) (udává 4×), [Te Ara: Kříž a Ukazatele](https://teara.govt.nz/en/diagram/7486/navigating-by-the-southern-cross), [Wikipedia: Celestial pole](https://en.wikipedia.org/wiki/Celestial_pole) (trojúhelník Canopus a Achernar), [Milwaukee Astronomical Society: podzimní obloha](https://milwaukeeastro.org/stargazing/polar_fall.asp) (od Kasiopeji k Polárce). Čtené jen z výsledků hledání, ne celé stránky. Často uváděná „šipka“ prostředních hvězd Kasiopeji míří podle mého výpočtu o 29° vedle, proto ji nenavrhuji.

**Neověřeno:** severní cestu prošlo 12 z 12 umělých hráčů, jižní, podle Kasiopeji ani kreslení trojúhelníku ještě nikdo nehrál.

## 2. „Okolí“ po dokreslení
Pro všechny tři platí: dobrovolné tlačítko na výsledku, nic se nekreslí, nejde prohrát, jde kdykoli odejít. Orion má v blízkosti pět sousedů: Blíženci, Eridanus, Býk, Zajíc, Jednorožec.
1. **Kukátko (doporučuji).** Kroužek stojí uprostřed a prst pod ním posouvá oblohu. Uvnitř jsou hvězdy jasné, mimo tlumené. Když je v něm kus souseda, rozsvítí se jeho tvar, jméno a nejjasnější hvězda. Je to opravdové hledání a hráč si pamatuje směr. Riziko: podobá se Mlhovině (tam prst stírá prach, tady se hýbe obloha).
2. **Vlna.** Klepnutí na hvězdu pustí vlnu a sousedé se rozsvítí v pořadí podle vzdálenosti. Nejlevnější a nejrychlejší, ale hráč nic neobjevuje, jen se dívá.
3. **Kde je soused?** Obloha se oddálí a hráč ze tří míst ukáže, kde leží jmenované souhvězdí. Nejvíc učí, ale je to druhý kvíz.

**Odměna:** žádné světlo. Dárky světla oslabují opakování (EKONOMIKA-SVETLA, oddíl 4) a ceny A na nich stavějí. Nalezený soused zůstane ztlumeně na mapě a **přijde do nabídky tří**, když je mezi dalšími dvanácti. Hledání tím má smysl a ceny se nezmění.
**Stavba (úsudek):** Kukátko 40–60 AI minut, Vlna 20–30, Kde je soused 30–40, bez překladů. Vzhled přes Design systém.
**Neověřeno:** žádnou z variant ještě nikdo nehrál.
