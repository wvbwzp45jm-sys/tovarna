# Rychlejší start appky (Vojta 20. 12.)

„Appka poměrně dlouho najíždí. Chtělo by to se podívat technologicky na start a urychlit ho.“

## Co víme (rychlé měření 20. 12. v náhledu na Macu, 375×700)
- 14 souborů, asi 860 kB rozbalených: hra.js 362, data.json 197, brico.woff2 90, hvezdy.bin 57, komponenty.css 47, texty 22 + 23 kB.
- Soubory stažené do 46 ms, ale načítají se za sebou: hra.js → en.json → cs.json → data.json a parametry.json → hvezdy.bin a mlecna.bin. Na telefonu přes síť se každé kolo sčítá.
- První obraz jednou za 1 036 ms, podruhé za 308 ms, bez úloh nad 50 ms. Příčina tedy NENÍ potvrzená a panel na to nestačí.
- `loadingDone` přijde až po datech, uložené hře, obloze a přípravě souhvězdí. Do té doby je jen „Načítám“.

## Změřit napřed, zvlášť pro
1. web v Domově na telefonu přes síť (zpomalené připojení a CPU 4–6×), první otevření i opakované;
2. appku iOS a Android: start procesu a WebView → první obraz → první možný tah. Časové značky zapsat do vývojářského menu, ať je Vojta přečte na telefonu. Ladicí build z Xcode startuje pomaleji než ostrý, uvádět zvlášť.

## Kandidáti na opravu (jen to, co měření potvrdí)
- načítat data, parametry, binární soubory a správný jazyk souběžně už z index.html (modulepreload, preload), ne za sebou;
- první obraz hned: pozadí, HUD a první souhvězdí dřív než zbytek oblohy, Mléčná dráha až potom;
- hra.js rozdělit: karty, album, oblohy, kvíz, kalendář a vývojářské menu až při otevření;
- data.json: jména v jazyce hráče zvlášť; kontrola komprese a cache na serveru Domova (změna serveru jen přes relaci Domov);
- nativní úvodní obrazovka plynule přejde do hry bez bliknutí, žádné umělé čekání.

## Hotovo, když
- jsou čísla před a po stejnou metodou; cíl na běžném telefonu: první obraz do 1 s, první tah do 2 s;
- první návštěva, vzhled ani pravidla se nezměnily, uložená hra se načte, offline start funguje;
- test hlídá velikost a počet souborů potřebných ke startu, aby se to nezhoršilo.
- PB14: simulátor, xcodebuild a gradle jen po jednom, v noci nebo když Mac nikdo nepoužívá.

## Doplněno: server Domova (8765, změřeno curl 20. 12.)
Posílá HTTP/1.0, bez komprese, `Cache-Control: no-cache` a bez ETag i Last-Modified v odpovědi na hra.js, data.json a texty. Web se proto pokaždé stahuje celý (~860 kB). Nejlevnější zrychlení webu: gzip nebo brotli a ETag (odpověď 304). Server patří relaci Domov, změnu domluvit tam. Na appku v telefonu to vliv nemá.

## Komprese na serveru Domova (Domov 4a5c0f1, 20. 12. večer)
Domov zapnul gzip a ETag. Změřeno GET na 127.0.0.1:8765: soubory pro start 657 → 267 kB. K tomu písmo 90 kB (komprimované už je) a cs.json 8 kB, celkem asi 365 kB místo 689 kB. Opakované otevření vrátí 304 s 0 B.
Odhad pro stejné pomalé 4G (1,6 Mbit/s): přenos 3,4 → 1,8 s, první tah při prvním otevření asi 4,0 → 2,4 s. **Je to výpočet, ne měření.** `mereni_startu.py` napodobuje starý server bez komprese, takže ho zachytit neumí. Přes Tailscale ani na telefonu neověřeno.
