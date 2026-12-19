# Mirasky · redesign listů a výběru souhvězdí

Designérka, 19. 12. Zadání od Vojty: „redesign bottom sheetů a mechanik výběru konstalací karet apod. Je to na mě mega nepřehledné a nechápu co se po mě kde chce.“

- **Audit:** hra na `designerka.localhost:8765/projekty/tovarna/mirasky-hra/` (vlastní origin, čerstvý stav, 390 × 844, tmavě). Snímky jsou v `snimky/audit-listy/`.
- **Náčrty:** `navrhy/redesign/*.html` (rozcestník, karta „Redesign listů“), snímky v `snimky/redesign/`.
- **Měřítko:** Smaragd 2.2 (README, šablony Hra, Detail, Seznam, Formulář, Sklo S1–S10).

## 1. Audit

| Plocha | Co po hráči chce | Akce (hlavní / vedlejší) | Vrstvy | Jak se zavírá | Kde se hráč ztratí | Snímek |
|---|---|---|---|---|---|---|
| **Výsledek** sbalený | nic, ukazuje „Hotovo: X“ | 1 / 0 | 1 | nezavírá se, jen sbalí | Nadpis je `summary` s šipkou „›“, takže nevypadá jako list, ale jako rozbalovací řádek. | 01 |
| **Výsledek** rozbalený | otevřít kartu, nebo jít spát | 1 / 4 (Sdílet, řádek Karta, Dobrou noc, Hudba) | 1 | sbalení tahem nebo klepnutím na nadpis | Řádek „Karta souhvězdí“ i tlačítko „Otevřít kartu“ dělají totéž. 3 dlaždice čísel a „Dnes nad tebou“ s pruhem jsou tři metriky najednou. Sdílet je ohraničené tlačítko nad hlavním. | 02 |
| **Karta** odemčená | číst | 0 / 1 (Ukázat na obloze) | 2 (celá obrazovka nad výsledkem) | Zpět | Žádná hlavní akce, takže hráč neví, co dál. Návrat vede na výsledek, ne na výběr. Délka 2,6 obrazovky. | 03 |
| **Tvá obloha** (mapa = domov a výběr) | vybrat další souhvězdí | 0 / 5 (Atlas, Dalekohled, 2 návrhy, „Další: Beran · změnit“) + klepnutí na mapu | 1 | sbalí se | **Hlavní tlačítko chybí.** Předvybraný „Další: Beran“ nejde spustit. Klepnutí na návrh hru rovnou spustí, bez potvrzení. Vysvětlující věta je až dole a mluví o barvách. Mezi atlasem, dalekohledem a návrhy není vidět rozdíl. | 04 |
| **Menu** | kam dál | 0 / 5 řádků + Pokračovat | 2 (nad výsledkem) | Pokračovat, vedle, Zpět | 5 voleb, šablona Hra jich dovoluje 4. „Tvá obloha“ v menu je totéž co mapa. | 05 |
| **Atlas** skupiny | otevřít skupinu, nebo vybrat souhvězdí | 0 / 8 skupin + neaktivní „Otevřít za 50 světla“ u každé zavřené | 1 (list na celou výšku) | šipka Zpět | Neaktivní tlačítka s podmínkou opakovanou u každé skupiny. Skupina se rozbalí uvnitř listu, tedy 2 úrovně v jednom listu. | 06, 07 |
| **Karta** zamčená z atlasu | spojit | 1 (Spojit Beran) / 1 | 2 (celá obrazovka nad atlasem) | Zpět | **Stejné klepnutí na souhvězdí znamená jinde něco jiného:** v návrzích na mapě spustí tah, v atlasu otevře kartu, na mapě vybere. | 08 |
| **Za světlo** (dalekohled, skupiny) | vyměnit světlo | 3 stejně silná tlačítka, 2 neaktivní / Zavřít | 2 (modál nad mapou) | Zavřít, vedle, Zpět | Popisy v úzkém sloupci, při 200 % po jednom slově (UT kolo 4, Jaroslav). Otevírání skupin je tu i v atlasu. | 09 |
| **Nastavení** | přepnout volbu | – | 1 (celá obrazovka) | Zpět | v pořádku (šablona Formulář) | 10 |
| **Jak hrát** | přečíst | 0 / 1 | 2 | Zpět ke hvězdám | Text „jak přesně jsi tah vedl“ má rod (pravidlo bez rodu). „Klepni na meteor, než zhasne“ je časový limit. | 11 |
| **Minimapa** (HUD při tahu) | nic, orientace | 0 | 0 | – | Klepnutí na ni otevře mapu uprostřed tahu, což je další cesta do výběru. | onboarding 8 |
| **Hledání** (v atlasu od 3. návštěvy) | najít | – | 1 | – | Je schované uvnitř atlasu, který je schovaný v rozbalovacím nadpisu mapy. | onboarding 10 |
| **Souhlas s reklamou** | rozhodnout | 1 / 1 | 2 (modál nad výsledkem) | volbou | Přijde hned po prvním souhvězdí 2. návštěvy přes oslavu (UT kolo 4, Mia i Jaroslav). | – |
| **Upozornění** (žádost) | rozhodnout | 1 / 1 | 2 | volbou | Na webu se neukáže, v testech ji nikdo nepotkal. | onboarding 7 |
| **Kvíz** | odpovědět | 3 volby / Rovnou hrát | 1 (celá obrazovka) | Rovnou hrát | v pořádku | kviz 1 |

**Co se opakuje** (UZIVATELE kola 1–4: světlo, návrat, hledání, „Koupit“, list nejde skrýt, souhlas přes oslavu, Dobrou noc nejasné):

1. **Výběr souhvězdí má 5 vchodů** (návrhy na mapě, klepnutí na mapu, „Další · změnit“, atlas, karta) **a 3 různé významy klepnutí.** To je hlavní důvod „nechápu, co se po mně kde chce“.
2. **Na domově chybí hlavní tlačítko.** Hráč po „Dobrou noc“ v 1. návštěvě skončí na mapě s 5 rovnocennými řádky. Mia: „Nebylo mi jasné, jestli mám pokračovat.“
3. **Listy se vrší.** Menu nad výsledkem, karta nad atlasem, Za světlo nad mapou a souhlas nad výsledkem dávají až 2 vrstvy a tři různé způsoby zavření (Pokračovat, Zavřít, Zpět ke hvězdám, šipka).
4. **Nadpis neříká, co se chce.** „Tvá obloha · 1 z 88“, „Atlas · 1 z 88“, „Za světlo“ a „Menu“ jsou názvy míst, ne úkoly.
5. **Stavy souhvězdí** mají v každé ploše jinou podobu: „0 z 2“, „✓“, „teď nad obzorem“, „zavřené“, „Odemčená“ a oranžová/bílá/limetková čára na mapě. Legenda nikde.
6. **Detenty nejsou jednotné.** Výsledek se sbalí, mapa se sbalí, modály ne a atlas má plnou výšku. Úplně skrýt list nejde (Mia).

### Kritika `/impeccable` proti Smaragdu

⚠️ DEGRADED: single-context (delegovaná relace bez sub-agentů, launcher `impeccable context` neběží: permission denied). Assessment A je inline.

**Assessment B:** `impeccable detect --json hra/index.html` našel 2 nálezy. Oba jsou falešné:
- low-contrast 1,0 : 1, protože detektor nenačetl `/design-system/tokeny.css` a vzal černou na pozadí;
- `<img>` bez src, který doplňuje JS.

Overlay jsem nevkládala, prohlížeč jen v iframe.

| # | Heuristika | Skóre | Hlavní problém |
|---|---|---|---|
| 1 | Viditelnost stavu | 2 | Stav souhvězdí se ukazuje 6 různými způsoby (F5). Po Dobrou noc není jasné, jestli návštěva skončila (F2). |
| 2 | Shoda se světem | 3 | „Kousek“, „skupina“ a „dalekohled“ dávají smysl. „Atlas po skupinách“ a „Za světlo“ jsou místa, ne úkoly (F4). |
| 3 | Kontrola a svoboda | 2 | List nejde skrýt. Až 2 vrstvy, 4 různé zavírače (F3, F6). |
| 4 | Konzistence | 1 | Klepnutí na souhvězdí má 3 významy (F1). Stejná akce je na 2 místech (Karta řádek a tlačítko, otevření skupiny v atlasu i v Za světlo) (F7). |
| 5 | Prevence chyb | 3 | Prohrát nejde. Návrh na mapě ale spustí tah bez potvrzení (F1). |
| 6 | Rozpoznání místo vybavování | 2 | Výběr je schovaný v rozbalovacím nadpisu, hledání ve 3. úrovni (F8). |
| 7 | Flexibilita | 3 | Mapa, atlas a hledání jsou cesty pro pokročilé, ale bez jasné hlavní cesty pro začátečníka. |
| 8 | Minimalismus | 2 | Rozbalený výsledek: 5 akcí, 3 metriky a pruh (F9). Menu má 5 voleb místo 4. |
| 9 | Zotavení z chyb | 3 | „Nakreslit znovu a odemknout“ funguje (varianta B). |
| 10 | Nápověda | 3 | Jak hrát je dobrá, má ale rod a časový limit (F10). |
| | **Celkem** | **24/40** | **Přijatelné:** základ je dobrý, ale výběr a listy potřebují přestavět. |

**Verdikt:** scéna, kreslení a karta jsou autorské (obloha, zvýraznění dokresleného, portrét souhvězdí). Listy kolem jsou obecné: seznam řádků bez jednoho rozhodnutí, který by mohl patřit jakékoli appce. Největší příležitost je **udělat z výběru jednu hernu volbu „Co spojíš teď?“** s obrysy souhvězdí, ne seznam odkazů.

| ID | P | H | Kde | Co | Oprava |
|---|---|---|---|---|---|
| F1 | P1 | 4 | návrhy na mapě, atlas, mapa | Klepnutí na souhvězdí má 3 různé významy | Klepnutí vždy jen **vybere** (stav vybráno). Spouští jediné hlavní tlačítko „Spojit X“. |
| F2 | P1 | 1 | Tvá obloha po Dobrou noc | Bez hlavního tlačítka | List „Co spojíš teď?“ s jedním hlavním tlačítkem. |
| F3 | P1 | 3 | menu, Za světlo, karta, souhlas | Až 2 vrstvy, různé zavírače | Nejvýš 1 list, ostatní celé obrazovky. Zavírání jednotné (oddíl 3.2). |
| F4 | P2 | 2 | nadpisy listů | Nadpis = místo | Nadpis = úkol jednou větou. |
| F5 | P1 | 1 | mapa, atlas, karta, výsledek | 6 podob stavu | 5 stavů, jeden štítek a jedna legenda (oddíl 3.3). |
| F6 | P2 | 3 | všechny listy | List nejde skrýt, detenty se liší | 3 pevné detenty (oddíl 3.2). |
| F7 | P2 | 4 | výsledek, atlas, Za světlo | Duplicitní akce | Jedna akce na jednom místě. |
| F8 | P2 | 6 | atlas, hledání | Výběr a hledání schované v `details` | Souhvězdí jako celá obrazovka s hledáním nahoře. |
| F9 | P2 | 8 | výsledek rozbalený | 5 akcí, 3 metriky | Sbalený výsledek: nadpis, hvězdičky, 1 tlačítko. Zbytek v rozbalení. |
| F10 | P2 | 10 | Jak hrát | rod („vedl“), časový limit u meteoru | „Hvězdičky ukazují přesnost tahu.“ Meteor bez limitu (zůstává do klepnutí). |
| F11 | P3 | 4 | výsledek po přepnutí jazyka | nadpis a věty zůstaly v původním jazyce | Překreslit list po změně jazyka. |
| F12 | P2 | 8 | menu | 5 voleb (šablona Hra: nejvýš 4) | Tvá obloha z menu pryč (je to domov), zpětná vazba do Nastavení. |

**Persony.**
- **Jaroslav (70, 200 %):** v Za světlo přečte popis po slovech a tlačítko trefí uříznuté. Na mapě po Dobrou noc neví, kam klepnout, protože hlavní tlačítko chybí.
- **Mia (26, rychlá):** chce si prohlédnout oblohu, ale list nejde skrýt. Klepne na návrh a hra hned startuje, i když chtěla jen vidět, kde souhvězdí je.
- **Vojta (zadavatel):** 5 vchodů do výběru a 3 významy klepnutí. „Nechápu, co se po mně kde chce.“

## 2. Rešerše vzorů (stručně, z vlastní znalosti, bez nového hledání)

- **Sky Guide a Star Walk:** obloha je vždy celá obrazovka. Informace o objektu je list s 2–3 výškami: sbalený ukazuje jméno a jednu akci, střední shrnutí, plný detail. Výběr objektu je klepnutí na obloze nebo hledání. Seznam „Dnes v noci“ je samostatná obrazovka, ne vrstva nad listem.
- **Casual puzzle hry** (Two Dots, Royal Match, Monument Valley): mezi úrovněmi je jedna obrazovka a jedno velké tlačítko „Hrát“. Volby (posilovače, obchod) jsou vedlejší a mají menší váhu. Výsledek úrovně: hvězdičky, odměna, „Pokračovat“.
- **Idle hry** (Cookie Clicker mobile, Egg Inc., Cats & Soup): obchod a vylepšení jsou celé obrazovky nebo pevné záložky, ne listy nad listy. Neaktivní položka ukazuje jen „Chybí 20“, ne celou podmínku.
- **iOS HIG a Material 3** (bottom sheets): detenty jsou střední a velký, dají se skrýt tahem. Modální list je vždy jen jeden, další úroveň se otevře uvnitř listu (navigace v listu) nebo jako celá obrazovka. Primární akce je na spodku, lepí se.

**Pravidla, která z toho beru:**
1. **Jeden list najednou.** Nový list nahradí starý, nikdy se nevrší.
2. **Jedno hlavní rozhodnutí na obrazovce** a jedno plné tlačítko.
3. **Pevné detenty:** sbalený, střední, plný a skrytý (s úchytem).
4. **Celá obrazovka místo listu**, když obsah roluje víc než 1,5 obrazovky, má hledání nebo filtr, nebo je to detail ke čtení (karta, souhvězdí, nastavení, kvíz).

## 3. Návrh

### 3.1 Informační architektura

**Hlavní smyčka** (vždy jedno hlavní tlačítko):

```
Obloha + list „Co spojíš teď?“ ──[Spojit X]──> Kreslení (bez listu)
      ^                                              │
      │                                              v
 [Spojit další]  <── Karta (celá obrazovka) <──[Otevřít kartu]── Výsledek (list)
      │                                              │ [Další kousek] → Kreslení
      └──────── [Dobrou noc] ── Obloha počká ────────┘ (zásobník prázdný)
```

| Místo | Druh | Hlavní tlačítko | Kam vede |
|---|---|---|---|
| **Co spojíš teď?** (domov) | list nad oblohou, střední | Spojit: {souhvezdi} | Kreslení |
| **Kreslení** | scéna, HUD (název, světlo, menu) | – | Výsledek |
| **Výsledek** | list, sbalený | Další kousek · Otevřít kartu · Nakreslit znovu a odemknout · Dobrou noc (vždy jen jedno, podle stavu) | Kreslení / Karta / Obloha počká |
| **Karta** | celá obrazovka (Detail) | Spojit další (nebo Spojit: {souhvezdi}, když je zamčená a nehotová) | Co spojíš teď? / Kreslení |
| **Obloha počká** | list, střední | Dobrou noc | konec návštěvy |

**Vedlejší** (nikdy v cestě smyčce):

| Místo | Druh | Vchod |
|---|---|---|
| Souhvězdí (dřív Atlas + hledání) | celá obrazovka (Seznam) | „Všechna souhvězdí“ v listu výběru, menu |
| Za světlo (dalekohled, skupiny) | celá obrazovka (Formulář) | menu a řádek u zavřené skupiny v Souhvězdích. HUD světla je jen údaj (K10). |
| Menu | list, střední | ikona menu: Souhvězdí, Za světlo, Jak hrát, Nastavení (4) |
| Nastavení, Profil, Jazyk | celá obrazovka | menu |
| Kvíz | celá obrazovka | sám při návratu (KVIZ.md) |
| Souhlas, upozornění | list, střední, modální | jen v určených chvílích (ONBOARDING oddíl 2) |

**Co mizí:**
- rozbalovací nadpis mapy (`details`);
- „Další: Beran · změnit“;
- spouštění tahu klepnutím na návrh;
- otevírání skupin v atlasu i v Za světlo (zůstává jen Za světlo, atlas ukáže „Otevřít ve Za světlo“);
- duplicitní řádek Karta ve výsledku;
- „Tvá obloha“ v menu;
- zpětná vazba v menu (přesouvá se do Nastavení).

**Minimapa** během tahu jen ukazuje polohu a není klikatelná (K11). Celá mapa je až mezi tahy.

### 3.2 Jednotný systém listů

1. **Nejvýš 1 vrstva.** Otevření jiné plochy list nahradí. Celá obrazovka se otevře přes scénu, list se při tom zavře. Zpět z celé obrazovky vrátí list, ze kterého hráč přišel.
2. **Pevné detenty:**

   | Detent | Výška | Co je vidět | Kde |
   |---|---|---|---|
   | skrytý | kapsle s úchytem a názvem, dotykový cíl celá kapsle ≥ 48 px (K4) | obloha | každý nemodální list |
   | sbalený | nadpis, 1 řádek stavu, hlavní tlačítko | obloha a hlavní akce | výsledek (výchozí) |
   | střední | obsah do 60 % výšky | rozhodnutí | výběr, menu, Obloha počká, souhlas |
   | plný | do `100dvh − 88px`, roluje | podrobnosti | výsledek rozbalený |

   Při písmu ≥ 150 % se střední detent rovná plnému a hlavní tlačítko se lepí dole (`.akce-dole`, Smaragd už má `.list .akce-dole`).
3. **Zavírání** je u každého listu stejné:
   - tah za úchyt nebo hlavičku dolů o jeden detent;
   - klepnutí vedle zavře **jen modální** list (menu, souhlas). Na domově je klepnutí na oblohu vyhrazené výběru souhvězdí a list nesbaluje (K2), takže klepnutí má všude jeden význam;
   - systémové Zpět zavře modální list a rozbalený výsledek sbalí. Na domovském listu odejde z appky (Android), list neskrývá (K12).

   Křížek (`zavrit`) mají jen modální listy, vpravo v hlavičce. Slovní zavírače („Pokračovat“, „Zavřít“, „Zpět ke hvězdám“) mizí.
4. **Nejvýš 1 hlavní tlačítko** (`.tlacitko.hlavni`). Vedlejší akce jsou řádky (`.radek`) nebo jemná tlačítka, nikdy druhé plné.
5. **Nadpis říká, co se po hráči chce, jednou větou bez rodu a pádu.**

   | List | Nadpis | Podnadpis (1 řádek) |
   |---|---|---|
   | výběr | Co spojíš teď? | Vyber souhvězdí. Kousky na něj čekají v zásobníku. (Počet kousků je v HUD, K3.) |
   | výsledek, kousek | Kousek je spojený | hvězdičky · +46 světla |
   | výsledek, celé | Hotovo: {souhvezdi} | hvězdičky · +74 světla · štítek karty |
   | výsledek pod 0,40 | Hotovo: {souhvezdi} | Kartu odemkne tah aspoň na jednu hvězdičku. |
   | konec zásobníku | Obloha počká | Další kousek dnes v 21:45. |
   | menu | Kam dál? | – |
   | souhlas | (texty UMP) | – |

### 3.3 Výběr souhvězdí a stavy

**Jedno místo výběru:** list „Co spojíš teď?“.
- **3 doporučené volby** (DETAIL 11.3) jako `role="radio"` dlaždice v `role="radiogroup"` se šipkami (v RTL obráceně, K12), s obrysem 56 px, jménem, jedním řádkem a štítkem stavu. **Předvybrané je rozkreslené souhvězdí**, když nějaké je, jinak první doporučené (K6).
- Pod nimi je řádek **Všechna souhvězdí** na celou obrazovku Souhvězdí.
- Klepnutí na souhvězdí na mapě **jen vybere** (dlaždice se nahradí tímto souhvězdím a na mapě se zvýrazní).
- **Spouští jen hlavní tlačítko „Spojit: {souhvezdi}“.** Dvojtečka drží jméno v 1. pádě, protože „Spojit Persea“ by byl 4. pád (K1). Totéž ve všech 20 jazycích.
- Při písmu ≥ 150 % je mapa nad listem jen pruh a výběr klepnutím na mapu se vědomě nahrazuje dlaždicemi a Souhvězdími. HUD se zkrátí na ikonu a číslo (K5).
- V Souhvězdích vede klepnutí na řádek na Kartu. Karta má hlavní „Spojit: {souhvezdi}“ (zamčená, nehotová), „Nakreslit znovu a odemknout“ (hotová pod 0,40), nebo „Spojit další souhvězdí“ (odemčená).

**5 stavů, jeden štítek všude** (výběr, Souhvězdí, karta, výsledek):

| Stav | Štítek | Obrys | Na mapě |
|---|---|---|---|
| zavřená skupina | bez štítku, řádek 62 % neprůhledný, věta „Otevře se za 50 světla“ jen v nadpisu skupiny | žádný | nezobrazuje se |
| nové (výchozí) | bez štítku, štítky jen pro odchylky (K7) | čárkovaný | oranžově (tier dnes) |
| rozkreslené | `.stitek.aktivni` „1 ze 2“ | z části limetkový | oranžově a limetkový kus |
| hotové, karta zamčená | neutrální `.stitek` „Nakreslit znovu“ (ne `.pozor`, protože prohrát nejde, K8) | bíle | bíle |
| hotové, karta odemčená | `.stitek.ok` „Karta“ | bíle s limetkovou | bíle, čerstvé se zvýrazní (ONBOARDING 5) |

Legenda se ukáže jednou, v Souhvězdích nad prvním oddílem, a je v Jak hrát.

### 3.4 Náčrty (390 px, tmavě)

| Snímek | Co ukazuje |
|---|---|
| `390-tmave-1-vyber.png` | „Co spojíš teď?“: předvybraný rozkreslený Beran, nová souhvězdí bez štítku, Všechna souhvězdí, jedno hlavní „Spojit: Beran“. |
| `390-tmave-1-vyber-ar.png` | Totéž v RTL arabsky: obrysy vpravo, štítky vlevo. HUD náčrtu zůstal česky, je to jen náčrt. |
| `390-tmave-1-vyber-pismo200.png` | 200 %: list roluje, hlavní tlačítko se lepí dole. **Snímek je z verze před kritikou:** předvybraný Perseus, „Spojit Perseus“ a HUD přes mapu. Opravy K1, K5 a K6 jsou v textu.
| `390-tmave-2-vysledek.png` | Sbalený výsledek: Hotovo, štítek karty, hvězdičky, jedno tlačítko. Dokreslené souhvězdí je vidět nad listem. |
| `390-tmave-3-atlas.png` | Souhvězdí jako celá obrazovka: hledání, filtr (3 volby), stavy jedním štítkem, zavřená skupina tlumeně. |
| `390-tmave-4-karta.png` | Karta s odpovědí a hlavní akcí „Spojit další souhvězdí“ na první obrazovce. |

**Měření:**
- `kontrola.py redesign` je bez nálezů.
- Při 200 % je list 925 px proti 756 px výšky a roluje. Hlavní tlačítko je vidět vždy (773–820 px), dotykový cíl 47 px.

### 3.5 Smaragd

- Použité prvky: `.list`, `.list-pozadi`, `.tlacitko.hlavni/jemne`, `.radek`, `.stitek`(`ok`, `aktivni`, `pozor`), `.prepinac`, `.pole`, `.hlavicka-pod`, `.akce-dole`, šablony Detail, Seznam, Formulář a Hra.
- **Dlaždice volby** (`.volba`) je `button role="radio"` s plátnem. Jde o obsah hry jako dlaždice kvízu, ne o novou komponentu.
- **Návrhy pro relaci Design systém** (nic neměním):
  - **D-a · detenty listu:** `.list[data-detent="skryty|sbaleny|stredni|plny"]` s výškami z 3.2 a chováním tahu. Dnes to má jen hra (`.sbaleny`). Jiné appky (Domov) by mohly totéž.
  - **D-b · jeden zavírač:** křížek `zavrit` v hlavičce modálního listu místo slovních tlačítek.
  - **D-c · šablona Hra:** menu „nejvýš 4 volby“ už platí. Doplnit „mezi úrovněmi jedno hlavní tlačítko“ a „klepnutí na položku jen vybírá“.

### 3.6 Texty

Nové a změněné klíče jsou bez rodu a pádu:
- `vyber_titulek` „Co spojíš teď?“
- `vyber_veta` „Vyber souhvězdí. Kousky na něj čekají v zásobníku.“
- `hud_kousky` „{n} kousky připravené“ (plurál přes `Intl.PluralRules`)
- `spojit_x` „Spojit: {souhvezdi}“
- `vsechna_souhvezdi` „Všechna souhvězdí“
- `kousek_spojeny` „Kousek je spojený“
- `spojit_dalsi` „Spojit další souhvězdí“
- `menu_titulek` „Kam dál?“
- `stav_znovu` „Nakreslit znovu“
- `stav_karta` „Karta“
- `souhvezdi_titulek` „Souhvězdí · {n} z 88“
- `jak_1b` „Hvězdičky ukazují přesnost tahu.“ (místo „jak přesně jsi tah vedl“)

Je to 12 klíčů v 20 jazycích (místo `stav_nove` je `hud_kousky`), dodá vývojář.

### 3.7 Pořadí změn pro vývojáře a odhad

| # | Změna | Soubory | Dní |
|---|---|---|---|
| 1 | Klepnutí na souhvězdí jen vybírá (mapa, návrhy). Spouští jen „Spojit: X“. Minimapa a HUD světla jsou během tahu neklikatelné. | hra.js, mapa.js | 0,5 |
| 2 | List „Co spojíš teď?“ místo `details` mapy: 3 volby s obrysem (`portret` 56 px), Všechna souhvězdí, Spojit X lepivě. Pryč „Další · změnit“. | index.html, hra.js, hra.css | 1,5 |
| 3 | Systém listů: jedna vrstva (zásobník listů nahradit jedním aktivním), detenty skrytý, sbalený, střední a plný, zavírání tahem, vedle a Zpět, křížek u modálních, pryč slovní zavírače | hra.js, hra.css | 1,5 |
| 4 | Výsledek: sbalený s 1 tlačítkem podle stavu, rozbalený bez duplicitního řádku Karta, Sdílet a Hudba jako jemné řádky | index.html, hra.js | 0,5 |
| 5 | Karta: hlavní akce na 1. obrazovce podle stavu, Zpět vede na výběr | hra.js | 0,25 |
| 6 | Souhvězdí jako celá obrazovka (Seznam): hledání nahoře vždy, filtr Vše, Rozkreslená a Hotová, stavy jedním štítkem, zavřené skupiny tlumeně, otevírání skupin jen v Za světlo | index.html, atlas.js, hra.js | 1,25 |
| 7 | Za světlo jako celá obrazovka (Formulář) z menu: řádky pod sebou, tlačítko na celou šířku, u neaktivní jen „Chybí N světla“ | index.html, hra.js, hra.css | 0,5 |
| 8 | Menu na 4 volby, zpětná vazba do Nastavení. Jak hrát bez rodu a meteor bez limitu. | index.html, texty | 0,25 |
| 9 | Texty: 12 klíčů × 20 jazyků, překreslení listu po změně jazyka (F11) | texty/*.json, hra.js | 0,5 |
| 10 | Testy: jednotkové (výběr nespouští, jedna vrstva), prohlížeč 390 a 720, cs, ar a ja, 200 %, Android emulátor | testy | 1 |
| | **Celkem** | | **8** |

**Na DS se nečeká:** detenty a křížek zůstávají zatím v CSS hry. Návrhy D-a až D-c jdou samostatně do relace Design systém (pravidlo 12). Body 1–5 a UT kolo 5 na ně nečekají (K13).

**Pořadí:** 1 a 2 (největší zmatek: výběr), pak 3 (listy), 4 a 5 (smyčka), 6 a 7 (vedlejší), 8–10. Po bodech 1–5 je hratelná ukázka pro UT kolo 5.

**Zachovává se:** kvíz (KVIZ.md), onboarding (ONBOARDING.md: nápovědy, Obloha počká, pořadí žádostí; cesty v krocích 1.6 a 1.7 podle oddílu 3.8), varianta B (Nakreslit znovu a odemknout), zvýraznění dokresleného a rytmus A.

### 3.8 Návaznost na ONBOARDING.md (K9)

- **Krok 1.6:** zavření karty vede na „Co spojíš teď?“, ne na výsledek.
- **Krok 1.7:** výběr je list „Co spojíš teď?“ s předvybraným Býkem a tlačítkem „Spojit: Býk“. T4 a T5 měří stejné události, T5 vzniká klepnutím na Spojit.
- **Vítej zpátky a kvíz** zůstávají před domovem. Po kvízu se ukáže rovnou „Co spojíš teď?“.

## 4. Kritika (19. 12.)

Kritik poslal 13 připomínek a všechny jsou zapracované:

- K1: pád ve „Spojit: X“
- K2: klepnutí na oblohu jen vybírá
- K3: kousky jsou v HUD
- K4: kapsle ≥ 48
- K5: 200 % (zkrácený HUD, mapa jako pruh)
- K6: předvybrané rozkreslené
- K7: „nové“ bez štítku
- K8: neutrální štítek
- K9: oddíl 3.8
- K10: Za světlo není v HUD
- K11: minimapa neklikatelná
- K12: radiogroup, šipky a Zpět
- K13: DS samostatně
