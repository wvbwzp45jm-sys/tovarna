# Drobný kousek: samo přiblížit s animací (řádek 66)

Vojta 22. 12.: „Přiblížit samo. To zní dobře, ale nějakou hezkou animaci, jo?“ Design posoudil 22. 12., výjimka ze Smaragdu není potřeba. Dělá se po prvním TestFlightu (plán: drobne-kousky).

Průběh: celé souhvězdí stojí → záře na kousku → přejezd k němu → tah → oslava → návrat na celé souhvězdí.

**Časy a křivka** (výchozí odhad, doladit na telefonu)
- Měřítko geometricky `s = s0 * (s1/s0)^e`, posun ze stejného e, kousek jede do středu rovně. Dnešní návrat je lineární.
- `e = q<.5 ? 4q³ : 1-(-2q+2)³/2`.
- Tam: 250 ms na každé zdvojnásobení, 500 až 900 ms. Zpět 600 ms stejnou křivkou, až po oslavě (1 až 2,6 s), bez další pauzy.
- Stání 600 ms u prvního drobného kousku v souhvězdí, u dalších 300 ms.

**Vodítko:** měkká limetková záře kolem kousku, průměr aspoň 44 px, jednou se rozsvítí a při přejezdu zeslábne. Žádné blikání, šipka ani text. „Veď prst…“ až po dojezdu.

**Jak moc přiblížit:** rozestup hvězd aspoň 44 px, kousek nejvýš asi 60 % volné plochy; při sporu má přednost 44 px. Zbytek souhvězdí slabě pokračuje za okraj. Žádný nový prvek (minimapa, rámeček), jinak nejdřív Design.

**Dotyk**
- Jeden prst během stání nebo přejezdu: skok na konec, tentýž dotyk nezačíná tah.
- Dva prsty: přejezd se zruší, platí ruční přiblížení a hra pohled po tahu sama nevrací.
- Omezení pohybu (nastaveni.pohyb, ověřit i volbu v systému): střih tam i zpět, stání se září bez rozsvěcení.

**Před vydáním:** Hydra na 320 px na výšku i na šířku, omezení pohybu, přerušení oběma způsoby. Krátké video poslat Designu a Minii (pro Vojtu).

**Změna 22. 12. večer (Vojta):** klepnutí jedním prstem už přejezd nepřeskočí, viz meteory-design.md, Bez přeskakování.
