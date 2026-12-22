# Soupis kreslení: co hráč nakreslí sám (Vojta 22. 12.)

Měřeno skriptem nad hrou (soupis.mjs, mirasky 2cf0e08 s rozdělaným přesunem roje), displej 320 px, nic nezměněno. Moje noc a Slavné noci mají stejné obrazce jako dnešní obloha.

## Závěr

- **Čáry chybějící v kouscích: žádné.** Každá čára všech obloh patří právě do jednoho kousku. Přesto je hráč nekreslí všechny, ze tří důvodů:
  1. **Snímek noci (Expozice)** přidá souhvězdí celý kousek bez kreslení (jadro.js dokonci, cilExpozice, hlavně 3. skupina). Hra čáry dokreslí a případně souhvězdí i dokončí.
  2. **Slabé hvězdy** ve skupinách 4 až 8 tvoří samostatné kousky bez čar, hráč se jen dotýká bodů. Podle měření k přiblížení jich je 381 proti 139 kouskům s čarami. Souhvězdí se dokončí až po nich, takže poslední „kousek“ jsou tečky a pak se zanimuje celý obrys. To nejvíc odpovídá Vojtovu popisu.
  3. **Krátké čáry:** když jsou obě hvězdy do 28 px od prstu, čára se spojí sama. Přiblížení z 22. 12. jejich počet na dnešní obloze snížilo ze 136 asi na 50 z 657.
- **Start není vyznačený.** Prstenec kolem první hvězdy je jen v úvodu hry. Jinak vodítko vychází z první hvězdy v datech, ze které to jedním tahem často nejde.

## Čísla

| Obloha | Souhvězdí | Čar | Kousků dnes | z toho nejdou jedním tahem | jdou, ale první hvězda není správný start | Kousků, kdyby každý byl jeden tah | nejvýš 12 čar | nejvýš 8 čar |
|---|---|---|---|---|---|---|---|---|
| Dnešní obloha (IAU) | 88 | 657 | 139 | 40 | 29 | 141 | 147 | 162 |
| Řecké mýty I | 12 | 148 | 25 | 12 | 5 | 28 | 29 | 33 |
| Čínská obloha (ukázka) | 6 | 28 | 7 | 1 | 1 | 8 | 8 | 9 |
| Ptolemaiovo nebe | 48 | 687 | 124 | 56 | 30 | 138 | 145 | 159 |
| Hvězdy Solné mělčiny | 12 | 61 | 12 | 7 | 0 | 20 | 20 | 20 |
| Ukázka: Solná mělčina | 5 | 27 | 5 | 2 | 2 | 7 | 7 | 7 |

Jeden tah = každou čárou právě jednou. Vracet se po hotové čáře hra dovoluje, s jedním krátkým návratem by kousků bylo méně.

## Souhvězdí

Tahy = nejmenší počet tahů na celý obrys, v závorce počty čar v nich. Potíže: N = kousek nejde jedním tahem, S = první hvězda není start, R = kousek z oddělených částí, K = krátké čáry i po přiblížení.

| Obloha | Souhvězdí | Čar | Kousků dnes | Tahy | Potíže |
|---|---|---|---|---|---|
| Dnešní obloha (IAU) | Andromeda | 13 | 2 | 4 (3, 2, 5, 3) | N 2, K 3 |
| Dnešní obloha (IAU) | Vývěva | 3 | 1 | 1 (3) | – |
| Dnešní obloha (IAU) | Rajka | 3 | 1 | 1 (3) | – |
| Dnešní obloha (IAU) | Orel | 8 | 2 | 2 (3, 5) | S 1, K 1 |
| Dnešní obloha (IAU) | Vodnář | 10 | 2 | 2 (4, 6) | N 1, R 1 |
| Dnešní obloha (IAU) | Oltář | 8 | 2 | 3 (2, 2, 4) | N 1 |
| Dnešní obloha (IAU) | Beran | 5 | 1 | 1 (5) | K 1 |
| Dnešní obloha (IAU) | Vozka | 8 | 2 | 1 (8) | S 1, K 1 |
| Dnešní obloha (IAU) | Pastýř | 10 | 2 | 1 (10) | S 1 |
| Dnešní obloha (IAU) | Velký pes | 13 | 2 | 2 (2, 11) | N 1, K 1 |
| Dnešní obloha (IAU) | Malý pes | 1 | 1 | 1 (1) | – |
| Dnešní obloha (IAU) | Honicí psi | 1 | 1 | 1 (1) | – |
| Dnešní obloha (IAU) | Rydlo | 2 | 1 | 1 (2) | – |
| Dnešní obloha (IAU) | Žirafa | 6 | 1 | 1 (6) | K 1 |
| Dnešní obloha (IAU) | Kozoroh | 9 | 2 | 2 (3, 6) | N 1, K 2 |
| Dnešní obloha (IAU) | Lodní kýl | 10 | 2 | 1 (10) | S 1 |
| Dnešní obloha (IAU) | Kasiopeja | 4 | 1 | 1 (4) | – |
| Dnešní obloha (IAU) | Kentaur | 18 | 3 | 3 (2, 7, 9) | N 2, K 2 |
| Dnešní obloha (IAU) | Cefeus | 5 | 1 | 1 (5) | – |
| Dnešní obloha (IAU) | Velryba | 14 | 2 | 1 (14) | – |
| Dnešní obloha (IAU) | Chameleon | 5 | 1 | 1 (5) | K 1 |
| Dnešní obloha (IAU) | Kružítko | 2 | 1 | 1 (2) | – |
| Dnešní obloha (IAU) | Rak | 4 | 1 | 2 (2, 2) | N 1 |
| Dnešní obloha (IAU) | Holubice | 6 | 1 | 2 (2, 4) | N 1, K 1 |
| Dnešní obloha (IAU) | Vlasy Bereniky | 2 | 1 | 1 (2) | – |
| Dnešní obloha (IAU) | Jižní koruna | 5 | 1 | 1 (5) | – |
| Dnešní obloha (IAU) | Severní koruna | 6 | 1 | 1 (6) | – |
| Dnešní obloha (IAU) | Pohár | 8 | 2 | 2 (1, 7) | N 1 |
| Dnešní obloha (IAU) | Jižní kříž | 2 | 1 | 2 (1, 1) | N 1, R 1 |
| Dnešní obloha (IAU) | Havran | 5 | 1 | 1 (5) | – |
| Dnešní obloha (IAU) | Labuť | 7 | 2 | 2 (4, 3) | N 1, R 1 |
| Dnešní obloha (IAU) | Delfín | 5 | 1 | 1 (5) | – |
| Dnešní obloha (IAU) | Mečoun | 5 | 1 | 2 (1, 4) | N 1 |
| Dnešní obloha (IAU) | Drak | 16 | 3 | 1 (16) | S 2 |
| Dnešní obloha (IAU) | Koníček | 3 | 1 | 1 (3) | – |
| Dnešní obloha (IAU) | Eridanus | 30 | 5 | 1 (30) | S 4, K 3 |
| Dnešní obloha (IAU) | Pec | 2 | 1 | 1 (2) | – |
| Dnešní obloha (IAU) | Blíženci | 17 | 3 | 5 (3, 2, 2, 6, 4) | N 3, K 1 |
| Dnešní obloha (IAU) | Jeřáb | 8 | 2 | 3 (1, 3, 4) | N 1 |
| Dnešní obloha (IAU) | Herkules | 13 | 2 | 4 (1, 4, 1, 7) | N 2, K 1 |
| Dnešní obloha (IAU) | Hodiny | 7 | 2 | 1 (7) | S 1, K 3 |
| Dnešní obloha (IAU) | Hydra | 17 | 3 | 1 (17) | S 2, K 2 |
| Dnešní obloha (IAU) | Malý vodní had | 4 | 1 | 1 (4) | – |
| Dnešní obloha (IAU) | Indián | 5 | 1 | 2 (2, 3) | N 1 |
| Dnešní obloha (IAU) | Malý lev | 2 | 1 | 1 (2) | – |
| Dnešní obloha (IAU) | Ještěrka | 9 | 2 | 2 (6, 3) | N 1 |
| Dnešní obloha (IAU) | Lev | 12 | 2 | 3 (3, 3, 6) | N 1 |
| Dnešní obloha (IAU) | Zajíc | 5 | 1 | 2 (2, 3) | N 1 |
| Dnešní obloha (IAU) | Váhy | 7 | 1 | 2 (1, 6) | N 1, K 1 |
| Dnešní obloha (IAU) | Vlk | 11 | 2 | 2 (1, 10) | N 1 |
| Dnešní obloha (IAU) | Rys | 7 | 2 | 1 (7) | S 1 |
| Dnešní obloha (IAU) | Lyra | 5 | 1 | 1 (5) | – |
| Dnešní obloha (IAU) | Tabulová hora | 3 | 1 | 1 (3) | – |
| Dnešní obloha (IAU) | Mikroskop | 3 | 1 | 1 (3) | – |
| Dnešní obloha (IAU) | Jednorožec | 7 | 2 | 2 (2, 5) | S 1 |
| Dnešní obloha (IAU) | Moucha | 5 | 1 | 2 (3, 2) | N 1 |
| Dnešní obloha (IAU) | Pravítko | 2 | 1 | 1 (2) | – |
| Dnešní obloha (IAU) | Oktant | 3 | 1 | 1 (3) | – |
| Dnešní obloha (IAU) | Hadonoš | 8 | 2 | 1 (8) | S 1, K 1 |
| Dnešní obloha (IAU) | Orion | 23 | 3 | 4 (3, 5, 3, 12) | N 1, S 1, R 1, K 7 |
| Dnešní obloha (IAU) | Páv | 10 | 2 | 1 (10) | N 1, S 1 |
| Dnešní obloha (IAU) | Pegas | 9 | 2 | 2 (1, 8) | N 1, S 1 |
| Dnešní obloha (IAU) | Perseus | 7 | 2 | 2 (4, 3) | S 1 |
| Dnešní obloha (IAU) | Fénix | 7 | 1 | 1 (7) | S 1 |
| Dnešní obloha (IAU) | Malíř | 2 | 1 | 1 (2) | – |
| Dnešní obloha (IAU) | Jižní ryba | 10 | 2 | 1 (10) | S 1, K 1 |
| Dnešní obloha (IAU) | Ryby | 18 | 3 | 1 (18) | S 2, K 2 |
| Dnešní obloha (IAU) | Lodní záď | 9 | 2 | 1 (9) | S 1 |
| Dnešní obloha (IAU) | Kompas | 2 | 1 | 1 (2) | – |
| Dnešní obloha (IAU) | Síť | 5 | 1 | 1 (5) | – |
| Dnešní obloha (IAU) | Sochař | 3 | 1 | 1 (3) | – |
| Dnešní obloha (IAU) | Štír | 14 | 3 | 2 (12, 2) | N 1, S 2, K 1 |
| Dnešní obloha (IAU) | Štít | 3 | 1 | 2 (1, 2) | N 1 |
| Dnešní obloha (IAU) | Had | 12 | 2 | 1 (12) | N 1, S 1, R 1, K 5 |
| Dnešní obloha (IAU) | Sextant | 2 | 1 | 1 (2) | – |
| Dnešní obloha (IAU) | Šíp | 3 | 1 | 2 (1, 2) | N 1 |
| Dnešní obloha (IAU) | Střelec | 21 | 3 | 6 (5, 1, 4, 2, 7, 2) | N 3, K 1 |
| Dnešní obloha (IAU) | Býk | 7 | 2 | 2 (3, 4) | N 1, R 1, K 2 |
| Dnešní obloha (IAU) | Dalekohled | 2 | 1 | 1 (2) | – |
| Dnešní obloha (IAU) | Jižní trojúhelník | 4 | 1 | 1 (4) | – |
| Dnešní obloha (IAU) | Trojúhelník | 3 | 1 | 1 (3) | – |
| Dnešní obloha (IAU) | Tukan | 6 | 1 | 1 (6) | – |
| Dnešní obloha (IAU) | Velká medvědice | 20 | 3 | 5 (3, 8, 1, 1, 7) | N 2, R 1, K 3 |
| Dnešní obloha (IAU) | Malá medvědice | 7 | 1 | 1 (7) | – |
| Dnešní obloha (IAU) | Plachty | 11 | 2 | 1 (11) | S 1, K 2 |
| Dnešní obloha (IAU) | Panna | 5 | 1 | 1 (5) | – |
| Dnešní obloha (IAU) | Létající ryba | 6 | 1 | 1 (6) | – |
| Dnešní obloha (IAU) | Lištička | 2 | 1 | 1 (2) | – |
| Řecké mýty I | Velká medvědice (Kallistó) | 20 | 3 | 5 (3, 8, 1, 1, 7) | N 2, R 1, K 3 |
| Řecké mýty I | Kasiopeja | 4 | 1 | 1 (4) | – |
| Řecké mýty I | Perseus | 8 | 2 | 2 (4, 4) | N 2, R 1 |
| Řecké mýty I | Andromeda | 13 | 2 | 4 (3, 2, 5, 3) | N 2, K 3 |
| Řecké mýty I | Pegas | 9 | 2 | 2 (1, 8) | N 1, S 1 |
| Řecké mýty I | Orion | 23 | 3 | 4 (3, 5, 3, 12) | N 1, S 1, R 1, K 7 |
| Řecké mýty I | Strážce medvědice (Bootés) | 10 | 2 | 1 (10) | S 1 |
| Řecké mýty I | Panna (Díké) | 5 | 1 | 1 (5) | – |
| Řecké mýty I | Klečící (Héraklés) | 14 | 2 | 4 (6, 3, 1, 4) | N 2, R 1, K 2 |
| Řecké mýty I | Hadonoš s hadem | 21 | 3 | 2 (9, 12) | N 2, R 2, K 8 |
| Řecké mýty I | Drak | 16 | 3 | 1 (16) | S 2 |
| Řecké mýty I | Kéfeus | 5 | 1 | 1 (5) | – |
| Čínská obloha (ukázka) | Severní naběračka | 6 | 1 | 1 (6) | – |
| Čínská obloha (ukázka) | Tři hvězdy | 6 | 1 | 3 (1, 1, 4) | N 1, K 2 |
| Čínská obloha (ukázka) | Srdce | 2 | 1 | 1 (2) | – |
| Čínská obloha (ukázka) | Tkadlena | 2 | 1 | 1 (2) | – |
| Čínská obloha (ukázka) | Buben u řeky | 2 | 1 | 1 (2) | – |
| Čínská obloha (ukázka) | Luk a šíp | 10 | 2 | 1 (10) | S 1 |
| Ptolemaiovo nebe | Malá medvědice | 7 | 1 | 1 (7) | – |
| Ptolemaiovo nebe | Velká medvědice | 22 | 4 | 4 (6, 7, 2, 7) | N 2, R 2, K 3 |
| Ptolemaiovo nebe | Drak | 23 | 4 | 4 (2, 2, 12, 7) | N 1, S 2, R 1, K 3 |
| Ptolemaiovo nebe | Kéfeus | 10 | 2 | 3 (4, 4, 2) | N 2, R 1, K 3 |
| Ptolemaiovo nebe | Pastýř | 21 | 4 | 4 (6, 6, 1, 8) | N 3, R 3, K 6 |
| Ptolemaiovo nebe | Severní koruna | 5 | 1 | 1 (5) | – |
| Ptolemaiovo nebe | Klečící | 23 | 4 | 4 (9, 7, 1, 6) | N 2, S 1, R 1, K 4 |
| Ptolemaiovo nebe | Lyra | 9 | 2 | 2 (4, 5) | N 1, R 1, K 2 |
| Ptolemaiovo nebe | Pták | 14 | 3 | 3 (4, 3, 7) | N 2, R 2, K 3 |
| Ptolemaiovo nebe | Kasiopeja | 9 | 2 | 3 (2, 1, 6) | N 1, R 1 |
| Ptolemaiovo nebe | Perseus | 22 | 4 | 5 (6, 5, 2, 6, 3) | N 3, S 1, R 2, K 1 |
| Ptolemaiovo nebe | Vozka | 10 | 2 | 2 (5, 5) | S 1, K 2 |
| Ptolemaiovo nebe | Hadonoš | 17 | 3 | 4 (3, 2, 8, 4) | N 2, S 1, R 1, K 5 |
| Ptolemaiovo nebe | Had | 16 | 3 | 3 (11, 1, 4) | N 1, S 2, K 3 |
| Ptolemaiovo nebe | Šíp | 4 | 1 | 1 (4) | – |
| Ptolemaiovo nebe | Orel | 5 | 1 | 1 (5) | K 1 |
| Ptolemaiovo nebe | Delfín | 6 | 1 | 2 (4, 2) | N 1 |
| Ptolemaiovo nebe | Předek koně | 3 | 1 | 1 (3) | – |
| Ptolemaiovo nebe | Kůň | 15 | 3 | 2 (10, 5) | N 1, S 1, R 1, K 3 |
| Ptolemaiovo nebe | Andromeda | 21 | 4 | 4 (4, 12, 1, 4) | N 2, S 1, R 2, K 4 |
| Ptolemaiovo nebe | Trojúhelník | 4 | 1 | 1 (4) | K 1 |
| Ptolemaiovo nebe | Beran | 12 | 2 | 2 (3, 9) | S 1, K 3 |
| Ptolemaiovo nebe | Býk | 18 | 3 | 5 (1, 3, 1, 7, 6) | N 2, K 2 |
| Ptolemaiovo nebe | Blíženci | 15 | 3 | 5 (7, 1, 1, 1, 5) | N 1, S 1, R 1, K 1 |
| Ptolemaiovo nebe | Rak | 8 | 2 | 4 (1, 2, 1, 4) | N 1, R 1 |
| Ptolemaiovo nebe | Lev | 17 | 3 | 3 (2, 2, 13) | N 1, S 1 |
| Ptolemaiovo nebe | Panna | 13 | 2 | 2 (8, 5) | N 1, S 1 |
| Ptolemaiovo nebe | Klepeta | 5 | 1 | 2 (2, 3) | N 1 |
| Ptolemaiovo nebe | Štír | 18 | 3 | 2 (13, 5) | N 1, S 2, K 3 |
| Ptolemaiovo nebe | Střelec | 19 | 3 | 5 (7, 4, 1, 1, 6) | N 2, R 2, K 6 |
| Ptolemaiovo nebe | Kozoroh | 12 | 2 | 2 (4, 8) | N 1, R 1, K 1 |
| Ptolemaiovo nebe | Vodnář | 27 | 4 | 5 (1, 7, 1, 5, 13) | N 2, S 1, R 2, K 8 |
| Ptolemaiovo nebe | Ryby | 23 | 4 | 2 (3, 20) | N 1, S 2, K 4 |
| Ptolemaiovo nebe | Ketos | 15 | 3 | 4 (5, 4, 2, 4) | N 2, S 1, R 1, K 2 |
| Ptolemaiovo nebe | Orion | 28 | 5 | 4 (9, 4, 9, 6) | N 2, S 2, R 2, K 7 |
| Ptolemaiovo nebe | Řeka | 30 | 5 | 4 (6, 4, 13, 7) | N 2, S 1, R 2, K 7 |
| Ptolemaiovo nebe | Zajíc | 12 | 2 | 4 (1, 2, 3, 6) | N 1, K 2 |
| Ptolemaiovo nebe | Pes | 10 | 2 | 3 (3, 3, 4) | N 2 |
| Ptolemaiovo nebe | Prokyon | 1 | 1 | 1 (1) | – |
| Ptolemaiovo nebe | Argó | 40 | 6 | 7 (2, 12, 2, 8, 2, 2, 12) | N 3, S 2, R 2, K 9 |
| Ptolemaiovo nebe | Hydra | 22 | 4 | 1 (22) | S 3, K 2 |
| Ptolemaiovo nebe | Pohár | 6 | 1 | 1 (6) | – |
| Ptolemaiovo nebe | Havran | 6 | 1 | 3 (1, 1, 4) | N 1, K 1 |
| Ptolemaiovo nebe | Kentaur | 35 | 5 | 6 (19, 2, 5, 1, 5, 3) | N 4, S 1, R 2, K 4 |
| Ptolemaiovo nebe | Šelma | 12 | 2 | 3 (1, 5, 6) | N 1, K 1 |
| Ptolemaiovo nebe | Oltář | 4 | 1 | 1 (4) | K 1 |
| Ptolemaiovo nebe | Jižní koruna | 4 | 1 | 1 (4) | – |
| Ptolemaiovo nebe | Jižní ryba | 9 | 2 | 1 (9) | S 1 |
| Hvězdy Solné mělčiny | Brodařova lampa | 5 | 1 | 2 (2, 3) | N 1 |
| Hvězdy Solné mělčiny | Brodařská hůl | 5 | 1 | 1 (5) | K 1 |
| Hvězdy Solné mělčiny | Solné hrablo | 5 | 1 | 2 (2, 3) | N 1 |
| Hvězdy Solné mělčiny | Nůše | 5 | 1 | 3 (1, 1, 3) | N 1 |
| Hvězdy Solné mělčiny | Rákos | 5 | 1 | 2 (2, 3) | N 1 |
| Hvězdy Solné mělčiny | Solná pec | 6 | 1 | 1 (6) | – |
| Hvězdy Solné mělčiny | Brodní kameny | 5 | 1 | 1 (5) | – |
| Hvězdy Solné mělčiny | Solný krab | 5 | 1 | 2 (3, 2) | N 1 |
| Hvězdy Solné mělčiny | Soumar | 5 | 1 | 2 (1, 4) | N 1 |
| Hvězdy Solné mělčiny | Lelek | 4 | 1 | 2 (1, 3) | N 1 |
| Hvězdy Solné mělčiny | Plochý člun | 5 | 1 | 1 (5) | – |
| Hvězdy Solné mělčiny | Měch na vodu | 6 | 1 | 1 (6) | – |
| Ukázka: Solná mělčina | Brodařova lampa | 6 | 1 | 1 (6) | – |
| Ukázka: Solná mělčina | Rákos | 6 | 1 | 2 (1, 5) | N 1, K 1 |
| Ukázka: Solná mělčina | Nůše | 6 | 1 | 1 (6) | S 1 |
| Ukázka: Solná mělčina | Solné hrablo | 4 | 1 | 2 (1, 3) | N 1 |
| Ukázka: Solná mělčina | Brodařská hůl | 5 | 1 | 1 (5) | S 1, K 1 |
