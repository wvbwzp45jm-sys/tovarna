# Tereza B, průchod Mirasky (dávka D1)

Sestavení 35d588b16b7ff53de6b8f94bb87af38944d5c48d. Jazyk cs, šířka 390, písmo 100 %. A na release (18801), B na atrapě (18901) s připravenými stavy, posunem času a syntetickými doteky. Snímky se nepodařilo uložit na disk, proto popis a doslovné texty.

## A. Jako Tereza (v posteli, levá ruka, unavená)

1. Start: rovnou Kasiopeja "kousek 1 ze 1", zelený bod, "Veď prst od hvězdy ke hvězdě.", "Jazyk: Čeština". Žádný souhlas, žádná nabídka. Dobré.
2. Po první čáře "Pokračuj od Ruchbah. Nikam to nespěchá." a tlačítko "Stačí". Nevím, co "Stačí" udělá (uloží? zahodí?).
3. "Hotovo: Kasiopeja", "Karta odemčená", tři hvězdičky, +100 světla. Potěšilo.
4. Karta: kdy je vidět, Schedar, rekord 100 %, příběh, fotka. Čtu všechno, baví mě to.
5. Mapa "Kam teď?", štítek "1 kousek", ale věta "Kousky na něj už čekají."
6. Menu: Souhvězdí, Za světlo, Jak hrát, Nastavení. Zvuky po prvním cinknutí vypínám. "Podle polohy telefonu - Platí, když polohu vypneš nebo nepovolíš." čtu dvakrát a stejně nerozumím.
7. Beran: +119 světla. Rozbalený výsledek má "★★★ · +119 světla" dvakrát. "Celá obloha zítra v 2:03" zní, jako by zítra přišlo celé nebe.
8. Po Dobrou noc mapa bez kousků dál píše "Kousky na něj už čekají." a nad tím "Další kousek zítra v 0:33.", zelené tlačítko "Zmapovat: Vozka" po klepnutí jen řekne "Vybráno · další kousek za 43 min".
9. Chci vidět, co se dá v Oblohách koupit, a co umí Moje noc. Při první návštěvě to nikde nenajdu (menu, Za světlo, profil, nastavení, atlas, Jak hrát, mapa). Tady bych to vzdala a šla spát.
10. Druhá návštěva: minimapa, "Vítej zpátky. Mezitím přibyly 3 kousky." Po klepnutí na Další kousek "Souhlas s reklamou" s textem "Zástupce systémového dialogu (v appce ho kreslí systém)." Tomu jako hráčka nerozumím. Odmítám, hra jede dál.
11. Na mapě je nově "Obloha: Dnešní obloha (IAU) · změnit". Oblohy nalezeny. U všech "- Cenu teď nejde načíst" a "Koupit za -" nejde klepnout, takže cenu se nedozvím. Moje noc: bez náhledu a ukázky, "CO JE UVNITŘ: 88 souhvězdí Základního nebe pod jiným nebem" mi nic neřekne.
12. Zkusím ukázku Řeckých mýtů: nemá tlačítko zpět; přes menu a Souhvězdí skončím na mapě nekoupené oblohy.
13. Třetí návštěva: Rychlý kvíz, klidný, špatná odpověď bez výčitky.

Kde bych skončila: na bodě 9 (cíl se nedá splnit napoprvé). Vrátila bych se? Ano, hra je klidná, bez odpočtů, trestů a nabídek přes celou obrazovku. Nevrátila bych se, kdyby mi zmizel postup (chyba 1).

## B. Chyby (odporují soupisu nebo textu hry)

| # | položka | co se stalo | jak zopakovat | závažnost | důkaz |
|---|---|---|---|---|---|
| 1 | F88, F89, S52 | Změna šířky bez potvrzení smaže hotové souhvězdí; návrat na 50° ho neobnoví | 1 hotové souhvězdí, Nastavení, Zeměpisná šířka, vybrat 35° jižní | blokuje | 3x čistý stav: postup 5 -> 0, menu "1 z 88" -> "0 z 88", světlo zůstalo. Text u tlačítka (tady skrytého) slibuje "Hotová souhvězdí zůstanou hotová." Stejná funkce běží i pro polohu z telefonu (neověřeno) |
| 2 | F05, S12 | "Stačí" slíbí "zbytek počká", ale nic se neuloží a kousek začne celý znovu | Spojit 2-3 z 5 hvězd, Stačí, Další kousek | vážná | 2x: "Kasiopeja · 3 z 5 hvězd · zbytek počká", postup 0, světlo 0 |
| 3 | S39 | Useknuté (nečitelné) uložení: tiše nová hra, záloha se nepoužije | Zkrátit `sit:mirasky:postup`, obnovit | vážná | 2x stejně; u platného, ale poškozeného JSON se záloha načte správně |
| 4 | F64 | Ukázka nemá cestu zpět; Souhvězdí a zpět vede na mapu nekoupené oblohy, tah tam kreslí Kasiopeju a detail pak hlásí "Ukázka hotová: Velká medvědice (Kallistó)" | Oblohy, Řecké mýty I, Ukázka, menu, Souhvězdí, šipka zpět, Zmapovat, dokreslit | vážná | 2x čistý stav; uložení beze změny |
| 5 | O12, S10 | "Kousky na něj už čekají." i při 0 kouscích (a množné číslo u 1) | Vyčerpat zásobník, otevřít mapu | drobná (pro mě nejotravnější nepravda) | opakovaně |
| 6 | O46, O18 | "Mezitím přibyly N kousky" ukazuje celý zásobník, ne kolik přibylo | Návrat s 1 kouskem v zásobě po dni | drobná | "přibyly 3 kousky" při 2 přibylých; kód bere celý zásobník |
| 7 | F20, O06 | Rok s mezerou tisíců: "Kvadrantidy 2 027", "Ursidy 2 026" | Roj po tahu, rozbalit výsledek | drobná | 2 různé roje |
| 8 | F69 | Hledání obce ukazuje jako název podivné aliasy, první je "brnqyyh · Barranquilla" (dál "BRN · Bern", "kwk brn tawn bahama") | Moje noc, Místo, napsat brn | drobná | text i snímek obrazovky |
| 9 | S36, S37 | Bez sítě karta tvrdí "Podrobnosti k tomuto souhvězdí ještě píšu. Karta přibude v některé z dalších verzí." a Oblohy mají prázdný seznam bez vysvětlení | Po načtení odříznout síť, otevřít kartu a Oblohy | drobná | jednou, síť jen simulovaná přepsaným fetch; potvrdit na telefonu |
| 10 | O26 | "88 souhvězdí Základního nebe pod jiným nebem" nedává smysl; "Základní nebe" hra jinde nepoužívá | Oblohy, Moje noc | drobná | doslovný text |
| 11 | F52 | Hledání najde lidová jména, ale ne jména hvězd (Vega, Schedar, Sirius) | Atlas, Hledat | drobná | "Nic takového nemám" |
| 12 | F54 | Kalendář rojů s daty není, jen "Roj ještě nepřišel..." | Atlas dole | drobná | |
| 13 | S08, F47 | Série po 2 vynechaných dnech pokračuje ("Série: 3"); soupis čeká začátek znovu, hra píše "Vynechaný den ji nezruší." | posun času, denní souhvězdí | drobná (spíš opravit soupis) | |

Jednou, neověřeno: po koupi dalekohledu úrovně 1 ukázala mapa "Dalekohled · úroveň 1 108 světla", Za světlo pro 108 píše "úroveň 2".

## Záměr nebo vzhled (můj dojem)

- Oblohy jsou až od druhé návštěvy a jen v listu na mapě; v menu chybí.
- Ve webovém release nejde koupit ani zjistit cenu.
- "Stačí" neříká, co se stane.
- "Jasná noc ×2", "Celá obloha zítra", "0° severní šířky", "Podle polohy telefonu" popisek: nesrozumitelné nebo divné.
- "Montáž dalekohledu od 4. dne" dvakrát a bez popisu; dvojitý řádek s hvězdičkami ve výsledku.
- Ve zdrojích Slavných nocí jsou pro hráče vývojářské poznámky ("overeni.py -> overeni.json").
- Zástupný text souhlasu s reklamou ve webové verzi.
- Ukázka má v záhlaví uříznuté "Velká medvědi…", "bez sv…".

## Neověřeno

Telefonní položky T (18): jen telefon. Dál O01, O10, F13-F16, F49, S05, S19, S28, S42, S43; důvody v tereza-b.json.
