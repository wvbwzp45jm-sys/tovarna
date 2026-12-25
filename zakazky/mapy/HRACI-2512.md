# Mapemo: 12 umělých hráčů na spojené verzi (25. 12. 2026)
Persony: `pravidla/hraci/HRACI-12.md` (psané pro Mirasky, situace a trpělivost platí stejně, místo oblohy kreslíš obrysy zemí). Jeden agent = jeden druh, hraje A a potom B s vyčištěným úložištěm. Dávky po dvou agentech kvůli paměti Macu. Výsledek jsou **hypotézy, váha 0**, chyby v appce jsou skutečné chyby.

## Kde
- `http://localhost:18795/dist/overeni-mapy/hraci-<číslo>/index.html?test=1&lang=<cs|en>`, vlastní záložka, velikost a písmo podle persony. Kopie má vlastní klíče úložiště. Před hraním ho vyčisti jen pro předponu své kopie (`mapemo-h<číslo>:`).
- Jazyky hráč zatím vidí jen česky a anglicky. Kenji, Fatma, Dewi a Lukas hrají anglicky, chybějící jazyk do nálezů nepiš, víme o něm.
- Kreslí se tahem: `tahni(cara(chyba))` z `pomoc-zk.js` (chyba v jednotkách podle ruky persony: 4 pečlivý, 10 běžný, 20 třes nebo spěch). Kde to jde, klepej opravdu na souřadnice, ne přes `mapemo.*`. Další den: `mapemo.posunDen(1)`.
- Nedívej se do kódu ani dokumentace, dokud nedohraješ. Pak smíš chybu dohledat.

## Co odehrát (A i B)
1. První návštěva od prvního spuštění, dokud by persona přirozeně neodešla. Zapiš, co čekala a co se stalo.
2. Druhý, třetí a pátý den: vrátí se? Co ji vede a co ji zastaví? Projdi i „Jeden kus“ a nabídku měst, když ji potká.
3. Karty: našla je, přečetla, vrátila se k nim?
4. Podle persony: přerušení uprostřed kreslení, zvuk, písmo 200 %, noc, spěch, honba za třemi hvězdami.
5. Sdílení obrázku: všimla si, chtěla by?

## Zpráva, nejvýš 30 řádků
- Chyby (jistá chyba / matoucí / vkus), každá s obrazovkou, postupem k zopakování a snímkem do `~/minie/data/hlaseni/mapemo-hraci/`.
- Kde by persona hru zavřela a proč, doslovnou větou. Co ji potěšilo.
- Vrátila by se zítra a za týden? A a B zvlášť, rozdíl mezi nimi.
- Nejvýš tři návrhy podle dopadu. Co jsi nemohl(a) ověřit.
Nic neopravuj, nic necommituj, cizí záložky nezavírej, nic nestahuj, na konci vrať velikost okna na desktop.
