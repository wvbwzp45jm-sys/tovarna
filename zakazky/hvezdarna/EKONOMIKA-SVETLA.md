# Mirasky: světlo, opakování a obtížnost jako jeden celek

Výzkum, 22. 12. 2026 večer, zadání Vojty přes Minii. **Stav 23. 12. odpoledne: Vojta schválil ceny A, konec čekání, konec kousků ze slabých hvězd a Snímek jen za světlo. Vzorec i ceny lze stavět (oddíl 11). Stupně obtížnosti (7) a první pětice (6) schválené nejsou.**
Model, výsledky, maketa a persony: `~/kod/vyzkum/prilezitosti/idle-s-novym-pravidlem/ekonomika/` (`model2.py`, `vysledky2.txt`, `hraj.py`, `PERSONY.md`). Obrázek stupňů: `stupne-labut.png` tamtéž.
Čísla jsou ze simulace. Jak rychle a přesně lidé kreslí a jak se zlepšují, jsou **předpoklady**, nikdo to nezměřil.

## 1. Dnešek (jadro.js, parametry.json, hra.js, kviz.js; mirasky 2cf0e08)
| Zdroj | Světlo |
|---|---|
| tah | 3–20 za hvězdu podle přesnosti; hvězdičky samy nic nedávají |
| Zmapovat znovu, denní souhvězdí | 0 |
| meteor / Santa | 10 (nejvýš 80 za roj) / 25 jednou za rok |
| Mlhovina / Snímek noci | 10 za hvězdu, s jádrem ×2 / 15 za hodinu × kvalita, nejvýš 120 |
| kvíz | 5 za odpověď, +5 za tři správně, nejvýš 20 |
| Jasná noc (reklama) | zdvojí výsledek návštěvy |

Ceny: skupiny 50, 100, 175, 275, 400, 550, 750 (podmínka: 5 dokončených v předchozí skupině, u druhé 3), montáž 250, dalekohled 60 × 1,8^stupeň (6×). Čekání 45 min na kousek, nejvýš 3 v zásobě; mimo ostrou verzi vypnuté.
**Potíž:** zboží stojí asi 5 000, za základní tahy hráč dostane 32 000 (1★) až 58 000 (3★). Světlo nikdy nechybí, hvězdičky nerozhodují a opakovat nemá proč. Brzdí jen čekání.

## 2. Tři návrhy
| | Co se platí | Výsledek simulace | Verdikt |
|---|---|---|---|
| **A · Dražší skupiny** | skupina 400–2 200 | opakování 0–1 na nové souhvězdí; hráč nesouvisí s „na další souhvězdí si vydělej“ | málo výzvy |
| **B · Každé souhvězdí má cenu** | jednotlivé souhvězdí | tři hvězdičky zaplatí další, slabší doplatí opakováním, nikdo neuvízne | **doporučuji** |
| **C · B + průměr 2★ jako brána** | světlo i hvězdičky | hráč, který zůstává na 1★, oblohu nedokončí ani za 400 dní | ne |
A a C se počítaly ještě s kousky slabých hvězd, porovnávat jen zhruba.

## 3. Vzorec B (přesně)
`n` = počet hvězd na čarách, nejvýš 20. **`R = 20 + 10 × n`** je odměna za celé souhvězdí se 3★. Zaokrouhlit na celé.

**Odměna za nové souhvězdí** (až po celém, hvězdičky 0,4 / 0,7 / 0,9 jako dnes):
| 0★ | 1★ | 2★ | 3★ |
|---|---|---|---|
| 0,30 R | 0,50 R | 0,75 R | 1,00 R |

- Základ 0,30 R se rozdělí mezi kousky podle čar a přičítá průběžně, zbytek přijde s hvězdičkami na konci. **Počet kousků tedy zisk nemění.**
- **Lepší výsledek při opakování** doplatí rozdíl, u každého souhvězdí celkem jen jednou do 1,00 R. Horší výsledek nic nebere.

**Cena nového souhvězdí** = násobek × R toho souhvězdí, zaokrouhlit na 5:
| Pořadí | 1.–2. | 3.–5. | 6.–15. | 16.–30. | 31.–55. | 56.–88. |
|---|---|---|---|---|---|---|
| Násobek | zdarma | 0,5 | 1,0 | 1,3 | 1,6 | 2,0 |

Pořadí = kolik jich hráč už dokončil. Cena se mění jen na hranici stupně a hra to tam řekne. Skupiny se už nekupují, určují jen pořadí.
Příklad s 8 hvězdami: odměna 30 / 50 / 75 / 100, cena 50 → 100 → 130 → 160 → 200.

**Opakování za světlo** (každé souhvězdí nejvýš 1× za den):
- **Je čas zopakovat:** 0,15 / 0,25 / 0,40 / 0,50 R za 0 / 1 / 2 / 3★, plus 10 % za každý stupeň obtížnosti nad prvním.
- Rozestupy: další den, pak po 3, 7, 16 a 35 dnech. Posune se jen při aspoň 1★, jinak se vrátí další den.
- **Mimo rozvrh:** 0,10 R. Další kreslení týž den jde kdykoli, ale bez světla.
- Denní souhvězdí se počítá jako opakování.

**Výběr ze tří:** jedno je vždy nejmenší z nabídky. Nabídka = dalších 12 v pořadí, u prvních pěti jen ta pětice.
**Pojistka:** kdo nemá ani na nejlevnější a všechno už dnes zopakoval, dostane nejlevnější zdarma, nejvýš 1× denně.
**Beze změny:** meteory, Mlhovina, Snímek noci, kvíz, Santa, montáž, ceny za peníze, reklamy.

## 4. Simulace (doporučený násobek)
| Hráč | Celá obloha | Hotovo po 1 / 7 / 30 dnech | Opakování na 1 nové |
|---|---|---|---|
| 1★, 5 / 20 min denně | 43 / 16 dní | 6 / 23 / 77 · 8 / 51 / 88 | 3,9 / 5,6 |
| 2★, 5 / 20 min | 24 / 8 dní | 9 / 40 / 88 · 18 / 84 / 88 | 1,5 / 2,4 |
| 3★, 5 / 20 min | 20 / 6 dní | 11 / 46 / 88 · 23 / 88 / 88 | 0,9 / 1,6 |
| pod 1★ a nezlepší se, 5 / 20 min | 68 / 22 dní | 6 / 18 / 54 · 7 / 38 / 88 | 5,7 / 7,4 |

- Nikdo neuvízl, nejdelší pauza bez nového souhvězdí jsou 2 dny.
- Jedno lehké souhvězdí (4 hvězdy, vždy 3★, každý den) dá za 30 dní asi 340 světla, tedy na 2 až 3 další. Donekonečna z něj žít nejde.
- **Obsah je krátký:** 147 kousků je asi hodina čistého kreslení. Když zmizí čekání a slabé hvězdy, drží tempo jen cena a opakování.
- **Přísnější ceny** (0,5 / 1,2 / 1,6 / 2,0 / 2,6): 2★ hráč 32 / 13 dní, 1★ 65 / 23 dní, 2★ opakuje 2,5× / 4,3× na nové.
- **Tempo z 18. 12. (atlas za 5–7 týdnů, ROZHODNUTI.md)** doporučené ani přísnější ceny nedrží. Drží ho násobky 0,5 / 1,4 / 2,0 / 2,6 / 3,4: 2★ hráč 48 / 19 dní, 3★ 35 / 15, 1★ 97 / 33, opakování 2★ hráče 4,4 / 6,8 na nové (`vysledky-tempo.txt`).
- **S reklamou a bonusy** (+300 světla denně) 2★ hráč při 5 min skoro neopakuje: 0,5× na nové místo 1,5×. Reklamy neměním, jen upozorňuji.
- **S čekáním 45 min** by se platilo dvakrát, časem i světlem. Vzorec B počítá s hrou bez čekání (varianta V3 C). Když Vojta čekání nechá, musí se přepočítat.

## 5. Jeden hráč před a po (2★, 5 minut denně)
| | Dnes (ostrá verze) | Dnes bez čekání (náhled) | Návrh B |
|---|---|---|---|
| 1. den | 2 kousky, pak čekání | 7 souhvězdí | 10 souhvězdí, jednou opakoval |
| 7. den | 12 souhvězdí, 254 světla | 30 souhvězdí, 5 623 světla | 40 souhvězdí, 176 světla, 32 opakování |
| Celá obloha | 174 dní | 38 dní | 24 dní |
| Světlo na konci | asi 44 000 bez využití | asi 44 000 bez využití | asi 200 |

„Dnes“ má 521 kousků včetně slabých hvězd, návrh 147. Proto je kratší i proti náhledu.

## 6. Prvních pět souhvězdí
Pravidlo: ve 20–22 h místního času celé aspoň 25° nad obzorem, 4–8 hvězd, jasné, hvězdy daleko od sebe, nejlépe jeden tah. Vybrat jednou při prvním spuštění podle místa a data, seřadit od nejlehčího.
**Česko teď (prosinec):** Kasiopeja, Cefeus, Beran, Malá medvědice (všechny jedním tahem), pátý Perseus (dva tahy, ukáže, že souhvězdí může mít víc kroků). U Berana jsou dvě hvězdy blízko, spoléhá na přiblížení.
Kandidáti jinde (skript `prvnich5.py`): v červnu v Praze Lyra, Panna, Cefeus, Malá medvědice, Severní koruna. V Sydney v prosinci Malý vodní had, Sochař, Síť, Fénix, Tukan. Orion má 21 hvězd, patří až za pětici jako první velký zážitek.
**Návaznost na volbu k první návštěvě:** 4 kousky = první čtyři celá souhvězdí. Se 2 kousky jsou to dvě. Doporučuji 4.

## 7. Stupně obtížnosti
| Stupeň | Souhvězdí | Vidět je | Ubylo |
|---|---|---|---|
| 1 | 1.–5. | start, všechny hvězdy, všechny čáry | nic |
| 2 | 6.–15. | start, všechny hvězdy, jen nejbližší čára | ostatní čáry |
| 3 | 16.–30. | start a hvězdy; čára se objeví tahem | všechny čáry |
| 4 | 31.–55. | start; hvězdy obrazce mají skutečný jas mezi ostatními | zvýraznění hvězd |
| 5 | 56.–88. | start, širší výřez, i slabší hvězdy | snadná orientace |

- **Start je vyznačený vždy**, u každého kousku a v každém stupni. Leží tam, odkud jde kousek jedním tahem. Schovaný start nedoporučuji; kdyby ho Vojta chtěl, tak jen dobrovolně při opakování známého souhvězdí.
- **Pomoc** v každém stupni: po 6 s váhání nebo 2 chybných hvězdách se rozsvítí další hvězda a čára k ní. Nic nestojí.
- **Když to nejde:** po 2 nových souhvězdích pod 1★ hra ubere jeden stupeň. Po 2 souhvězdích na 3★ se vrátí. Cena se tím nemění a hra to neoznamuje jako neúspěch.
- **Opakování je učení:** souhvězdí se při splatném opakování vrací o stupeň těžší než minule, nejvýš ve stupni 5. Poprvé s čarami, podruhé bez nich, potřetí mezi skutečnými hvězdami. Proto platí víc.
- Přepínač „Vždy s čarami“ v přístupnosti, odměna stejná.

## 8. Odpovědi Továrně
1. **Slabé hvězdy (381 kousků):** jako kousky zrušit. Souhvězdí končí poslední čárou. Slabé hvězdy zůstanou na obloze a od stupně 4 dělají obtížnost.
2. **Snímek noci:** nepřidává kousek. Dá světlo jako dnes a snímek už zmapovaného souhvězdí do alba.
3. **Kousek:** jeden tah, nejvýš 12 čar (147 kousků), prvních 15 souhvězdí nejvýš 8 čar.
4. **Výsledek po souhvězdí** ukáže: hvězdičky, světlo, kolik chybělo do další hvězdičky, a na co teď hráč má. U opakování jedno číslo „až“, ne dvě, a kdy bude zase čas.

**Rozehraná hra:** světlo, hvězdičky, rekordy, karty i vybavení zůstanou. Souhvězdí se všemi čarami platí za dokončené i bez slabých hvězd. Všechna souhvězdí z už otevřených skupin a rozdělaná jsou navždy bez ceny. Rozvrh opakování začne u hotových další den. Kdyby zmizelo čekání, za koupený dalekohled se vrátí zaplacené světlo.
**Testy:** součet za kousky = odměna souhvězdí; opakování dvakrát týž den dá světlo jednou; doplatek za hvězdičky jen jednou; pojistka 1× denně i po změně hodin; převod uložení nic nevezme; parita jadro.py a jadro.js.
**Odhad stavby:** 60–90 AI minut bez překladů (úsudek). Přeložit přes 20 jazyků. Vzhled výběru s cenami a výsledku přes Design systém.

## 9. Rozhodnuto (Vojta 23. 12. ráno)
Ceny mírnější, tedy násobky z oddílu 3. Čekání 45 minut zrušit i v ostré verzi. Slabé hvězdy zrušit jako kousky. Ruší se tím tempo 5–7 týdnů z 18. 12.

## 10. Persony a co není ověřené
Tereza, Jaroslav a Kenji hráli textovou maketu **předchozí, dražší verze** (jeden agent, bez skutečného kreslení). Vytkli: nové souhvězdí prodělá i se 3★, slabšího to trestá, Kenji naopak neměl nedostatek nikdy, není vidět, kolik chybí do další hvězdičky. Podle toho jsem zlevnila začátek (3★ teď zaplatí stejně velké souhvězdí až do 15.), zvedla odměnu za 1★ a 2★ a první volby omezila na malá souhvězdí. Od 16. souhvězdí 3★ na stejně velké nestačí, to je záměr kvůli opakování.
Kenjiho „další kousek za 45 minut“ mizí, ale sám řekl, že kvůli světlu by se nevrátil. Důvod k návratu mají dát stupně a splatná opakování, to je hypotéza.
**Konečná čísla persony ještě nehrály.** Je to v plánu dnešního nočního testu.

## 11. Kontrola před stavbou (23. 12. odpoledne)
**Ceny A drží při každém rozumném dělení.** Odměna je za souhvězdí, počet kousků mění jen čas kreslení (`kontrola_a.py`, `vysledky-kontrola-a.txt`):
| Dělení | Kousků | 1★, 5 / 20 min | 2★, 5 / 20 min | 3★, 5 / 20 min |
|---|---|---|---|---|
| nejvýš 12 čar | 147 | 43 / 16 dní | 24 / 8 | 20 / 6 |
| **nejvýš 8 čar všude (volba Továrny)** | 162 | 45 / 17 | 26 / 9 | 22 / 7 |
| nejvýš 5 čar všude (krajní případ) | 197 | 51 / 19 | 32 / 10 | 26 / 7 |

Strop 8 čar všude platí, nahrazuje „12, u prvních 15 nejvýš 8“ z oddílu 8. Skutečnou tabulku stačí porovnat: v rozmezí 140–200 kousků se ceny nemění.

**Zaokrouhlení:** základ 0,30 R za kousek `j` z `k` = `round(Z × j / k) − round(Z × (j−1) / k)`, kde `Z = round(0,30 × R)`. Součet pak vždy sedí a každý kousek dá aspoň 1 světlo. (Oddíl 3 mluví o dělení podle čar; tohle je jednodušší a stačí.) Na konci se připíše `round(podíl × R) − Z`.

**Když chybí stupně obtížnosti:** nejsou schválené, takže příplatek 10 % za stupeň nechat v parametrech a násobit nulou, dokud nepřijdou. Ceny podle pořadí na nich nezávisí. Bez stupňů a bez příplatku vychází 1★ 49 / 17 dní, 2★ 27 / 9, 3★ 23 / 7, tedy skoro stejně.

**Z nočního testu person, doplnit do stavby:**
1. Vybrané souhvězdí, na které hráč šetří, zůstane v nabídce tří, dokud ho nekoupí nebo nevymění. Nejmenší zůstává také.
2. U opakování ukázat částku za výsledek, jaký hráč u souhvězdí má, ne nejvyšší možnou.
3. Seznam „Je čas zopakovat“: nejvýš tři položky.
4. Procenta zobrazovat zaokrouhlená dolů, ať 89,6 % nevypadá jako 90 % bez třetí hvězdičky.
5. Na hranici 6., 16., 31. a 56. souhvězdí jednou větou říct, že další stojí víc.
6. Nepsat „celkem −135“. Ukázat, co hráč získal a na co teď má.
**Přiznaná slabina:** od 16. souhvězdí stojí nové víc, než dají i tři hvězdičky. Je to záměr kvůli opakování, umělým hráčům to ale vadilo.

## 12. Noční fotka hvězd bez zámku na den a Mlhovina (23. 12. večer)
Skript a výsledky: `~/kod/vyzkum/prilezitosti/idle-s-novym-pravidlem/ekonomika/nocni_fotka.py`, `vysledky-nocni-fotka.txt`.

**Zrušení zámku ceny A nerozhodí.** Na 250 světla si hráč při 5 minutách denně stejně našetří až 9. až 22. den, při 20 minutách 3. až 9. den. S cenou 250 je zámek na 4. den skoro bez účinku.

| Celá obloha, dní | bez fotky a Mlhoviny | dnes (fotka od 4., Mlhovina od 3. dne) | obojí bez zámku |
|---|---|---|---|
| 1★, 5 min | 45 | 34 | 33 |
| 1★, 20 min | 17 | 15 | 15 |
| 2★, 5 min | 26 | 23 | 22 |
| 2★, 20 min | 9 | 8 | 8 |
| 3★, 5 min | 21 | 19 | 19 |
| 3★, 20 min | 7 | 7 | 6 |

Horní odhad: hráč kupuje fotku hned, v Mlhovině najde vše a čas na ni se nepočítá. Fotka 90 světla ob noc, Mlhovina 120 ob den.
**Oprava mého dřívějšího modelu:** ceny A jsem počítala bez Mlhoviny. Ta sama zkracuje oblohu slabšímu hráči ze 45 asi na 35 dní. Ceny kvůli tomu měnit nenavrhuji, Vojta chtěl mírnější tempo.

**Chyba, která se zrušením zámku objeví:** `rytmus()` nepustí fotku dvakrát po sobě, dokud mezi nimi nebyla Mlhovina. Kdo Mlhovinu ještě nemá, vyfotí jednou a dál nic. Ověřeno na funkci hry: bez Mlhoviny 1 fotka za 30 dní, s ní 13. Kolem úplňku, kdy je Mlhovina vypnutá, fotka chybí asi 6 dní.
**Návrh:** fotku povolit jednou za noc nezávisle na Mlhovině. I kdyby dala 120 světla každou noc (bez Mlhoviny), slabší hráč dokončí oblohu za 39 dní místo 45, ostatní nejvýš o 2 dny dřív.

**Mlhovina:** zámek na 3. den zrušit a nechat podmínku postupu, která už v kódu je (3 dokončená souhvězdí v první skupině). Důvod zámku bylo rozložit novinky, dokud hráč čekal 45 minut. Zkrácení nejvýš o den. **Rozhodne Vojta,** 3. den je v ROZHODNUTI.md.

## 13. Co dál prodávat za světlo (V4, 24. 12.)
Skript a výsledky: `~/kod/vyzkum/prilezitosti/idle-s-novym-pravidlem/ekonomika/po_obloze.py`, `vysledky-po-obloze.txt`. Čísla jsou z modelu, ne z hráčů.

**Dokud obloha není celá, obchod nic dalšího nepotřebuje.** S cenami A sní souhvězdí skoro všechno: na konci oblohy zbývá 120 až 280 světla ve všech šesti typech hráče. Každá věc navíc by oblohu jen prodloužila. Třeba 2★ hráč s 5 minutami denně by na věc za 1 000 světla ukrojil zhruba dva až tři dny kreslení.

**Po poslední čáře světlo ztratí smysl.** Hráč, který dál jen opakuje, dostává (průměr za den):
| | po měsíci | s Mlhovinou a Noční fotkou |
|---|---|---|
| 1★, 5 / 20 min | 193 / 512 | 298 / 617 |
| 2★, 5 / 20 min | 256 / 574 | 361 / 679 |
| 3★, 5 / 20 min | 290 / 608 | 395 / 713 |

Dojde k tomu nejdřív asi po týdnu (3★, 20 minut), u slabšího hráče po 5 až 6 týdnech.

| Možnost | Co hráč uvidí | Proti | Práce |
|---|---|---|---|
| **A. Teď nic nepřidávat (doporučeno)** | Místo obchodu s jednou věcí vysvětlení: „Máš 173 světla. Platíš jím další souhvězdí.“ Noční fotka se koupí tam, kde se používá, v Moje noc. | po dokončení světlo jen přibývá | malá |
| B. Vzhled čar a rámečky snímků | po dokončení 88 souhvězdí 8 až 10 věcí po 1 000 až 4 000 | vzhled je věc Design systému a nic neučí | střední až velká |
| C. Placené oblohy i za světlo | jedna obloha asi za 10 000 světla (2 až 5 týdnů opakování) | bere příjem z jediného, co se prodává za peníze | malá |

**Doporučení:** A do vydání. B rozhodnout, až půjde z testu vidět, kolik lidí oblohu dokončí. C ne.
**Vylepšení dalekohledu:** náhradní účinek nenavrhuji. Čekání zmizelo a nic jiného, co by zrychloval, ve hře není; podporuje to možnost a) v otázce Továrny (zrušit a vrátit světlo). Rozhodne Vojta.
