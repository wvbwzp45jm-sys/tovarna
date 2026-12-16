# Zadání: Domov (přestavba rozložení)

Velikost: L · Stav: schváleno Vojtou 16. 12. (1a 2a 3a), fáze 1 · Repo: ~/kod/domov · Podklady: DIAGNOZA-TEST.md, VSTUPY.md, snimky/

## Problém
Vojtovými slovy (16. 12.): vadí mu „rozložení, nesystematičnost a nelogičnost prvků“. Appka rostla po kouscích (PB1) a každá nová věc dostala vlastní kartu nebo dlaždici. Příčiny z diagnózy:

1. **Stejná věc na 3–5 místech.** Soutěže (179 · 4,8 % · 2 950 Kč) jsou 4×, „rutina potřebuje pozornost“ 4×, úkoly Vojty 5× (souhrn 2×, dlaždice, Čeká na tebe, Pro Vojtu). Přehled (1 799 px, 2+ obrazovky) z velké části opakuje Dnes a Víc.
2. **Čísla a názvy lžou nebo se míchají.** „4 věci na dnešek“ jsou 3 prošlé a 1 dnešní, „Dnes a zítra“ zítřek neukazuje, „Nákupní seznam 58“ jsou hlavně úkoly a svatební poznámky, „12 věcí čeká na tebe“ vidí i Anička, ale jsou to Vojtovy úkoly. Na jedné kartě stojí vedle sebe osoby, domy, tipy, příležitosti, odehrané soutěže a rutiny.
3. **Stejný vzhled, jiné chování.** Řádky úkolů vypadají stejně, ale odškrtnout jde jen „Čeká na tebe“ a „Pro Vojtu“, ne Dnes a zítra ani Domácí práce. Dlaždice na Přehledu někdy otevřou projekt, někdy záložku, někdy kartu na Víc, kde stránka nese jiný název. Dvě různé hlášky o problému, dva vzhledy rozbalovače, dvě velikosti dlaždic.
4. **Záložka Víc je odkladiště.** 3 471 px (4+ obrazovky): 12 úkolů, 5 projektů, celá karta Soutěže, rutiny a spotřeba. Vojtův nejčastější seznam (úkoly) je zahrabaný na konci lišty.
5. **Široké displeje nejsou navržené.** Na tabletu a počítači je obsah ve sloupci ~560 px, dlaždice po 4 s osiřelou řadou, lišta roztažená přes celou šířku. Smaragd dnes výslovně říká „zvláštní desktopové rozvržení zatím neděláme“.

## Pro koho a kdy
| Kdo | Situace | Zařízení | Jak dlouho |
|---|---|---|---|
| Vojta | ráno a během dne „co hoří, co mám udělat“, odškrtnout, mrknout na soutěže, knihy, LEGO | telefon (hlavně), skládačka nebo dvoudisplejový telefon, počítač | pár vteřin; u projektů minuty |
| Vojta | večer nebo o víkendu u projektů (rodokmen, budovy, knihy) | počítač, tablet | minuty až desítky minut |
| Anička | co je doma potřeba, co koupit, jak dopadly soutěže | telefon, tablet | pár vteřin |
| oba | společně doma (plán dne, nákup) | tablet na stole, počítač | minuta |

Appka je společná, bez přepínače Vojta/Anička (Vojta 13. 12.). Rozlišení „čí věc“ proto musí být v obsahu (štítek V / A / oba), ne v profilu.

## Hlavní úkoly (podle četnosti)
Četnost podle toho, jak často se mění data (stav/, data/, git ~/minie za 9.–16. 12.); skutečné měření otevírání appky neexistuje.

1. **Zjistit, co dnes čeká a co hoří** (oba, několikrát denně). Připomínky a kalendář se exportují denně v 7:00, počasí 6:40, upozornění a stav rutin průběžně (ulohy.json každou hodinu).
2. **Odškrtnout hotovou věc** (oba, denně). 12 otevřených úkolů Vojty, 18 hotových za týden, 24 domácích prací s termínem, z toho část prošlá.
3. **Podívat se na soutěže: co se dnes hrálo a co vyhrálo** (oba, denně Vojta, týdně Anička). Statistiky se přepisují denně 6:15, denně ~14 přihlášek.
4. **Otevřít projekt a pokračovat v něm** (hlavně Vojta: Knihy denně, LEGO několikrát týdně, Rodokmeny a Budovy týdně). knihy.json 9 změn/týden, LEGO 5 změn/týden.
5. **Zjistit, co koupit** (oba, 1–2× týdně před nákupem). Seznam Nákupy v Připomínkách; dnes zaplevelený úkoly.
6. **Ověřit, že Minie a rutiny běží** (Vojta, jen při problému, jinak týdně). 1 problém dnes, detail úloh a spotřeby jen zřídka.

## Cíl (měřitelný)
Měří tester na 390 × 844 (pokud není řečeno jinak) skutečným klepáním, výchozí bod = DIAGNOZA-TEST.md.

- **Přehled = 1 obrazovka** na 390 × 844 bez rolování (dnes 1 799 px) a odpoví na úkol 1: co je dnes, co je prošlé, kolik úkolů, max 1 hláška o problému.
- **Každý hlavní úkol ≤ 2 klepnutí** z Přehledu (brána B1), odškrtnutí ≤ 1 klepnutí po zobrazení úkolu.
- **Každá informace má jeden domov.** Stejná karta ani stejné číslo stejného významu nejsou na dvou obrazovkách; Přehled smí mít jen odkaz s jedním číslem, které vede na ten domov (dnes 8 duplicit v diagnóze, oddíl 5 → 0).
- **Odškrtnout 1 klepnutím všude, kde je úkol vidět.** Řádek, který odškrtnout nejde, nesmí vypadat jako úkol (dnes 3 seznamy úkolů bez checkboxu → 0). Řádky z Připomínek jen ke čtení, bez checkboxu, s „odškrtni v Připomínkách“.
- **Čísla nelžou.** Každé číslo má jeden význam a popisek s jednotkou, „dnes“ jsou jen dnešní věci, prošlé zvlášť, nadpis slibuje jen to, co ukazuje (dnes 11 nesouladů v diagnóze, oddíl 6 → 0).
- **Odkaz s názvem X otevře obrazovku s nadpisem X** a lišta svítí na sekci, kam patří (dnes 4 dlaždice vedou na „Víc“).
- **Žádná sekce delší než 2 obrazovky** na 390 × 844, delší obsah je sbalený nebo na vlastní obrazovce (Víc dnes 3 471 px).
- **Rozložení na všech třídách zařízení:** bez vodorovného posunu a s dotykem ≥ 44 px na 320 × 568, 360 × 780, 390 × 844; na vnějším displeji skládačky (~344 × 882); na rozevřené skládačce (~884 × 1104); na dvoudisplejovém telefonu (dva panely ~540 px, pant uprostřed: žádný prvek přes pant); na tabletu 820 × 1180 na výšku i na šířku; na počítači 1280 × 800 a 1440 × 900. Od šířky ~820 se šířka využije (víc sloupců nebo seznam + detail), žádné osiřelé řady dlaždic, žádná lišta roztažená přes 1 400 px.
- **Datový kontrakt se nemění.** Žádná změna formátů v ~/minie ani zápisových cest serveru (zapisuje dál jen ukoly-vojta.md a knihy.json). Test: odpověď /api/prehled před a po se liší jen přidanými poli. Ostatní relace a rutiny nic nepoznají.
- **Anička neztratí, co používá.** Tester projde její úkoly 1, 3 a 5 a Anička dostane přes Vojtu krátkou otázku, co v appce používá.
- Automatické kontroly zůstanou zelené (kontrast, písmo, dotyk, přetečení, tmavý režim) a recenze B5 dá lepší skóre než výchozí stav.

## Mimo rozsah
- **Zápis do Připomínek z appky** (rozhodnuto při B0: v appce jen čtení, řádek z Připomínek nevypadá jako úkol a nese „odškrtni v Připomínkách“; zápis zpět může být samostatná zakázka).
- **Úklid dat** (rozdělení nákupního seznamu v Připomínkách) dělá Minie mimo továrnu po OK obou, viz otázka 3.
- Ovládání domácnosti přes Home Assistant a páteční košík Rohlíku (jen se jim v mapě nechá místo, nestaví se).
- Přepínač „Jsem Vojta / Anička“ (Vojta 13. 12. nechtěl).
- Obsah a vzhled uvnitř projektů (Rodokmeny, Budovy, Knihy, LEGO, Náhledy). Řešíme jen vstup do nich a cestu zpět.
- Nové zdroje dat (osobní kalendáře Vojty a Aničky, banky, trezor). Peníze z trezoru do appky nepatří nikdy.
- Seznam FlashSport (Vojtova práce, zůstává skrytý).
- Úprava Smaragdu samotného: změnu (rozložení pro široké displeje, šablony obrazovek, ikona Budovy vs Domácnost) navrhneme, ale udělá ji správce design systému v továrně po Vojtově OK.

## Co nevíme
- **Jak často kdo appku otevírá a na čem.** Žádné měření není; pořadí úkolů je odhad z frekvence změn dat. Nevíme ani, jestli Anička appku dnes vůbec používá a jaké mají konkrétní modely (skládačka, dvoudisplejový telefon).
- **Zápis do Připomínek.** Server dnes zapisuje jen data/ukoly-vojta.md a knihy.json. Připomínky jsou jen ke čtení a exportují se 1× denně v 7:00, takže odškrtnutí na telefonu se v appce projeví až další den. Jestli jde bezpečně zapisovat zpět do sdílených seznamů Připomínek, je mimo tuto zakázku (rozhodnuto při B0).
- **Kalendář je prakticky prázdný.** Hub vidí jen kalendáře sdílené s účtem Naoko a export bere jen dnešek; dnes v něm byla jediná položka „Scheduled Reminders“. Zítřek ani týden se neexportuje.
- **Smaragd nemá šablony obrazovek ani pravidla pro široké displeje** (README, oddíl Mezery: obsah max 720 px, jen centrovat). Mapa obrazovek ve fázi 1 je bez nich nemůže přiřadit; návrh Smaragdu 1.2 (pravidla rozložení) připravuje správce DS souběžně.
- **Majetek** není prázdný, jak píše VSTUPY.md: prehled.json z 13. 12. má aspoň deskovky (20) a knihy (10), ale projekt nemá stránku (index.html), takže dlaždice by dnes neměla kam vést.
- „Používanost“ (otázka 2).

## Otázky pro Vojtu
1. **Přehled vs. tvoje přání z 13. 12.** Diagnóza ukázala, že dnešní Přehled z velké části opakuje Dnes a Víc. Navrhuju: Přehled bude zároveň „Dnes“ (nahoře dnešek, prošlé a co čeká na tebe, pod tím dlaždice projektů s jedním číslem), samostatná záložka Dnes a karta Čísla zaniknou a výdělek knih, LEGA a soutěží se ukáže přímo v jejich dlaždici. Appka se dál otevírá na Přehledu a dlaždice vedou rovnou do projektů. Pro Vojtu zůstane, jen bez opakování na třech místech. a) Ano *(doporučuji)* b) Ne, Přehled zůstane rozcestník dlaždic a Dnes zvlášť c) Ukaž mi nejdřív obojí ve variantách směru.
2. **Co jsi myslel „používaností“** (dnes karta „Kdo nejvíc čerpá limit“)? a) Zbytek limitů Claude (5h a týden) jedním řádkem u stavu Minie *(doporučuji)* b) Podíl rutin na limitu jako dnes, jen jinde c) Jak často appku otevíráte d) Vyřadit.
3. **Nákupní seznam jen na nákupy?** Dnes v něm je 58 položek, většinou úkoly a svatba. a) Ano, navrhnu rozdělení a přesunu ho po OK tvém i Aniččině, appka pak ukáže jen nákupy *(doporučuji)* b) Ne, appka ukáže celý seznam.

Rozhodla jsem sama (podle kritika B0): Majetek dostane v mapě místo (dlaždice a karta už v ostrém Domově od 16. 12., commit ff214a6; pole `majetek` v /api/prehled patří do datového kontraktu). Připomínky v appce zůstávají jen ke čtení. Široké displeje se navrhnou hned, ale postaví se až po tvém OK k pravidlům rozložení Smaragdu 1.2 (posílám zároveň).

## Brána B0 (kritik, 16. 12.)
Verdikt: pustit s úpravou. Zapracováno: zápis do Připomínek a úklid dat mimo zakázku, datový kontrakt a Aniččin průchod v cílech, kolize s VKUS jako otázka 1, otázky Majetek a Připomínky rozhodnuté. Nepřijato: rozdělit na dvě zakázky A/B. Struktura se musí navrhnout pro všechny velikosti najednou (Vojta 16. 12.), jen stavba jde po etapách: nejdřív telefon, pak široké po OK ke Smaragdu 1.2. Riziko „na jednu obrazovku se to nevejde“ ověří drátěný náčrt Přehledu se skutečnými daty před B1 (PB9).
