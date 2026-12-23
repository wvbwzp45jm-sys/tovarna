# Karty 10 meteorických rojů (Výzkum, 23. 12. 2026)

Texty: `podklady/karty-roju/cs.json` a `en.json`, zdroj každého pole `zdroje.json`, sestavuje `sestav.py`. Nic v `~/kod/mirasky` jsem neměnila.
Pole karty: **odkud** (proč zdánlivě letí z jednoho místa), **puvod** (kometa nebo planetka, proč každý rok), **kdy** (kdy a odkud ze Země), **kolik** (skutečný počet), **zajimavost**. Společná věta **jak** patří na všechny karty.
Texty prošla nezávislá kontrola, 11 nálezů je zapracovaných. Dvě sporná fakta: rok 1945 u Ursid (zdroje uvádějí 110 až 169 za hodinu, proto „asi sto“) a Schiaparelli (NASA 1865, podrobnější zdroje 1866).
Délka i s ní zhruba jako kratší karty souhvězdí. Pořadí stavby: URS, QUA, pak podle data.

## 1. Hodnoty v datech hry
Zdroj návrhu: IMO 2027 Meteor Shower Calendar, tabulka 5. „Teoreticky“ = ZHR: ideální tma a radiant přímo nad hlavou. „Opravdu“ = výpočet pro venkov bez Měsíce v nejlepší hodině.

| Roj | ZHR hra | ZHR návrh | Opravdu: Praha / Jakarta / Sydney | Maximum 2027 hra (UT) | s lambdou IMO (UT, přepočet) | lambda návrh |
|---|---|---|---|---|---|---|
| QUA | 120 | **80** (60 až 200) | 52 / 18 / 0 | 4. 1. 13:28 | 4. 1. 3:22 | **283.15** |
| LYR | 19 | **18** | 12 / 9 / 5 | 23. 4. 22:07 | 23. 4. 1:38 | **32.32** |
| ETA | 54 | **50** | 7 / 25 / 23 | 7. 5. 3:41 | 6. 5. 15:10 | **45.5** |
| SDA | 40 | **25** | 6 / 16 / 15 | 28. 7. 14:33 | 31. 7. 19:32 | **128.0** |
| CAP | 38 | **5** | 2 / 3 / 3 | 29. 7. 4:22 | 31. 7. 19:32 | **128.0** |
| PER | 106 | **110** | 68 / 32 / 0 | 13. 8. 9:27 | 13. 8. 8:09 | **140.0** |
| ORI | 20 | 20 | 10 / 12 / 8 | 22. 10. 0:32 | stejně | 208.0 |
| LEO | 15 | 15 | 8 / 7 / 4 | 18. 11. 5:55 | stejně | 235.27 |
| GEM | 127 | **150** | 89 / 72 / 37 | 14. 12. 20:32 | 14. 12. 19:51 | **262.2** |
| URS | 68 | **10** | 5 / 0 / 0 | 23. 12. 6:45 | 23. 12. 4:17 | **270.7** |

**Proč čísla neseděla:** hra je bere z předpovědi NASA pro rok 2018. Ta byla pro družice, ne pro pozorovatele.
- **URS 68:** NASA v ní sama píše, že na rok 2018 čeká u Ursid zvýšenou aktivitu kolem 70. Obvyklá hodnota je 10.
- **CAP 38 a SDA 40:** její čísla jsou součty se sousedními roji. Oba roje létají naráz, proto dostaly skoro stejný počet i datum.
- **QUA 120:** nejde o chybu, starší průměr. IMO dnes uvádí 80 s rozpětím 60 až 200.

**Důležitější než počty je datum u SDA a CAP: hra je má o tři dny dřív.** Okno ±2 dny skončí 30. nebo 31. 7. a skutečné maximum mine.
Počet se dnes v kódu hry (`hra/*.js`) nikde nepoužívá, hráč tedy špatné číslo zatím neviděl. Na kartu patří počet „opravdu“, ne ZHR.
Změna patří do `data/sestav.py` (funkce `nacti_roje`), pak přegenerovat data a doplnit zdroj do titulků.

## 2. Noční fotka hvězd a Mlhovina
Viz EKONOMIKA-SVETLA.md, oddíl 12.
