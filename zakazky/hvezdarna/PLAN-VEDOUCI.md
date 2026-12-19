# Plán vedoucí: Mirasky, odpoledne a večer 18. 12.

Uživatel (16:3x): „Teď tady pár hodin nebudu, pokračuj, připravuj, máš moji důvěru. Dodělávej části appky dál.“
Platí: obecná důvěra NENÍ OK ke změně Smaragdu. Smaragd 2.1 (ikona minus, výjimky Mirasky) čeká na výslovné OK; do té doby
minus jen jako ikona uvnitř hry (varianta b), Smaragd se nemění.

## Běží (subagenti)
- designérka: kontrola hra.css proti Smaragdu 2.0 (S1–S10, S9 kontrast nad Mléčnou dráhou) + úprava DETAIL 11.4–11.6 a náčrtů na rytmus A.
- vývojář: simulace rytmů A/B/C (STAV „Rytmus A/B/C“).

## Hotovo
- designérka: hra.css srovnaná se Smaragdem 2.0 (mirasky 5464d95, minie c1472b8, tovarna 124ad83), DETAIL 11.4–11.6 na rytmus A.
- Pro správce DS (až s Vojtou): modální list v komponenty.css na 704–839 px nemá sklo podle S5/S8.

## Další kroky (v tomto pořadí)
1. Po simulaci: zapsat parametry rytmu A do ROZHODNUTI, vývojář je nastaví ve hře.
2. Vývojář staví podle DETAIL oddíl 11:
   - 11.3 výběr souhvězdí (klepnutí na mapě → Spojit, po 1. návštěvě 3 návrhy);
   - 11.1 gesta (posun, pinch, otočení, kapsle +, −, sever 44 px; tah jen od hvězdy na řadě);
   - 11.6 poloha (při 1. otevření mapy, hrubá, jen v zařízení);
   - 11.5 upozornění „Tmavá noc“ atd. (web: Notification API jen v PWA; rozhraní `notifications` do sit-sdk jako návrh minor verze);
   - 11.2 karta souhvězdí s 5 vzorovými kartami (Ori, UMa, Cas, Sco, Cru) z data/karty, fotky jen ESO / ESA-Webb;
   - ukázka (?ukazka=1): na mapě tlačítko „Další návštěva“ místo času.
3. B4: automatické kontroly + kritik; B5: recenzent a tester (390, 720, 1024, ar, ja).
4. Hlášení uživateli: krátce, co jde vyzkoušet v Domově → Náhledy → Mirasky · hra.

## Noc 18.–19. 12. (Vojta: „pokračuj v přípravě celou noc, pracuj, vymýšlej, testuj, ověřuj“)
Limity ve 22:10 jsou 5h 21 % a týden 56 % (reset 19. 12. v 18:00). Strop noci je týden 80 %, pak už jen levné kontroly.
1. Vývojář: poloha bez dialogu (běží), potom zvuk a hudba podle ZADANI (procedurální ambient, 12 SFX, stoupající pentatonika) a minimapa s otočeným výřezem.
2. Karty: druhá dávka, aby měla karty skupina 1 a 2 (Dnes nad tebou a Zvěrokruh, asi 20 souhvězdí) v cs a en, s fotkami ESO a ESA/Webb nebo vlastní kresbou, potom překlad a kontrola druhým modelem. Samostatný agent, jen data/karty.
3. Uživatelský test kolo 2 po opravách: Tereza znovu (kalibrace oprav) a 2 nové persony, z toho jedna „po týdnu“ (Mlhovina, Expozice, nákupy, atlas).
4. Tester a recenzentka: B5 na noční změny.
5. Ráno souhrn pro Vojtu v 7:00, ne dřív (ticho 22–7).

## Stav noci 19. 12. ~1:50 (týden 71 %, strop 80 %)
**Hotovo:**
- poloha bez ptaní;
- zvuk a hudba;
- minimapa;
- šipka;
- feedback a analytika (sdk 1.3.0);
- Android a iOS slupka (APK, skripty pro simulátory čekají na Vojtu);
- UT1–UT3 a opravy (412a44b);
- B5 noc prošla (fb84f11);
- karty 40 z 88 (dávky 2 a 3).

**Běží:** správkyně DS připravuje návrh Smaragdu 2.2 (písmo v rem) k Vojtovu OK.

**Ráno pro Vojtu (souhrn v 7:03 je naplánovaný v relaci přes cron):**
- spustit 2 skripty simulátorů;
- schválit jméno balíčku cz.sitter.mirasky;
- dát OK ke Smaragdu 2.2;
- poslechnout si hudbu;
- rozhodnout odesílání analytiky (kam, později).

**Další na řadě:**
- karty dávka 4 (zbylých 48);
- UT4 po opravách UT3;
- vyhodnotit snímky ze simulátorů;
- otestovat na Vojtově iPhonu přes Apple ID zdarma.

## Onboarding (Vojta, 19. 12.)
- Připravit během dne. Rešerše zadaná výzkumné relaci → VYZKUM-ONBOARDING.md.
- Pak: designérka návrh (hraním hned, postupné odhalování, rytmus návratu, světlo, karta jako odměna, velké písmo), kritik, vývojář, uživatelský test kolo 4 se zaměřením na prvních 10 minut a 2. návštěvu.

## Impeccable (od 19. 12., zpráva hlavní Minie)
- Dovednost `impeccable:impeccable` slouží ke kritice, auditu a doladění před každým náhledem pro Vojtu, u Mirasky i před B5.
- Vždy proti Smaragdu, nikdy místo něj. Při rozporu vyhrává Smaragd, odchylka jde přes relaci Design a Vojtovo OK.
- `IMPECCABLE_HOME=/Users/hub/kod/.impeccable`. Žádné hooks ani `npx impeccable install`, ručně jen `detect --json --changed`.
- DESIGN.md z `init` nesmí odporovat Smaragdu.
- Předat designérce a kritičce při dalším zadání.
