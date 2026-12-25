# Mapemo: mírnější první opakování (25. 12. 2026)
Podnět: umělá hráčka Tereza (Maďarsko, 56 %, 1 hvězda). Pravidlo a návrh testů: `~/kod/vyzkum/prilezitosti/kola-appek/2026-12-25/OBTIZNOST-DRUHY-DEN.md` (f2b697c), body 1 až 6. Dělá se jako vlastní commit po `OPRAVY-HRACI-2512-B.md`, na větvi spojeni.

- Dnešní pravidlo: `lehci()` v `app/prvni.js` (jen první dvě země nového hráče), `kresbaDavky`, použití v app.js („cele“).
- **Uložený postup z TestFlightu se nepřepisuje.** Co je potřeba navíc (výsledek prvního opakování), se ukládá zpětně slučitelně; starý postup bez údaje: země, kterou už hráč někdy nakreslil zpaměti aspoň na 70 %, se nezlehčuje.
- **Rozvrh (kdy se opakuje) se nemění, jen stupeň.** `jadro/` neměnit, pokud to jde vyřešit v `app/`; když ne, napiš proč a co.
- Bod 3 (`zpameti = true` i po nezdaru): stupeň se rozhoduje podle výsledku, ne podle tohoto příznaku. Pravidlo „tři tvary čekají na první kreslení zpaměti“ musí dál fungovat.
- Po téhle změně zkontroluj doporučený stupeň v přehledu Stupně a věty karty Dnes, ať říkají totéž, co hra opravdu vybere (bod 12 druhé dávky).
- Čísla 50 a 90 % a „dvě poslední“ jsou odhad: na jednom místě jako pojmenované hodnoty.
- Testy podle Výzkumu, k tomu pětidenní hráč se slabými výsledky a zkušený hráč (Lukas), starý postup z TestFlightu. Hranice startu 1150 kB platí.
