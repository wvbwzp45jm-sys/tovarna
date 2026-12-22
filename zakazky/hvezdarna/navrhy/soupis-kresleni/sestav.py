"""SOUPIS.md ze soupis.json."""
import json, math
D = [x for x in json.load(open('soupis.json')) if x['obloha'] != 'vzor-test']
o = ["# Soupis kreslení: co hráč nakreslí sám (Vojta 22. 12.)", "",
"Měřeno skriptem nad hrou (soupis.mjs, mirasky 2cf0e08 s rozdělaným přesunem roje), displej 320 px, nic nezměněno. Moje noc a Slavné noci mají stejné obrazce jako dnešní obloha.", "",
"## Závěr", "",
"- **Čáry chybějící v kouscích: žádné.** Každá čára všech obloh patří právě do jednoho kousku. Přesto je hráč nekreslí všechny, ze tří důvodů:",
"  1. **Snímek noci (Expozice)** přidá souhvězdí celý kousek bez kreslení (jadro.js dokonci, cilExpozice, hlavně 3. skupina). Hra čáry dokreslí a případně souhvězdí i dokončí.",
"  2. **Slabé hvězdy** ve skupinách 4 až 8 tvoří samostatné kousky bez čar, hráč se jen dotýká bodů. Podle měření k přiblížení jich je 381 proti 139 kouskům s čarami. Souhvězdí se dokončí až po nich, takže poslední „kousek“ jsou tečky a pak se zanimuje celý obrys. To nejvíc odpovídá Vojtovu popisu.",
"  3. **Krátké čáry:** když jsou obě hvězdy do 28 px od prstu, čára se spojí sama. Přiblížení z 22. 12. jejich počet na dnešní obloze snížilo ze 136 asi na 50 z 657.",
"- **Start není vyznačený.** Prstenec kolem první hvězdy je jen v úvodu hry. Jinak vodítko vychází z první hvězdy v datech, ze které to jedním tahem často nejde.", "",
"## Čísla", "", "| Obloha | Souhvězdí | Čar | Kousků dnes | z toho nejdou jedním tahem | jdou, ale první hvězda není správný start | Kousků, kdyby každý byl jeden tah | nejvýš 12 čar | nejvýš 8 čar |", "|---|---|---|---|---|---|---|---|---|"]
for ob in dict.fromkeys(x['obloha'] for x in D):
    X = [x for x in D if x['obloha'] == ob]; K = [k for x in X for k in x['kusy']]
    f = lambda n: sum(math.ceil(l / n) for x in X for l in x['delkyTahu'])
    o.append(f"| {X[0]['nazevOblohy']} | {len(X)} | {sum(x['car'] for x in X)} | {len(K)} | {sum(k['tahu'] > 1 for k in K)} | {sum(k['tahu'] == 1 and not k['prvniJeStart'] for k in K)} | {f(999)} | {f(12)} | {f(8)} |")
o += ["", "Jeden tah = každou čárou právě jednou. Vracet se po hotové čáře hra dovoluje, s jedním krátkým návratem by kousků bylo méně.", "",
"## Souhvězdí", "", "Tahy = nejmenší počet tahů na celý obrys, v závorce počty čar v nich. Potíže: N = kousek nejde jedním tahem, S = první hvězda není start, R = kousek z oddělených částí, K = krátké čáry i po přiblížení.", "",
"| Obloha | Souhvězdí | Čar | Kousků dnes | Tahy | Potíže |", "|---|---|---|---|---|---|"]
for x in D:
    k = x['kusy']; p = [z for z, a in (("N %d" % sum(q['tahu'] > 1 for q in k), any(q['tahu'] > 1 for q in k)), ("S %d" % sum(q['tahu'] == 1 and not q['prvniJeStart'] for q in k), any(q['tahu'] == 1 and not q['prvniJeStart'] for q in k)), ("R %d" % sum(q['casti'] > 1 for q in k), any(q['casti'] > 1 for q in k)), ("K %d" % sum(q['kratkePoPriblizeni'] for q in k), any(q['kratkePoPriblizeni'] for q in k))) if a]
    o.append(f"| {x['nazevOblohy']} | {x['jmeno']} | {x['car']} | {len(k)} | {x['tahuCele']} ({', '.join(map(str, x['delkyTahu']))}) | {', '.join(p) or '–'} |")
open('SOUPIS.md', 'w').write('\n'.join(o) + '\n')
