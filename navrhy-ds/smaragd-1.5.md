# Návrh · Smaragd 1.5 · nálezy z featur Domova (D9–D13)

Správce DS, 17. 12. 2026. Stav: **návrh k OK, nic se nemění** (CLAUDE.md Minie, pravidlo 12). Soubory Smaragdu jsem neměnila.
Podklad: podněty vývojáře z featur 1–5 Domova (příloha níže), `komponenty.css` 1.4, ostrý Domov `~/kod/domov/app` (cache `domov-v27`, jen čteno a měřeno v iframe na 390, 360 a 1024 px).
Náhled před a po: `smaragd-1.5-nahled.html` (kopie v Domově: Víc › Náhledy › Smaragd 1.5, `/projekty/tovarna/smaragd-1.5/`). Přepínač 390 / 1024 px a světlý / tmavý, každý náhled měří sám sebe a dole je tabulka.

## Pro Vojtu (5 bodů)

> Smaragd 1.5: pět drobností, na které narazil Domov při stavbě nových funkcí.
> 1. **D9 · ok.** Zaškrtávátko, které nejde odškrtnout (opakovaná připomínka, věc z kalendáře, offline), bude bledé, ať je poznat, že nejde.
> 2. **D10 · ok.** V kartě s víc dny (kalendář na týden, podrobnosti Soutěží) bude nad každým dnem malá mezera, ať je jasné, kam který řádek patří.
> 3. **D11 · ok (chyba).** Krátké potvrzení dole na obrazovce se dnes zúží na půl displeje a rozteče do 6 řádků; po opravě bude na 1–2 řádky přes celou šířku.
> 4. **D12 · ok (chyba), v jednodušší podobě.** V řádku s termínem a šipkou může termín uprostřed „ujet“; po opravě bude vždy vpravo u šipky a šipka v jedné řadě s ostatními.
> 5. **D13 · ok.** Pole „Přidat na nákup“ s tlačítkem plus dostane vlastní komponentu místo dnešního vypůjčeného stylu hlavičky.
>
> Zapsat? a) ano, všech 5 b) chci změny

---

## Přehled rozhodnutí

| ID | Nález | Platí? (ověřeno) | Rozhodnutí | Co přibude do Smaragdu |
|---|---|---|---|---|
| D9 | vypnuté zaškrtávátko vypadá jako zapnuté | **ano.** V Domově 19 vypnutých z 118 v `?pripominky=1`, neprůhlednost i rámeček stejné | **přijímám** (obecné: 4 místa v Domově) | `.ukol input:disabled`, `.ukol:has(> input:disabled)` |
| D10 | `h3` v kartě bez odstupu od předchozího bloku | **ano.** Mezera nad podnadpisem 0 px v Kalendáři i v Soutěžích › Podrobnosti | **přijímám**, selektor upravený (pod `summary` bez odstupu) | 1 pravidlo |
| D11 | toast se zúží na půl okna | **ano, chyba 1.1.** 390 px: toast 193 px, 6 řádků, 155 px vysoký | **oprava** | `width: max-content` u `.toast` |
| D12 | `.vpravo` ujede doprostřed, když je za ním šipka | **ano, chyba 1.2.** „Brzy výsledky“ 120 px od kraje místo 32; obezlička Domova posune šipku o 2,5–3 px nahoru (ne ~1) | **oprava**, ale jiným pravidlem, než navrhl vývojář | `.radek > .vpravo { margin-left: auto }` |
| D13 | pole s tlačítkem na jednom řádku | **ano.** Šablona Seznam pole „Přidat…“ žádá, Smaragd na něj nic nemá; Domov si půjčuje `.hlavicka-pod` | **přijímám jako doplnění 1.2** (jako `.ramec` v 1.4), s opravou použití | `.pole-akce` |

Proč 1.5, a ne 1.4.1: D11 a D12 jsou čisté opravy, ale D13 přidává novou třídu a D9 a D10 nový vzhled. Jedna verze = jedno OK a jedno přegenerování ukázky.

## Celé CSS návrhu 1.5

```css
/* do bloku Úkol (D9): vypnuté zaškrtávátko ztlumené jako vypnuté tlačítko, text řádku plně čitelný.
   Bez pointer-events: none, aby klepnutí mohlo říct proč. :has() samostatně (pravidlo 1.3). */
.ukol input:disabled { opacity: .45; cursor: default; }
.ukol:has(> input:disabled) { cursor: default; }

/* do bloku Karta (D10): podnadpis v kartě odsazený od předchozího bloku; první v kartě a hned pod summary bez odstupu */
.karta > h3:not(:first-child), .karta > details > :not(summary) + h3 { margin-top: var(--m-3); }

/* do bloku Toast, oprava 1.1 (D11): šířka podle textu, zalomí se až u okrajů okna */
.toast { … width: max-content; max-width: calc(100% - 24px); … }   /* přidat jen width */

/* do bloku Řádek, oprava 1.2 (D12): .vpravo vždy vpravo, i když za ním je šipka dal */
.radek > .vpravo { margin-left: auto; }

/* do bloku Formuláře (D13): pole s akcí na jednom řádku; uvnitř .pole jako div nebo form, ne span */
.pole-akce { display: flex; align-items: center; gap: var(--m-2); }
.pole-akce > input { flex: 1; min-width: 0; }
```

Žádný `color-mix()`, žádný nový token. Vše jsou nové selektory nebo jedna vlastnost navíc, nic existujícího se nepřepisuje.

---

## D9 · Vypnuté zaškrtávátko (přijímám)

**Ověřeno v CSS:** `.ukol input` má `cursor: pointer` a stav `:disabled` nemá žádné pravidlo. Vzhled vypnutého stavu má jen `.tlacitko[disabled]` (opacity .45, ř. 99). `appearance: none` navíc vypne i šedý vzhled, který by prohlížeč jinak dal.
**Ověřeno v Domově** (`?test=1&pripominky=1#ukoly-doma`, 390 px): 19 vypnutých (`data-vypnuto="opakovana"`) a 99 zapnutých, oba typy `opacity: 1`, rámeček `rgb(125, 142, 156)`, kurzor `pointer`. Nejde je rozeznat.

**Kde je potřeba (obecná věc, ne výjimka):** v Domově na čtyřech místech: Připomínky (opakované, z kalendáře, bez id), Nákupy › Právě přidané (`data-vypnuto="pridano"`), Soutěže › Odesláno / Uplatněno offline, a všechny `.ukol` offline.

**Rozhodnutí:** návrh vývojáře beze změny. Ztlumí se jen čtvereček, text zůstává (je to informace). 45 % je stejná hodnota jako u vypnutého tlačítka, takže „vypnuté“ vypadá ve Smaragdu všude stejně.
- **Bez `pointer-events: none`** (na rozdíl od tlačítka): Domov na klepnutí na vypnutý řádek říká toastem proč (`procVypnuto`, `pointerup` na `input[data-vypnuto]:disabled`). Kurzor `default` to nezruší, jen nesugeruje, že klepnutí odškrtne.
- **Alternativa „bez zaškrtávátka“** odmítnuta (jako u vývojáře): dva typy řádků v jednom seznamu a text posunutý proti ostatním.

**Kontrast (naměřeno v náhledu):** rámeček na ploše světlý 3,38 : 1 → vypnutý **1,62 : 1**, tmavý 4,89 : 1 → **2,04 : 1** (Studio 2,00, Dokumenty 1,59 / 2,02, spočteno). Pod 3 : 1 je to záměrně: vypnutý prvek je ve WCAG 1.4.11 výjimka a stejně je na tom `.tlacitko[disabled]` od 1.1. Text řádku se neztlumí (dál ≥ 4,5 : 1). Ve tmavém i světlém režimu je ztlumený čtvereček v náhledu vidět a odlišitelný od zapnutého (snímek 390 px).
- **Do README (Přístupnost a technika), nová věta:** „Vypnutý prvek (`disabled`) má 45 % a je výjimkou z 3 : 1. Proč nejde, řekni textem nebo toastem, ne jen barvou.“

**Dopad:** Domov: vypnuté čtverečky zbledne, kód beze změny. Knižní nákupy: jediný `.ukol` (`#flagCancel`) není vypnutý, beze změny. Ukázka, Catlight: `.ukol:disabled` nepoužívají.
**V Domově po zápisu:** nic v app.js; jen cache `domov-v28` (sw.js má `komponenty.css` v mezipaměti). Ověření: `?test=1&pripominky=1#ukoly-doma` 390 a 360, světlý i tmavý (viz příloha).

## D10 · Podnadpis `h3` v kartě (přijímám, upravený selektor)

**Ověřeno v CSS:** `h3` má jen `margin: 0`, `.karta > h2` má odstup (ř. 44), `.md h3` taky (ř. 218), ale `h3` přímo v kartě ne.
**Ověřeno v Domově** (390 px, „Další dny“ rozbalené): mezera nad podnadpisem 0 px u všech dnů v Úkoly › V kalendáři (`?kalendar=nejhorsi`) i u „Po týdnech“ v Soutěže › Podrobnosti (`?souteze=nejhorsi`). Podnadpis má tedy 8 px textu nad sebou i pod sebou a patří vizuálně stejně k předchozímu dni jako ke svému.

**Kde je potřeba:** dvě místa v Domově (Kalendář na týden, Podrobnosti Soutěží), splňuje pravidlo dvou míst.

**Úprava selektoru proti návrhu vývojáře:** `.karta details > h3` by odsadilo i podnadpis hned pod `summary` („Kdo hraje“, „Zítra“ sbalené pod „Další dny“). `summary` má sám 44 px, mezera navíc by tam byla jen díra. Proto `.karta > details > :not(summary) + h3`. Jen přímé děti: `h3` z Markdownu (`.md h3`, vnořené `details`) zůstanou podle svého pravidla, specificita je nepřebije.

**Naměřeno:** náhled před / po: mezera nad Dnes / Zítra / So pod summary / Ne = – / 0 / 0 / 0 → – / 12 / 0 / 12 px, karta 381 → 405 px. Ostrý Domov s pravidlem vloženým do stránky: kalendář `nejhorsi` 673 → 721 px (4 podnadpisy × 12, odpovídá „nejvýš 12 × (počet dnů − 1)“), „Kdo hraje“ pod summary 0, „Po týdnech“ 12.
**Kontrast:** beze změny barev.
**Dopad:** Domov viz výše. Knižní nákupy, ukázka, Catlight: `h3` v kartě nemají.
**V Domově po zápisu:** nic v app.js, jen cache. Pozor u featury 4.6 (sekce do 2 obrazovek): +48 px v nejhorším dni; ověřit podle přílohy na 360 px a 130 %.

## D11 · Šířka toastu (oprava 1.1)

**Ověřeno v CSS:** `.toast` je `position: fixed; left: 50%` bez `right` a bez šířky. Šířka podle obsahu se pak počítá z místa od `left` do kraje, tedy z poloviny okna. `max-width` to nezmění.
**Ověřeno v Domově** (funkce `toast()` s textem a Vrátit): 390 px → toast 193 px, text na 6 řádků, 155 px vysoký; 360 px → 189 px, 6 řádků; „Odškrtnuto · zapíšu do Připomínek.“ 204 px, 3 řádky. Na 1024 px 1 řádek (místa je dost), proto si toho nikdo nevšiml v náhledu 1.4.

**Rozhodnutí:** návrh vývojáře beze změny, přidat `width: max-content` do existujícího pravidla. `max-width: calc(100% - 24px)` zůstává, centrování `left: 50%` + `translate(-50%)` taky.
**Naměřeno v náhledu:** 390 px: 195 × 155 px, 6 řádků → **366 × 65 px, 2 řádky**, nepřetéká, Vrátit 56 × 44 px v obou. 1024 px: 450 × 44 před i po (beze změny).
**Kontrast:** beze změny (text na toastu 14,6 : 1, obrys Vrátit z 1.4).
**Dopad:** všechny toasty ve všech produktech se rozšíří jen tam, kde se dnes lámaly. Krátké toasty („Uloženo“) mají stejnou šířku jako dnes.
**V Domově po zápisu:** nic v app.js, jen cache.

## D12 · Řádek-odkaz s hodnotou vpravo (oprava 1.2, jiným pravidlem)

**Ověřeno v CSS:** `.radek` je `justify-content: space-between`. README dovoluje `.vpravo` v řádku i šipku `dal` v `a.radek`, ale jejich spojení (tři děti) posadí `.vpravo` doprostřed volného místa. Je to tedy chyba 1.2, ne nová potřeba.
**Ověřeno v Domově** (`?souteze=den&vyhry=1`, 390): Domov to obchází `vpravoDal()` (šipka uvnitř `.vpravo`). Šipka pak sedí na účaří malého písma, **2,5–3 px nad středem řádku** u všech 10 řádků (vývojář odhadoval ~1 px). Po přesunu šipky ven bez opravy: „Brzy výsledky“ má hodnotu 120 px od kraje místo 32.

**Proč ne `a.radek > :first-child { flex: 1 }` (návrh vývojáře):** selektor má vyšší specificitu než `.ikona { flex: none }`. Řádek s ikonou na začátku (běžný vzor „ikona, název, počet, šipka“) by ikonu roztáhl. Naměřeno: ikona 839 px místo 20. Moje pravidlo se váže na `.vpravo`, ne na pořadí dětí, a platí i pro `div.radek` (např. text, hodnota, ikonové tlačítko).
**Naměřeno v náhledu** (hodnota od pravého kraje, správně 32 px = šipka 20 + mezera 12): 390 px: „Brzy výsledky“ 122 → **32**; 1024 px: 287 → **32**, dlouhý název 119 → **32**. Šipka proti středu řádku 0 až 0,5 px (jako obyčejný `a.radek`), obezlička −2,5 px.
**Kontrast:** beze změny.
**Dopad:** dvoudětné řádky (`text` + `.vpravo`, `text` + šipka) se nemění: `.vpravo` už vpravo je. Ukázka, Knižní nákupy (`div.radek` s `.vpravo`) beze změny.
**V Domově po zápisu:** zrušit obezličku. V app.js `vpravoDal` (ř. 626) na
```js
const vpravoDal = (h) => `<span class="vpravo">${h}</span>${ik("dal")}`;   // šipka jako přímé dítě a.radek (Smaragd 1.5, D12)
```
a upravit komentář nad ní. Volání (`radekUkonu`, `kartaUplatneni`, Brzy výsledky) zůstanou. Cache `domov-v28`. Ověření podle přílohy: šipky v jedné svislé řadě se všemi `a.radek`.

## D13 · Pole s akcí na jednom řádku (přijímám jako doplnění 1.2, s opravou použití)

**Ověřeno:** README, šablona Seznam, bod 3: „pole Přidat…“; Hlavní akce: „Přidávání řeší pole nahoře seznamu“. Smaragd má `.pole` (input 100 %) a `.tlacitko.ikonove`, ale nic, co je dá vedle sebe. `.radek` zarovnává na účaří, `.tlacitka` zalomí pole na vlastní řádek. Existujícím prvkem to čistě nejde. Je to stejný případ jako `.ramec` v 1.4: šablona žádá, třída chybí. Druhý produkt to dnes nemá (Knižní nákupy mají hledání bez tlačítka), proto zdůvodnění šablonou, ne dvěma místy.
**Ověřeno v Domově** (`?pripominky=1#nakupy`, 390): `form.hlavicka-pod` drží pole a plus na jedné ose (rozdíl středů 0), ale s mezerou 4 px a navíc 2 × 8 px nad a pod (blok 62 px místo 46) a `min-height` hlavičky.

**Oprava použití z návrhu vývojáře:** `<span class="pole-akce">` uvnitř `.pole` **nefunguje**: `.pole > span` (popisek) má vyšší specificitu a dá mu `display: block` (ověřeno v Domově, `display` vyšel `block`). Navíc tlačítko uvnitř `<label>` je proti HTML (label smí obsahovat jen svůj prvek). Správně:
```html
<div class="pole"><span id="pridat-popisek">Přidat na nákup</span>
  <form class="pole-akce"><input aria-labelledby="pridat-popisek" …><button class="tlacitko ikonove" aria-label="Přidat">…plus…</button></form></div>
```
**Naměřeno v náhledu:** střed pole − střed plus 0 px v obou; mezera 4 → **8 px**; plus 44 × 44; blok 62 → **46 px**; pole 314 px na 390; na 360 px spočteno ~280 px (360 − 2 × 12 − 8 − 44, neměřeno), tedy nad ~200 px i při 130 %.
**Kontrast:** rámeček pole `--srst` 3,38 : 1 světlý, 4,89 : 1 tmavý (beze změny). Plus v barvě textu. Vypnuté plus (prázdné pole, offline) 45 % jako každé vypnuté tlačítko.
**Do README:** Komponenty: `.pole-akce` (pole + ikonová akce na řádku, uvnitř `.pole`, jako `div` nebo `form`). Šablona Seznam, bod 3: „pole Přidat… (`.pole` + `.pole-akce`)“.
**Dopad:** jen nová třída, nic jiného se nemění.
**V Domově po zápisu:** v `polePridat()` (ř. 495) `<form class="hlavicka-pod" …>` → `<form class="pole-akce" …>` a smazat komentář o obezličce (ř. 489–490). JS hledá formulář přes `form[data-pridat]`, testy `.hlavicka-pod` nehledají. Cache `domov-v28`. Nákupy se o 16 px zkrátí.

## Mimo D9–D13 (jen poznámka, nic nenavrhuji)

- `.pole input:disabled` (Přidat na nákup offline) taky nemá vypnutý vzhled. Domov pod pole píše „Přidat jde, až bude Domov spojený s Macem“, takže to dnes nevadí. Pokud se objeví druhé místo, stejné pravidlo 45 % jako D9.

## Kompatibilita

- `:has()` jen v samostatném pravidle (D9), prohlížeč bez `:has` ztratí jen kurzor. `max-content` a `:not()` s jednoduchým selektorem mají Safari i Chrome dávno.
- Tisk: toast se netiskne, ostatní beze změny.
- Měřeno v náhledu na 390 a 1024 px, světlý i tmavý režim, všechny iframe bez přetečení obsahu. Ostrý Domov měřen na 390, 360 a 1024 px s pravidly vloženými do stránky (soubory se neměnily).

## Co se změní po OK (pro zápis)

1. `komponenty.css`: hlavička 1.5, pět pravidel výše do svých bloků (D11 a D12 jako opravy u svých pravidel, jako v 1.4).
2. README: komponenta `.pole-akce` a řádek 1.5 v přehledu, věta o vypnutých prvcích, Seznam bod 3, změnovník (1.5, datum, kdo schválil).
3. Přegenerovat `ukazka-samostatna.html` (`sestav.py`), do `ukazka.html` doplnit vypnutý `.ukol`, `h3` v kartě a `.pole-akce`.
4. Domov (vývojář): `vpravoDal`, `polePridat`, cache `domov-v28`, ověření podle přílohy; prohlizec.js zelené.

## Kritik (17. 12. 2026)

**Rozhodnutí jednou větou:** 3 drobné nové vzhledy (D9, D10, D13) a 2 opravy chyb (D11, D12) v jedné verzi 1.5, ověřené v náhledu i na ostrém Domově. Přeměřeno v náhledu, 390 a 1024, světlý i tmavý: čísla návrhu sedí (D9 1,62 / 2,04 : 1, D10 0/12, D11 366 × 65, D12 122 → 32, D13 62 → 46).
1. **D11, široké okno:** max-width je (`calc(100% - 24px)`), na 390 dlouhý text i URL bez mezer zůstanou v okně (366 px, nepřetéká). Ale na 1024 se dlouhý toast roztáhne na **1000 px** (dřív náhodou 512), řádek ~150 znaků. Když Domov běží na Macu/tabletu, pak je toast nečitelně dlouhá páska. Úprava: `max-width: min(calc(100% - 24px), 36rem)`, nebo zapsat, že toast má být krátký (README už říká 1 akce, délku ne).
2. **D12, jiné řádky:** grep `.vpravo`: Domov (app.js ř. 111, 398, 746, 752, 766, 785, 809–816) má vždy text + `.vpravo` jako 2 děti, kde `margin-left: auto` nic nemění; ukázka (4 řádky) taky. Knižní nákupy používají `.vpravo` v `.pruh`, ne v `.radek` (návrh tam píše `div.radek`, oprav), na `.pruh` pravidlo nesahá. Riziko nevidím.
3. **D10, selektor:** dnes nezasáhne nic nechtěného (`.md` je v Domově vlastní `div`, `h3.oddil` je mimo kartu). Ale `.karta > h3:not(:first-child)` má specificitu 0-2-1, takže přebije `.md h3` i `.oddil`, kdyby někdo dal `class="karta md"` nebo `.oddil` dovnitř karty. Věta návrhu „specificita je nepřebije“ platí jen pro vnořené `.md`. Úprava: obalit `:where(...)` nebo do README „h3 v kartě, ne `.md` na kartě“.
4. **D9, kontrast:** 1,62 : 1 světlý je na hraně viditelnosti, ale čtvereček je v náhledu rozeznatelný a je to stejná výjimka jako `.tlacitko[disabled]`; s toastem „proč“ přijatelné.
5. **Shrnutí pro Vojtu:** srozumitelné, ale „ok“ a „ok (chyba)“ čte jako „už schváleno“ a „v jednodušší podobě“ odkazuje na návrh vývojáře, který Vojta nezná; D13 („komponenta“, „styl hlavičky“) je řeč CSS. Navrhuju „nové“ / „oprava“ a u D13 „Pole Přidat na nákup bude o kus nižší a plus kousek dál od pole.“

**Verdikt: pustit s úpravou** (shrnutí podle bodu 5, strop šířky toastu podle bodu 1, oprava zmínky o Knižních nákupech; bod 3 stačí poznámkou v README).

---

## Příloha: podněty vývojáře (17. 12. 2026, beze změny)

Vývojář, 17. 12. 2026. Stav: **návrh pro relaci Design systém**, nic se nemění (CLAUDE.md Minie, pravidlo 12). Vedoucí rozhodla 17. 12. (Q5 v `zakazky/domov/ROZHODNUTI.md`): vypnuté zaškrtávátko musí vypadat jako vypnuté; Smaragd na to styl nemá, proto zápis sem a do té doby jen `disabled` bez vlastního CSS.

### D9 · Vypnuté zaškrtávátko v `.ukol`

- **Nález:** `komponenty.css` 1.4 má vzhled vypnutého stavu jen u tlačítka (`.tlacitko[disabled] { opacity: .45; pointer-events: none; }`, ř. 99). `.ukol input:disabled` vypadá stejně jako zapnuté zaškrtávátko a kurzor je dál `pointer`.
- **Kde je potřeba:** Domov, featura 1 (odškrtnutí sdílených Připomínek, `~/kod/domov/app/app.js`, `radekPripominka`). Zaškrtávátko je vypnuté u:
  - opakované připomínky, dokud Vojta neověří kritérium 3 (pojistka vedoucí, příznak `~/minie/stav/pripominky-opakovane-ok`),
  - položky z kalendáře v Doma › Dnes a položky, kterou starší export nezná,
  - všech položek offline.
  Klepnutí na řádek řekne toastem proč; podle vzhledu to dnes ale nikdo nepozná.
- **Návrh (k posouzení správcem):**
  ```css
  .ukol:has(> input:disabled) { cursor: default; }
  .ukol input:disabled { opacity: .45; cursor: default; }
  ```
  Text řádku zůstává plně čitelný (je to informace, jen ji nejde odškrtnout v Domově), ztlumí se jen čtvereček. `:has()` samostatně, ne v seznamu selektorů (pravidlo 1.3). Kontrast: rámeček `--srst` na 45 % je dekorace stavu, ne text, takže P1 se neměří; ověřit, že je vidět v tmavém režimu.
- **Alternativa:** místo zaškrtávátka u nezapisovatelných řádků nic (jen text). Porušilo by to „v jednom seznamu je jeden typ řádku“ a posunulo text proti ostatním řádkům.
- **Ověření po zápisu:** Domov `?test=1&pripominky=1#ukoly-doma` na 390 a 360, světlý i tmavý: opakované položky mají ztlumený čtvereček, zapnuté plný; prohlizec.js zelené.

### D10 · Odstup podnadpisu `h3` uvnitř karty

Vývojář, 17. 12. 2026, featura 4 Domova (Kalendář na týden). Návrh pro relaci Design systém, nic se nemění.

- **Nález:** `komponenty.css` 1.4 dává `h3` jen velikost a `margin: 0` (ř. 16 a 19). Uvnitř `.karta` pro `h3` žádný odstup není (`.karta > h2` ho má, ř. 44). Když karta obsahuje víc bloků s podnadpisem, sedí další podnadpis těsně pod posledním `.radek` předchozího bloku (jen `padding` řádku, 8 px), takže je vizuálně blíž předchozímu dni než svým řádkům.
- **Kde je potřeba:** Domov, Úkoly › Doma › „V kalendáři“ (`~/kod/domov/app/app.js`, `skupinaKalendar`). Podnadpisy dnů „Dnes“, „Zítra · pá 18. 12.“, „So 19. 12.“ jsou podle FEATURY 4.3 `h3` v kartě, další dny i uvnitř `details`.
- **Návrh (k posouzení správcem):**
  ```css
  .karta > h3:not(:first-child), .karta details > h3 { margin-top: var(--m-3); }
  ```
  První podnadpis v kartě zůstane u horní hrany (odstup dává `padding` karty). Druhý selektor pokryje dny ve sbaleném `details` (tam `h3` nejsou přímí potomci karty).
- **Alternativa:** každý den jako samostatná karta s `.oddil`. Prodlouží sekci o okraje karet (na 360 px a 130 % je Doma v nejhorší den už 2,38 obrazovky) a rozbije „jedna skupina = jedna karta“ z FEATURY 4.2.
- **Ověření po zápisu:** Domov `?test=1&kalendar=nejhorsi#ukoly-kalendar` na 390 a 360, 100 a 130 %, „Další dny“ rozbalené: mezi posledním řádkem dne a dalším podnadpisem je viditelně větší mezera než mezi podnadpisem a jeho řádkem; prohlizec.js zelené; Úkoly › Doma prodlouženy nejvýš o 12 px × (počet dnů − 1).

### D11 · Toast se zalamuje do poloviny šířky okna

Vývojář, 17. 12. 2026, featura 3 a 5 Domova (Soutěže). Návrh pro relaci Design systém, nic se nemění.

- **Nález:** `komponenty.css` 1.4, `.toast` (ř. 184–189) má `position: fixed; left: 50%` a `max-width: calc(100% - 24px)`, ale žádnou šířku. Absolutně umístěný prvek s `left: 50%` a `right: auto` se zmenší na obsah nejvýš do zbytku šířky od `left`, tedy do 50 % okna. Na 390 px má toast nejvýš ~195 px a text „Zapsáno · Minie to ráno převezme do trackeru.“ s akcí Vrátit se zalomí do 5 řádků (ověřeno v iframe 390 × 844). Týká se i dnešních toastů featury 1 („Odškrtnuto · zapíšu do Připomínek.“ + Vrátit, 3 řádky).
- **Kde je potřeba:** Domov, `toast()` v `~/kod/domov/app/app.js` (Soutěže: Odesláno, Vynechat, Uplatněno; Připomínky).
- **Návrh (k posouzení správcem):**
  ```css
  .toast { width: max-content; }
  ```
  `max-width: calc(100% - 24px)` zůstává, takže dlouhý text se zalomí až u okrajů okna. Na střed dál `left: 50%` + `translate(-50%)`.
- **Ověření po zápisu:** Domov `?test=1&souteze=nejhorsi#souteze` na 390 a 360, 100 a 130 %: Odesláno v listu → toast na 1–2 řádky, Vrátit klikatelné (44 px), nepřetéká okno.

### D12 · Řádek-odkaz s hodnotou vpravo (`a.radek` + `.vpravo` + šipka)

Vývojář, 17. 12. 2026, featura 3 a 5 Domova. Návrh pro relaci Design systém, nic se nemění.

- **Nález:** `.radek` je `display: flex; justify-content: space-between`. `a.radek` má dvě děti (text, šipka `dal`), ale řádek s termínem vpravo (FEATURY 3.3 a 5.3: text, `.vpravo` „do 28. 12.“ nebo `.stitek`, šipka) má tři. S `space-between` se prostřední `.vpravo` posadí doprostřed volného místa, když je text krátký, protože text nemá `flex: 1`.
- **Jak je to teď postavené (bez nového CSS):** šipka je uvnitř `span.vpravo` (`vpravoDal()` v app.js), takže řádek má zase dvě děti. Funguje, ale šipka pak sedí na účaří textu `.vpravo`, ne na středu řádku jako u ostatních `a.radek` (vizuálně o ~1 px výš, na 390 nepoznat).
- **Návrh (k posouzení správcem):**
  ```css
  a.radek > :first-child { flex: 1; }
  ```
  Text vyplní řádek, `.vpravo` i šipka zůstanou vpravo a šipka se zarovná jako jinde. Pak by šla šipka vrátit jako přímé dítě `a.radek`.
- **Ověření po zápisu:** Domov `?test=1&souteze=den&vyhry=1#souteze` na 390 a 360: termíny a štítky v Na vás a K uplatnění zarovnané vpravo pod sebou, šipky v jedné svislé řadě s ostatními `a.radek`.

### D13 · Pole s akcí na jednom řádku (`.pole` + `.tlacitko.ikonove`)

Vývojář, 17. 12. 2026, featura 2 Domova (Přidat na nákup). Návrh pro relaci Design systém, nic se nemění.

- **Nález:** Smaragd 1.4 má `.pole` (popisek nad polem, `input` na 100 % šířky) a `.tlacitko.ikonove`, ale nic, co je dá vedle sebe. Šablona Seznam přitom počítá s polem „Přidat…“ (README, Seznam bod 3) a README říká „Přidávání řeší pole nahoře seznamu“. `.radek` je flex, ale `align-items: baseline`, takže ikonové tlačítko (jen SVG, bez textu) sedí o 5 px výš než pole (změřeno v iframe 390: pole 252–298, tlačítko 253–297 až s `.hlavicka-pod`, s `.radek` 256–302 proti 252–296).
- **Kde je potřeba:** Domov, Nákupy › „Přidat na nákup“ (`~/kod/domov/app/app.js`, `polePridat`). Teď postaveno jako `<div class="pole"><span>Přidat na nákup</span><form class="hlavicka-pod">input + button</form></div>`, tedy třída hlavičky použitá na formulář (flex, na střed, mezera 4 px). Funguje, ale je to zneužití názvu.
- **Návrh (k posouzení správcem):**
  ```css
  .pole-akce { display: flex; align-items: center; gap: var(--m-2); }
  .pole-akce > input { flex: 1; min-width: 0; }
  ```
  Použití: `<label class="pole"><span>Přidat na nákup</span><span class="pole-akce"><input …><button class="tlacitko ikonove" …></button></span></label>` (nebo `form.pole-akce`). Mezera 8 jako u `.tlacitka`.
- **Alternativa:** bez tlačítka, jen Enter (`enterkeyhint="send"`). Na mobilu funguje, ale na Macu a pro čtečku chybí viditelná akce; FEATURY 2.3 tlačítko chce.
- **Ověření po zápisu:** Domov `?test=1&pripominky=1#nakupy` na 390 a 360, 100 a 130 %, světlý i tmavý: pole a plus na jedné ose (střed ± 1 px), plus 44 × 44, pole se nezúží pod ~200 px; prohlizec.js zelené.

## Úpravy po kritikovi (vedoucí, 17. 12.)
- **D11:** `.toast { width: max-content; max-width: min(calc(100% - 24px), 36rem); }`. Na velké obrazovce se toast roztáhne nejvýš přes zhruba půl šířky.
- **D10:** selektor se obalí do `:where(.karta > h3:not(:first-child), .karta > details > :not(summary) + h3) { margin-top: var(--m-3); }`, aby měl nulovou specificitu a nepřepsal `.md h3` ani `.oddil`.
- **D12:** v textu návrhu oprava `div.radek` → `.radek` (pravidlo zůstává `.radek > .vpravo { margin-left: auto; }`).
- Shrnutí pro Vojtu je přepsané podle kritika: „nové“ a „oprava“ místo „ok“, bez CSS řeči.
