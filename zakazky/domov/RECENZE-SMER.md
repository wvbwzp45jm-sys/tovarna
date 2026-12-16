# Recenze: Domov, výběr směru (3 varianty náčrtu)

## 2026-12-16 · brána B2 · Přehled a Úkoly, varianty A (Přehled s úkoly), B (Jeden seznam), C (Rozcestník)
Recenzent nečetl SMER.md ani ROZHODNUTI.md. Posuzováno proti RECENZE.md v1.1, ZADANI.md, README Smaragdu 1.2 a prohlížeči (390×844, 360×780, 768×1024, 1280×800, tmavý režim na 390; emulace nastavena před každým měřením, nakonec vrácen desktop). Měřeno `kontroly/prohlizec.js` na Přehledu i na Úkolech (obě záložky) v každé velikosti; data jsou statická, klikací jen hash navigace.

**Automatické kontroly [A] (všechny tři varianty stejně):** zelené. Žádné přetečení (R2, R10), dotyk ≥ 44 px (P2), písmo ≥ 12 px (P3), kontrast ve světlém i tmavém režimu bez nálezu (P1), přístupné názvy (P4), žádné emoji (K1), 0 plných zelených tlačítek (R3, R13), 4 cíle navigace, od 840 px postranní panel 256 px (R13). Přehled se vejde do 1 obrazovky na 360×780, 390×844, 768×1024 i 1280×800 (R11): A 844/844, B 844/844, C 844/844 (obsah A 751, B 726, C 650 px z 751 dostupných).
Neměřeno: T1/T2 (statický náčrt, nemá smysl), P5 (fokus, reduced-motion) jen letmo.

## Nálezy společné všem třem (jsou v zadání dlaždic, ne rozdíl mezi variantami)
| # | Pravidlo | Kde | Co vidím | Důkaz | Záv. | Náprava |
|---|---|---|---|---|---|---|
| S1 | K3 | Přehled, dlaždice | Knihy nesou „0 Kč“ (vyděláno), Soutěže „2 950 Kč“ (získáno), LEGO, Rodokmeny, Budovy nic. README: dlaždice buď všechny číslo stejného druhu, nebo žádná. „0 Kč“ u Knih navíc svádí (očekáváno 15 847 Kč). | snímky 390 všech variant | 2 | Číslo jen tam, kde je souměřitelné (peníze: Knihy, LEGO, Soutěže), nebo žádné; „0 Kč“ nezobrazovat. |
| S2 | K2 | Přehled › Dnes | Řádek „Leštidlo a sůl do myčky 19:00“ vypadá jako úkol, ale nejde odškrtnout; vysvětlení „odškrtni v Připomínkách“ je jen na Úkolech, ne na Přehledu. | všechny varianty, 390 | 2 | Stejná jednořádková poznámka nebo ikona zámku u řádku z Připomínek už na Přehledu. |
| S3 | R9 | Přehled | Pořadí bloků: Dnes (+ Pro Vojtu) je před dlaždicemi, šablona říká dlaždice 3., Čeká na tebe 4., Dnes 5. Pořadí zjevně vyplývá ze zadání (Přehled = Dnes), ale rozchází se s README 1.2. | DOM všech variant | 1 | Buď zapsat výjimku do README Smaragdu, nebo pořadí srovnat. |
| S4 | U1/R16 | Dlaždice Soutěže | Odkaz „Soutěže“ otevře obrazovku „Projekty“ (titulek Projekty · Domov), tedy nadpis ≠ odkaz. V náčrtu je to zástupná obrazovka „Jinde“, ale v ZADANI je to přesně cíl „odkaz X otevře obrazovku X“. | klik v A: `#soutěže` → h1 „Projekty“ | 2 | Soutěže mají vlastní obrazovku úrovně 2. |
| S5 | U6/U7 | Stav Minie | Cesta na Stav Minie existuje jen přes červenou hlášku. Když problém není, z navigace ani z Přehledu nevede nic (úkol 6 týdně). | DOM, žádný odkaz | 2 | Odkaz Stav Minie pod Všechny/Projekty nebo v patičce Přehledu. |

## Varianta A · Přehled s úkoly
Přehled (390): hlavička, 1 hláška, karta Dnes (2 řádky + „Celý týden“), karta Pro Vojtu (3 úkoly s checkboxem + „Všechny 13“), 6 dlaždic. Úkoly: přepínač Doma / Pro Vojtu, titulek se mění („Úkoly · Pro Vojtu“).
| # | Pravidlo | Kde | Co vidím | Důkaz | Záv. | Náprava |
|---|---|---|---|---|---|---|
| A1 | U7/R5 | Přehled › Pro Vojtu | Úkoly oříznuté na 1 řádek: „Simulátory pro Továrnu: 1) Xcode z App S…“, „Domácnost → Automatizace: „Lidé přijdou…“. Odškrtává se úkol, jehož smysl není vidět. | snímek 390, kontrola řádků | 2 | 2 řádky s ellipsou, nebo skrýt dlouhý popis až za první větou. |
| A2 | R7/U7 | Úkoly na 1280 | Seznam Doma ve 2 sloupcích, ale Pro Vojtu zůstává za přepínačem, takže na široké se druhý seznam nevyužije. | snímek 1280 | 2 | Od 840 px oba seznamy vedle sebe, přepínač skrýt. |
| A3 | R10 | Úkoly na 768 | Skupiny v 1 sloupci (README: od střední 2 sloupce). | 768: obrazovka 1 sloupec | 1 | Skupiny v mřížce 2. |
| A4 | K3 | Přehled › Dnes | „Po termínu 2“ je v kartě Dnes (stejně jako v OBSAH). Pojmenování i barva (červená) to rozlišují, přijatelné. | snímek | 1 | Nechat. |
**Kognitivní průchod (390, bez rolování):** 1 Co dnes čeká → vidím hned (Dnes + počasí v hlavičce, hláška). 2 Odškrtnout úkol Vojty → 1 klepnutí na Přehledu (kontrolu dosahu palce splňuje, nízko ve středu). Odškrtnout domácí věc → nejde, text „odškrtni v Připomínkách“ až na Úkolech (S2). 3 Soutěže → dlaždice, 1 klepnutí, ale číslo je „získáno“, ne dnešní (S4). 4 Projekt → dlaždice, 1 klepnutí. 5 Co koupit → záložka Nákupy (nenáčrtnuto). 6 Minie → jen přes hlášku (S5).
**Dobře (nerozbít):** karta Dnes obsahuje jen dnešek a prošlé, úkoly Vojty jsou samostatná karta s nadpisem; Přehled 1 obrazovka s rezervou 100 px nad lištou na 390; na 768 jsou Dnes a Pro Vojtu vedle sebe.
**Verdikt A:** PROŠLA (nálezy 1–2, žádná 3–4).

## Varianta B · Jeden seznam
Přehled: jedna karta „Dnes“ se dvěma sloupci na široké, uvnitř podnadpis „Pro Vojtu“ s 3 úkoly a „Všechny 13“. Úkoly: jeden seznam „Doma, z Připomínek [oba]“ a pod ním „Pro Vojtu [V]“ (2 sloupce od 840 px).
| # | Pravidlo | Kde | Co vidím | Důkaz | Záv. | Náprava |
|---|---|---|---|---|---|---|
| B1 | K3/R5 | Přehled | Úkoly Vojty (13, bez termínu) jsou v kartě s nadpisem „Dnes“. Podnadpis „Pro Vojtu“ a vlastní odkaz to zmírňují, ale na 1280 stojí „Celý týden >“ úplně vpravo nad sloupcem Pro Vojtu a vypadá jako jeho akce. | snímky 390 a 1280 | 2 | Oddělit karty (jako A) nebo přesunout „Celý týden“ do sloupce Dnes. |
| B2 | R8/U8 | Úkoly 390 | Jeden seznam má 1 864 px = 2,2 obrazovky na 390 (2,4 na 360); zadání: žádná sekce nad 2 obrazovky. Pro Vojtu začíná až na 924 px, tj. pod 1. obrazovkou, a Vojtův nejčastější seznam je za dlouhým seznamem domácích věcí. | změřeno `vyska`, `#ukoly-vojta.top` | 2 | Sbalit Doma od „Tento týden“ níž, nebo přepínač jako A/C. |
| B3 | U2 | Úkoly, podtitulek | „podle termínu“, ale Pro Vojtu je řazeno po skupinách, ne podle termínu. | text | 1 | Odstranit podtitulek nebo zpřesnit. |
| B4 | R10 | Úkoly 768 | Jeden sloupec široké karty, 1,7 obrazovky, Pro Vojtu pod ohybem. | 768 | 2 | 2 sloupce od 600 px. |
| B5 | U7/R5 | Přehled › Pro Vojtu | Stejné oříznutí úkolů na 1 řádek jako A1. | snímek | 2 | viz A1. |
**Kognitivní průchod:** 1 Co dnes → vidím (karta Dnes). 2 Odškrtnout → 1 klepnutí, ale pod nadpisem „Dnes“ (B1). Seznamy úkolů: Vojta musí rolovat přes domácí věci (B2). Rozlišení čí je věc štítky „oba“ a „V“ (dobře, přesně podle zadání). 3, 4 stejně jako A. 6 jako S5.
**Dobře (nerozbít):** štítky V / oba (zadání o rozlišení bez profilu); dvě oddělená hnízda Doma / Pro Vojtu viditelná najednou na 1280; hlavička Úkoly přesně říká „Doma 24 · Pro Vojtu 13“.
**Verdikt B:** PROŠLA (jen dvojky, B2 porušuje měřitelný cíl zadání „max 2 obrazovky“ a je třeba ji opravit před B3).

## Varianta C · Rozcestník
Přehled: karta Dnes se 4 řádky-odkazy (Po termínu 2, Leštidlo 19:00, Tento týden doma 5 věcí, Pro Vojtu 13 úkolů) + dlaždice; bez checkboxů. Úkoly: přepínač Doma / Pro Vojtu, od 840 px oba sloupce vedle sebe, úkoly Vojty zalamované do 3 řádků.
| # | Pravidlo | Kde | Co vidím | Důkaz | Záv. | Náprava |
|---|---|---|---|---|---|---|
| C1 | K3 | Přehled › Dnes | Čtyři stejně vypadající řádky mají čtyři různé významy čísla: „2“ (prošlé), „19:00“ (čas), „5 věcí“ (týden), „13 úkolů“ (otevřené, bez termínu). Karta „Dnes“ ukazuje týden a všechny Vojtovy úkoly. Přesně vzorový případ „Dnes a zítra“ z 11. 12. a cíl „čísla nelžou“. | snímek 390 | 3 | Dnes jen dnešek a prošlé; týden a Pro Vojtu jako samostatný blok nebo řádek mimo kartu Dnes. |
| C2 | U7/R4 | Přehled | Přehled neukáže jedinou skutečnou věc k odškrtnutí. Úkol 2 trvá 2 klepnutí + scroll, i když na obrazovce zůstalo 100+ px volného místa (obsah 650/751). | snímek 390, 768 | 2 | Použít volné místo pro 3 úkoly (jako A). |
| C3 | R7/R10 | Přehled 1280 | Karta Dnes a dlaždice vedle sebe v 1024, spodní polovina obrazovky prázdná. | snímek 1280 | 1 | Přidat Pro Vojtu sem. |
| C4 | R10 | Úkoly 768 | 1 sloupec, přepínač. | 768 | 1 | 2 sloupce. |
**Kognitivní průchod:** 1 Co dnes čeká → vidím počty, ale ne „co hoří“ (jen jedna prošlá věc jménem). 2 Odškrtnout úkol → Přehled › Pro Vojtu 13 úkolů › checkbox = 2 klepnutí (v rámci cíle, ale víc než u A/B). Poznám, že to je ono? Dnes/Pro Vojtu řádky vypadají jako stejné odkazy, takže „13 úkolů“ ve „Dnes“ zmate Aničku (co je pro Vojtu). 3, 4, 6 jako A.
**Dobře (nerozbít):** úkoly Vojty zalamované a čitelné ve 3 řádcích; na 1280 oba seznamy vedle sebe bez přepínače; Přehled drží více rezervy nad lištou.
**Verdikt C:** NEPROŠLA (C1 má závažnost 3).

## Pořadí podle plnění zadání
1. **A** – splňuje „Přehled = 1 obrazovka, odškrtnout 1 klepnutím, čísla nelžou“, bez nálezu 3. Opravit A1 (oříznuté úkoly) a A2 (široká).
2. **B** – plní stejné úkoly a nejlépe odlišuje čí věc je, ale nadpis „Dnes“ nad Vojtovými úkoly a 2,2 obrazovky Úkolů jsou přesně to, co zadání chce odstranit.
3. **C** – nejlepší široké Úkoly, ale Přehled vypadá jako dva seznamy v jedné kartě s různými čísly a odškrtnout jde až o klepnutí dál; porušuje cíl „čísla nelžou“.

Doporučení: A jako základ, z B převzít štítky V / oba, z C pravidlo „na široké oba seznamy vedle sebe“.
