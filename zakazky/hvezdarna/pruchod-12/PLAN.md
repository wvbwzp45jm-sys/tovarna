# Průchod celé hry všemi 12 hráči

Vojta 21. 12.: „od začátku do konce, od onboardingu po nastavení. Všechno. Kompletně. Ve všech 12 personách, klidně postupně.“

- Soupis: `SOUPIS.md` (O = obrazovky, F = funkce, S = stavy). Matice: `MATICE.json`, řádek = položka, sloupec = hráč.
- Buňka: `ano` / `ne` / `neověřeno` zvlášť pro našel, pochopil, dokončil, a důkaz (snímek, krok, stav uložení). Prázdná buňka není splněná.
- Každý hráč má vlastního agenta, vlastní úložiště, čistou instalaci a svoje podmínky z `pravidla/hraci/HRACI-12.md`. A a B téhož druhu nejsou v jedné dávce.
- Hráč nejdřív hraje sám jako persona bez soupisu (co našel). Teprve potom dostane soupis a cíleně projde zbytek; tam se „našel“ zapíše jako `ne, až podle soupisu`.
- Verze sestavení (commit) je v každém záznamu. Po opravě se znovu ověřují jen zasažené položky, stejným hráčem.
- Položky T (zvuk, vibrace, upozornění, nákup, AdMob) jsou vždy `neověřeno` a jdou na seznam pro telefon.
- Chyby: `CHYBY.md`, řazené podle závažnosti × počtu zasažených hráčů. Jasné chyby se opravují průběžně. Vzhled a záměr jdou Vojtovi jako otázka.

## Dávky

| Dávka | Start | Hráči |
|---|---|---|
| D1 | 22. 12. 1:30 | Tereza B, Jaroslav B, Fatma B (začnou i Oblohami, detailem balíčku a Moje noc, nahrazuje ut6) |
| D2 | 22. 12. 8:00 | Kenji A, Dewi B, Lukas B |
| O1 | 22. 12. 12:00 | opravy z D1 a D2, opakování |
| D3 | 22. 12. 14:00 | Tereza A, Fatma A, Dewi A |
| D4 | 22. 12. 18:00 | Jaroslav A, Kenji B, Lukas A |
| O2 | 22. 12. 21:30 | opravy z D3 a D4, opakování, souhrn |

TestFlight 23. 12. 1:00. Když se to nestihne, přednost má hlavní cesta: první spuštění, souhlas, onboarding, první tah, mapa, karty, návrat na 2. návštěvu, Oblohy s detailem a nastavení, u všech 12. Zbytek se dojede po něm a Minie dostane seznam, co chybí.
