# Mapemo: vnitřní státy federací (návrh Designu, 26. 12. 2026)

Vojta 26. 12.: „když začínáš v USA - nebo v jakémkoliv státě kde jsou federativní okrsky, tak nejdřív celý stát, pak vnitřní státy a pak teprve okolí.“
Navazuje na OKOLI.md, OSTROVNI-STATY.md, SVETADILY.md a pravidlo „jen nezbytné“ v PLATFORMA.md. Hranice podle ROZHODNUTI-HRANIC.md (~/kod/vyzkum/prilezitosti/slepe-mapy/hranice/). Data připravuje Výzkum v ~/kod/vyzkum/prilezitosti/slepe-mapy/federace/ (26. 12. rozpracovaná, necommitnutá).
**Zdarma u vlastní země.** V ~/minie/data/ukoly-vojta.md má otázka na stažení i na „zdarma“ jedno společné „Ano“ (26. 12.). Než se začne prodávat, cenu výslovně potvrdit.

## Rozhodnutí
1. **Pořadí:** domovská země → její vnitřní státy → okolí. Nabídka je vždy z jedné úrovně, nemíchá se.
2. **Nikdo neuvízne:** v Kam příště je přepínač „Státy USA | Okolí“. Hra si pamatuje poslední volbu a nabízí podle ní i další den. Výchozí jsou vnitřní státy, po posledním přepínač zmizí a zbude okolí.
3. **Vnitřní stát je tvar jako každý jiný:** vlastní papír, stejné stupně, hvězdy i opakování. Nový je jen druhý graf sousedů a mapa země.
4. **Bez federace se nemění nic:** Česko nevidí přepínač, položku ani nulu. Cizí federace až později.

## Dávka a tempo
- Platí dnešní pravidla: jedna společná dávka opakování (6 bodů, tedy tři celé tvary) pro země i vnitřní státy a nový tvar, jen když se do ní vejde. Jádro se nemění.
- Řeky a ostrovy chodí jako dnes, jen ty u nakreslené části. Do prvních pěti tvarů před první řekou se vnitřní státy počítají.
- Simulace Výzkumu (`tempo.mjs`, 200 her, 51 nových tvarů, bez učení, na lidech neověřeno):

| Hraje | Úspěšnost | 10. tvar | 17. (Německo) | 51. (USA) |
|---|---|---|---|---|
| každý den | 95 % | 13. den | 29. den | **145. den** |
| každý den | 85 % | 21. den | 50. den | **281. den** |
| 4 dny ze 7 | 95 % | 25. den | 58. den | **307. den** |

**Důsledek:** Německo je hotové za měsíc až dva, u USA by Kanada přišla sama od sebe asi za 5 až 10 měsíců. Proto přepínač a otázka 1.
Později vyzkoušet: opakování jednoduchého tvaru (nejvýš 5 kusů, 15 států USA) za 1 bod místo 2. Kdyby tak stály všechny, je 51. tvar 88. den místo 145.

## Začátek a pořadí
**První volba určí střed.** Hra nezná hráčův stát a na polohu se neptá. Po nakreslení země nabídne tři známé státy a „Jiný stát“ (seznam s hledáním). Vybraný stát je střed kruhů, dál roste mapa jako v OKOLI.md. Městský stát v seznamu začne okolním: Berlín → Braniborsko, Brémy a Hamburk → Dolní Sasko, Washington, D.C. → Maryland.

| | První nabídka (předvybraný první) | První desítka od předvybraného |
|---|---|---|
| **USA** | Kalifornie, Texas, Florida | 1 Kalifornie · 2 Arizona · 3 Nevada · 4 Oregon · 5 Nové Mexiko · 6 Utah · 7 Washington · 8 Idaho · 9 Colorado · 10 Montana |
| **Německo** | Bavorsko, Severní Porýní-Vestfálsko, Sasko | 1 Bavorsko · 2 Bádensko-Württembersko · 3 Sasko · 4 Durynsko · 5 Hesensko · 6 Porýní-Falc · 7 Severní Porýní-Vestfálsko · 8 Sasko-Anhaltsko · 9 Braniborsko (s ním Berlín) · 10 Dolní Sasko (s ním Brémy) |

- Kalifornie a Bavorsko: známé, na kraji a ne nejtěžší. Kolem Kalifornie jsou navíc rovné hranice. Německé tvary jsou všechny členitější (20 až 39 zlomů, USA od 5).
- Pořadí počítá stejná funkce jako okolí: kruh, pak obtížnost, pak známost. Tabulka je očekávaný výsledek a zároveň test. Trojice k výběru podle `trojice()`, takže se Texas nabídne dřív, než na něj dojde řada.

## Zvláštní tvary
- **Obdélníky (Colorado, Wyoming):** kreslí se, jsou to rychlé úspěchy. Nikdy oba v jedné trojici ani po sobě. **Tvar je ale nerozliší:** Wyoming nakreslený místo Colorada dostal v dnešním hodnocení 100 % (zkoušeno 26. 12. na datech Výzkumu, ovál 45 %). Poloha se proto učí na mapě a v druhé verzi se u těchto dvou zpaměti místo kreslení ťuká „Kde leží Colorado?“.
- **Městské státy (Berlín, Brémy, Hamburk, Vídeň, Basilej-město, později Brusel, Canberra, Brasília, Ciudad de México):** nekreslí se. Vybarví se a započítají samy, jakmile je hotový stát kolem nich; Hamburk po Dolním Sasku i Šlesvicku-Holštýnsku, Basilej po Basileji-venkově. Díra v Braniborsku se nekreslí. Druhá verze: ťuknutí na mapě.
- **Washington, D.C.** není stát: na mapě se objeví s Marylandem jako tečka se jménem, do 50 se nepočítá.
- **Aljaška a Havaj:** ve výřezech vlevo dole, jako na amerických mapách, v jiném měřítku. Nemají souseda, tak se nabízejí od deseti nakreslených států, nejvýš jeden v trojici. Kdo jimi začne, pokračuje Washingtonem, z Havaje Kalifornií. Aleuty se doplní samy.
- **Stát z více dílů** (Michigan 2, Havaj 4: Havaj, Maui, Oahu, Kauai) se skládá jako ostrovní stát. Díl se kreslí od 4 % rozlohy a 1 000 km², nejvýš 5.
- **Exklávy a drobné díly** pod touto mezí se vybarví se svým státem, bez hodnocení.
- **Malé státy (Rhode Island, Delaware, Sársko):** na vlastním papíře jdou kreslit. Na mapě USA mají pár pixelů, proto mapa po výsledku přiblíží stát se sousedy a vybírá se z řádků, ne ťukáním do mapy.
- **26 kantonů:** 25 se kreslí, Basilej-město se doplní. Půlkantony jsou samostatné. Který kanton má na papíře detail pod 9 bodů, řekne Výzkum; ten se jen vybarví. Švýcarsko až po Německu.

## Rozehraný hráč a změna domova
- **Už kreslil okolí:** nic neztratí. Má-li domovskou zemi hotovou, první nabídka po aktualizaci jsou vnitřní státy; klepne na Okolí a hra si to pamatuje. Domovskou zemi bez kresby nabídne nejdřív. Rozkreslený tvar i výběr dne doběhnou. Žádné okno s novinkou.
- **Změní domov do federace:** nová země se nakreslí (pokud není), pak její státy.
- **Změní domov z federace:** nakreslené státy zůstanou v atlasu, opakují se a jdou znovu kreslit, nové se nenabízejí. Po návratu pokračuje, kde skončil.
- Až bude cena, platí zdarma jen domov z první návštěvy (`stav.doma.prvni`), jako výjimky v zamky.js. Jinak by šly změnou domova otevřít všechny. Co hráč nakreslil, zůstává.

## Počítání a slova
- **Počty se nesčítají.** Země: „Severní Amerika · 3 z 15 zemí“, vnitřní státy se do ní nikdy nezapočtou. Území (Grónsko, Palestina) se nepočítají jako dnes. Vnitřní státy: „**USA · 12 z 50**“, beze slova za číslem: odpadá skloňování ve 20 jazycích i záměna „spolkových zemí“ se zeměmi.
- Cílové počty: USA 50, Německo 16, Rakousko 9, Švýcarsko 26, Kanada 13, Austrálie 8, Brazílie 27, Mexiko 32. Berlín se do 16 počítá, D.C. do 50 ne.
- „Vnitřní stát“ ani „federace“ hráč nikde neuvidí:

| Země | Přepínač a nadpis | Popisek v hledání |
|---|---|---|
| USA | Státy USA | stát USA |
| Mexiko, Brazílie | Státy Mexika, Státy Brazílie | stát Mexika, stát Brazílie |
| Německo, Rakousko | Spolkové země | spolková země |
| Švýcarsko | Kantony | kanton |
| Kanada | Provincie a teritoria | provincie, teritorium |
| Austrálie | Státy a teritoria | stát Austrálie, teritorium |

- Popisek v hledání je nutný: anglicky je Georgia země i stát USA, New York a Washington jsou i města.
- České tvary: Kalifornie, Pensylvánie, Virginie, Georgie, Severní Karolína, Nové Mexiko, Bavorsko, Porýní-Falc. Seznam má Výzkum v `jmena.py`, zdroj nutno doložit (ČÚZK).
- 4. pád: `akuzativ()` zvládl vyzkoušená jména USA a Německa („Přidat Kalifornii“). Splete „Ostrov prince Edwarda“, „Santa Catarina“ a „Teritorium hlavního města“, proto data smí nést `jmeno.cs4`. Jiné pády do vět nedávat.

## Sporné části
- **Rusko nestavět vůbec:** nevydáváme tam a rozdělení na oblasti by otevřelo Krym a čtyři oblasti Ukrajiny. Ty nejsou v ruské sadě nikdy. Hráč s domovem Rusko má zemi a pak okolí.
- **Indie teď ne:** nevydáváme tam. Kdyby někdy, Kašmír čárkovaně po linii kontroly a Arunáčalpradéš u Indie čárkovaně, čárkovaný úsek bez hodnocení. Stejně odložit Pákistán, Argentinu, Venezuelu a Nepál.
- Bosna a Hercegovina, Irák a Etiopie: vnitřní dělení je citlivé, nestavět bez zvláštního rozhodnutí.
- Spory uvnitř zemí (Brazílie: Piauí a Ceará, Mexiko: poloostrov Yucatán) ověří Výzkum, než na ně dojde.

## Obrazovky
Žádná nová šablona ani komponenta, vše ze Smaragdu a dnešních obrazovek.
1. **Mapa po první zemi.** Hráč dokreslí USA a klepne „Na mapu“. Místo světadílu se otevře USA s prázdnými státy, tři nabízené jsou zvýrazněné. Pod mapou tři řádky s obrysem a jménem, první vybraný, „Jiný stát“ a zelené „Kreslit Kalifornii“. Přepínač tu ještě není. První návštěva tím smí skončit.
2. **Kam se vydáš?** Nahoře `.prepinac` „Státy USA | Okolí“, pod ním tři volby, mapa a zelené „Kreslit Arizonu“. „Okolí“ ukáže dnešní trojici zemí. Popisek zůstane jen u Aljašky a Havaje: „daleko od ostatních“.
3. **Kreslení.** Beze změny. Nakreslení sousedé jsou kolem jako u zemí. Obrys nenakresleného státu na papíře není.
4. **Výsledek.** Beze změny. „Na mapu“ vede na mapu země, přiblíženou na nový stát a jeho sousedy. Městský stát se vybarví se svým okolím a na mapě má jen jméno.
5. **Atlas.** Dokud nejsou státy hotové, otevře se mapa domovské země s „USA · 12 z 50“ a šipkou. Seznam map má nahoře „USA“, pod ním světadíly jako dnes; volba se pamatuje. Na mapě světadílu jsou USA jedna barva. Seznam pod mapou i Sdílet platí pro ukázanou mapu. Hledání najde i vnitřní státy.
6. **Dnes.** Jedna karta jako dosud, opakování zemí i států v jednom seznamu. Hlavní tlačítko „Vybrat další stát“ (Německo „spolkovou zemi“, Švýcarsko „kanton“), v okolí „Vybrat další zemi“.
7. **Poslední stát.** Celá mapa, „USA · 50 z 50“, zelené „Vybrat další zemi“.
8. **Stavy.** Data se nenačtou: nabídne se okolí, kresby zůstanou uložené a příště se to zkusí znovu. Dlouhá jména (Meklenbursko-Přední Pomořansko) se lámou na dva řádky, na mapě až po přiblížení. Tablet a šířka: mapa vlevo, volby vpravo jako dnes.

## Pro stavbu
- Přepínač `FEDERACE = false`, testeři zapnuto, vypínač v Developeru, ostré sestavení nic nenese.
- Federace = složka dat a jeden řádek v seznamu. Pořadí počítá `poradiOkoli()` a `trojice()` s jiným grafem a středem, díly skládá staty.js, mapu světadílový atlas. Žádná kopie.
- Vnitřní stát má `druh: "kraj"` a `vrstva: "kraje"`. S dnešním `druh: "stat"` by ho `jeZeme()` počítala mezi země. Projít všechna místa, která počítají nebo nabízejí přes celý `obsah`: hledání, hádání, deník, města, sdílení.
- Data se načtou po startu, u hráče s uloženým vnitřním státem před plánem dne. Strop startu 1150 kB platí.
- Uložení přidá jen střed a poslední volbu přepínače pro každou zemi.
- Testy: USA, Německo, Česko beze změny, začátek na Aljašce a v Berlíně, rozehraný hráč, změna domova tam a zpět, chyba načtení, 320 px a písmo 200 %. Pak tři umělí hráči.

## Verze
- **První:** USA a Německo, pravidla výš, čeština a angličtina, bez karet a bez měst jednotlivých států.
- **Druhá:** ťuknutí „Kde leží?“ (městské státy, Colorado, Wyoming), Rakousko a Švýcarsko, úprava tempa podle zkoušky.
- **Později:** Kanada, Austrálie, Mexiko, Brazílie; cizí federace; dalších 18 jazyků; karty. Belgie, Malajsie, Nigérie a Emiráty podle zájmu.

## Co dodá Výzkum
Složka `federace/<zeme>/`, USA a Německo první. USA: 50 států, 54 kreslených dílů a D.C. Německo: 13 kreslených a 3 městské.

| Soubor | Pole a pravidla |
|---|---|
| `staty.json` | `id`, `kod` (ISO 3166-2), `jmeno` cs a en, `cs4` jen u výjimek, `druhPopisku`, `km2`, `stred`, `dily`, `jakHrat` (kreslit / doplnit), `doplnitS` (po kterých státech se vybarví), `pocitat` (D.C. ne) |
| sousedé | `sousede` **spočítané z hranic**, ne ručně; dotek v jednom bodě (Utah a Nové Mexiko, Arizona a Colorado) není soused; oba směry; `dalekoOd` pro Aljašku (Washington) a Havaj (Kalifornie) |
| obtížnost | `obtiznost` 1 až 3 a `znamost` stejnou metodou jako okoli.json, `obdelnik` (Colorado, Wyoming), začátek a první trojice; kontrolní pořadí pro každý začátek |
| `tvary.json` | generátor Mapema, 240 bodů, `vule`, `useky` (5 až 7), `naKm`; nejmenší detail 9 bodů papíru; tolerance i přísnost jako u zemí, nic zvláštního |
| `obsah.json` | `druh: kraj`, `vrstva: kraje`, `poradi` od 300 (USA) a 400 (Německo), `veta`, jména kusů a pomůcky cs a en, `zeme: []`. Příslušnost v novém poli `vZemi: "usa"`: `zeme` je ve hře seznam kódů regionů, dnešní `zeme: "usa"` v seznam.json by se s ním bilo |
| `skladba.json` | Michigan a Havaj ve tvaru ostrovů; díl nesmí mít stejný klíč jako stát (dnes `us-mi` i `us-hi` mají) |
| `mapa` | společné hranice sousedů bez mezer a překryvů, vnější obrys stejný jako země ve hře, 4 barvy bez stejných sousedů, výřezy Aljašky a Havaje, Velká jezera bez pevniny |
| hranice, licence | sporné úseky nebo „žádné“, zdroj a licence, kontrola jmen druhým čtením |

**Velikost:** tvar v průměru do 7 kB, nejvýš 10 kB (dnes průměr USA 6,7 a Německo 8,3; Aljaška 18,6 je moc, Maine, Louisiana a Maryland těsně nad). Celkem tvary, obsah a mapa: USA do 600 kB, Německo do 200 kB, nezabalené.
**K ověření:** zda Natural Earth má jména států i v dalších jazycích hry, aby se nepřekládala ručně.

## Otázky pro Vojtu
1. **Kdy se v USA mají samy nabídnout sousední země?** a) od 10 nakreslených států bude jedna ze tří voleb sousední země, třeba Kanada *(doporučeno: padesát států trvá asi 5 až 10 měsíců)* / b) až po všech padesáti, přesně podle tvé věty, okolí jen přes přepínač. První verze se staví podle b), změna je malá.
2. **Vnitřní oblasti Ruska a státy Indie vynechat?** a) ano, nevydáváme tam a hranice jsou sporné *(doporučeno)* / b) připravit později.
