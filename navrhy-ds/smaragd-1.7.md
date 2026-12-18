# Návrh · Smaragd 1.7 · odchylky Mirasky (D22–D23)

Správce DS, 18. 12. 2026, upraveno po kritikovi (body 1–3, drobnosti a otázka, viz „Úpravy po kritikovi“). Stav: **návrh k OK, nic se nemění** (CLAUDE.md Minie, pravidlo 12). Soubory Smaragdu jsem neměnila.
Podklad: `zakazky/hvezdarna/DETAIL.md` oddíl 7 (O-mirasky-1, 2, 4, 5, 6, 7, 10, 11), SMER.md (kritik B2 k O-3, O-8, O-9), ROZHODNUTI.md (realistická obloha 18. 12., UI zůstává ve Smaragdu), náčrty `navrhy/smer-c/`, `navrhy/spolecne/ram.css` a `ikony-navrh.svg`, `generuj.py` (STYL_C). Pro srovnání Catlight (SMER O1–O5, DETAIL, `~/kod/catlight/hra.css` a `hra.js`) a Síť her OBSAH (slupka, ř. 104–113). Ostrý Domov (`127.0.0.1:8765`, jen čteno a měřeno v iframe). Smaragd 1.6.
Náhled: `smaragd-1.7-nahled.html` (kopie v Domově: `/projekty/tovarna/smaragd-1.7/`). Přepínače 320 / 390 / 667 / 720 / 800 / 1024 px, světlý / tmavý / Studio a cs / ar (RTL). Každý náhled měří sám sebe, dole je tabulka.

## Pro Vojtu (5 řádků)

> Smaragd 1.7 a výjimky pro Mirasky, tři samostatné otázky.
> 1. **Dvě nové ikony:** menu (tři čárky) a profil. Menu chtějí Mirasky a Catlight (u Catlightu nahradí slovo Pauza), profil bude mít každá hra sítě. Hvězdu odkládám, zatím ji potřebuje jen Catlight.
> 2. **Oprava listu, který vyjede zespodu:** na rozložené skládačce, iPadu na výšku a některých telefonech na šířku (704–839 px) dnes vede přes ohyb. Nově bude v levé půlce, stejně jako hlášky o chybě a prázdném stavu. Telefon na výšku a počítač beze změny, menší telefon na šířku (667 px) zatím taky.
> 3. **Jen pro Mirasky (Smaragd se nemění):** vlastní tmavé barvy nebe, start rovnou ve hře, výsledek bez rekordu, list nad mapou bez ztmavení, minimapa v rohu. „Jak hrát“ jako 4 řádky s obrázkem místo mřížky 2 × 2.

---

## Verdikty ke všem odchylkám

| ID | Odchylka | Verdikt | Řešení | Proč |
|---|---|---|---|---|
| O-1 | paleta scény `--mir-*` (6 hex v `ram.css`) | **(b) jen Mirasky** | barvy patří scéně, ne rozhraní; podmínky níž | README už dovoluje „hry si ve scéně kreslí vlastní svět“. Nový token Smaragdu by nikdo jiný nepoužil. |
| O-2 | bez úvodní obrazovky, Jak hrát v menu | **(b) jen Mirasky** | Smaragd beze změny | potřeba jen u jedné hry (idle, první tah do 10 s). Spor se slupkou Sítě her rozhodla vedoucí (18. 12.): slupka dovolí hru bez úvodu, Nastavení a Profil jsou v menu. Šablonu Hra měnit, až o to požádá druhá hra. |
| O-4 | výsledek bez rekordu a Hrát znovu | **(b) jen Mirasky** | `.cislice` zůstává, rekord a Hrát znovu ne | návštěva nemá kola ani skóre, rekord by nic neznamenal. Jedna hra = výjimka, ne pravidlo. |
| O-5 | `.list-pozadi.nad-scenou` bez zatemnění; panel ≤ 400 na ≥ 600 px | **(b)** modifikátor a panel jen v Mirasky; **(c) D23** pro list na střední šířce | D23 níž | Při posuzování O-5 jsem našla chybu Smaragdu: `.list` 560 px na střední vede přes střed okna (720: x 80–640, střed 360), tedy proti pravidlu 1.4. To je oprava pro všechny, ne odchylka. List bez zatemnění potřebuje jen scéna Mirasky. |
| O-6 | ikony `menu`, `profil`, `hvezda` | **(c) D22** jen `menu` a `profil`; `hvezda` **odložena** | `menu` a `profil` do `ikony.svg`; Mirasky má v prázdném obrázku profilu `profil` | `menu` a `profil` jsou potřeba aspoň na 2 místech. `hvezda` skutečně potřebuje jen Catlight (Mirasky kreslí hvězdy v canvasu), viz D22. |
| O-7 | minimapa 56 px v HUD | **(b) jen Mirasky** | žádná komponenta; kreslí ji hra jako kus scény | je to obraz scény v rohu HUD, ne prvek UI. Pravidla HUD (nejvýš 3 údaje, dotyk ≥ 44) splňuje. |
| O-10 | zástupci dialogů UMP a ATT jako `.karta` | **(b) jen v náčrtu** | ve stavbě nic, dialogy kreslí Google a Apple | potvrzuji: náš je jen text `NSUserTrackingUsageDescription` (a název a ikona appky ve zprávě UMP, pokud je AdMob nastavuje). `.system` ani zástupci do appky nejdou. |
| O-11 | `.jak-hrat` mřížka 2 × 2 s canvasy | **(a) odmítám** | 4 × `.radek`, na začátku řádku náhled scény 88 × 64 a vedle text | řádky ve 20 jazycích a v RTL fungují samy. Mřížka má na 320 px sloupce kolem 138 px a popisek 14 px, takže delší překlady se lámou do více řádků (neměřeno, náčrt má jen cs). Obrázky zůstávají, jen v řádcích. |
| O-3, O-8, O-9 | – | nejsou odchylky | podle kritika B2 (`.tlacitko` + slabý řádek, výjimka 1.5.1, `.dlazdice`) | souhlasím |

Výjimky (b) taky potřebují Vojtovo OK (pravidlo 12), proto jsou v otázce 3. Smaragd ani README se jimi nemění; zapíšou se do ROZHODNUTI Hvězdárny.

## D22 · Ikony `menu` a `profil` (přijímám), `hvezda` (odkládám)

| Ikona | Kde je potřeba (aspoň 2 místa) | Proč ji nenahradí text nebo stávající ikona |
|---|---|---|
| `menu` | Mirasky: tlačítko Menu v HUD každé scény · Catlight: O4 `pauza` (menu a pauza jsou v šabloně Hra totéž: „menu a pauza: nejvýš 4 volby“) | v HUD je místo na 1 tlačítko 44 × 44; slovo „Menu“ má 75 px a ve 20 jazycích se mění. `nastaveni` znamená Nastavení, které je v menu jako volba (pravidlo „dvě věci nesdílí ikonu“). |
| `profil` | Síť her: úvod hry nese „nejvýš 2 ikonové akce v rozích (Nastavení, Profil)“ (OBSAH ř. 113) · Mirasky: řádek Profil v menu a prázdný obrázek profilu | ikonová akce bez ikony nejde; `kocka` je Minie (README: znak není osoba) a `.osoba` jsou iniciály V/A |

**Kresba** (mřížka 24, tah 2, kulaté konce, jen `stroke`, jako zbytek sady; změřeno `getBBox` v náhledu):
- `menu` x 4–20, y 7–17: tři stejné čáry, stejná délka jako `nastaveni` (4–20). Od `nastaveni` se liší třetí čárou a chybějícími kolečky; vedle sebe jsou v náhledu rozlišitelné i na 20 px.
- `profil` x 4,5–19,5, y 4,5–20: hlava r 4 a ramena obloukem.

Ikony se v RTL **nezrcadlí** (obě jsou souměrné). Kontrast se nemění, ikona má `currentColor` (v HUD Studia 14,0 : 1, potřeba 3 : 1).

**`hvezda` odkládám (kritik bod 3).** Catlight „2 ze 3“ potřebuje získanou i nezískanou hvězdu, tedy plný stav. Plný stav by znamenal novou třídu (`.ikona.plna { fill: currentColor }`), jedinou ikonu v sadě, která se vyplňuje, a pravidlo, které ikony smí být plné. To vše kvůli jednomu použití, protože Mirasky kreslí hvězdy v canvasu a v profilu stačí `profil`. Čistší je počkat: Catlight má dál text „2 ze 3 hvězd“ (čte ho i čtečka) a hvězdu i s plným stavem navrhnu, až ji bude chtít druhé místo. Totéž platí pro `zamek` (Catlight O5).
**Catlight:** O4 `pauza` tím odmítám jako samostatnou ikonu, menu ji nahradí, pokud ho Catlight převezme. O5 (`hvezda`, `zamek`) zůstává otevřené.
**Mirasky v náčrtech A a B** odkazuje i na `dalekohled`, který v `ikony-navrh.svg` není. Směr C ho nepoužívá (Dalekohled je slovem, kritik B2), proto ho nenavrhuji.

## D23 · List zespodu na střední šířce (oprava 1.4)

**Problém.** README 1.4: „Na střední nesmí přes střed okna vést text ani ovládání.“ `.list` má `max-width: 560px` a `.list-pozadi` ho centruje, takže na 600–839 px vede list vždy přes střed. Změřeno: na 720 px list x 80–640, střed 360. Týká se Domova (list Soutěží, „Brzy výsledky“, „Všechny“) i her (Catlight Jak hrát).

**Návrh (po kritikovi).** Od 704 px do 839 px stojí list v **počátečním** sloupci mřížky (vlevo, v RTL vpravo), stejně jako šablona Stav („na střední v levém sloupci“) a `.mrizka > .vlevo` (1.4). Zatemnění zůstává přes celé okno, přes ohyb smí pozadí. Na 600–703 px zůstává list jako dnes (560 px uprostřed, přes střed) a je to **zapsaná výjimka z pravidla 1.4**: polovina okna by tam byla užší než nejmenší telefon, na kterém je obsah ověřený (list 320 px).

```css
/* komponenty.css, blok List zespodu (1.7, D23; oprava 1.4).
   704 = 2 × (320 + 32): od této šířky má list v půlce okna aspoň 320 px jako nejmenší telefon.
   600–703 px výjimka z 1.4: list jako dnes, uprostřed přes celou šířku do 560. */
@media (min-width: 704px) and (max-width: 839px) {
  .list-pozadi { padding-inline: var(--okraj) calc(50% + var(--mezera-mrizky) / 2); }
}
```

**Proč počáteční a ne koncový sloupec (změna proti první verzi).** Kritik našel v Catlightu Pauzu vlevo a Jak hrát vpravo, tedy dvě strany v jedné hře. Pauza vlevo není chyba Catlightu, řídí se šablonou Stav. Proto se list řídí stejným pravidlem: na střední jdou překryvy (Stav, list) do počátečního sloupce. Smaragd tak má jedno pravidlo místo dvou.

**Změřeno v ostrém Domově** (iframe, emulace beze změny, CSS vložené jen do stránky). List „Brzy výsledky“ (5 řádků) ze živých dat a list úkonu e-mailem se zátěžovým obsahem: adresa 48 znaků, nadpis 66 znaků, odpověď 3 × 110 znaků (živá data e-mailový úkon zrovna nemají, „Všechny“ se ukáže až od 4 položek a `.radek`y v něm jsou stejné jako v „Brzy výsledky“).

| Okno | Typicky | Před (1.6) | Po (1.7) |
|---|---|---|---|
| 320 × 568 | nejmenší telefon | list 0–316, obsah 284; e-mail: hodnota 234 px | beze změny |
| **600 × 900** | (první verze D23) | list 20–580 | první verze: **list 268, obsah 236, „Brzy“ text 182 px a řádek až 130 px vysoký**, užší než telefon → **neobstojí**. Teď: beze změny (výjimka) |
| **667 × 375** | iPhone SE na šířku | list 54–614, výška 330/375, roluje | první verze: 302 px (< 320) → neobstojí. Teď: **beze změny** (výjimka), roluje jako dnes |
| 703 × 900 | | list 72–632 | beze změny (výjimka) |
| **704 × 900** | | list 72–632 přes střed | **list 24–344 (320)** = počáteční sloupec 24–344; e-mail: hodnota Komu 238 px (telefon 234), nic nepřetéká |
| 744 × 1133 | iPad mini na výšku | list přes střed | list 24–364 (340) = sloupec, e-mail bez přetečení |
| 800 × 900 | Android na šířku, skládačka | list 120–680 | list 24–392 (368) = sloupec 24–392 |
| **812 × 375** | iPhone mini / 13 na šířku | list přes střed | list 24–398 (374) = sloupec, výška 330/375, roluje jako dnes |
| 839 × 900 | | list přes střed | list 24–412 (388) = sloupec |
| 840 × 900 | široká | list 140–700 | beze změny |
| 800 × 900 RTL | | list přes střed | list 408–776 = počáteční sloupec v RTL 408–776 |

Ve všech měřeních: vodorovně nic nepřetéká, žádný prvek mimo obsah listu. Na 704–839 je hodnota v řádcích e-mailu stejně široká nebo širší než na telefonu 320.

**Drobnosti z kritika:**
- **721–839 px a obrazovky se stropem 720.** Všechny obrazovky Domova jsou `.prehledova` (strop 1 040), tam list sedí na sloupec přesně (800: 24–392 = sloupec). U obrazovek se stropem 720 (artefakty, dokumenty) je obsah na 721–839 uprostřed, takže list začíná o (šířka − 720) / 2 dřív než sloupec, nejvýš o 60 px na 839. Přijímám to a nepřidávám pravidlo: list leží nad zatemněním a není součást mřížky. Pravidlo 1.4 (nic přes střed) platí dál, ověřeno. Jiné řešení (`:has()` podle typu obrazovky) by bylo složitější než chyba, kterou řeší.
- **Catlight: Pauza vlevo a fyzické `padding-left`** (`hra.css` ř. 63). Po 1.7 jsou Pauza (`.list-pozadi.stred`) i Jak hrát na stejné, počáteční straně, takže rozpor dvou stran zmizí. Pauza vlevo se řídí šablonou Stav, je správně.
- **`.list-pozadi.stred` v Catlightu.** D23 ho nepřebije (`.list-pozadi.stred` má vyšší specifičnost a vlastní `padding`, ř. 53) a nemá: `.stred` je panel Catlightu, ne komponenta Smaragdu. Jenže dnešní pravidlo Catlightu samo pravidlo 1.4 nesplní: panel ≤ 400 od okraje 24 vede přes střed na každé šířce pod 848 px (600: x 24–424, střed 300). Doporučení pro zakázku Catlight (jeden řádek místo ř. 63, Smaragd se nemění):
  ```css
  @media (min-width: 704px) and (max-width: 839px) { .list-pozadi.stred { justify-content: flex-start; padding-inline: var(--okraj) calc(50% + var(--mezera-mrizky) / 2); } }
  ```
  Tím je Pauza v počátečním sloupci stejně jako Jak hrát, logicky i pro RTL, a na 600–703 px uprostřed jako list (stejná výjimka). Jak hrát v Catlightu (`.list-pozadi` bez `.stred`, list ≤ 400) se D23 řídí sám.
- **Telefon na šířku a iPad na výšku (kritik bod 2).** Telefony na šířku 568–703 px (SE 667) beze změny. Od 704 do 839 px se list posune do levé půlky: iPhone mini na šířku (812), Androidy na šířku pod 840 (~800), iPad na výšku (744–834) a rozložená skládačka. Ostatní iPhony na šířku (844–932), Androidy od 840 a iPady na šířku jsou široká, beze změny.
- **Mirasky.** Jeho pravidla (`ram.css` a STYL_C: na ≥ 600 `padding: var(--okraj)`, na střední `padding-inline-start: calc(50% + var(--okraj))`) jsou v kaskádě později a přebijí D23 celé, včetně `padding-inline-end`, takže se v Mirasky nic nezmění. List u konce řádku, aby mapa zůstala vidět, je součást výjimky O-5.
- **Domov:** na 704–839 px (iPad na výšku, rozložená skládačka, iPhone mini a menší Androidy na šířku) vyjede list Soutěží, „Brzy výsledky“ a „Všechny“ v levé půlce nad levým sloupcem. Obsah je stejný jako na telefonu. Kód Domova se nemění.

## Výjimky jen pro Mirasky (b): podmínky

- **O-1 paleta scény.** Proměnné se jmenují `--mir-*` a jsou definované na `.scena` (ne na `:root`, aby nevypadaly jako tokeny Smaragdu). Používají se jen pro podklad scény a kreslení v canvasu, nikdy pro text, tlačítka, karty ani listy. Text na nebi (HUD, `.napoveda`, Dobrou noc) má ≥ 4,5 : 1 proti tomu, co je pod ním. Spočítáno: `--text` a `--slabe` na `--mir-nebe`, `-obzor`, `-mapa`, `-mrak` a `-prach` 6,7–16,1 : 1 (vyhoví), **na `--mir-mlhovina` #5F8CFF jen 1,3–2,5 : 1**, takže text nesmí ležet přes mlhovinu ani přes jasnou Mléčnou dráhu (hra ho tam neposouvá, nebo pod něj kreslí ztmavení). K1 v `kontroly/kontrola.py` je nástroj Továrny: výjimku pro blok `.scena { --<hra>-… }` rozhodne vedoucí, Smaragd ji nepotřebuje.
- **O-2 bez úvodu.** Jak hrát, Nastavení a Profil jsou v menu, ikona a název appky jsou na systémové spouštěcí obrazovce (znak větve Studio). Slupka Sítě her hru bez úvodu dovolí (rozhodla vedoucí 18. 12., zápis v ROZHODNUTI Sítě her).
- **O-4 výsledek.** Čísla v `.cislice`, hlavní akce „Dobrou noc“, bez rekordu a „Hrát znovu“.
- **O-5 list nad scénou.** `.list-pozadi.nad-scenou` (průhledné pozadí, `pointer-events` jen na listu) a panel ≤ 400 u konce řádku na ≥ 600 px zůstávají v CSS hry. List je nemodální, proto `role="region"` (jako na Mapě), ne `role="dialog"` (Výsledek to má teď špatně). Menu a Jak hrát zůstávají modální se zatemněním.
- **O-7 minimapa.** Počítá se jako 1 ze 3 údajů HUD, odkaz má `aria-label` „Mapa tvé oblohy“, dotyk 56 ≥ 44, focus je obrys Smaragdu, s Omezit pohyb se nehýbe. Kreslí ji `obloha.js`, Smaragd nedává rámeček ani barvy.
- **O-10.** Zástupci UMP a ATT existují jen v náčrtu.
- **Profil v Mirasky:** prázdný obrázek profilu má ikonu `profil` (ne `hvezda`, ta je odložená). Obrázky 1 z 12 jsou obsah slupky sítě, ne ikony Smaragdu.

## O-11 odmítnuto (a): Jak hrát jako 4 řádky

```html
<div class="radek"><canvas class="nahled-sceny" aria-hidden="true"></canvas><span>Spoj hvězdy jedním tahem.</span></div>
<!-- × 4; .nahled-sceny { width: 88px; height: 64px; flex: none; border-radius: var(--zaobleni-m); } v CSS hry -->
```
Řádky dělá `.radek` (mezera, logické vlastnosti, RTL), text je ve velikosti textu, ne 14 px, a delší překlad se zalomí vedle obrázku. Náhled scény kreslí hra jako dnes. Výška vyjde zhruba stejně jako u mřížky (odhad 4 × ~80 px proti 2 × 112 px + popisky, neměřeno).

## Celé CSS a SVG návrhu 1.7

```css
/* ===== komponenty.css, blok List zespodu (D23, oprava 1.4) ===== */
/* 704 = 2 × (320 + 32): od této šířky má list v půlce okna aspoň 320 px jako nejmenší telefon.
   600–703 px výjimka z 1.4: list jako dnes, uprostřed přes celou šířku do 560. */
@media (min-width: 704px) and (max-width: 839px) {
  .list-pozadi { padding-inline: var(--okraj) calc(50% + var(--mezera-mrizky) / 2); }
}
```
```svg
<!-- ikony.svg, na konec sady (D22) -->
<symbol id="menu" viewBox="0 0 24 24"><path d="M4 7h16M4 12h16M4 17h16"/></symbol>
<symbol id="profil" viewBox="0 0 24 24"><circle cx="12" cy="8.5" r="4"/><path d="M4.5 20c1.2-3.6 4-5.5 7.5-5.5s6.3 1.9 7.5 5.5"/></symbol>
```
Žádný nový token, žádná nová třída, žádný `color-mix()`, nic existujícího se nepřepisuje.

## README po OK (návrh textu)

- Ikony: sada „… offline, rodokmen, **menu, profil**“ (32). Do odrážky o zrcadlení: „menu a profil jsou souměrné, nezrcadlí se.“
- Mřížka a okraje, za větu o střední šířce: „**List zespodu na střední** (od 1.7) stojí od 704 px v počátečním sloupci mřížky jako šablona Stav. **Výjimka:** na 600–703 px (menší telefony na šířku) zůstává uprostřed a smí vést přes střed, protože půlka okna by byla užší než telefon.“
- Komponenty: „1.7: ikony `menu`, `profil` · `.list` na 704–839 px v počátečním sloupci (oprava 1.4).“
- Změnovník: `1.7 · datum · schválil Vojta · ikony menu a profil (D22, hvezda odložena); list na 704–839 px v počátečním sloupci, 600–703 výjimka (D23, oprava 1.4)`.
- Přegenerovat `ukazka-samostatna.html`. Tokeny pro platformy beze změny.

## Dopad a kompatibilita

- **Telefon na výšku a počítač:** beze změny. **Telefon na šířku:** do 703 px beze změny, iPhone mini a Androidy pod 840 na šířku dostanou list v levé půlce. **iPad na výšku a rozložená skládačka:** list v levé půlce.
- **Domov:** D23 posune list na 704–839 px (viz D23), jinak nic. Ikony jsou nové, nic nepřepisují.
- **Artefakty a dokumenty:** list jako Domov (na 721–839 začne až o 60 px dřív než sloupec, viz drobnosti), ikony k dispozici.
- **Studio:** Mirasky (`menu` a `profil` použije, D23 přebije vlastní výjimkou O-5), Catlight (může použít `menu` místo slova Pauza; doporučený řádek pro Pauzu výše), slupka sítě (`profil` v rohu úvodu).
- **Kontrasty:** barvy se nemění. Ikony jsou `currentColor`, tedy stejné jako dnešní ikony.
- **Kompatibilita:** `padding-inline` a `calc()` s proměnnou v Safari/iOS 14.1+ a Chrome 87+, stejné minimum jako 1.6.

## Jak jsem ověřovala

- Náhled `smaragd-1.7-nahled.html` servírovaný Domovem (`127.0.0.1:8765/projekty/tovarna/smaragd-1.7/`) v panelu prohlížeče (Chromium, macOS). Měřeno skriptem: 320, 667, 720, 800 a 1024 px × světlý, tmavý a Studio × LTR a RTL.
- **Ostrý Domov po kritikovi:** iframe na 320 × 568, 600 × 900, 667 × 375, 703, 704, 744 × 1133, 800, 812 × 375, 839 a 840 px, v RTL na 800. Emulaci prohlížeče jsem neměnila, CSS D23 vložené jen do stránky v iframe. Skutečné listy Soutěží (úkon, výhra, Brzy výsledky) a zátěžový list e-mailu (tabulka D23). Měřeno: obdélník listu, šířka obsahu, šířky dětí `.radek`, výška řádků, vodorovné přetečení, prvky mimo obsah, rolování.
- Kontrasty palety O-1 počítané vzorcem WCAG z hex hodnot.
- Neověřeno: skutečná skládačka a pant (emulátor), iOS Safari, vzhled ikon na 1× displeji, Catlight s doporučeným řádkem (jen výpočet).

## Úpravy po kritikovi (správce DS, 18. 12.)

1. **D23 na 600 px neobstojí:** změřeno v ostrém Domově (list 268, text řádku 182 px proti 234 na telefonu, řádek až 130 px). Počáteční sloupec platí až od 704 px (list ≥ 320), na 600–703 px zůstává list jako dnes jako zapsaná výjimka z 1.4. 667 × 375 tak beze změny. Strana se změnila z koncové na počáteční podle šablony Stav (Catlight má Pauzu vlevo), takže v jedné hře jsou překryvy na jedné straně. 721–839 u stropu 720 přijato s odůvodněním, `.list-pozadi.stred` a `padding-left` v Catlightu: doporučený řádek pro zakázku Catlight.
2. Bod 2 pro Vojtu opraven (telefon na šířku podle šířky, iPad na výšku doplněn), totéž v Dopadu.
3. `hvezda` odložena: plný stav by byla nová třída a výjimka v sadě kvůli jednomu použití (Catlight); Mirasky má v profilu `profil`.
4. Otázka rozdělena na tři části s konkrétními volbami. O-2 rozhodla vedoucí (slupka dovolí hru bez úvodu), patří k výjimkám Mirasky.

## Kritik

Shrnutí: 3 ikony do sady, list na 600–839 px do koncového sloupce, 5 výjimek jen v Mirasky, O-11 odmítnuto.
1. **D23 je na 600 px užší než nejmenší telefon.** List 268 px (obsah ~236) proti 320 (288), na kterých je Domov ověřený. Když se otevře list Soutěže s e-mailem (`.radek` Komu / Předmět / Odpověď vedle sebe, dlouhá adresa), pak se stlačí víc než kdekoli jinde a nikdo to neviděl. Ověřit: skutečný list Soutěže (nejdelší adresa a odpověď) a „Všechny“ na 600 a 720 px. Když 600 neobstojí: koncový sloupec až od šířky, kde list má ≥ 320, pod ní celá šířka jako zapsaná výjimka 1.4.
2. **„Na telefonu se nic nemění“ neplatí.** Telefon na šířku (SE 667, mini 812, Android ~800) je střední: list Domova i Jak hrát v Catlightu (`hra.js` ř. 1337, `.list` 400) tam vyjede do pravé půlky. Totéž iPad na výšku, který v 5 řádcích pro Vojtu chybí. Opravit bod 2 a změřit 667 × 375.
3. **`hvezda` nemá druhé skutečné použití.** Catlight „2 ze 3“ potřebuje získanou a nezískanou hvězdu, sada je jen `stroke`, plný stav chybí; hvězdy v Mirasky kreslí canvas. Buď navrhnout plný stav (`fill: currentColor`), nebo `hvezda` odložit do 2. použití. `menu` a `profil` obstojí ve 20 jazycích i v RTL (bez textu, souměrné), `menu` se od `nastaveni` liší.
Drobnosti: Catlight má Pauzu na střední vlevo (`hra.css` ř. 63, fyzické `padding-left`) a Jak hrát nově vpravo, v jedné hře dvě strany. Na 721–839 px u obrazovek se stropem 720 list nesedí na sloupec (na 800: konec 776 proti 736). `.list-pozadi.stred` D23 nepřebije (vyšší specifičnost); Mirasky nově dostane `padding-inline-end`.
Otázka pro Vojtu: volba a) svazuje 1.7 s 5 výjimkami a schvaluje O-2, i když spor se slupkou Sítě her (úvod s Profilem) je otevřený u vedoucí. Rozdělit na ikony / list na střední (s 268 px a telefonem na šířku) / výjimky Mirasky, c) „chci změny“ nahradit konkrétní volbou (např. D23 odložit).
**Verdikt: pustit s úpravou** – změřit list Soutěží na 600 a 667 × 375, opravit bod 2 pro Vojtu, rozhodnout plnou hvězdu nebo ji odložit, rozdělit otázku.


## Otázka pro Vojtu

Smaragd 1.7 a Mirasky: **1 ikony** a) přidat menu a profil *(doporučuji)* · b) jen profil, menu zůstane slovem · c) žádné nové ikony · **2 list zespodu na střední šířce** a) od 704 px v levé půlce, pod tím jako dnes *(doporučuji)* · b) nechat jako dnes přes ohyb (odložit) · **3 výjimky jen pro Mirasky** (barvy nebe, start bez úvodu, výsledek bez rekordu, list nad mapou bez ztmavení, minimapa; Jak hrát jako 4 řádky) a) všechny *(doporučuji)* · b) všechny kromě listu bez ztmavení (list ztmaví scénu jako jinde)

**Kritik, kontrola po úpravě (dbd4c16):** body 1–3 a otázka jsou vyřešené. Hranici 704 px dokládá měření ve skutečném Domově, `hvezda` je odložená s poctivým důvodem a otázka je rozdělená na 3 části. Přesun do počáteční půlky je logický (`padding-inline`, RTL změřeno 408–776). Domov ani Catlight (Jak hrát i Pauza na jedné straně) nerozbije.
1. **Nový problém je v Mirasky.** `generuj.py` ř. 361 a `smer-c/*.html` posílají na střední **každý** `.list-pozadi` (Menu, Jak hrát, Atlas) i `.pas` na koncovou stranu, ne jen `.nad-scenou`. Po 1.7 má tedy Mirasky listy na opačné straně než Smaragd, tedy stejnou nejednotnost, kvůli které se list přesunul. Výjimka O-5 přitom kryje jen list nad mapou. Úprava: v Mirasky omezit pravidlo na `.list-pozadi.nad-scenou` (a `.pas`), modální listy nechat podle D23. Jinak výjimku O-5 výslovně rozšířit a říct to Vojtovi v bodě 3.
2. **Neověřeno: skládačka v hranici.** D23 vzniklo kvůli rozložené skládačce, ale výjimka 600–703 px pokryje každou skládačku, která má rozloženou na výšku CSS šířku pod 704. Zjistit skutečnou šířku cílového zařízení. Kdyby byla pod 704, bod 2 pro Vojtu slibuje víc, než oprava dá.
**Verdikt: pustit**, s úpravou Mirasky (bod 1) zapsanou do zakázky Hvězdárna. Smaragd 1.7 se tím nemění.
