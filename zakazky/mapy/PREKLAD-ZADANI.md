# Překlad Mapema: zadání pro jednoho překladatele (25. 12. 2026)
Přečti `PREKLAD.md` vedle. Pracuj v `~/kod/mapy-preklady` a piš **jen** soubory svých jazyků:
1. `app/texty/<j>.json` (zdroj `en.json`, smysl `cs.json`), všechny klíče ve stejném pořadí.
2. `app/karty-texty/<j>.json` (totéž).
3. `data/jazyky/<j>.json`: oddíly `tvary` a `mesta` už tam jsou, **neměň je**. Přidej `vety`, `kusy`, `casti` podle `~/kod/tovarna/zakazky/mapy/preklad-zdroj.json` (stejná id, stejný počet a pořadí kusů).

- Překládej z angličtiny sám jako rodilý autor textů pro mobilní hru, ne slovo od slova. Žádný strojový překlad přes web, nic nestahuj.
- Jména míst ve větách a kusech ber z `tvary` a `mesta` téhož jazyka. Zbylá (hory, zálivy) podle běžného úzu jazyka. Když si nejsi jistý, zapiš do zprávy.
- Směry v pomůckách (vlevo, vpravo, nahoru, dolů, sever, jih) musí přesně sedět s angličtinou. Je to návod, jak kreslit, záměna je chyba. Neplatí zrcadlení, ani v arabštině.
- Pomůcka nejvýš 90 znaků (v latince), jméno kusu nejvýš asi 40.
- Proměnné `{…}` přesně, množná čísla se všemi tvary jazyka. Tlačítka krátká.
- Piš po částech do souborů skriptem v `$TMPDIR` (JSON přes `json.dump(..., ensure_ascii=False, indent=1)`; u textů drž podobu en.json), ať se nic neztratí. Texty píšeš ty, ne skript.
- Kontrola: `node --test testy/jazyky_test.mjs` (čti výpis pro svoje jazyky) a vlastní druhé přečtení celého souboru proti angličtině: směry, čísla, záporky, délky.
- **Necommituj**, souběžně píšou jiní. Zpráva nejvýš 12 řádků: co je hotové, kde si nejsi jistý, co test hlásí.
