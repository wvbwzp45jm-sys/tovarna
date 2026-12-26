# Mirasky: živé zadání

Píše jen hlavní Minie z toho, co řekne Vojta. Továrna a Výzkum podle něj pracují; když v něm něco nesedí nebo chybí, napíšou Minii a sami ho nemění.
Naposledy: 25. 12. 2026 (verze 7).

Značky: **PLATÍ** = Vojta rozhodl, stavět · **ČEKÁ** = rozhodne Vojta, nestavět · **VÝZKUM** = nejdřív návrh s obrázky, nestavět.
Podrobná čísla a starší rozhodnutí zůstávají v ROZHODNUTI.md, EKONOMIKA-SVETLA.md a SMER.md. Když se liší od tohohle souboru, platí tenhle a rozpor nahlas Minii.

## Dalekohled do 1.0 a vývoj bez uzávěrky, Vojta 25. 12. (přednost před vším níže)
> „Dáme to do vydání ten dalekohled. Než to vydáme tak neustále vyvíjime nové funkce, dokud neřeknu stop. Lbil by se mi mix ovládání, kdy musíš točit více koleček a různě ostřit (ať se vyzkoumá jak to dalekohledy dělají). Ať to není easy“

- **PLATÍ:** funkce „Zaostři“ (po dokreslení souhvězdí zaostřit skutečnou fotku objektu, má ji 35 z 88) jde do verze 1.0.
- **VÝZKUM, pak stavět:** ovládání je mix víc koleček a různého ostření podle skutečných dalekohledů. Nemá být snadné. Ruší jednoduché varianty A, B a C z prototypu i samočinné doostření po 12 s, to hru dělalo snadnou. Hratelný prototyp uvidí Vojta před stavbou.
- **Meze (Minie):** obtížnost roste od lehčího prvního objektu; dokreslené souhvězdí ani světlo na dalekohledu nezávisí a jde ho nechat na jindy, takže nikoho nezablokuje. Ovládat musí jít i jedním prstem a s čtečkou.
- **PLATÍ:** funkce se vyvíjejí průběžně, dokud Vojta neřekne stop. Uzávěrka 31. 12. tím neplatí. Hlavní větev zůstává pořád vydatelná, každá funkce má vypínač. Nové nápady jdou k Vojtovi napřed s obrázkem.
- **PLATÍ:** přenos postupu na jiný telefon je za přepínačem a vypnutý (Vojta 25. 12.: „To tam teď být nemusí.“). Platí i pro Mapemo.
- „Stop“ řekne jen Vojta. Pak následuje zkouška 12 hráčů, konečné snímky a odeslání.

## Deset voleb, Vojta 24. 12. „Ano“ (přednost před vším níže kromě oddílu z 25. 12.)
Všechno **PLATÍ**:
1. **První návštěva:** každý hledá svůj pól podle svého nebe, na severu Polárku, na jihu jižní pól. U rovníku pět souhvězdí po sobě.
2. **Okolí po dokreslení:** Kukátko. Dobrovolné, jiná mechanika než kreslení.
3. **Obtížnost:** pět stupňů podle EKONOMIKA-SVETLA.md, oddíl 7.
4. **Spojované hvězdy** jsou vidět vždy, slabší jen méně jasně.
5. **Spodní ovládání:** při kreslení dole nic. **Dalekohled z téhle verze pryč** (Vojta 24. 12.: „Dalekohled, vymyslíme pro něho nějakou novou feature… zatím si ho někde nech, ale v tuhletu chvíli ho z té verze máš [smaž]“). Kód a ikonu uschovat, novou funkci navrhne Výzkum. „Kde jsou?“ mizí, „celé souhvězdí“ se ukáže jen po posunutí nebe.
6. **Vylepšení dalekohledu** se ruší a zaplacené světlo se hráči vrátí.
7. **Vize i s astrologií** (VIZE.md) je směr hry.
8. **Otázka „Co tě na obloze láká?“** až po prvním souhvězdí, jde přeskočit.
9. **Horoskop:** hotové, předem napsané věty, jednou týdně, zdarma, bez serveru a AI. Datum zůstává v telefonu.
10. **Mlhovina** se ukáže podle postupu, po třech dokreslených souhvězdích, ne od 3. dne.

## Kam hra míří
Člověk se naučí poznat souhvězdí na skutečném nebi, uvidí, jak se liší po světě a jak se měnila v historii. Astrologie je nenásilná vrstva navíc pro toho, koho zajímá. (Vojta 22. 12.; celou vizi připraví Výzkum ke schválení.)

## Kreslení
- **Pojistka proti nevhodným kresbám (Vojta 26. 12.):** Moje souhvězdí ani Domaluj postavu neuloží a nesdílí penisy, hákové kříže a podobně, platí i pro názvy. Napřed výzkum, povinné do 1.0. Plán: mirasky-pojistka-vyzkum, mirasky-pojistka-kresby.
- **PLATÍ:** hráč nakreslí každé souhvězdí celé, klidně po kouscích. Každý kousek má vyznačený start, ze kterého jde nakreslit rozumně, nejlépe jedním tahem. Dráha se může objevovat až při kreslení.
- **PLATÍ:** prvních asi pět souhvězdí je extrémně jednoduchých a je vidět všechno. Pak obtížnost postupně roste a hráč víc odhaduje. Která to budou, určuje volba 1 a stupně obtížnosti.
- **PLATÍ:** kousek je hotový, až když jsou spojené všechny jeho čáry a žádná hvězda nezůstane sama.
- **PLATÍ:** drobný kousek hra sama přiblíží plynulou animací.
- **PLATÍ (24. 12.):** mezi kousky jednoho souhvězdí hra neoddaluje na mapu a zůstane u toho souhvězdí. Vojta: „Neměl bys oddalovat do mapy, ale měl bys zůstat na tom konkrétním souhvězdí.“ Na mapu se jde až po celém souhvězdí, nebo když hráč sám odejde.
  - Důsledek, rozhodla Minie 24. 12., Vojta ví a může změnit: „Jasná noc“ zdvojnásobí na konci souhvězdí (nebo po „Stačí“) světlo za všechny kousky nakreslené v kuse, dál nejvýš 3× denně.
- **PLATÍ (23. 12.):** kreslí se pouze hvězdy a čáry daného souhvězdí, celé. Kousky ze slabých hvězd mimo obrazec z hlavní hry zmizí, souhvězdí končí poslední čárou. Vojta: „Kreslíš pouze hvězdy daného souhvězdí. Vše okolo už je feature navíc.“ Slabá souhvězdí se kreslí stejně, celá a čarami.
- **PLATÍ (23. 12.):** Snímek noci dá jen světlo a snímek do alba, žádný kousek za hráče.
- **PLATÍ (24. 12., Kukátko), funkce navíc „Okolí“:** po dokreslení může hráč jinou mechanikou než kreslením odkrývat, jaké hvězdy a jaká souhvězdí jsou v sousedství. Dobrovolné.
- **PLATÍ (24. 12.):** pět stupňů obtížnosti (EKONOMIKA-SVETLA.md, oddíl 7).

## Výsledek a odměna
- **Nasbírané světlo (Vojta 26. 12.):** po dotažení souhvězdí animace ukáže, kolik světla hráč získal. Napřed výzkum s variantami, Vojta vybere, pak stavba. Plán: mirasky-svetlo-animace-vyzkum, mirasky-svetlo-animace.
- **PLATÍ:** hvězdičky a procenta jen za celé souhvězdí, až po dokreslení. Karta se odemyká podle celku. Hvězdičky jsou podle přesnosti, prohrát nejde a za vynechaný den není trest.
- **PLATÍ:** další souhvězdí se vždy vybírá ze tří. (Výjimky navržené Továrnou: první návštěva, denní souhvězdí, ukázka placené oblohy, Messier. Vojta o nich ví, neodmítl je, výslovně je nepotvrdil.)
- **PLATÍ, směr:** světlo má být výzva. Hráč má chtít tři hvězdičky a opakovat souhvězdí, protože opakováním se učí. Nahrazuje dřívější „Zmapovat znovu bez světla“, ale až se zavedou nové ceny.
- **PLATÍ (23. 12.):** ceny mírnější (varianta A v EKONOMIKA-SVETLA.md) a čekání 45 minut zrušené i v ostré verzi. Ruší tím volbu z 18. 12. (atlas za 5–7 týdnů).

## Meteory a animace
- **PLATÍ (Vojta 23. 12. večer, zkouška na telefonu, build 20261223.1615), posláno továrnám:**
  - Meteory po každém souhvězdí vypadají divně, mají být náhodné nebo výjimečné. Příčina: v okně roje (±2 dny od maxima) je dostane každá návštěva (`aktivniRoj` → `plan.roj`). Nejvýš jednou za večer, po prvním celém dokresleném souhvězdí (návrh Minie, Vojta nic nenamítl).
  - Každý roj má mít vlastní kartu s vysvětlením, jak funguje. Tlačítko roje nahoře ji má otevřít.
  - Meteory se nesmí zastavit na konci dráhy, mají letět až mimo displej. Příčina: `poloha()` v roj.js drží p na 1 a meteor pak 1,5 s dohasíná na místě.
  - Vojta: „Dává smysl dalekohled až od 4. dne, když jsme změnili mechaniky času a světla?“ Jde o řádek „Montáž dalekohledu, 250 světla, od 4. dne“ (`montaz.odDne`), který odemkne Expozici. SCHVÁLENO, Vojta 23. 12. „Ano“, nový název „Noční fotka hvězd“: zámek na den zrušit, cenu 250 nechat (Výzkum přepočítá dopad na ceny A) a přejmenovat podle toho, co opravdu dělá. Mlhovina: platí volba 10.
  - Vojta: „Zvuk a hudba tam je nebo ne? Nic neslyším.“ Hudba i zvuky mají být v appce zapnuté, tichý režim iPhonu je umlčí (audioSession „ambient“). Vojta: „Tichý režim nemám“, takže CHYBA, opravit a ověřit na iOS. Podezření Minie z kódu, neověřeno: 1) `Z.odemkni()` visí jen na `pointerdown`, což iOS u dotyku nemusí uznat jako gesto (zkusit i `pointerup`/`touchend`/`click`), a odmítnuté `resume()` se tiše zahodí; 2) `odemkni()` řeší jen stav „suspended“, ne iOS stav „interrupted“ po zamčení nebo hovoru. Do Developeru přidat stav zvuku a tlačítko na zkušební tón.
- **PLATÍ:** meteory létají shora z jednoho místa různými směry, ne dole. Nakreslené souhvězdí zůstává ztlumeně vidět. Na konci animace s počtem a získaným světlem.
- **PLATÍ:** animace se nepřeskakují, mají být krátké. Oslava celého souhvězdí se nezkracuje (4,6 s), dílčí kousek 1,2 s. „Rovnou hrát“ u kvízu zůstává.

## První návštěva a přizpůsobení
- **PLATÍ (24. 12., volba 1):** první návštěva podle vlastního nebe. Vojta 23. 12.: uživatel z Argentiny nebo Austrálie Polárku nezná a nikdy ji neviděl. Návrh Minie: každý dostane orientaci podle svého nebe, na severu Polárku podle Velkého vozu, na jihu jižní pól podle Jižního kříže, a kde nic z toho není dobře vidět, pět souhvězdí po sobě. Nejdřív ověří a nakreslí Výzkum. Pořadí prvních souhvězdí držet jako seznam, který jde měnit.
- **VÝZKUM, jeden celek:**
  1. Volba „kdo jsem“: astronom, nadšenec do hvězd, astrolog, nadšenec do horoskopů. Hra se podle ní trochu přizpůsobí.
  2. Datum narození, na začátku nebo po prvním souhvězdí.
  3. Moje znamení jako první nebo brzké souhvězdí, podle tradice hráče (evropská, čínská…).
  4. Profil: znamení jako obrázek, kde na obloze je, jak je daleko.
- **Rozpor k vyřešení:** první souhvězdí má být extrémně lehké, ale jedním tahem a z mála hvězd jde jen Beran a Panna a řada znamení v danou dobu není vidět.
- **Návrhy Minie, ne Vojty:** začít lehkou Kasiopejí a znamení nabídnout po ní; na datum se ptát jen toho, koho zajímají horoskopy; tradici předvybrat a nechat změnit; vše jde přeskočit; den a měsíc možná stačí bez roku.

## Astrologie, horoskop a obloha narození
- **VÝZKUM:** v kartách souhvězdí s astrologickým významem základ podle různých výkladů, psaný jako „podle tradice“.
- **VÝZKUM:** horoskop podle data narození, tvořený automaticky. Nejvýš tři cesty s cenou, kvalitou a soukromím.
- **VÝZKUM:** obloha dne narození, spojit s placeným balíčkem Moje noc, datum zadat jen jednou.
- **Hranice (Minie):** datum zůstává v telefonu, žádné zdravotní, finanční ani osudové předpovědi. Nic placeného bez Vojty.

## Ovládání a nabídka
- **PLATÍ (23. 12.):** v Nastavení → Developer (jen mimo ostrou verzi) možnost začít jako nový uživatel: smaže postup, nastavení i všechno ostatní a appka začne od první obrazovky. Návrh Minie: předtím uložit zálohu a nabídnout „Vrátit můj postup“.
- **VYŘEŠENO 25. 12.:** dalekohled = Zaostři, viz oddíl nahoře. Než bude hotový, ve hře není (volba 5). Ruší „dalekohled se zapíná ikonou“ z 23. 12.
- **PLATÍ (24. 12., volba 5), návrh hotový:** spodní tlačítka „Dalekohled“ a „Kde jsou?“ jsou podle Vojty „hrozně slabé“, navrhnout lepší. Nejvýš 3 varianty na opravdové obrazovce.
- **PLATÍ:** zvuk a vibrace jen v Nastavení. Na telefonu na šířku zůstává hlavní tlačítko přilepené dole (výjimka jen pro Mirasky).
- **PLATÍ:** čínská obloha je zdarma. Celé nebe = jen dnešních 5 placených obloh. Nákupy jsou zatím atrapa. Příběhy placených obloh se překládají do 18 jazyků (24. 12. ve 2:00).

## Pořadí
Hotovo 22. 12.: výběr ze tří, karta podle celku, meteory, vyznačený start na dnešních kouscích.
1. Zrušit kousky slabých hvězd a kousek ze Snímku noci, rozdělení na kousky jedním tahem.
2. Ceny, opakování a zrušení čekání, vyměnitelný seznam prvních souhvězdí.
3. Schváleno 24. 12., stavět v tomhle pořadí: spojované hvězdy vždy vidět a spodní ovládání, zrušení vylepšení a vrácení světla, Mlhovina podle postupu, pět stupňů obtížnosti, první návštěva, Okolí (Kukátko).
4. Potom otázka po prvním souhvězdí, znamení v profilu a týdenní horoskop. Texty připraví Výzkum, vždy „podle tradice“, bez zdravotních, finančních a osudových předpovědí.

## Změny
- 26. 12.: přidána pojistka proti nevhodným kresbám.
- 26. 12.: přidáno nasbírané světlo po souhvězdí.
- 22. 12. 2026: verze 1, z večerních nápadů a rozhodnutí.
- 22. 12. 2026: verze 2, doplněná dřívější platná pravidla a opravené pořadí podle kontroly Továrny.
- 22. 12. 2026: třetí možnost cen a jižní polokoule (Výzkum).
- 23. 12. 2026: verze 3, ranní volby Vojty (ceny A, bez čekání, jen hvězdy souhvězdí, Snímek noci, ikona dalekohledu).
- 23. 12. 2026 odpoledne: Developer, začít jako nový uživatel (Vojta).
- 23. 12. 2026 večer: verze 4, zkouška na telefonu: meteory jednou za večer a až mimo displej, karty rojů, Noční fotka hvězd bez zámku na den, chyba zvuku na iPhonu.
- 24. 12. 2026: verze 5, Vojtovo „Ano“ ke všem deseti doporučením (volby 1–9 a Mlhovina).
- 24. 12. 2026: dalekohled z verze pryč a uschovaný, novou funkci hledá Výzkum (Vojta).
- 25. 12. 2026: verze 7, dalekohled Zaostři do 1.0 s mixem koleček, vývoj funkcí bez uzávěrky do Vojtova stop.
