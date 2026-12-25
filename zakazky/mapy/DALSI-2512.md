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

## Část 3: onboarding, co po prohlídce 25. 12. chybí (větev `dalsi`, po části 1)
Kroky 1 až 8 z Výzkumu v main jsou a fungují (prošla vedoucí: Česko, bez čáry, mapa, Slovensko, odchod, druhý den). Neměnit. Chybí vedení po první návštěvě:
0. **Platí i doplněk Výzkumu** `~/kod/vyzkum/prilezitosti/slepe-mapy/onboarding/DOPLNEK-2026-12-25.md`: body 1 až 6 a Drobnosti udělej podle něj, s jeho texty (délku a přeložitelnost dolaď). Bod 3 (stupeň S méně body při prvním opakování) jen u prvních dvou tvarů nového hráče a uznat ho jako zpaměti jen u nich, úpravou v `app/`, ne v `jadro/`. Rozehraným hráčům se rozvrh ani stupně nezmění. U Ruska zjisti z dat, jestli chybí v oblasti a počtu schválně (hledej v komentářích, `zakazky/mapy/ROZHODNUTI.md` a OBLASTI.md Výzkumu); když ne, oprav, když ano, nech a napiš proč. Kde se body níž s doplňkem kříží, platí doplněk.
1. **Prvních pět nových tvarů jsou země,** řeka přijde nejdřív jako šestá (dnes už třetí tlačítko nabízí Vltavu, zatímco mapa vybízí k sousedům). Když hráč nahoře v Atlasu sám vybral řeky, platí jeho výběr. Tlačítko „Nový tvar“ a zvýraznění na mapě říkají totéž.
2. **První „Jeden kus“:** jednou věta, že se kreslí jen oranžový kus z malé mapky.
3. **Když hráč v „Jednom kuse“ obkreslí celou zemi nebo výrazně víc než kus:** dnes dostane 0 % a „Vedle asi o 356 km“. Má se vyhodnotit ta část čáry, která ke kusu patří, když ji jde jednoznačně najít, jinak věta „Stačí jen oranžový kus.“ a nový pokus bez zápisu výsledku. `jadro/` neměnit, udělej to před voláním hodnocení.
4. **Města poprvé:** po dokončené dávce druhého nebo pozdějšího dne, když hráč umí aspoň dvě země a města ještě neotevřel, jednou nabídka na konci dne: najít v zemi, kterou zná, pět největších měst. Jedno vedlejší tlačítko, jen jednou.
5. Všechny jednorázové věty si pamatuje jedno místo ve stavu (`stav.videl`), Developer „Start as a new user“ je vrátí. Víc než jedna najednou se neukáže.
6. Test projde prvních pět dní nového hráče: pořadí tvarů, kdy která věta přijde, každá nejvýš jednou.

## Část 4: tablet a na šířku (větev `dalsi`, po části 3)
Rozložení pro 768 i 1280 px už existuje. Dodělat:
1. Karta země na střední a široké: dva samostatné sloupce, ať pod „Jak tvar poznáš“ nezůstává díra.
2. Nastavení, licence, přenos, vzkazy a přehled karet: šířka pro čtení nejvýš 720 px, na střed. Přehled karet smí mít na široké dva sloupce.
3. Listy zespodu na 704 až 839 px v počátečním sloupci podle Smaragdu.
4. Kreslení na široké: text a tlačítka v panelu u sebe, ne na opačných koncích.
5. Snímky 768 × 1024, 1024 × 768, 1280 × 800 a 844 × 390 všech obrazovek, písmo 100 i 200 %, bez přetečení.

## Část 5: příprava na 20 jazyků (větev `jazyky`, `~/kod/mapy-jazyky`)
Kódy jako u Mirasek: ar, cs, de, en, es, fr, hi, id, it, ja, ko, nl, pl, pt-BR, ru, th, tr, vi, zh-Hans, zh-Hant. **Hráči zůstává jen čeština a angličtina**, ostatní jsou za seznamem v `prepinace.js` a jdou vyzkoušet přes `?lang=` ve zkušebním sestavení. Obchodní sestavení nezapnuté jazyky vůbec nenese.
1. **Obsah po jazycích.** Dnes má `data/obsah.json` a `data/mesta/*.json` jména v {cs,en} uvnitř. Přidej vrstvu `data/jazyky/<jazyk>.json` = {"tvary": {id: jméno}, "mesta": {"země/slug": jméno}, "vety": {id: věta}, "kusy": {id: [{jmeno, pomucka}]}}, načtenou jen pro zvolený jazyk mimo cs a en. Zdroj pravdy zůstává obsah.json. Jména tvarů a měst dodá Výzkum do `~/kod/vyzkum/prilezitosti/slepe-mapy/jmena/<jazyk>.json` (stejné klíče „tvary“ a „mesta“), skript `skripty/jazyky.py` je převezme a zkontroluje.
2. **Zpětný pád:** chybějící text → angličtina, nikdy prázdno ani klíč. Karty bez překladu ukážou angličtinu.
3. **Volba jazyka:** hráč → telefon (pt → pt-BR, zh-TW/HK → zh-Hant, jiné zh → zh-Hans) → angličtina. V Nastavení jména jazyků v nich samých.
4. **Arabština zprava:** `dir="rtl"`, logické vlastnosti v CSS, šipky Zpět a Dál otočené. Mapa, kreslení a zeměpisné strany se nezrcadlí. Čísla a jednotky v `<bdi>`.
5. **České zvláštnosti jen v češtině** (`akuzativ` v prvni.js). Projdi kód a najdi, kde se věta skládá z kousků nebo se počítá s češtinou či angličtinou (čárky, „a“, procenta, km, velká písmena), a oprav to na celou větu v jednom klíči.
6. **Písmo:** Bricolage Grotesque nemá arabštinu, hindštinu, thajštinu, japonštinu, korejštinu, čínštinu, azbuku a vietnamštinu ověř. Kde chybí, systémové písmo telefonu. Nic nestahovat. Totéž pro popisky na mapě v canvasu.
7. **Kontrola** `testy/jazyky_test.mjs`: stejné klíče, stejné proměnné {x}, množná čísla se všemi tvary, které jazyk podle `Intl.PluralRules` má, nic prázdného, délka tlačítek (nejdelší slovo se vejde na 320 px při 200 %, vzor `testy/sirky_pisma.json`). Pro ještě nepřeložené jazyky test jen vypíše, co chybí; pro zapnuté spadne.
8. Umělý jazyk `xx` pro zkoušku délky (texty o 40 % delší, s háčky), jen ve zkušebním sestavení.
9. `PREKLAD.md` v `~/kod/tovarna/zakazky/mapy/`: slovníček pojmů appky (obrys, kus, kroužek, karta, atlas…), tón (tykání nebo běžná zdvořilost podle jazyka, krátce, bez rodu), délky a co se nepřekládá. Podle něj budou překládat jiní.
Překlady samotné v téhle části nedělej.
