# Mapemo: Výprava (27. 12. 2026)
Vojta 27. 12. v Domově: „Postupně těžší“ (hranice, pak jen pobřeží, nakonec hledáš i cíl). Přepínač `VYPRAVA`, zatím jen testeři, obchodní verze ji nenese.
Podklad: `~/kod/vyzkum/prilezitosti/slepe-mapy/vyprava/` (VYPRAVA.md pravidla, zdroj.html hratelná zkouška, ukoly.json, vyprava.jpg). Pravidla hvězd, moře, ostrovů a hranic platí odtud, tady je jen to, co je pro hru jinak.

1. **Obtížnost si hráč nevybírá, roste sama.** Pořadí: hranice vidíš → jen pobřeží → hledáš i cíl. Další stupeň po třech cestách aspoň za 2★ na tom dosavadním. Tři záložky ze zkoušky ve hře nejsou. Na začátku stupně jedna krátká věta, co je jinak, jen poprvé. Hotovou cestu jde kdykoli jet znovu.
2. **Kde je:** řádek v kartě Dnes a na konci dne, až když nic jiného nečeká, nejvýš jedna nová cesta denně, stejná místa a přednosti jako Co to bude? (v jeden den se nabídne jen jedno z nich). Nejdřív když má hráč nakreslených aspoň pět zemí Evropy. Nic nepodmiňuje, neovlivní učení ani rozvrh, uloží se jen hvězdy a stupeň.
3. **Cesty:** 30 pro Evropu, deset na stupeň, od krátkých k dlouhým. Skript u každé ověří: vzorová cesta má 3★, rovná čára je nemá (nejvýš tři výjimky, označené), zadané země a města hra zná. Zadání nechce Rusko, sporná území ani mikrostáty. Přednost mají cesty přes země, které hráč nakreslil.
4. **Obrazovka jen s nezbytným:** odkud → kam, země k projetí jako odškrtávací štítky, mapa, po dojetí hvězdy a jedna věta. „Loď nejvýš 2×“ jen u cest, kde se smí. Kosovo jménem, bez přívlastků.
5. **Známé chyby zkoušky k vyřešení:** jména přes souseda (použij pravidla jmen ze `svet.js`), čára nesmí škrtat jméno, při písmu 200 % se před kreslením nesmí rolovat mapa z obrazovky, zavřít jde kdykoli a rozjetá cesta počká.
6. **Bez kreslení:** čtečka a klávesnice jedou po zemích: výběr dalšího souseda ze seznamu, hvězdy stejně.
7. **Technika:** vlastní líný soubor `vyprava.js` a data cest, start se nezvětší víc než o zavolání, mapy se berou z hry, nic se nestahuje. Texty ve všech jazycích hry. Vzhled jen ze Smaragdu, bez nového prvku systému. Žádný nativní soubor ani balíček. Uložená hra beze ztráty; s vypnutým přepínačem je hra přesně jako dnes (test).
