# Kenji A, průchod 12, sestavení 73a3d7f (dist/pruchod-d2)

2026-12-22, 03:54 až 04:46. Kenji A: 29 let, Osaka, japonština, Android 412 px, fronta v konbini, pravá ruka, 1 až 2 minuty, trpělivost 60 s, reklamy nesnese. Release localhost:18804 (část A), atrapa localhost:18904 (část B).

## Jak bylo testováno (omezení)

- Vestavěný prohlížeč, šířka 412 px emulovaná. Panel je skrytý, v části B proto `requestAnimationFrame` nahrazen časovačem (16 ms). V části A nahrazen nebyl.
- Tahy v části B většinou umělými dotykovými událostmi ze skriptu, ne prstem.
- Časové pásmo prohlížeče je Evropa/Praha, hra počítá 50° s. š., ne Osaku. Chování v japonském pásmu neověřeno.
- V části B připravené stavy (posun času a uložení podle STAVY.md) a nahrazené funkce (poloha, sdílení, schránka, síť, vibrace, zvuk).
- Skutečný telefon, zvuk sluchem, pocit z vibrace a plynulost animací: neověřeno.

## Část A: hraní za Kenjiho (bez soupisu)

| # | Co vidím | Co čekám / co mě zmátlo |
|---|---|---|
| 1 | Po spuštění hned tah: カシオペヤ座, „1個中1個目のかけら“, 星から星へなぞろう, dole volba jazyka. Žádný souhlas, žádné menu. | Dobré, japonsky a hned. |
| 2 | Táhnu po čárkách, v půlce nápověda „Ruchbahから続けよう“ a tlačítko もう十分. | Latinské jméno hvězdy v japonské větě. |
| 3 | Asi do 30 s: 完成, カード解放, +99 ひかり. | Odměna přišla rychle, to mě udrží. |
| 4 | Karta: fotka s autorem, příběhy, jiné kultury, „váš kraj (50° s. š.)“. | Jsem z Osaky, 50° nesedí (zčásti vliv pásma prohlížeče). Text dlouhý, do fronty nepřečtu. |
| 5 | Výběr dalšího, Auriga na 2 kousky, 完璧なひと筆！, おやすみなさい. | V dlaždici přesnosti šedé hvězdy, i když pod ní mám 3 oranžové. |
| 6 | Po 1 až 2 minutách: „選択済み · 次のかけらまで44分“. | **Tady Kenji zavře hru.** Čekat 44 minut nebude a nic jiného mu obrazovka výrazně nenabízí. |
| 7 | Menu: 星座 1/88, ひかりで, あそびかた, 設定. | V ひかりで je kousek „ピース“, jinde „かけら“. Obchod v 1. návštěvě není. |
| 8 | 2. návštěva (+5 h): rovnou tah, „3 nové kousky“. Aries, Perseus. | Příjemné. „空：Today's sky (IAU)“ anglicky. |
| 9 | 3. návštěva (+29 h): nabídka kvízu (すぐ遊ぶ), Perseus, Býk, po tahu „明るい夜 ×2 · 広告“. | Reklamu nechci, naštěstí je dobrovolná a malá. Hotové souhvězdí pod obzorem na mapě nevyniká, vysvětluje to jen text. |

**Kde by skončil:** v první návštěvě po vyčerpání kousků (bod 6). Jinde ho nic nezastavilo, žádná vynucená reklama.
**Vrátil by se:** spíš ano, na krátké „3 nové kousky“ ve frontě. Po týdnu si nejsem jistý: tah je stále stejný a karty jsou dlouhé. Bez upozornění by zapomněl.

## Chyby (rozpor se soupisem nebo textem hry)

| Položka | Co se stalo | Jak zopakovat | Závažnost | Důkaz |
|---|---|---|---|---|
| S49, S44 | 320 px a 160 %: nadpis „次はどこへ?“ stojí svisle po jednom znaku, vytlačí ho štítek s počtem kousků. Na 360 px se láme uprostřed slova. | Šířka 320, Nastavení 160 %, mapa s připravenými kousky. 2× na čistém stavu. | vážná | snimky/kenji-a/01-nadpis-svisle-320px-160.jpg |
| F53 | Filtr 途中 bez rozdělaných a s prázdným hledáním píše „見つかりません。ほかの名前を試してください。“. | Atlas, filtr 途中. 2×. | drobná | doslovný text |
| S45 | 200 %: v záhlaví výsledku „Mira…“. | Kořenové písmo 200 %, po tahu. | drobná | 02-mirasky-orez-200.jpg |
| S45 | 200 %: šipka mimo výřez se zalomí „→ ほ / か3個“. | Kořenové písmo 200 %, rozdělaný tah, přiblížit. Jednou. | drobná | 03-sipka-zalomena-200.jpg |
| S49 | 360 px, běžné písmo: název v záhlaví „Northern Dip…“, popis zkrácený na „1/1“. | Čínská obloha, rozdělaný tah, šířka 360. Jednou. | drobná | 05-nazev-oriznuty-360.jpg |
| O08 | Karta snímku: popisek „8時間0分“, dlaždice „7 h“; „h“ není přeložené. | Recept O08. Jednou, nejspíš jen v poslední půlminutě hodiny. | drobná | doslovný text |
| F95 | Odesílaná statistika má české věty „(bez zpětné vazby)“, „analytika: 0 událostí“. | Nastavení, poslat zpětnou vazbu (sdílení zachyceno). | drobná | doslovný text |
| S47 | V japonském atlasu je M 24 „Sagittarius Star Cloud“ anglicky. | Messierův katalog. | drobná (jazyky) | doslovný text |

## Záměr nebo vzhled (názor persony)

- Vrstva prachu v mlhovině je ostrý obdélník s rovnými hranami, vypadá jako nenačtený obrázek (2×, snimky/kenji-a/04-prach-obdelnik.jpg).
- Dlaždice 正確さ: hvězdy šedé i při 99 %.
- Latinská jména hvězd v japonských větách; „ピース“ vedle „かけら“; tón střídá zdvořilý a hovorový.
- Na Androidu v prohlížeči text „App Storeでの1回限りの購入“.
- Jména a popisy obloh jen anglicky (podle soupisu S48 záměr). Pro japonského hráče je obchod nesrozumitelný, nic by si nekoupil.
- Zdroje a licence v japonštině z velké části česky (CHYBY 11).
- Chybový blok při nenačtených datech ukazuje i technický výpis (user agent, zásobník volání).

## Kontrola fotek Messier

- Všech 109 náhledů /messier-fotky/<id>.webp se načte (nejmenší šířka 720 px). Jen M 56 fotku nemá a karta je bez ní čistá.
- Klepnutí na náhled otevře zvětšení s plnou fotkou z webu observatoře (noirlab 56, esahubble 31, eso 18, esawebb 4). Po jedné z každého webu se načetla na 1280 px, ověřeno M 45 a M 57. Ostatní plné fotky jednotlivě neověřeny.
- Zavření tlačítkem i Escape funguje, fokus se vrací. Bez sítě (nahrazeno) zůstane náhled s „· 縮小版“.
- Fotky na kartách souhvězdí zvětšit nejdou (soupis to nežádá).

## Ověření oprav (CHYBY, stav „hotovo“)

| Číslo | Drží | Důkaz |
|---|---|---|
| 1 | drží | rozdělaný kousek uložen, po reloadu a simulovaných 20 min pokračuje |
| 2 | drží | změna šířky na 35° j., přepočet skupin: Cas, Ari, Aur, Per zůstaly hotové |
| 3 | drží | 412 → 360 → 412 uprostřed tahu: čára sedí na hvězdách |
| 4 | drží | {"a":1} i {xx: záloha a hláška; bez zálohy „進行状況を読み込めません“ |
| 5 | drží (síť nahrazena) | karta a Oblohy bez sítě: „読み込めませんでした。もう一度お試しください。“ |
| 6 | drží | ukázka má 戻る, po dohrání se vrátí vlastní obloha |
| 7 | drží | 200 %: list „広告のオプション“ se posouvá |
| 8 | drží z většiny | název v tahu celý, „カード解放“ nic nepřekrývá; „Mira…“ v záhlaví výsledku |
| 9 | drží | 840×412: hlavní tlačítko vidět, menu funguje |
| 10 | drží | release: ve zdrojích žádné jméno skriptu, v Soukromí žádné tlačítko souhlasu |
| 12 | drží, co šlo ověřit | „%25“, „Barranquilla · コロンビア“, hlášky mizí, cena větou, 88個の星座, bez vodorovného posuvu; rok a „přibyly N“ neověřeno |
| 14 | drží | série 5 → 6 po vynechaných dnech |
| 16 | drží | 840 a 1024 px: menu jde otevřít, list nepřekrývá tlačítka |
| 18 | drží (ja) | chybový blok japonsky (ale s technickým výpisem) |
| 20 | drží | 200 %: nic se neláme svisle; šipka na dva řádky (tabulka chyb) |
| 21 | drží | „7 h 60 min“ se neobjevilo; nesoulad „7 h“ a „8時間0分“ (O08) |
| 22 | drží | 320 px a 160 %: záhlaví „1個中1個目のかけら“ celé |

Řádky „jazyky“ a „otázka“ z D1, které jsem potkal: 11, 13 (jména hvězd nenajde, roje jen s rokem).

Poznámka: při psaní zápisu jsem v CHYBY.md uviděl i nové řádky D2 od ostatních. Moje nálezy vznikly dřív a nezávisle; shodují se s 35 (O08), 36 (šedé hvězdy) a 40 (prázdný filtr, čeština ve statistikách).

## Počty (215 položek)

| Skupina | našel v A: ano / ne / neověřeno | dokončil: ano / ne / neověřeno |
|---|---|---|
| O (54) | 13 / 35 / 6 | 48 / 0 / 6 |
| F (107) | 16 / 82 / 9 | 97 / 1 / 9 |
| S (54) | 8 / 43 / 3 | 50 / 0 / 4 |

- **Nedokončeno:** F52, hledání nenajde jména hvězd (Vega, シリウス).
- **Neověřeno:** 18 položek jen pro telefon (O49–O54, F71, F77, F101–F107, S07, S34, S38) a S42 (klidnost oslavy se v skrytém panelu nedá posoudit).
