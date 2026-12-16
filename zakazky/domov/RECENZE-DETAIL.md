# Recenze: Domov · detail (brána B3)

## 2026-12-16 · brána B3 · DETAIL.md a náčrty navrhy/detail/ (domov.html + 6 stavů), Smaragd 1.3
Recenzent bez znalosti SMER.md a ROZHODNUTI.md. Hodnoceno podle pravidla/RECENZE.md v1.1 a README Smaragdu 1.3.

**Automatické kontroly (prohlizec.js, změřeno 16. 12. v prohlížeči, každá velikost jako iframe přesné šířky a výšky, bez přechodů):**
- Světlý režim, `domov.html`, všech 8 obrazovek: 360 × 780, 390 × 844, 768 × 1024, 1280 × 800: **zelené**, 0 přetečení, 0 chyb kontrastu, 0 písma pod 12 px, 0 malých dotykových ploch, 0 prvků bez názvu, 0 emoji, 0 hlavních tlačítek.
- Tmavý režim (`data-rezim="tmavy"`): 390 a 1280 všech 8 obrazovek, 768 Přehled, Úkoly · Pro Vojtu, Soutěže: **zelené**.
- Stavy na 390 × 844 (chyba, načítání, prázdný, offline, nejhorší den, hodně dat × 7 obrazovek, světlý režim): **zelené**. Výška Přehledu 1 obrazovka ve všech, spodní hrana dlaždic 653 (běžný, nejhorší, hodně dat, offline), 565 (chyba), 499 (načítání), 311 (prázdný).
- Další šířky Přehled: 320 × 568 (1,15 obr., dlaždice na 557), 344 × 882, 600, 839, 840, 884: zelené, bez přetečení.
- Výška sekcí (obrazovky): největší Soutěže 1,53 (390), 1,79 (360), 2,62 (320). Nic nepřesahuje 2 obrazovky kromě Soutěží na 320 × 568 (mimo cíl zadání) a Úkolů na 840 × 900 (2,22, viz nález 8).
- **Písmo 130 %** (`?pismo=130`): 390 × 844 zelené; 360 × 780 Přehled: Obnovit 41 × 44 (D2).
- **Písmo 200 %** (`?pismo=200`): nálezy 2 a 3.
- Poznámka k měření: první dávka běžela omylem v systémovém tmavém režimu a falešný nález „Všechny 12 kontrast 1,01:1“ vznikl z CSS přechodu v zastaveném okně. Po vypnutí přechodů a vynucení `data-rezim="svetly"` zmizel. Všechna čísla výše jsou z druhého, čistého měření.
- Statická kontrola zdrojů: 0 `<style>`, 0 hex barev, 0 `alert(`; inline styl jen na rámečku projektu (D1) a šířkách pruhu grafu; `data-sablona` na všech 8 obrazovkách.

**Nehodnoceno (nejde změřit):** Duo se dvěma segmenty a skládačka v emulátoru (R12 částečně, viz nález 1), T1 a T2 (statický náčrt), skutečná safe area, fokus a reduced-motion (část P5: v `komponenty.css` je `prefers-reduced-motion` jen na 1 místě, v náčrtech jsem pohyb nehodnotila).

## Pravidla po jednom

| Pravidlo | Výsledek |
|---|---|
| P1 kontrast | zelené ve světlém i tmavém režimu |
| P2 dotyk | zelené na 360–1280 při 100 %; nálezy 3 a 4 |
| P3 písmo | 0 pod 12 px; při 200 % nález 2 |
| P4 názvy | zelené (0 bez názvu); checkboxy Pro Vojtu mají celé znění v `aria-label` |
| P5 | barva nenese informaci sama (prošlé mají slovo „Po termínu“); fokus a pohyb neověřeno |
| R1 | 8 obrazovek, každá jedna šablona (`data-sablona`), jeden úkol |
| R2, R10 | zelené na 320, 344, 360, 390, 600, 768, 839, 840, 884, 1280 |
| R3 | 0 plných zelených tlačítek (žádná hlavní akce v celé appce) |
| R4 | Přehled odpoví v 1. pohledu (dlaždice končí na 653 z 844) |
| R5 | max 3 úrovně, ustupování měřeno |
| R6 | navigace 4 cíle, stejná všude, aktivní `aria-current`, zpět vlevo nahoře; lišta na úrovni 2 svítí na Projektech |
| R7 | 2 sloupce na 768 s mezerou 376–392 (střed 384), 468 + 468 na 1280, panel 256 od 840; nález 8 |
| R8 | karty na Přehledu 3 + Všechny 12; nad 15 řádků 10 + „Dalších n“ |
| R9 | šablony sedí; Detail bez druhé hlavní akce |
| R11 | 653 < mez 679, ustupování měřeno |
| R12 | **nález 1** |
| R13 | zelené (max 1 `.tlacitko.hlavni`, 0 viditelných), panel od 840 |
| K1 | 0 hex, 0 emoji |
| K2 | Doma bez checkboxu vypadá jako čtení, Pro Vojtu jako úkol; dále nálezy 10 a 11 |
| K3 | nálezy 6, 7 |
| K4 | komponenty Smaragdu; vlastní jen rámeček projektu (D1, ohlášeno) |
| O1 | nálezy 5 a 9 |
| O2 | formát čísel a dat podle Smaragdu |
| O3 | nález 12 |
| O4 | česky |
| U | nálezy 1, 7, 10, 12, 13 |

## Nálezy

| # | Pravidlo | Kde | Co vidím | Důkaz | Záv. | Náprava |
|---|---|---|---|---|---|---|
| 1 | R12 | Přehled a Nákupy na střední šířce (600–839), tedy rozložená skládačka na výšku | Přes střed okna, kde je ohyb, vede text i ovládání. Hláška na Přehledu je přes celou šířku a její text přechází střed. Při 600 a 700 px stojí uprostřed 3 dlaždic třetí dlaždice (Soutěže „2 950 Kč“, Budovy) přímo na středu. Na Nákupech vede přes střed pole „Hledat“. DETAIL.md tvrdí „Přes ohyb nevede žádný text ani ovládání“. | Měření polohy: 768 × 1024 `a.hlaska` 24–744 s textem 72–402 (střed 384); 700 px Soutěže/Budovy 244–456 (střed 350); 600 px 211–389 (střed 300); Nákupy `input` 24–744 (768) | **3** (výchozí R12) | Na střední šířce dát hlášku a hledání do levého sloupce, nebo `a.hlaska` zkrátit na levou polovinu; dlaždice na 600–687 px po 2 × 3 s mezerou na středu (nebo vždy 6 v řadě po 3 + 3). Doplnit měření v emulátoru Dua a skládačky (Z2). Pozn.: na 768 dlaždice střed trefí jen náhodou. Ověřit jinak než měřením polohy nešlo, emulátor chybí. |
| 2 | P3, R2 | Soutěže, písmo 200 % | Při dvojnásobném písmu přetéká obrazovka vodorovně, řádek „Kdo hraje“ s `span.vpravo` („hráno 179 · výhry 3 · 2 950 Kč“) i 4 čísla. Na 130 % je vše v pořádku. | `?pismo=200`: 390 × 844 sirka 491, vina `span.vpravo`; 360 × 780 sirka 491, viny „úspěšnost“, „Všechny 5“, `span.vpravo` (2×). 360 × 780 Přehled, Úkoly, Nákupy, Majetek, Stav Minie bez přetečení | 2 | `.vpravo` v `.osoba` povolit zalomení pod text; `.cislice` na 200 % do 2 sloupců |
| 3 | P2 | Hlavička, tlačítko Obnovit | Ikonové tlačítko se při zvětšeném písmu smrskne pod 44 px (D2, správce DS, v DETAIL.md ohlášeno). | 360 × 780 při 130 %: 41 × 44; při 200 %: 390 → 31 × 44, 360 → 29 × 44 | 2 (opraveno návrhem D2: `.hlavicka > .tlacitko { flex: none }`) | Schválit D2 |
| 4 | P2 | Přehled, karta Pro Vojtu; Úkoly, přepínač | Mezi sousedními plochami je 0 px, ne 8. Tlačítko „Všechny 12“ (44 px) v záhlaví karty se dotýká prvního úkolu (checkboxu); špatný zásah jeden úkol odškrtne a zapíše. Segmenty přepínače Doma · Pro Vojtu mají 2 px. Řádky v seznamu a položky lišty se dotýkají také (0 px), ale to je vzor Smaragdu. | měření rozestupů ploch 390 × 844: „Všechny 12“ ↔ „Simulátory pro Továrnu“ 0 px; `.prepinac` 2 px | 2 | Mezera `--m-2` pod záhlavím karty, kde je akce; nebo důvod do ROZHODNUTI.md, že řádky tvoří výjimku |
| 5 | O1 | Přehled, hláška; Stav Minie | Hláška je surový text z dat: „Záloha na GitHub: domov: chybí klíč pro GitHub.“ Nejdřív výsledek ani „co jsem udělala, co máš udělat ty“ v něm není, „klíč“ a „GitHub“ jsou technika. Rozšířené znění „Minie zkusí znovu v noci…“ v hlášce zkrátí `.na-radek`. | `a.hlaska` text na 390; nejhorsi-den: celé znění je jen ve druhé větě | 2 | Přeložit pro rodinu: „Záloha se nepovedla. Minie to zkusí v noci.“ a technické znění nechat sbalené ve Stavu Minie |
| 6 | K3 | Soutěže, prázdný stav (`prazdny.html#souteze`) | Čísla si odporují: karta Výhry říká „Zatím nic“, dlaždice čísel „0 získáno, Kč“, ale řádek Kdo hraje má „Vojta … výhry 3 · 2 950 Kč“. Je to chyba náčrtu stavu, ale ukazuje, že stejné číslo je ve dvou kartách. | `prazdny.html#souteze` innerText | 2 | Ve stavu prázdný vynulovat i `osoby`; v návrhu jedna hodnota „získáno“ jen na jednom místě |
| 7 | U1, K3 | Stav Minie (a Projekty › Minie) | První odpověď na hlavní úkol „běží Minie?“ je klidná „Rutiny běží · kontrola 21:28“ (`.hlaska.ok`), pod ní je ale upozornění, že záloha nefunguje („do té doby se nic nezálohuje“). Řádek v Projektech říká „Stav Minie · 1 upozornění“. Odpověď a upozornění si odporují. | `domov.html#minie`, `nejhorsi-den.html#prehled` | 2 | Odpověď sjednotit: při jakémkoli upozornění `.hlaska.pozor` „1 upozornění · rutiny běží“ |
| 8 | R7 | Úkoly, Přehled, Soutěže na 840–871 px (např. `840 × 900`) | DETAIL.md uvádí na široké (≥ 840) 2 sloupce. Na 840 má obsah 520 px a karta aspoň 264 + mezera 24 se nevejde, takže se `.mrizka` složí na 1 sloupec: Úkoly mají 2,22 obrazovky a Pro Vojtu začíná až na y 976. Od 872 jsou 2 sloupce (884: 1,01). Pravidlo Smaragdu „2–3 sloupce“ to připouští, náčrt ale hlásí jinak. | 840 × 900: `.mrizka` 520 px, `grid-template-columns: 520px`, děti 288–808 y78 a y976; 884 × 1104: 2 × 270 | 1 | Do DETAIL.md zapsat práh 872 (obsah ≥ 552), nebo na široké snížit minimální šířku karty na 248 |
| 9 | O1 | Úkoly › Pro Vojtu | Řádky ukazují 2 řádky z dat: „…v účtu správce sudo cat /Users/hub/minie…“, „cz.minie.podklady“, „VYPNI cz.minie.souhrn“. Je to list Vojtových úkolů, ale appka je společná a vzorový případ 11. 12. stejnou věc označil za nález. | screenshot a text `domov.html#ukoly-vojta` (390) | 1 | Zkracovat na název před dvojtečkou (otázka 1b), plné znění v listu zespodu |
| 10 | U6, U10 | Úkoly › Pro Vojtu | Úkoly mají až 288 znaků a jsou to návody. Na Úkolech se ukáží 2 řádky a plné znění je jen v `aria-label`/`title`, na dotyku se k němu nedostane nikdo. Splňuje to literu Smaragdu (aria-label), ale člověk, který chce zjistit, co má udělat, to z řádku nepozná. Hraniční, designérka to sama uvádí jako otázku 1. | screenshot 390: „…2) v účtu správce…“ uříznuto; `input` aria-label 288 znaků | 2 | Varianta 1b (celé znění v listu zespodu po klepnutí na text) nebo 1a |
| 11 | U1 | Toast po odškrtnutí | „Odškrtnuto · klepnutím vrátíš“ neříká, na co klepnout, a nemá tlačítko Vrátit. Vrácení je druhé klepnutí na zaškrtnutý řádek, i když toast zmizel. Oznamuje to jen `role=status`. | toast HTML: `<span>Odškrtnuto · klepnutím vrátíš</span>`, bez `button`; druhé klepnutí → „Vráceno mezi úkoly“ | 1 | Přijmout D4 (`.toast > button` „Vrátit“) |
| 12 | O3, U9 | Majetek, Stav Minie, Projekty | V `chyba.html` jsou Majetek a Stav Minie vykreslené normálně a v DETAIL.md chybí-li `majetek`, ukáže se „prázdný stav“ („Zatím nic nesepsaného“). Výpadek dat se tak vydává za prázdno. Stav Minie bez `ulohy` má být „bez sbalených skupin“ (holá obrazovka bez vysvětlení). | `chyba.html#majetek` ob 1,46 s daty; DETAIL.md oddíl 10 řádky `majetek`, `upozorneni[]` | 2 | Přidat Majetku a Stavu Minie stav `.prazdne` s ikonou `chyba`, „Zkusit znovu“, čas posledního načtení |
| 13 | K3, U6 | Přehled › Dnes; Úkoly nadpisy | V kartě „Dnes“ má řádek před čárkou štítek „Dnes 1“ (slovo se opakuje s nadpisem karty). Skupina úkolů „U MACU – ZÁKLAD DOMÁCNOSTI (V TOMHLE POŘADÍ) (5)“ má dvě závorky, velká písmena a trvá 2 řádky. Zpět je jen šipka bez viditelného textu (název „Zpět na Přehled“ je v `aria-label`). | `domov.html` texty; `a.tlacitko.ikonove[data-zpet]` | 1 | „1 dnes“ místo „Dnes 1“; nadpisy skupin zkrátit na název souboru bez poznámek |

**Kognitivní průchod:**
- *Co dnes čeká a co hoří (Přehled):* vím, co dělat (číst), vidím hlášku, Dnes a Pro Vojtu hned nahoře, poznám, že je to ono (souhrn „st 16. 12. · 4–8 °C“ a řádky „Dnes 1“, „Po termínu 2“). Zaráží jen hláška s technikou (nález 5).
- *Odškrtnout:* Přehled → checkbox → toast, 1 klepnutí. Zarazí mě vzdálenost „Všechny 12“ od prvního úkolu (nález 4).
- *Soutěže:* Přehled → dlaždice Soutěže → odpověď a výhry v 1. obrazovce, 1 klepnutí. Čísla jsou jedno „získáno, Kč“ na dlaždici (2 950 Kč); ve stavu prázdný se rozcházejí (nález 6).
- *Otevřít projekt:* dlaždice → projekt v rámečku, zpět šipkou na Přehled nebo Projekty (ověřeno kliknutím), lišta svítí na Projektech.
- *Koupit:* Nákupy → seznam s hledáním; po prvním pohledu je vidět, že seznam je „jen ke čtení“.
- *Ověřit Minie:* Přehled → hláška → Stav Minie (nález 7: zelená odpověď proti upozornění).
- Prošla jsem Přehled → Všechny 12 → Úkoly · Pro Vojtu, Po termínu → Úkoly · Doma (hash `#ukoly-proslo`), Zpět ze Soutěží a Stavu Minie vede na Přehled, z Knih na Projekty. Odkazy s názvem X otevřou obrazovku X, lišta v tom nikde nechybuje.

**Dobře (nerozbít):**
1. Přehled na 1 obrazovku ve všech stavech (653, nejhorší den 653, hodně dat 653, ustupování při 130 % funguje) a jedno číslo na dlaždicích; Doma jako čtení (bez checkboxu) × Pro Vojtu jako úkol (K2).
2. Mezera mřížky na 768 přesně na středu okna (376–392) a 2 sloupce v 468 px na 1280; všechny stavy mají kartu nebo šablonu Stav, ne prázdné okno.
3. Čistota: 0 `<style>`, 0 hex, 0 emoji, 0 `alert()`, názvy u všech ovladačů, hierarchie bez třetí úrovně.

**Verdikt:** **NEPROŠLA.** Všechna [A] jsou zelená při 100 % písma, ale nález 1 (R12, závažnost 3: text a ovládání přes střed okna na střední šířce 600–839) blokuje podle pravidla „žádná 3–4“. Dvojky (2, 3, 4, 5, 6, 7, 10, 12) mají mít opravu nebo zapsaný důvod; nález 3 má opravu D2 čekající na správce DS. Po opravě nálezu 1 a doplnění emulátoru Dua a skládačky (Z2) lze brány B3 zopakovat.
