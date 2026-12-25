# Příběhy na nebi (Mirasky, zadání 25. 12. 2026 večer)
Vojta schválil pořadí 1 Příběhy, 5 Pokaždé jiná mlhovina, 4 Celé nebe zpaměti, 2 Moje souhvězdí (napřed hratelná zkouška). Nebe jinde se nestaví.
Podklad: ~/kod/vyzkum/prilezitosti/kola-appek/2026-12-25-kolo2/MIRASKY.md a mirasky-navrhy-2.jpg (první obrázek).

## Co to je
Souhvězdí z jednoho příběhu ho po dokreslení sama odvyprávějí. Věta po větě, a s každou větou se rozsvítí čáry těch, o kterých mluví. Cíl na dobu po 15. dni, kdy jsou roční obrazy složené.

## Pravidla (rozhodla Továrna)
1. Jen dnešní obloha (IAU). Souhvězdí se počítá, jakmile je hotové, na hvězdičkách nezáleží. Žádné světlo ani odměna navíc, ceny a pravidla mapování beze změny.
2. Nedokončený příběh se vypráví, dokud jsou všechny postavy věty nakreslené; pak se zastaví („…“) a tlačítko nabídne chybějící. Text další věty se nikdy neukáže předem.
3. Tlačítko nikdy neslibuje, co neudělá: bez dost světla „Šetřit na: X“, stejně jako na kartě a u ročního nebe.
4. V „Kam teď?“ je nejvýš jeden řádek navíc. Dokud nejsou složené roční obrazy, patří jim; potom nejbližšímu nedokončenému příběhu. Všechny příběhy jsou ve Všech souhvězdích.
5. Hotový příběh se přehraje jednou sám po dokreslení posledního souhvězdí, potom kdykoli z atlasu. Klepnutí přeskočí na další větu, zavřít jde vždy. Při omezeném pohybu bez animace, text celý.
6. Mýtus se podává jako vyprávění, sporný výklad to řekne ve větě. Lacaille a Nizozemci jsou skutečná historie.
7. Nic neposílá hráče ven ani nepodmiňuje pohledem na skutečnou oblohu. Nic neodchází z telefonu.
8. Přepínač PRIBEHY = false ve vydani.js; zapnuté jen ve zkušebním sestavení, Developer to umí vypnout, ostré ho nemá.

## Formát (dohoda mezi autorkou textů a vývojářkou)
- `hra/pribehy/celky.json`: {"poradi": ["andromeda", …], "celky": {"andromeda": {"druh": "mytus"|"historie", "cleni": ["Cas","Cep","And","Cet","Per","Peg"], "vety": [["Cas"], ["Cet"], …]}}}
  Pole vety = kdo svítí při dané větě (1 až 3 zkratky IAU z členů). Každý člen je aspoň v jedné větě. Pořadí ve větách má dávat napětí: konec nejde uhodnout z první věty.
- `hra/pribehy/<jazyk>.json` (20 jazyků jako hra/texty): {"andromeda": {"nazev": "…", "vety": ["…", …]}}, počet vět všude stejný jako v celky.json.
- Texty tlačítek a rozhraní jsou zvlášť v `hra/pribehy-texty.json` (vývojářka).
Klíče celků: andromeda, orion, herkules, argo, havran, ikarios, asklepios, lacaille, morepl.
