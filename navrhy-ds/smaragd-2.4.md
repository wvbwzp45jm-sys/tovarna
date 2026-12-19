# Smaragd 2.4: návrh · 19. 12. 2026

Podklad: rozbor Výzkumu `~/kod/vyzkum/interni/domov/ROZBOR-DOMOV-2026-12-19.md` (body 6 a 7) a review Smaragdu `review-2026-12-19.md` (N5, N6, N17, N21). Vojta 19. 12.: „Odložit a Přehled přes Design“. Čeká na Vojtovo OK.

## D33 · Úkol: Odložit a Vrátit

**Bez tahu.** Smaragd tah na řádku nemá a nezavádí ho. Tah se nedá objevit, nejde klávesnicí ani přes VoiceOver, na iPhonu se u levého okraje tluče s gestem Zpět a na řádku s rolováním.

**Klepnutí na text úkolu** (ne na zaškrtávátko) otevře list zespodu (`.list`, husté sklo):
- Nahoře text úkolu, nejvýš 2 řádky, a vpravo Zavřít (`.tlacitko.ikonove`, `zavrit`).
- Pod ním volby jako řádky 52 px s ikonou a konkrétním časem vpravo, aby nebylo nutné počítat:
  - `kalendar` **Zítra ráno** · „ne 20. 12. 8:00“
  - `kalendar` **Za týden** · „so 26. 12. 8:00“
  - `kalendar` **Jiný den…** · rozbalí pole data (`.pole` `type="date"`) a tlačítko Odložit
  - `hotovo` **Hotovo**
- Opakovaný úkol, který jde odškrtnout jen v Připomínkách: místo Hotovo řádek „Opakuje se · odškrtni v Připomínkách“ bez akce. V seznamu pak nebude mrtvé zaškrtávátko na 45 %, ale ikona `rutiny` (řeší N17).
- Žádné plné zelené tlačítko, volby jsou rovnocenné.

**Po akci** se list zavře a ukáže toast s jedinou akcí Vrátit (existující `.toast > button`, 5 s): „Odloženo na ne 8:00 · Vrátit“, „Hotovo · Vrátit“. Toast „Hotovo · Vrátit“ ukáže i zaškrtávátko v řádku. Odchylka to není, vzor je ve Smaragdu od 1.4.

**Nové v CSS:** jen `button.radek` (řádek jako tlačítko: reset, plná šířka, zarovnání vlevo, focus). Ostatní je hotové.

## D34 · Přehled pro domácnost, Dílna na konci

**Bez přepínače osob.** Vojta už dřív nechtěl „Jsem Vojta / Anička“ a 19. 12. rozhodl, že Přehled je společný (N6). Přepínač by byl volba, kterou si každé ráno někdo musí pamatovat.

Nové pořadí šablony Přehled:
1. **Hlavička** se souhrnem.
2. **Hláška** jen o domácnosti (offline, Rohlík se nepovedl, nedá se odškrtnout). Upozornění Minie sem nepatří.
3. **Dnes** (jako teď).
4. **Domácnost:** karta „Nákup“: „Rohlík přijede pá 8–9 · košík 12“, „Do obchodu 7“, nejvýš 2 řádky, které vedou do Nákupů. Soutěže zůstávají kartou v Projektech („získáno 550 Kč“, nově i „dnes výhra“).
5. **Projekty:** rodinné karty (Knihy, Soutěže, LEGO, Rodokmen, Budovy).
6. **Hry.**
7. **Dílna** (`.oddil` „Dílna“, poslední): Stav Minie, Továrna, Týmy a agenti, Design systém. Řádek stavu u Stavu Minie nese upozornění a limity: „1 upozornění · 5h 22 % · týden 89 %“. Hláška „Minie má 1 upozornění pro Vojtu“ z 2.3 tím z horní části odchází.

Pro Vojtu je všechno o dva palce níž, ale pořád na Přehledu. Anička má nahoře jen domácnost.

**Nové v CSS:** nic. Mění se jen šablona Přehled v README (pořadí, oddíl Dílna, pravidlo „technika jen v Dílně“).

## Brána (2.3)

- Kritik nad náhledem v Domově před vydáním.
- Měření na 390 / 320 px, písmo 200 %, světlý a tmavý režim.
- Postaví relace Domov po Vojtově OK.

## D35 · Rozpočet týdne (`.rozpocet`)

Pro Roadmapu v Domově (data/navrh-limity-roadmapa.md, bod 5, Vojta schválil 19. 12.). Náhled: Domov → `/projekty/tovarna/smaragd-2.4-roadmapa/`, samostatně `smaragd-2.4-roadmapa.html`.

- **Nahoře věta, ne graf:** „**Použito 48 %** · tempo 43 % · reset so 18:00“. Hlavní informace je vždy textem.
- **Pruh týdne 0–100 %**, 20 px. Segmenty jdou v pořadí: utraceno po oblastech → naplánováno → rezervy → volno.
- **Barva podle pásma, ne podle oblasti.** Projekty mají `--graf-1` (zelená), domácnost `--graf-2` (srst), vy dva `--graf-3` (tlapky). Osm oblastí by potřebovalo osm barev, Smaragd jich na grafy má šest a obrazovka má zůstat klidná. Oblasti od sebe dělí mezera 2 px a jména jsou v legendě.
- **Význam nenese jen barva:**
  - utraceno = plná výplň,
  - naplánováno = šrafa,
  - rezerva = obrys 2 px,
  - volno = prázdná stopa.
- **Čára tempa** má 2 px v `--text` a popisek „tempo 43 %“ nad pruhem. U pravého okraje se popisek přiklopí dovnitř (`data-kraj="konec"`).
- **5h okno** je pod tím jako tenký pruh 8 px s větou „5h okno · zbývá 22 % do 23:00“. Nad 90 % se barví `--pozor`.
- **Legenda** jsou řádky „vzorek · oblast · 22 % · plán 15 %“. V úzké kartě nebo při velkém písmu jdou čísla pod název (kontejnerový dotaz v em).
- **VoiceOver:** pruh je `aria-hidden`, všechno čte legenda a věta. 5h okno má `role="img"` s popisem.

## D36 · Týdenní osa (`.osa`)

- **Řádky jsou dny, ne oblasti.** 8 oblastí × 7 dní by na 320 px dalo řádky po 30 px s nečitelnými bloky. Každý den je jeden pás 24 h s půlnocí vlevo a s čárou poledne.
- **V pásu:**
  - pravidelná úloha = tečka 8 px (`--graf-2`),
  - projektová položka = pruh od–do (`--graf-1`, nejmíň 6 px),
  - noc a okna, kde limit propadne = šrafa ve 22 % `--hlavni`, „sem patří vývoj“.
- **Oblast** je v popisu řádku a v seznamu pod osou (část 3 Roadmapy, sbalitelný seznam). Do pásu se nepíše.
- **Na kompaktní šířce nebo při velkém písmu** jde den nad pás, takže pás zůstane přes celou šířku. Řídí to kontejnerový dotaz `34em`, který roste s písmem.
- **VoiceOver:** pás je `aria-hidden` a `li` dostane větu „Neděle 20. 12.: 3 pravidelné úlohy, Rodokmen 2–4, noc 1–6 propadne“. Větu skládá appka.
- **Legenda** je pod osou: tečka, pruh, šrafa a slovo.

**Nové v CSS:** `.rozpocet` (+ `.pruh-tyden`, `.utraceno`, `.plan`, `.rezerva`, `.tempo`, `.pruh-okno`, `.legenda`), `.osa` (+ `.osa-obal`, `.pas`, `.tecka`, `.blok`, `.propadne`, `.hodiny`, `.osa-legenda`). Návrh CSS je v náhledu `vrstva.css`. Žádný nový token: používají se řady grafu, které byly dosud nevyužité (review N39).

**Změřeno (náhled, ukázková data):**
- 390 px světlý a tmavý, 320 px tmavý při písmu 100 a 200 %: nic nepřetéká a stránka se nerozšíří (320 px při 200 %: šířka dokumentu 320).
- Popisek tempa nenaráží na větu nad ním při žádné velikosti písma, mezera je 10 px.
- Neověřeno: VoiceOver na iPhonu a psaní zprava doleva (RTL), i když návrh používá logické vlastnosti.
- Šrafa „propadne“ je jemná a nedosahuje kontrastu 3:1. Smysl nese i věta a legenda, proto je to vědomě dekorace.

## D37 · Stav Minie nahoře na Přehledu (doplněk D34)

Vojta 19. 12. chce na Přehledu vidět stavy („limitové, jestli vše ok“). Návrh Výzkumu: `~/kod/vyzkum/interni/domov/NAVRH-STAVY-2026-12-19.md`. D34 zůstává (detaily jsou v Dílně), nahoru jde jen jedna lidská věta o celku:

- **Vše běží:** poslední úsek souhrnu v hlavičce „· Minie běží“ se zelenou tečkou (`.stitek .tecka`, stav OK je klidný). Je šedý, bez čísel a bez žargonu. Když se souhrn nevejde na řádek, ustoupí nejdřív počasí, stejně jako dnes.
- **Něco nehraje:** do slotu hlášky (nejvýš 1) přijde `a.hlaska.pozor` „Minie: 1 věc potřebuje Vojtu ›“, odkaz do Stavu Minie. Věta nesmí obsahovat cesty k souborům ani názvy rutin. Adresát je jmenovaný, takže Anička ví, že to není její. Hláška o domácnosti (offline, Rohlík) má přednost a Minie pak spadne do souhrnu jako „· 1 věc pro Vojtu“.
- **Oprava 2.3:** 2.3 hlášku zneutrálnila, protože ukazovala technický text. Barva `--pozor` pro skutečnou poruchu je podle pravidel v pořádku, vadil žargon. Proto se při problému vrací `.pozor`, ale jen s lidskou větou.
- **Přehled:** Přehled ukazuje jen „běží“ nebo „potřebuje Vojtu“, žádná procenta limitů (D34). Ta jsou v Dílně v řádku stavu karty Stav Minie: „✓ vše běží · 5h 45 % · týden 86 % (stíháme)“.

**Nové v CSS:** nic.

## D38 · Limity s tempem ve Stavu Minie = D35

Žádná druhá komponenta. Stav Minie použije `.rozpocet` z D35 v jednoduché podobě:

- **Týden:** pruh s jedním segmentem `.utraceno` a čárou `.tempo` („čas 97 %“).
- **5h okno:** `.pruh-okno`.
- **Nad pruhy věta**, třeba „Týden 86 % · stíháme“ nebo „Týden 86 % · nestíháme, čas 60 %“. „Nestíháme“ je `.stitek.pozor`.
- **Bez legendy**, protože je tu jen jedno pásmo.

Tempo počítá appka bez AI: čas = 1 − (reset − teď) / 7 dní. Stíháme, když spotřeba ≤ čas + rezerva tempa. Roadmapa a Stav Minie tak mají jednu komponentu, která má v každém místě jinou hustotu.
