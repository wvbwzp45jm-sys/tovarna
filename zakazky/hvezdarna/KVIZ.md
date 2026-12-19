# Mirasky · rychlý kvíz při návratu

Designérka, 19. 12. Zadání od Vojty: při návratu do appky krátký kvíz ze souhvězdí, která hráč už má hotová. Kvíz ho učí, jak souhvězdí vypadají. Navazuje na ONBOARDING.md (definice návštěvy, pořadí žádostí).
- Náčrty: `navrhy/kviz/*.html` (rozcestník, karta „Kvíz při návratu“).
- Snímky 390 px tmavě: `snimky/kviz/390-tmave-*.png`.

## 1. Kdy se kvíz ukáže

Kvíz se ukáže, jen když platí všechno:
1. Je to nová návštěva onboardingu: od konce předchozí uplynuly aspoň 4 h (ONBOARDING oddíl 2). Návrat po 15 min kvíz nespustí.
2. Hráč má aspoň **3 hotová souhvězdí**. Jsou potřeba aspoň 2 různé správné odpovědi, aby se otázky neopakovaly. Typicky to nastane ve 3. nebo 4. návštěvě, nikdy v 1.
3. Nejde o 2. návštěvu onboardingu, kde je souhlas s reklamou. Pozdější opakované žádosti UMP (vypršení, offline) kvíz neodkládají, ty jdou až na výsledek kousku (kritika #11).
4. Kvíz dnes ještě nebyl a v Nastavení je zapnutý („Kvíz při návratu“, výchozí stav je zapnuto).
5. Hra se neotevřela z upozornění (žádného, nejen Roj): kdo klepne na upozornění, přišel hrát (kritika #7).
6. Neběží čtečka obrazovky (v appce iOS `UIAccessibility.isVoiceOverRunning`, Android `isTouchExplorationEnabled`). Typy A a B jsou postavené na tvaru, se čtečkou by se jen hádalo (kritika #4). Na webu to zjistit nejde a zůstává tam „Rovnou hrát“.
7. Hráč nepřeskočil kvíz 3× po sobě. Když ano, kvíz se dál nabízí jen každou 3. návštěvu a poprvé v takové návštěvě přidá řádek „Kvíz vypneš v Nastavení“.

**Pořadí v návštěvě** (sjednocení s ONBOARDING):

| Pořadí | Co | Kdy |
|---|---|---|
| 1 | Kvíz | Hned po otevření, místo nápovědy „Vítej zpátky“. Uvítání i počet nových kousků jsou v první větě kvízu (kritika #6). |
| 2 | Kousek | Po kvízu nebo po „Rovnou hrát“. Nápověda „Vítej zpátky“ se po kvízu už neukáže, aby nebyla dvakrát. |
| 3 | Souhlas s reklamou | Jen ve 2. návštěvě onboardingu, na výsledku. Kvíz v ní není (bod 3). |
| 4 | Upozornění | Jen při Dobrou noc (1. návštěva, poslední nabídka ve 3.). Kvíz je na začátku návštěvy, takže se nesetkají. |
| – | Hledání (ONBOARDING 3.1) | Jednorázová nápověda při prvním otevření mapy ve 3. návštěvě. S kvízem se nesetká. |

**Nabídka, ne povinnost (kritika #5):** úvod je nabídka („Zatím tři rychlé otázky z tvé oblohy, nebo rovnou hraj.“) a tlačítko vpravo nahoře se jmenuje **Rovnou hrát**, ne Přeskočit. Kvíz odsouvá první tah jednou denně o ~30 s. Zásada „hrát hned“ platí dál pro 1. a 2. návštěvu. Ověří se v testu podílem `kviz_preskocen` a dobou do 1. tahu (`play` `sek` od otevření). Když přeskočení přesáhne 50 %, kvíz přejde na výchozí stav vypnuto a nabídne se jako řádek na výsledku.

## 2. Průběh

- 3 otázky, celkem pod 30 s (asi 5–8 s na otázku a 3 s na výsledek).
- Ani u otázky, ani u kvízu neběží čas.
- Vpravo nahoře je vždy **Rovnou hrát**, jedno klepnutí a hráč je u kousku. Přeskočení nic nestojí a nic nemaže.
- Vlevo nahoře jsou 3 tečky průběhu (`role="img"`, „otázka 2 ze 3“).
- **Prohrát nejde.** Špatná odpověď jen ukáže tu správnou. Červená barva ani „chyba“ se nepoužívají, je to „Skoro“. Za každou správnou odpověď je světlo, za špatnou nic se nebere.

| Typ | Otázka | Odpovědi | Snímek |
|---|---|---|---|
| A · obrys → jméno | „Které souhvězdí to je?“ a velký obrys (celá šířka, nejvýš 44 % výšky) | 3 tlačítka se jmény, 56 px vysoká, celá šířka, pod sebou | 1 |
| B · jméno → obrys | „Kde je {souhvezdi}?“ | 3 dlaždice s obrysy pod sebou, celá šířka, 120–170 px vysoké | 2 (stav po chybné odpovědi) |
| C · kde na obloze (volitelné) | „Kde je teď na obloze {souhvezdi}? Klepni na mapu.“ | Klepnutí na mapu, uznává se v obalu obrysu + 24 px, nejméně 48 px (kritika #8). Vedle je jemné „Ukaž mi“, které se počítá jako `spravne: false` a krabičku neposune. | 3 |

- **Obrysy** se kreslí z dat (`portret`): čáry a hvězdy souhvězdí bez okolních jmen.
- **Před odpovědí** mají všechny obrysy stejný neutrální styl (čárkovaná čára). Hotové a nehotové se nesmí lišit, jinak by to prozradilo odpověď.
- **Po odpovědi** se správný obrys vybarví limetkou a dostane štítek se jménem, zvolený špatný štítek bez barvy. Pak přijde jedna klidná věta a tlačítko Další. Snímek 2 ukazuje tento stav.
- **Typ C** se použije jen tehdy, když je souhvězdí teď nad obzorem. Jinak místo C přijde A.
- Mapa v C je **bez popisků** a bez zvýraznění. Po klepnutí nebo „Ukaž mi“ se souhvězdí zvýrazní jako čerstvé (ONBOARDING oddíl 5).
- **Výsledek** (snímek 4): list „Kvíz: 2 ze 3“, světlo, jedna věta o tom, co přijde příště, a hlavní tlačítko Hrát. Mapa za listem ukazuje poslední souhvězdí z otázky.

### Výběr otázek a chytáků

- **Správné odpovědi** jsou jen z hotových souhvězdí (odemčená karta není podmínkou, dokončení stačí).
- **Chytáky jsou přednostně z hotových souhvězdí** (kritika #1). Hráč zná jejich jména, takže u typu A nemůže odpovědět vyloučením neznámého jména a musí poznat tvar. Od 3 hotových je to vždy možné.
  - Při 3–4 hotových se chytáky mezi otázkami opakují, ale vždy v jiné kombinaci.
  - Nehotová souhvězdí doplní, jen když jich je méně, a jen u typu B (tam rozhoduje tvar, jméno chytáku se neukazuje).
  - Mají podobný počet hvězd (±3) a nikdy to nejsou dvě souhvězdí se zaměnitelným jménem (Velká a Malá medvědice) ve stejné otázce.
- Jména jsou v jazyce hráče (`jmenoS`).
- Typ se střídá: v jednom kvízu nejvýš 2× stejný typ, C nejvýš 1×.

### Opakování rozložené v čase

Každé hotové souhvězdí má krabičku 1–4 (`meta.kviz[id] = {k, dalsi}`, kde `dalsi` je **reálný čas** v ms, ne herní; kritika #9). Kvíz je nejvýš jednou denně, proto krabička 0 není. Nové i spletené souhvězdí jde do krabičky 1 a `dalsi` je teď, takže přijde v příštím kvízu jako první.

| Krabička | Další opakování za |
|---|---|
| 1 (nové nebo spletené) | v příštím kvízu |
| 2 | 3 dny |
| 3 | 7 dní |
| 4 | 21 dní |

- **Správně** posune o 1 výš (2 → 3 dny, 3 → 7, 4 → 21). **Špatně** vrátí na 1.
- **Přeskočení** krabičky nemění.
- **Výběr otázek:** nejdřív souhvězdí s prošlým `dalsi` (nejnižší krabička dřív), pak nejdéle neopakovaná, pak náhodně. Stejné souhvězdí v jednom kvízu nejvýš 1×.
- Věta na výsledku vychází z krabiček: „Zítra znovu: Beran. Za pár dní: Orion a Býk.“ Seznam se skládá přes `Intl.ListFormat`.

### Odměna

- **+5 světla** za správnou odpověď, **+5** navíc za 3 ze 3, takže nejvýš 20. Kousek dává 40–75, kvíz je tedy malý bonus, ne zdroj světla.
- Animace je stejná jako u výsledku tahu, jen nejmenší stupeň (krátký zvonek, bez částic). Při Omezit pohyb bez animace.
- Simulace rytmu A (vývojář) má kvíz započítat: nejvýš 20 světla denně, což zkrátí atlas nejvýš o ~2 %.

## 3. Texty (cs / en, dalších 18 dodá vývojář)

Všechny věty jsou bez rodu a pádu jména souhvězdí (stejné pravidlo jako v ONBOARDING, kritika #1). „Kde je {souhvezdi}?“ a „Které souhvězdí to je?“ mají jméno v 1. pádě.

| Klíč | cs | en |
|---|---|---|
| `kviz_titulek` | Rychlý kvíz | Quick quiz |
| `kviz_uvod` | Vítej zpátky, přibyly {n} kousky. Zatím tři rychlé otázky z tvé oblohy, nebo rovnou hraj. (plurál přes `Intl.PluralRules`) | Welcome back, {n} new pieces arrived. Three quick questions from your sky meanwhile, or just play. |
| `kviz_preskocit` | Rovnou hrát | Just play |
| `kviz_a` | Které souhvězdí to je? | Which constellation is this? |
| `kviz_b` | Kde je {souhvezdi}? | Which one is {souhvezdi}? |
| `kviz_c` | Kde je teď na obloze {souhvezdi}? Klepni na mapu. | Where is {souhvezdi} in the sky now? Tap the map. |
| `kviz_ukaz` | Ukaž mi | Show me |
| `kviz_ano` | Přesně tak. | That’s right. |
| `kviz_skoro` | Skoro. Tohle je {souhvezdi}. Zeptám se zase brzy. | Almost. This is {souhvezdi}. I’ll ask again soon. |
| `kviz_dalsi` | Další | Next |
| `kviz_vysledek` | Kvíz: {n} ze 3 | Quiz: {n} of 3 |
| `kviz_pristi_zitra` | Zítra znovu: {seznam}. | Again tomorrow: {seznam}. |
| `kviz_pristi_pozdeji` | Za pár dní: {seznam}. | In a few days: {seznam}. |
| `kviz_hrat` | Hrát | Play |
| `kviz_vypnout` | Kvíz vypneš v Nastavení. | You can turn off the quiz in Settings. |
| `kviz_nastaveni` | Kvíz při návratu | Quiz when I return |
| `kviz_obrys_popis` | Obrys souhvězdí, {n} hvězd (plurál přes `Intl.PluralRules`: 3 hvězdy, 5 hvězd; kritika #3) | Constellation outline, {n} stars |

- Ručně psaný popis tvaru („ten zahnutý“) záměrně není: pro 88 souhvězdí × 20 jazyků ho nemáme a má rod.
- Jména jsou jen za dvojtečkou nebo v seznamu (`Intl.ListFormat`), nikdy v pádě ani se zájmenem (kritika #2).

## 4. Přístupnost

- **Bez časových limitů.** Otázka čeká, dokud hráč neodpoví nebo nezvolí Rovnou hrát.
- **Cíle:** tlačítka odpovědí mají 56 px, dlaždice nejméně 120 px. Přeskočit, Další, Hrát a Ukaž mi jsou tlačítka ze Smaragdu (44 px, 48 dp viz návrh v ONBOARDING oddíl 7). Měření je v oddílu 6.
- **Obrysy** jsou velké: A má celou šířku, B celou šířku × 120–170 px. Čára je 2 px, hvězdy mají poloměr 3,2 px a záři.
- **Čtečka obrazovky:**
  - obrys má `aria-label` „Obrys souhvězdí, {n} hvězd“, který neprozradí jméno;
  - dlaždice jsou tlačítka „Obrys 1/2/3“;
  - při běžící čtečce se kvíz nenabízí vůbec (oddíl 1, bod 6), popisky výše platí pro web, kde čtečku nepoznáme;
  - výsledek je `role="status"`.
- **200 % písma:** sekce kvízu roluje, obrys se zmenší (`max-height: 44dvh`) a tlačítka zůstanou pod ním.
- **RTL:** štítky v dlaždicích jsou přes `inset-inline-end`, tečky průběhu jdou zprava. Obrysy se nezrcadlí, protože obloha je obloha.
- **Omezit pohyb:** bez animace přechodu mezi otázkami a bez částic.

## 5. Měření (lokální `mechanic`, transport vypnutý)

| Událost | Kdy | Data |
|---|---|---|
| `mechanic` `kviz_ukazan` | Kvíz se otevřel | `hotovych` (počet hotových), `navsteva` |
| `mechanic` `kviz_preskocen` | Přeskočit | `otazka` (0–3, u které) |
| `mechanic` `kviz_odpoved` (přejmenováno, kritika #10) | Každá odpověď | `typ` (`a`, `b`, `c`), `spravne` (true/false), `krabicka` (0–4), `sek` (zaokrouhleno) |

Z toho se dá spočítat:
- podíl přeskočení;
- úspěšnost podle typu a krabičky (učí se hráč?);
- délka kvízu (cíl < 30 s).

Události mají jen čísla a krátké kódy, nejvýš 8 polí (Síť her 29).

## 6. Měření náčrtů

Měřila jsem 4 stránky ve vlastní záložce, v iframe, při 390 × 844 / 100 %, 320 × 568 / 200 % a 390 × 844 / 200 %. Výsledek: nic nepřetéká, žádný cíl pod 44 px. Při 200 % sekce kvízu roluje (1 a 2), mapa (3) a list (4) se vejdou.

`kontrola.py kviz` je bez nálezů.

## 7. Smaragd

- **Odchylka žádná.** Použité prvky jsou HUD, tlačítka (`jemne`, `hlavni`, běžné), list, štítek `ok`, nápověda a pás 64 px.
- **Dlaždice obrysů** jsou `button` s plátnem (obsah hry jako portrét v kartě, výjimka O-15 schválená ve Smaragdu 2.1). Rámeček je `--plocha-2`, po odpovědi `--limetka` (správně) nebo `--srst` (zvoleno).
- **Tečky průběhu** jsou 8 px, barvy `--srst` a `--limetka`. Jde o obsah HUD hry, ne komponentu. Kdyby je chtěla Továrna i jinde, je to návrh pro relaci DS.

## 8. Odhad (vývojář)

| Část | Dní |
|---|---|
| Čistá funkce výběru (podmínky, krabičky, chytáky, střídání typů) a jednotkové testy | 0,75 |
| Obrazovka kvízu: typy A a B, stav po odpovědi, Přeskočit, výsledek a světlo | 1,25 |
| Typ C na mapě (zásah 48 px, Ukaž mi, zvýraznění) | 0,5 |
| Pořadí v návštěvě (souhlas, Vítej zpátky, upozornění, čtečka), Nastavení, 3× přeskočeno | 0,5 |
| Texty: 17 klíčů × 20 jazyků | 0,25 |
| Měření `mechanic`, simulace rytmu s kvízem | 0,25 |
| Testy prohlížečem (390, 320 při 200 %, cs/ar/ja) a opravy | 0,75 |
| **Celkem** | **4,25** |

## 9. Kritika (19. 12.) a zapracování

| # | Váha | Připomínka | Kde |
|---|---|---|---|
| 1 | 1 | Chytáky z nehotových se poznají podle neznámého jména | Chytáky přednostně z hotových, oddíl 2. Snímek 1: Beran, Orion, Býk. |
| 2 | 1 | „na něj“, „{souhvezdi} ti připomenu“ | `kviz_skoro`, `kviz_pristi_*` se seznamem, snímky 2 a 4. |
| 3 | 2 | Plurál „{n} hvězd“ | `kviz_obrys_popis`. |
| 4 | 2 | Čtečka obrazovky | Kvíz se při čtečce nenabízí (bod 6). |
| 5 | 2 | Kvíz před kouskem | Nabídka a „Rovnou hrát“, ověření `kviz_preskocen` a doby do 1. tahu, pravidlo nad 50 %. |
| 6 | 2 | Počet kousků z Vítej zpátky | `kviz_uvod` s {n}. |
| 7 | 2 | Otevření z upozornění | Bod 5: žádné upozornění. |
| 8 | 3 | Tolerance typu C, „Ukaž mi“ | Obal + 24 px, „Ukaž mi“ = nesprávně. |
| 9 | 3 | Krabičky 0 a 1, čas | Krabičky 1–4, reálný čas. |
| 10 | 3 | `kviz_spravne` | `kviz_odpoved`. |
| 11 | 3 | Souhlas odkládá kvíz | Jen 2. návštěva onboardingu. |

Měřené události: `kviz_ukazan`, `kviz_preskocen`, `kviz_odpoved`. Zadání chtělo `kviz_spravne`, přejmenování je návrh na základě kritiky (#10).
