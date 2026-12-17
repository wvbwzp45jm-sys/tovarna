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
