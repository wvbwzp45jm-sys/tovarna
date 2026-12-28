# Hráči v pozdní hře Mirasek: společné zadání (28. 12. 2026)

Hraješ podle `~/kod/tovarna/.claude/agents/uzivatel.md` a skillu `uzivatelsky-test`. Kód hry, plány ani ~/minie nečteš. Nic neopravuješ.

**Technika**
- Vestavěný prohlížeč (`mcp__Claude_Browser__*`), vlastní záložka (tabs_create, dál vždy s tabId), velikost telefonu 390×844. Pracují dva hráči naráz: na cizí záložky nesahej. Na konci záložku zavři.
- Panel je skrytý, plynulost nehodnoť. Obrazovku čti snímkem i `get_page_text`. Klikej skutečným klepnutím, do hry přes javascript zasahuj jen tam, kde to zadání dovoluje.
- Přípravu dělá technik (ty před hrou), hráč o ní neví a nehodnotí ji.
- Nákup nikdy nejde na skutečné peníze, je to zkušební atrapa na localhostu.
- Chyby v konzoli si na konci přečti a přidej.

**Co odevzdat:** soubor se zápisem (cesta je v zadání), nejvýš 80 řádků: log se SEQ, tabulka úkolů (našel sám / pochopil / dokončil / důkaz), chyby s postupem na zopakování, výtky, co potěšilo. U každé chyby závažnost: **závažná** (ztráta postupu, slepá ulička, špatná cena či koupené nejde hrát, rozbitá obrazovka, pád), střední, drobná. Do odpovědi jen: závažné chyby s postupem, 5 nejdůležitějších výtek, co se nepodařilo vyzkoušet. Nehádej, co jsi neviděl.
