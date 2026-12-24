# Mirasky: otázka, znamení v profilu a týdenní horoskop, vzhled (Design systém, 24. 12. 2026)

Zadání: `volby-24-12-e-znameni.md`. Texty: `podklady/znameni-horoskop/`. Snímky a maketa s CSS: `znameni-snimky/` (390 px česky, 320 px při 200 % německy). Smaragd se nemění, žádná nová ikona. Němčina na snímcích je moje pracovní, nepřebírat.

## 1. Otázka
- List zdola (`.list`) nad oblohou, ne celá obrazovka. Přijde až po zavření výsledku.
- Tři volby jsou tři stejná obrysová `.tlacitko` pod sebou, „Chci jen kreslit“ je `.tlacitko.jemne`. **Žádná volba není limetková**, aby hra k žádné netlačila. Dole slabě „Změníš to kdykoli v profilu.“
- Klepnutí hned platí, žádné potvrzení. Křížek nebo stažení listu = „Chci jen kreslit“, víckrát se neptat.
- „Hvězdy a vesmír“ a „Chci jen kreslit“ list zavřou. Ostatní dvě přejdou ve stejném listu na výběr.

## 2. Výběr znamení
- Mřížka dlaždic (nejmíň 100 px, na 390 px tři vedle sebe): obrázek souhvězdí 44 px, název, data. Bez symbolů ♈ a emoji. Klepnutí vybere a list zavře. Při změně z profilu má dosavadní znamení `aria-pressed` a limetkový okraj.
- Pod mřížkou „Neznám ho“ → narozeniny, a jemné „Teď ne“.
- **Narozeniny:** dva `.pole select`, den a měsíc. Na začátku nevybrané („–“) a „Pokračovat“ je do výběru obou vypnuté. Nabízet jen dny, které v měsíci jsou, u února i 29. Věta o soukromí stojí nad poli.
- **Hranice:** jen dvě dlaždice sousedních znamení, stejné jako v mřížce. Žádné tlačítko navíc.
- „Teď ne“: znamení nevybrané, v profilu zůstane karta s jediným řádkem „Které znamení je tvoje?“.

## 3. Profil
- Nová `.karta` hned pod kartou s přezdívkou: obrázek 88 px, „Tvoje znamení“, název, data, věta podle tradice.
- Řádky: „Teď na obloze“ s větou o souhvězdí → obloha natočená na něj; „Karta souhvězdí“; „Tvůj týden podle tradice“; „Změnit znamení“; vypínač „Znamení a horoskop“.
- Vypnuto: v kartě zůstane jen vypínač, znamení se nemaže. **Kdo zvolil hvězdy nebo kreslení, tuhle kartu nemá vůbec.** Místo ní je dole v profilu jeden řádek „Co tě na obloze láká?“, kterým se otázka otevře znovu. Bez něj by neplatilo „Změníš to kdykoli v profilu“. Slova znamení ani horoskop v něm nejsou.

## 4. Týden
- Šablona Detail. Nahoře znamení a rozsah týdne, **hned pod tím vysvětlivka**. README ji má dole; tam by ji při velkém písmu viděl jen ten, kdo dojede na konec. Text beze změny.
- **Kruh dvanácti znamení:** Beran vlevo, dál proti směru hodin. Dílek hráče limetkou, jeho název uprostřed. Planety jsou sodíkové tečky 1 a 2, stejná čísla stojí před větami. Dvě planety v jednom znamení se rozestoupí po oblouku. Jedna planeta = jedna tečka bez čísla. Kruh má `aria-hidden`, všechno říkají věty.
- Poloha planety tučně (to je skutečnost), výklad pod ní obyčejně (to je tradice).
- Druhá karta „Na skutečné obloze“: Měsíc a řádek se souhvězdím → obloha. Oddělená proto, že už není z horoskopu.

## Velké písmo (`.velke-pismo`)
- Dlaždice znamení v jednom sloupci, obrázek vlevo. Den a měsíc pod sebou.
- Řádky `flex-wrap: nowrap` a text `flex: 1 1 0; min-width: 0`, jinak šipka spadne pod text.
- Na obrazovce týdne hlavička odjede s obsahem (`position: static`), dlouhý nadpis jinak drží 200 z 640 px.

## Nové texty (nejsou v `cs.json`, doplnit přes Výzkum a Minii)
Tvoje znamení · Teď na obloze · Karta souhvězdí · Změnit znamení · Na skutečné obloze · Den · Měsíc

## Snímky ke kontrole
390 px česky: otázka, výběr, hranice, profil zapnutý, vypnutý, bez znamení a po volbě „Hvězdy a vesmír“, týden se dvěma planetami, s jednou a se dvěma v jednom znamení. 320 px/200 % německy: otázka, výběr, profil, týden celý. Arabsky: výběr a týden (kruh se nezrcadlí). Na šířku: výběr.

## Co jsem nezkoušela
Jen maketa přes běžící hru, bez klepání a přechodů. Nenafocené: „–“ v polích, vypnutá karta, řádek pro ty, kdo znamení nechtějí, jedna planeta, Arabsky, na šířku, Zen.
