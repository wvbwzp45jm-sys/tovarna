# Doladění 23. 12. po 14:00 (Design 22. 12. ve 23:15)

0. Nejdřív uvolnit místo v hra.js (sestavený soubor má 286 652 z 286 720 B): přesunout část do líného modulu. Strop nezvyšovat.
1. **Nápověda roje**, jen když je volná plocha s nápovědou nižší než 150 px (568×320 při 200 %): věta se ukáže sama 3 s, zmizí za 0,2 s, teprve pak začne roj a jeho 15 s. Dráhy počítat z plochy bez nápovědy. Pro čtečku věta zůstává. Jinde beze změny.
2. **Klepnutí v překryvu kruhů** chytí nejbližší hlavu, ne první v seznamu do 32 px. Test.
3. **„Dalekohled“ a „Kde jsou?“** schovat od konce tahu přes oslavu, návrat i roj; vrátit, až jde zase kreslit (u drobného kousku po dojezdu, spolu s nápovědou). Přes visibility, ať pás drží výšku. Návrat 120 ms (--rychle), při omezeném pohybu hned.
4. **Start kousku jen vnější prstenec.** Dokud svítí, kroužek „už spojená“ na téže hvězdě nekreslit; vrátí se se začátkem tahu.
5. Ověřit návrat po víc než 15 minutách během oslavy a roje.

Další snímky Design nepotřebuje. Na telefonu: chytání meteorů, plynulost přiblížení, viditelnost prstence pod prstem.

**Stav 23. 12. 7:48:** body 2, 3 (od konce tahu přes oslavu a roj; při přiblížení drobného kousku a návrat 120 ms ještě ne) a 4 hotové v mirasky 98ca0b4, testy OK, očima ve hře neověřeno. Zbývá 0 (hra.js 5 B rezervy), 1, zbytek 3 a 5.

- Na šířku 640 × 360 při písmu 200 % se dlouhá nápověda překrývá se jménem nahoře (fr, de, ru, pl, nl), z měření 23. 12.
- Pruh spoření při .velke-pismo: částku „70 / 160“ na vlastní řádek pod jméno, ať se „Andromeda“ nezlomí (Design 23. 12.).

**Stav 23. 12. 16:02:** všechno výše hotové v mirasky 3755e9b, 79 OK. Při příští úpravě:
- 640 × 360 při 200 %: nejdelší nápověda („Nové: souhvězdí je větší než displej…“) zasahuje přes spodek minimapy (es, fr, de, it, pl, nl).
- „Dnes nad tebou · 6 z 8“ při .velke-pismo stejné pravidlo jako pruh spoření.
- Ve hře neviděno: odchod z oslavy přes menu, překryv kruhů v roji.
