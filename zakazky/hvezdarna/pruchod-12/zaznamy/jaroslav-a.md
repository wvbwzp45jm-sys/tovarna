# Jaroslav A (70, Android 390, písmo 200 %, třes, zkouší klepat)

Sestavení db6eb66, release 18810, atrapa 18910, cs, 390×768. Prošel jsem všech 215 položek. Konec 22. 12. 8:34.

## Jak číst výsledky

- Tahy, klepání a dva prsty byly syntetické události. Skutečné prsty neověřeny.
- rAF v rámu nahrazen setTimeout (panel prohlížeče byl skrytý). Není to nález o hře.
- Písmo 200 % vloženým stylem, ne ze systému.
- „Až podle soupisu“ znamená připravený stav nebo otevření podle seznamu, ne objevení Jaroslavem.
- Simulace navíc: kopie hry bez data.json (O10), kopie s napodobeným „omezit pohyb“ (S43), vypnutý vlastní server (offline), podvržené Date (S05).
- Před zákazem stahování jsem v části A několikrát otevřel přímo parametry.json.
- Jednou jsem omylem otevřel hru na portu 18911, kde běžel server někoho jiného (můj pokus o server tam selhal). Hra se tam spustila a mohla přepsat čas nebo návštěvu v uložení na tom původu. Kdo má 18911, ať to zohlední.

## Část A, po krocích

1. Start: rovnou tah. Nahoře jen „Kasio… kousek …“, nevím, co hraju. Text „Veď prst od hvězdy ke hvězdě“ a zelená hvězda stačily.
2. Tah prošel napoprvé. Nahoře přibylo číslo 100 s hvězdou, hned nevím, co znamená.
3. Výsledek: velké „Otevřít kartu“, srozumitelné. Karta čitelná; „K0-IIIa“ a „mag“ nechápe.
4. „Zmapovat další souhvězdí“, „Kam teď?“, Vozka. Zvedl prst uprostřed: „Pokračuj od Mahasim. Nikam to nespěchá.“ Uklidnilo ho to.
5. Kousek hotový, jen „Dobrou noc“ (i dopoledne). Po tažení nahoru „Další kousek dnes v 8:15“.
6. Klepal na číslo: „Za světlo“, „Za peníze se koupit nedá“. Od té chvíle číslu rozumí a přestal se bát.
7. Ikona se souhvězdím vpravo nahoře je Profil; nečekal to. Menu a Jak hrát v pořádku.
8. 2. návštěva: „Vítej zpátky. Mezitím přibyly 3 kousky.“ Dokončil Vozku a Berana. „Jasná noc ×2 · reklama“ ho zneklidnila.
9. 3. návštěva: kvíz, poznal Berana, „Rovnou hrát“, Perseus. Klepl na „Jasná noc ×2“, proběhla zkušební reklama a přibylo 80 světla. Souhlas s reklamou se neukázal (release na webu ho záměrně nezobrazuje, na atrapě se ukázal).

Zmatení: useknutý název na prvním tahu, „Mira…“, ikony bez popisu, „K0-IIIa“, co je malá obloha vlevo nahoře.
Neskončil by nikde. Vrátil by se: ano, hlavní tlačítka jsou velká a prohrát nejde. Skončil by asi až u kousku, který je na obrazovce jen tečka (Hydra níže): „nevidím to, nejde to“.

## Část B, součty

| | nasel ano | nasel ne | nasel neověřeno | dokončil ano | ne | neověřeno |
|---|---|---|---|---|---|---|
| O (54) | 16 | 32 | 6 | 48 | 0 | 6 |
| F (107) | 26 | 72 | 9 | 97 | 1 | 9 |
| S (54) | 8 | 43 | 3 | 51 | 0 | 3 |

Neověřeno je 18 položek, všechny „jen telefon“ (O49–O54, F71, F77, F101–F107, S07, S34, S38). Nedokončeno: F54 kalendář rojů (seznam s datem není, známé #13).

## Ověření oprav

| číslo | drží / nedrží / nešlo ověřit | důkaz |
|---|---|---|
| 1 | drží | „Stačí“ po části tahu a obnovení, „Pokračuj od Alioth“, čáry zůstaly |
| 2 | drží | změna šířky na 35° j.: hotová souhvězdí zůstala |
| 3 | drží | změna výšky rámu uprostřed tahu, čára zůstala, dokončeno s 99 % |
| 4 | drží | poškozený postup: „načetla jsem zálohu z 8:15“; bez zálohy „Postup nejde načíst“ |
| 7 | drží | souhlas na 200 % celý, tlačítka volná |
| 21, 35 | drží | „8 h 0 min“, dlaždice „8 h“ |
| 26, 38 | nedrží zčásti | „Celý obrys · bez svět…“ useknuté na 390 px, 100 % (ukázka Ptolemaia, denní Býk a Perseus; na Macu) |
| 47 | drží | 360×740, řádek Jasná noc vidět nad tlačítky |
| 48 | drží | tr a id zdroje Slavných nocí přeložené |
| 49 | drží | 360 px, HUD data Slavných nocí a Moje noc neuseknutý |
| 50 | drží | M 40, M 24, M 73 mají správné popisy |
| 51 | drží | „Hraješ“ jen u názvu |
| 52 | otázka | |
| 53 | drží | 88 karet a 110 Messier bez přetečení ve zkoušených kombinacích |
| 54 | drží | Kasiopeja na šířku vyplní obraz (vedlejší nález v tabulce chyb) |
| 55 | drží | Zen výsledek bez čísel |
| 56 | drží | de/ru 160 % bez zlomů uprostřed slova (jen se spojovníkem) |
| 57 | drží | „Kód je ve schránce.“ / „Zkopírovat to nejde…“ |
| 58 | drží | spojené hrany po obnovení zůstávají |
| 59 | drží | ráno, 5° j., 0°, 50° s. a j.: nabídne souhvězdí („vyjde kolem…“) a „Zmapovat“ |
| 60 | drží | ja, zh, ko, th 320 px bez svislého textu |
| 61 | drží | ja 320 px, 200 %: nadpis mapy vodorovně, „Karta odemčená“ pod nadpisem |
| 62 | drží | Andromeda „Ukázat na obloze“ celá v obraze (390 px) |
| 63 | drží | po dílčím kousku „podrobnosti, Dobrou noc“, sdílení neslibuje |
| 64 | drží | „Ručně zvolená šířka: rovník.“ |
| 65 | platí, schváleno | čínský příběh na de anglicky |
| 66 | otázka | viz Hydra |
| 67 | nešlo ověřit | hlášku přes další obrazovku jsem nezachytil; stav „opravit“ |

Otázky bez popisu: 13, 15, 19, 31, 32, 33, 46, 52, 66.

## Chyba (proti soupisu nebo textu hry)

| položka | co se stalo | jak to zopakovat | závažnost | důkaz |
|---|---|---|---|---|
| O46, F10 | Šipka „↑ 1 další“, přestože je všech 5 hvězd Kasiopeje vidět; visí uprostřed obrazu | 640×360, Kasiopeja vybraná, 10. 1. 2027 12:00 (dvakrát). Podobně Rak na 844×390, „↑ 1 další“ (dvakrát, tam jsem hvězdy nepočítal) | drobná | snímek: 5 hvězd a popisek „↑ 1 další“ |
| O03 | „Celý obrys · bez svět…“ useknuté | 390 px, 100 %, denní souhvězdí nebo ukázka | drobná | text nahoře, #radek širší než box o 1 px |
| F01 | Při 200 % nahoře „Kasio… kousek …“ a „Mira…“, hráč neví, co hraje | 390 px, 200 %, čistá instalace | drobná | část A, krok 1 |
| F44 | Hláška „Jasná noc: +80 světla navíc.“ překryje dlaždici „+160 světla“ | 200 %, po reklamě (jednou) | drobná | popis obrazovky |
| O23 | Android web: „Jednorázový nákup přes App Store“ | detail placené oblohy na webu nebo atrapě | drobná | text detailu |
| O10 | Pod chybou „Hra se nespustila…“ dál svítí „Načítám oblohu“ | hra bez data.json | drobná | snímek |
| O45 | Popisky na mapě se při 200 % překrývají | mapa, 200 % | drobná | část A |

Blokující ani vážnou chybu jsem nenašel.

## Záměr nebo vzhled (názor persony)

- „Dobrou noc“ i dopoledne.
- „K0-IIIa“ a „mag“ na kartě nic neříkají.
- Ikona Profilu (souhvězdí) a malá obloha vlevo nahoře bez popisu.
- „reklama“ a „×2“ u Jasné noci budí nedůvěru.
- Prst položený asi 2,6 s na hvězdě spojí kousek bez hvězdiček a karty. Třesoucí se ruce se to může stát nechtěně.

## Hydra (řádek 66)

Stav: atrapa, skupiny do 7, Hya postup 0, vybraná, 10. 3. 2027 22:00, 390×768.

- Bez přiblížení má první kousek (6 bodů, „1 ze 18“) asi 11×7 px. Na obrazovce je to jedna tečka, čárkovaný tvar není vidět. „Kde jsou?“ nepřiblíží.
- Nakreslit jde, ale naslepo: tah 32 px přes tečku kousek dokončil („Kousek je zmapovaný · +18 světla“). Krátké cuknutí o 4 px neudělalo nic.
- Dva prsty pomůžou, když se roztáhnou přesně na té tečce: na největší přiblížení asi 58×36 px, tvar je vidět, tah přes tři body dal „Dokonalý tah!“ se třemi hvězdami. Roztažení jinde tečku odsune z obrazu („↑ 6 dalších“).
- Jaroslav by to nezvládl: tečku nepozná a neví, že tam má přiblížit.

Další první kousky s delší stranou pod 60 px (stejný čas a šířka, změřeno z čárkované cesty, v jiný čas se může lišit): Žirafa 17×6, Kentaur 17×5, Hydra 11×7, Vlk 22×11, Rys 26×5, Lev 27×12, Eridanus 14×27, Orel 7×34, Lodní kýl 35×10, Holubice 4×36, Kozoroh 6×38, Moucha 37×10, Had 2×39, Blíženci 39×12, Lyra 14×39, Havran 39×35, Lodní záď 39×20, Jednorožec 10×40, Pastýř 41×29, Lištička 41×15, Jeřáb 41×45, Herkules 42×14, Pravítko 49×14, Jižní koruna 9×56, Ještěrka 29×56, Hadonoš 56×38, Kompas 13×57, Malá medvědice 57×42.
