# Otázka, karty znamení a týdenní horoskop

Výzkum, 24. 12. 2026. Texty `cs.json` a `en.json` (stejná stavba). **Do dalších 18 jazyků nepřekládat, dokud je nezkontroluje Minie.**

| Klíč | Co to je |
|---|---|
| `otazka` | obrazovka po prvním souhvězdí, výběr znamení, vysvětlivka, vypínač |
| `otazka.profil_*`, `tyden_obloha`, `datum_den`, `datum_mesic` | nadpisy a řádky v profilu a v týdnu. `datum_mesic` je měsíc v kalendáři (January, enero), ne těleso |
| `znameni` | 12 karet: věta „podle tradice“, kdy je Slunce ve znamení a kdy v souhvězdí. Jen doplněk, kde hledat, historii a mýtus už karty mají |
| `rozdil`, `hranice` | proč se znamení a souhvězdí liší; narozeniny na hraně |
| `poloha`, `planety`, `ve_znameni`, `vzdalenost`, `vety` | horoskop: 6 těles × 7 vzdáleností × 2 znění = 84 vět |
| `mesic`, `souhvezdi` | závěr o skutečné obloze |

## Jak se skládá týden
1. Nadpis `otazka.nadpis_tydne`, pod datem vždy `otazka.vysvetleni` (dole by ji při velkém písmu skoro nikdo neviděl).
2. Jedna nebo dvě planety: věta o poloze a k ní výklad. Vybírá se ta, jejíž věta odpočívala nejdéle, nejméně 8 týdnů. Když podmínku splní jedna, horoskop je kratší; když žádná, ukáže se ta nejstarší (v testu 7 týdnů).
3. Planeta, která během týdne mění znamení, se vynechá, jinak by věta část týdne neplatila.
4. Věta o Měsíci podle fáze uprostřed týdne.
5. Věta o hráčově souhvězdí podle výpočtu výšky: `vecer`, `noc`, `rano`, `slunce`, `necele`, `nizko`.

Výběr závisí jen na datu a znamení, počítá se od 28. 12. 2026. Stejný týden dá na každém telefonu stejný text a nic se neposílá. Vzor je `sloz.py`, polohy planet `polohy.mjs` z výpočtu hry.

**Ověřeno na 104 týdnech a 12 znameních:** věta o planetě se vrátí nejdřív po 7 týdnech, polovina až po 20 a víc. První rok je opakovaných 41 až 45 vět, asi polovina. 8 až 12 týdnů ze 104 má jen jednu planetu. Věty o Měsíci se vracejí asi po čtyřech měsících.
**Neověřeno:** rodilý mluvčí angličtiny; výběr stavu `souhvezdi` je jen popsaný, ne naprogramovaný.

## Hranice
Žádné zdraví, peníze, osud ani sliby; `sestav.py` hlídá zakázaná slova. Datum narození je jen den a měsíc. Výklady jsou napsané pro hru, tradice dokládá jen planety, živly a vzdálenosti znamení. Proto to říká i vysvětlivka.

Změna textu: upravit `vety.py` nebo `karty.py`, pak `python3 sestav.py`.

## Požadavky na Továrnu
1. **Datum narození neukládat, uložit jen znamení.** Text `datum_proc` to hráči slibuje. Kdyby se datum uložilo do `meta`, odešlo by v přenosovém kódu (`vycisti()` v `prenos.js` vynechává jen `mojeNoc` a `vzkazy`) a na Androidu i v záloze telefonu (`allowBackup="true"`). Doplnit test, že po výběru znamení datum v uložení není.
2. **Znamení v přenosovém kódu být může**, na novém telefonu má zůstat. Do událostí analytiky nepatří.
3. **Věta `souhvezdi.vecer[1]`** slibuje, že klepnutí ukáže směr. Klepnutí má otevřít mapu oblohy na souhvězdí hráče. Když to v první verzi nebude, zkrátit na „Tvoje souhvězdí svítí hned po setmění.“ / „Your constellation shines right after dark.“
