# Obsah: Domov (přestavba) · verze 3, fáze 1 (po B1)

Stav: 16. 12. 2026 večer, produkťák. Verze 1 (inventura) rozšířená o hlavní úkoly, mapu obrazovek, navigaci a drátěný náčrt Přehledu. Verze 3 zapracovává námitky kritika B1 (ROZHODNUTI.md, „Brána B1“): spodní odsazení obrazovky, úkoly na 1 řádek, číslo „Po termínu“, úzké displeje, limity jako závislost, popisek „Pro Vojtu“, Couple goals pro Aničku, hláška textem z dat.

Podklady: ZADANI.md (schváleno 1a 2a 3a), DIAGNOZA-TEST.md, RECENZE.md, návrh Smaragdu 1.2 (`navrhy-ds/rozlozeni-1.2.md`, zatím neschválený, fáze 1 se podle něj dělá), README Smaragdu 1.1, `/api/prehled` stažené 16. 12. v 19:18 (`ted` 2026-12-16T19:18).

**Co se od verze 1 změnilo v datech (19:18 proti ránu):** úkolů pro Vojtu je otevřených 13 (ne 12), hotových 18. Domácí práce mají 22 položek (20 s termínem, 2 po termínu), ne 24. Knih „nalezeno“ je 81 (ne 73), celkem 161. Rutiny: 0 problémů (ráno 1). Upozornění: 1 (záloha). Kalendář: 1 položka, a ta je ve skutečnosti připomínka „Leštidlo a sůl do myčky“ (kalendář „Scheduled Reminders“), takže by se v Dnes ukázala dvakrát.

---

## 1. Inventura

Cesty dat jsou vůči ~/minie, pole vůči `/api/prehled`. Kdo: V = Vojta, A = Anička, oba. Důležitost: 3 = hlavní úkol, 2 = užitečné, 1 = okrajové. Sloupec **Nový domov** je výsledek mapy (oddíl 3). „Přehled: odkaz“ znamená jen vstup s nejvýš jedním číslem, ne druhou kopii.

| # | Informace / akce | Zdroj (pole / soubor) | Kdo | Jak často | Důl. | Dnes (kolikrát) | Nový domov |
|---|---|---|---|---|---|---|---|
| 1 | Souhrn dne (den, počasí) | odvozeno z `pocasi` | oba | každé otevření | 3 | Přehled, Dnes + dlaždice Dnes, Úkoly (4) | **Přehled**, hlavička 1 řádek, **bez čísla po termínu** (to je jen jednou, v Dnes) |
| 2 | Počasí dnes | `pocasi` (stav/pocasi-dnes.txt, 6:40) | oba | denně | 2 | 2 | Přehled, v souhrnu („4–8 °C“) |
| 3 | Kalendář dnes | `kalendar` (stav/kalendar-dnes.txt, 7:00, jen dnešek) | oba | denně | 2 | 1 | **Přehled › Dnes**; položka shodná s připomínkou se ukáže jen jednou |
| 4 | Připomínky s termínem dnes | `pripominky[].polozky[].termin` | oba | denně | 3 | 2–3 | **Přehled › Dnes** (jen dnešní) |
| 4b | Připomínky po termínu | `pripominky[].polozky[].proslo` (dnes 3: 2 Domácí práce, 1 Nákupy) | oba | denně | 3 | v „4 na dnešek“ (zamíchané) | **Přehled › Dnes**, jeden řádek „Po termínu 2“ = jen Domácí práce + Opravit (týž zdroj jako Úkoly › Doma) → Úkoly › Doma › Po termínu, kde jsou právě ty 2; prošlá položka z Nákupů jen v Nákupech, skupina „Po termínu (1)“ |
| 4c | Připomínky tento týden | `pripominky` (termín ≤ 7 dní; dnes 6 položek 19.–20. 12.) | oba | 1–2× týdně | 2 | nikde (titulek „Dnes a zítra“ sliboval) | **Úkoly › Doma**, skupina „Tento týden“; z Přehledu odkaz „Celý týden“ |
| 5 | Odškrtnout připomínku | chybí, Připomínky jen ke čtení | oba | denně | 3 | 0 | mimo rozsah (ZADANI); řádek bez checkboxu + „odškrtni v Připomínkách“ |
| 6 | Úkoly pro Vojtu (13 otevřených ve 3 skupinách) | `ukoly_vojta` (data/ukoly-vojta.md) | V | denně | 3 | 5 | **Úkoly › Pro Vojtu**; Přehled: karta „Pro Vojtu“ 3 + Všechny (13) |
| 7 | Odškrtnout úkol Vojty, Vrátit v toastu | POST /api/ukol | V | denně | 3 | 2 | Přehled (3 první) a Úkoly › Pro Vojtu, stejný řádek `.ukol` |
| 8 | Hotové úkoly Vojty (18) | `ukoly_vojta[].hotovo` | V | zřídka | 1 | 1 | Úkoly › Pro Vojtu, sbalené „Hotovo (18)“ |
| 9 | Upozornění ze skriptů (dnes: záloha bez klíče) | `upozorneni` (stav/upozorneni-*.txt) | V | při výskytu | 3 když je | 1 | **Stav Minie**; Přehled: hláška (sdílená s #10) |
| 10 | Rutina potřebuje pozornost | `ulohy.problemy` (dnes 0) | V | při problému | 3 když je | 4 | **Stav Minie**; Přehled: táž jediná hláška |
| 11 | Úlohy Minie (10) a rutiny Macu (11), trezor | `ulohy.claude`, `ulohy.launchd`, `ulohy.trezor` | V | týdně | 1 | 1 | Stav Minie, sbalené skupiny |
| 12 | Podíl rutin na limitu („Kdo nejvíc čerpá limit“) | `spotreba` | V | týdně | 1 | 2 | **vyřadit z UI** (2a); pole v API zůstává |
| 13 | Zbytek limitů Claude (5h, týden) | **v API není**; má být z hlídače limitů (stav/kapacita.json, stav/limity.json), oba soubory dnes chybí | V | při otevření Stavu | 2 | 0 | **Stav Minie**, 1 řádek; nové pole `limity` (přibude), bez dat se řádek vynechá. **Závislost na Minie** (oprava hlídače), ověřit do B5 |
| 14 | Soutěže celkem (hráno 179, výhry 3, 4,8 %, 2 950 Kč, čeká na los 116) | `souteze_stat.celkem` | oba | denně | 2 | 4 | **Soutěže**; Přehled: dlaždice „2 950 Kč“ |
| 15 | Soutěže dnes (přihlášeno 14, k odkliknutí 6, e-mailem 4, nové výhry 0) | `souteze` (Markdown, 1. řádek SOUHRN) | oba | denně | 2 | 1 | **Soutěže**, nahoře; zbytek Markdownu sbalený |
| 16 | Výhry (3), brzy výsledky (5), kdo hraje (V 179 / A 101), graf po týdnech | `souteze_stat.vyhry`, `brzy_vysledky`, `osoby`, `po_tydnech` | oba | týdně | 2 | 1 | **Soutěže** |
| 16b | Výhra s akcí („vyzvednout dnes na pokladně“, „uplatnit do 30. 4.“) | `souteze_stat.vyhry[].stav`, volný text | V | při výhře | 2 | schované ve Víc | Soutěže, výhry nahoře; do Dnes jen přes kalendář (viz oddíl 7) |
| 17 | Knihy: tipy (81 nalezeno) a top 6 | `knihy.nalezeno`, `knihy.top` | V | denně | 2 | 3 | **projekt Knihy** |
| 18 | Knihy: peníze (vydělano 0, očekáváno 15 847, v oběhu 10) | `knihy.penize` | V | týdně | 2 | 1 + projekt | projekt Knihy; Přehled: dlaždice „0 Kč“ (vydělano) |
| 19 | Otevřít Knihy | /projekty/knizni-nakupy/ | V | denně | 3 | 4 vstupy | Přehled dlaždice, Projekty |
| 20 | LEGO: příležitosti (11) a top 5 | `lego.stats.deals`, `lego.top` | V | několikrát týdně | 2 | 3 | **projekt LEGO** |
| 21 | LEGO „se ziskem 231“, „prohledáno 7 273“ | `lego.stats` | V | zřídka | 1 | 1 | **vyřadit z Domova** (je v projektu) |
| 22 | Otevřít LEGO | /projekty/lego-hlidac/ | V | několikrát týdně | 2 | 3–4 | Přehled dlaždice, Projekty |
| 23 | Otevřít Rodokmeny (38 osob) | `projekty[rodokmen]` | V, oba | týdně | 2 | 2 | Přehled dlaždice, Projekty |
| 24 | Otevřít Budovy (5 domů) | `projekty[dum-puchlovice]` | V, oba | týdně | 2 | 2 | Přehled dlaždice, Projekty |
| 25 | Otevřít Návody k domu | /projekty/domacnost/ (jen s index.html) | oba | zřídka | 1 | 0–1 | Projekty (jen když existuje) |
| 26 | Otevřít Náhledy Továrny | `projekty[tovarna]` | V | během zakázky | 2 dočasně | 1 | Projekty |
| 27 | Majetek (43 věcí v 6 druzích, 6 k ověření, k prodeji 0 Kč, návrhy prodeje 0) | `majetek` (projekty/majetek/data/prehled.json, z 13. 12.) | oba | týdně? | 2 | dlaždice + karta ve Víc (2) | **Majetek** (vlastní obrazovka úrovně 2), vstup z Projektů |
| 28 | Nákupní seznam (58, z toho odhadem ~20 nákupů, ~28 svatba, ~10 úkoly a poznámky) | `pripominky[Nákupy]` | oba | 1–2× týdně | 3 | 2 | **Nákupy** |
| 29 | Domácí práce (22, 20 s termínem) | `pripominky[Domácí práce]` | oba | denně | 3 | 3 | **Úkoly › Doma** |
| 30 | Opravit (2) | `pripominky[Opravit]` | oba | týdně | 2 | 2 | Úkoly › Doma, skupina „Opravit“ |
| 31 | Couple goals 2022 (4) | `pripominky[Couple goals 2022]` | oba | zřídka | 1 | 1 | skrýt v Domově **jen po Aniččině OK** (otázka 3), data se nemažou |
| 32 | TV Sony (10 cen, 8 měření, poslední 14. 12.) | `tv` | V | týdně | 1 | 1 (546 px) | **vyřadit z Domova**, viz otázka 1 |
| 33 | Soundbary (jen příznak) | `soundbary` | V | — | 1 | 1 | vyřadit (slib bez obsahu) |
| 34 | Kdy byla data aktualizována, Obnovit | `ted`, `export_cas`, `souteze_cas`, `ulohy.claude.cas` | oba | každé otevření | 2 | 5 + karta | Stav Minie (všechny časy); jinde jen hláška „Data jsou z …“, když jsou starší než 3 h; Obnovit = stažení dolů / ikona v hlavičce |
| 35 | Offline, chyba jedné karty | app.js | oba | při výpadku | 2 | všude | šablona Stav uvnitř karty, všude stejně |
| 36 | „Brzy přibude“ (Rohlík, HA, soundbary) | text v app.js | — | — | 1 | 2 | vyřadit |
| 37 | Páteční košík Rohlíku | zatím nic | oba | týdně | — | 0 | mimo rozsah; místo: Nákupy, oddíl nad seznamem |
| 38 | Ovládání domácnosti (HA) | zatím nic | oba | — | — | 0 | mimo rozsah; místo: 5. cíl navigace „Domácnost“, až bude co ovládat |

Souhrn: 41 řádků (38 z verze 1 + 4b, 4c, 16b). Každý má nový domov, nebo je vyřazený s důvodem (oddíl 5). Duplicity z diagnózy (8) se mapou sníží na 0: Přehled nese jen vstupy s jedním číslem.

---

## 2. Hlavní úkoly podle četnosti

Četnost je odhad z frekvence změn dat (měření otevírání appky neexistuje, ZADANI „Co nevíme“).

**Vojta**
1. Zjistit, co dnes čeká a co hoří (několikrát denně) → Přehled, 0 klepnutí.
2. Odškrtnout hotový úkol (denně) → Přehled (3 první), 1 klepnutí; ostatní Úkoly › Pro Vojtu, 2 klepnutí (lišta, checkbox).
3. Otevřít Knihy, LEGO (denně až několikrát týdně) → dlaždice, 1 klepnutí.
4. Podívat se na soutěže: co se dnes hrálo, co vyhrálo, co odkliknout (denně) → dlaždice Soutěže, 1 klepnutí.
5. Otevřít Rodokmeny, Budovy (týdně) → dlaždice, 1 klepnutí.
6. Ověřit, že Minie běží, a kolik zbývá limitů (při problému, jinak týdně) → hláška 1 klepnutí, jinak Projekty › Minie, 2 klepnutí.

**Anička**
1. Zjistit, co je dnes doma potřeba a co je po termínu (denně) → Přehled › Dnes, 0 klepnutí.
2. Projít domácí práce na týden (několikrát týdně) → „Celý týden“ nebo lišta Úkoly, 1 klepnutí.
3. Zjistit, co koupit (1–2× týdně) → lišta Nákupy, 1 klepnutí.
4. Jak dopadly soutěže, co jí přišlo (týdně) → dlaždice Soutěže, 1 klepnutí.
5. Majetek, Rodokmeny (zřídka) → Projekty, 2 klepnutí.

Nevíme, jestli Anička appku dnes používá; ZADANI počítá s krátkou otázkou přes Vojtu. Mapa jí nic, co dnes má, nebere: Domácí práce i Nákupy zůstávají na 1 klepnutí.

---

## 3. Mapa obrazovek

Úroveň 1 = cíl navigace. Úroveň 2 = otevře se z úrovně 1 (Detail, Seznam, projekt), se `.hlavicka-pod` a Zpět. Šablony podle návrhu Smaragdu 1.2, kap. 5.

| Obrazovka | Úroveň | Šablona | Hlavní úkol (jeden) | Obsah (inventura #) | Lišta svítí |
|---|---|---|---|---|---|
| **Přehled** | 1 | `prehled` | zjistit, co dnes čeká a co hoří | 1–4b, hláška (9+10), Pro Vojtu 3 (6, 7), dlaždice 5 + Všechny (14, 18, 19, 22–24) | Přehled |
| **Úkoly** | 1 | `seznam` | odškrtnout nebo projít, co je potřeba udělat | přepínač **Doma (22+2) · Pro Vojtu (13)**; Doma: skupiny Po termínu (2), Dnes, Tento týden, Později (sbalené), Opravit (4, 4b, 4c, 29, 30) jen ke čtení s „odškrtni v Připomínkách · stav ze 7:00“; Pro Vojtu: skupiny ze souboru, `.ukol` s checkboxem, Hotovo (18) sbalené (6–8) | Úkoly |
| **Nákupy** | 1 | `seznam` | zjistit, co koupit | nákupní seznam z Připomínek jen ke čtení (28); místo pro Rohlík (37) | Nákupy |
| **Projekty** | 1 | `seznam` | otevřít projekt, který není na Přehledu | jeden typ řádku `a.radek` se šipkou: Knihy, Soutěže, LEGO, Rodokmeny, Budovy, Majetek, Náhledy, Návody k domu (když jsou); oddíl „Minie“: jeden řádek „Minie · vše běží“ → Stav Minie (19, 22–27) | Projekty |
| **Soutěže** | 2 | `detail` | zjistit, co se dnes hrálo, co vyhrálo a co odkliknout | odpověď: „dnes přihlášeno 14 · 6 k odkliknutí · 0 nových výher“; výhry 3 (s akcí nahoře); brzy výsledky 3 + Všechny (5); kdo hraje V/A; čísla celkem (hráno, čeká na los, úspěšnost, získáno Kč) pod tím; sbalené: graf po týdnech, celý dnešní přehled (14–16b) | Projekty |
| **Majetek** | 2 | `seznam` | zjistit, co doma máme a co ověřit | „43 věcí · 6 k ověření“; skupiny podle druhu (Deskovky 20, Knihy 10, LEGO 10, Rostliny 2, Ostatní 1; prázdná Elektronika se neukáže); k ověření nahoře; návrhy prodeje jen když jsou (27) | Projekty |
| **Stav Minie** | 2 | `detail` | ověřit, že Minie a rutiny běží | odpověď: „Vše běží · kontrola 18:59“ nebo co nejde; řádek limitů „5h: zbývá 22 % (do 23:00) · týden: zbývá 89 %“; upozornění; sbalené: úlohy Minie (10), rutiny Macu (11), trezor, časy dat (9–11, 13, 34) | Projekty |
| **Projekt** (Knihy, LEGO, Rodokmeny, Budovy, Náhledy, Návody) | 2 | `projekt` | pokračovat v projektu | iframe na celou výšku, `.hlavicka-pod` „Zpět na Přehled“ (nebo „Zpět na Projekty“ podle toho, odkud) | sekce, odkud přišel |
| Stavy (offline, chyba, prázdné, načítání) | — | `stav` | vědět, proč tu nic není | v kartě nebo na celé obrazovce, všude stejně (35) | — |

Zaniká: záložka **Dnes** (je to Přehled, 1a), **Domácnost** (domácí práce do Úkoly › Doma; jméno se vrátí, až přijde ovládání HA), **Víc** (rozdělená na Úkoly › Pro Vojtu, Projekty, Soutěže, Stav Minie), karta **Čísla**, karta **Kdo nejvíc čerpá limit**, karty LEGO, Knihy a TV v Nákupech.

### Navigace

Cíle (stejné ve všech třídách, stejné pořadí): **Přehled · Úkoly · Nákupy · Projekty** (4, Smaragd 1.2 povoluje 3–5). Pátý cíl „Domácnost“ přibude, až bude ovládání Home Assistanta.

| Třída | Prvek | Co se mění na obrazovkách |
|---|---|---|
| kompaktní < 600 (telefony, vnější displej skládačky ~344, jeden panel Dua ~540) | spodní lišta, 4 cíle | vše v jednom sloupci; Přehled podle náčrtu v oddílu 4 |
| střední 600–839 (iPad na výšku, rozložená skládačka na výšku) | spodní lišta, 4 cíle | Přehled: dlaždice v jedné řadě přes celou šířku (6 vedle sebe), pod nimi Dnes a Pro Vojtu vedle sebe (`.mrizka` 2 sloupce, mezera přes střed = přes ohyb). Úkoly a Nákupy: skupiny ve 2 sloupcích. Soutěže a Stav Minie: vlevo odpověď, vpravo podrobnosti. |
| široká ≥ 840 (iPad na šířku, Mac, Duo přes oba displeje) | postranní panel 256 vlevo, 4 cíle | Přehled strop 1040: dlaždice 6 v řadě, Dnes a Pro Vojtu vedle sebe; Úkoly 2–3 sloupce skupin (Doma a Vojta lze ukázat vedle sebe místo přepínače); projekty na celou plochu vedle panelu. Duo: panel a první sloupec v levém segmentu. |

Přechody (každý hlavní úkol ≤ 2 klepnutí z Přehledu, brána B1):
- Přehled → dlaždice Knihy / Soutěže / LEGO / Rodokmeny / Budovy (1) · Všechny → Projekty (1) → Majetek, Náhledy, Stav Minie (2)
- Přehled → Pro Vojtu · Všechny (13) → Úkoly › Pro Vojtu (1) · checkbox na Přehledu (1)
- Přehled → Dnes · Po termínu / Celý týden → Úkoly › Doma, skupina (1)
- Přehled → hláška → Stav Minie (1)
- lišta → Úkoly, Nákupy, Projekty (1)
- Odkaz s názvem X otevře obrazovku s nadpisem X: dlaždice „Všechny“ má popisek „Všechny projekty“ a vede na „Projekty“; „Pro Vojtu · Všechny (13)“ vede na Úkoly s volbou „Pro Vojtu“ a nadpisem „Úkoly · Pro Vojtu“.
- Přepínač na Úkolech si pamatuje poslední volbu **na zařízení** (localStorage). Každý má svůj telefon, takže Vojtovi zůstane „Pro Vojtu“ a Aničce „Doma“ bez přepínače osob (VKUS 13. 12.). Výchozí volba je „Doma“.

---

## 4. Drátěný náčrt Přehledu, 390 × 844, skutečná data 16. 12. 19:18 (verze 3, po B1)

Zdroj: `curl -s http://127.0.0.1:8765/api/prehled` (19:18; kritik ověřil 19:24 se stejnými počty). Výšky z tokenů Smaragdu: písmo 16/1,5, řádek karty 15 px (22,5), popisek 14 (21), drobné 12 (18), nadpis karty 17 (≈ 19 + 8 mezera), karta padding 16, linka 1, mezera mezi bloky 12 (`--m-3`), `.ukol` min 44, `a.radek` min 44, `.dlazdice.male` (padding 8/12, ikona 20, mezera 4). Okraj obrazovky 12 → šířka obsahu 366 px.

**Rozpočet (opraveno po B1):** `.obrazovka` má dole odsazení **84 px + safe area** (komponenty.css:29, lišta 60 + 24). Přehled je bez rolování, když obsah ≤ 844 − 47 (horní safe area) − 34 (dolní safe area) − 84 = **679 px**. Viditelné okno nad lištou je 844 − 47 − 60 − 34 = 703 px. Verze 2 počítala jen s 12 px dole, a proto by byla o ~22 px delší.

Pořadí bloků je podle Vojtovy odpovědi 1a (Dnes a Pro Vojtu nad dlaždicemi), ne podle 1.2. Kritik B1 odchylku uznal.

```
y     px   ┌──────────────────────────────────────────────── 366 ─┐
  0   78   │ Přehled                                    [obnovit] │ h1 28 px
           │ st 16. 12. · 4–8 °C, oblačno                          │ popisek 14 px, 1 řádek, bez čísel
 78   47   │ (!) Záloha na GitHub: domov: chybí klíč…           ›  │ hláška pozor: text z dat zkrácený, → Stav Minie
 125  12   │                                                       │
 137 150   │ ┌ Dnes ─────────────────────────────── Celý týden › ┐│ karta, akce v záhlaví → Úkoly › Doma › Tento týden
           │ │ 19:00  Leštidlo a sůl do myčky                     ││ .radek 44, jen čtení (kalendář = připomínka, 1×)
           │ │ Po termínu 2 · Koťata granule objednat, Zalít…   › ││ a.radek 44 → Úkoly › Doma › Po termínu (tam 2)
           │ └────────────────────────────────────────────────────┘│
 287  12   │                                                       │
 299 195   │ ┌ Pro Vojtu ─────────────────────────── Všechny 13 › ┐│ karta → Úkoly › Pro Vojtu
           │ │ [ ] Simulátory pro Továrnu: 1) Xcode z App Sto…    ││ .ukol 44, text 1 řádek (výchozí)
           │ │ [ ] Domácnost → Automatizace: „Lidé přijdou do…    ││ celý text na Úkoly › Pro Vojtu
           │ │ [ ] Vysavač Xiaomi do Home Assistantu: nainsta…    ││
           │ └────────────────────────────────────────────────────┘│
 494  12   │                                                       │
 506  85   │ [Knihy    ] [Soutěže    ] [LEGO      ]                │ pevně 3 sloupce, 3 × 116 px
           │ [  0 Kč   ] [ 2 950 Kč  ] [          ]                │ 2. řádek dlaždice: získáno, 12 px
 591   8   │                                                       │
 599  63   │ [Rodokmeny] [Budovy     ] [Všechny   ]                │ bez čísla
 662  12   │                                                       │ spodní okraj dlaždic
 674       └──────────────────────────────────────────────────────┘
           (+ 84 odsazení obrazovky, z toho 60 pod lištou)
           ═══════════════ lišta: Přehled · Úkoly · Nákupy · Projekty
```

| Blok | Výpočet | px |
|---|---|---|
| hlavička | padding 16 + 8, h1 31, mezera 2, popisek 21 | 78 |
| hláška (1 řádek) | padding 12 × 2 + 22,5 | 47 |
| mezera | `--m-3` | 12 |
| karta Dnes | linka 2 + padding 32 + záhlaví 27 + 2 × 44 + linka 1 | 150 |
| mezera | | 12 |
| karta Pro Vojtu (úkoly na 1 řádek) | 2 + 32 + 27 + 3 × 44 + 2 linky | 195 |
| mezera | | 12 |
| dlaždice, 1. řada (s Kč) | 8 + 20 + 4 + 21 + 4 + 18 + 8 + 2 | 85 |
| mezera dlaždic | `--m-2` | 8 |
| dlaždice, 2. řada (bez čísla) | 8 + 20 + 4 + 21 + 8 + 2 | 63 |
| spodní okraj dlaždic | `--m-3` | 12 |
| **obsah celkem** | | **674** |

**Výsledek na 390 × 844: 674 px z 679, bez rolování, rezerva 5 px.** Dlaždice končí na 662 px z 703 viditelných, takže jsou celé nad lištou s rezervou 41 px. Bez hlášky je obsah 615 px.

**Pravidla, aby náčrt platil i s jinými daty:**
- Souhrn má 1 řádek bez čísel.
- Hláška má 1 řádek a je to text z dat (`upozorneni[0]`, u rutin název úlohy) zkrácený třemi tečkami. Appka text nepřeformulovává (kritik B1). Při 2 a více problémech se ukáže „n věcí potřebuje pozornost“.
- Dnes má nejvýš 2 řádky: dnešní věc a „Po termínu n“. Když je dnešních víc, 2. řádek je „Další dnes n · Po termínu n“.
- Úkoly Pro Vojtu mají **1 řádek jako výchozí** (B1). Celý text je na Úkoly › Pro Vojtu.
- Dlaždice mají nejvýš 2 řady a Kč jen v 1. řadě.

**Číslo „Po termínu“ (B1, námitka 2):**
- Jediný zdroj: `pripominky` ze seznamů Domácí práce a Opravit s `proslo: true`, tedy přesně to, co ukazuje Úkoly › Doma.
- Dnes jsou to **2** (Koťata granule objednat 11. 12., Zalít kytky 15. 12.) a odkaz vede na Úkoly › Doma › skupina Po termínu, kde jsou právě ty 2.
- Na Přehledu je číslo jen jednou, v Dnes. Souhrn v hlavičce ho už nemá.
- Prošlá položka ze seznamu Nákupy (Naplánovat návštěvu výstavy, 12. 12.) se ukáže jen v Nákupech, ve skupině Po termínu (1). Po rozdělení seznamu (otázka 2) se přesune do Domácích prací a začne se počítat.

**Úzké a menší displeje (B1, námitka 1, aby pod ohyb nepadla žádná dlaždice, VKUS 13. 12.):**

| Okno | Šířka obsahu | Dlaždice | Výška obsahu | Bez rolování (rozpočet) | Dlaždice viditelné? |
|---|---|---|---|---|---|
| iPhone 390 × 844 (PWA) | 366 | 3 × 116 | 674 | 679, ano | ano, konec 662 z 703 |
| Android 360 × 780 (PWA, horní lišta ~24, gesta ~16) | 336 | 3 × 107 | 674 | 780 − 40 − 84 = 656, přesah 18 px (jen odsazení pod lištou) | **ano**, konec 662 z 680 |
| vnější displej skládačky ~344 × 882 | 320 | **3 × 101** (pevně 3 sloupce) | 674 | 882 − 40 − 84 = 758, ano | ano |
| iPhone Safari bez instalace (~660 nad lištou) | 366 | 3 × 116 | 674 | ne, přesah ~14 px | 2. řada končí ~2 px pod hranou, popisky čitelné; rozhoduje PWA |
| 320 × 568 (iPhone SE 1. gen.) | 296 | 3 × 93 | 674 | ne | Dnes ano, dlaždice až po posunu; mimo cíl ZADANI (390 × 844) |

**Řešení pro 320 px (námitka kritika k dlaždicím):** `.dlazdice.male` podle 1.2 má `minmax(104px, 1fr)`, takže na 320 px obsahu (3 × 104 + 2 × 8 = 328) spadne do 2 sloupců a 3 řad a přidá ~71 px. Domov proto na kompaktní třídě použije **pevně 3 sloupce** (`repeat(3, minmax(0, 1fr))`) a stejné pravidlo navrhneme do 1.2 jako podnět správci DS.
- Na 320 px je dlaždice široká 101 px, uvnitř zbude 77 px na text. Nejdelší popisek „Rodokmeny“ (14 px, tučně) má ~72 px a vejde se. Kdyby se nevešel, zkrátí se třemi tečkami, ale řádek se nezalomí.
- „2 950 Kč“ (12 px) má ~50 px.
- Neřešíme to 2 sloupci, protože 3 řady by na 360 × 780 poslaly Budovy a Všechny pod lištu.

**Pojistka, kdyby měření v B2 ukázalo víc:** záhlaví karet Dnes a Pro Vojtu jen 19 + 4 místo 27 (−8 px), nebo hláška bez ikony. Rozhodne skutečné měření (`getBoundingClientRect`) v B2, ne tenhle výpočet.

Přehled nemá plné zelené tlačítko, nadpis oddílu nad dlaždicemi, kartu s čísly, spotřebu ani surový Markdown (1.2, „nepatří sem“).

---

## 5. Vyřadit, skrýt, sloučit

| Co | Proč | Kam místo toho |
|---|---|---|
| záložka Dnes | Přehled = Dnes (1a) | Přehled |
| karta Čísla | 1a; čísla mají domov v Soutěžích a projektech | dlaždice s Kč, obrazovka Soutěže, projekty |
| karta „Kdo nejvíc čerpá limit“ a „Celá spotřeba“ (12) | 2a: „používanost“ = zbytek limitů; podíl rutin je technika (review č. 7) | 1 řádek limitů ve Stavu Minie; pole `spotreba` v API zůstává |
| dlaždice Dnes, Úkoly, Domácnost, Nákupy, Rutiny | duplicity a nesouměřitelná čísla (review č. 2, diagnóza 5) | Dnes a Pro Vojtu jako karty, Nákupy a Úkoly v liště, rutiny v hlášce |
| záložka Víc | odkladiště 3 471 px | Úkoly › Pro Vojtu, Projekty, Soutěže, Stav Minie |
| záložka Domácnost | 2 seznamy jen ke čtení, totéž co Dnes | Úkoly › Doma |
| karty LEGO, Knihy v Nákupech | domov je projekt | projekty |
| LEGO „se ziskem 231“, „prohledáno“ | matou (231 > 11) | projekt LEGO |
| TV Sony (32) | 546 px textu, 1× týdně, není nákupní seznam | otázka 1 |
| Soundbary, „Brzy přibude“ (33, 36) | slib bez obsahu | — |
| Couple goals 2022 (31) | starý seznam z 2022 | skrýt v Domově po Aniččině OK (otázka 3), v Připomínkách zůstane |
| surový Markdown soutěží | review č. 25, 1.2 „nepatří sem“ | v Soutěžích jen řádek SOUHRN, celý text sbalený |
| kalendářní položka shodná s připomínkou | stejná věc 2× v Dnes | ukázat 1× |
| emoji z dat v řádcích | Smaragd: v rozhraní ikony, ne emoji | odstranit při zobrazení |
| více časů aktualizace na obrazovku | review č. 25 | Stav Minie; jinde jen hláška, když jsou data starší než 3 h |

Nic se nemaže z dat ani z API. Vyřazení je jen v rozhraní.

---

## 6. Nákupní seznam: návrh rozdělení (jen návrh, přesun až po OK Vojty i Aničky)

Dnes je v seznamu Nákupy 58 položek. Roztřídila jsem je odhadem podle textu:

| Nový seznam v Připomínkách | Odhad | Příklady |
|---|---|---|
| **Nákupy** (zůstane, appka ukáže jen tenhle) | ~20 | kapesníky, Bepanten, koriandr, hnojivo, sezamový olej, sádra, kuličky pro ptáčky |
| **Svatba** (nový) | ~28 | cedulky na židle, DJ, kniha hostů, prstýnky, krájení dortu |
| **Úkoly a poznámky** (do Domácích prací, nebo nový seznam „Ostatní“) | ~10 | naplánovat výstavu, vyzvednout knihu, prodat starý telefon, fotokniha, Babi filmy |

Udělá to Minie mimo továrnu (ZADANI, mimo rozsah), jen přesunem v Připomínkách, nic se nemaže. Appka se nemění: čte seznam „Nákupy“, takže po přesunu ukáže jen nákupy sama. Dokud přesun neproběhne, Nákupy ukazují celý seznam s poznámkou „Seznam obsahuje i jiné věci, rozdělení čeká na vaše OK“.

---

## 7. Datový kontrakt `/api/prehled`

Nic se neodebírá, formáty v ~/minie se nemění. Přibude:
- `limity` (nepovinné): `{ "pet_hodin_zbyva": 22, "pet_hodin_do": "23:00", "tyden_zbyva": 89, "cas": "…" }` ze souboru hlídače limitů. **Zjištění:** stav/kapacita.json ani stav/limity.json dnes neexistují (skripty/hlidac_limitu.py je má psát). Bez souboru se řádek ve Stavu Minie vynechá. **Závislost:** opravu hlídače (aby psal kapacita.json nebo limity.json) udělá Minie mimo zakázku. Vedoucí ji předá hned po B1. Do B5 musí tester vidět řádek limitů se skutečnými čísly, jinak je 2a nesplněné a B5 neprojde.
- Ostatní (dnešní a prošlé připomínky, týden, souhrn soutěží) se dá spočítat v appce z polí, která už jsou. Nové pole jen kvůli výkonu není potřeba.

Mimo Domov, jen pro informaci: dnešní akce ze soutěží (např. výhra „vyzvednout dnes na pokladně“) je jen volný text v soutěžích. Do Dnes se dostane, jen když ji Minie zapíše do kalendáře nebo Připomínek. Do Domova to parsovat nebudeme.

---

## 8. Otázky na Vojtu

1. **TV Sony:** hlídání cen televize je dnes v Nákupech jako 10 řádků textu (546 px). Hlídáš ji ještě? a) Ne nebo jen občas: z Domova pryč, Minie hlídá dál a do ranního souhrnu napíše jen pokles ceny *(doporučuji)* b) Ano: jeden řádek v Projektech „TV Sony · 31 999 Kč“ s detailem c) Ukončit hlídání úplně.
2. **Rozdělení nákupního seznamu (pro tebe i Aničku):** 58 položek rozdělit v Připomínkách na Nákupy (~20), Svatba (~28) a zbytek (~10) do Domácích prací. Nic se nemaže. a) Ano, takhle *(doporučuji)* b) Ano, ale zbytek do nového seznamu „Ostatní“ c) Ne, appka ukáže celý seznam.
3. **Pro Aničku (přes tebe nebo Minie):** v Připomínkách je starý seznam „Couple goals 2022“ (4 položky). Domov by ho přestal ukazovat, v Připomínkách zůstane. a) Skrýt v Domově *(doporučuji)* b) Nechat vidět v Úkoly › Doma, sbalený.
