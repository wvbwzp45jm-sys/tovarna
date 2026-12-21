# Fatma B (41, Istanbul, metro bez signálu, přerušování), pruchod-d1, commit 35d588b, tr, 360×740, písmo 100 %

## Jak jsem testoval
- Port 18803 release, 18903 atrapa. Na 18803 bylo z dřívějška uložení; smazal jsem klíče hry před začátkem.
- Offline: po načtení nahrazené fetch, XHR a obrázky chybou. Protože dynamický import tím zablokovat nejde, běžel na 18803 můj server nad stejnou nezměněnou kopií, který uměl zahazovat spojení (skutečný výpadek).
- Tahy a klepnutí v listech syntetické (JS). Záložka byla viditelná. Návrat po 20 min: skrytí a posunutý Date. Časové pásmo jsem neměnil (Europe/Prague), Moje noc s obcí Istanbul.
- Síťové chování platí pro web; v appce jsou soubory uvnitř.

## Část A
1. Spuštění: rovnou tah Cassiopeia, turecky, "Dil: Türkçe". Jasné.
2. Po prvním úseku obnovení: kousek od začátku (očekávatelné, ale mrzí).
3. Výsledek +100, mapa. Na mapě latinská jména (Perseus, Auriga, Aries).
4. Aries, İyi geceler. Obchod v 1. návštěvě není, v menu ani na mapě: cíl "co se dá koupit" splnit nešlo.
5. 2. návštěva: "3 parça geldi", souhlas (i na webu zástupný text), Reddet, Auriga.
6. 3. návštěva: kvíz. Obnovení uprostřed kvízu: kvíz ten den zmizí, nevrátí se.
7. Bez sítě: tah, výsledek, mapa, Bu gece, Profil a album jdou. Karta, odkaz na obchod, zdroje a přenos mlčky selžou.
8. Obchod: názvy a popisy anglicky, ceny "nejde načíst". Fatma čte anglicky: Moje noc pochopila (vyber datum, čas a město, uvidí hvězdy, planety a Měsíc; 2,99 v atrapě, na webu koupit nejde).

**Kde by skončila:** u prvního přerušení na větveném obrazci (přestup na metru přes 15 min): spojené čáry jsou pryč a nic se nepřipsalo. Hned poté, co "Yeter" slíbí "zbytek počká" a nezapočte nic. Vrátila by se? Spíš ano na řetízkové obrazce (bez sítě hraje), na větvené s nedůvěrou.

## Chyby
| Položka | Co se stalo | Jak zopakovat | Závažnost | Důkaz |
|---|---|---|---|---|
| F05, S12 | Na větveném obrazci "Yeter" napíše "Orion · 7 yıldızdan 4 tanesi · gerisi beklesin", ale postup.Ori=0 a světlo beze změny | 18903, vybrat Orion, spojit 3 úseky, Yeter; stejně Three Stars na 18803 | blokuje | stav uložení, snimky/fatma-b/yeter-4-ze-7.jpg; kód: dokonci() dává 0, když plan.hrany |
| S05 | Návrat po 15+ min uprostřed tahu: čáry zmizí, nic se neuloží, bez hlášky | Three Stars, spojit 3 úseky, skrýt, +20 min, vrátit | blokuje | 2× zopakováno (syntetický čas), pred-prerusenim.jpg, po-navratu-cary-zmizely.jpg |
| S39 | Nečitelný JSON v sit:mirasky:postup: nová hra bez hlášky, záloha se nepoužije | postup='{rozbito' se zálohou | vážná | ★0, první tah; platný JSON špatného tvaru hlášku má |
| S36 | Offline karta tvrdí "Bu takımyıldızın ayrıntılarını hâlâ yazıyorum. Kart sonraki sürümlerden birinde eklenecek." (po návratu sítě a obnovení je celá) | offline od načtení, otevřít odemčenou kartu | vážná | karta-offline-pry-jeste-pisu.jpg |
| S37, O23 | Offline z mapy bez hlášky zmizí "Gökyüzü: … değiştir" (když se seznam ještě nenačetl) | offline, İyi geceler na mapu | vážná | offline-mapa-bez-obchodu.jpg, m-obloha hidden |
| F75 | Offline "Başka telefona aktar" nedělá nic | offline, Profil | drobná | konzole: Failed to fetch dynamically imported module prenos.js |
| O37 | Offline jsou Zdroje prázdné, jen "Mirasky 1.0" | offline, Nastavení → Emeği geçenler | drobná | text z obrazovky |
| S36 | Offline fotka na kartě: rozbitý obrázek s dvojitým popiskem, místo aby zmizela | offline, karta Aries | drobná | karta-offline-rozbita-fotka.jpg |
| O37, O30 | Zdroje a licence jsou v tureckém UI celé česky ("Hvězdy (polohy…)", "volné dílo", "staženo", "přel.") | Nastavení → Emeği geçenler; detail Greek Myths; Famous nights dole | vážná | text z obrazovky |
| O23–O27, O30 | "Gökyüzü: Today's sky (IAU) · değiştir" na mapě, obchod, detaily, noci, čínské karty anglicky (soupis S48 to čeká) | obchod v tr | vážná pro tr | obchod-anglicky.jpg, mapa-todays-sky-anglicky.jpg |
| S24 | Tlačítko "– karşılığında satın al" (pomlčka místo ceny); vypadá jako chyba | release, detail placené oblohy | drobná | detail-koupit-pomlcka.jpg |
| O24, S49 | Detail Greek Myths se posouvá do stran (scrollWidth 408 při 360), dlouhé odkazy se nezalomí | release, 360 | drobná | změřeno jednou |
| O02 | Useknutý HUD: "Northern Di…", "Chinese sk…", "Benim ge… 15.06.1985…", "Halley's C…" | 360 px | drobná | northern-di-useknute.jpg, moje-noc-useknuty-hud.jpg |
| S47 | Jména souhvězdí latinsky (Aries, Taurus, Cassiopeia), jen "Küçük Aslan" a "Kanatlı At" turecky; text karty říká "Koç", "Boğa", "Kassiopeia" pod titulkem "Aries"/"Cassiopeia" | atlas, karta v tr | vážná pro tr | data.json jm.tr, text karet |

## Záměr nebo vzhled (názor persony)
- "13 %", "25 %" ve výsledku, jinde "%100": turecky patří "%13".
- "MESSİER KATALOĞU": velká İ ve vlastním jméně.
- Obchod až od 2. návštěvy.
- Souhlas s reklamou na webu ukazuje "Sistem iletişim kutusunun yer tutucusu (uygulamada onu sistem çizer)".
- Ve Famous nights štítek "Oynuyorsun" zmáčkne text do úzkého sloupce.
- Kvíz po obnovení zmizí; rozdělaný první tah po obnovení začne znovu.

## Neověřeno
Roj, Expozice, Mlhovina, vyvolání, překážky, dalekohled a nákupy za světlo, denní série, ukázka zdarma, upozornění, zoom a gesta, většina šířek a velkých písem, Santa, reklamy, vývojářské menu (O43), všechny položky T. U souhrnů v JSON je u nich důvod jen obecný.
