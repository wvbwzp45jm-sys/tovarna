# Mirasky: podklad ke stupňům, první návštěvě, Kukátku a světlu

Výzkum → Továrna, 24. 12. 2026. Doplňuje živé zadání v5 (volby 1–6 a 10). Čísla označená **návrh** jsou úsudek a patří do `parametry.json`, ať jdou ladit. Data a referenční výpočet: `podklady/prvni-navsteva-okoli/`.

## 1. Pět stupňů obtížnosti
**Stupeň se řídí počtem dokončených souhvězdí, ne skupinou.** Hranice jsou stejné jako u cen: do 5, 15, 30, 55 a dál. Dnes je v kódu podle skupiny (`stupenTieru`), proto by jedno souhvězdí mělo pořád stejný stupeň.

| Stupeň | Dokončených | Vodítko | Hvězdy obrazce | Hvězdy okolo | Výřez |
|---|---|---|---|---|---|
| 1 | 0–4 | všechny čáry | zvýrazněné | tlumené | 1,0 |
| 2 | 5–14 | jen nejbližší čára | zvýrazněné | tlumené | 1,0 |
| 3 | 15–29 | žádná, čára vznikne tahem | zvýrazněné | tlumené | 1,0 |
| 4 | 30–54 | žádná | skutečný jas | skutečný jas do 5. velikosti | 1,75 |
| 5 | 55–88 | žádná | skutečný jas | do 6. velikosti | 2,0 |

- **Hvězdy obrazce jsou vidět vždy** (volba 4). Návrh nejmenší velikosti: poloměr 2,5 px a krytí 0,55. Hvězda okolo nesmí být výraznější než nejslabší hvězda obrazce stejné velikosti.
- **Start** je vyznačený v každém stupni i u každého kousku. Rozdělané souhvězdí si nechá stupeň, ve kterém začalo.
- **Dnešní pravidlo „první kousek nikdy bez vodítka“** (hra.js 3056) platí jen ve stupních 1 a 2, jinak by stupeň 3 u malých souhvězdí nebyl nikdy vidět.
- **Pomoc:** 6 s bez postupu nebo 2 špatné hvězdy po sobě rozsvítí další hvězdu a čáru k ní. Špatná hvězda = prst se zastaví nebo zvedne u hvězdy, ke které od poslední spojené nevede čára. Pomoc nic nestojí a do přesnosti se nepočítá.
- **Ústupek:** po 2 nových souhvězdích za sebou pod 1★ se další nová kreslí o stupeň níž, nejvýš o 4. Po 2 nových za sebou na 3★ se stupeň vrací. Cena zůstává podle pořadí. Hráči se nic nehlásí.
- **Opakování v čase:** stupeň prvního dokreslení plus počet úspěšných opakování v čase (`stav.opak[id].k`), nejvýš 5. Opakování mimo čas je ve stupni prvního dokreslení. K záznamu je potřeba přidat stupeň prvního dokreslení; u starých uložení 1.
- **Přepínač „Vždy s čarami“** v přístupnosti: vodítko jako ve stupni 1, odměna stejná.
- **Věta při prvním výskytu** (jednou): 2 „Od teď svítí jen nejbližší čára.“ · 3 „Čáry teď vznikají až tvým tahem. Když se zasekneš, chvilku počkej.“ · 4 „Hvězdy teď svítí jako na skutečném nebi.“ · 5 „Víc hvězd, větší nebe. Oblohu posuneš dvěma prsty.“
- **Překážky** (letadlo, mraky, mlha) v zadání stupňů nejsou. Návrh: nechat, jen je navázat na nový stupeň, a v prvních pěti souhvězdích žádné. Mrak nejvýš 5 s jako dnes, ať volba 4 platí.

**Testy:** stupeň na hranicích 4/5, 14/15, 29/30, 54/55; ústupek a návrat; opakování ve stupni 5 už neroste; rozdělané souhvězdí přes hranici nezmění stupeň; staré uložení se načte.

## 2. Světlo po změnách
Zapnout příplatek `opakovani.zaStupen` na **0,10**. `ceny.js` ho dnes počítá ze stupně podle skupiny (`sv[id].stupen`), potřebuje stupeň, ve kterém se opakování opravdu kreslilo. Ceny souhvězdí neměnit.

| Celá obloha, dní | dnes ve hře | v5 | v5 bez příplatku | v5, stupně 2× těžší, než čekáme |
|---|---|---|---|---|
| 1★, 5 / 20 min | 36 / 15 | **34 / 15** | 39 / 17 | 35 / 16 |
| 2★, 5 / 20 min | 23 / 8 | **23 / 8** | 25 / 10 | 26 / 10 |
| 3★, 5 / 20 min | 19 / 7 | **19 / 6** | 21 / 7 | 21 / 7 |

Model, ne skuteční hráči (`v5.py`, `vysledky-v5.txt` ve Výzkumu). Mlhovina po třech souhvězdích a Noční fotka jsou započítané v horním odhadu. Hvězdičky na konci klesnou zhruba o 0,3, protože se kreslí těžší verze.
- **Mlhovina:** `odDne` nahradit podmínkou 3 dokončená souhvězdí celkem. Pauza 36 hodin a úplněk zůstávají.
- **Vrácení světla:** součet skutečně zaplacených cen podle úrovně: 60, 108, 194, 350, 630, 1 134, celkem nejvýš 2 476. Vrátit jednou, úroveň nastavit na 0 a zapsat, že se vrátilo, ať to přenos ani obnova zálohy nezopakuje. Věta: „Vylepšení dalekohledu končí. Vrátili jsme ti {n} světla.“
- **Dalekohled při kreslení:** když jsou hvězdy obrazce vidět vždy, nemá co odkrývat. Volba 5 ho ale jako ikonu nechává. Ptám se na to Minie, do odpovědi ikonu nestavět jinak než v návrhu Designu.

## 3. První návštěva
Referenční výsledky pro 13 míst a 12 měsíců jsou v `prvni-navsteva.json`, výpočet v `navsteva_v5.py`. Výsledek ve hře má sedět s tabulkou; počítá se s celou oblohou nad rovinou, bez kopců a domů.
1. **Hodiny:** 20, 21 a 22 místního času se Sluncem aspoň 9° pod obzorem. Když žádná není, první tmavá celá hodina do 3:00 a hra ji napíše.
2. **Cesta k pólu:** od 15° severně Velký vůz (Merak a Dubhe aspoň 20° vysoko), jinak Kasiopeja (aspoň 15°). Od 15° jižně Jižní kříž (20°), jinak Canopus a Achernar (15°). Jinak žádná.
3. **Pořadí s cestou:** dvě lehká souhvězdí, orientace, souhvězdí u pólu (Malá medvědice nebo Malý vodní had, když je 15° vysoko), jedno lehké. Vede-li cesta přes Kasiopeju nebo Kříž, kreslí se to souhvězdí první. **Bez cesty:** pět lehkých.
4. **Lehké souhvězdí:** 4 až 9 hvězd, celé aspoň 25° vysoko; napřed ta s průměrnou jasností do 4,2.

**Kde cesta není:** pás do 15° od rovníku, Mexiko v srpnu, São Paulo v září a říjnu, Sydney v září.
**Prosinec:** Praha Kasiopeja, Cefeus, Polárka, Malá medvědice, Beran · Sydney Síť, Fénix, jižní pól, Malý vodní had, Tukan · Ushuaia Jižní kříž, Jižní trojúhelník, jižní pól, Malý vodní had, Rajka.

| Krok orientace | Text před tahem | Po správném tahu |
|---|---|---|
| Velký vůz | „Prodluž tyhle dvě hvězdy pětkrát.“ | „To je Polárka. Pod ní je sever.“ |
| Kasiopeja | „Od krajní hvězdy kolmo, asi dvě šířky Kasiopeji.“ | „To je Polárka. Pod ní je sever.“ |
| Jižní kříž | „Prodluž delší osu od Acruxu, čtyři a půl délky.“ | „Přibližně tady je jižní pól. Pod ním je jih.“ |

- Na všechny tři přidat: „Najdeš ho i venku, bez kompasu.“ Polárku před tahem nepopisovat, jinak hráč míří na popisek a pravidlo přeskočí (24. 12., 4 ze 4).
- Tolerance: tah do 8° od cíle se uzná, dál „zkus to znovu“ bez ztráty. Bez hvězdiček, ty jsou jen za celé souhvězdí. U jižního pólu prázdný kroužek a slovo „přibližně“.
- **Canopus a Achernar: stavět, na dva tahy.** Vzor `mirasky-nebe-2/index.html?misto=canopus` ve Výzkumu. Tři umělí hráči ho dokončili bez pomoci, nejvýš s jedním špatným tahem (24. 12.; všechny hrál jeden model).
  1. „Spoj Canopus s Achernarem.“ 2. „Od Achernaru táhni stejně daleko k naznačenému rohu.“ Zvednutí prstu mezi tahy není chyba. Uznává se vzdálenost od rohu, ne od pólu: roh leží od skutečného pólu 6,7°.
  3. Po tahu: „Přibližně tady je jižní pól. Jasná hvězda tam není. **Venku ho hledej na opačné straně, než je Orion a Sirius.**“ Poslední věta je nová a nevyzkoušená: bez ní hráči nevěděli, na kterou stranu trojúhelník patří.
  4. Klepnutí místo tahu musí odpovědět: „Táhni prstem od jedné hvězdy k druhé.“
  5. Rozdělaný krok uložit, po návratu zůstane první strana hotová. Při písmu 200 % má být na konci vidět i obzor.
  - Než je postavená, platí pět lehkých souhvězdí z pole `poradi_bez_canopu`. Potom pole `poradi`.

## 4. Kukátko
1. **Kde:** dobrovolné tlačítko „Podívat se kolem“ na výsledku dokresleného souhvězdí a na jeho kartě. Zpět jde kdykoli.
2. **Ovládání:** kroužek stojí uprostřed, prst posouvá oblohu pod ním. Poloměr 92 px na šířce 390 (návrh). Uvnitř plný jas, venku tlumeně.
3. **Nalezeno:** hvězda na čáře souseda je v kroužku 0,4 s. Rozsvítí se jeho tvar, jméno a nejjasnější hvězda. Klepnutí na jasnou hvězdu souseda ho najde také: v testu nejvíc mátlo, že Sirius nic neudělal.
4. **Sousedé:** šest pro každé souhvězdí v `sousede.json`. Počítadlo „Sousedé: 2 ze 6“.
5. **Pomoc:** po 5 s bez nálezu šipka na okraji kroužku. Musí říkat, **kam táhnout prstem**, ne kde soused leží; v prototypu to bylo opačně.
6. **Přístupnost:** pro čtečku a ovládání bez tahu tlačítka „Další soused“, která oblohu posunou sama. Při omezeném pohybu bez dojezdu.
7. **Odměna:** žádné světlo. Nalezený soused zůstane ztlumeně na mapě a má přednost v nabídce tří, když už je mezi dalšími dvanácti. Nejvýš jeden takový v trojici, ať nevytlačí nejmenší ani ten, na který hráč šetří.
8. **Už dokreslený soused** se v Kukátku ukáže plně a počítá se jako nalezený.

**Ověřeno 24. 12. na umělých hráčích** (`mirasky-nebe-2/index.html?okoli=kukatko`): našli 6, 6 a 4 ze 6 sousedů, šipka nikoho nespletla. Opravit proti prototypu:
- **Nalezené sousedy hned ukládat.** Po novém načtení spadlo počítadlo ze 4 na 0 a hráč skončil.
- Dva sousedé v jednom tahu: ukázat obě jména, druhá věta nesmí přepsat první.
- Šipka nesmí ukazovat na už nalezeného souseda ani zakrývat jeho jméno.
- Jméno nesmí ležet na cizím obrazci, hlavně při písmu 200 %.
**Neověřeno:** skutečný telefon a prst, čtečka, skuteční lidé.
