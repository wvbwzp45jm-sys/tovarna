---
name: test-na-zarizeni
description: Jak továrna testuje na zařízeních (Z1 prohlížeč, Z2 simulátory, Z3 telefony Vojty a Aničky). Použij ve fázi 5 a po každé viditelné změně, před hlášením „hotovo“.
---
# Test na zařízeních

## Z1 — prohlížeč (vždy)
1. Ostrý server produktu (u Domova http://127.0.0.1:8765/), vlastní zkušební servery nespouštěj, pokud CLAUDE.md produktu neříká jinak. Před testem odregistruj service worker a smaž cache.
2. Projdi matici velikostí ze skillu `automaticke-kontroly`, na každé velikosti hlavní úkoly skutečným klikáním.
3. Snímky do `zakazky/<nazev>/snimky/<datum>-<obrazovka>-<velikost>.jpg`.
4. Po skončení vrať velikost prohlížeče na desktop.

## Z2 — simulátory (M a L před předáním, až budou nainstalované)
```bash
source ~/kod/zarizeni/prostredi.sh
emulator -list-avds                    # telefon, skladacka, tablet
emulator -avd skladacka -no-snapshot &  # jen jeden najednou, po testu adb emu kill  # Chrome na adrese přes Tailscale nebo 10.0.2.2:8765
xcrun simctl list devices available     # iOS: Safari na iPhonu a iPadu
```
Když simulátor ze sandboxu nejde spustit, napiš to do TEST.md a nepředstírej test.

## Zátěž Macu: simulátory a emulátory (Vojta, 20. 12.)
Mac byl přetížený a zamrzly Zprávy i Připomínky. Ve 9:39 běžely 2 iOS simulátory, každý přes 24 h, load average byl ~20 a Mac swapoval.
1. Platformy testuj jednu po druhé: web → iOS → Android. Dva simulátory nebo emulátory nikdy nepouštěj zároveň.
2. Hned po testu simulátor nebo emulátor vypni: `xcrun simctl shutdown all`, `adb emu kill`, `./gradlew --stop`. Když to ze sandboxu nejde, napiš do TEST.md a Vojtovi jeden řádek, co má vypnout.
3. Těžké stavby (xcodebuild, gradle, emulátor) pouštěj jen v noci nebo když Mac nikdo nepoužívá. Zátěž je ve ~/minie/stav/zatez.json.
4. Vyvíjet pro iOS a Android zároveň dál jde. Omezení platí jen pro souběžné stavby a testy.

## Z3 — skutečné telefony (předání výsledku)
Vojtovi pošli „testovací kartu“: odkaz, 3 kroky (hlavní úkoly), otázku s čísly („1 vše jasné, 2 zasekl jsem se u…“). Aničce jen přes Vojtu nebo skupinu, pokud jde o společnou věc.

## Zápis
TEST.md podle `sablony/TEST.md`. Rozpor mezi nápovědou a chováním je vždy „blokuje“. Test přes API nebo skript nenahrazuje skutečné ovládání.

## Známá omezení (z diagnózy Domova 16. 12.)
- Vestavěný prohlížeč občas sám zruší nastavenou velikost okna (skočí na 1024×768). Před každou kontrolou ověř `innerWidth` a výsledek bez správné šířky zahoď.
- Snímky širší než panel prohlížeče (1280, 820) vyjdou zmenšené na ~800 px. Pro recenzi stačí, pro měření rozměrů použij `prohlizec.js`, ne snímek.
- Po odregistrování service workeru hlásí konzole „error fetching the script“. To není chyba appky. Konzoli čti až po druhém načtení.
- Emoji z dat (názvy úkolů z ~/minie) `prohlizec.js` hlásí, ale nejsou chyba kódu. Do TEST.md je zapiš jako podnět k datům, ne jako K1.
