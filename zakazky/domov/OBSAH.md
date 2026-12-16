# Obsah: Domov (přestavba) · verze 1, inventura

Stav: první verze, 16. 12. 2026. Jen inventura a kandidáti na vyřazení. Mapa obrazovek přijde po schválení ZADANI.md (a po šablonách rozložení ve Smaragdu).

Zdroje: `/api/prehled` (server.py, funkce `prehled()`), app/app.js, DIAGNOZA-TEST.md. Cesty dat jsou vůči ~/minie. Četnost = jak často se data mění nebo jak často je člověk potřebuje (odhad, měření otevírání chybí). Důležitost: 3 = hlavní úkol, 2 = užitečné, 1 = okrajové. „Kde je dnes“ počítá i čísla v souhrnu a dlaždicích.

## Inventura

| # | Informace / akce | Zdroj dat | Kdo | Jak často | Důl. | Kde je dnes (kolikrát) |
|---|---|---|---|---|---|---|
| 1 | Souhrn dne (kolik úkolů, kolik dnes, počasí) | odvozeno z 6, 4, 3, 2 | oba | každé otevření | 3 | Přehled, Dnes (2) + dlaždice Dnes a Úkoly (4) |
| 2 | Počasí dnes | stav/pocasi-dnes.txt, denně 6:40 | oba | denně | 2 | v souhrnu Přehled, Dnes (2) |
| 3 | Kalendář dnes | stav/kalendar-dnes.txt, denně 7:00, jen dnešek, jen sdílené kalendáře hubu (dnes 1 položka) | oba | denně | 2 | Dnes a zítra (1) + v čísle „dnes“ |
| 4 | Připomínky s termínem dnes a prošlé | stav/pripominky.txt (seznamy Domácí práce, Opravit, Nákupy, Couple goals), denně 7:00, jen čtení | oba | denně | 3 | Dnes a zítra, Domácí práce, Nákupní seznam (2–3 podle seznamu) |
| 5 | Odškrtnout připomínku | chybí (Připomínky jen ke čtení) | oba | denně | 3 | nikde (0) → otázka 5 |
| 6 | Úkoly pro Vojtu (12 otevřených, skupiny podle místa) | data/ukoly-vojta.md (Minie přidává, ~4 změny/týden + odškrtnutí) | Vojta | denně | 3 | Čeká na tebe (Dnes, 3 z 12), Pro Vojtu (Víc), dlaždice Úkoly, souhrn 2× (5) |
| 7 | Odškrtnout úkol Vojty, Vrátit v toastu | POST /api/ukol → ukoly-vojta.md | Vojta | denně | 3 | Čeká na tebe, Pro Vojtu (2) |
| 8 | Hotové úkoly Vojty (18) | ukoly-vojta.md `[x]` | Vojta | zřídka | 1 | Víc, rozbalovač (1) |
| 9 | Upozornění ze skriptů (např. záloha bez klíče) | stav/upozorneni-*.txt | Vojta | při výskytu | 3 když je | Dnes, karta Upozornění (1) |
| 10 | Rutina potřebuje pozornost (počet, název) | stav/ulohy.json (každou hodinu), plisty a logy cz.minie.*, launchctl, ping trezoru | Vojta | při problému | 3 když je | hláška Přehled, hláška Dnes, dlaždice Rutiny, karta Stav na Víc (4) |
| 11 | Seznam úloh Minie a rutin na Macu (detail, čas, stav) | totéž jako 10 | Vojta | týdně | 1 | Víc, rozbalovač (1) |
| 12 | Podíl rutin na limitu Claude | stav/spotreba.json, denně ~7:15 | Vojta | týdně | 1 | karta na Přehledu, karta na Víc (2) |
| 13 | Zbytek limitů (5h, týden) | v datech Domova není (get_usage, hlídač limitů stav/kapacita.json) | Vojta | ? | ? | nikde (0) → otázka 2 |
| 14 | Soutěže celkem (hráno, výhry, úspěšnost, Kč, čeká na los) | stav/souteze-statistiky.json, denně 6:15 | oba | denně | 2 | dlaždice, řádek v Číslech, karta na Dnes, karta na Víc (4) |
| 15 | Soutěže dnes (souhrn přihlášek, celý přehled) | stav/souteze-dnes.md, denně 6:15, Markdown | Vojta | denně | 2 | Dnes (1) |
| 16 | Soutěže: výhry, brzy výsledky, kdo hraje, graf po týdnech | souteze-statistiky.json | oba | týdně | 2 | Víc (1) |
| 17 | Knihy: tipy k nákupu (73) a top 6 | data/knihy.json, ~9 změn/týden | Vojta | denně | 2 | dlaždice, karta Nákupy, projekt (3) |
| 18 | Knihy: peníze (vydělané, očekávané, v oběhu) | knihy.json (výpočet v serveru) | Vojta | týdně | 2 | Čísla (1) + projekt |
| 19 | Otevřít Knihy (projekt, správa stavů) | /projekty/knizni-nakupy/ | Vojta | denně | 3 | dlaždice Přehled, dlaždice Víc, odkazy z Nákupů a Čísel (4 vstupy) |
| 20 | LEGO: příležitosti (11) a top 5 | projekty/lego-hlidac/data.json, ~5 změn/týden | Vojta | několikrát týdně | 2 | dlaždice, Čísla, karta Nákupy (3) |
| 21 | LEGO: „se ziskem 231“, „prohledáno 7 273“ | lego data.json stats | Vojta | zřídka | 1 | Čísla (1); 231 > 11 mate |
| 22 | Otevřít LEGO (projekt) | /projekty/lego-hlidac/ | Vojta | několikrát týdně | 2 | dlaždice Přehled, Víc, odkazy (3–4 vstupy) |
| 23 | Otevřít Rodokmeny (38 osob) | /projekty/rodokmen/ (počet složek osob) | Vojta, oba | týdně | 2 | dlaždice Přehled, Víc (2) |
| 24 | Otevřít Budovy (5 domů) | /projekty/dum-puchlovice/ | Vojta, oba | týdně | 2 | dlaždice Přehled, Víc (2) |
| 25 | Otevřít Návody k domu | /projekty/domacnost/ (jen má-li index.html) | oba | zřídka | 1 | Přehled „ostatní“ (0–1) |
| 26 | Otevřít Náhledy Továrny | /projekty/tovarna/ (jen nahledy/) | Vojta | během zakázky | 2 dočasně | Víc (1) |
| 27 | Majetek (počty věcí, návrhy prodeje) | projekty/majetek/data/prehled.json; stránka chybí | oba | týdně? | ? | nikde (0) → otázka 1 |
| 28 | Nákupní seznam | pripominky.txt, seznam Nákupy (58, většinou úkoly a svatba) | oba | 1–2× týdně | 3 | karta Nákupy, číslo v dlaždici (2) + položka s termínem v Dnes |
| 29 | Domácí práce (24 s termíny) | pripominky.txt, Domácí práce | oba | denně | 3 | Domácnost, dnešní a prošlé v Dnes, číslo v dlaždici (3) |
| 30 | Opravit (2) | pripominky.txt, Opravit | oba | týdně | 2 | Domácnost, číslo v dlaždici (2) |
| 31 | Další seznamy (Couple goals 2022, 4) | pripominky.txt | oba | zřídka | 1 | Domácnost (1) |
| 32 | TV Sony: poslední ceny a prodejci | data/ceny/tv-sony.md, ~2 měření/týden | Vojta | týdně | 1 | Nákupy (1), 546 px textu |
| 33 | Soundbary | data/ceny/soundbary.md (jen příznak, obsah se nečte) | Vojta | — | 1 | poznámka „Brzy přibude“ (1) |
| 34 | Kdy byla data aktualizována, Obnovit | server `ted`, stav/export-domaci.cas | oba | každé otevření | 2 | hlavička každé sekce (5) + karta Minie na Víc |
| 35 | Offline stav, chyba jedné karty | app.js (localStorage, bezpecne()) | oba | při výpadku | 2 | všude, kde je karta |
| 36 | Poznámky „Brzy přibude“ (Rohlík, HA) | text v app.js | — | — | 1 | Nákupy, Domácnost (2) |
| 37 | Páteční košík Rohlíku | zatím nic | oba | týdně | — | nikde, mimo rozsah |
| 38 | Ovládání domácnosti (Home Assistant) | zatím nic | oba | — | — | nikde, mimo rozsah |

Souhrn: 38 položek, z toho 19 je na 2 a více místech, 3 chybí (5, 13, 27), 3 jsou mimo rozsah nebo jen slib (33, 37, 38).

## Kandidáti na vyřazení nebo sloučení

Rozhodne mapa obrazovek po schválení zadání; tady jen návrh a důvod.

**Sloučit (jeden domov, na Přehledu nejvýš odkaz s jedním číslem):**
- Souhrn dne (1) je jen jednou; čísla v něm jsou zároveň odkazy, dlaždice Dnes a Úkoly zaniknou. Text rozliší, čí věc to je („Vojta: 12 úkolů“), protože appku čtou oba.
- Úkoly pro Vojtu (6): „Čeká na tebe“ a „Pro Vojtu“ jsou stejná data → jeden seznam, na Přehledu první 3 se stejným řádkem a checkboxem.
- Stav rutin (10) a upozornění (9): jedna komponenta hlášky (stejný vzhled, stejná váha) jen při problému, detail na jednom místě u Minie (11, 12, 13, 34).
- Soutěže (14, 15, 16): jedna obrazovka Soutěže s dnešním souhrnem nahoře; na Přehledu jen dlaždice s jedním číslem. Dlaždice „Soutěže“ musí otevřít stránku „Soutěže“, ne „Víc“.
- Knihy a LEGO (17–22): domov je projekt. Karty v Nákupech a řádky v Číslech zaniknou; dlaždice nese jedno hlavní číslo a jeden řádek peněz (Vojtův požadavek 13. 12. „nevidím knihy“, skutečný výdělek, zůstane splněn).
- Dlaždice projektů na Přehledu a na Víc (19, 22–26): jedna sada, jedna šablona dlaždice, jeden vstup.
- Připomínky s termínem (4) a Domácí práce (29): jeden řádek úkolu se stejným vzhledem a chováním všude; „dnes“ a „prošlé“ jako dvě skupiny, ne jedno číslo.

**Vyřadit:**
- Karta „Čísla“ jako samostatná karta (obsah přejde do dlaždic a projektů).
- LEGO „se ziskem 231“ a „prohledáno“ (21): patří do projektu, na Domově matou.
- Karta „Kdo nejvíc čerpá limit“ z Přehledu (12): podle otázky 2 přesun ke stavu Minie nebo vyřadit.
- Poznámky „Brzy přibude“ (33, 36): slib bez obsahu, šum (review 11. 12. č. 8).
- Surový Markdown „Celý přehled“ soutěží (15): nahradit strukturou, nebo vyřadit.
- Titulek „Dnes a zítra“, dokud export zítřek neobsahuje.
- Emoji z dat v rozhraní (Smaragd: v rozhraní ikony, ne emoji); při zobrazení vynechat.

**Ověřit s vlastníkem dat, pak případně vyřadit:**
- TV Sony (32): hlídá se pořád? Pokud ano, zkrátit na cenu a změnu; pokud ne, pryč.
- Couple goals 2022 (31): starý seznam, nejspíš skrýt.
- Návody k domu (25): projekt bez stránky, dlaždice se dnes neukazuje.
- Nákupní seznam (28): podle otázky 4.
