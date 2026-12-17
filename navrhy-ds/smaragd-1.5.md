# Návrh · Smaragd 1.5 · nálezy z featur 1 a 4 Domova (D9, D10)

Vývojář, 17. 12. 2026. Stav: **návrh pro relaci Design systém**, nic se nemění (CLAUDE.md Minie, pravidlo 12). Vedoucí rozhodla 17. 12. (Q5 v `zakazky/domov/ROZHODNUTI.md`): vypnuté zaškrtávátko musí vypadat jako vypnuté; Smaragd na to styl nemá, proto zápis sem a do té doby jen `disabled` bez vlastního CSS.

## D9 · Vypnuté zaškrtávátko v `.ukol`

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

## D10 · Odstup podnadpisu `h3` uvnitř karty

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

## D11 · Toast se zalamuje do poloviny šířky okna

Vývojář, 17. 12. 2026, featura 3 a 5 Domova (Soutěže). Návrh pro relaci Design systém, nic se nemění.

- **Nález:** `komponenty.css` 1.4, `.toast` (ř. 184–189) má `position: fixed; left: 50%` a `max-width: calc(100% - 24px)`, ale žádnou šířku. Absolutně umístěný prvek s `left: 50%` a `right: auto` se zmenší na obsah nejvýš do zbytku šířky od `left`, tedy do 50 % okna. Na 390 px má toast nejvýš ~195 px a text „Zapsáno · Minie to ráno převezme do trackeru.“ s akcí Vrátit se zalomí do 5 řádků (ověřeno v iframe 390 × 844). Týká se i dnešních toastů featury 1 („Odškrtnuto · zapíšu do Připomínek.“ + Vrátit, 3 řádky).
- **Kde je potřeba:** Domov, `toast()` v `~/kod/domov/app/app.js` (Soutěže: Odesláno, Vynechat, Uplatněno; Připomínky).
- **Návrh (k posouzení správcem):**
  ```css
  .toast { width: max-content; }
  ```
  `max-width: calc(100% - 24px)` zůstává, takže dlouhý text se zalomí až u okrajů okna. Na střed dál `left: 50%` + `translate(-50%)`.
- **Ověření po zápisu:** Domov `?test=1&souteze=nejhorsi#souteze` na 390 a 360, 100 a 130 %: Odesláno v listu → toast na 1–2 řádky, Vrátit klikatelné (44 px), nepřetéká okno.

## D12 · Řádek-odkaz s hodnotou vpravo (`a.radek` + `.vpravo` + šipka)

Vývojář, 17. 12. 2026, featura 3 a 5 Domova. Návrh pro relaci Design systém, nic se nemění.

- **Nález:** `.radek` je `display: flex; justify-content: space-between`. `a.radek` má dvě děti (text, šipka `dal`), ale řádek s termínem vpravo (FEATURY 3.3 a 5.3: text, `.vpravo` „do 28. 12.“ nebo `.stitek`, šipka) má tři. S `space-between` se prostřední `.vpravo` posadí doprostřed volného místa, když je text krátký, protože text nemá `flex: 1`.
- **Jak je to teď postavené (bez nového CSS):** šipka je uvnitř `span.vpravo` (`vpravoDal()` v app.js), takže řádek má zase dvě děti. Funguje, ale šipka pak sedí na účaří textu `.vpravo`, ne na středu řádku jako u ostatních `a.radek` (vizuálně o ~1 px výš, na 390 nepoznat).
- **Návrh (k posouzení správcem):**
  ```css
  a.radek > :first-child { flex: 1; }
  ```
  Text vyplní řádek, `.vpravo` i šipka zůstanou vpravo a šipka se zarovná jako jinde. Pak by šla šipka vrátit jako přímé dítě `a.radek`.
- **Ověření po zápisu:** Domov `?test=1&souteze=den&vyhry=1#souteze` na 390 a 360: termíny a štítky v Na vás a K uplatnění zarovnané vpravo pod sebou, šipky v jedné svislé řadě s ostatními `a.radek`.
