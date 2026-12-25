# Mirasky: dalekohled s kolečky (25. 12. 2026)
Vojta po zahrání zkoušky: „Je to v pohodě, začni to implementovat.“ Dřív: „kdy musíš točit více koleček a různě ostřit … Ať to není easy“. Obtížnost nech přesně podle prototypu.
Prototyp a důvody: `~/kod/vyzkum/prilezitosti/idle-s-novym-pravidlem/dalekohled/kolecka/` (`KOLECKA.md`, `zdroj.html`, tabulka `T`, `hraci.js`). Režim **Postupně**. Přepínač A/B/C do hry nepatří.
Kde: `~/kod/mirasky-zaostri`, větev `zaostri`. Obrazovka, nabídky, karta a uložení už stojí v `hra/zaostri.js`; ovládání tam má rozhraní v hlavičce. Rozhraní smíš upravit, posuvník nahradíš.

## Stupně
| Stupeň | Co hráč dělá | Objekty (souhvězdí) |
|---|---|---|
| A | hrubé a jemné ostření | otevřené hvězdokupy a M24: Aur CMa Cas Cnc Cyg Gem Hya Mon Per Pup Sco Sct Sgr Tau; řídké kulové Oph Sge |
| B | navíc hledáček, dvě kolečka míření, chvění, ujíždění při focení | mlhoviny Lyr Ori Vul; husté kulové Aqr CVn Cap Com Her Lep Peg Ser |
| C | navíc okulár a natočené osy | galaxie And Cet Dra Leo Psc Tri UMa Vir |

Rozdělení drž jako data u jedné tabulky, test hlídá všech 35.
**Učí se jen jedna věc navíc:** skutečný stupeň = nejvýš o jeden vyšší než nejvyšší, který už hráč dokončil. První nález je tedy vždy A, i kdyby šlo o galaxii. Při „Zkusit ostřeji“ stupeň stejný, později může být vyšší.
Čísla `T` přenes beze změny a nech je na jednom místě. Obtížnost patří ke stupni, ne k pořadí objektu; sílu ostření, skvrnu a jas můžeš doladit podle fotky, jen aby byla vidět (přesný výřez a jas po objektech ve druhém kole).

## Pravidla
1. **Ostrost se ukládá** k nálezu (0 až 100), drží se nejlepší. Pokus s horším výsledkem ji nezhorší. Starší nález bez ostrosti = plně ostrý. Poškozená hodnota nic neshodí, přenos ji nese.
2. **Fotka na kartě zůstane tak ostrá, jak byla vyfocená**; karta řekne ostrost a nabídne „Zkusit ostřeji“, když je pod 98. Nic, co hráč na kartě dnes vidí, nezmizí.
3. **„Nechat na jindy“ je vidět vždycky,** i během focení. Světlo, kreslení ani další souhvězdí na tom nezávisí, prohrát nejde.
4. Nápovědy podle posledního kola prototypu, i „Mlha houstne. Zkus druhou stranu.“ Nápověda nikdy nesmí lhát o skutečném stavu.
5. **Jeden prst** na všechno, kolečko nejmíň 44 px, při 320 px bez přetečení, písmo 200 %, telefon na šířku, tablet.
6. **Čtečka a klávesy:** kolečka `role="slider"`, slovní stav po každém kroku, při ovládání klávesami nebe neujíždí a vzduch se nechvěje. Pozor: `Gestures` se nesmí prát s posunem stránky. Vyfocení jde dokončit i bez zraku.
7. **Omezený pohyb:** bez chvění a třesu; ujíždění zůstane, ale klidné.
8. **Výkon:** jedna smyčka, která na skryté obrazovce a po zavření stojí. Rozmazání velkého prvku na starším Androidu je největší nejistota: drž málo vrstev, rozostřuj menší předlohu, měř dobu snímku při 6× zpomaleném procesoru a napiš čísla. Když se nevejde do 33 ms, zvol levnější cestu (předem připravené stupně rozmazání).
9. Kredit fotky pořád vidět, plus věta, že fotka je z velké hvězdárny a malý dalekohled ukáže méně.
10. Zvuk a vibrace jen přes to, co hra už má a co řídí Nastavení.
11. Vzhled jen z proměnných a komponent Smaragdu, konečnou podobu koleček dodá Design (vykreslení kolečka drž v jedné funkci).
12. Texty: klíče `za_*`. Česky a anglicky hned, ostatních 18 jazyků až bude znění konečné, ale v první verzi už **nesmí** spadnout do prázdna (náhradou je angličtina, jen pokud to texty hry dovolují; jinak přelož rovnou).

## Přepínač
`hra/vydani.json` „zaostri“: nová hodnota `"zkusebni"` = zapnuto ve zkušebním sestavení (TestFlight), v ostrém sestavení vypnuto a modul v něm není. `true` = všude, `false` = jen Developer. Nastav `"zkusebni"`. V Developeru přidej tlačítko, které otevře dalekohled na zvoleném objektu a stupni, ať jde ladit bez dokreslování.

## Meze
Žádné nativní změny, balíčky ani změna sit-sdk. Start 760 kB, `hra.js` 286 720 B: všechno do líného modulu. Nic se nestahuje. Hranice „nikdy při první návštěvě u prvních dvou souhvězdí“ a „nejvýš jedna nabídka navíc“ platí.

## Pořadí
1. **První hratelná verze** se všemi třemi stupni, česky a anglicky plus náhrada, celé testy. Tahle půjde do TestFlightu.
2. Umělí hráči (netrpělivý u mlhoviny, 70letý hráč, perfekcionista), Design, 20 jazyků, výřez a jas každé fotky.
