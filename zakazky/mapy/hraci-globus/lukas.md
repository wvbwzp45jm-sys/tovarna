# Mapemo: Lukas A (perfekcionista), syntetický uživatel

27. 12., skutečné sestavení (dist/mapemo-osh, čeština, 390x844, host hrac-lukas.localhost). Stav připraven vývojářskou volbou "předposlední" (chybí Rusko). Obkreslení přeskočeno přes `mapemo.nakresli(); mapemo.hotovo()`, takže obtížnost kreslení, hodnocení hvězd a plynulost animací neověřeny. První pokus o přípravu kopie nebyl použit.

## Log (SEQ 1 až 7)
1. Atlas, "Evropa 40 ze 41" > "Vybrat další zemi" (7) > Rusko předvybrané > "Kreslit Rusko" (7).
2. Výsledek: 3 hvězdy, 100 %, odemčená karta > "Další".
3. Závěr "Evropa je celá": prázdná mapa, země se vybarvují s počítadlem (snímek "17"), pak razítko EVROPA 41/41. Pod mapou: 41 zemí; 88 % průměrná přesnost; Rusko nejpovedenější, 100 %; 53 dní od první kresby. Tlačítka "Vybrat další zemi" a "Sdílet obrázek".
   - "Čísla mi říkají, že mám všechno, ale ne na výbornou: 88 %. Kde mi chybí? To neřeknou."
4. "Sdílet obrázek" > náhled (nadpis, 41 zemí, 88 %, mapa s razítkem, logo) > "Zavřít" (7). Nic neodesláno.
5. history.back() po doběhnutí závěru: atlas, ale posunutý na Asii ("Asie 0 z 43, celý svět 41 ze 167"). (4)
6. "Vybrat další zemi" > Mongolsko / Írán > Mongolsko, dvě fáze ("Teď jen s body") > 3 hvězdy.
7. "Do atlasu" nevedlo do atlasu, ale na "Pěkná práce" (42 zemí, asi 87 100 km, umíš bez bodů 40 zemí). Druhé "Do atlasu" už ano. (5)
8. Atlas stál na Asii, nic o oslavě. Otevřel jsem přepínač světadílů (bez počtů a razítek) > Evropa > pod mapou "Přehrát oslavu". (4)
9. "Přehrát oslavu" > během animace history.back() > atlas Evropy (stav `oslava` > `atlas`). (6)
10. Znovunačtení adresy: atlas (Asie), `obrazovka={"o":"atlas"}`, po 6 s závěr sám nevyskočil.
11. Asie: sjet atlas dolů > "Asie zamčené · 1 z 43" > rozbalit: Mongolsko, Írán, Saúdská Arábie, pod nimi "Ostatní tvary jsou zatím zamčené". (5)
12. Klepnutí na Afghánistán: nabídka "Zdarma už máš: Mongolsko, Írán, Saúdská Arábie", Asie 59 Kč, atlas 199 Kč. Zavřeno, nic nekoupeno. (6)
13. Hledal jsem země bez 3 hvězd: seznam Střední Evropy hvězdy neukazuje; detail Německa ukazuje 2 ze 3. (2)

## Úkoly
| # | Úkol | Našel sám | Pochopil (vlastními slovy) | Dokončil | Důkaz |
|---|---|---|---|---|---|
| 1 | Poslední země a co dál | ano | ano: Evropa je celá, 41 zemí, průměr 88 %, Rusko za 100 %, 53 dní; kam dál mi závěr neřekl | ano | závěrečná obrazovka, razítko 41/41 |
| 2 | Obrázek pro kamaráda a další země | ano | ano | ano (jen náhled) | náhled; Mongolsko 3 hvězdy, svět 42 |
| 3 | Pustit závěr znovu, nevyskočí sám | ano, na druhý pokus | ano: "Přehrát oslavu" je v atlasu jen u Evropy | ano | oslava běžela; po načtení `o:atlas` |
| 4 | Seznam Asie a co je zdarma | ano | ano: zdarma Mongolsko, Írán, Saúdská Arábie; slovo "zdarma" až v nákupní nabídce | ano | seznam a nabídka |

Systémové Zpět: během (přehrané) oslavy > atlas Evropy; po doběhnutí prvního závěru > atlas na Asii. Zpět během prvního, automatického závěru neověřeno.

## Chyby a sporná místa
Pád ani zaseknutí jsem neviděl.
1. "Do atlasu" (výsledek Mongolska, první země po závěru) otevře "Pěkná práce", ne atlas. Zopakovat: dokreslit zemi na konci dne a klepnout "Do atlasu".
2. Seznam zemí v atlasu: hlavička "Asie zamčené · 1 z 43", přitom jedna země je nakreslená a další dvě jsou volné. Zopakovat: atlas, sjet dolů.
3. Nákupní nabídka Asie: "Přibude: 39 zemí · Palestina" čtu jako překlep nebo useknutý text.

## Výtky
1. **Nenajdu, co mi chybí do 3 hvězd.** Závěr (88 %) ani seznam zemí hvězdy neukazují. Německo má 2 a zjistil jsem to jen otevřením detailu. "Mám kvůli tomu otevřít 41 zemí po jedné?" Tady bych to nejspíš vzdal.
2. **Detail Německa neříká, proč jen 2 hvězdy**, místo toho "zopakuješ za 5 dní" (tlačítko "Kreslit" tam ale je).
3. **"Umíš bez bodů 40 zemí" ze 42** a neřekne, které dvě neumím.
4. **Závěr nemá další cíl.** "Vybrat další zemi" nic neřekne o Asii ani o tom, že tam jsou zdarma jen tři. Mapa plná zámků mě pak překvapí.
5. **"Přehrát oslavu" je schované.** Po závěru i po spuštění stojí atlas na Asii, razítko ani tlačítko nejsou vidět.
6. "Nejpovedenější Rusko, 100 %" je jen ta právě nakreslená; jestli mají 100 % i jiné, nepoznám (neověřeno).

## Co potěšilo
1. Závěr: země naskakují s počítadlem a nakonec razítko. Konečně odměna.
2. Obrázek ke sdílení je čistý a srozumitelný i pro někoho, kdo hru nezná.
3. Oslava po znovuspuštění neotravuje, jde přehrát a Zpět z ní funguje.

## Jako recenze
"Krásná mapa a ten konec Evropy je paráda. Ale chci tři hvězdy všude a appka mi neukáže, kde je nemám. Přidejte filtr."
