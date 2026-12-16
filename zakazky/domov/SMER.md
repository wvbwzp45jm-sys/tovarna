# Směr: Domov (přestavba) · fáze 2, verze 2 (po B2)

Stav: 16. 12. 2026 večer, designér. Verze 2 zapracovává recenzi B2 (RECENZE-SMER.md) a kritika B2 (ROZHODNUTI.md, „Brána B2“). Tři varianty se liší strukturou, ne barvou, a všechny stojí na ZADANI.md (1a 2a 3a), OBSAH.md v3 a Smaragdu 1.2.

Data: `/api/prehled` z 16. 12. 19:32, vložená do souborů (PB9). Náčrty vyrábí `navrhy/generuj-nacrty.py` (`python3 generuj-nacrty.py prehled.json`). Nejhorší den je `domov-a/nejhorsi-den.html`: data jsou upravená jen v náčrtu (2 dnešní věci, 2 prošlé, delší hláška).

## Co mají všechny tři společné

- **Navigace:** Přehled · Úkoly · Nákupy · Projekty. Do 839 px spodní lišta, od 840 px postranní panel.
- **Přehled je zároveň Dnes.**
  - Souhrn je na 1 řádek bez čísel.
  - Hláška je 1 řádek s textem z dat a vede na Stav Minie.
  - „Po termínu 2“ je na Přehledu jednou. Počítá Domácí práce + Opravit a vede na Úkoly › Doma › Po termínu.
- **Karta Dnes (S2, C1):**
  - Má nejvýš 2 řádky, oba stejného typu (`a.radek` se šipkou) a stejného tvaru „co · počet · názvy“.
  - Řádek „Dnes n“ ukazuje jen dnešek a řádek „Po termínu n“ jen prošlé. Týden ani úkoly Vojty v ní nejsou.
  - Víc dnešních věcí se slije do jednoho řádku („Dnes 2 · Leštidlo…, Vyčistit…“). Karta proto neroste a Přehled má na běžný i nejhorší den stejnou výšku.
  - Řádky z Připomínek nemají checkbox. Záhlaví karty nese štítek „z Připomínek“ a cílová obrazovka větu „jen ke čtení · odškrtni v Připomínkách · stav z 7:00“.
- **Dlaždice (S1):**
  - Pravidlo: jediný druh čísla je skutečně získané Kč, a ukáže se jen když je > 0. Nula ani odhad se neukazují.
  - Dnes má číslo jen Soutěže (2 950 Kč). Knihy mají získáno 0 Kč a očekávání (17 167 Kč) by sváděla. LEGO výdělek v datech nemá. Rodokmeny a Budovy nevydělávají.
  - Až Knihy něco prodají, číslo se objeví samo.
- **Soutěže (S4):** dlaždice vede na obrazovku „Soutěže“ (úroveň 2, šablona Detail). Ta má zpět, odpověď ze SOUHRN, výhry a čísla celkem v `.cislice` a lišta svítí na Projektech.
- **Stav Minie (S5):** vstup je i bez problému, přes Projekty › oddíl Minie › „Stav Minie · 1 upozornění“, nejen přes hlášku. Řádek limitů se bez pole `limity` nevykreslí (ověřeno: API pole nemá, obrazovka žádný řádek ani „—“ nemá).
- **Úkoly Vojty:**
  - Na Přehledu je jen název úkolu (text do první dvojtečky, např. „Simulátory pro Továrnu“), takže je vidět, co se odškrtává (A1).
  - Na Úkolech je text nejvýš 2 řádky.
  - Karta Pro Vojtu má štítek V a obrysové tlačítko „Všechny 13“.
- **Úkoly od 600 px (A2, A3, C4, B4, kritik 2):**
  - Doma | Pro Vojtu jsou vedle sebe bez přepínače, s nadpisy a štítky oba / V. Na 768 je mezera přes střed, tedy přes ohyb.
  - Přepínač zůstává jen na telefonu (A a C).
- **Střední šířka 600–839:** Přehled má dvě karty vedle sebe a 6 dlaždic v řadě, lišta zůstává dole. Na Úkolech jsou 2 sloupce.
- **Ostatní obrazovky:** Nákupy jsou v náčrtu jen jako šablona Stav („Mimo náčrt směru“), protože se mezi variantami neliší. Projekty a Majetek jsou v náčrtu jako jednoduchý seznam.

**Klikací náhled:** `http://127.0.0.1:8765/projekty/tovarna/domov-a/` (a `-b/`, `-c/`), dlaždice Náhledy.

---

## Varianta A · Karty
- **Mapa obrazovek:**
  - **Přehled:** hlavička · hláška · karta Dnes (2 řádky) · karta Pro Vojtu V (3 úkoly s checkboxem, odškrtnutí 1 klepnutím, tlačítko „Všechny 13“) · dlaždice 3 × 2.
  - **Úkoly:** na telefonu přepínač Doma · Pro Vojtu (pamatuje se na zařízení, výchozí Doma), od 600 px vedle sebe.
  - **Úroveň 2:** Soutěže, Stav Minie, projekty.
  - **Střední a široká:** Dnes | Pro Vojtu, pod nimi 6 dlaždic v řadě.
- **Proč:**
  - Každý blok má jednu práci a jeden typ řádku: karta ke čtení, karta k odškrtávání, rozcestník.
  - Vojta odškrtne 3 nejbližší úkoly přímo z Přehledu.
  - Na nejhorší reálný den se nic nemění, protože karta Dnes neroste.
- **Co obětuje:** přepínač na telefonu je skrytý stav (na sdíleném telefonu se otevře poslední volba) a rezerva na výšku je jen 17 px.
- **Náhled:** navrhy/smer-a/ (index.html, nejhorsi-den.html) · ~/minie/projekty/tovarna/nahledy/domov-a/

## Varianta B · Jeden seznam (bez přepínače)
- **Mapa obrazovek:**
  - **Přehled:** hlavička · hláška · jedna karta se dvěma oddíly: „Dnes doma · z Připomínek“ (2 řádky) a „Pro Vojtu V“ (3 úkoly s checkboxem, „Všechny 13“) · dlaždice 3 × 2. Od 600 px stojí oddíly v kartě vedle sebe.
  - **Úkoly:** **nikde přepínač.** Na telefonu jedna stránka podle naléhavosti:
    1. Doma: Po termínu, Dnes.
    2. Pro Vojtu: 1. skupina otevřená, ostatní sbalené.
    3. Doma později: Tento týden, Opravit a Později, sbalené.

    Od 600 px Doma | Pro Vojtu vedle sebe.
- **Proč:**
  - „Čí věc“ je vidět v obsahu (štítek oba / V), ne ve skrytém filtru (VKUS 13. 12., námitka B1).
  - Úkoly jsou jedna stránka, takže nic nepřepínáš a nic se nepamatuje.
  - Vojtův seznam začíná na telefonu v polovině první obrazovky (445 px), ne až za domácími pracemi.
- **Co obětuje:** Tento týden doma je na telefonu sbalený (o 1 klepnutí dál) a Úkoly mají těsně pod 2 obrazovky.
- **Náhled:** navrhy/smer-b/ · ~/minie/projekty/tovarna/nahledy/domov-b/

## Varianta C · Jen čtení
- **Mapa obrazovek:**
  - **Přehled:** stejné rozložení jako A, ale **na Přehledu se nic neodškrtává.** Karta Pro Vojtu ukazuje 3 úkoly jako řádky-odkazy (`a.radek`) na Úkoly › Pro Vojtu. Celá obrazovka má jeden typ řádku.
  - **Úkoly:** jako A.
- **Proč:**
  - Co vypadá stejně, chová se stejně (K2): na Přehledu je všechno odkaz a odškrtává se jen na Úkolech.
  - Nikdo neodškrtne Vojtův úkol omylem při mrknutí na sdíleném tabletu.
  - Přehled je čistý rozcestník a odškrtávání má jedno místo.
- **Co obětuje:** odškrtnutí úkolu Vojty trvá 2 klepnutí místo 1 (VKUS 13. 12. „nechci překlikávat“).
- **Náhled:** navrhy/smer-c/ · ~/minie/projekty/tovarna/nahledy/domov-c/

**Opraveno proti verzi 1:**
- C1 (K3): karta Dnes má jen dnešek a prošlé. Týden a „13 úkolů“ z ní zmizely.
- C3: široký Přehled C je podle šablony (dlaždice přes celou šířku), ne Dnes | dlaždice.

---

## Měření (designér, 16. 12. ~20:10)

Měřila jsem `kontroly/prohlizec.js` ve vestavěném prohlížeči. Emulace velikosti se nastavila před každým měřením, nakonec byl prohlížeč vrácen na desktop.

**Automatické kontroly:** ve všech řádcích tabulky 0 přetečení, 0 malých dotykových cílů, 0 chyb kontrastu, 0 písma pod 12 px, 0 prvků bez názvu, 0 emoji a 0 plných zelených tlačítek (`zelene: true`). Na 1280 je vlevo panel.

**Tmavý režim (A, 390):**
- První běh ukázal 1 nález kontrastu. Druhý běh po doběhnutí přechodu barev měl 0, takže šlo o záznam z přechodu barev.
- Úkoly v tmavém režimu mají 0.

**Jak číst výšky:** prohlížeč nemá safe area. „Konec“ je spodní hrana posledního bloku Přehledu. V PWA na iPhonu se přičte 47 px nahoře a rozpočet bez rolování je 679 px (OBSAH v3). Na Androidu 360 × 780 se přičte ~40 px a lišta začíná na ~704.

| Varianta · obrazovka | 390 × 844 | 360 × 780 | 768 × 1024 | 1280 × 800 |
|---|---|---|---|---|
| A · Přehled, data 16. 12. | konec **662** z 679, rezerva 17; dlaždice v PWA ~709 z 750 | — | 429, 1 obr. | 429, 1 obr. |
| **A · Přehled, nejhorší den** (2 dnes, 2 prošlé, dlouhá hláška) | **662**, beze změny | **662**; dlaždice v PWA ~702 z ~704, celé nad lištou; posune se jen 22 px prázdného odsazení pod lištou | — | — |
| A · Úkoly | Doma 1,2 obr., Pro Vojtu 1,4 obr. | — | 2 sloupce | 2 sloupce |
| B · Přehled | konec **654** z 679, rezerva 25 | 654; dlaždice v PWA ~694 z ~704 | 463 | 463 |
| B · Úkoly | **1,9 obr.** (1 580 px), Pro Vojtu začíná na 445 px | 2,0 obr. (1 580 / 780) | 1,0 obr., 2 sloupce | 1,2 obr., 2 sloupce |
| C · Přehled | konec **662** z 679, rezerva 17 | 662 | 429 | 429 |
| C · Úkoly | Doma 1,2 obr., Pro Vojtu 1,4 obr. | — | 1,1 obr., 2 sloupce | 1,4 obr., 2 sloupce |

Doplňující údaje:
- A a C mají Úkoly ze stejné funkce generátoru, čísla jsou změřená na C po zkrácení textu na 2 řádky. A před tou úpravou: Pro Vojtu 1,6 obr.
- Soutěže, Projekty a Stav Minie (A, 390): 1 obrazovka, zelené. Nadpis odpovídá odkazu (Soutěže, Projekty, Stav Minie) a lišta svítí na Projektech.

**Co měření nepokrylo:**
- 320 px a skládačka nejsou změřené. Duo (dva segmenty) jen přes CSS Smaragdu, bez emulace.
- B na 360 × 780 je přesně na hraně 2 obrazovek. Kdyby šlo o víc, zbývá ještě sbalit Dnes, nebo ukázat z 1. skupiny Vojty jen 3 úkoly + Všechny.

**Snímky** (snimky/2026-12-16-smer2-*.jpg, zmenšené 0,4–0,6×):
- a-prehled-390, a-prehled-390-nejhorsi-den, a-prehled-390-tmavy, a-ukoly-vojta-390 (pořízený ještě se 3 řádky textu), a-ukoly-768, a-prehled-1280, a-ukoly-1280
- b-prehled-390, b-ukoly-390, b-prehled-1280 a b-ukoly-1280 (oba 1280 jsou ještě před odebráním nadpisu „Co čeká“ a před zkrácením textu na 2 řádky)
- c-prehled-390, c-prehled-1280

Starší snímky verze 1 (smer-*) jsem smazala.

---

## Odchylky pro správce DS

U každé jsem nejdřív zkusila existující prvek Smaragdu. Odchylkou zůstává jen to, co nešlo.

**Vyřešeno existujícími prvky (už nejsou odchylkou):**
| Bylo | Řešení teď |
|---|---|
| Holý odkaz „Celý týden ›“ / „Všechny 13 ›“ v záhlaví karty (kritik) | „Celý týden“ zrušen, řádky Dnes samy vedou na Úkoly › Doma. „Všechny 13“ je obrysové `.tlacitko` v kartě (1.2: „akce ke kartě obrysově v kartě“). Zbylá drobnost je O1. |
| Smíšené typy řádků v kartě Dnes, `.radek` + `a.radek` (kritik) | Oba řádky jsou `a.radek` se šipkou. |
| Široký Přehled C, Dnes \| dlaždice (kritik) | C má na široké stejné rozložení jako šablona: karty vedle sebe a dlaždice přes celou šířku. |
| Pododdíl uvnitř karty s linkou (B) | Obyčejné `h3` jako v dnešním Domově (karta Pro Vojtu se skupinami). |
| Štítek osoby v `.oddil` | Nadpis panelu je `h2` se `.osoba`, bez úprav `.oddil`. |
| Odkaz na Soutěže a Stav Minie | Šablony Detail a Seznam, `.hlavicka-pod`, `.cislice`, `a.radek`. |

**Zbývající odchylky** (lepidlo je ve `<style>` náčrtu, jen z tokenů):
| ID | Co | Proč to nejde existujícím prvkem | Návrh do Smaragdu |
|---|---|---|---|
| O1 | Obrysové tlačítko v záhlaví karty se zápornými okraji (`margin-block: −12px`), aby záhlaví nebylo o 17 px vyšší | `.tlacitko` má min. 44 px a `h2` karty ~20 px. Bez toho by Přehled A měl ~679 z 679 px, tedy nulovou rezervu. | Modifikátor `.karta > h2 .tlacitko` (akce ke kartě v záhlaví, nezvětšuje záhlaví) |
| O2 | Hláška jako odkaz na 1 řádek (`a.hlaska`, zkrácení třemi tečkami, šipka) | `.hlaska` je `div` s víceřádkovým textem. Šablona Přehled chce „nejvýš 1 hláška na 1 řádek“ a ZADANI hlášku jako vstup na Stav Minie, a to bez nové třídy nejde. | `a.hlaska` (celá plocha odkaz, 1 řádek) |
| O3 | Zkrácení řádku na 1 řádek (`.jeden`) a textu úkolu na Úkolech na 2 řádky (line-clamp) | Smaragd zná jen „sbalit text delší než 6 řádků“. Úkoly Vojty mají až 300 znaků. | Třída zkrácení pro `.radek` a `.ukol` |
| O4 | Dlaždice na kompaktní pevně 3 sloupce, od 600 px 6 v řadě | `.dlazdice.male` má `minmax(104px,1fr)`, takže na 320 px obsahu spadne do 2 sloupců a 3 řad (+71 px), na střední dá 5 + 1 osiřelou. | `.dlazdice.male` = `repeat(3)` / od 600 `repeat(6)` (podnět už v OBSAH v3) |
| O5 | Víceřádkový `.ukol`: checkbox zarovnaný nahoru | `.ukol` centruje, což u 2 řádků vypadá jako chyba. | `align-items: flex-start` v `.ukol` |
| O6 | Přesně 2 sloupce i na široké (Přehled A/C: Dnes \| Pro Vojtu; Úkoly: Doma \| Pro Vojtu) | `.mrizka` dává od 840 px auto-fill po 264, tedy 3 sloupce, a druhá karta nechá prázdný třetí. | `.mrizka.dve` |
| O7 | Ikony projektů | Rodokmeny používají `projekty`, stejně jako cíl lišty Projekty. Knihy mají `dokument`, LEGO `cena`, „Všechny“ `dal`, Budovy a Domácnost sdílejí `domacnost`. | Nové ikony kniha, kostka, strom, budova |
| O8 | Pořadí bloků Přehledu: Dnes a Pro Vojtu před dlaždicemi (recenze S3, R9) | Šablona 1.2 má dlaždice 3., Čeká 4., Dnes 5. Vojta ve 1a chce dnešek nahoře. | Výjimka v šabloně: „Dnes a Čeká před dlaždicemi, když se vše vejde“ |
| O9 | Pravidlo čísla na dlaždici: číslo jen když je > 0, jinak bez čísla (S1) | README: „všechny nebo žádná“. 1a a VKUS 13. 12. chtějí výdělek v dlaždici, ale jen Soutěže ho dnes mají. | „Jeden druh čísla; dlaždice bez něj je bez čísla“ |

Všech 9 musí projít relací Design systém a Vojtovým OK před B3 (CLAUDE.md bod 12). Smaragd jsem neměnila.

## Doporučení designéra

**Doporučuji A.**
- Po úpravách jediná splní všechno zároveň:
  - Přehled na 1 obrazovku i v nejhorší den (662/679),
  - odškrtnutí 1 klepnutím z Přehledu,
  - Úkoly do 1,4 obrazovky,
  - Doma | Pro Vojtu vedle sebe od 600 px.
- Přepínač zbyl jen na telefonu, kde má každý svůj.
- B je teď poctivá volba bez přepínače (1,9 obrazovky, Vojtův seznam v půlce první obrazovky). Platí za to sbaleným týdnem doma a jednou kartou se dvěma oddíly.
- C je nejkonzistentnější, ale bere Vojtovi denní 1 klepnutí.

## Recenze (B2)
| Varianta | Nálezy 3–4 | Nálezy 2 | Poznámka |
|---|---|---|---|
| A | 0 | A1, A2, S1, S2, S4, S5 | v2: vše opraveno, S3 → O8 |
| B | 0 | B1, B2, B4, B5, S1, S2, S4, S5 | v2: B1 (karta bez nadpisu „Dnes“ nad úkoly Vojty, akce u svého oddílu), B2 (1,9 obr.), B3 (podtitulek bez „podle termínu“), B4 opraveno |
| C | C1 (3) | C2 | v2: C1 opraveno (karta Dnes jen dnešek a prošlé), C3 a C4 opraveno; C2 je vědomá cena varianty |

## Kritik (B2)
Pustit s úpravou. Zapracováno výše: nejhorší den, střední třída, pojmenované odchylky, otázky.

## Doporučení vedoucí
A. Recenzent (A i B prošly, C v první verzi neprošla, v druhé opraveno) i kritik B2 (pustit s úpravou) řadí A první: jako jediná splní najednou Přehled na 1 obrazovku, odškrtnutí z Přehledu 1 klepnutím a Úkoly pod 2 obrazovky. Na Přehledu se varianty po úpravách liší málo, rozdíl je hlavně v Úkolech (přepínač / jeden seznam) a v tom, jestli se odškrtává z Přehledu. Odchylky O1–O9 posoudí správce DS po volbě a půjdou Vojtovi k OK před B3.

## Vojta vybral (16. 12. 2026, 20:07)
A – „Pojdme A“ (iMessage, ověřeno v chatu). Vybíral podle popisu a Náhledů, snímky mu nedorazily.

---

## Otázka pro Vojtu
1. **Směr Domova:**
   - a) Karty: na Přehledu dnešek a 3 tvoje úkoly k odškrtnutí, na telefonu Úkoly s volbou Doma · Pro Vojtu, na tabletu a počítači vedle sebe *(doporučuji)*.
   - b) Jeden seznam: Úkoly bez volby, na telefonu nahoře dnešek doma, pod ním tvoje úkoly, týden sbalený.
   - c) Jen čtení: na Přehledu se nic neodškrtává, úkoly jsou odkazy, odškrtává se jen v Úkolech.

## Otázky pro Aničku (přes Vojtu nebo Minie)
1. Co v Domově na telefonu nebo tabletu opravdu otvíráš a co tam hledáš?
2. Na seznamu úkolů: chceš vidět jen domácí práce, nebo i to, co má na seznamu Vojta?
3. Starý seznam „Couple goals 2022“ (4 položky): má ho Domov dál ukazovat? V Připomínkách zůstane tak jako tak.
