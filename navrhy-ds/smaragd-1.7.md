# Návrh · Smaragd 1.7 · odchylky Mirasky (D22–D23)

Správce DS, 18. 12. 2026. Stav: **návrh k OK, nic se nemění** (CLAUDE.md Minie, pravidlo 12). Soubory Smaragdu jsem neměnila.
Podklad: `zakazky/hvezdarna/DETAIL.md` oddíl 7 (O-mirasky-1, 2, 4, 5, 6, 7, 10, 11), SMER.md (kritik B2 k O-3, O-8, O-9), ROZHODNUTI.md (realistická obloha 18. 12., UI zůstává ve Smaragdu), náčrty `navrhy/smer-c/`, `navrhy/spolecne/ram.css` a `ikony-navrh.svg`, `generuj.py` (STYL_C). Pro srovnání Catlight (SMER O1–O5, ROZHODNUTI) a Síť her OBSAH (slupka, ř. 104–113). Smaragd 1.6.
Náhled: `smaragd-1.7-nahled.html` (kopie v Domově: `/projekty/tovarna/smaragd-1.7/`). Přepínače 320 / 390 / 720 / 1024 px, světlý / tmavý / Studio a cs / ar (RTL). Každý náhled měří sám sebe, dole je tabulka.

## Pro Vojtu (5 řádků)

> Smaragd 1.7 a výjimky pro Mirasky.
> 1. **Tři nové ikony:** menu (tři čárky), profil a hvězda. Chtějí je obě hry (Mirasky a Catlight) a profil bude mít každá hra sítě. Catlight tím dostane i ikonu pauzy (je to totéž menu).
> 2. **Oprava:** list, který vyjede zespodu, dnes na rozložené skládačce vede přes ohyb. Nově bude v pravé půlce. Na telefonu a počítači se nic nemění.
> 3. **Jen pro Mirasky (Smaragd se nemění):** vlastní tmavé barvy nebe, start rovnou ve hře bez úvodní obrazovky, výsledek bez rekordu, list nad mapou bez ztmavení a minimapa v rohu.
> 4. **Odmítám:** obrázková mřížka 2 × 2 v „Jak hrát“, stačí 4 řádky s malým obrázkem.

---

## Verdikty ke všem odchylkám

| ID | Odchylka | Verdikt | Řešení | Proč |
|---|---|---|---|---|
| O-1 | paleta scény `--mir-*` (6 hex v `ram.css`) | **(b) jen Mirasky** | barvy patří scéně, ne rozhraní; podmínky níž | README už dovoluje „hry si ve scéně kreslí vlastní svět“. Nový token Smaragdu by nikdo jiný nepoužil. |
| O-2 | bez úvodní obrazovky, Jak hrát v menu | **(b) jen Mirasky** | Smaragd beze změny | potřeba jen u jedné hry (idle, první tah do 10 s). Šablonu Hra měnit, až o to požádá druhá hra. |
| O-4 | výsledek bez rekordu a Hrát znovu | **(b) jen Mirasky** | `.cislice` zůstává, rekord a Hrát znovu ne | návštěva nemá kola ani skóre, rekord by nic neznamenal. Jedna hra = výjimka, ne pravidlo. |
| O-5 | `.list-pozadi.nad-scenou` bez zatemnění; panel ≤ 400 na ≥ 600 px | **(b)** modifikátor a panel jen v Mirasky; **(c) D23** pro list na střední šířce | D23 níž | Při posuzování O-5 jsem našla chybu Smaragdu: `.list` 560 px na střední vede přes střed okna (720: x 80–640, střed 360), tedy proti pravidlu 1.4. To je oprava pro všechny, ne odchylka. List bez zatemnění potřebuje jen scéna Mirasky. |
| O-6 | ikony `menu`, `profil`, `hvezda` | **(c) D22** | do `ikony.svg` | každá je potřeba aspoň na 2 místech (tabulka D22) |
| O-7 | minimapa 56 px v HUD | **(b) jen Mirasky** | žádná komponenta; kreslí ji hra jako kus scény | je to obraz scény v rohu HUD, ne prvek UI. Pravidla HUD (nejvýš 3 údaje, dotyk ≥ 44) splňuje. |
| O-10 | zástupci dialogů UMP a ATT jako `.karta` | **(b) jen v náčrtu** | ve stavbě nic, dialogy kreslí Google a Apple | potvrzuji: náš je jen text `NSUserTrackingUsageDescription` (a název a ikona appky ve zprávě UMP, pokud je AdMob nastavuje). `.system` ani zástupci do appky nejdou. |
| O-11 | `.jak-hrat` mřížka 2 × 2 s canvasy | **(a) odmítám** | 4 × `.radek`, na začátku řádku náhled scény 88 × 64 a vedle text | řádky ve 20 jazycích a v RTL fungují samy. Mřížka má na 320 px sloupce kolem 138 px a popisek 14 px, takže delší překlady se lámou do více řádků (neměřeno, náčrt má jen cs). Obrázky zůstávají, jen v řádcích. |
| O-3, O-8, O-9 | – | nejsou odchylky | podle kritika B2 (`.tlacitko` + slabý řádek, výjimka 1.5.1, `.dlazdice`) | souhlasím |

Výjimky (b) taky potřebují Vojtovo OK (pravidlo 12), proto jsou v otázce na konci. Smaragd ani README se jimi nemění; zapíšou se do ROZHODNUTI Hvězdárny.

## D22 · Ikony `menu`, `profil`, `hvezda` (přijímám)

| Ikona | Kde je potřeba (aspoň 2 místa) | Proč ji nenahradí text nebo stávající ikona |
|---|---|---|
| `menu` | Mirasky: tlačítko Menu v HUD každé scény · Catlight: O4 `pauza` (menu a pauza jsou v šabloně Hra totéž: „menu a pauza: nejvýš 4 volby“) | v HUD je místo na 1 tlačítko 44 × 44; slovo „Menu“ má 75 px a ve 20 jazycích se mění. `nastaveni` znamená Nastavení, které je v menu jako volba (pravidlo „dvě věci nesdílí ikonu“). |
| `profil` | Síť her: úvod každé hry nese „nejvýš 2 ikonové akce v rozích (Nastavení, Profil)“ (OBSAH ř. 113) · Mirasky: řádek Profil v menu | ikonová akce bez ikony nejde; `kocka` je Minie (README: znak není osoba) a `.osoba` jsou iniciály V/A |
| `hvezda` | Catlight: O5 hodnocení „2 ze 3 hvězd“ · Mirasky: prázdný obrázek profilu, hvězdy ve hře | sada nic hvězdného nemá; `soutez` je dárek |

**Kresba** (mřížka 24, tah 2, kulaté konce, jen `stroke`, jako zbytek sady; změřeno `getBBox` v náhledu):
- `menu` x 4–20, y 7–17: tři stejné čáry, stejná délka jako `nastaveni` (4–20). Od `nastaveni` se liší třetí čárou a chybějícími kolečky; vedle sebe jsou v náhledu rozlišitelné i na 20 px.
- `profil` x 4,5–19,5, y 4,5–20: hlava r 4 a ramena obloukem.
- `hvezda` x 3,5–20,5, y 3,5–19,5: pěticípá, souměrná, zavřená cesta s kulatými rohy.

Ikony se v RTL **nezrcadlí** (všechny tři jsou souměrné). Kontrast se nemění, ikona má `currentColor` (v HUD Studia 14,0 : 1, potřeba 3 : 1).
**Catlight:** O4 `pauza` tím odmítám jako samostatnou ikonu, menu ji nahradí. O5 se tím vyřeší jen z poloviny, ikona `zamek` zůstává otevřená a dnes ji nenavrhuji: Catlight ji zatím řeší textem „Zamčeno“ a Mirasky ji nepotřebuje.
**Mirasky v náčrtech A a B** odkazuje i na `dalekohled`, který v `ikony-navrh.svg` není. Směr C ho nepoužívá (Dalekohled je slovem, kritik B2), proto ho nenavrhuji.

## D23 · List zespodu na střední šířce (oprava 1.4)

**Problém.** README 1.4: „Na střední nesmí přes střed okna vést text ani ovládání.“ `.list` má `max-width: 560px` a `.list-pozadi` ho centruje, takže na 600–839 px vede list vždy přes střed. Změřeno v náhledu na 720 px: list x 80–640, střed 360. Týká se Domova (list Soutěží a „Všechny“) i her.
**Návrh.** Na střední šířce stojí list v koncovém sloupci mřížky (vpravo, v RTL vlevo), zarovnaný se sloupcem karet. Zatemnění zůstává přes celé okno (přes ohyb smí pozadí).

```css
/* komponenty.css, blok List zespodu (1.7, D23; oprava 1.4): na střední v koncovém sloupci mřížky, přes střed nic */
@media (min-width: 600px) and (max-width: 839px) {
  .list-pozadi { padding-inline: calc(50% + var(--mezera-mrizky) / 2) var(--okraj); }
}
```

Změřeno v náhledu (Domov, 2 karty v `.mrizka` + otevřený list):

| Okno | Před | Po |
|---|---|---|
| 320, 390 | list přes celou šířku | beze změny |
| 720 LTR (světlý, tmavý, Studio) | x 80–640 (560 px), přes střed | **x 368–696 (328 px)** = koncový sloupec mřížky 368–696, přes střed ne |
| 720 RTL (ar) | x 80–640, přes střed | **x 24–352** = koncový sloupec v RTL 24–352, přes střed ne |
| 1024 | x 232–792 (560 px) | beze změny |

- Na 600 px bude list široký 268 px. To je pořád víc než 4 tlačítka v menu potřebují, ale méně než telefon. Delší obsah se roluje uvnitř listu jako dnes (`max-height: 88vh`).
- **Mirasky:** jeho vlastní pravidla (`ram.css` a STYL_C: na střední `padding-inline-start: calc(50% + var(--okraj))`, panel se zaoblením) jsou později v kaskádě a dál platí. Pravidlo pro střední šířku může po 1.7 smazat a nechat si jen plovoucí panel ≤ 400 (výjimka b).
- **Domov:** list Soutěží a „Všechny“ na rozložené skládačce a na iPadu na výšku vyjede vpravo nad pravým sloupcem. Obsah listu je stejný jako na telefonu. Kód Domova se nemění.

## Výjimky jen pro Mirasky (b): podmínky

- **O-1 paleta scény.** Proměnné se jmenují `--mir-*` a jsou definované na `.scena` (ne na `:root`, aby nevypadaly jako tokeny Smaragdu). Používají se jen pro podklad scény a kreslení v canvasu, nikdy pro text, tlačítka, karty ani listy. Text na nebi (HUD, `.napoveda`, Dobrou noc) má ≥ 4,5 : 1 proti tomu, co je pod ním. Spočítáno: `--text` a `--slabe` na `--mir-nebe`, `-obzor`, `-mapa`, `-mrak` a `-prach` 6,7–16,1 : 1 (vyhoví), **na `--mir-mlhovina` #5F8CFF jen 1,3–2,5 : 1**, takže text nesmí ležet přes mlhovinu ani přes jasnou Mléčnou dráhu (hra ho tam neposouvá, nebo pod něj kreslí ztmavení). K1 v `kontroly/kontrola.py` je nástroj Továrny: výjimku pro blok `.scena { --<hra>-… }` rozhodne vedoucí, Smaragd ji nepotřebuje.
- **O-2 bez úvodu.** Jak hrát je v menu, ikona a název appky jsou na systémové spouštěcí obrazovce (znak větve Studio). Pozor, Síť her OBSAH ř. 104–113 počítá s úvodem, který nese Nastavení a Profil v rozích. U Mirasky jsou v menu. To je věc smlouvy slupky, ne Smaragdu, a předávám ji vedoucí.
- **O-4 výsledek.** Čísla v `.cislice`, hlavní akce „Dobrou noc“, bez rekordu a „Hrát znovu“.
- **O-5 list nad scénou.** `.list-pozadi.nad-scenou` (průhledné pozadí, `pointer-events` jen na listu) a panel ≤ 400 u konce řádku na ≥ 600 px zůstávají v CSS hry. List je nemodální, proto `role="region"` (jako na Mapě), ne `role="dialog"` (Výsledek to má teď špatně). Menu a Jak hrát zůstávají modální se zatemněním.
- **O-7 minimapa.** Počítá se jako 1 ze 3 údajů HUD, odkaz má `aria-label` „Mapa tvé oblohy“, dotyk 56 ≥ 44, focus je obrys Smaragdu, s Omezit pohyb se nehýbe. Kreslí ji `obloha.js`, Smaragd nedává rámeček ani barvy.
- **O-10.** Zástupci UMP a ATT existují jen v náčrtu.

## O-11 odmítnuto (a): Jak hrát jako 4 řádky

```html
<div class="radek"><canvas class="nahled-sceny" aria-hidden="true"></canvas><span>Spoj hvězdy jedním tahem.</span></div>
<!-- × 4; .nahled-sceny { width: 88px; height: 64px; flex: none; border-radius: var(--zaobleni-m); } v CSS hry -->
```
Řádky dělá `.radek` (mezera, logické vlastnosti, RTL), text je ve velikosti textu, ne 14 px, a delší překlad se zalomí vedle obrázku. Náhled scény kreslí hra jako dnes. Výška vyjde zhruba stejně jako u mřížky (odhad 4 × ~80 px proti 2 × 112 px + popisky, neměřeno).

## Celé CSS a SVG návrhu 1.7

```css
/* ===== komponenty.css, blok List zespodu (D23) ===== */
@media (min-width: 600px) and (max-width: 839px) {
  .list-pozadi { padding-inline: calc(50% + var(--mezera-mrizky) / 2) var(--okraj); }
}
```
```svg
<!-- ikony.svg, na konec sady (D22) -->
<symbol id="menu" viewBox="0 0 24 24"><path d="M4 7h16M4 12h16M4 17h16"/></symbol>
<symbol id="profil" viewBox="0 0 24 24"><circle cx="12" cy="8.5" r="4"/><path d="M4.5 20c1.2-3.6 4-5.5 7.5-5.5s6.3 1.9 7.5 5.5"/></symbol>
<symbol id="hvezda" viewBox="0 0 24 24"><path d="M12 3.5l2.4 5.6 6.1.5-4.6 4 1.4 5.9L12 16.4l-5.3 3.1 1.4-5.9-4.6-4 6.1-.5z"/></symbol>
```
Žádný nový token, žádný `color-mix()`, nic existujícího se nepřepisuje.

## README po OK (návrh textu)

- Ikony: sada „… offline, rodokmen, **menu, profil, hvezda**“ (33). Do odrážky o zrcadlení: „menu, profil, hvezda jsou souměrné, nezrcadlí se.“
- Navigace, odrážka o listu: „**List zespodu na střední šířce** (od 1.7) stojí v koncovém sloupci mřížky, přes střed okna nevede.“
- Komponenty: „1.7: ikony `menu`, `profil`, `hvezda` · `.list` na střední v koncovém sloupci (oprava 1.4).“
- Změnovník: `1.7 · datum · schválil Vojta · ikony menu, profil, hvezda (D22); list na střední v koncovém sloupci (D23, oprava 1.4)`.
- Přegenerovat `ukazka-samostatna.html`. Tokeny pro platformy beze změny.

## Dopad a kompatibilita

- **Domov:** D23 posune list na 600–839 px (viz D23), jinak nic. Ikony jsou nové, nic nepřepisují.
- **Artefakty a dokumenty:** list na střední šířce jako Domov, ikony k dispozici.
- **Studio:** Mirasky (D22 i D23 použije), Catlight (může použít `menu` místo slova Pauza a `hvezda` pro hodnocení, nemusí), slupka sítě (`profil` v rohu úvodu).
- **Kontrasty:** barvy se nemění. Ikony jsou `currentColor`, tedy stejné jako dnešní ikony.
- **Kompatibilita:** `padding-inline` a `calc()` s proměnnou v Safari/iOS 14.1+ a Chrome 87+, stejné minimum jako 1.6.

## Jak jsem ověřovala

- Náhled `smaragd-1.7-nahled.html` servírovaný Domovem (`127.0.0.1:8765/projekty/tovarna/smaragd-1.7/`) v panelu prohlížeče (Chromium, macOS). Měřeno skriptem ve všech kombinacích: 320, 720 a 1024 px × světlý a tmavý × LTR a RTL, na 720 navíc Studio. Výsledky jsou v tabulce D23 a pod náhledem D22 (tlačítko menu 44 × 44, řádek Profil 44 px, kresby v mřížce).
- Kontrasty palety O-1 počítané vzorcem WCAG z hex hodnot.
- Domov jsem jen četla (`app.js`: list Soutěží, „Všechny“), ostrý Domov s pravidlem D23 jsem neměřila, protože v náhledu je stejná struktura (`.aplikace` + `.mrizka` + `.list-pozadi`).
- Neověřeno: skutečná skládačka a pant (emulátor), iOS Safari, vzhled ikon na 1× displeji.

## Kritik

Shrnutí: 3 ikony do sady, list na 600–839 px do koncového sloupce, 5 výjimek jen v Mirasky, O-11 odmítnuto.
1. **D23 je na 600 px užší než nejmenší telefon.** List 268 px (obsah ~236) proti 320 (288), na kterých je Domov ověřený. Když se otevře list Soutěže s e-mailem (`.radek` Komu / Předmět / Odpověď vedle sebe, dlouhá adresa), pak se stlačí víc než kdekoli jinde a nikdo to neviděl. Ověřit: skutečný list Soutěže (nejdelší adresa a odpověď) a „Všechny“ na 600 a 720 px. Když 600 neobstojí: koncový sloupec až od šířky, kde list má ≥ 320, pod ní celá šířka jako zapsaná výjimka 1.4.
2. **„Na telefonu se nic nemění“ neplatí.** Telefon na šířku (SE 667, mini 812, Android ~800) je střední: list Domova i Jak hrát v Catlightu (`hra.js` ř. 1337, `.list` 400) tam vyjede do pravé půlky. Totéž iPad na výšku, který v 5 řádcích pro Vojtu chybí. Opravit bod 2 a změřit 667 × 375.
3. **`hvezda` nemá druhé skutečné použití.** Catlight „2 ze 3“ potřebuje získanou a nezískanou hvězdu, sada je jen `stroke`, plný stav chybí; hvězdy v Mirasky kreslí canvas. Buď navrhnout plný stav (`fill: currentColor`), nebo `hvezda` odložit do 2. použití. `menu` a `profil` obstojí ve 20 jazycích i v RTL (bez textu, souměrné), `menu` se od `nastaveni` liší.
Drobnosti: Catlight má Pauzu na střední vlevo (`hra.css` ř. 63, fyzické `padding-left`) a Jak hrát nově vpravo, v jedné hře dvě strany. Na 721–839 px u obrazovek se stropem 720 list nesedí na sloupec (na 800: konec 776 proti 736). `.list-pozadi.stred` D23 nepřebije (vyšší specifičnost); Mirasky nově dostane `padding-inline-end`.
Otázka pro Vojtu: volba a) svazuje 1.7 s 5 výjimkami a schvaluje O-2, i když spor se slupkou Sítě her (úvod s Profilem) je otevřený u vedoucí. Rozdělit na ikony / list na střední (s 268 px a telefonem na šířku) / výjimky Mirasky, c) „chci změny“ nahradit konkrétní volbou (např. D23 odložit).
**Verdikt: pustit s úpravou** – změřit list Soutěží na 600 a 667 × 375, opravit bod 2 pro Vojtu, rozhodnout plnou hvězdu nebo ji odložit, rozdělit otázku.

## Otázka pro Vojtu

Smaragd 1.7 (3 ikony menu, profil a hvězda + list na rozložené skládačce v pravé půlce) a výjimky jen pro Mirasky (barvy nebe, start bez úvodu, výsledek bez rekordu, list nad mapou bez ztmavení, minimapa), Jak hrát jako 4 řádky: a) ano všechno *(doporučuji)* · b) jen výjimky Mirasky, 1.7 ne · c) chci změny
