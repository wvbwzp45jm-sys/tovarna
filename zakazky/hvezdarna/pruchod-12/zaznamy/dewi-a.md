# Dewi A (32, Bandung, id, Android 412, ve světle, tiše) – commit c2cf164

Vestavěný prohlížeč, 412×768, jazyk přes `?lang=id`. Release 18809, atrapa 18909. Gesta, posun času, offline a poloha byly simulované. Pásmo prohlížeče je Praha, proto hra ve výchozím stavu počítá 50° s. š.; panel prohlížeče byl v části běhu skrytý.

## Část A (jako Dewi, bez soupisu, release)

1. První spuštění: rovnou Kasiopeia, „Tarik dari bintang ke bintang.“ a volba jazyka. Jednou rukou v pohodě. +100 světla, karta odemčena.
2. Auriga: uprostřed kousku jsem hru zavřela (dítě). Po návratu čáry zůstaly, „Lanjutkan dari Mahasim. Tidak perlu buru-buru.“ Tohle mě u hry drží.
3. „Langit akan menunggu… Bintang akan bertambah, meski kamu tidak bermain“ – nic mě netrestá. Selamat malam → mapa.
4. Po 5 h: „3 nové kousky“. Dokončila jsem Aurigu.
5. Po 24 h: Aries na tři hvězdy. V Nastavení jsem ručně dala 5° j. š.

**Zmatky:** „Tukar dengan 60 cahaya“ (co za co?), „Malam Cerah ×2“ vypadá jako text, ne tlačítko; hvězdy se ve výsledku opakují dvakrát; po změně šířky jednou mapa bez nabídky souhvězdí (viz chyba 1).
**Kde bych skončila:** tvrdý bod žádný. **Vrátila bych se:** ano.
Zvuk a vibrace jsou od začátku zapnuté; hraju vedle spícího dítěte (známé, CHYBY 31). Zvuk jsem neslyšela.

## Chyby

| # | Položka | Co se stalo | Jak zopakovat | Závažnost | Důkaz |
|---|---|---|---|---|---|
| 1 | F37, S52 | Mapa píše „Pilih rasi bintang dan langsung mulai.“ a „3 bagian“, ale není žádná dlaždice ani tlačítko Petakan. Nastane, když z otevřené skupiny není právě nic výš než 10°; bez vysvětlení. Cesta zůstává jen přes „Rasi hari ini“ a atlas. | 1. skupina s hotovými Cas, Ari, Aur, Lep, Per, hrát ráno (kolem 6.00), Nastavení → šířka 5° j., 0° i 50° j., znovu otevřít | vážná | snimky/dewi-a/mapa-bez-dlazdic.jpg; hra.js `navrhy()` (alt>10) |
| 2 | F-atlas, S44, S47 | Atlas: názvy souhvězdí stojí svisle po jednom znaku (ja 320 px při 130 i 160 %, ja 360 px při 160 %; zh, ko, th obdobně při 320/160). Řádek mačká štítek „Kartu“. id 320/160: slovo na řádek, čitelné. | Písmo 160 %, šířka 320, ja, Semua rasi | vážná (ja, zh), drobná (id) | atlas-ja-320-160-svisle.jpg, atlas-id-320-160.jpg |
| 3 | S51 | Na šířku (640×360, 780×360) je kreslený kousek drobný, asi 27×53 px; hvězdy se slévají. | Otočit telefon / okno 780×360 a otevřít tah | vážná na šířku (na telefonu neověřeno) | na-sirku-640x360-drobny-kousek.jpg |
| 4 | S45 (CHYBY 41) | 200 %: štítek „Kartu terbuka“ leží přes „Selesai: Andromeda“. | Kořenové písmo 32 px, 412 px, dokončit souhvězdí | drobná | karta-terbuka-pres-nadpis-200.jpg |
| 5 | CHYBY 43 | ja, 320 px, 200 %: nadpis mapy „次はどこへ?“ svisle (při 160 % v pořádku). | Kořenové písmo 32 px, ja, rozbalit mapu | drobná | mapa-ja-320-200-svisly-nadpis.jpg |
| 6 | O30 | „Malam-malam terkenal“: u zdrojů je český text v indonéské hře („staženo“, „dílo vlády USA, volné“, „vestavěná efemerida…“). Koupený obsah. | Koupit (atrapa), otevřít seznam nocí, dolů | drobná | slavne-noci-cesky-zdroj.jpg |
| 7 | O-čínská obloha | Karta ukázkové čínské oblohy má příběh anglicky (nadpisy a zdroje jsou indonéské). | Oblohy → Langit Tiongkok → dokončit → Buka kartu → Cerita | drobná | text na kartě „Genderang di Tepi Sungai“ |
| 8 | F38 | „Tunjukkan di langit“ posune mapu tak, že Andromeda zůstane z půlky za levým okrajem. Dvakrát po sobě. | Atlas → Andromeda → Tunjukkan di langit | drobná | ukazat-na-obloze-mimo.jpg |
| 9 | S12 | Po dílčím kousku nápověda slibuje „detail, bagikan, Selamat malam“, ale sdílení v panelu není. Dvakrát. | Dokončit 1. kousek z 2, vytáhnout panel | drobná | seznam tlačítek panelu |
| 10 | F87 | Rovník se píše „lintang 0° utara“. | Nastavení → Lintang → Khatulistiwa | drobná | text v Nastavení |

### Záměr nebo vzhled (můj názor)
- „Pembelian sekali lewat App Store“ na androidím webu mate.
- „Hapus statistik“ smaže i vzkazy bez potvrzení; vypnutí statistik mlčky smaže záznamy. Ztráta bez varování mi vadí.
- Bublina po nákupu chvíli zakrývá tlačítko za 250. „Teleskop“ vypadá neaktivně.
- „Beberapa hari lagi: …“ po kvízu nechápu.

## Ověření oprav (D2)

| Číslo | Verdikt | Důkaz |
|---|---|---|
| 23 | drží | dlaždice „8 j“ (foto-malam-8j.jpg) |
| 24 | drží | podvržená poloha zap/vyp: ruční volba se vrátila |
| 25 | drží (release) | „Game belum berjalan. Periksa koneksi…“ bez výpisu; na atrapě výpis je |
| 26 | drží | en 160 % „piece 2 of 2“, id 412, de 430 bez uříznutí |
| 27 | drží | stejnou větu pod výsledkem jsem neviděla (jen řádek hvězd dvakrát po vytažení) |
| 28 | drží | 600, 840, 1024 px: „Ketuk judul“ |
| 29 | drží | všude „bagian“ |
| 30 | drží | filtr Selesai 5 → 5 po změně polokoule; čísla po Jasné noci sedí; „mulai hari ke-4“ jednou |
| 31 | otázka | |
| 32 | otázka | |
| 33 | otázka | |
| 34 | drží | de „Sti“: Stier, Grabstichel |
| 35 | drží | „8 j“ i „8 j 0 mnt“ |
| 36 | drží | získané hvězdy barevné |
| 37 | drží | „dipilih manual“, bez 50,1° |
| 38 | drží | de 430 „Ganzer Umriss · ohne Licht“ / „ohne Licht“ celé |
| 39 | drží | řádek pod tlačítky, čísla sedí |
| 40 | drží | prázdný filtr, „Spieltage“, odesílané statistiky bez češtiny, M 56, šipka v menu 320/160 |
| 41 | nedrží | chyba 4 |
| 42 | drží (jen z textů) | hi bez „हिन्दी तारामंडल“, soukromi_3 s „।“, ar má tvar pro few; na obrazovce neprohlédnuto |
| 43 | drží jen do 160 % | chyba 5 (atlas je chyba 2) |
| 44 | drží, zčásti ověřeno | záhlaví 200 % a 360 px bez „…“; šipku „ほか3個“ jsem neviděla |
| 45 | drží | ja má jen „M 24“ bez anglického jména (nl anglicky) |
| 46 | otázka | |

**D1 namátkou:** 1, 2, 3, 4, 5, 6, 7, 9, 10, 16 drží; 8 nedrží při 200 % (chyba 4); 11 a 17 neověřeno.

**Useknuté texty:** karty, Nastavení a obchod: přehled 20 jazyků (Nastavení, 412 px), id 130/160 % a 320 px (21 obrazovek) bez nálezu. Nálezy jsou jen v atlasu, mapě a výsledku (chyby 2, 4, 5).

## Neověřeno
- 18 položek T: jen telefon.
- F54: kalendář rojů jsem nenašla, jen „Hujan meteor belum datang…“ (CHYBY 13).
- Zvuk, hudba a vibrace (ověřen jen přepínač), skutečná gesta prsty, chování na skutečném telefonu na šířku.
- Arabské rozložení jen automaticky (rtl, uříznutí), ne okem po obrazovkách.
