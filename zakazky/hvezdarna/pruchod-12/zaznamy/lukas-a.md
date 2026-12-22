# Lukas A: průchod D4 (commit db6eb66)

Persona: Lukas, 38, Lipsko, němčina, 430 px, večerní hraní, chce výzvu, sbírá 3★. Varianta A: hraje dál a k 3★ se vrátí později.
Soubor položek: `lukas-a.json` (215 z 215). Release port 18812, atrapa 18912, localhost.

## Jak se testovalo (a co to zkresluje)

- Před částí A jsem přečetla kus hlášení `lukas-b.md`. Část A proto není úplně nezávislá.
- Tahy a gesta jsou syntetické PointerEvents (tažení nástroje neposílá pointermove). Skryté okno zastavovalo requestAnimationFrame, nahradila jsem ho setTimeout.
- Část B běžela hlavně na atrapě s připraveným stavem a posunem času (`meta.ladeni.posunH`). Offline, chybějící data a omezený pohyb jsou emulované (podvržený fetch a matchMedia), ne skutečná síť a systém.
- Snímky obrazovky nástroj neumí uložit, `snimky/lukas-a/` je prázdná. Důkazy jsou citované texty z obrazovky.
- Před pokynem o stahování proběhlo jedno skutečné stažení souboru se statistikou (F95). Potom už jen odchyt ve `window.__stazeno`.
- Test importu (F76) přepsal na portu 18812 můj postup z části A. Šlo o moje testovací data.

## Část A: hraní bez soupisu

1. První spuštění: hned Kassiopeia, „Zieh von Stern zu Stern.“, dole „Sprache: Deutsch“, žádný souhlas. Tah na 3★, +100. Při přerušení nápověda „Mach bei Ruchbah weiter. Es eilt nicht.“ a tlačítko „Genug“.
2. Výsledek: „Nach oben ziehen: Details, Teilen, Gute Nacht“, po vytažení vysvětlení hvězdiček a „Heute über dir · 1 von 8“.
3. Karta Kassiopeia: kdy je vidět, rekord 100 %, jak ji najít, fotky, příběh, jiné kultury.
4. Mapa „Wohin jetzt?“, Fuhrmann 1/2 na 3★, pak „Nächstes Stück heute um 8:15“.
5. Druhá návštěva (+17 h): „Willkommen zurück. Inzwischen sind 3 Stücke dazugekommen.“ Fuhrmann 2/2 na 3★. Widder odbytý tah, 2★ a +89 bez vysvětlení, co bylo nepřesné. Na kartě „★★☆ 79 %“ a žádné „zmapovat znovu“.
6. Třetí návštěva (+41 h): rychlokvíz 3/3 (+20), Perseus na 3★, menu, Für Licht (koupený zvěrokruh), obchod s oblohami (cenu nejde načíst), Heute Nacht, denní Widder znovu na 3★, „Serie: 1“.

### Kde jsem se zarazila za Lukase

- „13 % · +1“, „38 % · +1“: nevím, čeho je to procento a co je +1.
- 2★ místo 3★ bez důvodu a bez opravy (známé 33, schváleno k úpravě).
- „In ein paar Tagen: Fuhrmann, Kassiopeia und Widder.“ po kvízu: co za pár dní?
- Für Licht: věta „Öffnet sich, sobald du … fertig hast (geschafft: 4)“ hned vedle tlačítka za světlo, podmínka není na první pohled jasná.
- Štítek „Mirasky“ vlevo nahoře na výsledku nic nedělá.

### Kde by přestal a vrátil by se

Nepřestal by hned. Skončil by, když dojdou kousky, a vrátil by se další večer (denní souhvězdí, série, nové skupiny). Riziko: tah po čárkované cestě je pro něj lehký. Druhé riziko je 2★ bez vysvětlení; po druhém takovém výsledku by ho to odradilo.

## Chyby

| položka | co se stalo | jak to zopakovat | závažnost | důkaz |
|---|---|---|---|---|
| O25 | Popis oblohy Ptolemaia v seznamu končí uprostřed: „… im Almagest (2.“ (nejspíš se řeže u první tečky) | de, menu → mapa → Himmel · ändern, řádek „Der Himmel des Ptolemäus“ | drobná | na release i atrapě |

Blokující ani vážnou chybu jsem nenašla.

Jednou, neopakováno: popisek Jungfrau na mapě uříznutý pravým okrajem při 360 px (drobná).

## Záměr nebo vzhled (názor persony)

- Rozbalený výsledek ukazuje hvězdičky a světlo dvakrát: dlaždice a pod nimi řádek „★★★ · +100 Licht“.
- Po chybě při startu je 12 s jen „Der Himmel lädt“, teprve pak hlášení.
- Offline je na mapě řádek „Himmel“ bez jména oblohy (seznam pak srozumitelně řekne, že se nenačetl).
- Santa přeletí jen asi 8 s po dokončeném souhvězdí, snadno ho minout.
- U vláčku družic (stupeň 3, velké souhvězdí) se neukáže jeho vysvětlení, přebije ho věta o velikosti.
- Mlha stupně 5 je vizuálně skoro neznatelná.
- Po třech přeskočeních kvízu se počítadlo příležitostí neuloží, když hráč hru jen otevře a zavře.
- Kalendář rojů ukazuje jen rok („Ursiden 2026 · 6 von 8“), soupis čeká datum.
- S48: soupis čeká anglický text u placených obloh, ve hře je německý. Soupis je zastaralý.

## Ověření oprav

| číslo | výsledek | důkaz |
|---|---|---|
| 1 | drží | „Genug“ po jedné hraně, po obnovení hrana zůstala |
| 2 | drží | po změně šířky Kassiopeia zůstala hotová |
| 3 | drží | přepínač upozornění jde zapnout ve 2. návštěvě |
| 4 | drží | po 88/88 šel M 31 spustit, +120 |
| 8 | drží (co jsem zkusila) | 200 %: tah, výsledek a karta bez překryvu nadpisu |
| 9 | drží | po obnovení sítě (emulace) se karta načetla |
| 16 | drží na 600 a 1024 px | list vedle oblohy, menu a světlo volné; 840 nezkoušeno |
| 20 | drží | 200 %: „Genug“ vodorovně |
| 21, 35 | drží | „8 h“ i „8 h 0 min“ |
| 24 | drží | po vypnutí polohy zůstala ruční šířka |
| 34 | drží | „Sti“ nabídne jen Stier a Grabstichel |
| 37 | drží | „Manuell gewählte Breite: 50° südlicher Breite.“ |
| 47 | drží | 360×740: štítek Jasné noci vidět |
| 48 | drží | tr a id bez českých vět ve zdrojích |
| 49 | drží v de | 360 px: datum a čas celé (jiné jazyky nezkoušeny) |
| 50 | drží | M 40 „Doppelstern“, M 24 a M 73 správně |
| 51 | drží | štítek „Aktiv“ text nezužuje |
| 52 | otázka | - |
| 53 | drží | 88 karet při 390 px a 160 % (de, ru) bez posunu do stran; Messierovy karty ne všechny |
| 54 | drží | 640×360 a 844×390: kousek vyplňuje plochu |
| 55 | drží | Zen: ve výsledku bez čísel (jen cena „60 Licht“ a „×2“) |
| 56 | drží | 160 % de a ru: nadpisy se nelámou uprostřed slova |
| 57 | drží | „Kopieren ging nicht. Der Code ist markiert…“ |
| 58 | soupis | - |
| 59 | drží | 5° a 50° j. š. ráno mapa něco nabídne (0° nezkoušeno) |
| 60 | drží | ja 320 px 160 % atlas vodorovně |
| 61 | drží | štítek nepřekrývá nadpis, ja 320 px 200 % nadpis mapy vodorovně |
| 62 | drží | Andromeda po „Am Himmel zeigen“ celá v obraze |
| 63 | drží | po dílčím kousku nápověda neslibuje Teilen |
| 64 | drží | „der Äquator“ |
| 65, 66 | otázka | - |
| 67 | neopraveno (stav „opravit“) | hláška o hotových skupinách visela i na „Für Licht“ |

## Neověřeno

- Jen telefon: O49–O54, F71, F77, F101–F107, S07, S34, S38.
- S48: podmínka ze soupisu nenastala.
- Částečně: F28 (odchod zpět z mapy), S36 (fotky bez sítě), F15 a F16 (hlavně podle věty ve hře), F100 (jen plán v uložení, nic se nedoručuje).
