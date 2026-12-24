# Mirasky 24. 12., balík A: hvězdy, dalekohled, Mlhovina

Zdroj: ZIVE-ZADANI.md verze 5, volby 4, 6 a 10. Repo `~/kod/mirasky`, výchozí commit a082c3e. Tři samostatné commity v tomhle pořadí.
Spodní ovládání (volba 5) sem **nepatří**, tlačítka ani jejich rozvržení neměnit.

## 1. Spojované hvězdy vidět vždy
- Každá hvězda kresleného souhvězdí je vidět od začátku tahu ve všech stupních, i bez dalekohledu (`hra/scena.js`, dnes `if (slaba && …) return`). Slabší jen méně jasně, ale zřetelně i na šířce 320 px a za překážkou „mlha“.
- Texty `novy_stupen_4` a `novy_stupen_5` říkají, že slabé hvězdy ukáže jen dalekohled. Přepsat pravdivě ve všech 20 jazycích.
- Dalekohled sám zatím nechat, jen nic neskrývá.

## 2. Zrušené vylepšení dalekohledu, světlo zpátky
- Vrátit přesně, co hráč zaplatil: součet `zaokr(60 × 1,8^k)` pro k = 0 … úroveň − 1. Čísla brát z parametrů, ne z hlavy.
- Připsat **jen jednou**, i po dalším spuštění, záloze, přepnutí oblohy, starém přenosovém kódu a pádu uprostřed. Nejprostší: připsání a vynulování úrovně v jednom zápisu téhož stavu. Úroveň je společná všem oblohám.
- Ověřit, jestli úroveň dnes ještě něco ovlivňuje (`jadro.js` kolem řádku 227). Pokud ano, napsat co, a hráči nic neubrat.
- Řádek s úrovní z koupených věcí pryč. Hráči jednou říct: „Vylepšení dalekohledu končí. Vrátili jsme ti {n} světla.“ (20 jazyků; podklad Výzkumu oddíl 2).

## 3. Mlhovina po třech dokreslených souhvězdích
- Místo `mlhovina.odDne` a podmínky druhé skupiny: aspoň 3 celá dokreslená souhvězdí. Číslo do parametrů.
- Kdo už ji má (`stav.mlhovina !== null`), tomu zůstane, i když má souhvězdí míň.
- Objekt musí být vždy vybratelný, i když je otevřená jen 1. skupina. Pravidla 36 h pauzy a úplňku beze změny.
- `data/jadro.py` a `hra/jadro.js` ve shodě (test_parita).

## Hotovo znamená
- Staré uložené hry (`testy/stara_ulozeni.json`) projdou, nic se neztratí. Nový test ke každému bodu.
- Všechny testy OK, `dist/native/hra.js` do 286 720 B (teď 285 325, strop se nezvyšuje: nové věci do líných modulů nebo úspora jinde).
- Sestavení a kontrola shody podle STAV.md. Commitovat jen vlastní soubory.
