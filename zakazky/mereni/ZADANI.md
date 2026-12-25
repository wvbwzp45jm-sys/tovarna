# Měření přes Firebase: společná funkce platformy (24. 12. 2026)

Vojta: „Chci měřit vše co jde, abys to mohl zkoumat, ab testovat a řešit všexhno kolem toho“, na návrh Firebase se souhlasem hráče: „Ano připrav“. Zadání od Minie (24. 12.).

## Co má být
1. Google Analytics for Firebase, Crashlytics, Remote Config, A/B testy; iPhone i Android, stejně v Miraskách i Mapemu, za přepínačem `MERENI` (výchozí false).
2. Bez výslovného Ano se SDK nespustí a nic neodejde. Vypnout jde kdykoli v Nastavení a tím měření přestane. Nesmí následovat dvě podobné otázky po sobě (reklamy). Vzhled s Designem, snímek variant Minii.
3. Bez reklamního identifikátoru, jména, polohy, data narození a volného textu. `analytika.js` v sit-sdk je jediné místo, odkud se posílá.
4. Varianta A/B se přidělí jednou a drží. Bez sítě a bez souhlasu výchozí. Hra při startu na server nečeká.
5. Developer: poslední události, stav souhlasu, ruční přepnutí varianty.
6. PLATFORMA.md a tabulka, kde jsme.

## Hranice
- Účty zakládá Vojta, konfigurační soubory nejsou: zástupné hodnoty, testy bez sítě.
- Nativní soubory a balíčky = nová žádost schvalovači. Mapemo spojit s větví `nativni` (jeden kód).
- Termín 3. 1. neplatí (Vojta 25. 12.: termín vydání nebrzdí nové funkce). Do Mirasek jde, jakmile je účet, výběr otázky a kód, a vše je ověřené. Vydání se na to nečeká. Přednost mají chyby z Vojtova hraní.
- Seznam událostí a prvních testů dodá Vydavatelství.
- Nic nestahovat bez svolení (balíčky Firebase), žádný xcodebuild ani gradle mimo noc.

## Zjištěno v kódu 24. 12.
- **Mirasky** analytiku ze sit-sdk už volají (`hra/hra.js`, `an()`), 10 událostí, fronta 500 v zařízení, odesílání napevno vypnuté.
- **Mapemo sit-sdk nepoužívá** (spouští AdMob při startu, přebírá Zpět). `src/analytika.js` ale nic neimportuje, jde převzít samotný soubor při sestavení, beze změny a bez zbytku SDK.
- **Chyba k opravě:** `stavSouhlasu()` v analytika.js odvozuje souhlas s měřením ze souhlasu s reklamou (UMP). Měření potřebuje vlastní souhlas, s výchozím „ne“.
- sit-sdk se mění jen se souhlasem Minie: změna v klonu na vlastní větvi, sloučit až po jejím OK.
- PrivacyInfo.xcprivacy v obou hrách dnes tvrdí, že se nic nesbírá; spolu s měřením se mění i štítky v obchodech a zásady soukromí.

## Návrh pořadí otázek
Otázka na měření na konci první návštěvy. Okno Googlu o reklamách až těsně před první reklamou, ta je v obou hrách nejdřív od druhé návštěvy. Hráč tak nedostane dvě otázky po sobě. Události před souhlasem se zpětně neposílají.

## Otázka na souhlas (Design, 24. 12.)
Tři varianty, obrázek `~/minie/data/hlaseni/otazka-mereni.jpg`, maketa mapemo-vzhled/souhlas.js (minie f8e5116), doporučuje list zdola. Vybírá Vojta přes Minii.
- Ne a Ano dvě stejná `.tlacitko`, žádné `.hlavni`; klepnutí mimo, stažení a Zpět = Ne.
- Ptát se na konci první návštěvy, až po návratu na úvodní obrazovku. Nastavení: `.spinac` „Měření hry“ v Aplikaci, výchozí vypnuto.
- **Před spuštěním ověřit:** věta o poloze (Google odvozuje zemi z IP?) a hráči pod věkem souhlasu (Česko 15, jinde až 16).

## Závěry z rešerše (FIREBASE.md, 24. 12.)
- **Vlastní most ve Swiftu a Kotlinu.** Moduly @capacitor-firebase volají `FirebaseApp.configure()` hned při načtení, to porušuje souhlas. `FirebaseApp` spustit až po Ano, z hodnot v kódu, ne samo z plistu. Android: vypnout FirebaseInitProvider.
- **Vlastní otázka**, ne okno UMP. Souhlas s reklamou není souhlas s měřením.
- **Poloha:** věta „Polohu neposíláme“ není pravda, Google z IP odvodí zemi a oblast a zemi vypnout nejde. Text: „Pro statistiky neposíláme tvou přesnou polohu. Google z IP adresy odhadne jen zemi a oblast.“ Platí jen s vypnutou podrobnou polohou v GA4.
- **Věk:** hranice v EU 13 až 16 (Česko 15). Právní nejistota. Návrh Továrny: žádný dotaz na rok narození, tlačítko „Ano, je mi aspoň 16“; kdo neodpoví Ano, neměří se. Rozhoduje Vojta.
- **Velikost:** oficiální čísla nejsou, odhad iPhone +3 až 8 MB, Android +1 až 3 MB. Změřit před a po.
- **Do 3. 1.** jen s konfiguračními soubory do 28. 12. a zkouškou na telefonu. Pády z první hry před souhlasem se nezaznamenají.
- **Konzole (Vojta):** projekt Firebase, čtyři appky, GA4, vypnout podrobnou polohu, Google signals, sdílení dat a propojení s reklamami, zapnout Crashlytics a Remote Config; štítky v obchodech a zásady soukromí.
- Síťový záznam na čisté instalaci je podmínka vydání: před souhlasem nesmí odejít nic do Firebase.

## Události a testy (Vydavatelství, 24. 12.)
**`~/kod/studio/MERENI.md`** platí pro názvy událostí, hodnoty a A/B testy obou her.
- Místo otázky má dvě možnosti, připravit obě: hned po první povedené kresbě (návrh Vydavatelství: jinak v datech chybí, kdo odejde dřív), nebo na konci první návštěvy. Vybírá Vojta přes Minii.
- Sběr úplně vypnout v Info.plist a manifestu, zapnout až po Ano (nejen režim souhlasu). Totéž Remote Config a Crashlytics.
- Vlastní událost se nesmí jmenovat ad_reward, ad_impression, ad_click, in_app_purchase, screen_view ani error; proto ad_done, buy_done.
- Mirasky se v první návštěvě ptají i na upozornění: nesmí jít obě otázky po sobě.
- Nastavitelné kvůli testům: Mirasky pomoc.cekani, ceny.sekce; Mapemo DAVKA, UMI, výběr další země. Varianta se mění, jen když dorazila dřív, než hráč testované místo uviděl (test_seen).
- **Mapemo: měření zůstává vypnuté i pro test,** dokud Vydavatelství neprověří pravidla pro děti. Může přibýt otázka na věk, nebo se měření v Mapemu nepovolí.
- **Text otázky (Design, minie 07051ea):** souhlas.js, česky i anglicky, tlačítko „Ano, je mi aspoň 16“, ověřeno na 320 px s písmem 200 %. Náhodné číslo instalace patří do zásad soukromí. Vypínač v Nastavení má popis „Jen od 16 let…“. Věta o reklamním identifikátoru musí platit jen pro měření, reklamy ho mohou používat podle okna Googlu.

## Změna 24. 12. večer: Mapemo bez Firebase
- Do Mapema se měření nestaví, ani vypnuté, dokud nerozhodne Vojta (Vydavatelství doporučuje první vydání úplně bez něj; hrají školáci). Nahrazuje dřívější věty o Mapemu výš.
- Měření se staví jen pro Mirasky: klon `~/kod/mirasky-mereni`, větev `mereni`, MERENI = false. Texty, štítky a podmínky: `~/kod/studio/SOUKROMI-MERENI.md`.
- Texty otázky jsou teď dva (Design a Vydavatelství), vybrat jeden. Shodují se na hranici 16 let.
- Stejná otázka platí i pro **reklamu v Mapemu**: pravidla Apple a Google pro dětské hry se týkají i AdMobu. Zeptat se Vydavatelství a Vojty, než se nativní verze Mapema pustí ke schválení.
- **Poloha ověřená** (support.google.com/analytics/answer/12017362): po vypnutí podrobné polohy zmizí město, souřadnice a model telefonu; země a oblast v seznamu odstraněných nejsou, proto text přiznává obojí. Volbu vypnout ve všech regionech před spuštěním. Vypínač: „Pomáhat zlepšovat hru“ (Design, minie 30aa3f2).
- **Pokusy Mirasky 1.1 (Vydavatelství):** pořadí v „Kam teď?“, čas otázky na upozornění, věta u Dobrou noc, pořadí na kartě. Jen vzhled, text a pořadí, nikdy obtížnost ani ekonomika.
- **Konečný návrh znění** (minie d2cbc4f, souhlas.js; čeká na Vojtu): vypínač „Měření hry“ / "Game stats". Místo: a) na úvodu po „Dnes hotovo“, b) po prvním celém souhvězdí.

## Stav 24. 12. večer
- Mirasky: větev `mereni` `111d5c8` v ~/kod/mirasky-mereni, MERENI = false, 653 testů. Skutečný Firebase chybí (balíčky, konfigurace), Swift jen syntaxe, Kotlin nepřeložený. Rezerva hra.js se zapnutým měřením je jen 136 B.
- Oprava velikosti startu `c89c689` je v hlavní větvi Mirasek (jde do 1.0).
- Chybí: Vojtův výběr (podoba, chvíle, věk), projekt Firebase, balíčky (nové schválení), 18 jazyků otázky, síťový záznam, telefon.
