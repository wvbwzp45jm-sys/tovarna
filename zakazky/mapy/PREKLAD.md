# Mapemo: podklad pro překladatele

Zdroj je anglické znění (`app/texty/en.json`, `app/karty-texty/en.json`, `data/obsah.json`, `data/evropa/obsah.json`), český text vedle pomáhá se smyslem. Appka: hráč kreslí prstem obrysy zemí, řek a ostrovů z paměti, pokládá města na mapu a sbírá karty. Jazyky: ar, de, es, fr, hi, id, it, ja, ko, nl, pl, pt-BR, ru, th, tr, vi, zh-Hans, zh-Hant (cs a en jsou hotové).

## Kam se píše

| Soubor | Co v něm je |
|---|---|
| `app/texty/<jazyk>.json` | všechny texty hry (kolem 340 klíčů) |
| `app/karty-texty/<jazyk>.json` | texty karet (kolem 40 klíčů) |
| `data/jazyky/<jazyk>.json` | obsah: `tvary`, `mesta`, `vety`, `kusy`, `casti` |
| `app/pojistka.js`, tabulka `T` | pět vět chybové obrazovky při pádu startu (jen u zapnutého jazyka) |
| `app/app.js`, konec souboru | tři věty „mapy se nenačetly“ (dnes jen cs a en, pro další jazyk doplnit) |

Formát `data/jazyky/<jazyk>.json`:

```json
{ "tvary": { "cesko": "Tschechien" },
  "mesta": { "cesko/praha": "Prag" },
  "vety":  { "cesko": "Jedna věta o tvaru." },
  "kusy":  { "cesko": [ { "jmeno": "…", "pomucka": "…" } ] },
  "casti": { "spojenekralovstvi": [ "Nordirland" ] } }
```

- Klíče jsou z `obsah.json`. Klíč města je `země/český název bez háčků` (nebo `id` z `data/mesta/`).
- `kusy` mají stejný počet a pořadí jako v obsahu; u tvarů s částmi nejdřív kusy tvaru, pak kusy částí.
- `tvary` a `mesta` dodává Výzkum do `~/kod/vyzkum/prilezitosti/slepe-mapy/jmena/<jazyk>.json`, do appky je převezme `python3 -I skripty/jazyky.py`. Překladatel je neopisuje.
- Co chybí, ukáže se anglicky. Zapnutý jazyk (`JAZYKY` v `app/prepinace.js`) musí být úplný.

## Slovníček

Jeden pojem = jedno slovo v celé appce.

| Česky | Anglicky | Co to je |
|---|---|---|
| tvar | shape | co se kreslí: země, řeka, ostrov, město |
| obrys | outline | čára kolem tvaru |
| čára | line | to, co hráč nakreslil |
| kus | piece | část obrysu mezi dvěma kroužky, dá se procvičit zvlášť |
| kroužek | ring / circle | značka na konci kusu |
| body | dots | opěrné tečky, čím vyšší stupeň, tím jich je méně |
| stupeň | level | Obkreslit → S body → Méně bodů → Dva body → Bez bodů |
| karta | card | sběratelská karta s údaji a příběhem, odemyká se nakreslením |
| atlas | atlas | domovská mapa s tím, co hráč umí |
| opakování | review | tvar se v daný den vrací k procvičení |
| trefa / vedle | a hit / off | jak přesně je položené město |
| zpaměti | from memory | bez předlohy |

## Tón

- Oslovuje se přímo a přátelsky: tykání tam, kde je v hrách běžné (de du, fr tu, es tú, it tu, nl je, pl ty, pt-BR você, ru ty, tr sen), jinde běžná zdvořilost hry (ja です/ます, ko 해요체, zh 你).
- Krátce. Bez rodu hráče (žádné „udělal jsi“ ve tvaru, který se mění podle rodu; přeformuluj).
- Bez pomlček uprostřed vět, bez vykřičníků navíc, bez emoji.

## Proměnné a množná čísla

- `{n}`, `{co}`, `{km}` atd. zůstávají přesně tak, jen se smí přesunout. Věta je v jednom klíči, nic se neskládá.
- Kde je v angličtině objekt `{ "one": …, "other": … }`, napiš všechny tvary, které má jazyk podle CLDR (`new Intl.PluralRules(j).resolvedOptions().pluralCategories`): ru a pl i `few` a `many`, ar všech šest, ja, zh, ko, th, vi, id jen `other`. Test chce i tvary, na které vyjdou čísla 0 až 200.
- Kde `one` platí i pro jiné číslo než 1 (ru 21, fr 0), musí `one` obsahovat `{n}`.
- `{co}`, `{mesto}`, `{kus}` jsou jména vkládaná v 1. pádě. V jazycích se skloňováním (ru, pl, de se členy, tr s příponami, hi) postav větu tak, aby jméno stálo samostatně: za dvojtečkou, v nadpisu, bez předložky a bez přípony.
- `{kde}` dostává jedno z `smer.kde.*` („vlevo nahoře“), `{smer}` světovou stranu `smer.*`. Obojí musí do věty sedět beze změny tvaru.
- Interpunkce: `seznam.carka` je oddělovač ve výčtu (ja „、“, zh „、“, ar „، “), `dnes.kusy`, `konec.kus` a `popisek` jsou dvojtečkové vzory (fr „ : “, zh „：“). Mezi celé věty hra dává mezeru, v ja a zh nic.

## Délky

- Test `testy/jazyky_test.mjs`: nejdelší slovo v tlačítku se musí vejít na 320 px při písmu 200 % (zhruba 8 až 9 znaků šířky „m“). Dlouhá složená slova (de, nl) nahraď kratším výrazem.
- Tlačítka jeden až tři slova, popisky přepínačů (`hlasitost.*`, `vrstva.*`, `stupen.*`) co nejkratší, ostatní věty zhruba do 130 % angličtiny.
- Jména tvarů se píšou i do mapy, drž běžnou krátkou podobu (Česko, ne Česká republika). Test obsahu jim povoluje nejvýš 60 znaků.

## Co se nepřekládá

- Mapemo, jména jazyků v Nastavení, „Developer“.
- Proměnné, klíče, čísla, značky jednotek „km“ a „km²“, zdroje a autoři fotek, odkazy.
- Česká jména měst v `data/mesta/` (`jmeno.cs`) jsou klíče uloženého postupu, neměnit.

## Písmo a směr

- Arabština jede zprava doleva sama (`?lang=ar`), mapa a světové strany se nezrcadlí.
- Písmo pro ar, hi, th, ja, ko, zh, ru, vi je systémové písmo telefonu (řeší Smaragd).

## Zkouška

`python3 -I skripty/sestav_app.py <složka>` a `index.html?test=1&lang=<jazyk>`; `lang=xx` je umělý jazyk se slovy o 40 % delšími. Kontrola: `node --test testy/jazyky_test.mjs`.
