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
