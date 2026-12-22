# Lukas B (perfekcionista, de, 430 px) — průchod 73a3d7f

Release http://localhost:18806, atrapa http://localhost:18906. Vestavěný prohlížeč, emulace 430×932, ?lang=de, Europe/Prague, písmo systémové. Tahy a gesta jsou syntetické (computer drag a PointerEvent), posun času přes meta.ladeni.posunH, připravené stavy z STAVY.md, offline / chybějící data / omezení pohybu podvržením fetch a matchMedia.

## A. Hraní jako Lukas

1. První návštěva: rovnou tah Kassiopeia, bez dotazů, dole „Sprache: Deutsch“. Tah je jasný, 3★, +99 světla. „13 % · +1“ ve výsledku nechápe. Souhlas na webu nepřijde.
2. Mapa „Wohin jetzt?“, Fuhrmann 1/2: 3★. „Gute Nacht“, další kousek za 45 min.
3. Druhá návštěva (+17 h): rovnou Fuhrmann 2/2, „Willkommen zurück“, 3★. Widder nakreslený nedbale: 1★, +67. Nikde není, co bylo nepřesné, a ve výsledku ani na kartě není „znovu“. Tady by skončil: chce 3★ na stejném místě. Cestu našel jen náhodou, protože denní souhvězdí byl zrovna Widder.
4. Perseus 3★, „Der Himmel wartet“. „Klare Nacht ×2“ zdvojnásobil.
5. Třetí návštěva (+24 h): kvíz 3 ze 3, pak Perseus 2/2 3★.

Kde by skončil: u prvního 1★ nebo 2★, protože ho nejde opravit a hra neřekne proč. Lehkost prvních tahů ho zatím neodradí, překážky (letadlo, družice, mraky, mlha, velký obrazec) přijdou až později. Vrátil by se: spíš ano, kvůli sbírání a atlasu, ale bez opakování pro 3★ s chutí klesá.

## Chyby

| # | Položka | Co se stalo | Jak zopakovat | Závažnost | Doklad |
|---|---|---|---|---|---|
| 1 | F35, O14 | Karta ukazuje „Dein Rekord ★★★ 100 %“, i když dokončovací tah dostal 1★ (.67). Rekord je nejlepší jeden kousek. Zopakováno i na čisté atrapě (Fuhrmann, .68). | Souhvězdí o 2 kouscích: první přesně, druhý křivě. | vážná | snimky/lukas-b/walfisch-ergebnis-1stern.jpg, walfisch-karte-rekord-100.jpg |
| 2 | F34, F35 | Odemčené souhvězdí s 1–2★ nejde na vyžádání překreslit („Neu einzeichnen“ jen u zamčených). Soupis O03 zmiňuje „Zmapovat znovu“ z karty. | Dohrát s 1★, otevřít kartu. | vážná (pro tuhle personu) | karte-1stern-keine-wiederholung.jpg |
| 3 | F52 | Německé hledání „Sti“ ukazuje české aliasy (Štít, Štír, Lištička) a „Triangulo estival“. | Atlas, hledat „Sti“. | vážná | suche-tschechisch.jpg |
| 4 | F12, O09 | Po rozbalení výsledku jsou v dlaždici „Genauigkeit“ tři hvězdy šedé (vypadají jako nezískané), o řádek níž oranžové. Barva šedá = barva popisku. | 3★ tah, rozbalit výsledek. | drobná | popis; getComputedStyle rgb(154,167,189) |
| 5 | O08 | „Aufnahme der Nacht“: dlaždice „7 h“, popisek „8 h 0 min“ (floor hodin proti zaokrouhleným minutám). Jednou + kód. | Recept O05, pak O08. | drobná | aufnahme-7h-vs-8h.jpg |
| 6 | F87 | Po ručním „Süd“ text tvrdí „Nach der Zeitzone deines Telefons: 50° südlicher Breite“; hláška navíc píše „50,1°“. | Nastavení, Süd. | drobná | popis |
| 7 | O03, F64 | „Ganzer Umriss · ohne Lic…“ uříznuté na 430 px. | Denní souhvězdí nebo ukázka. | drobná | ohne-licht-abgeschnitten.jpg |
| 8 | F44 | „Klare Nacht · +80 Licht extra“ schované za tlačítkem „Gute Nacht“; dlaždice „+160“, řádek „+80“. | Jasná noc po posledním kousku. | drobná | klare-nacht-verdeckt.png |
| 9 | F53 | Prázdný filtr „Begonnen“ píše „Das habe ich nicht. Versuch einen anderen Namen.“ | Atlas, Begonnen. | drobná | filter-begonnen.jpg |
| 10 | O20 | „2 Spieltag“ (množné číslo). | Profil po 2 dnech. | drobná | profil-spieltag.jpg |
| 11 | F95 | Text statistik v německé hře obsahuje češtinu („(bez zpětné vazby)“, „0 událostí“) a píše „bez zpětné vazby“, i když vzkaz je uvedený. | Nastavení, poslat. | drobná | popis |
| 12 | F61 | M 56 nemá fotku (109 ze 110), na kartě zbyde prázdný rámeček jen s „Kugelsternhaufen · im Sternbild Leier“. | 88/88, zahrát M 56. | drobná | popis |
| 13 | O32 | 320 px a 160 %: šipka řádku „Sternbilder 1 von 88“ přesahuje menu. | Menu. | drobná | popis |
| 14 | S45 | Simulace 200 % (kořenové písmo): štítek „Steckbrief freigeschaltet“ překryl „Fertig: Krebs“. Jednou, hra si písmo pak vrátila; ověřit na telefonu. | html font-size 200 %, dokončit kousek. | otázka | 200-procent-stitek-prekryva-nadpis.jpg |

## Kontrola fotek Messier (M 31, M 56)

- Náhled v kartě M 31 se načte (místní ./messier-fotky/M31.webp, 720 px) s kreditem, licencí a „verkleinert“.
- Klepnutí otevře celou obrazovku s verzí 1280 px ze storage.noirlab.edu, název, kredit, ✕ zavře a karta zůstane. Funguje.
- M 56 fotku nemá (chyba 12). Zvětšení bez sítě a ostatní objekty jsem neprošla.

## Záměr nebo vzhled (názor persony)

- U 1–2★ chybí jedna věta nebo zvýraznění, kde byl tah nepřesný.
- „Chinese sky (sample)“, „Today's sky (IAU)“ a popisy obloh anglicky (podle S48 záměr); „Wie gefällt es dir?“ v atrapě dá anglickou hlášku „Store review page (after release)“.
- Na historické obloze (Slavné noci, Moje noc) dlaždice píšou „Heute Nacht sichtbar“, což mate.
- „ab dem 4. Tag“ dvakrát pod sebou u montáže.
- Na 600 px je text nápovědy v mlhovině vlevo a tlačítko vpravo dole.
- V Mlhovině se dlouhý název v záhlaví ořízne („Kleine Sagittarius-…“).

## Ověření oprav

| # | Výsledek | Doklad |
|---|---|---|
| 1 | drží | Genug + reload + 30 min: spojené hrany zůstaly, „Mach bei Aldebaran weiter“ |
| 2 | drží | změna šířky a polokoule: hotových 5 z 88 zůstalo |
| 3 | drží | změna 430×932 na 390×800 během kousku: hvězdy se přepočítaly, spojená hrana sedí |
| 4 | drží | hláška se zálohou i bez ní, i pro nečitelný JSON |
| 5 | drží | offline karta i Oblohy: „Das hat gerade nicht geladen.“ (přenos offline neověřen) |
| 6 | drží | po ukázce výchozí obloha, „Zurück“ je vidět |
| 7 | nešlo ověřit | 200 % ze systému nejde nasimulovat; list má overflow auto |
| 8 | nešlo ověřit | na 160 % drží; v simulaci 200 % překryv štítku (chyba 14) |
| 9 | drží | 932×430: hlavní tlačítko vidět |
| 10 | drží (release zdroje) | v titulcích žádný .py ani TODO; souhlas na webu release není |
| 12 | drží (část) | žádné „kousky čekají“ při 0, detail oblohy se neposouvá do stran, místo pomlčky věta o ceně; „13 %“ a „přibyly N“ neověřeno |
| 14 | drží | série 6 po 5 vynechaných dnech |
| 16 | drží | 840 a 1024 px: list vedle mapy, světlo, profil a menu volné |
| 18 | drží | chybový blok německy (čas jsem neměřila) |
| 20 | drží (160 %) | tlačítka se nelámou po písmenech |
| 21 | nedrží zčásti | popisek „8 h 0 min“, dlaždice „7 h“ (chyba 5) |
| 22 | drží (kousek v záhlaví) | 320 px a 160 % bez ořezu; „ohne Lic…“ viz chyba 7 |

Otázky a jazyky jen cituji: 11 (zdroje v de z velké části česky), 13 (jména hvězd nenajde, kalendář rojů není), 15, 19 (kdo jen přeskakuje, hlášku o vypnutí kvízu neuvidí).

## Co jsem neověřila

- T položky (O49–O54, F71, F77, F101–F107, S07, S34, S38): jen telefon.
- F54 kalendář rojů (v buildu není), F75 hláška o zkopírování (schránka v testu zakázaná), S45 skutečné písmo z telefonu.
- Citlivost tahu a gest prsty: tahy jsou syntetické, na testovací kartu Vojtovi.
- Ve sloupci „nasel“ je „ne“ všude, kde jsem položku otevřela až podle soupisu.
