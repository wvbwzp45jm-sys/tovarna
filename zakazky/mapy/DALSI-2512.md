# Mapemo: další verze (25. 12. 2026, zadala Minie)
Pořadí: karty podruhé, onboarding, přenos a sdílení, tablet, příprava 18 jazyků, 12 hráčů. Základ je main `5c037b9`.

## Pravidla pro všechny části
- Pracuj jen ve své kopii a větvi, `~/kod/mapy` se nedotýkej. Žádný push, stash, reset ani přepínání větví. `node_modules` je odkaz, necommitovat.
- **Neměň** `ios/`, `android/`, `package*.json`, `capacitor.config.json`, `jadro/`, `data/tvary.json`, `skripty/testflight*`. Žádné stahování, žádný xcodebuild, gradle ani simulátor.
- Nákupy, reklama, měření ani upozornění nezapínat.
- Vzhled jen z tříd a tokenů Smaragdu (`~/minie/projekty/design-system/README.md`, oddíly Šablony obrazovek, Společné obrazovky, Karta věci). Smaragd neměň. Hexy barev nepiš.
- Texty česky i anglicky v `app/texty/{cs,en}.json`, stejné klíče a stejné proměnné. Tykání, bez rodu hráče, krátce, bez pomlček uprostřed vět. Text piš tak, aby šel přeložit do 18 jazyků: celá věta v jednom klíči, nic neskládat z kousků, množná čísla mechanismem, který už v `vytvorT` je.
- Hráč nesmí o nic přijít: starý postup `testy/ulozeni_testflight.json` se musí načíst celý.
- Start: strop 45 souborů a 1150 kB (dnes 43 a 1126 kB). Nové obrazovky načítej až při otevření (vzor `nactiMesta` v app.js).
- Dotyk aspoň 44 px, jména pro čtečku, 320 px a písmo 200 % bez přetečení, světlý i tmavý režim telefonu.
- Test ke každé nové čisté logice. Před commitem `bash testy/vse.sh` a přečíst CELÝ výpis (řádek „Skupin bez chyby“ pády node a Python testů nepočítá).
- Prohlížeč: server už běží na `http://localhost:18795` s kořenem `~/kod/mirasky`. Zkušební sestavení dej do `~/kod/mirasky/dist/overeni-mapy/<tvoje kopie>/` (`python3 -I skripty/sestav_app.py <složka>`) a otevři `…/dist/overeni-mapy/<kopie>/index.html?test=1&lang=cs`. V kopii přepiš předponu klíčů úložiště z `sedem`, ať si dvě zkoušky nepřepíšou postup. Vlastní záložka, cizí nezavírej. Když server neběží, napiš to a zkoušku nech na vedoucí.
- Commity po celcích, česky, s řádkem Co-Authored-By svého modelu.
- Zpráva na konci: hash, co je hotové, co jsi opravdu ověřil/a a jak, co ne, snímky (cesta). Nejvýš 25 řádků.

## Část 1: karty podruhé (větev `dalsi`, `~/kod/mapy-dalsi`)
1. **Všechny karty na jednom místě.** Vstup je řádek „Karty“ s počtem („12 z 303“) v Atlasu, jen když má hráč aspoň jednu a není v první návštěvě. Obrazovka podle šablony Seznam: hlavička s počtem, přepínač Všechny / Země / Řeky a ostrovy / Města, hledání (jména bez diakritiky). Napřed odemčené, naposledy získané nahoře, jestli je z čeho to poznat. Zamčené pod nimi jen se jménem a stavem „zamčená karta“, žádná fakta. Města seskupená po zemích, sbalená. Ťuknutí na odemčenou otevře kartu (`A.otevriKartu`), Zpět vrátí na stejné místo v seznamu. Zamčená řekne, jak ji získat, stejnou větou jako dnes.
2. **Zmínka po aktualizaci.** Hráči, který už něco nakreslil před touhle verzí, se v Atlasu jednou ukáže `.hlaska`: nově má každá země a velké město kartu, kolik už jich má, tlačítko „Prohlédnout“ a zavření. Po otevření nebo zavření už nikdy. Nový hráč ji neuvidí vůbec. Žádné okno přes hru.
3. **Města bez karty.** Na konci kola měst a v seznamu měst jedna tichá věta, když je v kole město bez karty: kartu má zatím prvních pět měst země. Počet neber natvrdo, spočítej z dat karet. Ťuknutí na město bez karty řekne totéž.

## Část 2: přenos na jiný telefon a sdílení obrázku (větev `prenos`, `~/kod/mapy-prenos`)
**Přenos (PLATFORMA E2).** Bez účtu a bez sítě. V Nastavení, skupina Aplikace, řádek „Přenést na jiný telefon“, vlastní obrazovka podle šablony Formulář.
- Vytvořit kód: text ke zkopírování, začíná značkou hry a verzí formátu, má kontrolní součet. Zabalit (`CompressionStream`, když je, jinak bez komprese; formát to musí říct). Vedle „Zkopírovat“, a když to telefon umí, „Poslat“ přes `navigator.share`.
- V kódu nejsou: nákupy, vzkazy vývojářům, statistiky, rozdělané tahy, posun dne z Developeru. Odemčené karty a nastavení ano, kromě jazyka.
- Načíst kód: pole, pak náhled (kolik zemí, měst a karet je v kódu a kolik je teď v telefonu), potom teprve „Nahradit postup“. Napřed zálohovat dosavadní stav a na stejné obrazovce nabídnout „Vrátit zpátky“, dokud hráč nezačne kreslit.
- Cizí, uříznutý nebo novější kód nic nepřepíše a řekne proč. Kód je cizí vstup: velikost omezit, tvar ověřit, klíče `__proto__` a podobné zahodit, texty z něj nikdy nevkládat jako HTML. Zápis před `location.reload()` ověřit čtením.
- Vzor: `~/kod/mirasky/hra/prenos.js` (jen myšlenka, sit-sdk nebrat).

**Sdílení (PLATFORMA F4).** Z výsledku kreslení a z Atlasu „Sdílet obrázek“.
- PNG 1080 × 1350: hráčova kresba na papíru (z Atlasu mapa toho, co má), jméno země, výsledek slovy nebo hvězdami tak, jak ho ukázala hra, dole „Mapemo“. Bez jména hráče, data a polohy. Barvy papíru z tokenů appky.
- Napřed náhled v listu s „Sdílet“ a „Zavřít“. `navigator.canShare({files})`, jinak stáhnout. Když v appce nejde ani jedno (Android WebView), tlačítko se nesmí ukázat: zjisti to předem.
- V první návštěvě se sdílení nenabízí.
- Vzor: `~/kod/mirasky/hra/sdileni.js`.
