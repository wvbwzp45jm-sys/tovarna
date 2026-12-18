# Návrh · Smaragd 2.1 · odchylky Mirasky O-12 až O-15 (D32)

Správce DS, 18. 12. 2026, upraveno po kritikovi a rozhodnutí vedoucí (viz „Úpravy po kritikovi“). Stav: **návrh k OK, nic se nemění** (CLAUDE.md Minie, pravidlo 12). Soubory Smaragdu jsem neměnila.
**Název souboru:** zadání chtělo `smaragd-1.8.md`, ale ten už existuje (Vzdušný a D24–D27) a Smaragd je teď 2.0 Sklo. Další verze je proto 2.1.
Podklad: `zakazky/hvezdarna/DETAIL.md` oddíly 11.1, 11.2, 11.7 a 11.8 (tovarna 419ed02), náčrty `navrhy/smer-c/mapa-pohled.html`, `tah-pohled.html`, `karta.html`, `spolecne/ikony-navrh.svg`, `generuj.py` (styly `.pohled` a `.foto`), Smaragd 2.0 (README, oddíl Sklo S1–S10, výjimka 64 px 1.5.1).
Náhled: `smaragd-2.1-nahled.html` (kopie v Domově: `/projekty/tovarna/smaragd-2.1/`). Přepínače 320 / 390 / 720 px, světlý / tmavý / Studio a cs / ar (RTL). Náhled měří sám sebe.
**Předpoklad:** Mirasky už běží na živém Smaragdu 2.0 (listy, toast a hlavička mají sklo), ale `hra.css` proti S1–S10 zatím nikdo nezkontroloval. Kontrolu dělá souběžně designérka. Podmínky O-12 níž platí až po ní.

## Pro Vojtu (4 řádky)

> Smaragd 2.1 a výjimky pro Mirasky, dvě otázky.
> 1. **Ikona minus** jako dvojče k plus (přiblížit a oddálit). Jediná změna Smaragdu.
> 2. **Jen pro Mirasky:** kapsle ze skla s tlačítky +, − a sever (44 px jako ostatní tlačítka na nebi), kompas sever, obrázky s popiskem a kreditem v kartě souhvězdí, souhvězdí v kartě kreslené hrou.
> Mirasky už běží ve skle Smaragdu 2.0 a kontrola hry proti jeho pravidlům právě probíhá.

---

## Verdikty

| ID | Odchylka | Verdikt | Řešení | Proč |
|---|---|---|---|---|
| O-12 | `.pohled`: svislý sloupec 3 kulatých tlačítek 64 px (+, −, sever) | **(b) jen Mirasky, upravené** | **jedna skleněná kapsle 44 px** se 3 tlačítky pod sebou (+, −, a když je pohled jiný než výchozí, sever) u konce řádku | Ovládání pohledu není ovládání, kterým se hraje, proto se o výjimku 64 px (1.5.1) neopírá a má 44 px jako HUD a menu. Jedna kapsle místo 3 kruhů drží počet skel podle S10 (tabulka níž) a odpovídá S5. Výjimkou zůstává jen místo: sloupec u okraje scény mimo rohy HUD. |
| O-13 | ikony `minus` a `sever` | **`minus` (c) D32**, **`sever` (b) jen Mirasky** | `minus` do `ikony.svg`; `sever` ve vlastní sadě hry | `minus` tvoří pár s `plus`, který Smaragd má. Kdyby ho kreslila hra sama, pár by se rozešel (tloušťka, délka). `sever` je střelka, která se točí s nebem, je to údaj scény jako minimapa (O-7). |
| O-14 | `figure.foto`: obrázek, název, popis, kredit | **(b) jen Mirasky** | CSS zůstává ve hře (níž), Smaragd se nemění | Dnes ho skutečně použije jen karta souhvězdí. Dějiny domu a Rodokmen mají obrázky jinak (odkaz na prohlížeč, dvojice tehdy/dnes, sken s rámečky čtení, zdroj z archivu) a `figure.foto` by bez přestavby nepoužily (kritik bod 1). Do Smaragdu až při jejich převodu, s ověřením na skutečné stránce. |
| O-15 | vykreslení souhvězdí (canvas) v kartě Detail | **(b) jen Mirasky** | canvas uvnitř `figure.foto` hry (bez kreditu) | Je to kus scény jako minimapa: barvy `--mir-*` jen v canvasu, nic se neovládá. |

Výjimky (b) taky potřebují Vojtovo OK (pravidlo 12), proto jsou v otázce 2. Délka karty (nejvýš 3 obrazovky šablony Detail) odchylka není.

## D32 · Ikona `minus` (přijímám)

```svg
<!-- ikony.svg, za plus (D32) -->
<symbol id="minus" viewBox="0 0 24 24"><path d="M5 12h14"/></symbol>
```
- Čára je přesně vodorovné rameno `plus` (x 5–19, y 12). V náhledu leží střed čáry `minus` 0,0 px od středu `plus` v sousedním tlačítku 44 × 44, ve všech režimech.
- V RTL se nezrcadlí (souměrná). `aria-label` u ikonového tlačítka je povinný jako dnes („Oddálit“).
- Znak „−“ z písma má v každém jazyce a písmu jinou délku a tloušťku (Bricolage proti systémovému písmu v 9 jazycích z 1.6), proto ikona, ne text.
- Seznam v README: „… menu, profil, **minus**“ (33).

**`sever` (b):** zůstává v `ikony-navrh.svg` Mirasky. Podmínky: mřížka 24 a tah 2 jako Smaragd, horní hrot je jediné místo s výplní (`fill: currentColor`), aby byl sever poznat i při otočení o 180°, střelka se točí s pohledem a v RTL se nezrcadlí.

## O-12 · Kapsle pohledu (b): podmínky

```css
/* hra.css Mirasky (ne Smaragd): jedna kapsle ze skla, uvnitř obyčejná ikonová tlačítka 44 px bez vlastního skla (S2) */
.pohled { position: absolute; z-index: 2; inset-inline-end: var(--okraj); top: 50%; transform: translateY(-50%);
  display: flex; flex-direction: column; padding: 4px; border-radius: var(--zaobleni-plne);
  background: var(--sklo); -webkit-backdrop-filter: var(--sklo-filtr); backdrop-filter: var(--sklo-filtr); box-shadow: var(--sklo-hrana), var(--sklo-stin); }
.pohled .tlacitko.ikonove { background: none; box-shadow: none; -webkit-backdrop-filter: none; backdrop-filter: none; }
```
- **44 px, ne 64.** Tlačítka jsou `.tlacitko.ikonove` 44 × 44 (dotyková plocha jako HUD a menu). Kapsle má 4 px odsazení, takže je 52 px široká a 140 px vysoká se 3 tlačítky (96 px se 2). Soustředné rohy: kapsle `--zaobleni-plne`, tlačítka kruh (S5).
- **Sever** je třetí tlačítko v téže kapsli a ukáže se jen mimo výchozí pohled. Kapsle se tím prodlouží, nevznikne další sklo.
- **Na nebi** je kapsle jen se spínačem „Tlačítka přiblížení a otočení“ (DETAIL 11.1). Na mapě vždy.
- **Umístění** podle DETAIL 11.1 a 11.8: u konce řádku, na střední v půlce s mapou, na široké vedle panelu listu, nic přes střed. V RTL u začátku (logické vlastnosti).
- **Kontrast (S9):** ikona `--text` Studia na `--sklo` (plocha 58 %) nad podkladem, spočítáno bez rozostření, tedy nejhorší případ: nad nebem 14,3 : 1, nad mlhovinou 6,3, nad Mléčnou dráhou (odhad #8A93A8) 6,3, přímo nad bílou hvězdou 3,2. UI potřebuje 3 : 1, takže vyhoví i nejhorší případ. Rozostření 22 px bod hvězdy rozmaže, skutečně to bude lepší. Změří designérka nad skutečnou oblohou při kontrole proti 2.0.

**S10, nejvýš 4 skla naráz.** Spočítáno v náčrtech (390 px, živý Smaragd 2.0, `backdrop-filter` a plovoucí `.tlacitko` mimo list). HUD Menu počítám jako sklo, protože podle S1 pluje (dnes ho sklem dělá jen `.hlavicka`, v `.hud` hry ne; po kontrole proti 2.0 sklo dostane).

| Stav | Dnes v náčrtu | Po (kapsle) | S toastem |
|---|---|---|---|
| Mapa s listem a pohledem (`mapa-pohled`) | Menu, list, +, −, sever = **5** | Menu, list, kapsle = **3** | 4 |
| Mapa bez pohledu (`mapa`) | Menu, list = 2 | Menu, list, kapsle = 3 | 4 |
| Nebe se spínačem (`tah-pohled`) | Menu, +, −, sever = 4 | Menu, kapsle = 2 | 3 |
| Nebe ve stupni 3–5 se spínačem a pásem | Menu + 1 tlačítko pásu (+ 3 kruhy = 5) | Menu, kapsle, 1 tlačítko pásu = 3 | 4 |
| Mraky (pás Dalekohled + Počkat na jasno) se spínačem | 6 | 4 | **5** |

Poslední řádek vyřeší recenze B3 #13 („Počkat na jasno“ vypustit, v pásu jen Dalekohled), pak 3 a s toastem 4. Podmínka pro hru: **když je kapsle vidět, má pás nejvýš 1 tlačítko**. Pás 64 px zůstává herním ovládáním podle 1.5.1.

## O-14 a O-15 · Obrázek s kreditem a souhvězdí v kartě (b): podmínky

CSS zůstává v `hra.css` Mirasky (z náhledu, ověřené na 320, 390 a 720 px, světle, tmavě, Studio, RTL):
```css
figure.foto { margin: 0; }
figure.foto + figure.foto { margin-top: var(--m-4); }
figure.foto > :is(img, canvas) { display: block; width: 100%; aspect-ratio: 16 / 10; border-radius: var(--zaobleni-m); background: var(--plocha-2); }
figure.foto > figcaption { display: flex; flex-direction: column; gap: 2px; margin-top: var(--m-2); }
figure.foto > figcaption > b { font-weight: var(--vaha-silna); }
figure.foto > figcaption > small { font-size: var(--vel-xs); color: var(--slabe); }
```
- Jen tokeny Smaragdu, žádný hex. Kredit 12 px `--slabe`: 6,1–6,4 : 1 ve všech režimech (náhled).
- **Kredit je povinný u cizí fotky:** „Foto:“ (překládá se), autor a licence (nepřekládají se), `dir="auto"`. `alt` popisuje, co je vidět, canvas má `role="img"` a `aria-label`.
- Obrázek se v RTL nezrcadlí a nikdy není ze skla (S1, obrázek je obsah). Na střední šířce v jednom sloupci `.mrizka`.
- **O-15:** `<figure class="foto"><canvas role="img" aria-label="Orion, kousek 1 ze 3 hotový">` bez kreditu (vlastní data hry). Barvy `--mir-*` jen v canvasu (jako O-1), nedá se na něj klepnout.
- Až se budou převádět Dějiny domu nebo Rodokmen, vrátím se k tomu jako k návrhu pro Smaragd: selektor pro obrázek v odkazu (`> a > img`), kredit s odkazy a ověření na skutečné stránce.

## Celé SVG návrhu 2.1

```svg
<!-- ikony.svg, za plus (D32) -->
<symbol id="minus" viewBox="0 0 24 24"><path d="M5 12h14"/></symbol>
```
Žádné CSS, žádný nový token, nic existujícího se nepřepisuje.

## README po OK (návrh textu)

- Ikony: sada „… menu, profil, minus“ (33).
- Komponenty: „2.1: ikona `minus`.“
- Změnovník: `2.1 · datum · schválil Vojta · ikona minus (D32); figure.foto zůstává v Mirasky (b)`. Přegenerovat `ukazka-samostatna.html`.

## Dopad a kompatibilita

- **Domov, artefakty, Dějiny domu, Rodokmen:** nic se nemění.
- **Mirasky:** `minus` ze Smaragdu, kapsle pohledu a `figure.foto` ve vlastním CSS, předpokladem je kontrola `hra.css` proti 2.0 (designérka).
- **Kontrasty:** `minus` je `currentColor`, stejně jako ostatní ikony.

## Jak jsem ověřovala

- Náhled servírovaný Domovem v panelu prohlížeče (Chromium, macOS, vlastní záložka, emulace beze změny). Měřeno skriptem: 390 × světlý, tmavý a Studio, 320 v RTL a 720 ve Studiu v RTL. Snímek 390 prohlédnutý okem.
- Kapsle v náhledu (případ O-12, Studio, jasná hvězda za ní, sever zastupuje šipka `dal`): 52 × 140 px, tlačítka 44 × 44, 1 skleněný prvek místo 3 kruhů 64 × 208 px; 320 RTL, 390 a 720 bez přetečení.
- Počet skel: 8 náčrtů směru C (390 px) se živým Smaragdem 2.0, spočítané `backdrop-filter` a plovoucí `.tlacitko` mimo list. Stav „po“ je výpočet z tabulky, kapsli v náčrtu zatím nikdo nekreslil.
- Kontrast kapsle: vzorec WCAG z tokenů (`--plocha` Studia 58 % přes podklad), bez rozostření.
- Neměřeno: kapsle nad skutečnou oblohou, iOS Safari.

## Kritik

Shrnutí: `minus` do sady, nová komponenta `figure.foto` pro tři projekty, sloupec +, −, sever ze skla a souhvězdí v kartě jen v Mirasky. Proti README 2.0 sedí počet ikon (32 + `minus` = 33) i S1–S10.
1. **`figure.foto` dnes sedí jen na Mirasky.** Dějiny domu (`Gallery.astro`) mají obrázek v odkazu `a.ph` (prohlížeč), mřížku náhledů, dvojice tehdy/dnes se štítkem a údaje rok · autor · zdroj · licence s odkazy. Rodokmen (`Record.astro`, `zdroj/[key].astro`) nemá `figure` vůbec, sken je v `a > span.hl-wrap` s červenými rámečky čtení a zdrojem je archiv, ne „Foto: CC BY“. Selektor `figure.foto > img` ani jeden případ nechytí. V podkladu je navíc u Rodokmenu `dist-domov`, a to je web Dějin domu. Když D31 projde s argumentem „tři projekty“, pak ji dva z nich nepoužijí bez přestavby. Úprava: buď D31 jako (b) jen Mirasky, dokud se Dějiny nebo Rodokmen nebudou převádět, nebo selektor `> :is(img, canvas, svg, a)` a kredit s odkazem a ověřit to na skutečné stránce Dějin.
2. **S10 se na mapě překročí.** Náčrt `mapa-pohled.html` má naráz HUD Menu (`.tlacitko.ikonove`, plovoucí, podle S1 tedy sklo), list nad scénou (husté sklo) a +, −, sever. To je 5 skleněných prvků, ne „list a 3“, s toastem 6. Toast přitom spouští samotná tlačítka sloupce. Úprava: na mapě se sloupec a list nesmí ukazovat se Severem naráz (Sever schovat, když je otevřený list), nebo HUD Menu výslovně vyjmout ze skla a říct proč. Ověřit spočítáním `backdrop-filter` v náčrtu ve všech stavech. Kromě toho 1.5.1 dává 64 px „ovládání, kterým se hraje“, zatímco přiblížení je ovládání pohledu, tedy HUD (44). Výjimka O-12 to má říct, ne se opírat o 1.5.1.
3. **Mirasky už na 2.0 běží, jen to nikdo nezkontroloval.** `hra/index.html` i `dist` (sestaveno 16:12, Sklo 16:04) berou živý `/design-system/`, takže listy, toast a hlavička mají sklo, ale `hra.css` drží úpravy z 1.7: `.list` `--zaobleni-xl` (S5 chce 32), toast posunutý přes `left: 75 %`, list ≤ 400. Žádný „přechod“ tedy nechybí. Chybí kontrola (asi 130 řádků `hra.css` proti S1–S10, přeměřit 390 / 720 / 1024 a ar, S9 kontrast skla nad Mléčnou dráhou), odhadem do 1 dne a bez přestavby. Patří do návrhu jako předpoklad O-12, protože sklo sloupce bez ní nikdo neviděl nad skutečnou oblohou (návrh to sám uvádí jako neměřené).
Otázka pro Vojtu: bod 2 slibuje „Potřebuje ho karta souhvězdí, Dějiny domu a Rodokmen“, a to dnes není pravda (viz 1). Bod 3 neříká, že Mirasky už běží ve skle neověřená. Opravit oba řádky. Rozdělení na 3 volby je jinak poctivé.
**Verdikt: pustit s úpravou.** D32 pustit. D31 zúžit na Mirasky nebo opravit selektor a ověřit na Dějinách. U O-12 vyřešit počet skel na mapě a důvod 64 px. Před odesláním Vojtovi zkontrolovat Mirasky proti 2.0 a opravit otázku.


## Úpravy po kritikovi (správce DS, 18. 12., podle rozhodnutí vedoucí)

1. **D31 `figure.foto` přesunuta na (b), jen Mirasky.** Do Smaragdu přijde až s převodem Dějin domu nebo Rodokmenu a s ověřením na skutečné stránce. Tvrzení o třech projektech je pryč.
2. **D32 `minus`** beze změny.
3. **O-12:** místo 3 kruhů 64 px jedna skleněná kapsle se 3 tlačítky 44 px. Ovládání pohledu není ovládání, kterým se hraje, proto 44 jako HUD a ne výjimka 1.5.1. Skla na mapě: dnes 5, po úpravě 3 (s toastem 4), spočítáno v náčrtech. Na nebi podmínka „s kapslí nejvýš 1 tlačítko v pásu“.
4. **Kontrola Mirasky proti 2.0** je zapsaná jako předpoklad (dělá ji designérka). Otázka pro Vojtu to říká a o třech projektech už nemluví.

## Otázka pro Vojtu

Smaragd 2.1 a Mirasky (Mirasky už běží ve skle Smaragdu 2.0, kontrola hry proti jeho pravidlům právě probíhá): **1 ikona minus** a) přidat do sady *(doporučuji)* · b) minus jen ve hře · **2 výjimky jen pro Mirasky** (skleněná kapsle +, −, sever 44 px na mapě a se spínačem na nebi, kompas sever, obrázky s popiskem a kreditem v kartě souhvězdí, souhvězdí kreslené v kartě) a) všechny *(doporučuji)* · b) všechny, ale kapsle jen na mapě
