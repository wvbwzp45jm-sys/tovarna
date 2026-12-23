# Přenosový kód nesmí tiše nést datum a místo z Moje noc (23. 12., nález Výzkumu, zadala Minie)

**Ověřeno v kódu:** mojenoc.js ukládá do `meta.mojeNoc` datum, čas, jméno místa a souřadnice (2 desetinná místa). `exportCode` (sdk, sit/sdk/src/profil.js) bere celé uložení a kód není šifrovaný. Popis Moje noc přitom slibuje, že datum ani místo nikam neodcházejí.

## Řešení
- Kód `meta.mojeNoc` standardně neobsahuje. Vynechat na všech místech, kde se může objevit (i odložené oblohy a záloha původního stavu z prevod.js).
- Když má hráč Moje noc vyplněnou, je u „Přenést na jiný telefon“ vypínač „Přidat i datum a místo z Moje noc“, výchozí vypnuto, pod ním „Zapni, jen když přenášíš na svůj telefon.“ Změna vypínače kód hned přegeneruje. Kdo nic vyplněného nemá, nevidí nic navíc.
- Při načtení kódu bez Moje noc zůstane ta, kterou má telefon, kam se načítá. Když ji nemá ani ten, hra řekne, že se má nastavit znovu.
- Starší kódy se načtou jako dnes.
- V kódu zůstává hrubé místo hry z časového pásma (město pásma), přezdívka a postup. Zkontrolovat, že nic přesnějšího.
- 20 jazyků, nejdřív podívat, jestli jde řešit ve hře; společné sdk měnit jen nepovinným parametrem, jiné hry se nesmí změnit.

## Testy
Vygenerovaný kód dekódovat a hledat datum, místo i souřadnice (vypnuto = nic, zapnuto = vše); načtení do prázdného a do vyplněného telefonu; starý kód.
