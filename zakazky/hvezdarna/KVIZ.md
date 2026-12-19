# Mirasky · rychlý kvíz při návratu

Designérka, 19. 12. Zadání od Vojty: při návratu do appky krátký kvíz ze souhvězdí, která hráč už má hotová. Kvíz ho učí, jak souhvězdí vypadají. Navazuje na ONBOARDING.md (definice návštěvy, pořadí žádostí).
- Náčrty: `navrhy/kviz/*.html` (rozcestník, karta „Kvíz při návratu“).
- Snímky 390 px tmavě: `snimky/kviz/390-tmave-*.png`.

## 1. Kdy se kvíz ukáže

Kvíz se ukáže, jen když platí všechno:
1. Je to nová návštěva onboardingu: od konce předchozí uplynuly aspoň 4 h (ONBOARDING oddíl 2). Návrat po 15 min kvíz nespustí.
2. Hráč má aspoň **3 hotová souhvězdí**. Jsou potřeba aspoň 2 různé správné odpovědi, aby se otázky neopakovaly. Typicky to nastane ve 3. nebo 4. návštěvě, nikdy v 1.
3. V této návštěvě nečeká souhlas s reklamou. Souhlas má přednost a kvíz se odloží na další návštěvu.
4. Kvíz dnes ještě nebyl a v Nastavení je zapnutý („Kvíz při návratu“, výchozí stav je zapnuto).
5. Hráč nepřeskočil kvíz 3× po sobě. Když ano, kvíz se dál nabízí jen každou 3. návštěvu a poprvé v takové návštěvě přidá řádek „Kvíz vypneš v Nastavení“.

**Pořadí v návštěvě** (sjednocení s ONBOARDING):

| Pořadí | Co | Kdy |
|---|---|---|
| 1 | Kvíz | Hned po otevření, místo nápovědy „Vítej zpátky“. Uvítání je první věta kvízu. |
| 2 | Kousek | Po kvízu nebo po Přeskočit. Nápověda „Vítej zpátky“ se po kvízu už neukáže, aby nebyla dvakrát. |
| 3 | Souhlas s reklamou | Jen ve 2. návštěvě onboardingu, na výsledku. Kvíz v ní nikdy není (bod 3). |
| 4 | Upozornění | Jen při Dobrou noc (1. návštěva, poslední nabídka ve 3.). Kvíz je na začátku návštěvy, takže se nesetkají. |
| – | Hledání (ONBOARDING 3.1) | Jednorázová nápověda při prvním otevření mapy ve 3. návštěvě. S kvízem se nesetká. |

Kvíz se nespustí ani z upozornění „Roj dnes v noci“, když hráč přijde kvůli roji. Pak má přednost roj.

## 2. Průběh

- 3 otázky, celkem pod 30 s (asi 5–8 s na otázku a 3 s na výsledek).
- Ani u otázky, ani u kvízu neběží čas.
- Vpravo nahoře je vždy **Přeskočit**, jedno klepnutí a hráč je rovnou u kousku. Přeskočení nic nestojí a nic nemaže.
- Vlevo nahoře jsou 3 tečky průběhu (`role="img"`, „otázka 2 ze 3“).
- **Prohrát nejde.** Špatná odpověď jen ukáže tu správnou. Červená barva ani „chyba“ se nepoužívají, je to „Skoro“. Za každou správnou odpověď je světlo, za špatnou nic se nebere.

| Typ | Otázka | Odpovědi | Snímek |
|---|---|---|---|
| A · obrys → jméno | „Které souhvězdí to je?“ a velký obrys (celá šířka, nejvýš 44 % výšky) | 3 tlačítka se jmény, 56 px vysoká, celá šířka, pod sebou | 1 |
| B · jméno → obrys | „Kde je {souhvezdi}?“ | 3 dlaždice s obrysy pod sebou, celá šířka, 120–170 px vysoké | 2 (stav po chybné odpovědi) |
| C · kde na obloze (volitelné) | „Kde je teď na obloze {souhvezdi}? Klepni na mapu.“ | Klepnutí na mapu, uznává se do 48 px od obrysu. Vedle je jemné „Ukaž mi“. | 3 |

- **Obrysy** se kreslí z dat (`portret`): čáry a hvězdy souhvězdí bez okolních jmen.
- **Před odpovědí** mají všechny obrysy stejný neutrální styl (čárkovaná čára). Hotové a nehotové se nesmí lišit, jinak by to prozradilo odpověď.
- **Po odpovědi** se správný obrys vybarví limetkou a dostane štítek se jménem, zvolený špatný štítek bez barvy. Pak přijde jedna klidná věta a tlačítko Další. Snímek 2 ukazuje tento stav.
- **Typ C** se použije jen tehdy, když je souhvězdí teď nad obzorem a hráč nemá zapnutou čtečku obrazovky. V appce to hlásí platforma (iOS `UIAccessibility.isVoiceOverRunning`, Android `AccessibilityManager.isTouchExplorationEnabled`). Na webu to zjistit nejde, proto má C vždy i tlačítko „Ukaž mi“, které funguje jako odpověď. Jinak místo C přijde A.
- Mapa v C je **bez popisků** a bez zvýraznění. Po klepnutí nebo „Ukaž mi“ se souhvězdí zvýrazní jako čerstvé (ONBOARDING oddíl 5).
- **Výsledek** (snímek 4): list „Kvíz: 2 ze 3“, světlo, jedna věta o tom, co přijde příště, a hlavní tlačítko Hrát. Mapa za listem ukazuje poslední souhvězdí z otázky.

### Výběr otázek a chytáků

- **Správné odpovědi** jsou jen z hotových souhvězdí (odemčená karta není podmínkou, dokončení stačí).
- **Chytáky** jsou z nehotových souhvězdí:
  - přednostně z odemčených skupin;
  - s podobným počtem hvězd (±3), aby nebyly hned vidět;
  - nikdy ne dvě souhvězdí, která se na obloze překrývají jménem (např. Velká a Malá medvědice ve stejné otázce).
- Když nehotových chytáků není dost, doplní se hotovými.
- Jména jsou v jazyce hráče (`jmenoS`).
- Typ se střídá: v jednom kvízu nejvýš 2× stejný typ, C nejvýš 1×.

### Opakování rozložené v čase

Každé hotové souhvězdí má krabičku 0–4 (`meta.kviz[id] = {k, dalsi}`, kde `dalsi` je herní čas v hodinách).

| Krabička | Další opakování za |
|---|---|
| 0 (nové nebo spletené) | hned v příštím kvízu |
| 1 | 1 den |
| 2 | 3 dny |
| 3 | 7 dní |
| 4 | 21 dní |

- **Správně** posune o 1 výš. **Špatně** vrátí na 0, takže souhvězdí přijde v příštím kvízu jako první.
- **Přeskočení** krabičky nemění.
- **Výběr otázek:** nejdřív souhvězdí s prošlým `dalsi` (nejnižší krabička dřív), pak nejdéle neopakovaná, pak náhodně. Stejné souhvězdí v jednom kvízu nejvýš 1×.
- Věta na výsledku vychází z krabiček: „Berana ti připomenu zítra. Orion a Býk přijdou za pár dní.“

### Odměna

- **+5 světla** za správnou odpověď, **+5** navíc za 3 ze 3, takže nejvýš 20. Kousek dává 40–75, kvíz je tedy malý bonus, ne zdroj světla.
- Animace je stejná jako u výsledku tahu, jen nejmenší stupeň (krátký zvonek, bez částic). Při Omezit pohyb bez animace.
- Simulace rytmu A (vývojář) má kvíz započítat: nejvýš 20 světla denně, což zkrátí atlas nejvýš o ~2 %.

## 3. Texty (cs / en, dalších 18 dodá vývojář)

Všechny věty jsou bez rodu a pádu jména souhvězdí (stejné pravidlo jako v ONBOARDING, kritika #1). „Kde je {souhvezdi}?“ a „Které souhvězdí to je?“ mají jméno v 1. pádě.

| Klíč | cs | en |
|---|---|---|
| `kviz_titulek` | Rychlý kvíz | Quick quiz |
| `kviz_uvod` | Vítej zpátky. Než začneš, tři rychlé otázky z tvé oblohy. | Welcome back. Three quick questions from your sky first. |
| `kviz_preskocit` | Přeskočit | Skip |
| `kviz_a` | Které souhvězdí to je? | Which constellation is this? |
| `kviz_b` | Kde je {souhvezdi}? | Which one is {souhvezdi}? |
| `kviz_c` | Kde je teď na obloze {souhvezdi}? Klepni na mapu. | Where is {souhvezdi} in the sky now? Tap the map. |
| `kviz_ukaz` | Ukaž mi | Show me |
| `kviz_ano` | Přesně tak. | That’s right. |
| `kviz_skoro` | Skoro. Tohle je {souhvezdi}. Zeptám se na něj zase brzy. | Almost. This is {souhvezdi}. It will come up again soon. |
| `kviz_dalsi` | Další | Next |
| `kviz_vysledek` | Kvíz: {n} ze 3 | Quiz: {n} of 3 |
| `kviz_pristi_zitra` | {souhvezdi} ti připomenu zítra. | {souhvezdi} will come back tomorrow. |
| `kviz_pristi_pozdeji` | Ostatní přijdou za pár dní. | The others will come back in a few days. |
| `kviz_hrat` | Hrát | Play |
| `kviz_vypnout` | Kvíz vypneš v Nastavení. | You can turn off the quiz in Settings. |
| `kviz_nastaveni` | Kvíz při návratu | Quiz when I return |
| `kviz_obrys_popis` | Obrys souhvězdí, {n} hvězd | Constellation outline, {n} stars |

- Ručně psaný popis tvaru („ten zahnutý“) záměrně není: pro 88 souhvězdí × 20 jazyků ho nemáme a má rod.
- Věta „{souhvezdi} ti připomenu zítra“ má jméno v 1. pádě na začátku, takže rod nevadí. V jazycích, kde vadí, ji překladatel smí přeformulovat (komentář v klíči).

## 4. Přístupnost

- **Bez časových limitů.** Otázka čeká, dokud hráč neodpoví nebo nepřeskočí.
- **Cíle:** tlačítka odpovědí mají 56 px, dlaždice nejméně 120 px. Přeskočit, Další, Hrát a Ukaž mi jsou tlačítka ze Smaragdu (44 px, 48 dp viz návrh v ONBOARDING oddíl 7). Měření je v oddílu 6.
- **Obrysy** jsou velké: A má celou šířku, B celou šířku × 120–170 px. Čára je 2 px, hvězdy mají poloměr 3,2 px a záři.
- **Čtečka obrazovky:**
  - obrys má `aria-label` „Obrys souhvězdí, {n} hvězd“, který neprozradí jméno;
  - dlaždice jsou tlačítka „Obrys 1/2/3“;
  - typ C se nepoužije;
  - výsledek je `role="status"`.
- **200 % písma:** sekce kvízu roluje, obrys se zmenší (`max-height: 44dvh`) a tlačítka zůstanou pod ním.
- **RTL:** štítky v dlaždicích jsou přes `inset-inline-end`, tečky průběhu jdou zprava. Obrysy se nezrcadlí, protože obloha je obloha.
- **Omezit pohyb:** bez animace přechodu mezi otázkami a bez částic.

## 5. Měření (lokální `mechanic`, transport vypnutý)

| Událost | Kdy | Data |
|---|---|---|
| `mechanic` `kviz_ukazan` | Kvíz se otevřel | `hotovych` (počet hotových), `navsteva` |
| `mechanic` `kviz_preskocen` | Přeskočit | `otazka` (0–3, u které) |
| `mechanic` `kviz_spravne` | Každá odpověď | `typ` (`a`, `b`, `c`), `spravne` (true/false), `krabicka` (0–4), `sek` (zaokrouhleno) |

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
| Pořadí v návštěvě (souhlas, Vítej zpátky, roj), Nastavení, 3× přeskočeno | 0,25 |
| Texty: 17 klíčů × 20 jazyků | 0,25 |
| Měření `mechanic`, simulace rytmu s kvízem | 0,25 |
| Testy prohlížečem (390, 320 při 200 %, cs/ar/ja) a opravy | 0,75 |
| **Celkem** | **4** |
