# Kenji B (ja, Android 412×768, 3 minuty, reklamu snese, čekání ne)

Sestavení db6eb66 (pruchod-d4). Release http://localhost:18811 (?lang=ja), atrapa 18911. Vestavěný prohlížeč, viewport 412×768, panel skrytý, ale document.hidden=false a rAF běží (bez náhrady). Tahy v části A nástrojem (skutečné tažení), v části B hlavně syntetické PointerEvent v iframe stejného původu. Dvojice A/B není nezávislá (jiné úložiště, stejný druh).

## A. Průběh jako persona
1. Start: rovnou Kasiopeja, nahoře „カシオペヤ座 / 1個中1個目のかけら“, dole „星から星へなぞろう。“ a „言語: 日本語“. Čemu rozumí hned: tahej po tečkách.
2. Po 1. úseku „Ruchbahから続けよう。急がなくて大丈夫。“ a tlačítko もう十分. Jméno hvězdy latinkou Kenjiho nezajímá.
3. Výsledek ★★★ +100 ひかり, カードを開く. Karta celá japonsky, 次の星座を記す.
4. ぎょしゃ座 (2 kousky), po prvním „かけらを記しました“ a jediné tlačítko おやすみなさい. Mate: proč dobrou noc, když je ráno a chci další?
5. Po おやすみなさい „遊んでいなくても、星は増えていきます。“, na mapě „次のかけらまで45分“. **Tady by Kenji skončil (asi 1,5–2 min): čekání nesnese.** Dál jako kontrola: menu, atlas, ひかりで, jak hrát, nastavení, profil.
6. „ひかりで“ jako název obchodu je japonsky useknutá fráze („za světlo“). Seznam u zvěrokruhu slibuje „ひかり50で開く“, obchod pak „ještě 2 souhvězdí“.
7. Návštěva 2 (+5 h): „おかえりなさい。…かけらが3個届きました。“, dokončil Auriga, Berana, půlku Persea. Po řetězu „次のかけら“ mapa nezůstane na nově zmapovaném (Beran mimo obraz, Býk vůbec).
8. Návštěva 3 (+24 h): rychlý kvíz 3/3 (+20), dokončil Persea a Býka. Vrátil by se? Spíš jen kvůli nachystaným kouskům jednou dvakrát; 45 min čekání je pro něj důvod smazat.

Kde by persona skončila: po 2. kousku prvního sezení (asi 1,5–2 min) na „次のかけらまで45分“. Vrátil by se spíš jen jednou dvakrát.

## B. Průchod podle soupisu
Všech 215 položek je v kenji-b.json. Simulace a připravené stavy běžely na atrapě (18911), v iframe na stránce /prazdna stejného původu, tahy většinou syntetickými PointerEvent. Kde jsem hru načítal přes document.write s přepsaným fetch nebo matchMedia (O10, S28, S43), jsou některé texty anglicky; to za chybu nepovažuji.

## Chyby (rozpor se soupisem nebo textem hry)

| položka | co se stalo | jak to zopakovat | závažnost | důkaz |
|---|---|---|---|---|
| S53 | Na 70° s. š. v červnu píše 今夜の空 a karta „今夜ここでは暗くならないので、星は見えません“, ale dlaždice na mapě dál „今夜は22:10〜3:10に見え“ | Nastavení → 緯度 北緯70°, datum 20. 6. 23:00, mapa, 今夜の空, karta Kasiopeje | drobná | 2× |
| S13/F40 | Atlas u zavřeného zvěrokruhu nabízí „ひかり50で開く“ bez podmínky, obchod přitom žádá 3 hotová souhvězdí | čistý postup s 1–2 hotovými, atlas a potom ひかりで | drobná | 2× (ja, de) |
| F29 | Po řetězu „次のかけら“ výsledková mapa nezůstane na právě zmapovaném (Beran z půlky mimo obraz, Býk vůbec) | dokončit 2–3 kousky za sebou bez おやすみ | drobná | 2× v části A, na čistém stavu znovu nezkoušeno; snimky/kenji-b/a-mapa-po-ari-mimo-obraz.jpg |
| F85/S22 | V režimu Zen se po Jasné noci ukáže „明るい夜 · ひかり +119 追加“ a hláška s číslem | Zen, dokončit kousek, 明るい夜 ×2 | drobná | jednou |
| F53 | Filtr 途中 byl prázdný, i když Perseus byl zpola hotový a po přepnutí polokoule spadl do zavřené skupiny | půlka Persea, jižní polokoule, atlas → 途中 | drobná | jednou |
| F93 | Japonsky „ひかりで“ jako název obchodu je useknutá fráze; かけら a ピース pro totéž | menu; úvod kvízu, dalekohled | drobná (jazyk) | stále |
| O24 | Web na Androidu píše „App Storeでの1回限りの購入“ | detail placené oblohy (cena jen v atrapě) | drobná | stále |

## Záměr nebo vzhled (ne chyba proti soupisu)
- 45 min čekání: pro Kenjiho důvod smazat.
- „もう十分“ a pozdější pokračování spotřebuje další kousek ze zásobníku.
- Po prvním kousku ぎょしゃ座 je jediné tlačítko おやすみなさい.
- Na mapě s prázdným zásobníkem vypadá „星図に記す: …“ aktivně, teprve po klepnutí řekne „選択済み · 次のかけらまで45分“.
- Na historické noci (Slavné noci, Moje noc) dlaždice dál píšou „今夜は…“ podle dnešního data.
- Mraky jsou spíš oranžové koule. Prach v mlhovině je ostrý obdélník (CHYBY 46). Popisky souhvězdí přes čáry.
- Známé: kalendář rojů chybí (F54, CHYBY 13), Vega se nenajde (CHYBY 13), příběhy placených a čínské oblohy anglicky (CHYBY 65).

## Ověření oprav

| číslo | výsledek | důkaz |
|---|---|---|
| 1 | drží | rozdělaný kousek po obnovení zůstal (meta.rozdelane) |
| 2 | drží | po změně šířky zůstalo 3/88 a odemčené karty |
| 43 | drží | ja 320 px 160 %: nadpis mapy vodorovně |
| 47 | drží | atrapa 360×740: tlačítko i štítek „明るい夜 · ひかり +100 追加“ vidět a nezakryté po rozbalení listu |
| 48 | drží | tr a id, 5 detailů obloh: žádné české věty |
| 49 | drží (jen ja) | 360 px: datum a čas v záhlaví Slavných nocí celé; ostatních 19 jazyků neměřeno |
| 50 | drží | M 24 恒星雲, M 40 二重星, M 73 星の並び |
| 51 | drží (ja, 412 px) | štítek プレイ中 text nezužuje |
| 52 | otázka | – |
| 53 | drží (88 karet) | de, 390 px, 160 %: žádné přetečení; Messierových 110 a cs, ru neměřeno |
| 54 | drží | 844×390, 780×360, 640×360: kousek 255–277 px |
| 55 | drží | „4 z 8“, procenta ani „dnes 3×“ v Zen nejsou (nová drobnost s „+119“ výše) |
| 56 | drží (namátkou) | de atlas a ru: slova celá; automat hlásil „Sternbildern“ v Dnešní noci, okem neověřeno |
| 57 | drží | コードをコピーしました; odmítnutá schránka nezkoušena |
| 58 | soupis | chování odpovídá: spojené zůstane |
| 59 | drží | 5° j., 0°, 50° j. ráno v červnu: dlaždice i tlačítko |
| 60 | drží | 320 px 160 %: atlas vodorovně; ko, th bez svislého textu |
| 61 | drží | simulace 200 %, 320 px: štítek pod nadpisem, nadpis mapy vodorovně |
| 62 | drží | Andromeda po „空で見る“ celá |
| 63 | drží | po dílčím kousku nápověda bez sdílení |
| 64 | drží | „赤道“ |
| 65 | jazyky (schváleno) | – |
| 66 | otázka | – |
| 67 | neověřováno | stav „opravit“ |

## Neověřeno a proč
- Jen telefon (18): O49–O54, F71, F77, F101–F107, S07, S34, S38.
- S37: věta o offline u souhlasu je jen v appce.
- S42: klidnou oslavu jsem okem neposoudil.
- S48: názvy obloh jsou přeložené, anglický stav nenastal (soupis je zastaralý).

## Poznámky k běhu
- Před pokynem nestahovat jsem v release jednou klikl na „Poslat statistiky“ (F95); hra napsala, že uložila soubor, na Macu mohl vyskočit dialog. Potom jsem stahování ověřoval jen přes window.__stazeno.
- Nástroj prohlížeče mi dvakrát hlásil, že se karta „přesunula“ z jiného portu (18810, 18912) na 18811: mohla to být karta jiného hráče, kterou moje otevření přepsalo nebo na ni ukázalo. Vlastní karty jsem zavřel a servery zastavil.
- Vývojářské menu (O43) jsem otevřel až na konci, na portu 18811.
