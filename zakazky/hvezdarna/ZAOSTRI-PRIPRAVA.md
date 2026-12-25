# Mirasky: Zaostři, příprava bez ovládání (25. 12. 2026)
Zadání: `ZIVE-ZADANI.md` verze 7, první oddíl. Vojta: „Dáme to do vydání ten dalekohled.“ Ovládání (víc koleček a ostření) **nestavět ani nenavrhovat**, čeká na prototyp Výzkumu a Vojtův výběr.

## Kde
`~/kod/mirasky-zaostri`, větev `zaostri`, z main `c89c689`. `~/kod/mirasky` se nedotýkej. Žádný push, stash, reset. `node_modules` je odkaz, necommitovat. Uschovaný kód dalekohledu a ikona: `git show 21d561b` (co se odebralo), dřívější `7d7384c`.

## Co postavit
1. **Vypínač** `ZAOSTRI` tam, kde jsou ostatní přepínače sestavení, výchozí **vypnuto** v ostrém i TestFlight sestavení. Zapnout jde jen zkušebním sestavením nebo v Developeru, když to tam ostatní funkce mají. S vypnutým se hra chová přesně jako dnes a v ostrém balíku nový modul není.
2. **Vstup:** po dokreslení celého souhvězdí, které má fotku, jedna nabídka na výsledku; a na kartě souhvězdí, dokud nález není. Jen u souhvězdí s fotkou. Nikdy při první návštěvě u prvních dvou souhvězdí. Jde ji nechat na jindy, nic neblokuje, nezávisí na ní světlo ani dokreslení. Pořadí s Jasnou nocí, Okolím a meteory: nejvýš jedna nabídka navíc najednou.
3. **Obrazovka v líném modulu** `hra/zaostri.js`: kruhový výhled, fotka, autor a licence vždy pod ní, Zpět, „Nechat na jindy“. Ovládání je samostatná součást s rozhraním, které si napiš a zdokumentuj v hlavičce: dostane plátno, obtížnost (pořadí nálezu), `klid` a hlásí ostrost 0 až 1 a dokončení. Zatím jen **zkušební náhrada** (jeden posuvník `input range`) viditelná pouze ve zkušebním sestavení, ať jde projít celá cesta.
4. **Fotky:** 35 souhvězdí je má už dnes na kartách (`data/karty/`). Nic nestahuj. Ověř počet, že každá má autora, originál, licenci s komerčním užitím a velikost stačí na kruhový výhled na telefonu. Tabulka do `zakazky/hvezdarna/ZAOSTRI-FOTKY.md`, chybějící vypiš.
5. **Nález na kartě:** kdy se zaostřilo a zaostřená fotka. Dnes fotka na kartě vidět je: rozehraným hráčům **nesmí zmizet nic, co už vidí**. Navrhni nejšetrnější řešení, zapiš ho a postav ho.
6. **Uložení:** místo ve stavu s převodem starších uložení, přenos na jiný telefon ho nese, poškozená hodnota nic neshodí. Test se starými uloženími (`testy/stara_ulozeni.json`).
7. **Přístupnost:** jde jedním prstem, klávesnicí i čtečkou (rozhraní s tím počítá), 320 px, písmo 200 %, omezený pohyb, na šířku.
8. Texty do všech 20 jazyků jen pro vstup a obrazovku (málo klíčů). Popisy objektů ne.

## Meze
- Žádné nativní změny, žádné balíčky, žádná změna sit-sdk ani Smaragdu. Obtížnost ani ceny neměnit.
- Start 760 kB a hra.js 286 720 B: nový kód patří do líného modulu, v hra.js jen háček.
- Nikdy necommituj `data/vystup/*.json`, `ios/App/App.xcodeproj/project.pbxproj`, `swiftpm/`.
- Testy `python3 -m unittest discover -s testy`, celý výpis přečíst. Zkušební sestavení do `~/kod/mirasky/dist/zaostri/`, prohlížeč na `http://localhost:18795`, vlastní záložka.
- Zpráva: hash, co je hotové, co ověřené a jak, co ne, rozhodnutí, snímky do `~/minie/data/hlaseni/mirasky-zaostri/`. Nejvýš 25 řádků.
