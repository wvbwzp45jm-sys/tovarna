# Návrh · Smaragd 1.6 · 20 jazyků (D14–D21)

Správce DS, 18. 12. 2026. Stav: **návrh k OK, nic se nemění** (CLAUDE.md Minie, pravidlo 12). Soubory Smaragdu jsem neměnila.
Podklad: Síť her `zakazky/sit-her/OBSAH.md` oddíl 5 a úkoly P4, N5, V4; ROZHODNUTI „Drobnosti“ (seznam 20 jazyků, písma CJK/AR/HI/TH předat správci DS); `tokeny.css` a `komponenty.css` 1.5.1. Hvězdárna zatím nemá složku zakázky, platí seznam jazyků z ROZHODNUTI.
Náhled: `smaragd-1.6-nahled.html` (servírovat tak, aby `/design-system/` vedlo na Smaragd, např. Domov nebo `python3 -m http.server` s odkazem). Je tam 20 obrazovek Nastavení slupky, každá s `<html lang dir>` jako v sit-sdk, a přepínače 390 / 1024 px, světlý / tmavý / Studio a před / po. Tabulku na konci měří stránka sama.

## Pro Vojtu (6 řádků)

> Smaragd 1.6: aby hry vypadaly dobře ve 20 jazycích (čínština, japonština, korejština, arabština, hindština, thajština…).
> 1. **Písmo:** 11 evropských jazyků zůstává v Bricolage, 9 ostatních dostane systémové písmo telefonu, nic se nestahuje; ověřeno jen na Macu, telefony ověří kontrola snímků 20 jazyků.
> 2. **Čitelnost:** v těchto 9 jazycích bez úzkých a roztažených mezer mezi písmeny a s vyšším řádkem, velikost písma stejná.
> 3. **Arabština:** celé rozhraní se zrcadlí zprava doleva včetně šipek, vypínače a seznamu; číslice všude 0–9.
> 4. **Česky se nic nemění:** v Domově změřeno 0 rozdílů na 3 obrazovkách a v ukázce Smaragdu taky 0.
> Zapsat? a) ano *(doporučuji)* b) chci změny

---

## Přehled rozhodnutí

| ID | Problém | Ověřeno | Rozhodnutí | Co přibude |
|---|---|---|---|---|
| D14 | Bricolage (podmnožina latinka + čeština) nemá azbuku, CJK, arabštinu, dévanágarí, thajštinu ani vietnamské znaky s háčkem/rohem | v náhledu: ru 42 z 43 znaků chybí, vi 26 z 80 (ư ơ ế ậ ỷ…), zh/ja/hi/th všechny, ko 39 z 40, ar 30 z 31; 11 latinkových jazyků 0 | **přijímám** jako přepnutí tokenu `--pismo` pro 9 jazyků | 1 pravidlo v `tokeny.css` |
| D15 | Han: stejné kódy, jiné tvary v zh-Hans, zh-Hant, ja, ko | v náhledu „直骨角説“ ve 4 jazycích, ja a ko mají jiné písmo než zh jen díky `lang` | **pravidlo** (README), žádné CSS | README |
| D16 | proložení: nadpisy −0,035 em, `.oddil` +0,1 em | Chrome šířka „खेल में“ 12 px: 28,1 → 32,9 px, „ในเกม“ 32,6 → 38,6, „ゲーム内“ 46,9 → 51,7; arabštinu Chrome mezi písmeny neroztahuje (46,2 → 47,4, jen mezera mezi slovy) | **přijímám** | 1 pravidlo |
| D17 | řádek nadpisu 1,1 je nižší než kresba thajštiny | thajský h1 inkoust 1,14 em > řádek 1,10 (přetéká); thajský text 1,42 em v řádku 1,5; ar 1,07, hi 0,99, vi 1,00 těsně pod 1,1 | **přijímám**: nadpisy 1,35, thajský text 1,7, velikost beze změny | token `--radkovani-nadpis`, 3 pravidla |
| D18 | v `komponenty.css` je 13 míst s left/right, která se v RTL nezrcadlí | arabsky před: čas 41 px od šipky (má být 12), akce v záhlaví karty 243 px od kraje (má být u kraje, 17), šipka selectu vpravo přes text, Zpět ukazuje doleva, vypínač „zapnuto“ vpravo; po: 12 px, 17 px, šipka vlevo, Zpět zrcadlená | **přijímám** jako logické vlastnosti + 4 pravidla s `:dir(rtl)` | náhrady v `komponenty.css` |
| D19 | číslice a obrácené rozsahy v RTL | Intl `ar` v Chromu dává 12,840 (latn), ale CLDR a jiné prohlížeče mohou dát ١٢٬٨٤٠; Geist Mono arabsko-indické číslice nemá (pixelový test: kreslí je záložní písmo) | **přijímám**: v UI vždy `latn`, `.mono` a `.cislice b` izolované LTR | 1 pravidlo + README |
| D20 | webová písma Noto | velikost a licence níž | **odmítám teď** | nic |
| D21 | jen Studio, nebo celý Smaragd? | cs a en před a po: 45 prvků, 0 rozdílných obdélníků (390 světlý, 1024 tmavý, 390 Studio) | **celý Smaragd** | – |

Proč 1.6, a ne jen pravidlo pro Studio: změna se týká tokenů a komponent, které Studio sdílí (slupka sítě je postavená ze Smaragdu, OBSAH 3). Pravidlo jen pro Studio by znamenalo kopii komponent v sdk, tedy odchylku, kterou Smaragd nemá mít. Protože v LTR jazycích je výsledek totožný (D21), nic nestojí platit to všude.

## D14 · Písmo pro jazyky, které Bricolage nepokryje

**Problém.** `brico.woff2` je podmnožina „latinka + čeština“. Řetězec `--pismo` už dnes padá na `system-ui`, takže tofu nehrozí, ale:
- ve vietnamštině se v jednom slově střídají dvě písma („Ngôn ngữ“: ô z Bricolage, ữ ze systému), protože chybí jen část znaků;
- v ruštině, CJK, arabštině, hindštině a thajštině je písmo textu systémové, ale latinka, číslice a interpunkce v témže řádku jsou z Bricolage, s jinou výškou a tloušťkou.

**Návrh.** Jazyky, které Bricolage celé nepokryje, mají celé rozhraní v systémovém písmu. Jeden řetězec pro všech 9; konkrétní písmo podle jazyka vybere systém z `lang` (proto žádná jména CJK písem v řetězci: `"PingFang SC"` na prvním místě by japonštině vnutil čínské tvary).

```css
/* tokeny.css, za :root (D14). :lang(zh) chytí zh-Hans i zh-Hant. */
:is(:lang(zh), :lang(ja), :lang(ko), :lang(ru), :lang(ar), :lang(hi), :lang(th), :lang(vi)) {
  --pismo: system-ui, -apple-system, "Segoe UI", Roboto, "Noto Sans", sans-serif;
}
```

Co z toho na platformách vyjde, **odhad, neměřeno na iOS, Androidu a Windows** (měřeno jen Chrome na Macu; systém vybírá podle `lang`):

| Jazyk | iOS a Mac (WKWebView, Safari) | Android (WebView, Chrome) | Windows (portály v prohlížeči) |
|---|---|---|---|
| zh-Hans / zh-Hant | PingFang SC / TC | Noto Sans CJK SC / TC | Microsoft YaHei / JhengHei |
| ja | Hiragino Sans | Noto Sans CJK JP | Yu Gothic UI / Meiryo |
| ko | Apple SD Gothic Neo | Noto Sans CJK KR | Malgun Gothic |
| ru, vi | SF Pro | Roboto | Segoe UI |
| ar | SF Arabic / Geeza Pro | Noto Naskh / Sans Arabic | Segoe UI |
| hi | Kohinoor Devanagari | Noto Sans Devanagari | Nirmala UI |
| th | Thonburi / Sukhumvit | Noto Sans Thai | Leelawadee UI |

Ověřeno jen na Macu (Chrome v panelu). Android a Windows jsou ze známého chování systémů, ověří je snímky 20 jazyků v `kontroly/` (N5).
**Windows a `system-ui`:** `system-ui` je na Windows Segoe UI, které CJK nemá, takže znaky CJK jdou do záložního písma systému. Když se ten výběr řídí jazykem Windows a ne `lang` stránky, dostane japonština na čínských Windows (nebo obráceně) cizí tvary znaků, tedy přesně to, čemu má zabránit D15. Neověřeno. Když to N5 nebo snímky z Windows potvrdí, oprava je malá a v rámci 1.6: pro `zh-Hans`, `zh-Hant`, `ja` a `ko` doplnit do `--pismo` před `system-ui` jedno jméno písma Windows (Microsoft YaHei, Microsoft JhengHei, Yu Gothic UI, Malgun Gothic), každé jen pod svým `:lang()`, nikdy do společného řetězce.

**Zůstává ze Smaragdu:** barvy, tvary, ikony, znak a Geist Mono v `.cislice` (číslice jsou díky D19 vždy 0–9, takže je Geist Mono pokryje). Značka se tak drží i v jazycích bez Bricolage.
**Varianta pro vietnamštinu (nedoporučuji teď):** přidat do `brico.woff2` vietnamskou podmnožinu z původního písma (OFL, odhadem desítky KB, neměřeno). Vietnamština by pak zůstala v Bricolage. Má smysl, až bude vietnamština mezi hlavními trhy.
**Hra ve scéně (canvas):** kreslí-li hra text do canvasu, vezme `getComputedStyle(document.body).fontFamily`, ne vlastní řetězec.

## D15 · `lang` a `dir` na `<html>` povinně

Pravidlo do README (oddíl Písmo), bez CSS:
- `<html lang>` nese přesně kód ze seznamu sítě: `en, zh-Hans, zh-Hant, es, pt-BR, fr, de, ja, ko, ru, it, tr, ar, hi, id, th, vi, pl, nl, cs`. Ne `zh-CN` ani `zh`: podle `zh-Hans`/`zh-Hant` systém volí tvary znaků a D14–D17 na `lang` stojí.
- `dir="rtl"` jen pro `ar`, jinak `ltr`. Nastavuje sit-sdk (`sit.i18n.dir`, OBSAH 5), ne hra.
- Text v jiném jazyce, než je stránka (seznam jazyků v Nastavení › Jazyk), má vlastní `lang` a u arabštiny `dir="rtl"`: `<span lang="ja">日本語</span>`, `<span lang="ar" dir="rtl">العربية</span>`.
- Velká písmena (`.oddil`) se řídí `lang`: turečtina dá „OYUN İÇİ“, ne „OYUN IÇI“.

## D16 · Proložení 0 pro písma bez latinky

Záporné proložení nadpisů slepuje znaky CJK, kladné u `.oddil` (0,1 em) rozbíjí v dévanágarí čáru nad písmeny a v thajštině roztahuje shluky znamének. Proložení je v komponentách na 5 místech (h1–h3, h3, `.karta > h2`, `.oddil`, `.md th`), proto jedno pravidlo místo nových tokenů:

```css
/* komponenty.css, blok Základ, na konec (D16). Specificita (0,2,1) přebije .karta > h2 i .md th. */
:is(h1, h2, h3, .oddil, .karta > h2, .md th):is(:lang(zh), :lang(ja), :lang(ko), :lang(ar), :lang(hi), :lang(th)) { letter-spacing: 0; }
```
Ruština a vietnamština proložení nechávají (latinková a azbuková písma ho snesou). Arabštinu nechávám v seznamu, i když ji Chrome neroztahuje: Safari ani WebView jsem neměřila.

## D17 · Výška řádku, velikost a zalamování

Měřeno v náhledu (canvas `measureText`, výška kresby textu v em vs. line-height):

| | h1 před | h1 po | text před | text po |
|---|---|---|---|---|
| th | **1,14 / 1,10** | 1,11 / 1,35 | 1,42 / 1,50 | 1,36 / 1,70 |
| ar | 1,07 / 1,10 | 1,02 / 1,35 | 0,92 / 1,50 | 0,93 / 1,50 |
| hi | 0,99 / 1,10 | 0,96 / 1,35 | 1,20 / 1,50 | 1,17 / 1,50 |
| vi | 1,00 / 1,10 | 1,00 / 1,35 | 1,09 / 1,50 | 1,10 / 1,50 |
| zh, ja, ko | 0,89–0,94 / 1,10 | 0,87–0,89 / 1,35 | 0,88–0,94 / 1,50 | stejné |
| cs (pro srovnání) | 0,77 / 1,10 | beze změny | 0,95 / 1,50 | beze změny |

Thajský nadpis dnes přetéká řádek; v `.na-radek` a `.prepinac` (overflow hidden) by se znaménka ořízla. U ar, hi, vi a CJK je rezerva 0–0,2 em, takže ve dvouřádkovém nadpisu se znaménka a tahy sousedních řádků dotýkají.

```css
/* tokeny.css, do :root (D17) */
--radkovani-nadpis: 1.1;
/* tokeny.css, za :root */
:is(:lang(zh), :lang(ja), :lang(ko), :lang(ar), :lang(hi), :lang(th), :lang(vi)) { --radkovani-nadpis: 1.35; }
:lang(th) { --radkovani: 1.7; }
:lang(ko) { word-break: keep-all; }   /* korejština se láme po slovech, ne uprostřed slova */

/* komponenty.css, Základ: místo line-height: 1.1 */
h1, h2, h3 { line-height: var(--radkovani-nadpis); }
```
- **Hodnoty jsou výchozí, ne konečné.** Řádek nadpisu 1,35 a thajský text 1,7 jsou změřené jen na PingFang, Hiragino, Geeza/SF Arabic, Kohinoor a Thonburi v Chromu na Macu; Noto na Androidu a písma Windows mají jiné metriky. **Kontrola N5 (snímky 20 jazyků na skutečných telefonech) je smí změnit bez nového kola DS**: stačí zápis do změnovníku s odkazem na snímky. Nové kolo DS je potřeba jen pro nový token nebo změnu mimo `:lang()`.
- **Velikost písma se nemění** a nejmenší zůstává 12 px. Systémová písma CJK, thajštiny a dévanágarí jsou při stejné velikosti čitelná; Apple i Material u „vysokých“ písem přidávají řádek, ne velikost.
- Cena: obrazovka Nastavení v náhledu je o 6 px vyšší (CJK, ar, hi) a o 26 px vyšší (th) na 390 px. Šablona Hra nesmí rolovat, kontrola 320 × 568 (P4) to pohlídá.
- `.cislice b` (1,1) nechávám: kreslí jen číslice 0–9 (D19).

## D18 · RTL: logické vlastnosti a zrcadlení

`komponenty.css` 1.5.1 má fyzické směry na těchto místech (vše ostatní je flex, grid nebo symetrické a zrcadlí se samo, včetně `.akce-dole` `flex-end`, mřížky a panelu `.aplikace`, který v RTL přejde doprava, jak má):

| Kde | Dnes | Po (náhrada) | V LTR |
|---|---|---|---|
| `.radek > .vpravo` | `margin-left: auto` | `margin-inline-start: auto` | stejné |
| `.karta > h2 > .tlacitko` | `margin: −12px 0 −12px auto` | `margin-block: calc(-1 * var(--m-3)); margin-inline: auto 0` | stejné |
| `.odznak` | `left: calc(50% + 6px)` | `inset-inline-start: calc(50% + 6px)` | stejné |
| `.pole select` | `padding-right: 36px`, šipka `background-position: calc(100% − 18px) …` | `padding-inline-end: 36px` + `.pole select:dir(rtl) { background-position: 13px 55%, 18px 55%; }` | stejné |
| `.spinac input::after` | `left: 3px`, zapnuto `translateX(20px)` | `inset-inline-start: 3px` + `.spinac input:checked:dir(rtl)::after { transform: translateX(-20px); }` | stejné |
| `.toast > button` | `margin: −10px −8px −10px 4px` | `margin-block: -10px; margin-inline: var(--m-1) calc(-1 * var(--m-2))` | stejné |
| `.bublina` | `border-radius: 18px 18px 18px 6px` | `border-radius: 18px; border-end-start-radius: 6px` | stejné |
| `.md ul, .md ol` | `padding-left: 20px` | `padding-inline-start: 20px` | stejné |
| `.md blockquote` | `padding-left`, `border-left` | `padding-inline-start`, `border-inline-start` | stejné |
| `.md th` | `text-align: left` | `text-align: start` | stejné |
| `.md th, .md td` | `padding: 6px 8px 6px 0` | `padding-block: 6px; padding-inline: 0 var(--m-2)` | stejné |
| `.aplikace > .lista` (≥ 840) | `border-right` | `border-inline-end` | stejné |
| `details > summary::before` | „›“ + `rotate(90deg)` | + `details[open] > summary:dir(rtl)::before { transform: rotate(-90deg); }` (znak › se v RTL sám zrcadlí na ‹, otočení o +90° by ukázalo nahoru) | stejné |

Ikony: v RTL se zrcadlí **jen šipky `zpet` a `dal`**. Výslovně **ne**:
- `nakupy`: v sadě je to taška s uchem, ne vozík (ikony.svg: lichoběžník a oblouk, osově souměrná); zrcadlená by vypadala stejně. Kdyby se kreslil vozík, zrcadlí se (jede ve směru čtení).
- `dokument`: list s ohnutým rohem a dvěma stejně dlouhými řádky (x 9–15), takže neukazuje směr textu; ohnutý roh vpravo nahoře je zvyklost, ne směr čtení.
- obnovit, hotovo, hledat, upravit a ostatní: neznačí směr čtení.
```css
/* komponenty.css, blok Ikona (D18): bez nové třídy, podle odkazu do sprite */
use:is([href$="#zpet"], [href$="#dal"]):dir(rtl) { transform: scaleX(-1); transform-origin: center; }
```
**`:dir(rtl)`, ne `[dir="rtl"]` (kritik):** pravidla s `:dir()` se řídí směrem samotného prvku, takže blok s vnořeným `dir="ltr"` v arabské stránce zůstane správně. Ověřeno v náhledu: v arabské obrazovce vložený `<div dir="ltr">` má knoflík `translateX(20px)`, šipku selectu `calc(100% − 18px)`, padding 36 px vpravo, `use` bez zrcadlení a summary `rotate(90deg)`, okolní RTL komponenty `translateX(-20px)`, `13px 55%`, `matrix(-1, 0, 0, 1, 0, 0)` a `rotate(-90deg)`. Podpora: Chrome a Android WebView 120+, Safari a WKWebView **iOS 16.4+**, Firefox odedávna (`CSS.supports("selector(:dir(rtl))")` v panelu true). Na iOS 15–16.3 se 4 pravidla s `:dir()` neuplatní: logické vlastnosti fungují, ale šipka selectu, knoflík vypínače, Zpět/Dál a rozbalení zůstanou jako v LTR (nic nepřeteče, jen nejsou zrcadlené). Proto i pravidlo do README: **uvnitř RTL stránky nevnořovat `dir="ltr"` kolem komponent** (kód, číslo nebo URL do `.mono` nebo `<bdi>`, ne do obalu s `dir`). Pro appky sítě doporučuji minimum iOS 16.4 (rozhoduje Továrna v M2, ne DS).

Změřeno arabsky (390 i 1024): čas 12 px od šipky (= mezera řádku), akce 17 px od kraje karty, select `13px 55%, 18px 55%`, `use` `matrix(-1, 0, 0, 1, 0, 0)`; vypínač a rozbalení okem (zapnuto vlevo, šipka dolů).
Neřeším: `.kostra` (animace jde v RTL „zpátky“, jen dekor) a segmentový blok pro dva displeje v RTL (neověřeno, žádný produkt ho v RTL nepotřebuje). `.scena` má `env(safe-area-inset-left/right)` správně fyzicky.
**Hra ve scéně** se nezrcadlí (OBSAH 5: „tah zrcadlit ne, texty ano“), HUD v rozích ano: rohy přes `inset-inline-start/end`.

## D19 · Čísla

- **Číslice v rozhraní vždy 0–9 (`latn`), ve všech jazycích.** `sit.i18n.number` a formát času volají `Intl.NumberFormat(lang, { numberingSystem: "latn" })`. Důvod: skóre a rekordy jsou v Geist Mono, který arabsko-indické číslice nemá, a výchozí číslice pro `ar` se mezi prohlížeči a verzemi CLDR liší (Chrome v panelu dal 12,840). Hindština a thajština mají výchozí `latn` už teď.
- Oddělovače a desetinná čárka/tečka podle jazyka (Intl): en 12,840, de 12.840, fr 12 840. Dnešní pravidla „Formát čísel“ v README platí pro češtinu.
- Kódy, skóre a rozsahy se v RTL nepřehazují:
```css
/* komponenty.css (D19): .mono (kódy, sloupce čísel) a velká čísla vždy zleva doprava, izolovaně od okolního textu */
.mono, .cislice b { direction: ltr; unicode-bidi: isolate; }
```
  Číslo v běžném větě (Intl) izolaci nepotřebuje; rozsah nebo kód v textu obal `<bdi>` nebo `.mono`.

## D20 · Webová písma Noto (nedoporučuji teď)

- **Licence:** Noto Sans (CJK, Arabic, Devanagari, Thai) je SIL OFL 1.1 jako Bricolage, servírovat sami by šlo.
- **Velikost:** Noto Sans CJK je řádově jednotky MB na jednu tloušťku a jazyk (Google ho proto dělí na desítky kousků podle `unicode-range`); arabské, dévanágarí a thajské Noto jsou řádově desítky až nízké stovky KB. Přesné velikosti jsem neměřila (nic jsem nestahovala).
- **Proč ne:** všechny cílové systémy (iOS, Android, Windows, macOS) tato písma mají a vyberou je podle `lang` (D14, D15). Webové písmo by zvětšilo hru na portálech a appky (portály hlídají velikost a dobu načtení) a samostatný soubor Smaragdu nesmí nic načítat zvenku.
- **Kdy se vrátit:** kontrola v `kontroly/` (render do canvasu a porovnání s tofu, OBSAH 5) najde chybějící glyf na podporované platformě. Pak jen to jedno písmo a jen podmnožinu znaků z `texty/<jazyk>.json`.

## D21 · Rozsah a dopad

- **Platí pro celý Smaragd.** Všechna nová pravidla jsou vázaná na `:lang()` nebo `:dir(rtl)` a logické vlastnosti dávají v LTR stejný výsledek. Změřeno (ne „ani pixel“, jen to, co jde změřit):
  - **v Domově změřeno 0 rozdílů na 3 obrazovkách (1 248 prvků)**: Přehled, Nákupy, Soutěže (kritik, ostrý Domov 390 px, obdélník, písmo, řádek, proložení, transform, direction);
  - **ukázka Smaragdu** (`ukazka.html`, 564 prvků, 390 i 1024 px, animace vypnuté): **0 rozdílů** včetně pseudoprvků (`::before`, `::after` left/right/transform), `background-position`, padding, margin a zaoblení. Je v ní vypínač (2), select (1), odznak, `.pole-akce` a `.pruh`, které na obrazovkách Domova chybí. LTR knoflík po: `left 3px`, zapnuto `translateX(20px)` jako dnes. Tatáž ukázka s `dir="rtl"`: zapnutý knoflík vlevo, vypnutý vpravo (`right 3px`), šipka selectu vlevo (`13px 55%, 18px 55%`), plus u pole vlevo, odznak u ikony vlevo, pruhy se plní zprava (okem i výpočtem);
  - náhled 1.6: cs i en, 45 prvků, 0 rozdílných obdélníků na 390 světlý, 1024 tmavý a 390 Studio.
- **Domov, artefakty, dokumenty:** beze změny (česky). Nic nepřegenerovávat kromě `ukazka-samostatna.html` (verze v hlavičce).
- **Studio / Síť her:** sit-sdk nastaví `lang` a `dir` (D15) a čísla `latn` (D19); hra nic dalšího nedělá. Hvězdárna kreslí text v canvasu písmem z D14.
- **Tokeny pro platformy:** zatím se negenerují (Swift/Kotlin). Nativní SwiftUI a Compose dělají D14 a D18 samy (systémové písmo podle jazyka, `layoutDirection`); do generátoru až vznikne jen `--radkovani-nadpis`.
- **Kontrasty:** barvy se nemění, kontrola 4,5 : 1 a 3 : 1 platí beze změny.
- **Kompatibilita:** logické vlastnosti a `:is()` Safari/iOS 14.1+ a 15 (`border-end-start-radius`), Chrome/Android WebView 89+; `:lang()` s prefixem (`zh` chytí `zh-Hans`) všude. Capacitor appky cílí na iOS 15+ a aktuální WebView, portály na aktuální prohlížeče. Na starším iOS se D18 neuplatní (zůstane LTR rozložení), nic se nerozbije.

## Celé CSS návrhu 1.6

```css
/* ===== tokeny.css ===== */
/* do :root */
  --radkovani-nadpis: 1.1;   /* nadpisy; vyšší pro vysoká písma (D17) */

/* za :root */
/* 1.6 (D14): jazyky, které Bricolage celé nepokryje, mají celé rozhraní v systémovém písmu; konkrétní písmo vybere systém podle lang */
:is(:lang(zh), :lang(ja), :lang(ko), :lang(ru), :lang(ar), :lang(hi), :lang(th), :lang(vi)) {
  --pismo: system-ui, -apple-system, "Segoe UI", Roboto, "Noto Sans", sans-serif;
}
/* 1.6 (D17): vyšší řádek pro vysoká písma, velikost beze změny; korejština se láme po slovech */
:is(:lang(zh), :lang(ja), :lang(ko), :lang(ar), :lang(hi), :lang(th), :lang(vi)) { --radkovani-nadpis: 1.35; }
:lang(th) { --radkovani: 1.7; }
:lang(ko) { word-break: keep-all; }

/* ===== komponenty.css ===== */
/* Základ: line-height 1.1 → token (D17) */
h1, h2, h3 { font-weight: var(--vaha-nadpis); letter-spacing: var(--prolozeni-nadpis); line-height: var(--radkovani-nadpis); margin: 0; }
/* 1.6 (D16): proložení 0 pro písma bez latinky */
:is(h1, h2, h3, .oddil, .karta > h2, .md th):is(:lang(zh), :lang(ja), :lang(ko), :lang(ar), :lang(hi), :lang(th)) { letter-spacing: 0; }

/* D18: náhrady na místě (tabulka výš) */
.radek > .vpravo { margin-inline-start: auto; }
.odznak { … inset-inline-start: calc(50% + 6px); … }                       /* místo left */
.pole select { … padding-inline-end: 36px; }                               /* místo padding-right */
.pole select:dir(rtl) { background-position: 13px 55%, 18px 55%; }
.spinac input::after { … inset-inline-start: 3px; … }                      /* místo left */
.spinac input:checked:dir(rtl)::after { transform: translateX(-20px); }
.toast > button { … margin-block: -10px; margin-inline: var(--m-1) calc(-1 * var(--m-2)); … }
.bublina { … border-radius: 18px; border-end-start-radius: 6px; … }
.md ul, .md ol { margin: var(--m-1) 0; padding-inline-start: 20px; }
.md blockquote { margin: var(--m-2) 0; padding-inline-start: var(--m-3); border-inline-start: 3px solid var(--srst-svetla); color: var(--slabe); }
.md th { text-align: start; … }
.md th, .md td { padding-block: 6px; padding-inline: 0 var(--m-2); … }
.aplikace > .lista { … border-inline-end: var(--linka-sila) solid var(--linka); }   /* ≥ 840, místo border-right */
.karta > h2 > .tlacitko { position: relative; margin-block: calc(-1 * var(--m-3)); margin-inline: auto 0; padding: 0 var(--m-3); font-size: var(--vel-s); letter-spacing: 0; }
details[open] > summary:dir(rtl)::before { transform: rotate(-90deg); }
use:is([href$="#zpet"], [href$="#dal"]):dir(rtl) { transform: scaleX(-1); transform-origin: center; }

/* 1.6 (D19): kódy a velká čísla vždy zleva doprava, izolovaně */
.mono, .cislice b { direction: ltr; unicode-bidi: isolate; }
```
`…` = zbytek dnešního pravidla beze změny. V náhledu je tatáž sada v testovací podobě (staré fyzické hodnoty se tam nulují, protože soubory Smaragdu měnit nesmím).

## README po OK (návrh textu)

- Písmo: odrážka „**Jiné jazyky** (od 1.6): Bricolage pro latinkové jazyky, které celé pokryje (en, es, pt-BR, fr, de, it, tr, id, pl, nl, cs). zh, ja, ko, ru, ar, hi, th, vi mají celé rozhraní v systémovém písmu, nic se nestahuje. `<html lang dir>` je povinné (kódy sítě), text v jiném jazyce má vlastní `lang`. Číslice vždy 0–9.“
- Přístupnost a technika: „Směr: komponenty používají logické vlastnosti (`inline-start/end`), nikdy `left/right` pro obsah; co logickou vlastnost nemá, řeší `:dir(rtl)` (iOS 16.4+). Uvnitř RTL stránky nevnořovat `dir="ltr"` kolem komponent, kód nebo číslo dát do `.mono` nebo `<bdi>`. V RTL se zrcadlí jen šipky `zpet` a `dal` (`nakupy` a `dokument` ne).“
- Písmo: „Řádkování jazyků (`--radkovani-nadpis`, thajský text) jsou výchozí hodnoty; kontrola N5 je smí upravit bez nového kola DS, se zápisem do změnovníku.“
- Změnovník: `1.6 · datum · schválil Vojta · D14–D21 …`

## Jak jsem ověřovala

- Náhled `smaragd-1.6-nahled.html` v panelu prohlížeče (Chromium na macOS, vlastní záložka, emulace beze změny, na konci zavřená), stránka servírovaná dočasným lokálním serverem s odkazem na Smaragd.
- 390 světlý před i po a 1024 tmavý po: 20 obrazovek, vodorovné přetečení 0 ve všech jazycích; 390 Studio po prohlédnuto okem a porovnáno cs/en (0 rozdílů).
- Pokrytí Bricolage: šířka znaku s Bricolage proti 8 záložním písmům (latinka, CJK, arabské, dévanágarí, thajské); znak „chybí“, když se šířka shoduje aspoň u 4 z 8. Geist Mono a arabsko-indické číslice: pixelové porovnání (kresba = Courier New, tedy záložní).
- 18. 12. po kritikovi: `:dir(rtl)` v náhledu přepnuté a přeměřené (vnořené `dir="ltr"`), ukázka Smaragdu před a po v LTR (390, 1024) a v RTL (390).
- Neověřeno: Safari/iOS, Android WebView a Windows (písma a chování `letter-spacing` v arabštině), dlouhé texty na 320 × 568 (úkol `kontroly/`).

## Kritik

Kritik, 18. 12. 2026. **Rozhodnutí jednou větou:** Smaragd dostane pravidla vázaná na `lang` a `dir` (písmo, proložení, řádek, RTL, číslice), která v latinkových jazycích nic nemění, a proto platí všude.
1. **D21 drží, ale „ani pixel“ je silnější, než co je změřeno.** Ostrý Domov, iframe 390 px, celá sada 1.6 vložená jen do stránky: Přehled, Nákupy, Soutěže (details otevřené), 1 248 prvků, **0 rozdílů** (obdélník, písmo, řádek, proložení, transform, direction); kontrolní pravidlo detektor chytil (1 až 8 rozdílů). Na těch obrazovkách ale není vypínač, select, odznak, `.mono` ani `.cislice` a pseudoprvky (`::after`, šipka selectu) obdélníky neměří. Úprava: v textu „v Domově změřeno 0 rozdílů na 3 obrazovkách“, ne „ani pixel“; vypínač a select ověřit v ukázce Smaragdu.
2. **D18: tabulka 13 míst je úplná** (grep `left|right|translate|rotate` v komponenty.css 1.5.1: `.lista` left 0/right 0 a toast `left:50%` + `translate(-50%)` jsou symetrické, `.ukol` fajfka a `tocit` v Domově se nezrcadlí správně). Animace: jen `.kostra` (přiznaná) a přechod vypínače, který zrcadlí D18 sám. Dvě díry: (a) `[dir="rtl"] …` platí i uvnitř vnořeného `dir="ltr"` (LTR blok v arabské stránce): knoflík vypínače vyjede z dráhy, šipka selectu leží přes text. Když se to stane, pak je to tichá chyba. Úprava: `:dir(rtl)` (Safari 16.4+, Chrome 120+), nebo aspoň věta do README „uvnitř RTL stránky nevnořovat `dir="ltr"` kolem komponent“. (b) Ikony: kromě `zpet`/`dal` rozhodnout výslovně i `nakupy` (vozík; Apple ho v RTL zrcadlí) a `dokument` (řádky textu); teď to vypadá jako opomenutí.
3. **D14/D17: riziko je popsané jen v „Neověřeno“, tabulka platforem vypadá jako fakt.** Když se na Windows `system-ui` řídí jazykem systému, ne `lang`, pak japonština na čínských Windows (nebo obráceně) dostane cizí tvary znaků, tedy přesně to, co má D15 zabránit. Řádek th 1,7 a nadpisy 1,35 jsou změřené jen na Thonburi/PingFang v Chromu na Macu; Noto Sans Thai na Androidu má jiné metriky. Úprava: nad tabulku D14 „odhad, neměřeno“, do bodu 1 a 4 pro Vojtu „ověřeno jen na Macu, telefony ověří kontrola N5“; D17 brát jako výchozí hodnotu, kterou N5 smí změnit bez nového kola DS.
4. **Shrnutí pro Vojtu** je srozumitelné bez CSS, ale 8 bodů po jednom pro rozhodnutí, která má jednu odpověď, je zbytečně dlouhé. Kratší verze (6 řádků) je ve zprávě vedoucímu.
**Verdikt: pustit s úpravou** (formulace D21, `:dir(rtl)` nebo pravidlo do README, výslovně ikony vozík a dokument, „neměřeno na iOS/Androidu/Windows“ v D14 a ve shrnutí).

**Zapracováno (správce DS, 18. 12.):** 1 D21 přeformulováno + ukázka Smaragdu 0 rozdílů (564 prvků, vč. pseudoprvků) a RTL vypínač/select ověřené · 2 `:dir(rtl)` místo `[dir="rtl"]`, přeměřeno s vnořeným `dir="ltr"`, iOS 16.4+ a pravidlo do README; `nakupy` (taška, souměrná) a `dokument` se nezrcadlí · 3 „odhad, neměřeno“ nad tabulkou D14, poznámka k Windows `system-ui`, D17 výchozí hodnoty měnitelné kontrolou N5 · 4 shrnutí zkrácené na 6 řádků (verzi kritika ze zprávy vedoucímu jsem neviděla, napsala jsem ji podle jeho bodů).
