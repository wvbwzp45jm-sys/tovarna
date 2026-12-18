# Zadání: Síť her (platforma)

Velikost: L, rozdělená na dvě M (viz PRIJEM-POZNAMKY.md, oddíl c) · Stav: návrh produkťáka 18. 12. 2026, čeká na B0 (kritik) a Vojtu · Repo: `~/kod/sit` (nové), `sit-sdk` jako samostatný balíček, který hry vkládají [P4]
Podklady: `~/kod/vyzkum/prilezitosti/sit-her/` (PREDAVKA.md, ROZBOR.md, KRITIK-PREDAVKA-2026-12-17*.md, KRITIK-PREDAVKA-2026-12-18.md). Převzetí schválil Vojta 18. 12. [V13]

**Značky zdroje:** [P1]–[P10] = oddíl PREDAVKA.md, [V1]–[V13] = odpověď Vojty v PREDAVKA.md, [K18] = kritik předávky 18. 12., [D14]–[D19] = odpovědi Vojty v DM 18. 12. 7:11 (ROZHODNUTI.md), [R9.x] = oddíl ROZBOR.md. Text se zdrojem je převzatý 1:1 (zkrácený, bez změny obsahu). Kde se předávka sama rozchází s pozdější odpovědí Vojty, platí odpověď Vojty a rozpor je v PRIJEM-POZNAMKY.md (b). Text bez značky je produkťák (jen odkazy a struktura, nic věcného).

## Problém
Každá naše webová hra by jinak řešila zvlášť reklamu, souhlasy, ukládání a vydání na portály. Portály (Poki, CrazyGames) zakazují odkazy ven, vlastní profil i vlastní reklamu, takže síť nejde postavit uvnitř nich. Potřebujeme společný základ, se kterým se hra postaví jednou a vydá ve třech módech: čistý pro portály, síťový pro vlastní web a nativní v **samostatných mobilních appkách** (Android, iOS), každá hra vlastní appka, propojené sdíleným SDK, profilem a označenou kartou „Další hry“, se souhlasy obchodů a reklamou AdMob. Texty ve 20 jazycích jsou součástí základu. [P1]

Vojta: „chceme Android a iOS“ [V5]; „chceme spíše síť aplikací navzájem propojených“ [V8].

## Pro koho a kdy
| Kdo | Situace | Zařízení | Jak dlouho |
|---|---|---|---|
| Továrna (vývoj her) | staví každou další hru a vydává ji na 3–4 portály | build v prohlížeči | při každé hře, ušetří odhadem 2–4 dny (O) |
| Hráč na portálu | objeví hru na CrazyGames, GameDistribution, Playgama, GameMonetize | mobil i desktop, prohlížeč | sezení 5–15 min |
| Hráč samostatné mobilní hry sítě | chvilka 1–5 min (cesta, fronta, před spaním), ikona hry na ploše, offline; přes „Další hry“ najde sourozence a přenese profil | Android i iOS zároveň [D15] | sezení 1–5 min, opakovaně |
| Hráč na vlastním webu sítě | přijde přes vyhledávání, sdílený odkaz nebo itch.io, vrací se přes PWA | mobil i desktop | sezení 5–15 min, opakovaně |
[P2] · Vlastní web je odložený [V1], řádek zůstává jen jako budoucí uživatel.

## Hlavní úkoly (podle četnosti)
1. **Vývojář napojí hru** (čistý Canvas/JS) na `sit-sdk` jedním rozhraním: `ads.show(typ)` vrací Promise (zhlédnuto / přeskočeno / nedostupné; hra je během reklamy pozastavená a ztlumená), `consent`, `user` (na CrazyGames jejich účet a `userId`, jinde host), `save/load` (lokálně; na portálu s cloud-save přes jeho modul), `promo.list()` (jen v síť mode), `analytics.event()`. Adaptér (`platform` = portál / web / native) dosadí SDK konkrétního portálu, na mobilu AdMob + UMP (souhlasy EHP) + ATT (iOS). Všechny texty přes i18n (top 20 jazyků od začátku, kontrola délek a písem). [P3.1, V4]
2. **Build vyjede ve třech módech** (konfigurace při běhu): **portal** (bez odkazů ven, bez vlastního loginu a sběru údajů, bez vlastní reklamy a nákupů, reklama jen přes SDK portálu), **síť** (vlastní web) a **native** (Capacitor obal, jedna hra = jedna appka s vlastním jménem, ikonou a listingem, bez odkazů na portály, reklama AdMob, označená karta „Další hry“ jako doplněk, ne katalog; profil a postup mezi appkami přes kód/QR, na Androidu podpisový ContentProvider, na iOS Keychain skupina / App Group; žádné odměny za instalaci jiné appky). [P3.2]
3. **Hráč na vlastním webu** projde katalog her, hraje, uvidí kartu „další hry“, souhlas řeší certifikovaný CMP. [P3.3] *(odloženo s webem [V1])*
4. **Výzkum a Vydavatelství čtou anonymní analytiku** (sezení na hru, podíl hráčů, kteří spustí druhou hru). [P3.4] Nástroj analytiky vybere Továrna, podmínka: bez cookies a osobních údajů. [P10]

## V rozsahu
**Část 1 · MVP-1: `sit-sdk` + portály (M, 5–8 týdnů, O)** [P4]
- `sit-sdk` + adaptéry pro CrazyGames, GameDistribution, GameMonetize; portal/síť mode jako **konfigurace při běhu** (podle domény/parametru), jeden build, aby GameDistribution dostal stejný build jako ostatní; kontrolní seznam podmínek portálů (ROZBOR oddíl 2).
- **První krok (1–2 dny):** rozhodnout, zda adaptéry psát sami, nebo pod `sit-sdk` použít Playgama Bridge (~20 portálů; neověřeno chování na vlastním webu). Když Bridge stačí, MVP-1 se zkrátí.
- Mód `web` v sdk jen jako rozhraní, bez implementace (MVP-0 web odložen [V1]).
- i18n top 20 jazyků v základu, texty mimo kód [V4].

**Část 2 · mobilní síť Android + iOS (M na horní hranici, ~6–8 týdnů pro 2 appky na obou platformách včetně kola review Apple, O)** [P4, V8, V11, D15]
Odhad: jádro 3–4 týdny (s ATT), na appku ~2,5 dne (1,5 Android + 1 iOS), iOS review a opravy 2–3 týdny [R9.6, R8.5]; 14 dní testu Google běží souběžně.
- Sdílené jádro: Capacitor šablona, adaptér `native` (AdMob + UMP + ATT na iOS), označená karta „Další hry“ (statický JSON v binárce, AdMob house ads jen jako doplněk), přenos profilu kód/QR + podpisový provider (Android) a Keychain skupina / App Group (iOS), i18n top 20, privacy, Data safety a App Privacy štítky jednou pro všechny (3–4 týdny). [P3.2, P4]
- **Start: 2 appky** [V11], každá jiný žánr, vlastní jméno, ikona, grafika, ≥ 10–15 min obsahu; podání s odstupem 2–4 týdny; ~2,5 dne práce na appku.
- **Před první appkou rozhodnout:** podpisový klíč (Play App Signing; podpisový provider vyžaduje u všech appek stejný klíč), app-ads.txt a zásady soukromí na Firebase `*.web.app` (`pages.dev` nestačí), měření organických vs. promo instalací (Play Install Referrer, parametry kampaně) a D1/D7 (Play Console). Před výběrem her přečíst pravidla Google o minimální funkčnosti a webview a udělat audit klíčových slov v Play pro 2 vybrané žánry. [P4, K18]
- Uzavřený test 12 testerů × 14 dní **paralelně pro všechny appky se stejnými lidmi**; testery zajišťuje Vojta [V10], Továrna ani Výzkum nikoho neoslovují. [P4]
- **iOS hned spolu s Androidem** [D15]. Závislosti:
  - Apple Developer Program 99 $/rok: založí a zaplatí Vojta [V9];
  - Xcode na Macu: instaluje Vojta z App Store (přihlášení Apple ID) nebo krok pro správce přes `~/minie/sprava/`, ne Továrna;
  - podpisové certifikáty a profily z Apple účtu, soukromý klíč na Macu mimo git, záloha ve správci hesel (jako u Androidu [D16]);
  - zkoušení přes TestFlight místo 12 testerů × 14 dní (pravidlo 12 × 14 je jen Google); pozvánky testerům posílá Vojta;
  - App Store review: první podání může skončit odmítnutím 4.2/4.3, podání appek s odstupem [P4, P8];
  - ATT (souhlas se sledováním) a privacy manifest (PrivacyInfo, včetně SDK AdMob) v jádru; IDFV smí sloužit k analytice mezi vlastními appkami bez ATT [P4].
- Reklama jen AdMob (výplata od 100 $), mediace až s provozem. [P4]
- **Měření 3 měsíce od vydání první appky** (dřív brána): organické instalace na appku a měsíc (cíl ≥ 120, H9) se měří a hlásí, ale **další appky nezastavuje**. Síť roste postupně dál, appky zůstávají i při slabých číslech a navzájem se propagují (karta „Další hry“) [D15]. Sady her v jedné appce ani hub ne [V12]. Každá appka dál jako samostatný kvalitní produkt, nikdy dvě podobné najednou [P8].
- Věkové hodnocení 13+, mimo Families/dětské kategorie. [P4]

**Pořadí a pilot:** portály (MVP-1) i mobilní síť zároveň, nečekat [V13]. Hra první, sdk kolem ní; nestavět žádné API, které pilot nepoužije [P4]. **První hra sítě je Hvězdárna** (zakázka zvlášť, `~/kod/vyzkum/prilezitosti/idle-s-novym-pravidlem/`) [V13]. Druhou hru pro mobil vybere Výzkum podle auditu klíčových slov; mezitím Továrna staví jádro a Hvězdárnu jako appku 1 [D14].

**Pojistka souběhu (kritik B0):** rozhraní `sit-sdk` z kroku 1 se před souběhem M1 a M2 zmrazí (změna jen se zápisem do ROZHODNUTI.md) a jádro M2 se ověří na testovací mini hře, ne až na Hvězdárně, aby zpoždění Hvězdárny nezastavilo obě části.

**Platforma:** webové hry (HTML5/Canvas) + Capacitor obal pro Android a iOS, bez serveru; statický hosting. [P4]

## Cíl (měřitelný)
- První hra postavená na `sit-sdk` vyjde na **≥ 3 portály z jednoho kódu**; každá další hra napojená na sdk za **≤ 1 den**. [P7]
- První appka 3 měsíce od vydání **≥ 120 organických instalací za měsíc** (H9) [P7]; od 18. 12. měřítko, ne podmínka dalších appek [D15].
- H10: appka drží ≥ 2,5 aktivního dne na instalaci (D1 ≥ 22 %, D7 ≥ 3,5 %). H12: další appka stojí Továrnu ≤ 2,5 dne [P7]; když ne, hlásí se Vojtovi, appky se nezastavují [D15].

**Kritéria přijetí stavby** (PRIJEM-POZNAMKY a2, kritik B0):
- **M1 hotové:** pilot běží v portal i síť módu z jednoho buildu; prošel testovacími nástroji/QA 3 portálů (CrazyGames, GameDistribution, GameMonetize); `ads.show()` vrací 3 stavy (zhlédnuto / přeskočeno / nedostupné) a hru během reklamy pozastaví a ztlumí; 20 jazyků bez přetečení na 320 × 568.
- **M2 hotové:** 2 appky na obou platformách: podepsané AAB v uzavřeném testu Google a buildy v TestFlightu; souhlas UMP, na iOS ATT, testovací reklamy AdMob fungují; privacy manifest projde kontrolou při nahrání do App Store Connect; přenos profilu kódem/QR mezi oběma appkami ověřený na skutečném Androidu i iPhonu (PB2), automatický přenos providerem (Android) a Keychain/App Group (iOS) na téže zařízení.
- Vydání na portály, do produkce Google Play a podání do App Store review závisí na Vojtových účtech a schválení obchodů, do přijetí stavby se nepočítá.

**Ukončit / omezit, když** [P7]:
- portály vyplácejí < 0,5 $ na 1 000 hraní (H2) → přepočítat ekonomiku her;
- medián her < 5 tis. hraní měsíčně přes portály (H3) → přepočítat, zda síť dává smysl;
- napojení třetí hry na `sit-sdk` trvá > 2 dny → zastavit rozvoj sdk a vydávat přes Playgama Bridge;
- **Mobil podle odpovědi 2 z 18. 12. [D15]:** H9 (instalace), H10 (retence), H6 (ARPDAU < 0,5 centu při ≥ 50 DAU, cíl ≥ 0,8) a H12 se měří a hlásí Vojtovi ve 3. měsíci, ale appky ani iOS neruší a síť neomezují (původně P7: < 60 → vizitka, iOS se nestaví);
- H11 zůstává jako pojistka účtu: varování nebo strike od Googlu, nebo dvojí odmítnutí Apple review → zastavit nová podání a rozhodne Vojta (strike se počítá na účet a může vzít všechny appky [P8]);
- H8: produkce Google > 6 týdnů od začátku testu → přehodnotit účet. [P7]
- Web (až bude): H1 ≥ 300 sezení na hru; po 6 měsících < 100 → jen vizitka, mezikontrola ve 3. měsíci < 50; H4 < 5 % hráčů spustí druhou hru.

## Peníze a účty
- Účty pro AdSense, portály a výplaty zakládá a spravuje **Vojta** [V2]. Apple Developer 99 $/rok a Google Play 25 $ platí a účty zakládá **Vojta**, až přijde řada [V9]. Google Play: **osobní účet** [V6].
- Provoz MVP 0 $/měs. (bez domény, statický hosting zdarma). [P6]
- Pravidlo 1 Minie: Továrna ani Minie nic neplatí a nezakládají účty. Co z toho ještě není pokryté, je v PRIJEM-POZNAMKY.md (a).

## Právo a soukromí
- CMP s TCF je pro personalizované reklamy v EHP/UK/CH povinný; věk souhlasu 13–16 podle země; COPPA. [P8]
- Právní kontrolu GDPR/COPPA udělá **Vojta s pomocí Minie, před zapnutím reklam v EHP** [V3]; platí i pro appky [P8].
- Zásady soukromí a app-ads.txt na Firebase `*.web.app`, dokud nebude doména. [P4]
- Obsah necílený na děti, 13+. [P4]

## Mimo rozsah
- MVP-0 vlastní web sítě, doména, AdSense, H5 Games Ads, GameMonetize „90 % při vlastním hostingu“: až s doménou [P4, V1].
- Hub „Sada her“, ani jako záloha [V12].
- Účty, e-mail, sdílený profil přes server a cloud-save mimo portály, nákupy, AppLixir, Poki [P4, V5], obsah cílený na děti [P4].
- Stavba samotných her (Hvězdárna je zakázka zvlášť [V13]).

## Rizika
- **Ekonomika:** výhled P6 počítal iOS s pozdějším startem; start iOS hned [D15] ho mění, přepočet nedělá Továrna (Výzkum). Mobil je ve středu v roce 1 na nule a vydělávat začne v roce 2; výplata AdMob je od 100 $, takže první přijde nejspíš v roce 2. Síť se nevyplácí síťovým efektem (křížová propagace ~2,5 % instalací), ale levným vydáním každé další hry; slabé příjmy v prvním roce samy nejsou neúspěch. Web (až bude) má mezikontrolu ve 3. měsíci (< 50 sezení na hru). [P4, P6, P7]
- **Nejrizikovější H9:** kolik hráčů přijde bez placené reklamy; žádný důkaz zatím. Střed předpovědi 110 instalací na appku je pod bránou 120, 2 appky se vyplatí až od ~170. [P4, P8]
- Strike na účtu Google se počítá na účet, víc strike může zrušit všechny appky → nikdy nepodávat dvě podobné appky najednou. Apple 4.3 porovnává binárku, metadata a koncept. Karta „Další hry“ musí být označená jako promo. [P8]
- Google pravidla o webview a minimální funkčnosti pro Capacitor neověřená (riziko „webview spam“). [P8]
- Podmínky portálů se mění; podíl CrazyGames neznámý; CrazyGames Basic Launch 7–21 dní bez reklam; část GameMonetize jen exkluzivně. [P6, P8]
- Lokalizace 160 listingů bez rodilých mluvčích: klíčová slova po jazycích jsou největší trvalá práce. Trvale ~1 den ročně na appku na cílovou verzi API. [P4, P8]
- Přenos profilu App Groups/Keychain a Install Referrer popsány ze znalosti, ověřit při stavbě. [P8]

## Co nevíme
- Organické instalace malé hry bez reklamy (H9). [P8]
- eCPM jen od prodejců, po zemích se liší ~4×; ATT souhlas 35–38 %. [P8]
- Zda je anonymní ID osobní údaj (právník). [P8]
- Jak Apple posoudí Capacitor hry. [P8]
- Zda se 12 × 14 počítá po appkách a platí i pro další vlnu. [R9.8]
- DSA/trader údaje na Google Play (nečteno [R9.8]); zveřejnění jména a adresy Vojta přijal předem [D17].
- Druhá hra pro mobilní start (vybere Výzkum [D14]).
- Jak Apple posoudí dvě appky stejné sítě podané krátce po sobě (4.3). [P8]

## Otázky pro Vojtu
Otázky 1–5 z příjmu Vojta zodpověděl v DM 18. 12. 7:11: 1a, 2 jinak (síť dál, iOS hned), 3a, 4b, 5a; viz ROZHODNUTI.md 14–19. Otevřená je jen otázka schválení zadání se změnami (PRIJEM-POZNAMKY, „Zpráva pro Vojtu 2“).

## Brána B0 (kritik)
<jak naloženo doplní vedoucí>

### Kritik B0 (18. 12., čistý kontext)
**Shrnutí:** L se staví jako M1 (sdk + portály) a M2 (Android, 2 appky) souběžně, Hvězdárna pilotem obou, hub vyřazen.
1. **Odpovědi 1–13 jsou věrně**, bez posunu. Jediná nejistota: V13 „mobily hned“ ZADANI čte jako jen Android, iOS dál až po H9/H6 (V7, P4). Množné číslo může znamenat i iOS → když to nepotvrdí Vojta, M2 může mít špatný rozsah.
2. **Ztratilo se:** a) větev brány 60–120 „další hry do appek jako sady“ (P4, ROZBOR ř. 703) zmizela beze stopy; je to hub v malém, V12 ji nejspíš ruší, ale patří do PRIJEM b) a do otázky 2; b) ekonomika z P6: mobil je ve středu v roce 1 na nule, první výplata AdMob až v roce 2, síť se vyplácí levným vydáním, ne síťovým efektem → když chybí, bude se M3 číst jako neúspěch; jeden řádek do Rizik; c) mezikontrola webu ve 3. měsíci < 50 (drobnost, web odložen).
3. **Přibylo:** nic věcného; „stavba her mimo rozsah“ a body [R9.8] v Co nevíme jsou podložené.
4. **Odchylky PRIJEM b):** 1 (hub, V12) a 2 (mobil hned, V13) jsou doslova Vojtovy odpovědi. 3 (profil) není výklad: „MVP-2“ v P4 je ROZBOR ř. 90 = profil přes server a cloud-save; přenos kód/QR je v P1, P3.2 a MVP-2m. Vojta ho potvrzovat nemusí.
5. **Otázky d):** 5, všechny jedním písmenem. Otázka 2 je skoro zbytečná: její a) už stojí v Cíli (H9 < 60) a rozhoduje se až za 3+ měsíce. Přepsat na „slabá brána a iOS“: a) < 60 vizitka, 60–120 jen třetí appka bez sad, iOS až po H9/H6 *(doporučuji)* b) jinak. Pokryje 2a i nejistotu z bodu 1, počet zůstane 5.
6. **M1/M2 je rozumné.** Slabina: Hvězdárna je pilot M1 i appka 1 M2 a sama je zakázka zvlášť → když se zpozdí, stojí obě M. Pojistka: rozhraní sdk z kroku 1 zmrazit před souběhem a jádro M2 ověřit na testovací mini hře. Kritéria přijetí M1/M2 (PRIJEM a2) dopsat do ZADANI před stavbou.

**Verdikt: pustit s úpravou** (2a do PRIJEM b) a otázky 2, 2b do Rizik, přepsat otázku 2, kritéria přijetí do ZADANI).
