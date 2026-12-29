# Mirasky e2aad1b: Tereza A, dalekohled (syntetický uživatel, 29. 12. 2026)
34, Brno, čeština, 390×740, v posteli, levá ruka, unavená. Port 18811, čistý start, pak Day 30. Zvuk a plynulost nehodnoceny.
Tahy jsou syntetické a mezi nimi běží zpoždění nástroje (sekundy). U stupňů s ujíždějícím nebem to hru ztěžuje víc než živému člověku.

## Log
| # | Vidím / čekám / mate mě | Akce | SEQ |
|---|---|---|---|
| 1 | „Kresli od hvězdy ke hvězdě.“, zelený kroužek na začátku. Jasné. | Kasiopeja jedním tahem, 97 %, +70 | 7 |
| 2 | „Otevřít kartu“ je největší, jdu tam. Hezké, krátké. | Karta → Zmapovat další souhvězdí | 6 |
| 3 | Tři návrhy zdarma, vybírám Malou medvědici. | 98 %, +90 | 7 |
| T | Technik: Developer → Day 30 | | |
| 4 | Chci dalekohled. V nabídce není. Zkouším Knihu nebe → Mlhoviny a hvězdokupy. | Seznam 29 jmen, klepnutí na jméno nic nedělá. „Přicházejí samy po kreslení“, takže prý nemám co dělat. | 2 |
| 5 | Zkouším kartu Oriona, dole pod přehybem „Zaostři dalekohled“. | Otevřeno | 4 |
| 6 | Orion, stupeň 1: rozmazané barvy a „Otáčej hrubým kolečkem“. | 13 tahů, 3× Vyfotit (2× odmítnuto, zkoušela jsem i rozmazané), 84 % | 5 |
| 7 | Býk, stupeň 1: Plejády | 11 tahů, 1× Vyfotit, 98 % | 5 |
| 8 | Andromeda z karty: rovnou hledáček a čtyři kolečka. Uf. | Nechat na jindy (jen prohlédnuto) | 3 |
| 9 | Andromeda, stupeň 3 (technik): navíc okulár, nebe ujíždí, vzduch se chvěje | přes 40 tahů, 9× Vyfotit, bez fotky, vzdala to | 2 |
| 10 | Býk, stupeň 2 (technik) | 13 tahů, 3× Vyfotit, 88 % | 4 |
| 11 | Herkules, stupeň 4 (technik) | prázdný černý kruh | 1 |

## Úkoly
| Úkol | Našla sama | Pochopila | Dokončila | Důkaz |
|---|---|---|---|---|
| 1. První souhvězdí a dál | ano | ano | ano | „Hotovo: Kasiopeja“ 97 %, pak Malá medvědice 98 %, světlo 160 |
| 2a. Orion, st. 1 | ano, až na druhé místo | ano | ano | „Ostrost 84 %. Vyfoceno.“, na kartě „Tvůj nález“ |
| 2b. Býk, st. 1 | ano | ano | ano | „M 45 · Plejády. Ostrost 98 %“ |
| 2c. Andromeda, st. 3 | otevřel technik | ano, texty vedou | **ne** | „Tečka utekla z kroužku a hvězdy jsou čárky.“ |
| 2d. Býk, st. 2 | otevřel technik | částečně (kde je střed hvězdokupy?) | ano | „Ostrost 88 %. Na kartě zůstává ostřejší fotka.“ |
| 2e. Herkules, st. 4 | otevřel technik | ne | **ne** | prázdná obrazovka, chyba v konzoli |

**Blíží se?** U stupně 1 ano („Mlha houstne. Zkus druhou stranu.“, „Blízko.“). Daleko od ostrosti se ale obraz skoro nemění, ostré místo hrubého kolečka je úzké a snadno se přejede.
**Pozná úspěch?** Ano, zelený prstenec, jméno a procenta. **Otrava, nebo výzva?** Stupeň 1 příjemná výzva, stupeň 2 na hraně, stupeň 3 večer v posteli otrava.

## Chyby
1. **Závažná, pokud se ke stupni 4 hráč dostane (to nevím): stupeň 4 se nenačte.** `mirasky.vyber.otevriZaostri('Her',4)`: černý kruh, žádný text ani kolečka, jen Nechat na jindy a Vyfotit. Po 7 s stejné. Dvakrát u Her, jednou u `('Ori',4)`. `('Her',3)` funguje. Konzole: `TypeError: Cannot read properties of undefined (reading 'skvrna')`, zaostri.js, ovladani ← zacni ← obraz.onload. „Nechat na jindy“ vrátí zpět.
2. **Střední: vyfocené objekty zůstávají „neobjevené“.** Vyfoť M 42 u Oriona a M 45 u Býka, otevři znovu Kniha nebe → Mlhoviny a hvězdokupy. Pořád „Ještě neobjevené: 29“ a v seznamu Mlhovina v Orionu i Plejády. Jestli je to záměr (jiný druh nálezu), hráčka to nepozná.
3. **Střední: „Je to ostré. Vyfoť.“ svítí i nad zjevně rozmazaným obrazem.** Býk st. 1, po dotočení hrubého kolečka, ještě před jemným. U Oriona z toho bylo 84 %.
4. **Drobná:** Orion st. 1: „Blízko. Dolaď jemným kolečkem.“ zůstává, i když jemným točím špatně a obraz se horší. „Zkus druhou stranu“ nepřišlo.
5. **Drobná:** Býk st. 2: mimo střed je vidět rovný spodní okraj fotky.

## Jazyk
- „Vyfoceno. Najdeš to na kartě souhvězdí.“ → „Vyfoceno. Fotku najdeš na kartě souhvězdí.“
- „Přicházejí samy po kreslení, jen ne za úplňku a pár dní kolem něj.“ → doplnit, že dalekohled je na kartě souhvězdí.

## Jména na obloze (tři přiblížení)
- Tmavý obrys mají a přečtu je i přes čáry a hvězdy. Mezi sebou se nepřekrývají, ani na nejmenší mapě.
- Názor: leží přes vlastní obrazec. Nejhorší Kasiopeja (zakrývá většinu W), při oddálení Malá medvědice. Ještěrka se při oddálení dotýká čáry Andromedy.
- Drak je na všech třech pohledech nakreslený bez jména, Perseus ho při největším oddálení ztratí.

## Výtky (názor)
1. Dalekohled není v nabídce ani v Knize nebe. Pomohlo by klepnutí na jméno mlhoviny → karta souhvězdí.
2. Skok z dvou koleček na čtyři a hledáček (už třetí objekt z karty) přišel bez varování.
3. „Ostré, ale zrovna se chvěl vzduch.“: třikrát odmítnuto, i když jsem mířila dobře. Působí to jako náhoda.
4. Nebe ujíždí už při ladění, ale řekne se to až při focení. Než doladím ostrost, objekt je u kraje.
5. U hvězdokupy přes celý obraz nevím, co je „doprostřed“. Pomohl jen malý hledáček.

## Potěšilo
- První tah bez vysvětlování. Žádný odpočet ani nabídka přes celou obrazovku (při focení st. 2 a 3 ale běží prstenec).
- Špatná fotka nic nestojí a text řekne, co zkusit. Plejády se krásně vynoří. „Na kartě zůstává ostřejší fotka.“

**Hlasem Terezy:** „Orion a Plejády super, to bych dělala každý večer. Ale jak tam přibyl hledáček, čtyři kolečka a ještě mi to ujíždělo, tak jsem to zavřela a šla spát.“

**Nevyzkoušeno:** dokončení st. 3 (může za to i zpoždění nástroje), ovládání st. 4, tah po obrazu místo koleček, skutečný prst, zvuk, vibrace. Konzole: jen chyba 1 (třikrát). Na konci testovací postup smazán přes Developer.
