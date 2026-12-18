# Rozhodnutí: Síť her (platforma)

Drobnosti jedním řádkem. U zadání, směru, architektury a odchylek od Smaragdu všech 5 polí.

## 2026-12-17/18 · Rozhodnutí Vojty převzatá z předávky Výzkumu
Převzato 1:1 z `~/kod/vyzkum/prilezitosti/sit-her/PREDAVKA.md`. Otázky Výzkumu jsou zkrácené, odpovědi doslovně podle předávky. Rozhodl: Vojta.

| # | Otázka Výzkumu (zkráceně) | Odpověď Vojty | Zdroj v PREDAVKA |
|---|---|---|---|
| 1 | Název a doména sítě | Doména zatím ne. MVP běží bez vlastní domény, vlastní web sítě počká. | „Odpovědi Vojty (17. 12.)“ č. 1 |
| 2 | Čí účty pro AdSense, portály a výplaty | OK: účty pro AdSense, portály a výplaty zakládá a spravuje Vojta. | „Odpovědi Vojty (17. 12.)“ č. 2 |
| 3 | Právní kontrola GDPR/COPPA: kdo a kdy | Právní kontrolu GDPR/COPPA udělá Vojta s pomocí Minie, před zapnutím reklam v EHP. | „Odpovědi Vojty (17. 12.)“ č. 3 |
| 4 | Jazyky MVP: EN + CS stačí? | Rovnou top 20 jazyků, škála je naše výhoda. Lokalizace se stává součástí základu (texty mimo kód, i18n v SDK, kontrola délek a písem), ne pozdějším doplňkem. | „Odpovědi Vojty (17. 12.)“ č. 4 |
| 5 | Poki u každé hry zvlášť, výchozí ne? | Poki nebrat (exkluzivita). „chceme Android a iOS“: síť musí vydávat i do mobilních obchodů; předávku doplnit o mobil. | „Odpovědi Vojty (17. 12.)“ č. 5 |
| 6 | Účet Google Play: osobní, nebo organizační s D-U-N-S? | Osobní účet. Otevřené: kdo bude 12 testerů na 14 dní (uzavřeno odpovědí 10). | „Odpovědi Vojty 6–9 (17. 12. večer)“ č. 6 |
| 7 | Pořadí | Portály → Android → iOS → vlastní web s doménou: ano. | „Odpovědi Vojty 6–9“ č. 7 |
| 8 | Jedna hub appka „Sada her“? | Spíš ne. „chceme spíše síť aplikací navzájem propojených“: samostatné appky propojené sdíleným SDK a křížovou propagací, každá dost odlišná (Apple 4.3, Google spam/repetitive content). | „Odpovědi Vojty 6–9“ č. 8 |
| 9 | Poplatky Apple 99 $/rok a Google 25 $ | Platí a účty zakládá Vojta, až přijde řada: ano. | „Odpovědi Vojty 6–9“ č. 9 |
| 10 | Okruh 12 testerů s Androidem na 14 dní | Ano: zajistí Vojta. | „Odpovědi Vojty 10–13 (18. 12.)“ č. 10 |
| 11 | Start mobilní sítě se 2 appkami | Ano: 2 appky, další po bráně (≥ 120 instalací na appku a měsíc). | „Odpovědi Vojty 10–13“ č. 11 |
| 12 | Hub „Sada her“ jako záložní plán | Ne: ani jako záložní plán. Síť jsou jen samostatné propojené appky. | „Odpovědi Vojty 10–13“ č. 12 |
| 13 | Převzetí do stavby (1a/1b/1c) | 1a, a mobily hned: portály (MVP-1) i mobilní síť zároveň, nečekat. První hra sítě je Hvězdárna (zakázka zvlášť, `prilezitosti/idle-s-novym-pravidlem/`). | „Odpovědi Vojty 10–13“ č. 13 |

Pozdější odpověď mění dřívější: 8 → 12 (hub ani jako záloha), 7 → 13 (portály a mobil zároveň, ne po sobě; iOS zůstává až po bráně podle PREDAVKA oddíl 4).

## 2026-12-18 · Zadání (návrh produkťáka, čeká na B0)
- **Varianty:** otázky 1–5 v PRIJEM-POZNAMKY.md (d), doporučené volby a)
- **Podle čeho:** PREDAVKA oddíly 1–8 a odpovědi Vojty 1–13, kritik předávky 17. 12. večer a 18. 12., ROZBOR 9
- **Námitka kritika:** <doplní vedoucí po B0>
- **Jak ověřeno:** B0 kritik; Vojta
- **Rozhodl:** vedoucí, Vojta potvrdí

## Drobnosti (produkťák, 18. 12.)
- Kde se tělo PREDAVKA rozchází s pozdější odpovědí Vojty (hub v záloze, mobil až po 2 hotových hrách), platí odpověď Vojty; seznam v PRIJEM-POZNAMKY.md (b).
- Zakázka L se staví jako dvě M: sdk + portály a mobilní síť Android; iOS a web nejsou v žádné z nich (PRIJEM-POZNAMKY.md, c).
