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
Zároveň opravit data/oblohy/preklady: hi नमक की पाँचा → नमक का पाँचा (svet-1 i svet-ukazka), hi कन्या (डाइक) → कन्या (डिके), zh-Hant 赫拉克勒斯 → 海克力斯, Hyginus v popisech zh-Hans, zh-Hant, th podle pravidel výš. Japonské 渡し守のランプ nechat, příběh to vysvětluje. Pak prohlédnout ve hře arabštinu (latinka v závorkách) a jeden asijský jazyk.
