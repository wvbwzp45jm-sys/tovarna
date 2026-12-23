# Příběhy placených obloh v 18 jazycích (Vojta 22. 12.: před prodejem)

Dávka 1 (23. 12. odpoledne): aratos-ovidius (12) a svet-1. Dávka 2 (24. 12. 2:00): ptolemaios (48). Moje noc a Slavné noci už přeložené jsou.
Zapojení do hry (data/oblohy.py, sestavení) dělá vývojářka zvlášť, až po kresli-vse.

## Pro překladatele
- Zdroj (jen číst): `~/kod/mirasky/data/oblohy/<obloha>/karty.json`, u každého obrazce `text` a `oddily`. Překládá se z češtiny, angličtina je pro kontrolu významu. `tvrzeni`, citace a zdroje nepřekládat.
- Jména obrazců a obloh přesně podle `~/kod/mirasky/data/oblohy/preklady/<jazyk>.json` (oddíl obrazce, nazvy). Chybí-li jméno, je to dnešní souhvězdí: `jm` v `data/vystup/mirasky-data.json`. Vymyšlená jména světa podle `svet-1/DOMLUVA.md`. Antická jména v podobě obvyklé v daném jazyce, ve všech kartách stejně.
- Výstup: `~/kod/mirasky/data/oblohy/preklady-pribehu/<jazyk>/<obloha>.json` = `{ "<id obrazce>": { "text": "…", "oddily": { "<stejné klíče jako cs>": "…" } } }`. Jazyk pojmenovat jako soubory v `preklady/`. Nic jiného neměnit.
- Přirozená próza pro běžného čtenáře, ne doslovný překlad. Nic nepřidat ani nevynechat: jména, čísla, světové strany, „podle Hygina / Ovidia“. Žádné převzaté cizí překlady antických textů, jen naše věty. Uvozovky a interpunkce podle jazyka, bez pomlčkových vsuvek.
- Na konci skriptem ověřit: všechna id a klíče, nic prázdného, žádný zbytek cs nebo en, čísla sedí se zdrojem.
- Nespouštět sestavení ani testy, necommitovat, server nespouštět.

## Kontrola
Jiný agent: význam proti cs, jména, čísla, světové strany, přirozenost. Opravy zapisuje rovnou, seznam nejistých míst sem. Rodilý mluvčí to nečetl.

## Výsledek kontroly, dávka 1
### pl, ru, tr, id, vi, ar (23. 12., 78 oprav)
Pravidla pro dávku 2: lyra jako nástroj ≠ „Lutnia“ / „Çalgı“ (název souhvězdí v závorce); vi Kentaur = Bán Nhân Mã; ar Giganti الغيغانتس, Fasti فاستي, Hipparchos أبرخش, Albireo منقار الدجاجة; pl „nebeský“ ne „niebieski“; ve vi a ar v „najdi“ jméno postavy v závorce.
Nejisté: ar برايسيبوا, تارازد, سيجينوس, الغيغانتس; pl Hegezjanaks; ru Каффальджидма, Сегинус. Latinka v závorkách v arabštině: zkontrolovat ve hře.
### ja, ko, zh-Hans, zh-Hant, hi, th (23. 12., 86 míst a jména sjednocená v celé obloze)
Pravidla pro dávku 2: Hyginus 希吉努斯 / ไฮจินัส; zh-Hant 刻甫斯, 海克力斯; hi सेफ़ियस; ko 케페우스(세페우스자리); ja lyra 琴（こと座）; th Země เทพีแห่งแผ่นดิน; v hi, ko, zh, th jednou na kartu název souhvězdí v závorce.
Nejisté: Hégésianax, Kéteus, Protrygetér, v zh Hyrieus a Hippé; Aratos v hi a th jinak v základní hře (एरेटस, อราตัส) a jinak v placené obloze (अराटोस, อาราตุส); ko 파스티. V hi a th hlavně rodilý mluvčí.

## Zapojení do hry (až po svetlo-ceny, jiná vývojářka mění stejné výstupy)
Zároveň opravit data/oblohy/preklady: hi नमक की पाँचा → नमक का पाँचा (svet-1 i svet-ukazka), hi कन्या (डाइक) → कन्या (डिके), zh-Hant 赫拉克勒斯 → 海克力斯, Hyginus v popisech zh-Hans, zh-Hant, th podle pravidel výš. Japonské 渡し守のランプ nechat, příběh to vysvětluje. Česká předloha drak/mytus i tvrzení: „zkroucená ho“ → „ho zkrouceného“; dulbet/historie jen „hvězdář Bond“. Pak prohlédnout ve hře arabštinu (latinka v závorkách) a jeden asijský jazyk.

### Nejistá místa po kontrole dávky 1 (23. 12. 2026)
- Předloha cs, `drak`/mytus: „zkroucená ho mrštila“ má být nejspíš „zkrouceného“ (překlady mají zkrouceného draka).
- `drak`/historie: v překladech je doplněno „hvězd“ (zapadání a vycházení hvězd), aby se to nečetlo jako světové strany.
- `dulbet`/historie: „starý hvězdář Bond“ je hvězdář 19. století. Románské překlady měly „antický“, teď „starý“. Lepší by bylo „hvězdář Bond“ i v cs.
- pt-BR: „Rodo de Sal“ je hrablo bez zubů, text ale mluví o zubech. „Barco Chato“ znamená i „nudný“. V dulbet/najdi navíc „Três Marias“ (místní název pásu Orionu).
- es, pt-BR: „Junco“ je sítina, ne rákos.
- es, pt-BR: roční doby a směry (vlevo dolů, jižní obzor) platí pro severní polokouli.
- Jména jinak než v základní hře: de Große/Kleine Bärin × Großer/Kleiner Bär; nl Grote/Kleine Berin × Grote/Kleine Beer; nl Berenhoeder × Ossenhoeder; nl Grote Wagen × Steelpan; es Virgen × Virgo; es Guardián de la Osa × Boyero; fr Gardien de l'Ourse × Bouvier; fr Serpentaire × Ophiuchus.
- Jména neověřená na Wikipedii: fr Astréos, Héliké, Protrygéter; it Protrigetere; es a pt-BR Protrigeter; pt-BR přízvuk Hegesíanax (Wikipedie Hegesianax), Iásion (hlavní heslo Iásio).

### Pravidla pro dávku 2 z kontroly de, es, fr, it, pt-BR, nl
Kdo komu co dal, nesmí být dvojznačné. Východy a západy hvězd nejsou světové strany. „Starý“ hvězdář není „antický“. Rod postav hlídat (Kastor je muž). Plútos (bohatství) ≠ Plúton (Hádés). Jména stejně jako v dávce 1.

### Dávka 2: de, es, fr, it, pt-BR, nl
Kontrola ptolemaios (48), 23. 12.: 139 oprav (de 38, nl 26, es 23, fr 20, pt-BR 18, it 14). Klíče, prázdná pole, čísla a shoda `text` = `mytus` ověřené skriptem. Rodilý mluvčí to nečetl.

Rozhodnuto:
- Text ladí s popiskem této oblohy: de Kleiner/Großer Bär, Zentaur, Südliche Krone; nl Kleine/Grote Beer, Zuiderkroon; es Virgo; fr Ophiuchus. Kallistó zůstává medvědicí (Bärin, berin). Dávka 1 má dál Bärin, Kentaur, Berin, Virgen a Serpentaire podle svých popisků, hráč s oběma oblohami tedy uvidí obě podoby.
- per/historie „v Dalekohledu“ je souhvězdí (en „in Telescopium“, sco/historie: gama Dalekohledu a NGC 6441). Překlady to měly správně.
- cyg/historie „u Maurů“: es „los árabes de Occidente“, pt-BR „os árabes do Ocidente“. V de, fr, it, nl zůstali Mauren, Maures, Mori, Moren jako historický název.
- it „curatori“ je správně (editori = nakladatelé), Halma ve vir/mytus je teď také „curatore“.
- „karta zdarma“ (sgr/mytus) se jmenuje jako ve hře: Steckbrief, ficha, fiche, scheda, ficha, fiche.

Nejisté:
- nl „uitgevers van de catalogus“ zní i jako nakladatelé; přesnější „bezorgers“ běžný čtenář nemusí znát.
- Jména: na Wikipedii v daném jazyce jsem nenašla es Araito, pt-BR Etemeia, Polizelo, Araito, it Carnabone, Etemea, Araito, nl Araethus, Carnabon. Francouzská jména (Ériboia, Éthémée, Carnabon, Aglaosthène, Ocyrhoé, Araithos) jsem ověřit nestihla, vyhledávání přestalo odpovídat.
- pt-BR „rei Preto“ (Proitos) se čte i jako „černý král“; možná Proito.
- de Okyrrhoe: Wikipedie má Okyroë nebo Okyrrhoë.
- Předloha cs: psc/historie píše „arabský hvězdář Súfí“, jinde je Súfí perský. V překladech ponecháno podle předlohy. Matné hvězdy (amauroi) jsou v uma „nejasné“, v equ „matné“, překlady to kopírují.
- Předloha cs i překlady: sgr/mytus mluví o „kartě zdarma“ a o tom, že by se příběh opakoval; v placené obloze to působí jako poznámka pro nás, ne pro hráče.
- Doplnění k dávce 2 (de až nl): po druhém průchodu přibylo 27 oprav, celkem 166 (de 42, nl 30, es 27, pt-BR 24, fr 23, it 20). Hlavní z nich: cet/najdi má v obočí a oku jednu hvězdu, všech šest jazyků psalo dvě.
- Oprava poznámky výš: skript hlásí čísla jen jako číslice. V es, fr, it, pt-BR jsou století psaná římsky (dra, cyg, and, vir), to je správně.

### Opravy předlohy při zapojení (rozhodla Továrna 23. 12.), ve všech 20 jazycích
- ptolemaios sgr/mytus: první věta jen „Ptolemaios o Střelci žádný příběh nevypráví.“ / „Ptolemy tells no story about the Archer.“; zbytek o Krotovi a kartě zdarma pryč (i z `text`).
- ptolemaios psc/historie: as-Súfí je perský astronom, ne arabský.
- pt-BR král Proitos: „Proito“ místo „Preto“.
