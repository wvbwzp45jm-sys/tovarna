# Mapemo: začni doma a mapa roste kolem (Vojta 26. 12. 2026, přes Minii)

Vojta: „Mapemo - začni státem kde se člověk nachází a pak doplňuj mapu postupně okolo, tak se bude člověk učit své nejbližší okolí ☺️“
Pravidlo platí pro celou hru i pro každý další světadíl. Nahrazuje výjimku NE_PRVNI u vlastní země hráče a nabídku „úplně jinde“ v Kam příště dál (NOVE-FUNKCE-2512, 1).

## Pravidla
1. **První země je země hráče** podle nastavení telefonu (region, pak odhad z jazyka). O polohu nežádat. Platí i pro těžší tvary (Norsko, Řecko, Chile, Kanada): začíná se obkreslením.
   - Úvod ji ukáže a hráč ji jedním klepnutím potvrdí, nebo změní ze seznamu s hledáním. Žádná obrazovka navíc, je to součást první.
   - Hra zemi ještě nemá (Izrael, mini stát, dosud ostrovní stát): začne nejbližší hotovou a jednou větou to řekne. Bez vysvětlování proč a bez slibů.
   - Skládaný stát (OSTROVNI-STATY) začíná největším ostrovem, první návštěva na něm smí skončit.
2. **Kruhy kolem domova:** sousedé (společná hranice), pak sousedé sousedů. Kde soused s hotovým tvarem není, rozhoduje vzdálenost středů. V jednom kruhu napřed snazší a známější (dnešní `poradi`, NE_PRVNI a `tezke` až nakonec kruhu).
3. **Kam příště dál:** tři země, všechny z okraje už nakreslené části, nejbližší domovu první, pokud to jde od různých sousedů. Nakreslená část roste souvisle. Hráč si dál může vybrat jakoukoli odemčenou zemi; když si vybere jinou, další nabídka zůstává u největší souvislé části kolem domova.
4. **Okraj světadílu:** pokračuje se uvnitř odemčeného. Zamčený soused se na mapě ukáže se zámkem, nikdy není další krok. Po dokreslení celku nejbližší nenakreslené bez společné hranice.
5. **Řeky a ostrovy** chodí jako dnes, ale jen ty u nakreslené části.
6. **Města:** nejdřív vlastní země, pak sousedé ve stejném pořadí. Vlastní země má i jiná než první nabídka měst.
7. **Opakování se nemění.**
8. **Kdo už hrál, o nic nepřijde.** Domovem je jeho země podle telefonu; když ji nakreslenou nemá, nabídne se jako další. Změní se jen nabídka.
9. **Nastavení, „Moje země“:** změna přesune střed kruhů. Neodemyká jiný světadíl: před první kresbou smí být odkudkoli, potom jen z odemčených.

Jedno místo v kódu: pořadí počítá jedna čistá funkce a ptají se jí všechny nabídky (první tvar, po výsledku, „Další na řadě“, Kam příště dál, konec dne, města). Dnes je počítá víc míst a rozcházejí se.
Přepínač jako u ostatních novinek, zapnutý ve zkušebním sestavení, vypínač v Developeru.

## Vyzkoušet
Česko, USA, Austrálie, Island (bez souseda), Egypt (okraj světadílu, Sinaj a vypnutý Izrael), Norsko, Portugalsko, Fidži, změna země v úvodu i v Nastavení, rozehraný hráč.
Obrázek z opravdové hry: jak mapa roste z Česka po 1, 5 a 15 zemích, `~/minie/data/hlaseni/mapemo-okoli-cesko.jpg`.
