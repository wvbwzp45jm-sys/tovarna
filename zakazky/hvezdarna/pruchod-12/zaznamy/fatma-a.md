# Fatma A, průchod 12 (commit c2cf164, kopie dist/pruchod-d3)

Turečtina, 360×740, pásmo Europe/Prague (hra mě umístila na 50° s. š., město si vybrat nejde). Release port 18808, atrapa 18908. Vstup byl syntetickými tahy a klepnutími v prohlížeči, ne prstem.

## Část A: hraju sama

### 1. návštěva (čistá instalace, ?lang=tr)
- Hned tah na Kassiopeii, řádek „Dil: Türkçe“, zelená hvězda, „Yıldızdan yıldıza çiz.“. Bez registrace a bez čekání, to se mi líbí.
- Tah po úsecích šel, po přerušení „Ruchbah yıldızından devam et. Acele yok.“ a „Yeter“.
- „Tamam: Kassiopeia“, 3 hvězdy, +100 světla, „Kartı aç“. Karta má fotku, příběh a jiné oblohy. Píše 50° šířky, já jsem v Istanbulu.
- Mapa „Şimdi nereye?“, světové strany K/D/B/G sedí.
- Arabacı 1/2: chvíli bez nápovědy, kde začít. Znovunačtení uprostřed tahu (jako přestup v metru) nechalo spojené čáry. Tohle je pro mě nejdůležitější.
- „Parça haritalandı“, čas dalšího kousku, „İyi geceler“ vrátí na mapu. Appku prostě zavřu.

### 2. návštěva (+13 h)
- „Tekrar hoş geldin“, přibyly 3 kousky, žádný souhlas s reklamou (web).
- „Bu gece“ a obchod Gökyüzleri jsou turecky, čínská ukázka zdarma. Ceny se nenačetly. Na Androidu píše „App Store üzerinden“.
- „Deneme: Büyükayı“ vypadá jako zašedlý text, ne tlačítko. Ukázka asi 3 až 5 s ukazuje černou oblohu.

### 3. návštěva (+37 h)
- „Hızlı test“, 3 otázky, „Test: 3’te 3, +20 ışık“. Věta „Birkaç gün içinde: …“ mi neřekla, co bude.

### Kde bych skončila a jestli se vrátím
Neskončila bych. Vrátím se: drží postup po přerušení, nic mi nevyskakuje a jede i po vypnutí sítě (po načtení). Vadí mi, že nevyberu Istanbul (v bezplatné obloze jen šířka; město jde jen v placené „Benim gecem“).

## Chyby (rozpor se soupisem nebo textem hry)

| položka | co se stalo | jak to zopakovat | závažnost | důkaz |
|---|---|---|---|---|
| F44 / D2 #39 | Štítek „Berrak Gece · fazladan +N ışık“ je pod přilepenými tlačítky, list nejde posunout (scrollHeight = clientHeight) | 360×740, dohrát Yengeç, rozbalit výsledek, „Berrak Gece ×2“ | drobná (2× zopakováno) | snimky/fatma-a/jasna-noc-stitek-zopakovano.jpg |
| O30 / #11 | tr: v seznamu nocí „Ünlü geceler“ jsou „Kaynaklar ve lisanslar“ s českými větami („staženo“, „dílo vlády USA, volné“). Detail téže oblohy je turecky | atrapa, koupit Ünlü geceler, „Benim gecem“ řádek na mapě, rozbalit zdroje | drobná | snimky/fatma-a/slavne-noci-zdroje-cesky-v-tr.jpg |
| O31 / F70 | Záhlaví na 360 px usekne datum a čas („26.04.1986 23…“), u Halleyovy noci i na 3 řádcích | atrapa, „Benim gecem“ nebo Halley | drobná | snimky/fatma-a/benim-gecem-hud-orizly-cas.jpg |
| F58 | Atlas Messier píše u M 40 „açık küme“ (otevřená hvězdokupa); M 40 je dvojhvězda | 88/88, atlas, M 40 | drobná | text atlasu |
| F70 | V seznamu nocí štítek „Oynuyorsun“ zúží text hrané noci na půlku šířky | atrapa, seznam Ünlü geceler, 360 px | drobná | popis: sloupec asi 160 px, štítek vpravo uprostřed |
| F98 (jen atrapa) | „Store review page (after release)“ anglicky, hned ho přepíše hláška mapy (ve výsledku) | atrapa, „Oyun hoşuna gidiyor mu?“ | drobná, zástupný text | text toastu |
| F54 (otázka #13) | Kalendář rojů není, jen „Sıradaki olay“ | „Bu gece“ | drobná | text obrazovky |

## Záměr nebo vzhled (můj názor)
- Bezplatná obloha nedovolí vybrat město, jen šířku.
- Na webu pro Android „App Store üzerinden“; ceny „Fiyat şu anda yüklenemiyor“ (release).
- Vypnutý hlavní přepínač upozornění nechá podpřepínače zeleně zapnuté.
- „Benim gecem“: řádky souhvězdí píšou viditelnost „Bu gece“ (dnešní noc), ne zvolené noci.
- „gerisi beklesin“ zní v turečtině divně; „Test: … Birkaç gün içinde“ není jasné.
- Hvězdy (Vega, Capella) nejdou hledat (otázka #13).
- Statistiky k odeslání obsahují „mock“.
- 320 px, velké písmo: šipka u „Gökyüzü/空“ se zalomí na vlastní řádek.

## Ověření oprav

| číslo | výsledek | důkaz |
|---|---|---|
| 1 | drží | „Perseus, zbytek počká“, meta.rozdelane, po reloadu se kreslí jen zbytek |
| 2 | drží | šířka 50° j. š.: dokončená zůstala |
| 4 | drží | se zálohou i bez ní hláška, poškozený klíč nepřepsán |
| 5 | drží | offline karta, Oblohy a Zdroje: „Şu anda yüklenemedi. Tekrar dene.“ |
| 6 | drží | odchod z ukázky vrátil základní oblohu, postup beze změny |
| 7 | drží | 200 %: souhlas jde posunout, „Tümünü reddet“ dosažitelné |
| 8 | drží | 200 %: záhlaví, tlačítka i „Kart açıldı“ pod nadpisem |
| 9 | drží | 740×360: hlavní tlačítko vidět |
| 10 | drží | v release Zdroje a Soukromí bez vývojářského textu |
| 11 | drží zčásti | Zdroje, obchod i jména turecky; české zdroje v seznamu Ünlü geceler (viz chyby) |
| 12 | drží, jen co jsem viděla | „%13“ správně; hlášky při omezeném pohybu a velkém písmu čekají na klepnutí |
| 14 | drží | po vynechaném dni „Seri: 6“ |
| 16 | drží | 840 a 1024 px: menu se otevře, panel nepřekrývá lištu (při písmu 200 %) |
| 17 | drží | „Koç“ i „koc“ najde jen Koç |
| 18 | drží | release: jen turecká věta |
| 20 | drží | „どこ？“ a „Yeter“ se nelámou |
| 21 | drží | „8 sa“ |
| 22 | drží | 320 px s velkým písmem: záhlaví neuseknuté |
| 23 | drží | dlaždice Gecenin fotoğrafı „8 sa“ a „8 sa 0 dk“ |
| 24 | drží | po vypnutí podvržené polohy se vrátila ruční polokoule |
| 25 | drží | id release: „Game belum berjalan…“ bez výpisu (atrapa výpis ukazuje) |
| 26 | drží | „piece 2 of 3“ (en), „bagian 2 dari 3“ (id, 412 px), písmo 200 % |
| 27 | drží | věta o odemčení jen jednou |
| 28 | drží | od 840 px „Başlığa dokun“ |
| 29 | nešlo ověřit | jazyková otázka (indonéština) |
| 30 | nešlo ověřit | jednorázové, postup opakování nemám |
| 34 | drží | de „Sti“: jen Stier a Grabstichel a objekty |
| 35 | drží | 8 sa / 8 sa 0 dk |
| 36 | drží | získané hvězdy oranžové |
| 37 | drží | „Elle seçilen enlem“ |
| 38 | drží | de „ohne Licht“ neuseknuté (360 px, 200 %) |
| 39 | nedrží | viz chyby |
| 40 | drží zčásti | prázdný filtr a statistiky bez češtiny; M 56 a de „Spieltag“ jsem neotvírala |
| 41 | drží | 200 %: štítek pod nadpisem |
| 42 | drží | hi „इन्डस तारामंडल“, soukromí s „।“; ar „3 أشكال“ |
| 43 | drží | ja 320 px, 200 %: nadpis vodorovně |
| 44 | drží | 200 % (tr, ja): název v záhlaví neuseknutý |
| 45 | drží | ja atlas: „M 24, 恒星雲“, bez angličtiny |
| 13, 15, 19, 31, 32, 33, 46 | otázka | jen číslo (46: obdélník prachu je vidět dál) |

## Čím jsem si průchod zjednodušila
- Část B hlavně na připravených stavech (uložení upravené na parametry.json) a na atrapě; v JSON „připravený stav“. Nákupy jsou atrapa.
- Offline, skrytí záložky, posun hodin, omezený pohyb a zablokované soubory jsem podvrhla v prohlížeči.
- „200 % z telefonu“ je kořenové písmo nebo volba písma v uložení, ne skutečný systém.
- T položky (18) jen telefon. Ticho 22–7 u plánu upozornění a kroužek příštího Messiera na mapě jsem neměřila.
