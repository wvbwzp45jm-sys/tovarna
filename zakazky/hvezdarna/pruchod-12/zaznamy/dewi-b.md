# Dewi B — průchod Mirasky, commit 73a3d7f (pruchod-d2), 22. 12. 2026

Persona: 32, Bandung, čte indonésky i anglicky, hraje jednou rukou u kojení, 30 s až 3 min, často přerušená. Android 412×768, `lang=id`, tmavý režim, release 18805, atrapa 18905, localhost.

Omezení: tahy jsou z velké části syntetické dotyky, stavy od části B hlavně připravené (úprava uložení, posun času, podvržená poloha a podobně; u položek je to napsané). Zvuk, vibrace, jas a skutečné prsty jsem ověřit nemohla.

## A. Hraní bez soupisu

**1. návštěva**
- Otevře se rovnou tah Cassiopeie, „Tarik dari bintang ke bintang.“ a nabídka jazyka. Pochopila jsem hned.
- Po první čáře jsem byla „přerušená“ (znovu načteno): čára zůstala, „Lanjutkan dari Ruchbah. Tidak perlu buru-buru.“ a tlačítko „Cukup“. Tohle je pro mě nejdůležitější.
- ★★★ +99, karta s příběhem v dobré indonéštině, „Petakan rasi lain“, Auriga 1. díl +80, „Selamat malam“. Nic mě netrestá.
- Souhlasový dialog se na webovém release neukázal.

**2. návštěva (+24 h)**
- „Selamat datang kembali. Sementara itu ada 3 potongan baru.“ Dokončila jsem Aurigu a Berana.
- Zvuk a vibrace jsou zapnuté a vypínají se až menu → Pengaturan (tři kroky). Vedle spícího dítěte to chci dřív.
- Obchod Langit je celý anglicky, „Harga belum bisa dimuat sekarang“.

**3. návštěva (+26 h)**
- Kvíz 3/3 +20. Věta „Beberapa hari lagi: Cassiopeia, Auriga, dan Aries.“ mi nebyla jasná.
- Perseus 1. díl. Za světlo jsem koupila skupinu Zodiak, hláška „Sudah ditukar. Sisa 429“ neřekla, co se otevřelo.

**Kde bych skončila:** v tomhle průchodu nikde. **Vrátila bych se:** ano, nic se neztrácí a vynechaný den nic nestojí. Odinstalovala bych, kdyby hra pípnutím nebo vibrací vzbudila dítě (obojí je od začátku zapnuté).

## Chyby (rozpor se soupisem nebo textem hry)

Blokující: 0. Vážné: 0. Drobné: 11.

| položka | co se stalo | jak zopakovat | závažnost | důkaz |
|---|---|---|---|---|
| záhlaví tahu | „Seluruh garis · tanpa …“, slovo cahaya uříznuté | 412 px, 100 %: denní souhvězdí, překreslení nebo ukázka | drobná | snimky/dewi-b/zahlavi-tanpa-cahaya.jpg |
| záhlaví, 160 % | „piece 2 of…“ uříznuté (CHYBY #22) | EN, písmo 160 %, 412 px | drobná | en-160-piece-of.jpg |
| výsledek po tahu | stejná věta „Garis dengan minimal satu bintang membuka kartu…“ dvakrát pod sebou | podržet jednu hvězdu (kousek bez hvězdiček) a rozbalit výsledek | drobná | veta-dvakrat.jpg |
| Foto malam | dlaždice „8 h“, popisek pod snímkem „8 j 0 mnt“; v indonéštině „h“ znamená dny, jednotka je v kódu napevno | ráno po Expozici, `lang=id` | drobná | foto-malam-8h.jpg |
| poloha | po zapnutí a vypnutí polohy telefonu se ručně zvolené „Selatan“ vrátí na 50° sever | Nastavení: Selatan → „Dari lokasi ponsel“ zapnout → vypnout | drobná | uložení `stav.misto.sirka` -50.1 → 50.1 |
| výsledek na šířce ≥ 600 px | „Tarik ke atas: detail…“, ale tažení nic nedělá, funguje jen klepnutí na nadpis | 840 px, po tahu táhnout panel (syntetické tažení) | drobná | `#v-vice` zůstane zavřené |
| atlas po změně polokoule | filtr „Selesai“ ukáže 2 ze 4 hotových, záhlaví říká 4 (ostatní jsou v zavřených skupinách) | přepnout na Selatan, atlas → Selesai | drobná, jednou | stav Cas/Aur hotové, v seznamu nejsou |
| Jasná noc | dlaždice ukazuje +198, řádek pod ní dál +99; štítek „+99 extra“ napůl schovaný pod tlačítky | po reklamě za světlo (atrapa) | drobná, jednou | pozorováno v části A/B |
| Dudukan teleskop | „mulai hari ke-4“ dvakrát v jednom řádku | Dengan cahaya před 4. dnem | drobná, jednou | text obrazovky |
| chybový blok (CHYBY #18) | při nenačtených datech anglicky i s `lang=id`, pod tím user agent a výpis chyby | zablokovat `data.json` | drobná | diag-anglicky.jpg |
| pojmy | „kousek“ je střídavě bagian, potongan i kepingan | mapa, uvítání, kvíz | drobná | texty obrazovek |

Jazyky (jen čísla a poznámka): CHYBY #11 — obchod a texty obloh anglicky, ve Zdrojích a ve statistice zůstala čeština („staženo“, „volné“, „bez zpětné vazby“; statistika navíc tvrdí, že zpětná vazba není, i když je vzkaz vypsaný pod tím). „Bagaimana permainannya?“ (hodnocení, jen náhled) zní jako „jak se to hraje“.

CHYBY otázka: #13 (hledání „Vega“ nic nenajde, kalendář rojů se seznamem není; F54 proto „dokoncil: ne“).

## Záměr nebo vzhled (názor Dewi)

- Zvuk a vibrace zapnuté od začátku, vypnutí hluboko v menu. Pro mě nejdůležitější věc z celého průchodu.
- Mlhovina: prach je ostrý šedý obdélník (mlhovina-obdelnik.jpg, mlhovina-m31.jpg).
- Mraky vypadají jako čtyři oranžové koule (mraky-koule.jpg). Mlha je skoro neviditelná.
- Tlačítko „Teleskop“ v klidu vypadá jako neaktivní.
- „Tukar dengan 60 cahaya“ ve výsledku neříká za co; hláška po nákupu neříká, co se otevřelo.
- „Tunjukkan di langit“: souhvězdí na malé kouli za hláškou a panelem skoro nevidím.
- Po přiblížení na stupni 2 můžu ztratit všechny hvězdy a tlačítko „Di mana mereka?“ tam není (pomůže dvojí klepnutí).
- U Mých a Slavných nocí dlaždice dál píšou „Terlihat malam ini…“, i když se dívám na jiné datum (u zatmění v poledne).

## Fotky objektů Messier (navíc)

Na připraveném stavu jsem prošla seznam 110 objektů. Karta s fotkou se načetla u 106, M 56 fotku nemá. U otevřených hvězdokup M 7, M 44 a M 45 můj připravený stav neznamenal „hotovo“ (klepnutí je jen zařadí k zahrání), takže jejich karty a fotky jsem nezkontrolovala; po skutečném odehrání M 45 se nabídlo „Buka kartu“. Zvětšení po klepnutí ověřeno u M 1, M 13, M 31, M 42, M 57 a M 104 (šířka 1280 px, autor a licence, zavření křížkem). Zvětšení bez sítě jsem nezkoušela.

## Ověření oprav

| číslo | stav | důkaz |
|---|---|---|
| 1 | drží | po přerušení uprostřed tahu čára zůstala; po 25 min také |
| 2 | drží | změna polokoule a „Mulai dengan langitku“: hotová souhvězdí zůstala |
| 3 | drží | změna výšky okna uprostřed tahu, hvězdy a čára sedí |
| 4 | drží | poškozené uložení: „cadangan dari 4.07 dimuat“; bez zálohy to hra řekne |
| 5 | drží | bez sítě „Belum berhasil dimuat. Coba lagi.“ (karta, přenos) |
| 6 | drží | ukázka se vrátí do detailu, pokrok beze změny |
| 7 | drží | 200 %: „Odmítnout vše“ dosažitelné |
| 8 | drží | 160 % id: záhlaví se zalomí bez překryvu |
| 9 | drží | 700×390: hlavní tlačítko i menu dostupné |
| 10 | drží | ve Zdrojích release žádný text pro vývojáře |
| 12 | drží částečně | po 48 h se hlásil 1 nový kousek; ostatní podbody jsem neprošla |
| 14 | drží | po vynechaném dni „Rentetan: 3“ zůstala |
| 16 | drží | 840 a 1024 px: menu, světlo i hlavní tlačítko klikatelné |
| 18 | nedrží | blok je anglicky, ne v jazyce hráče (diag-anglicky.jpg) |
| 20 | drží | 200 %: „Where are they?“ vodorovně |
| 21 | drží | Foto malam „8 j 0 mnt“, „7 h 60 min“ jsem neviděla |
| 22 | nedrží částečně | 160 % EN „piece 2 of…“ |

## Neověřeno

- O49–O54, F77, F101–F107, S07, S34, S38: jen telefon.
- F71: jen telefon, skutečný nákup v kódu není, nejde koupit.
