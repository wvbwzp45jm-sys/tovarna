# Výběr ze tří všude a meteory (Vojta 22. 12. večer, přes Minii)

## 1. Výběr ze tří souhvězdí všude
Vojta: „když jdeš z karty, tak si můžeš vybrat ze 3 souhvězdí, ale když pokračuješ přímo po dokončení předchozího souhvězdí, tak si nemůžeš vybrat. Berme to tak, že všude si můžeš vždycky vybrat ze 3 souhvězdí.“
- Každá cesta, která začíná NOVÉ souhvězdí, vede přes stávající výběr „Kam teď?“ (ukazMapu, ukazVolby, navrhy). Nic nového nekreslit.
- Rozdělané souhvězdí pokračuje dalším kouskem rovnou, výběr se neukazuje.
- Méně než tři zbývající: ukázat, kolik jich je. Jedno: také výběr s jedním, nebo rovnou? Popsat a navrhnout.
- Sepsat všechny cesty (výsledek, karta, atlas, mapa, menu, návrat po 15 min, upozornění, denní, Messier, placené oblohy, ukázka, první návštěva) a u každé dnešek a nový stav. Kde výběr nedává smysl, návrh Minii.
- Světlo, čekání na kousek a pořadí skupin beze změny (ekonomika jde přes Výzkum).

### Cesty k dalšímu souhvězdí (hotovo 22. 12., kromě řádků „beze změny“ ověřeno ve hře)

Pravidlo v kódu je na jednom místě: `vyberDalsi()` v hra.js. „Dřív“ začínalo souhvězdí, které hra sama vybrala podle pořadí skupin.

| Cesta | Dřív | Nově |
|---|---|---|
| Výsledek po dokončeném souhvězdí, kousek připravený | „Další kousek“ hned začal souhvězdí podle hry | „Zmapovat další souhvězdí“ → výběr ze tří |
| Výsledek po dílčím kousku | „Další kousek“ → další kousek | beze změny |
| Výsledek, žádný připravený kousek | „Dobrou noc“ → mapa s výběrem | beze změny, vybrat jde i předem („Vybráno · další kousek za 45 min“) |
| Dokončené, jiné souhvězdí rozdělané | podle pořadí skupin | výběr, rozdělané je první a předvybrané |
| Výsledek po „Zmapovat znovu“ | „Další kousek“ podle hry | rozdělané nebo vybrané pokračuje, jinak výběr (popisek se řídí tím) |
| Karta hotového, „Zmapovat další souhvězdí“ | výběr | beze změny |
| Karta, album: „Zmapovat: X“ | rovnou X (hráč si ho vybral) | beze změny |
| Mapa, výběr „Kam teď?“ | tři návrhy | beze změny |
| Menu → Obloha | mapa s výběrem | beze změny |
| Atlas | otevře kartu nebo mapu, sám nezačíná | beze změny |
| Otevření appky, upozornění, návrat po 15 min, po kvízu | rovnou kousek podle hry | vybrané nebo rozdělané rovnou, jinak výběr |
| Zbývají dvě nebo jedno | podle hry | výběr se dvěma, nebo s jedním |
| Otevřené skupiny hotové | mapa a Za světlo | beze změny |
| 88 z 88, Messier | další objekt rovnou | beze změny |
| Denní obrys | jeden daný obrazec | beze změny |
| První návštěva | dané první souhvězdí, pak výběr na mapě | beze změny |
| Jiná obloha, úplně první kousek | první obrazec rovnou | beze změny; další už přes výběr |
| Ukázka placené oblohy | jeden obrazec | beze změny |

**Kde výběr nedává smysl (návrh):** první návštěva (nejdřív se učí kreslit), denní obrys (jeden pro všechny), ukázka (jeden obrazec) a poslední jediné souhvězdí. To poslední dnes výběr s jednou volbou ukáže, protože zadání říká ukázat, kolik jich zbývá; přeskočit ho by ušetřilo jedno klepnutí. Messier má pořadí podle jasu a výšky, výběr ze tří by byl nová obrazovka, nechat na později.

## 2. Meteory
Vojta: „Meteory lítají hrozně dole, měly by spíš lítat ze zhora, z jednoho místa, když říkáme, že vylétávají z Medvědice a můžou lítat na různý směry, ale neměly by jako lítat tak moc dole.“
- Jeden radiant v horní části obrazovky (pod horní lištou). Dráhy z něj se rozbíhají různými směry, meteor začíná kus od radiantu, prodloužená dráha jím prochází. Většina letu v horní a střední části, nic přes nápovědu a tlačítka.
- Radiant sedí s textem „Létají od souhvězdí X“ u všech rojů v datech.
- Pohodlně chytit na 320 px (výšku i šířku): cíl klepnutí aspoň 44 px, meteory se nepřekrývají, nezačínají u kraje.
- Počet, délka a světlo za meteor beze změny.

Vojta: „když chytáš meteority, tak na konci bys měl mít animaci, kolik jsi jich chytil a jaké světlo za to dostáváš.“
- Po roji krátká závěrečná animace: počet chycených a získané světlo. Klepnutí přeskočí. Nula chycených: vlídně, bez oslavy. Omezit pohyb: stejný obsah staticky. Čtečka přečte jednou.
- Návrh do doby, než odpoví Design: chycené meteory se rozsvítí jeden po druhém u počtu „6 z 8“, pak se počítadlo světla dočte na „+12 světla“; celkem nejvýš asi 2 s.
