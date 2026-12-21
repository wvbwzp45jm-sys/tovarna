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
| S50 | Na 840 a 1024 px boční list překryje světlo, profil i menu: na mapě a ve výsledku se nedá otevřít Nastavení, Profil ani obchod (během tahu ano) | 18903, 840×700 nebo 1024×700, dokončit kousek nebo jít na mapu, klepnout vpravo nahoře | vážná | tablet-840-vysledek-bez-menu.jpg, tablet-1024-mapa-bez-menu.jpg |
| F52 | Turecké hledání 'Koç' vrátí Coma Berenices (shoda s polským 'Warkocz'), Beran chybí; 'Vega', 'Sirius', 'Polaris', 'Betelgeuse' nenajdou nic, soupis čeká i jména hvězd | atlas od 3. návštěvy, psát do hledání | vážná | text z obrazovky |
| O10 | Když se nenačte data.json, 15-20 s visí 'Gökyüzü yükleniyor' a pak technický blok česky 'Hra se nespustila. Pošli snímek obrazovky.' | data.json vrací 404, spustit v tr | drobná | nacitani-visi-bez-data.jpg |
| S23 | Věta 'Testi Ayarlar’dan kapatabilirsin' je jen ve výsledku kvízu, ale příznak radekVypnout se uloží už při nabídce: kdo kvíz přeskočí, neuvidí ji nikdy | kvizStav {preskoceno:3, odPreskoceni:2}, nová návštěva, 'Hemen oyna' | drobná | radekVypnout=true v uložení bez zobrazené věty |
| S44, S45 | %160 na 360×640 uřízne HUD 'parç…'; 200 % na 320 px nechá z názvu 'A', v menu uřízne '1 / 88', atlas 327/320 | Nastavení %160; kořenové písmo 200 % | drobná | pismo-160-hud.jpg, pismo-200-320.jpg |
| O27, O25 | Detail Slavných nocí se posouvá do stran (485 px při 360) a tlačítko zpět odjede; Ptolemaios a Řecké mýty 408 | 360 px, Oblohy → detail | drobná | slavne-noci-posun-do-strany.jpg |
| O02 | Useknuté i '22/12 · bonus …', 'Kutup Yıldızı ç…', 'Gecenin fot…', 'Great Bear (… / Tüm şekil · ışı…', 'parça 1 / 1 · B…' | 360 px | drobná (k řádku O02 výše) | text a snímky |
| O06 | Rok ve výsledku roje s oddělovačem tisíců: 'Ursidler 2.026 · 4 / 8 · +40' | roj v době Ursid, rozbalit výsledek | drobná, jednou | text z obrazovky |
| O08 | Na vyvolaném snímku '8 h' místo '8 sa' | Expozice, posun času +8 h | drobná, jednou | text z obrazovky |
| O06 | Po přeskočení roje zůstane tlačítko 'Atla' a HUD 'Ursidler' i během další oslavy | roj, 'Atla' | drobná, jednou | obrazovka |

## Záměr nebo vzhled (názor persony)
- "13 %", "25 %" ve výsledku, jinde "%100": turecky patří "%13".
- "MESSİER KATALOĞU": velká İ ve vlastním jméně.
- Obchod až od 2. návštěvy.
- Souhlas s reklamou na webu ukazuje "Sistem iletişim kutusunun yer tutucusu (uygulamada onu sistem çizer)".
- Ve Famous nights štítek "Oynuyorsun" zmáčkne text do úzkého sloupce.
- Kvíz po obnovení zmizí; rozdělaný první tah po obnovení začne znovu.
- Série denních souhvězdí po vynechaném dni pokračuje (v kódu "Série jen roste"), soupis S08 čeká začátek znovu.
- Kalendář rojů (F54) ukazuje jen chycené roje, žádná data; soupis čeká seznam s daty.
- Dlaždice 'doğruluk' má hvězdičky šedé, řádek pod ní oranžové; mraky (F15) vypadají jako oranžové skvrny; prach v Mlhovině jako plochý obdélník.
- Vývojářské menu jde v release otevřít 7 klepnutími na verzi (záměr dle soupisu), je anglicky.

## Druhý průchod (zbytek soupisu)
Prošla jsem všechny dřívější "nezkoušeno" kromě T na připravených stavech a s posunem času (atrapa 18903, vývojářské menu na release 18803). Nově viděno v pořádku: roj, Expozice a vyvolání, Mlhovina, překážky, dalekohled, gesta (syntetické dotyky), nákupy za světlo, atrapa reklam a nákupů, denní souhvězdí, kvíz, přenos kódem, sdílení, upozornění, statistiky, Santa, polohy a polokoule, úplněk a nov, nesetmí se, 20 jazyků (všechny klíče), arabština, 600 px, nízký displej.
Omezení: omezený pohyb v systému jen emulací; gesta a klávesy syntetické; zkrácení oslavy při omezeném pohybu jen z kódu; stažení obrázku z Profilu (F74) jsem nezachytila, náhled vznikl. Volby z připraveného stavu mohou mít artefakty; dvě chyby z vlastní přípravy (pád kvízu s poškozeným meta.kviz, prázdná obloha po ručním přepsání meta.obloha) jsem vyřadila.

## Součty
| | nalezeno persona | až podle soupisu | neověřeno (T) | dokončeno ano | dokončeno ne |
|---|---|---|---|---|---|
| O (54) | 21 | 27 | 6 | 48 | 0 |
| F (107) | 15 | 83 | 9 | 95 | 3 |
| S (54) | 12 | 39 | 3 | 41 | 10 |

Chyby: blokuje 2, vážná 8, drobná 12.

## Neověřeno
Jen 18 položek T, každá s důvodem v JSON: O49–O54, F71, F77, F101–F107, S07, S34, S38.
