# Mirasky 1.0: nákupy, reklama a projekt Xcode (24. 12. 2026)

Vojta 24. 12. přes Minii: „Nákupy i reklamu tam chci, uživatel si musí od startu zvykat, že tam reklama je.“ „Nechme jen v nastavení.“ (Jak se ti hraje?) „Čínu a Vietnam vyhoď z první vlny.“ Doplňuje `vydani-1-0.md`, kde se liší, platí tohle. Zdroj kroků: `~/kod/studio/produkty/hvezdarna/KROKY-APPLE.md` C1 až C5, R1 až R12.

## Meze
- Žádné účty, smlouvy, klíče, skutečná ID reklam ani platby. Reklama jen s testovacími ID Googlu. Nic nestahovat ani neinstalovat (žádný nový balíček z npm nebo SPM). Žádný xcodebuild, simulátor ani gradle.
- Projekt, pluginy a nahrávací skript jen připravit v pracovní kopii. Noční nahrávání hlídá otisk projektu, změna v hlavním repu by ho zastavila. Do hlavního repa až po schválení.
- `~/kod/sit/sdk` neměnit.

## 1. Hra (commity, které jdou do hlavního repa hned)
- **Nákupy:** jedno rozhraní obchodu v líném modulu, dvě provedení: zkušební (dnešní atrapa, jen debug) a StoreKit (ostré). Stavy: načítá se cena, cena z obchodu, kupuje se, zrušeno, čeká na schválení rodičem, hotovo, chyba, vrácené peníze. Koupené se ukládá až po ověřeném nákupu, po nové instalaci se načte samo, Obnovit nákupy jen po klepnutí. Cena v ostré verzi jen z obchodu, nikdy z indexu. Když ceny nejdou načíst, balíček jde vyzkoušet, koupit ne, a hra to řekne jednou větou.
- Po vrácení peněz oblohu zavřít, postup na ní nechat uložený.
- Produkty podle tabulky C4. `svet-1` a Celé nebe v 1.0 neprodávat ani neukazovat (Celé nebe obsahuje svet-1).
- **Reklama:** jen dobrovolná „Jasná noc“ a dohodnuté místo 320 × 50 na kartě souhvězdí (Vojta 20. a 21. 12.). Žádná vynucená. První návštěva bez reklamy, bez dialogů a bez žádosti o souhlas.
- **Nabídka vidět od začátku:** v první návštěvě na výsledku tichý řádek, že od příští návštěvy jde světlo zdvojnásobit krátkou reklamou. Bez tlačítka, jednou za výsledek celého souhvězdí, ve 20 jazycích. Čeká na potvrzení Minie, commitnout zvlášť.
- Ostrá ID reklam z jednoho konfiguračního místa; dokud tam nejsou, ostré sestavení reklamu nenabídne a neukáže testovací. Test.
- **„Jak se ti hraje?“** pryč z výběru „Kam teď?“, zůstává v Nastavení.
- Texty obchodu podle platformy: na iOS nikde Google Play, na Androidu nikde App Store.
- **Ostré sestavení** (`MIRASKY_RELEASE=1`): Developer, zkušební obchod, `vzor-test`, `svet-ukazka` a ladicí hlášky v něm vůbec nejsou, ani po sedmi klepnutích. Test projde soubory sestavení. Uložení ze zkušební verze v něm nespadne a nic neodemkne.

## 2. Projekt Xcode, most a skript (samostatná větev kopie, do hlavního repa až po schválení)
- Malý vlastní most pro StoreKit 2 ve Swiftu (produkty, nákup, ověření podpisu transakce, `Transaction.updates`, `currentEntitlements`, `AppStore.sync()`), vzorem je `KartaReklamaPlugin` v `CapacitorView.swift`. Bez cizí knihovny.
- `NSLocationWhenInUseUsageDescription` a `NSUserTrackingUsageDescription` konkrétní větou ve 20 jazycích (`InfoPlist` po jazycích), jazyky v `knownRegions`.
- Vlastní `PrivacyInfo.xcprivacy` podle skutečného obsahu, vyjmenovat, z čeho každá položka plyne.
- `SKAdNetworkItems`: dnešní seznam ověřit podle dokumentace Googlu, kterou už máme na disku; co nejde ověřit, zapsat jako otevřené.
- Nahrávací skript: návrh v pracovní kopii vedle dnešního, ostré sestavení jako nový režim, dnešní noční režim beze změny chování. Nové otisky projektu.
- Soubor pro StoreKit testování v Xcode (`.storekit`) s produkty, ať jde nákup zkusit bez účtu.
- Žádost pro schvalovač jen jako návrh `schvaleni-navrh.txt` v kopii. Odešle ji hlavní Továrna.

## Hotovo
Testy ke každé odrážce, hra bez spadlého stavu při každé odpovědi obchodu (falešný most). Zpráva: co je ověřené falešným mostem, co jen přečtené v kódu a co půjde ověřit až na iPhonu.
