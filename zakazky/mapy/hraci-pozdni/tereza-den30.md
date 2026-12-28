# Tereza, 34, učitelka z Brna: 30. den (syntetický uživatel)

Mapemo 9c0a89b, 390x844, cs, region CZ, 28. 12. 2026. Večer v posteli, 5 minut, hru zná. Vzdá to, když neví, co dělat, nebo ji hra poučuje.
Stav z Developeru (Late game, Day 30). Kreslení: Česko skutečnými tahy (pointer události), Loira a Rumunsko jedním tažením myší (schválně špatně), Maďarsko a Německo přes zkratku.

## Log
| č. | vidím / čekám / mate mě | akce | SEQ |
|---|---|---|---|
| 1 | Nahoře velká mapa, "Dnes" začíná pod ní, tlačítko Zopakovat na první obrazovce není | posunu dolů | 5 |
| 2 | Česko, Loira, Maďarsko, "čas na zopakování". Jasné, tři věci | Zopakovat | 7 |
| 3 | Česko přes 2 kroužky, nakreslím obrys, čára se chytá věrně. 89 %, "Nejvíc uhýbá: Krkonoše a Kladsko, asi o 32 km" | Další (vedlejší tlačítko, hlavní je "Procvičit ten kus") | 6 |
| 4 | Loira: nevidím, kolikátá ze tří to je. Krátká čára: "Čára ještě není u cíle" | Vyhodnotit takhle (napoprvé nic, napodruhé ano) | 4 |
| 5 | 0 %, "Chybí ohyby", a pod tím "Karta je odemčená: Loira". Kdy se vrátí, nevím | Další | 4 |
| 6 | Maďarsko 100 %, pak "Na dnešek hotovo" se třemi tvary a součty | Do atlasu | 7 |
| 7 | "Pro dnešek dost, nic se neztratí. Ještě 1 počká na zítřek." Německo svítí oranžově | klepnu na Německo | 6 |
| 8 | "Dnes už toho máš dost. Klidně kresli dál", nová země: obtáhnout, pak jen body, pak "Na dnešek hotovo", 15 zemí | nakreslím | 6 |
| 9 | Seznam Střední Evropa: Česko i nenakreslené Slovinsko vypadají stejně | hledám, co mi nejde | 3 |
| 10 | Karta Česka: "Česko si zopakuješ zítra", rekord, údaje, příběh | zpět (pozice v atlasu zůstala) | 7 |
| 11 | Znovu načtu tentýž den: stejný klidný stav, žádné uvítání | nic | 7 |
| 12 | 31. den: Rumunsko "čas na zopakování", Česko "Krkonoše a Kladsko stojí za zopakování", Loira "minule to nesedělo" | Zopakovat | 7 |

## Úkoly
| úkol | našel sám | pochopil | dokončil | důkaz |
|---|---|---|---|---|
| 1 dnešní dávka | ano (po posunutí) | ano | ano | karta "Dnes", 3 položky |
| 2 tři zopakování | ano | ano | ano | "Na dnešek hotovo" |
| 3 pokažená země | ano | napůl: termín hned neřekne | ano | stav: Loira na zítra; karta "Loiru si zopakuješ zítra" |
| 4 nová země | ano (oranžové Německo nemá popisek) | ano, liší se obtahováním a body | ano | 14 -> 15 zemí |
| 5 atlas a karta | ano | ne: co chybí a co nejde, nevidím | částečně | seznam bez stavů |
| 6 druhé otevření | ano | ano | ano | "Pro dnešek dost" |
| 7 den 31 (Developer, Move day +1) | technik | ano | ano | tři položky s důvodem |

## Chyby (závažná: žádná)
1. **Střední.** Atlas > Země > rozbalit světadíl: u zemí není vidět stav. "v atlasu / bledne / ještě nenakreslené" je v HTML, ale se třídou `skryte` (jen pro čtečku). Postup: Day 30, sjet dolů, rozbalit Střední Evropu, Slovinsko vypadá jako Česko.
2. **Střední.** Pokus za 0 % se ukáže jako "moje Loira": v souhrnu dne, v galerii i na kartě je jen ta rovná čára (na kartě bez skutečného toku), vedle toho rekord 3 hvězdy. Postup: Zopakovat Loiru, jedno krátké tažení, Vyhodnotit takhle, otevřít kartu Loiry. Jestli to přepsalo dřívější dobrou kresbu, ověřit nešlo (testovací stav kresby nemá).
3. **Drobná.** "Karta je odemčená: X" po každém opakování, i po 0 % a i když ji mám dávno (Karty se nezměnily: 26).
4. **Drobná.** Loira, čára na sever nakreslená na jihozápad: rada "Chybí ohyby" míjí, problém je směr.
5. **Drobná, neověřeno.** První klepnutí na "Vyhodnotit takhle" po tažení nic neudělalo (Loira). U Rumunska prošlo hned. Zkusit na telefonu.

Konzole: bez hlášek.

## Události
Radost: "Krkonoše a Kladsko, asi o 32 km"; "Na dnešek hotovo"; 31. den s důvody. Zmatení: seznam bez stavů; tři různá čísla (14 ze 41 zemí, 26 karet, Nakresleno 26 z 54). Opuštění: žádné.

## Hlavní otázky
- Nuda ani zahlcení ne: 3 položky, strop "Pro dnešek dost", nová země jen dobrovolně.
- Počty neskáčou: 14 -> 15 zemí, 26 -> 27 karet, po načtení stejné. "Ještě 1 počká na zítřek" sedí, zítra jsou ale vidět 3 (přibylo Česko a Loira po dnešku).
- Pro nováčka nic velkého. Zbývá lišta "Nově má každá země a velké město svou kartu", která se drží, dokud ji nezavřu.

## Výtky
1. Obrazovka po otevření (mrzutost každý večer): "Dnes" a Zopakovat jsou pod mapou. Dát je nahoru, nebo tlačítko přes spodek.
2. Kreslení v dávce (zdržení): chybí "2 ze 3". Přidat k názvu.
3. Vyhodnocení (mrzutost): hlavní tlačítko je pokaždé jiné (Česko "Procvičit ten kus", Loira "Další", Rumunsko "Celé znovu"). V denní dávce by zelené mělo být vždy "Další".
4. Po špatném pokusu (nejistota): napsat rovnou "Vrátí se zítra".
5. Atlas (zdržení): u zemí ukázat stav a nabídnout "Co mi jde nejhůř".
6. Německo po nakreslení je 31. den šedé a v "Dnes" není; nevím, proč vybledlo ani kdy přijde na řadu zpaměti.

## Potěšilo
- "Na dnešek hotovo" s mými čarami: jasný konec, můžu spát.
- 31. den říká, proč se co vrací ("minule to nesedělo").
- Druhé otevření bez vysvětlování a bez nucení.

## Konec
Splnila, nevzdala. SUS odhad 80, NPS 8.
Recenze, 4 hvězdy: "Pět minut před spaním a vím, kdy mám hotovo. Jen bych chtěla vidět, co mi nejde, a nemuset scrollovat k dnešním zemím."

## Nezkoušeno
Dokončení Řecka, "Zopakovat i zbytek", Karty a Města, dotyk na skutečném telefonu, plynulost a zvuk. Galerie "Všechny tvary" ukazuje u většiny nakreslených jen tečky, nejspíš tím, že testovací stav nemá kresby; ověřit na skutečném postupu.
