# Kreslí se jen hvězdy a čáry souhvězdí, kousek = jeden tah (Vojta 23. 12., ZIVE-ZADANI v3, Pořadí bod 1)

## 0. Místo
Sestavený hra.js má 5 B rezervy. Nejdřív přesunout část do líného modulu (čistý přesun, samostatný commit). Strop 286 720 B se nezvyšuje.

## 1. Bez slabých hvězd a bez kousku zdarma
- Kousky hvězd mimo čáry zmizí. Souhvězdí končí poslední čárou: hotovo, oslava, karta, atlas, počty kousků, hledání, statistiky, denní, „Zmapovat znovu“.
- Slabé hvězdy zůstávají na obloze jako pozadí.
- Snímek noci: světlo a snímek jako dnes, `postup` se nemění. Plán nesmí slibovat kousek (texty ve 20 jazycích zkontrolovat, text „Zmapovat nové hvězdy“ jen pokud sedí).
- Messier nemá čáry a zůstává, jak je.
- Beze změny: ceny, skupiny, světlo za hvězdu, čekání 45 min, stupně obtížnosti a dalekohled.

## 2. Kousek = jeden tah
- Každá čára souhvězdí je právě v jednom kousku, každý kousek jde jedním tahem, **nejvýš 8 čar všude**. Jednotný strop je schválně: rozdělení nesmí záviset na pořadí skupin, to se hráči může přepočítat. Splňuje i strop Výzkumu (12, v prvních 15 souhvězdích 8). Podle soupisu asi 162 kousků u IAU.
- Co nejméně kousků, vyrovnané délky, žádný kousek s jednou čárou, když se dá připojit jinam. Navazující kousek začíná pokud možno na už nakreslené hvězdě. Pořadí i výsledek deterministické.
- Start kousku = začátek toho tahu. Všechny oblohy, nejen IAU. Parita jadro.py a jadro.js.
- Pořadí prvních souhvězdí nech jako dnes (stav.tiery[0]), jen ho nezadrátovávej jinam.

## 3. Rozehrané hry se nesmí rozbít
- Uložení dostane značku nové verze, převod je jednou a opakovaně bezpečný. Před převodem se uloží záloha původního stavu.
- Všechny čáry nakreslené = souhvězdí hotové, i když chyběly slabé hvězdy. Karta podle dosavadních pravidel (celek ≥ 40 %, neznámý celek podle posledního kousku); souhvězdí dokončené převodem se neslaví dodatečně, jen je hotové.
- Rozdělané: nakreslené čáry se neztratí. Nový kousek je hotový, když byly všechny jeho čáry nakreslené; částečně nakreslený rozhodnout ve prospěch hráče.
- Světlo, hvězdičky, rekordy, karty, vybavení, otevřené skupiny, série a album beze změny. Rozepsaný tah nebo roj ze staré verze nesmí hru shodit.
- Platí i pro zálohu, přenosový kód a ostatní oblohy. Kód z nové verze ve staré appce: nesmí rozbít uložení (zkontrolovat a napsat).
- Celek = vážený průměr kousků, váhy podle čar.

## Testy
Všechna souhvězdí všech obloh: každá čára právě jednou, jeden tah, nejvýš 8 čar. Převod: nová hra, uprostřed každého souhvězdí, vše hotové, hotové jen čáry, Snímek noci s kouskem zdarma, stará záloha a kód. Převod dvakrát = totéž. Pak celá sada, kontrola_native.

## Výstup
- `navrhy/soupis-kresleni/rozdeleni.json` a tabulka: obloha, souhvězdí, počet hvězd na čarách, čar, kousků a čar v každém; součty. Pro Výzkum (ceny A).
- Snímky 390 px do ~/minie/data/hlaseni/: mirasky-delfin-novy.jpg (poslední čára → hotovo), mirasky-kousky-novy.jpg (Orion nebo Drak po kouscích se startem).

## Otevřené (nestavět)
Ve skupinách 4–8 má 28 z 63 souhvězdí na čarách hvězdy slabší než 4,5 mag (60 z 425, začátek hry v Praze v prosinci). Bez dalekohledu nejsou vidět. Zůstává jako dnes, start ale musí být vždy vidět. Rozhodne Vojta přes Minii.
