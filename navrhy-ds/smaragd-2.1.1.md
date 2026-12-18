# Smaragd 2.1.1 · list na 704–839 px dostane tvar skla (oprava 2.0)

Stav: návrh, čeká na Vojtovo OK. Smaragd zatím beze změny.

## Chyba
Ve 2.0 (komponenty.css, oddíl „S3, S5, S8“) má plovoucí tvar listu jen `max-width: 703px` (rohy 32, 8 px od kraje) a `min-width: 840px` (rohy 28, 12 px). Pásmo 704–839 px (list v počátečním sloupci podle D23 z 1.7) zůstalo bez pravidla: sklo ano, ale rohy jen nahoře 24 px a list leží na spodní hraně. Porušuje S5 (soustředné rohy) a S8 (odsazení listu 8 px). Vzniklo tak, že hranice 703/704 převzala hranici D23, ale střední pásmo nikdo nedoplnil.

Změřeno na Domově 18. 12. (test Soutěže, Všechny i e-mail TEST-05): 720 px světlý LTR i tmavý RTL: x 32–348 / 372–688, dole 0, rohy `24px 24px 0 0`. 390 a 1280 px jsou v pořádku (dole 8 / 12, rohy 32 / 28).

## Oprava (jedno pravidlo za blok 2.0)
```css
@media (min-width: 704px) and (max-width: 839px) {
  .list-pozadi { padding-block-end: calc(8px + env(safe-area-inset-bottom)); }
  .list { border-radius: 32px; padding-bottom: var(--m-4); }
}
```
Boční odsazení zůstává z D23 (počáteční sloupec, přes střed nic). Rohy 32 jako u 600–703, protože jde pořád o list zespodu, ne boční list široké třídy.

Ověřeno vložením do Domova: 720 LTR i RTL dole 8, rohy 32, přes střed ne, nepřetéká; 800 px x 32–388, totéž; 390 a 1280 beze změny.

## Otázka pro Vojtu
Opravit list na 704–839 px podle 2.1.1 (rohy 32 všude, 8 px nad spodní hranou)? Doporučuji ano, je to dírka ve 2.0, ne nové pravidlo.
