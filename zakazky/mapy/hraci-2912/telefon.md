# Mapemo, telefony, 29. 12. (syntetický uživatel)

Sestavení `dist/mapemo-hraci` (Developer ukazuje bc72be1), `?lang=cs`, tři čistá uložení (p1a, p1b, p1c). Je to hypotéza, ne důkaz.

Omezení testu:
- Tahy v nástroji jsou rovné úsečky, takže o přesnosti kreslení nic neříkáme.
- Domovská země vyšla USA podle jazyka prohlížeče. To nepočítáme jako nález.
- Developer: použit jen u Milady („Continent: one shape left“), poslední tvar nakreslila sama.
- Nákup se nedokončil, jen se otevřela a zavřela nabídka.
- Nastavenou velikost okna nástroj několikrát shodil, nastavila se znovu.
- V konzoli nebyly chyby (kontrolováno u p1a a p1c, u p1b jednou).

## Klára, 34, učitelka, 390×844
- Změnila domovskou zemi na Česko (hledání bez diakritiky funguje). Nakreslila Česko a Polsko, otevřela kartu Polska.
- Dohrála: Praha v „Pokládat města“, vedle 14 km.
- Zasekla se v režimu „jen body“: klepala na kroužky, všechny se vyplnily a nic dalšího se nestalo.
- V záložce „Města“ na atlase viděla jen šedé tečky beze jmen. Klepnutí nic neudělalo. Města našla až přes seznam pod mapou.

SEQ: výběr země 6, obtažení 6, jen body 2, karta 6, města na mapě 3.

„Obtahování je fajn, ale když jsem na ty puntíky klepala, zčernaly a myslela jsem, že se to seklo.“

## Tomáš, 14, 320×568
- Zpět z úvodu vede do atlasu.
- Zpět uprostřed kreslení čáru uloží, tlačítko „Dokreslit“ funguje.
- Zamčené Česko otevře nabídku, křížek ji zavře.
- Zkusil „Vyhodnotit takhle“ po dvou úsecích: 0 %, a hra mu píše, ať čáru dotáhne, i když to už nejde.

SEQ: zpět 6, hledání 5, nabídka 4, vyhodnocení 3.

„Dal jsem jednu čáru, mám nula procent a kartu stejně dostanu? Tak proč kreslit.“ (karta s 0 % ověřena na Rakousku v uložení p1a)

## Milada, 67, 375×667, písmo 160 %
- Písmo se přepne hned, v nastavení se nic neuřízlo.
- Glóbus našla tlačítkem „−“, dá se otáčet.
- Dokreslila Trinidad (61 %) a přišla oslava Severní Ameriky.
- Po oslavě čekala další světadíl, tlačítko „Vybrat další zemi“ ale nabídlo státy USA.
- Celkový pokrok se čte špatně: dvě počítadla v jednom tlačítku na čtyři řádky.

SEQ: písmo 6, glóbus 4, pokrok 3, oslava 6, co dál 3.

„Oslava je pěkná. Jenže pak mi to strká Kalifornii a já chtěla do Evropy.“

## Nálezy

| # | druh | záv. | obrazovka, velikost | kroky | čekání → skutečnost | ověřeno znovu |
|---|---|---|---|---|---|---|
| 1 | SMĚR | 3 | výsledek kreslení, 390×844 | Kreslit Rakousko, jeden tah od plného kroužku k dalšímu, „Vyhodnotit takhle“ | 0 % nic neodemkne → „Karta je odemčená: Rakousko“, Karty 3 → 4 z 754, atlas zemi nepočítá (2 ze 41) | ano (počítadlo po opakování 4) |
| 2 | CHYBA | 2 | kreslení jen s body, 390×844 | klepat postupně na všechny kroužky (Česko „Zkusit bez čáry“, Rakousko, Polsko „Kreslit“) | čára, nebo rada „táhni“ → kroužky se vyplní, čára žádná, žádné tlačítko ani hláška | ano, 3× |
| 3 | TEXT | 2 | výsledek 0 %, 320×568 a 390×844 | jeden nebo dva tahy, „Vyhodnotit takhle“ | rada, kterou jde splnit → „Dotáhni ho až na začátek“, ale jsou jen „Celé znovu“ a „Teď jen s body“ | ano (USA, Rakousko) |
| 4 | TEXT | 2 | kreslení jen s body, 390×844 | vyplnit kroužky klepáním (nebo nevyplnit), jeden tah končící v začátku | pochopit, co chybí → „Čára ještě není u cíle“, i když končí v začátku | ano (Rakousko, Polsko) |
| 5 | SMĚR | 2 | po oslavě světadílu, 375×667, 160 % | Developer „one shape left“, dokreslit Trinidad, oslava, „Vybrat další zemi“ | další světadíl nebo země → „Kam se vydáš?“ jen se státy USA; „Kolem světa“ je až v atlase | ne (jednou, stav z Developeru) |
| 6 | VZHLED | 2 | atlas, 375×667, 160 % | po stavu z Developeru otevřít atlas | jasný pokrok → tlačítko na 4 řádky „USA · 0 z 50 / Celý svět · 16 z 167 zemí a území“ | ano |
| 7 | SMĚR | 2 | atlas, záložka Města, 390×844 | přepnout na „Města“, přiblížit 2×, klepnout na tečku | jméno nebo karta města → šedé tečky beze jmen, nic se nestane | ne (klepnutí jednou) |
| 8 | VZHLED | 2 | atlas Severní Ameriky, 375×667, 160 % | vybrat Severní Ameriku, oddálit na glóbus | čitelná mapa → štítky „Asie“, „Evropa“, „Jižní Amerika“ leží přes glóbus, „Jižní Amerika“ je tam dvakrát; na ploché mapě štítek překrývá „Brazílie“ | ano |
| 9 | VZHLED | 1 | nabídka koupit Evropu, 320×568 | hledat „cesko“, klepnout na zamčené Česko | přehled obsahu → nadpis na 3 řádky, v úzkém okně je text uříznutý v půli řádku („Zdarma už máš: Španělsko, Francie,“), dá se posunout | ano |
| 10 | VZHLED | 1 | glóbus, 375×667 | atlas Severní Ameriky, „−“ 3× | celá koule → nahoře a dole uříznutá rámem | ano (2×, po přepnutí světadílu byla celá) |

## Neověřené dojmy (mimo tabulku)
- „Vyhodnotit takhle“ dvakrát ze čtyř pokusů nereagovalo na první klepnutí. Při cíleném opakování zareagovalo hned, může to být nástroj.
- Glóbus je po oddálení několik vteřin vybledlý. Může to být záložkou na pozadí.
- „Zpět“ z „Kam se vydáš?“ po oslavě vrátí znovu oslavu (jednou).
