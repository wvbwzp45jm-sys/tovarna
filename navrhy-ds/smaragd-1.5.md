# Návrh · Smaragd 1.5 · nálezy z featury 1 Domova (D9)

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
