# Rozhodnutí: Mapy

## 24. 12. 2026 · Holá verze na telefonu před vzhledem
- **Varianty:** nejdřív tři varianty vzhledu (předávka) / nejdřív kreslení prstem s jádrem
- **Podle čeho:** prototyp zatím nehrál žádný člověk
- **Námitka kritika:** vzhled by se mohl vyhodit
- **Jak ověřeno:** zatím ne
- **Rozhodl:** vedoucí, Vojta může změnit

## 24. 12. 2026 · Hodnocení
Výjimka pro řeku, na které čára leží skoro přesně (strop 85 místo 65), postih za cikcak a za půlku řeky. Ověřeno 24 zkouškami nad 40 tvary.

## 24. 12. 2026 · Celá appka hned, jméno Mapemo
- **Rozhodl:** Vojta (přes Minii). Ruší pořadí 1b → vzhled → dva týdny doma. Tři volby (první země, města jen navíc, blednutí) podle Výzkumu, Vojta je může změnit.

## 24. 12. 2026 · Připomínky Designu (nejde o Vojtovo rozhodnutí)
- Směr A ano. List bez stínu, kroužek pro navázání oranžový s obrysem inkoustu, „Vrátit tah“ místo „Zpět“, barvy papíru jen uvnitř listu, list jako skutečné tlačítko.
- Ikona 1 s úpravou: moře `--srst-svetla`, země `--papir`, čára 62, jednodušší bota (`~/minie/data/hlaseni/mapemo-ikona-uprava.png`). **Vybírá Vojta, do té doby zůstává zástupná.**
- Hvězdička do sady Smaragdu čeká na Vojtu, zatím kopie z Mirasek uvnitř hry.
- **Dluh vůči Designu:** snímky atlasu, kreslení a výsledku na 390 px a na 320 px při písmu 200 % s dlouhými texty; velký světlý papír ve tmě ať zkusí hráč.

## 24. 12. 2026 · Ikona č. 2 Inkoust bledne
- **Rozhodl:** Vojta („Chceme 2.“). Ruší návrh ikony 1 i její úpravu. Podoba načisto podle Designu: řeka končí uvnitř plochy, nejslabší místo 55 %, v tmavém režimu stejný obrázek. Design chce snímek plochy telefonu (světlá, tmavá, tónovaná). Zdroj `~/kod/mapy/navrhy/skripty/ikona_final.py`.
- Změna ikon mění otisk nativních souborů v režimu obchod: otisky v návrhu skriptu spočítat až nakonec.

## 24. 12. 2026 · Společná hvězdička
- **Rozhodl:** Vojta (přes Minii). Design ji přidá do sady ikon Smaragdu a napíše odkud. Mapemo ji použije rovnou (zatím kopie z Mirasek uvnitř hry).
- Vzhled A a cenu Vojta viděl, zatím bez odpovědi. Staví se A.

## 24. 12. 2026 · Vzhled A, atlas celého světa, hranice (Vojta přes Minii)
- **Vzhled A Školní atlas** potvrzený. **Cíl: atlas celého světa.** První TestFlight 26. 12. zůstává na 37 tvarech, všechno odemčené.
- **Hranice:** podle evropských školních atlasů. Ukrajina i s Krymem, Tchaj-wan samostatný stát, žádné ruské mapy, v Číně se nevydává. Natural Earth má Krym ve výchozí vrstvě jako ruský: opravit nebo jiná vrstva, k tomu test na Krym a Tchaj-wan, zkontrolovat obrysy sousedů i náhledy. Ostatní sporné oblasti sepíše Výzkum a rozhodne Vojta, do té doby ve hře nejsou.
- **Obsah:** světadíly a v nich vrstvy (země, řeky, města, později hory, jezera, ostrovy, kraje). Začít nespornými zeměmi Evropy.
- **Placení, zatímní směr:** vlastní světadíl zdarma (země a k nim řeky nebo města), další světadíly a vrstvy placené. Návrhy A a B z CENA.md neplatí. Připravit jen přepínatelné zámky podle světadílu a vrstvy, ceny, nákupy ani reklamu nestavět.
- Ikona 2 a hvězdička ze Smaragdu 2.4.7 vyřešené s Designem.

## Hranice Evropy: posudek Výzkumu 24. 12. (rozhodnuto, viz níže)
Zdroj: `~/kod/vyzkum/prilezitosti/slepe-mapy/hranice/ROZHODNUTI-HRANIC.md` a `EVROPA.md`.
- Sedm čekajících zemí doporučuje pustit (Estonsko, Bělorusko, Slovinsko, Bosna a Hercegovina, Černá Hora, Severní Makedonie, Albánie), Chorvatsko po opravě kapsy u Dunaje (Karapandža). Jednotné kreslení v tištěných atlasech Výzkum nedoložil.
- Návrh: Kosovo samostatně a Srbsko bez něj, plná čára. Moldavsko i s Podněstřím. Kypr jeden ostrov bez vnitřní čáry. Turecko i s Hatay. Rusko zatím ne.
- Do Vojtova OK má všechno `ceka: true`. Další světadíly: opravit i Golany a Východní Jeruzalém, Somaliland, Západní Saharu; bude potřeba čárkovaný úsek, který se nehodnotí.

### Vojta rozhodl 24. 12. (přes Minii)
„V apce by měly být všechny ty státy, i když mají spornou hranici, ber přesně podle postoje Evropské unie. Tím pádem jenom vydávat nebudeme v těch sporných státech.“
- Do hry hned: všech 8 čekajících zemí (Chorvatsko opravené). K nim Srbsko a Kosovo zvlášť, Moldavsko s Podněstřím, Kypr vcelku, Turecko s Hatayem.
- Rusko bude, bez Krymu a okupovaných oblastí; podobu kreslitelnou prstem nejdřív ukázat Minii na obrázku.
- Další světadíly včetně Indie, Pákistánu a Číny, Tchaj-wan samostatný. Úseky bez určené hranice čárkovaně podle podkladů Výzkumu, nehodnotí se.
- Ve sporných státech se hra nevydává: seznam zemí pro obchody doplnit před vydáním.
- Upřesnění Výzkumu: Kaliningrad k Rusku patří, jižní Kurily nekreslit. Evropa na Rusko nečeká. Vypínání tvarů podle země nestavět; místo toho jeden seznam 17 zemí a území, kde se nevydává, a při vydání vypnout automatické přidávání nových zemí. Krok H potřebuje čárkovaný úsek, který se nehodnotí (Evropy se netýká). Asi 24 malých států jen ťukat na mapě. Tabulka: `~/kod/vyzkum/prilezitosti/slepe-mapy/hranice/ROZHODNUTI-HRANIC.md`.
- **Rusko: varianta A** (celý obrys v jednom tvaru), rozhodla Minie 24. 12., Vojta to vidí a může změnit. Kaliningrad zmínit v textu pomůcky.

## Vojta po vyzkoušení na iPhonu, 24. 12. (přes Minii)
„A Mapemo funguje, už jsem si ho zkusil. … nechci klikat na žádnej done, když to dokreslím. … když to celý spojím, tak by mě to mělo automatizovaně jako vyhodnotit. A zároveň chtělo by to trošku hezčí design, takže prožeň to výzkumem, udělej onboarding, prostě všechny věci, co máme v Mirasky.“
- **Vyhodnocení bez Hotovo** (do verze s Evropou), návrh Továrny:
  - *Obrys:* čára se vrátila k začátku a hráč má za sebou aspoň 70 % délky a u stupňů s kroužky všechny kroužky. Spoj se potvrdí zvukem a po 0,7 s se vyhodnotí. Dotyk papíru nebo Vrátit tah to zruší. Průchod kolem začátku dřív nic nespustí.
  - *Řeka a jeden kus:* zvednutí prstu v koncovém kroužku (z obou stran). Ve stupni bez bodů: po zvednutí prstu 2 s klid a rozumná délka, odpočet je vidět, dotyk ho zruší.
  - *Dvě části:* až po obou.
  - *Cesta ven:* zvednutý prst a nespojená čára, po 3 s klidu se ukáže nenápadné „Vyhodnotit takhle“. Nikdo nezůstane viset.
  - *Města:* položení špendlíku se vyhodnotí 0,7 s po zvednutí prstu, dotyk ho posune.
- Reklama patří mezi společné funkce, dřívější „bez reklam“ u Mapema neplatí. Ceník neschválený. Nákupy a reklama vypnuté přepínačem, nativní změny do jedné verze (jeden kód od Vojty).
- Onboarding a vzhled čekají na Výzkum a Design.
- Seznam společných funkcí: `~/kod/tovarna/PLATFORMA.md`.

## První návštěva a reklama, návrh Výzkumu 24. 12. (Vojta ještě neviděl)
Zdroj: `~/kod/vyzkum/prilezitosti/slepe-mapy/onboarding/ONBOARDING.md` + `nacrt.jpg`, `platby/DOPORUCENI.md` (Reklama), `vzhled/VZHLED.md` (připravuje Design).
- **Hned do verze s Evropou:** přitažení konce, rozsvícení začátku od 70 %, „Spojit za mě“ v první návštěvě, první tvar vždy země (jinak Itálie).
- **Čeká na Vojtu:** kroky 1 až 6, mapa jako výsledek, záchranný kousek, odchod s připomínkou.
- **Mapa v pozadí** se kříží s pravidlem „žádná politická mapa v pozadí“. Návrh Továrny: jen naše zkontrolované tvary, ostatní pevnina bez hranic, moře beze jmen. Ptám se Výzkumu.
- **Návrh výjimky z platformy, rozhodne Vojta:** Mapemo bez reklamního proužku, jen dobrovolný „List navíc“ (jeden tvar denně napořád, souhlas až po prvním klepnutí). Důvod: papír je celý vzhled hry, výdělek z proužku zanedbatelný. Dokud neodpoví, platí seznam (proužek připravit vypnutý).
- **Mapa v pozadí, odpověď Výzkumu 24. 12.:** návrh vyhovuje, ale mění dosavadní pravidlo, proto ho musí schválit Vojta spolu s první návštěvou. Podklady: ONBOARDING.md, oddíl „Mapa v pozadí“. Kreslit z podrobných obrysů (`data/evropa/obrysy.json`), ne z `tvary.json` (sousedi nenavazují); starší tvary jsou v `data/zdroj/obrysy.json`, nic se nedoplňuje. Ostrovy, které nejsou státem, na mapu nedávat (překryly by se). Ostatní pevnina bez jmen a bez ťuknutí, sporné ostrůvky vynechat, další světadíly až s čárkovanými úseky.
- **Oblasti Evropy pro atlas** (Výzkum, čeká na Vojtovo OK ke vzhledu): `~/kod/vyzkum/prilezitosti/slepe-mapy/vzhled/OBLASTI.md`, šest oblastí po 5 až 8 zemích, 41 zemí.

## Vojta vybral vzhled 1, 24. 12. (přes Minii)
„Mapemo - ano beru 1. Atlas jj, s hranicemi, klidně když už máš souseda tak to tam nějak propiš když děláš tu zemi. A přidej města - top 15 měst každé země.“
- **Vzhled 1 Vytištěný atlas** podle `~/minie/projekty/tovarna/nahledy/mapemo-vzhled/NAVRH.md` a první návštěva podle Výzkumu. Pravidlo „žádná politická mapa v pozadí“ tím končí, mapa jen podle ROZHODNUTI-HRANIC.
- **Nakreslení sousedi při kreslení:** jen ti, které hráč už má, tlumeně, v jejich barvě, se jménem. Podobu dodá Design.
  - *Podoba podle Designu (NAVRH.md, první oddíl):* soused se k nakreslované zemi rozplyne do papíru ve všech stupních a na společné hranici není čára, takže řešení neprozradí. Na výsledku až po hranici. Hodnocení se nemění. Ověřit hráči: s rozplynutím, s plnou hranicí a bez sousedů.
- **Města:** 15 největších měst každé země, vrstva Města, po 5, 10, 15. Kde se nevejdou, míň a napsat kde. Výběr, polohy a jména dodá Výzkum. Test: každé město uvnitř své země podle našich hranic.
- Pořadí: 1) rozdělaná verze, 2) vzhled a první návštěva, 3) sousedi, 4) města. Každá část zvlášť do TestFlightu.
- **Města, podoba podle Designu:** kolo 5 měst, patnáct ve třech kolech; města blíž než vzdálenost trefy (5 % velikosti země) nikdy ve stejném kole; `jmenaMest` z makety `mesta.js` pustit jako test přes všechny země a jazyky; skutečné místo fialové, text o červeném kroužku změnit; souřadnice z makety do hry nebrat.
- **Společné obrazovky** stavět z dnešních tříd Smaragdu 2.4.7 podle PLATFORMA.md, nová podoba (`navrhy-ds/smaragd-2.5.md`) čeká na Vojtu.

## Karty ke všemu, 24. 12. (Vojta přes Minii)
„Schvaluju. Uděláme ke každé zemi, řece, městu, čemukoliv kartu taky? Jako v Mirasky?“ Vzhled dodá Design, texty Výzkum, nejdřív čtyři vzorové karty. Pořadí: Evropa, vzhled se sousedy, města, karty. Společné obrazovky schválené, vyjdou ve Smaragdu 2.5: Mapemo je převezme s novým vzhledem, Mirasky až po vydání.
**Velikost (odhad ze změřených fotek Mirasek: 246 kusů, průměr 85 kB):**
| | počet | fotka | celkem |
|---|---|---|---|
| tvary dnes | 63 | 85 kB | 5,4 MB |
| města, 41 evropských zemí | nejvýš 615 | 35 kB (malá) | 21,5 MB |
| texty cs a en | 678 karet | asi 0,8 kB | 1,1 MB |
| texty 20 jazyků | | | asi 11 MB nezabalené |
| **Evropa celá** | | | **asi 38 MB, před zabalením textů** |
| města celého světa | asi 2 800 | 35 kB | 98 MB, nevejde se |
**Návrh:** Evropa celá v balíku, strop 50 MB vyjde a hra nepotřebuje server. Města první vlny s fotkou jen hlavní (41 × 35 kB = 1,4 MB), ostatní text a mapka, fotky přibývají. Stahování řešit až s dalšími světadíly, chce hosting a svolení Vojty; text a mapka zůstanou vždy v balíku, fotka se stáhne po klepnutí.

## Data měst od Výzkumu, 24. 12.
`~/kod/vyzkum/prilezitosti/slepe-mapy/mesta/` (MESTA.md, mesta.json): 41 zemí, 586 měst, 15 na zemi; Lucembursko, Kosovo, Černá Hora a Island 10, Kypr 6. **Odchylka od doslovných „15 největších“:** města, která by na telefonu splynula, nahrazuje další v pořadí. Přijato: chybějící ostrovy tenkým obrysem, Kanáry, Madeira a Azory nahradit, města nezamykat, počet obyvatel neukazovat. Neověřeno proti tištěnému školnímu atlasu, hlavně Kosovo. Staví se v `~/kod/mapy-mesta`. Mimo Evropu je ve hře 7 států (Austrálie, Brazílie, Jihoafrická republika, Kuba, Madagaskar, Mexiko, Mongolsko), data vyžádaná.

## Karty schválené, 24. 12. (Vojta přes Minii)
„Platí karty podle návrhu, s fotkou jen u hlavních měst?“ – „Ano“.
- **Výjimka z platformy: F5 Karty**, 24. 12. 2026. Z měst mají fotku jen hlavní. Důvod: velikost balíku a shánění licencí. Zapsáno i v PLATFORMA.md.
- Karta nahradí detail tvaru, konečné zadání pošle Design. První verze vzhledu vyjde s dnešním detailem.
- Pořadí: Evropa, vzhled se sousedy, města, karty.

## Sousedi při kreslení po umělé hráčce, 24. 12.
Rozplynutí nechá v mapě „negativ“ země: obtažením mlhy ze snímku vyšlo 79 až 89 % (2★), s plnou hranicí 89 až 98 % (3★). Orientačně, hráčka obrysy už předtím viděla. **Nově:** Obkreslit, S body a Míň bodů s rozplynutím, Dva body a Bez bodů jen jména sousedů, barvy až na výsledku.
Otevřené, zatím neměnit: hodnocení je mírné k malé kresbě (70 % velikosti = 78 %, 2★).

## Velikost karet podle skutečných vzorů, 24. 12. (nahrazuje první odhad)
Texty změřené na čtyřech vzorech Výzkumu, fotky na stropu 85 kB (tvar) a 35 kB (hlavní město), ostatní jazyky odhadem 1,4× kvůli nelatinkovým písmům, hra bez karet 1,5 MB. Nezabaleno, bez nativních knihoven (reklama).
| | 2 jazyky | 20 jazyků |
|---|---|---|
| fotky, 104 kusů | 6,8 MB | 6,8 MB |
| texty 63 tvarů | 0,2 MB | 1,3 MB |
| texty 205 měst | 0,4 MB | 1,9 MB |
| **první vydání i se hrou** | **8,9 MB** | **11,4 MB** |
| dalších 381 měst bez fotky | 0,8 MB | 3,4 MB |
| **obě vlny i se hrou** | **9,8 MB** | **14,9 MB** |
Vejde se s velkou rezervou, nic se nemusí stahovat.

## Města: 46 zemí, 661 měst (Výzkum eec6baf, 24. 12.)
Přibyly Austrálie, Brazílie, JAR, Mexiko, Mongolsko, po 15. Portugalsko má zase 15. Kuba a Madagaskar vyžádané. Hlavní město JAR: Pretorie. Slabší: Mongolsko podle sčítání 2010, JAR počty za okresy, tvar Čingis neověřený.
- Kuba a Madagaskar dodané (Výzkum 78cd717): 48 zemí, 691 měst. Do hry jde až verze s opravami po kontrole zeměpisu. Krátké karty i pro prvních pět měst sedmi neevropských zemí (35 karet, 7 fotek), po Evropě.
- **Konečná data měst: Výzkum ce62081**, 48 zemí, 691 měst, opravy po kontrole zeměpisu zapracované. Karty: první vydání 303, nejvýš 111 fotek; další vlna 451 měst.

## Bez reklamy v prvním vydání (návrh 24. 12. 2026, konečné slovo má Vojta)
Vydavatelství doporučuje první Mapemo bez AdMobu: hrají školáci, souhlas v EU nejde splnit s jistotou, výdělek 5 až 100 Kč měsíčně. Knihovna v appce nesmí být ani vypnutá, „List navíc“ odpadá. Stav s reklamou: větev nativni, tag `nativni-s-reklamou` v ~/kod/mapy-platforma. Důvody: `~/kod/studio/produkty/mapy/REKLAMA.md`. Měření v Mapemu také ne, viz `zakazky/mereni/ZADANI.md`.
Podle PLATFORMA.md je to **návrh výjimky** z D1 Reklamy a D5 Měření. Dokud ji Vojta neschválí, platí seznam a nativní verze Mapema nejde ke schválení.

## Přenos postupu vypnutý, 25. 12. 2026 (Vojta přes Minii)
„Přesun postupu v obou appkalch dek za feature flag. To tam teď být nemusí.“ Za přepínačem, výchozí vypnuto, v Developeru jde zapnout. Místní ukládání beze změny. Sdílení obrázku zůstává. Totéž platí pro Mirasky.
