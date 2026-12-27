---
name: uzivatelsky-test
description: Uživatelský test se syntetickými uživateli (role `uzivatel`). Použij po každé hratelné/proklikatelné verzi: náhledy fáze 3, B5 a po větší změně. Persony ze zadání, think-aloud, SEQ, SUS, místa opuštění, feedback hlasem uživatele. Není to QA.
---
# Uživatelský test (syntetičtí uživatelé)

Rešerše a zdroje: `pravidla/UZIVATELE-ZDROJE.md`.

## Kdy
- Po prvních proklikatelných náhledech (fáze 3), na B5 a po každé větší změně flow (nová obrazovka, nový rytmus, onboarding).
- **Po každé hotové feature (Vojta 21. 12.): kontrola funkčnosti**, viz níž.
- **Před TestFlightem a před vydáním** projde skutečné sestavení všech 12 hráčů (6 agentů, jeden na druh, A a pak B s vyčištěným úložištěm). Mezi verzemi TestFlightu stačí kontrola funkčnosti toho, co přibylo.
- U her i po 1. „dni“ a po „týdnu“ (v ukázce bez čekání), protože nadšení a únava jsou různé.

- **Pozdní hra (Vojta 27. 12.):** v každém kole hraje aspoň jeden ze tří hráčů s uloženým pokročilým stavem a stavy se střídají: těsně před dokončením celku (světadíl, celé nebe), po dokončení, 30. den, všechno koupené. Stav dá vedoucí z Developeru (Mapemo: karta Late game). Hráč dostane cíl „pokračuj“, a odpoví: vím, co mám hotové? vidím na obrazovce to, co mi hra nabízí? kam půjdu dál?

## Kolik a kdo
- **3 persony** naráz (paralelně, každá svůj agent, čistý kontext, nevidí ostatní). Persony vybírá vedoucí ze ZADANI (Uživatelé a kontext) a každé dá jiný rys:
  1. **typický** uživatel z hlavní řádky zadání;
  2. **netrpělivý / skeptický** (málo času, už smazal podobné appky, čte jen nadpisy);
  3. **okrajový** (jiný jazyk nebo RTL, slabší zařízení, Omezit pohyb, první kontakt s žánrem, starší člověk nebo dítě, pokud k zadání patří).
- Rotuj: v dalším kole aspoň jedna persona nová. Seznam použitých person je v `zakazky/<nazev>/UZIVATELE.md` nahoře.

- **Zásoba hráčů:** `pravidla/hraci/HRACI-12.md` (6 druhů × 2 mentality, citace vedle). U her ber persony odsud, každé kolo jiné druhy. A a B téhož druhu nejsou nezávislé, do kola tří patří jen jedna z nich. Hlavní verze je ve Výzkumu, postup porovnání je v hlavičce souboru.

## Kontrola funkčnosti po hotové feature
Otázka zní „funguje to skutečnému hráči?“, ne „líbí se to?“.
- 3 vybraní hráči, každý svůj agent, na **skutečném sestavení** (nikdy návrh, snímek ani popis). Vybírej ty, kterým má feature sloužit nebo je nejspíš zastaví.
- Každý dostane 1–3 konkrétní úkoly jako cíl, bez návodu, kde to je a jak se to jmenuje.
- U každého úkolu tři odpovědi ano / ne, každá s důkazem (snímek, krok a čas, doslovný text z obrazovky nebo stav uložení):
  1. **našel** to sám;
  2. **pochopil**, co to dělá (řekne vlastními slovy, vedoucí porovná se zadáním);
  3. **dokončil** a výsledek opravdu nastal (ověřit ve stavu hry, ne podle dojmu).
- **Verdikt feature:** funguje = všichni tři mají u hlavního úkolu 3× ano. Jinak nefunguje a napiš kde. „Nešlo ověřit“ je vlastní výsledek, ne ano.
- Nefunguje → oprava → stejný úkol zopakuje hráč, který se zasekl, a jeden nový. Bez toho feature není hotová. Výjimku zapíše vedoucí s důvodem.
- Důkaz se týká chování sestavení. Dojmy, SUS a přání hráčů zůstávají hypotéza.
- Technické testy (`automaticke-kontroly`) ani zkoušku na telefonu (`test-na-zarizeni`) to nenahrazuje.

## Persona (vedoucí ji napíše do zadání agenta, 5–8 řádků)
Jméno a věk, země a jazyk, zařízení a velikost, kde a kdy (situace, světlo, jedna ruka), nálada a kolik má času, proč to otevřel, co má rád a co ho štve u podobných produktů, **kdy to vzdá** (konkrétní práh).

## Průběh sezení
1. **Prvních 10 s:** co vidím, co si myslím, že to je a dělá, co mi není jasné.
2. **Úkoly** (2–4 z hlavních úkolů zadání, formulované jako cíl persony, ne jako návod: „chceš si před spaním na chvilku zahrát a zjistit, co se ti odemkne“).
3. **Log kroků:** č. | přemýšlení nahlas (vidím / čekám / mate mě) | akce | SEQ 1–7 + jedna věta.
4. **Události s časem:** zmatení, frustrace, radost, „aha“, opuštění, návrat.
5. **Návrat:** u produktů s návštěvami simuluj další návštěvu (ukázka bez čekání) a řekni, jestli by ses vrátil a proč.
6. **Konec:** splnil / nesplnil / vzdal (kde). SUS (10 otázek, skóre 0–100), NPS 0–10.
7. **Hlasem persony:** recenze do obchodu (hvězdičky + 2–4 věty) a co by řekl kamarádovi.
8. **Pro továrnu:** aspoň 3 výtky a 2 věci, co potěšily, každá s místem v rozhraní (obrazovka, prvek, krok), dopadem (opuštění / zdržení / mrzutost / radost) a nápadem, co by personě pomohlo. Plus „co bych chtěl dál“ (přání, ne nálezy).

## Výstup
`zakazky/<nazev>/UZIVATELE.md`, nahoru oddíl „Kolo N (datum, verze)“: tabulka person, pak každé sezení podle šablony `sablony/UZIVATEL.md`, a nakonec **souhrn vedoucího**:
- místa, kde se zasekly ≥ 2 persony (silný signál);
- místa jen jedné persony (hypotéza);
- SUS/NPS průměr a rozptyl;
- co předat designérce a co Vojtovi jako otázku.

## Jak s tím zacházet
- Je to **hypotéza, ne důkaz** (NN/g: syntetičtí uživatelé jsou příliš racionální, chválí a zplošťují rozdíly). Silný signál jde jako nález do DETAIL nebo do fronty vývojáře. Slabý signál jde do testovací karty pro Vojtu (Z3) jako otázka.
- **Kalibrace:** když Vojta nebo Anička projdou stejný úkol, zapiš do UZIVATELE.md, která místa syntetičtí našli a která ne. Podle toho upravuj persony a tento skill (retrospektiva).
- Dojmy z uživatelského testu bránu B5 neblokují, verdikt „nefunguje“ z kontroly funkčnosti ano. Vedoucí ale musí každý silný signál vyřešit, nebo zapsat důvod, proč ho nechává.

## Technika (poučení z kola 1, Mirasky 18. 12.)
- **Každá persona má vlastní původ:**
  - Zakázané: `127.0.0.1:8765`, sdílí localStorage s Domovem.
  - Použij vlastní port na `localhost` pro každou personu. `<cokoli>.localhost` u her se sit-sdk ne: zapne režim neznámého portálu (zmizí reklama, přenos i přezdívka) a persona hlásí falešné chyby (zjištěno 21. 12.).
  - Mazat a obnovovat smí jen klíče produktu, nikdy celý localStorage.
- **Výška okna je jen 768 px.** Iframe vyšší než 768 se musí posouvat. Rozměry a innerWidth ověřit uvnitř.
- **Jazyk přepni před začátkem.** Iframe má `navigator.language` en-US, takže start v angličtině je artefakt testu. Vedoucí dá personě jazyk předem, např. parametrem nebo přepnutím, a nehodnotí to jako nález.
- **Tahy jsou syntetické.** Lomené tahy vznikají z JS událostí. Nálezy k přesnosti a ovládání tahu proto jdou jako otázka do testovací karty pro Vojtu.
