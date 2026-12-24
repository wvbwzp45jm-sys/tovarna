# Mirasky 1.0 do App Storu: co udělá Továrna (24. 12. 2026)

Zdroj: Minie 24. 12.; `~/kod/studio/produkty/hvezdarna/KROKY-APPLE.md` (C1 až C5, R1 až R12). Termíny (Minie 24. 12., Vojta: dřív než 27. 1.): hra hotová 31. 12., odeslání 7. 1., vydání nejdřív 12. 1., spíš 20. 1. **Začít až po balíku pro TestFlight (A2).** Projekt Xcode, pluginy a nahrávací skript jen připravit, nezapínat; vše jedním kódem schvalovače.

## V1: jen kód hry (bez schvalovače, po stupních)
| Co | Zjištění v kódu | Úprava |
|---|---|---|
| Ostré sestavení | `sestav_native.py` zná `MIRASKY_RELEASE=1`, ale Developer jde odemknout 7 klepnutími a v balíku jsou `vzor-test.json` a `svet-ukazka.json` | Developer, zkušební obchod, zkušební oblohy a ladicí hlášky do ostrého balíku **vůbec nedávat**, ne schovat. Test projde soubory ostrého sestavení |
| Google Play na iPhonu | `ob_paticka` ho jmenuje ve všech 20 jazycích, `obchodPodle()` platformu už zná | text podle platformy, test: iOS nemá „Google Play“ v žádné viditelné větě, Android nemá „App Store“ |
| „Jak se ti hraje?“ | řádek `m-zpetna` se od 3. dne sám nabízí na mapě | v Nastavení nechat, z mapy pryč. Zůstává systémová výzva (`vyzva.js`). Mění to Vojtovo T2 z 20. 12., proto napřed potvrdit přes Minii |
| Placené oblohy | v ostré verzi „Cenu teď nejde načíst“ | podle rozsahu: varianta A schovat celé, B napojit |
| Reklama | testovací ID, `isTesting: true` | v 1.0 bez reklamy: nic z AdMobu se nesmí spustit ani ptát na souhlas |
| Čínská obloha | v názvu slovo „ukázka“ | počkat na právníka, jinak v 1.0 vynechat |

## V2: projekt Xcode, pluginy, skript (jeden kód schvalovače, připravit do 5. 1.)
- `NSLocationWhenInUseUsageDescription`: hra o polohu žádá jen spínačem „Přesná poloha“ v Nastavení (`zjistiPolohu`, hra.js). Text ve 20 jazycích. Android nemá v manifestu povolení k poloze, tam spínač nejspíš také nefunguje.
- Jazyky projektu (`knownRegions` je en a Base), `InfoPlist` po jazycích, vlastní `PrivacyInfo.xcprivacy` podle skutečného obsahu ostrého sestavení.
- Bez reklamy: AdMob plugin, `GADApplicationIdentifier`, `NSUserTrackingUsageDescription` a `SKAdNetworkItems` z projektu vyndat, jinak nesedí štítek soukromí.
- Nahrávací skript: ostré sestavení a `testFlightInternalTestingOnly` vypnout jen pro ně. Zkušební noční nahrávání nechat, jak je.
- Nákupní plugin, jen když Vojta zvolí variantu s nákupy. Proto musí být rozsah známý před V2.

## V3: nákupy (jen odhad, nestavět bez Vojty)
StoreKit 2: ceny z obchodu, nákup, čekání na rodiče, vrácení peněz, obnovení a načtení po nové instalaci, přechod uložených „koupených“ oblohami ze zkušební verze (v ostré se nepočítají).
- Kód a testy: odhad půl dne až den práce Továrny. Není vybrané, jestli hotový plugin, nebo vlastní malý most ve Swiftu; plugin ověřit proti Capacitoru 9 a licenci.
- Pak nejméně dvě noční sestavení a zkouška v Sandboxu. Ta jde až po aktivní smlouvě Paid Apps a založených nákupech, potřebuje Vojtův iPhone.
- Práci nebrzdí kód, ale smlouva. Bez ní do 11. 1. je 1.0 bez nákupů.

## Co do 1.0
| Celek | Do 8. 1. | Doporučení |
|---|---|---|
| Spodní ovládání, bez dalekohledu | ano, staví se | 1.0 |
| Pět stupňů | ano, odhad do 27. 12. | 1.0 |
| První návštěva | ano, odhad do 29. 12.; Canopus má zálohu pěti souhvězdí | 1.0 |
| Kukátko | ano, odhad do 31. 12.; první se dá odložit, nic na něm nestojí | 1.0, když projde hráči |
| Otázka, znamení, horoskop | postavit by šlo, čeká na Vojtův tón a pak 18 překladů | **1.1**: pravidlo 4.3(b) Applu |
| Nákupy | kód ano, zkouška závisí na smlouvě | rozhodne Vojta |
| Reklama, plná čínská obloha | ne | 1.1 |

Zmrazení novinek 4. 1., pak jen opravy a zkouška ostrého sestavení na iPhonu. Odhady stojí na tempu z 23. a 24. 12. a na tom, že týdenní limit po resetu 26. 12. vystačí.
