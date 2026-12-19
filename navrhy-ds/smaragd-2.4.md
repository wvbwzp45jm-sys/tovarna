# Smaragd 2.4: návrh · 19. 12. 2026

Podklad: rozbor Výzkumu `~/kod/vyzkum/interni/domov/ROZBOR-DOMOV-2026-12-19.md` (body 6 a 7) a review Smaragdu `review-2026-12-19.md` (N5, N6, N17, N21). Vojta 19. 12.: „Odložit a Přehled přes Design“. Čeká na Vojtovo OK.

## D33 · Úkol: Odložit a Vrátit

**Bez tahu.** Smaragd tah na řádku nemá a nezavádí ho. Tah se nedá objevit, nejde klávesnicí ani přes VoiceOver, na iPhonu se u levého okraje tluče s gestem Zpět a na řádku s rolováním.

**Klepnutí na text úkolu** (ne na zaškrtávátko) otevře list zespodu (`.list`, husté sklo):
- Nahoře text úkolu, nejvýš 2 řádky, a vpravo Zavřít (`.tlacitko.ikonove`, `zavrit`).
- Pod ním volby jako řádky 52 px s ikonou a konkrétním časem vpravo, aby nebylo nutné počítat:
  - `kalendar` **Zítra ráno** · „ne 20. 12. 8:00“
  - `kalendar` **Za týden** · „so 26. 12. 8:00“
  - `kalendar` **Jiný den…** · rozbalí pole data (`.pole` `type="date"`) a tlačítko Odložit
  - `hotovo` **Hotovo**
- Opakovaný úkol, který jde odškrtnout jen v Připomínkách: místo Hotovo řádek „Opakuje se · odškrtni v Připomínkách“ bez akce. V seznamu pak nebude mrtvé zaškrtávátko na 45 %, ale ikona `rutiny` (řeší N17).
- Žádné plné zelené tlačítko, volby jsou rovnocenné.

**Po akci** se list zavře a ukáže toast s jedinou akcí Vrátit (existující `.toast > button`, 5 s): „Odloženo na ne 8:00 · Vrátit“, „Hotovo · Vrátit“. Toast „Hotovo · Vrátit“ ukáže i zaškrtávátko v řádku. Odchylka to není, vzor je ve Smaragdu od 1.4.

**Nové v CSS:** jen `button.radek` (řádek jako tlačítko: reset, plná šířka, zarovnání vlevo, focus). Ostatní je hotové.

## D34 · Přehled pro domácnost, Dílna na konci

**Bez přepínače osob.** Vojta už dřív nechtěl „Jsem Vojta / Anička“ a 19. 12. rozhodl, že Přehled je společný (N6). Přepínač by byl volba, kterou si každé ráno někdo musí pamatovat.

Nové pořadí šablony Přehled:
1. **Hlavička** se souhrnem.
2. **Hláška** jen o domácnosti (offline, Rohlík se nepovedl, nedá se odškrtnout). Upozornění Minie sem nepatří.
3. **Dnes** (jako teď).
4. **Domácnost:** karta „Nákup“: „Rohlík přijede pá 8–9 · košík 12“, „Do obchodu 7“, nejvýš 2 řádky, které vedou do Nákupů. Soutěže zůstávají kartou v Projektech („získáno 550 Kč“, nově i „dnes výhra“).
5. **Projekty:** rodinné karty (Knihy, Soutěže, LEGO, Rodokmen, Budovy).
6. **Hry.**
7. **Dílna** (`.oddil` „Dílna“, poslední): Stav Minie, Továrna, Týmy a agenti, Design systém. Řádek stavu u Stavu Minie nese upozornění a limity: „1 upozornění · 5h 22 % · týden 89 %“. Hláška „Minie má 1 upozornění pro Vojtu“ z 2.3 tím z horní části odchází.

Pro Vojtu je všechno o dva palce níž, ale pořád na Přehledu. Anička má nahoře jen domácnost.

**Nové v CSS:** nic. Mění se jen šablona Přehled v README (pořadí, oddíl Dílna, pravidlo „technika jen v Dílně“).

## Brána (2.3)

- Kritik nad náhledem v Domově před vydáním.
- Měření na 390 / 320 px, písmo 200 %, světlý a tmavý režim.
- Postaví relace Domov po Vojtově OK.
