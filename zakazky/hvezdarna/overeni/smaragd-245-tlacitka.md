# Smaragd 2.4.5: zalamování popisků tlačítek ve hře Mirasky

Měřeno 21. 12. 2026 v noci, hra od commitu 1bbed60, pravidlo `.tlacitko:not(.ikonove)` z komponenty.css 2.4.5. Nic se neopravovalo.

## Výsledek

- **Přetečení: 0** ve všech 20 jazycích, při 160 % i 200 % (scrollWidth, scrollHeight, okraj mimo 320 px, text mimo tlačítko, tlačítko mimo rodiče).
- **160 %: 1 ošklivě zlomené slovo** v běžných popiscích (nl, „Advertentieoptie|s“), 0 ve jménech souhvězdí.
- **200 %: 10 ošklivě zlomených popisků** v 7 jazycích (de, es, fr, nl, pl, pt-BR, ru), k tomu 15 jmen souhvězdí v 9 jazycích (de 4, nl 3, pl 2, en, es, id, ko, pt-BR a tr po jednom).
- **Jednořádkové tlačítko při 200 %: 63 px se nevyskytlo ani jednou.** Čistý Smaragd dává 47 px (řádek 45 + linky 2). Ve hře je po zobrazení mapy nebo výsledku většinou 48 px, protože `.velke-pismo .tlacitko` v hra.css má `min-height: 48px`. Token `--dotyk` je 44 px, ne 47: těch 47 px je výška řádku s linkami.
- **Tlačítka v kartách `.stred` mají `hyphens: auto`**, i když Smaragd dělení nepoužívá. Dědí ho z `.stred > .karta` (hra.css, řádek 42). Slova se tam dělí spojovníkem i tam, kde by stačil zlom v mezeře: „Spravo-/vat možnosti“.

## Jak se měřilo

- Místní server `hra/server.py` na portu 18797, adresa `/hra/?test=1`, zabudovaný prohlížeč (Chromium). Hra běžela v rámu 320 × 700 px, pro každý jazyk a velikost nový start.
- Velikost písma: `meta.nastaveni.pismo` = 1,6 a 2, použila ji vlastní funkce hry `nastavPismo()`. V Nastavení je nejvýš 160 %, 200 % přijde jen z písma telefonu.
- **Skutečná** = obrazovku otevřela hra klepnutím: tah, výsledek, mapa, nastavení, zpětná vazba, soukromí, profil, album, Za světlo, karta, Oblohy a detail všech nabízených balíčků, Moje noc, atlas s prázdným hledáním, kvíz, souhlas, žádost o upozornění.
- **Vložená** = tlačítko je skutečné, ve svém kontejneru a se stejným CSS, ale zobrazil ho skript, protože jeho stav nenastal (seznam níž).
- **Jména** = všech 88 souhvězdí v „Zmapovat: …“ (mapa, karta, album) a v možnosti kvízu, 352 měření na jazyk a velikost, také vložená.
- Ošklivý zlom = zlom uvnitř slova, který zmizí, když se tlačítku vypne `overflow-wrap: anywhere`. Zlom ve slově, který zůstane, je v tabulce zvlášť (dělení spojovníkem, běžný zlom v ja a zh).
- Hlavní čísla platí pro stav s třídou `velke-pismo`, ve kterém je hra po prvním výsledku nebo mapě. Vše se změřilo i bez ní: při 160 % je zlomené stejné jedno slovo.
- Sestavený web v `dist/mirasky-hra`: `hra.css` a texty byly na začátku shodné s `hra/`. Kontrolní běh nl při 160 %: 114 společných měření, 0 rozdílů.

## Tabulka po jazycích

Řádky = počet popisků na 1/2/3/4/5 řádků. Zlom = ošklivě zlomené běžné popisky + různá jména souhvězdí. Děl. = jiný zlom uvnitř slova v běžných popiscích. Počty skutečných se mírně liší, protože kvíz losuje otázky.

### 160 %

| Jazyk | Skutečná | Vložená | Řádky | Nejvyšší px | Přetečení | Zlom | Děl. |
|---|---|---|---|---|---|---|---|
| cs | 34 | 34 | 50/17/1/0/0 | 116 | 0 | 0 + 0 | 1 |
| en | 34 | 34 | 54/12/2/0/0 | 116 | 0 | 0 + 0 | 0 |
| zh-Hans | 34 | 34 | 65/2/1/0/0 | 116 | 0 | 0 + 0 | 1 |
| zh-Hant | 34 | 34 | 64/3/1/0/0 | 116 | 0 | 0 + 0 | 2 |
| es | 34 | 34 | 40/24/4/0/0 | 116 | 0 | 0 + 0 | 1 |
| pt-BR | 39 | 29 | 42/24/2/0/0 | 116 | 0 | 0 + 0 | 0 |
| fr | 39 | 29 | 40/23/5/0/0 | 116 | 0 | 0 + 0 | 0 |
| de | 39 | 29 | 40/22/6/0/0 | 116 | 0 | 0 + 0 | 1 |
| ja | 34 | 34 | 51/15/2/0/0 | 116 | 0 | 0 + 0 | 4 |
| ko | 34 | 34 | 59/8/1/0/0 | 116 | 0 | 0 + 0 | 0 |
| ru | 35 | 34 | 40/26/3/0/0 | 116 | 0 | 0 + 0 | 0 |
| it | 35 | 34 | 48/19/2/0/0 | 116 | 0 | 0 + 0 | 0 |
| tr | 39 | 29 | 46/19/3/0/0 | 116 | 0 | 0 + 0 | 0 |
| ar | 34 | 34 | 55/11/2/0/0 | 116 | 0 | 0 + 0 | 0 |
| hi | 40 | 29 | 56/12/1/0/0 | 116 | 0 | 0 + 0 | 0 |
| id | 34 | 34 | 48/17/3/0/0 | 116 | 0 | 0 + 0 | 0 |
| th | 39 | 29 | 55/12/1/0/0 | 125,6 | 0 | 0 + 0 | 0 |
| vi | 34 | 34 | 47/20/1/0/0 | 116 | 0 | 0 + 0 | 0 |
| pl | 39 | 29 | 48/19/1/0/0 | 116 | 0 | 0 + 0 | 1 |
| nl | 39 | 29 | 43/19/6/0/0 | 116 | 0 | **1** + 0 | 0 |

### 200 %

| Jazyk | Skutečná | Vložená | Řádky | Nejvyšší px | Přetečení | Zlom | Děl. |
|---|---|---|---|---|---|---|---|
| cs | 34 | 34 | 37/24/6/1/0 | 182 | 0 | 0 + 0 | 1 |
| en | 34 | 34 | 40/24/2/2/0 | 182 | 0 | 0 + 1 | 0 |
| zh-Hans | 36 | 34 | 52/17/1/0/0 | 137 | 0 | 0 + 0 | 3 |
| zh-Hant | 36 | 34 | 52/17/1/0/0 | 137 | 0 | 0 + 0 | 4 |
| es | 36 | 34 | 33/27/9/0/1 | 227 | 0 | **2** + 1 | 2 |
| pt-BR | 36 | 34 | 38/25/6/1/0 | 182 | 0 | **1** + 1 | 2 |
| fr | 36 | 34 | 31/26/13/0/0 | 137 | 0 | **1** + 0 | 1 |
| de | 36 | 34 | 29/31/7/3/0 | 182 | 0 | **2** + 4 | 1 |
| ja | 36 | 34 | 42/24/4/0/0 | 137 | 0 | 0 + 0 | 9 |
| ko | 36 | 34 | 52/17/1/0/0 | 137 | 0 | 0 + 1 | 0 |
| ru | 41 | 29 | 27/36/4/3/0 | 182 | 0 | **1** + 0 | 4 |
| it | 34 | 34 | 35/26/7/0/0 | 137 | 0 | 0 + 0 | 0 |
| tr | 35 | 34 | 36/25/8/0/0 | 137 | 0 | 0 + 1 | 0 |
| ar | 36 | 34 | 46/20/4/0/0 | 137 | 0 | 0 + 0 | 0 |
| hi | 36 | 34 | 47/22/1/0/0 | 137 | 0 | 0 + 0 | 0 |
| id | 36 | 34 | 36/30/4/0/0 | 137 | 0 | 0 + 1 | 0 |
| th | 36 | 34 | 47/21/2/0/0 | 155 | 0 | 0 + 0 | 0 |
| vi | 36 | 34 | 38/26/6/0/0 | 137 | 0 | 0 + 0 | 0 |
| pl | 36 | 34 | 41/22/7/0/0 | 137 | 0 | **1** + 2 | 0 |
| nl | 36 | 34 | 31/27/8/4/0 | 182 | 0 | **2** + 3 | 0 |

## Ošklivě zlomená slova (`|` = místo zlomu)

### Běžné popisky

| Písmo | Jazyk | Klíč | Kde | Zlom | Tlačítko |
|---|---|---|---|---|---|
| 160 % | nl | ump_volby_n | Soukromí | Advertentieoptie\|s | vložené |
| 200 % | nl | ump_volby_n | Soukromí | Advertentieop\|ties | vložené |
| 200 % | nl | vsechna_souhvezdi | Atlas, prázdné hledání | Alle sterrenbeeld\|en | skutečné |
| 200 % | de | ump_volby_n | Soukromí | Werbeoptione\|n | vložené |
| 200 % | de | nacist_potvrdit | Profil | Laden und überschreibe\|n | vložené |
| 200 % | es | stat_poslat | Nastavení | Enviar comentarios a los desarrollador\|es | skutečné |
| 200 % | es | vsechna_souhvezdi | Atlas, prázdné hledání | Todas las constelacion\|es | skutečné |
| 200 % | fr | vsechna_souhvezdi | Atlas, prázdné hledání | Toutes les constellation\|s | skutečné |
| 200 % | pl | vsechna_souhvezdi | Atlas, prázdné hledání | Wszystkie gwiazdozbior\|y | skutečné |
| 200 % | pt-BR | stat_poslat | Nastavení | Enviar feedback aos desenvolvedo\|res | skutečné |
| 200 % | ru | stat_poslat | Nastavení | Отправить отзыв разработчика\|м | skutečné |

### Jména souhvězdí, jen 200 %

Klíč `spojit_x` na kartě (tlačítko 238 px). Německá čtyři jména se lámou i v albu a v možnosti kvízu (256 px). Tlačítko na mapě (272 px) nezlomilo žádné.

| Jazyk | Zlom na kartě |
|---|---|
| de | Wasserschlan\|ge, Kleine Wasserschlan\|ge, Schlangenträ\|ger, Schiffskompa\|ss (album a kvíz: Wasserschlang\|e, Schlangenträg\|er, Schiffskompas\|s) |
| nl | Slingeruurwer\|k, Slangendrage\|r, Zuiderdriehoe\|k |
| pl | Wielka Niedźwiedzic\|a, Mała Niedźwiedzic\|a |
| en, es, id, pt-BR, tr | Camelopardal\|is |
| ko | 카시오페이아자\|리 |

## Dělení spojovníkem v kartách `.stred`

Není to chyba Smaragdu, ale zděděné `hyphens: auto` z hra.css. Týká se tlačítek v `#souhlas`, `#vyvolani` a `#chyba`. Slabiky jsou dopočtené podle místa zlomu, na snímku je ověřené jen české „Spravo-vat“.

| Písmo | Jazyk | Klíč | Dělení |
|---|---|---|---|
| 160 % | cs | ump_moznosti | Spravo-vat možnosti |
| 160 % | es | ump_moznosti | Gestio-nar opciones |
| 160 % | pl | ump_moznosti | Zarzą-dzaj opcjami |
| 160 % | de | spojit | Neue Ster-ne einzeichnen |
| 200 % | cs | odmitnout_vse | Odmít-nout vše |
| 200 % | es | odmitnout_vse, spojit | Recha-zar todo, estre-llas |
| 200 % | pt-BR | ump_moznosti, spojit | Gerenci-ar opções, es-trelas |
| 200 % | fr | spojit | nou-velles |
| 200 % | de | att_ne | durchzu-führen |
| 200 % | ru | ulozit_volby, odmitnout_vse, att_ne, pokracovat | Сохра-нить, Откло-нить, отсле-живать, Продол-жить |

Karta souhlasu je podle vlastního textu zástupce, v appce ji kreslí systém. Hráč tak uvidí hlavně `spojit` (vyvolání) a `pokracovat` (chyba).

V ja a zh se řádek láme mezi znaky i bez `anywhere`, to je běžné chování písma (například „開発者にフィー|ドバックを送る“). Vypadá to hůř, ale 2.4.5 to nezpůsobilo.

## Výška jednořádkového tlačítka při 200 %

| Stav | Výška | Kde |
|---|---|---|
| bez `velke-pismo` (čistý Smaragd) | **47 px** | všechny jazyky kromě th |
| s `velke-pismo` | 48 px | `min-height: 48px` z hra.css |
| s `velke-pismo`, Za světlo | 47 px | `#vy-radky` má vlastní `min-height: var(--dotyk)` |
| thajština | 53 px | vyšší řádkování písma 1,7 |
| malá tlačítka `.jasna` | 44 px (s `velke-pismo` 48, th 49,6) | menší písmo |
| herní pás `.pas` | 64 px | záměrné `min-height: 64px` |
| 63 px | **0 výskytů** | |

## Co se nedalo změřit

- **Neotevřelo se hrou, měřeno jako vložené:** tlačítka tahu (Kde jsou, Jen hvězdy, Přeskočit, Stačí), ve výsledku Sdílet, Nakreslit znovu, výměna za světlo, Zapnout hudbu a Jasná noc, na mapě Další návštěva a „Vybráno, další kousek za…“, v menu Pokračovat, Zpět ke hvězdám, vyvolání, chyba, list sdílení, Začít s mou oblohou, Možnosti reklam, Načíst a přepsat, Zavřít ve zpětné vazbě, Spojit další, dotaz ATT.
- **Cena v obchodě:** místní server cenu nedal, tlačítko ukázalo „–“. S cenou je změřené jen vložené, pro „199 Kč“ ve všech jazycích.
- **Vývojářské menu** se neměřilo, je jen anglicky a v ostré verzi není.
- **iPhone a Android:** měřeno jen v Chromiu na Macu. WebKit může dělit slova a vyvažovat řádky jinak a na telefonu se liší systémová písma pro ja, ko, zh, ar, hi a th.
- **Hra se během měření měnila:** od 1bbed60 přibyly v repu další commity (na konci 5c04e51). `hra.css` se nezměnil, ale části měření běžely nad různými verzemi hra.js a textů.

## Dodatek 21. 12.: tlačítka v kartách .stred
`.stred .tlacitko { hyphens: manual; }` podle Designu (mirasky 1dca365). Přeměřeno na 320 px při 160 %: 20 jazyků, 360 měření (souhlas ve třech podobách, vyvolání, chyba), nic nepřetéká a žádné slovo se nedělí (v ja, ko, th a zh se zalomení uvnitř slova nehodnotí). Chromium na Macu. Zlomy při 200 % zůstávají, Design je zapíše jako známé omezení 2.4.5.
