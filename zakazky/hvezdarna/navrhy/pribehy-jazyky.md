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

### Dávka 2: pl, ru, tr, id, vi, ar
Kontrola ptolemaios (48), 23. 12.: upraveno 188 oddílů (ru 45, ar 38, vi 35, tr 27, id 27, pl 16). Klíče, prázdná pole, čísla a shoda `text` = `mytus` ověřené skriptem; století jsou v pl a ru římsky, v ar slovy. Rodilý mluvčí to nečetl.

Rozhodnuto:
- Text ladí s popiskem této oblohy: vi Tiểu Hùng, Đại Hùng, Xử Nữ, Xà Phu; ar الدب الأصغر, الدب الأكبر (Kallistó zůstává دبة); id Ofiukus, Kanser. První zmínka má v závorce podobu z dávky 1. Dávka 1 má dál své podoby (Gấu Lớn, Trinh nữ, Người mang rắn, الدبة الكبرى, Pembawa Ular).
- Nástroj lyra není souhvězdí Lutnia (pl), hvězda „se jmenuje Lyra“ podle Ptolemaia.
- ru Крот (Krotos) zůstal, tak ho píše karta zdarma. V ruštině to znamená i „krtek“, možná Кротос.
- tr Oğlak(lar) pro Kůzlata zůstalo podle karty zdarma, ale Oğlak je i Kozoroh.
- sgr/mytus (Krotos a karta zdarma) a psc/historie (arabský Súfí) jsou v těchto šesti souborech i v karty.json zatím v původním znění. Opravy předlohy popsané výš je tu potřeba ještě provést.

Nejisté:
- Přepisy málo známých jmen jsem na Wikipedii neověřila: ar أيكس, أرايثوس, كارنابون, إيثيميا, أغلاوسثينيس, بوليزيلوس; ru Айга, Карнабон, Этемея; pl Aiks, Etemea; tr a id Aiks.
- ar: u hvězd bez arabského jména ve hře (Vega, Sirius, Castor, Zubenelgenubi, Fomalhaut) je v závorce latinka, stejně jako u Mirfak, Enif, Alphard a Alkes. Hvězda Merope je ve hře مروب, v příběhu ميروبي.
- vi cẳng chân a ar ساق znamenají bérec i holeň, přesnější slovo by znělo anatomicky.
- „v týle“ (aql, and) je přeloženo jako „vzadu na hlavě“.

### Dávka 2: ja, ko, zh-Hans, zh-Hant, hi, th
Kontrola ptolemaios (48), 23. 12. Klíče, prázdná pole, čísla a shoda `text` = `mytus` ověřené skriptem. Rodilý mluvčí to nečetl.

Rozhodnuto:
- Jména podle základní hry: hi अल्मागेस्ट, प्रोसियॉन, अल्केस, बेरेनाइसी; th อัลมาเจสต์, โพรซิออน, ทาลีส, อโฟรไดที, เนเรียด; zh-Hans 赫尔墨斯, 奇美拉, 昴星团, 毕星团; zh-Hant 繆思, 泰勒斯; ko 켄타우루스자리 알파. Ulugbek je v zh-Hant 兀魯伯 (název článku na Wikipedii, 烏魯伯格 je tam jako druhá podoba).
- crv/mytus: hi „यह कौआ, यानी रेवेन“, vrána „एक साधारण मादा कौआ“; th „นกกา…นกเรเวน“, vrána „อีกาธรรมดา“. Přepis „raven“ je nouzové řešení, chce to rodilého mluvčího.
- cas/mytus: „jeho katalog“ je v překladech „Ptolemaiův katalog“, protože `text` se ukazuje i samostatně. V předloze cs jméno chybí.

Změnit jinde (sama jsem na to nesahala):
- Popisky v oblohy/preklady: hi cmi प्रोसायन na प्रोसियॉन, th cmi โปรซิออน na โพรซิออน. Do té doby se karta Prokyóna liší od svého nadpisu. Popis oblohy tam má hi अल्माजेस्ट a th อัลมาเกสต์.
- zh-Hant: popisek souhvězdí Ara má zjednodušený znak 天坛座, správně 天壇座.
- sgr/mytus (Krotos a karta zdarma) a psc/historie (arabský Súfí) jsou v těchto šesti souborech v původním znění, stejně jako v karty.json. Opravy předlohy popsané výš je tu potřeba ještě provést.

Dávka 1 a základní hra se liší (dávku 1 jsem neměnila):
- th Apollón: dávka 1 อะพอลโล, hra อพอลโล. th nymfy: dávka 1 นางพราย, hra นางไม้. Dávka 2 drží dávku 1.
- ja Cheirón: dávka 1 ケイロン, hra většinou ケイローン. zh-Hant Cheirón: dávka 1 喀戎, hra 凱龍 i 喀戎.
- th Ptolemaios je na téhle obloze ทอเลมี, ve hře ปโตเลมี. th Kétos je v popisku คีทอส, ve hře ซีตัส.
- ko hra střídá 헤라클레스 a 헤르쿨레스, příběhy mají 헤라클레스. Aratos je v hi a th ve hře psaný jinak než v dávce 1.

Nejisté:
- Vrána je v ja 小ガラス a v ko 갈까마귀 (spíš kavka), aby se lišila od havrana.
- Bérec a holeň: hi nemá běžné slovo pro holeň, je tam „přední část lýtka“.
- hi jantar je „कहरुवा (एंबर)“, protože अंबर znamená i nebe.
- zh as-Súfí 苏菲 / 蘇菲 zůstalo podle hry, čte se i jako jméno Sophie.
- Popisky v preklady: Prokyón hi प्रोसायन → प्रोसियॉन, th โปรซิออน → โพรซิออน. Základní data: zh-Hant Ara 天坛座 → 天壇座 (najít zdroj, ne jen výstup).
- th cra/najdi: doplnit „na východ“ a „severně od té hvězdy“ podle češtiny. th boo, cas, oph: ověřit holeň.

## Zároveň se zapojením: vzkazy vývojářům v přenosovém kódu
Kód nese i texty vzkazů, které hráč napsal; hra u nich slibuje „Zůstane jen v telefonu“. Z kódu je vynechat (i ze zálohy v něm). Při načtení zůstanou vzkazy telefonu, kam se načítá. Samostatný commit, test jako u Moje noc.
