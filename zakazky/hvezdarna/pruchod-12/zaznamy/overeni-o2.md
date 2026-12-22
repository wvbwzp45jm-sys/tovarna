# Ověření před nočním TestFlightem (nezávislý hráč), sestavení ad85cbc

22. 12. 2026, release `dist/pruchod-o2` na portu 18820, cs, 390×768 (bod 78 i 640×360). Kód hry neměněn, nic necommitováno, nic se nestáhlo.

## Jak se hrálo
- Část tahů skutečným tažením nástrojem (celý první kousek Kasiopeji), většina syntetickými pointer událostmi na plátně podle vykreslených spojnic. Na telefonu neověřeno.
- V panelu prohlížeče se občas zastavil requestAnimationFrame (skrytý panel): snímek pak ukazoval starý obraz. Nahradil jsem ho časovačem. Není to nález.
- „Připravený stav“ = úprava uložení na `/prazdna`.

## Hlavní část
| bod | drží | nedrží | neověřeno | důkaz |
|---|---|---|---|---|
| 1a lepší pokus zvedne rekord | ano | | | Kasiopeja celky.Cas 0,9238 → 1. Perseus (2 kousky) 0,8569 → 1, i při obnovení hned po tahu |
| 1b horší pokus nezhorší nic | ano | | | Cas po ★★ zůstal 0,9238 / 1, Per po ★ 0,8569, po podržení hvězdy (0★) Per 1; odemčení, postup 5/8, n beze změny |
| 1c žádné světlo navíc | ano | | | 90 → 90, 194 → 194, 327 → 327 přes řadu opakování a obnovení |
| 1d zavření/obnovení uprostřed | ano | | | Obnovení s rozkresleným obrysem: rekord beze změny, hra otevře další kousek. Menu → Souhvězdí → zpět vede na mapu. „Stačí“ uprostřed: „Perseus · 3 z 8“, uložení beze změny |
| 1e jiné rozdělané zůstane | ano | | | rozdelane iau:Ari (s 0,1,2, p 0,4) stejné před i po opakování Kasiopeji a po obnovení, „Pokračuj od Bharani“ |
| 1f zamčená jako dřív | ano | | | připravený stav (Ari odemčení pryč, celky 0,2): „Zmapovat znovu a odemknout“, po tahu odemčeno, rekord 0,95, světlo beze změny. Pokus pod 0,40 u zamčeného jsem nezkoušel |
| 1g prázdný zásobník | ano | | | zásobník 0 až 0,05: opakování jde |
| 2 karta = atlas = profil | ano | | | 100 % / 3, 90 % / 2, 86 % / 2 hvězdičky; profil „Hvězdičky za přesnost: 7“ = 3+2+2. Viz drobnost B |
| 2 horší + lepší kousek není 100 % | ano | | | Perseus: kousek ★★ (0,714) a ★★★ (1,0) → 0,8569, karta 86 % |
| 2 staré uložení bez meta.celky | ano | | | připravený stav (rekordy Cas 0,95, Per 0,99): Cas 95 %, Perseus řádek rekordu skrytý, atlas „hotovo“ bez hvězdiček, profil 3, bez chyby |
| 3 čistý start | ano | | | tah, obnovení uprostřed, výsledek, karta, menu, Nastavení, Za světlo, Oblohy, zpět, obnovení. V konzoli jen 404 z mé stránky /prazdna |
| 4 kvíz | ano | | | 1. přeskočení „Kvíz vypneš v Nastavení.“, 2. (o dva herní dny) bez hlášky (připravený stav) |

## Kratší část
| bod | drží | nedrží | neověřeno | důkaz |
|---|---|---|---|---|
| 67 hláška přes obrazovky | ano | | | zmizí po zavření obchodu (tlačítkem i Zpět), v menu, Nastavení, profilu, atlase a na kartě není |
| 70 mapa po řetězu | ano | | | Beran (pod obzorem, celá mapa) → Vozka 1/2 → Vozka hotovo: mapa přiblížená na Vozku |
| 72 filtr Rozdělaná | zavřená skupina ano | rozdělaný první kousek | | viz A |
| 78 „↑ 1 další“ | ano | | | 640×360, Kasiopeja celý obrys, všech 5 hvězd vidět, šipka není |
| 81 „Načítám oblohu“ pod chybou | ano | | | podvržený pád data.json: jen „Hra se nespustila…“ |
| 77 useknutý HUD (390) | ano | | | denní souhvězdí a opakování „bez světla“, ukázka „Velká medvědice (Kallistó) / bez světla“ celé |
| 19 věta o kvízu | ano | | | viz bod 4 |
| 32, 33 | ano | | | viz body 1 a 2 |
| 68, 69, 71, 73, 75, 76, 79, 80 | | | mimo zadání | |

## Nálezy
**A. drobná (72): „Rozkreslená“ je prázdná, i když je první kousek rozdělaný.** Smazat uložení, spustit hru, v Kasiopeji spojit 3 hvězdy, „Stačí“ (výsledek „3 z 5 hvězd · zbytek počká“), menu → Souhvězdí → Rozkreslená: „Zatím tu nic není.“ Zopakováno 2× (i Beran). Příčina: `atlas.js` `cast` počítá jen `postup > 0`, ne `meta.rozdelane`.

**B. drobná, kosmetická: „★★☆ 90 %“.** Přesnost 0,895 až 0,8999 se na kartě zaokrouhlí na 90 %, ale hvězdičky jsou dvě (tři od 0,90). Viděno u Berana (0,8955).

**C. drobná, vzhled: hláška leží přes jiný obsah.** „Kvíz vypneš v Nastavení.“ překryje nápovědu nového stupně („Nové: čárkovaně…“). „Všechno z otevřených skupin…“ v obchodě Za světlo překryje tlačítko „Vyměnit za 60 světla“, dokud nezmizí.

**Postřeh (záměr?):** u vícekouskového souhvězdí výsledek „Hotovo: Perseus“ ukazuje ★★★ (poslední kousek), karta hned potom ★★ 86 % (celek).

## Závěr
Do TestFlightu pustit. Nic blokujícího ani vážného; A až C mohou počkat.
