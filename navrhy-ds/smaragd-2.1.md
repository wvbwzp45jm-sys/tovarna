# Návrh · Smaragd 2.1 · odchylky Mirasky O-12 až O-15 (D31–D32)

Správce DS, 18. 12. 2026. Stav: **návrh k OK, nic se nemění** (CLAUDE.md Minie, pravidlo 12). Soubory Smaragdu jsem neměnila.
**Název souboru:** zadání chtělo `smaragd-1.8.md`, ale ten už existuje (Vzdušný a D24–D27) a Smaragd je teď 2.0 Sklo. Další verze je proto 2.1.
Podklad: `zakazky/hvezdarna/DETAIL.md` oddíly 11.1, 11.2, 11.7 a 11.8 (tovarna 419ed02), náčrty `navrhy/smer-c/mapa-pohled.html`, `tah-pohled.html`, `karta.html`, `spolecne/ikony-navrh.svg`, `generuj.py` (styly `.pohled` a `.foto`), Smaragd 2.0 (README, oddíl Sklo S1–S10, výjimka 64 px 1.5.1), Dějiny domu (`dum-puchlovice/web`, `Gallery.astro`) a Rodokmen (`dist-domov`) jako další místa s obrázkem a popiskem.
Náhled: `smaragd-2.1-nahled.html` (kopie v Domově: `/projekty/tovarna/smaragd-2.1/`). Přepínače 320 / 390 / 720 px, světlý / tmavý / Studio a cs / ar (RTL). Náhled měří sám sebe.

## Pro Vojtu (4 řádky)

> Smaragd 2.1 a výjimky pro Mirasky, tři otázky.
> 1. **Ikona minus** jako dvojče k plus (přiblížit a oddálit). Kompas „sever“ zůstane jen ve hře.
> 2. **Obrázek s popiskem a kreditem:** fotka nebo sken, pod ním název, věta a od koho je (licence to chce). Potřebuje ho karta souhvězdí, Dějiny domu a Rodokmen.
> 3. **Jen pro Mirasky:** sloupec kulatých tlačítek +, − a sever 64 px na nebi a mapě (ze skla jako zbytek 2.0) a obrázek souhvězdí v kartě kreslený hrou.

---

## Verdikty

| ID | Odchylka | Verdikt | Řešení | Proč |
|---|---|---|---|---|
| O-12 | `.pohled`: svislý sloupec kulatých tlačítek 64 px (+, −, sever) u konce řádku | **(b) jen Mirasky**, vzhled ze Smaragdu 2.0 | sloupec a 64 px ano, ale tlačítka jako **skleněné kruhy** (S1, S5), ne `--plocha` s čarou | 1.5.1 už dovoluje herní ovládání 64 px u okraje scény a šablona Hra „na šířku ovládání po stranách“, takže sloupec u okraje pravidlo nepotřebuje. Náčrt ale kreslí plovoucí tlačítka jako plochu s rámečkem, a to je proti 2.0: co pluje, je sklo (S1), kruh (S5), bez čar (S7). |
| O-13 | ikony `minus` a `sever` | **`minus` (c) D32**, **`sever` (b) jen Mirasky** | `minus` do `ikony.svg`; `sever` ve vlastní sadě hry | `minus` tvoří pár s `plus`, který Smaragd má. Kdyby ho kreslila hra sama, pár by se rozešel (tloušťka, délka). `sever` je střelka, která se točí s nebem, je to údaj scény jako minimapa (O-7). |
| O-14 | `figure.foto`: obrázek, název, popis, kredit | **(c) D31** | nová komponenta | Obrázek s popiskem a zdrojem potřebují tři projekty: karta souhvězdí (CC BY chce kredit), Dějiny domu (`Gallery.astro`, popisek a údaje snímku) a Rodokmen (dokumenty s popiskem). Dnes si ho každý kreslí po svém. |
| O-15 | vykreslení souhvězdí (canvas) v kartě Detail | **(b) jen Mirasky** | canvas uvnitř `figure.foto` (bez kreditu) | Je to kus scény jako minimapa: barvy `--mir-*` jen v canvasu, nic se neovládá. S D31 nepotřebuje vlastní CSS rámu. |

Výjimky (b) taky potřebují Vojtovo OK (pravidlo 12), proto jsou v otázce 3. Délka karty (nejvýš 3 obrazovky šablony Detail) odchylka není.

## D32 · Ikona `minus` (přijímám)

```svg
<!-- ikony.svg, za plus (D32) -->
<symbol id="minus" viewBox="0 0 24 24"><path d="M5 12h14"/></symbol>
```
- Čára je přesně vodorovné rameno `plus` (x 5–19, y 12). V náhledu leží střed čáry `minus` 0,0 px od středu `plus` v sousedním tlačítku 44 × 44, ve všech režimech.
- V RTL se nezrcadlí (souměrná). `aria-label` u ikonového tlačítka je povinný jako dnes („Oddálit“).
- Znak „−“ z písma má v každém jazyce a písmu jinou délku a tloušťku (Bricolage proti systémovému písmu v 9 jazycích z 1.6), proto ikona, ne text.
- Seznam v README: „… menu, profil, **minus**“ (33).

**`sever` (b):** zůstává v `ikony-navrh.svg` Mirasky. Podmínky: mřížka 24 a tah 2 jako Smaragd, horní hrot je jediné místo s výplní (`fill: currentColor`), aby byl sever poznat i při otočení o 180°, střelka se točí s pohledem a nemá zrcadlení v RTL.

## D31 · Obrázek s popiskem a kreditem `figure.foto` (přijímám)

```html
<figure class="foto">
  <img src="…" alt="Mlhovina v Orionu, růžové a tyrkysové oblaky plynu kolem jasného jádra">
  <figcaption><b>Velká mlhovina v Orionu</b><span class="slabe">Porodnice hvězd pod pásem.</span><small dir="auto">Foto: ESO / J. Emerson, CC BY 4.0</small></figcaption>
</figure>
```
```css
/* komponenty.css, nový blok Obrázek (2.1, D31): fotka, sken dokumentu nebo vykreslení scény s popiskem a kreditem */
figure.foto { margin: 0; }
figure.foto + figure.foto { margin-top: var(--m-4); }
figure.foto > img, figure.foto > canvas, figure.foto > svg { display: block; width: 100%; height: auto; border-radius: var(--zaobleni-m); background: var(--plocha-2); }
figure.foto > figcaption { display: flex; flex-direction: column; gap: 2px; margin-top: var(--m-2); }
figure.foto > figcaption > b { font-weight: var(--vaha-silna); }
figure.foto > figcaption > small { font-size: var(--vel-xs); color: var(--slabe); }
```
Pravidla do README (oddíl Karta, řádek, dlaždice):
- Obrázek je v kartě nebo v obsahu, šířka obsahu, poměr stran podle obrázku. Pevný poměr (16 : 10 v Mirasky) si dá produkt sám přes `aspect-ratio`, Smaragd výřez nevnucuje, protože skeny dokumentů jsou na výšku.
- **Kredit je povinný u cizího obrázku** (licence CC BY a archivy): „Foto:“ nebo „Zdroj:“, autor, licence. Jméno a licence se nepřekládají, „Foto:“ ano. Kredit má `dir="auto"` (pravidlo 1.9).
- `alt` popisuje, co je vidět. Když totéž říká název v popisku, stačí krátký `alt`. Canvas má `role="img"` a `aria-label`.
- Popisek se pořadím drží: název (tučně), věta (`.slabe`), kredit (`small`). Prázdné části se vynechají.
- Obrázek se v RTL nezrcadlí. Na střední šířce leží v jednom sloupci `.mrizka` jako ostatní obsah (pravidlo 1.4 řeší rozložení, ne obrázek).
- Sklo na obrázek nikdy (S1): obrázek je obsah.

Změřeno v náhledu (390 světlý, tmavý a Studio, 320 RTL, 720 Studio RTL):

| | Před (2.0, holý `figure`) | Po (2.1) |
|---|---|---|
| Obrázek | 800 px, okraj prohlížeče 40 px, **vodorovné přetečení** | na šířku obsahu karty (390: 308 × 193, 320: 238 × 149), bez přetečení |
| Popisek | 6–7 px pod obrázkem, bez úpravy | 8 px pod obrázkem, název, věta, kredit pod sebou |
| Kredit | 13,3 px, plná barva textu | **12 px (`--vel-xs`), `--slabe`: 6,09 : 1 světlý, 6,36 tmavý, 6,38 Studio** (potřeba 4,5) |
| Zaoblení | 0 | `--zaobleni-m` 12 px |
| Mezi dvěma obrázky | 16 px | 16 px (`--m-4`) |

## Výjimky jen pro Mirasky (b): podmínky

- **O-12 sloupec pohledu.** Tlačítka 64 × 64 jsou kruhy ze skla: `background: var(--sklo)`, `backdrop-filter: var(--sklo-filtr)`, `box-shadow: var(--sklo-hrana), var(--sklo-stin)`, `border-radius: var(--zaobleni-plne)`, bez `border` (S1, S5, S7). Záložní stavy S9 (Omezit průhlednost, vyšší kontrast, prohlížeč bez `backdrop-filter`) dostane hra zadarmo, protože bere tokeny. **S10: nejvýš 4 skleněné prvky naráz.** Na mapě je to list a 3 tlačítka, proto se „Zpět na sever“ ukazuje jen mimo výchozí pohled (DETAIL 11.1 to tak má) a toast se nad mapou s viditelným Severem neukazuje, nebo hra během toastu Sever skryje. Ikony `plus` a `minus` ze Smaragdu, `sever` z hry. Umístění, střední a široká šířka a RTL jsou podle DETAIL 11.1 a 11.8 (sloupec v půlce s mapou, nic přes střed).
- **O-13 `sever`:** podmínky výš u D32.
- **O-15 souhvězdí v kartě:** `<figure class="foto"><canvas role="img" aria-label="Orion, kousek 1 ze 3 hotový">` bez kreditu (vlastní data hry). Barvy `--mir-*` jen v canvasu (jako O-1), v RTL se nezrcadlí, nedá se na něj klepnout.

## Celé CSS a SVG návrhu 2.1

```css
/* ===== komponenty.css, nový blok Obrázek (D31) ===== */
figure.foto { margin: 0; }
figure.foto + figure.foto { margin-top: var(--m-4); }
figure.foto > img, figure.foto > canvas, figure.foto > svg { display: block; width: 100%; height: auto; border-radius: var(--zaobleni-m); background: var(--plocha-2); }
figure.foto > figcaption { display: flex; flex-direction: column; gap: 2px; margin-top: var(--m-2); }
figure.foto > figcaption > b { font-weight: var(--vaha-silna); }
figure.foto > figcaption > small { font-size: var(--vel-xs); color: var(--slabe); }
```
```svg
<!-- ikony.svg, za plus (D32) -->
<symbol id="minus" viewBox="0 0 24 24"><path d="M5 12h14"/></symbol>
```
Žádný nový token ani `color-mix()`, nic existujícího se nepřepisuje.

## README po OK (návrh textu)

- Ikony: sada „… menu, profil, minus“ (33).
- Karta, řádek, dlaždice: řádek tabulky **obrázek** (`figure.foto`) s pravidly z D31.
- Komponenty: „2.1: `figure.foto` (obrázek s popiskem a kreditem) · ikona `minus`.“
- Změnovník: `2.1 · datum · schválil Vojta · figure.foto (D31), ikona minus (D32)`. Přegenerovat `ukazka-samostatna.html` a do `ukazka.html` přidat jeden obrázek s kreditem.

## Dopad a kompatibilita

- **Domov, artefakty:** nic se nemění, `figure.foto` je nová třída. Holý `figure` zůstává, jak je.
- **Dějiny domu, Rodokmen:** dnes vlastní styly (Astro). `figure.foto` jim nic nevnucuje. Až se převedou na Smaragd, použijí ji místo `.docs figure`.
- **Mirasky:** karta souhvězdí přejde z vlastního `.foto` (STYL_KARTA) na `figure.foto` a ponechá si jen `aspect-ratio: 16 / 10`. Tlačítka `.pohled` přejdou na sklo.
- **Kontrasty:** kredit 6,1–6,4 : 1 ve všech režimech a větvích. Ikona `minus` je `currentColor`.
- **Kompatibilita:** `figure`, `figcaption`, `aspect-ratio` (jen produkt) v Safari 15+ a Chrome 88+.

## Jak jsem ověřovala

- Náhled servírovaný Domovem v panelu prohlížeče (Chromium, macOS, vlastní záložka, emulace beze změny). Měřeno skriptem: 390 × světlý, tmavý a Studio, 320 v RTL a 720 ve Studiu v RTL. Snímek 390 prohlédnutý okem.
- Kontrasty měřené v náhledu z vypočtených barev.
- Neměřeno: sloupec `.pohled` ze skla nad skutečnou oblohou (bude v náčrtu Mirasky po přechodu, S9 kontrast nad nejjasnější částí scény), iOS Safari.

## Kritik

Shrnutí: `minus` do sady, nová komponenta `figure.foto` pro tři projekty, sloupec +, −, sever ze skla a souhvězdí v kartě jen v Mirasky. Proti README 2.0 sedí počet ikon (32 + `minus` = 33) i S1–S10.
1. **`figure.foto` dnes sedí jen na Mirasky.** Dějiny domu (`Gallery.astro`) mají obrázek v odkazu `a.ph` (prohlížeč), mřížku náhledů, dvojice tehdy/dnes se štítkem a údaje rok · autor · zdroj · licence s odkazy. Rodokmen (`Record.astro`, `zdroj/[key].astro`) nemá `figure` vůbec, sken je v `a > span.hl-wrap` s červenými rámečky čtení a zdrojem je archiv, ne „Foto: CC BY“. Selektor `figure.foto > img` ani jeden případ nechytí. V podkladu je navíc u Rodokmenu `dist-domov`, a to je web Dějin domu. Když D31 projde s argumentem „tři projekty“, pak ji dva z nich nepoužijí bez přestavby. Úprava: buď D31 jako (b) jen Mirasky, dokud se Dějiny nebo Rodokmen nebudou převádět, nebo selektor `> :is(img, canvas, svg, a)` a kredit s odkazem a ověřit to na skutečné stránce Dějin.
2. **S10 se na mapě překročí.** Náčrt `mapa-pohled.html` má naráz HUD Menu (`.tlacitko.ikonove`, plovoucí, podle S1 tedy sklo), list nad scénou (husté sklo) a +, −, sever. To je 5 skleněných prvků, ne „list a 3“, s toastem 6. Toast přitom spouští samotná tlačítka sloupce. Úprava: na mapě se sloupec a list nesmí ukazovat se Severem naráz (Sever schovat, když je otevřený list), nebo HUD Menu výslovně vyjmout ze skla a říct proč. Ověřit spočítáním `backdrop-filter` v náčrtu ve všech stavech. Kromě toho 1.5.1 dává 64 px „ovládání, kterým se hraje“, zatímco přiblížení je ovládání pohledu, tedy HUD (44). Výjimka O-12 to má říct, ne se opírat o 1.5.1.
3. **Mirasky už na 2.0 běží, jen to nikdo nezkontroloval.** `hra/index.html` i `dist` (sestaveno 16:12, Sklo 16:04) berou živý `/design-system/`, takže listy, toast a hlavička mají sklo, ale `hra.css` drží úpravy z 1.7: `.list` `--zaobleni-xl` (S5 chce 32), toast posunutý přes `left: 75 %`, list ≤ 400. Žádný „přechod“ tedy nechybí. Chybí kontrola (asi 130 řádků `hra.css` proti S1–S10, přeměřit 390 / 720 / 1024 a ar, S9 kontrast skla nad Mléčnou dráhou), odhadem do 1 dne a bez přestavby. Patří do návrhu jako předpoklad O-12, protože sklo sloupce bez ní nikdo neviděl nad skutečnou oblohou (návrh to sám uvádí jako neměřené).
Otázka pro Vojtu: bod 2 slibuje „Potřebuje ho karta souhvězdí, Dějiny domu a Rodokmen“, a to dnes není pravda (viz 1). Bod 3 neříká, že Mirasky už běží ve skle neověřená. Opravit oba řádky. Rozdělení na 3 volby je jinak poctivé.
**Verdikt: pustit s úpravou.** D32 pustit. D31 zúžit na Mirasky nebo opravit selektor a ověřit na Dějinách. U O-12 vyřešit počet skel na mapě a důvod 64 px. Před odesláním Vojtovi zkontrolovat Mirasky proti 2.0 a opravit otázku.

## Otázka pro Vojtu

Smaragd 2.1 a Mirasky: **1 ikona minus** a) přidat do sady *(doporučuji)* · b) minus jen ve hře · **2 obrázek s popiskem a kreditem** a) přidat do Smaragdu *(doporučuji)* · b) zatím jen v Mirasky · **3 výjimky Mirasky** (sloupec +, −, sever 64 px ze skla na nebi a mapě, kompas sever, souhvězdí kreslené v kartě) a) všechny *(doporučuji)* · b) bez sloupce na nebi, jen na mapě
