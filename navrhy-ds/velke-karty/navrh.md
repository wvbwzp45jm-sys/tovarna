# D29 · Velké karty projektů (návrh pro Smaragd 1.10)

Vojta 18. 12.: „dlaždice Knihy apod. držet jako velké karty přes celou obrazovku a jít víc po scrollu“.
Stav: náhled na živém Domově (vrstva `velke-karty.css` nad Smaragdem 1.9), Smaragd beze změny. Čeká na OK.

## Co se mění
- Rozcestník `.dlazdice.male` na Přehledu: místo 3 malých dlaždic v řadě jedna karta na řádek přes celou šířku sloupce.
- Karta 96 px: ikona 28 v zeleném čtverci 56 (`--hlavni-mekka`, `--zaobleni-m`), název velikostí nadpisu karty (19), pod ním jedno číslo (`550 Kč`), stín jako karta.
- „Všechny“ už není karta, jen zelený odkaz pod nimi.
- Na střední a široké dva rozcestníky vedle sebe = 2 sloupce karet (3 | 2 + Všechny).
- Pravidlo do README (šablona Přehled): Dnes a Čeká nahoře, projekty pod nimi jako velké karty; Přehled se smí scrollovat, první obrazovka ukazuje to důležité (Dnes, Čeká), projekty jsou o kus níž.

## Cena
Na telefonu se Přehled už nevejde na jednu obrazovku: projekty jsou 1 ½ obrazovky pod ohybem (5 karet ≈ 560 px). To je záměr („víc po scrollu“). Ruší se tím pravidlo 1.3 „jeden druh čísla na dlaždicích, 3 nebo 6 v řadě“.

## Navazuje v Domově (relace Domov, po OK)
- Každá karta dostane jeden řádek stavu, jako v Projektech: Knihy · 35 tipů, LEGO · 20 příležitostí, Rodokmen · 38 osob, Budovy · 5 domů. Data appka má (`D.knihy`, `D.lego`, `D.projekty`).
- Dnes a Pro Vojtu ukážou víc položek (5 místo 3), když je na co (alternativa kritika k D26).
- Cache Domova.

## Ověřeno
390 světlý a 1280 světlý v živém Domově, kontrola Továrny zelená. Snímky `prehled-390.jpg`, `prehled-1280.jpg`. Tablet a tmavý zatím ne.
