# Co je potřeba od Vojty: Síť her

Produkťák · 18. 12. 2026. Továrna ani Minie nic nezakládají, neregistrují ani neplatí (Pravidlo 1). Pořadí je takové, aby stavba nečekala: do týdne 2 stačí mock a testovací reklamy, účty jsou potřeba až na zkoušku v QA portálů, na skutečné souhlasy a na podepsané buildy. T = týden od začátku stavby.

| # | Co | Proč a co odblokuje | Nejpozději | Čekání navíc | Poznámka |
|---|---|---|---|---|---|
| 1 | **Xcode z App Store** pod tvým Apple ID (+ simulátory iOS) | build a simulátor iOS pro jádro M2 | T1 | stažení ~10+ GB, první spuštění | na Macu dnes jen Command Line Tools |
| 2 | **OK k instalaci Android Studia / SDK a JDK** (skript v `~/minie/sprava/` připraví Továrna, spustíš ty) | build a emulátor Androidu | T1 | ~1 h | Android SDK na Macu není; bez účtu |
| 3 | **CrazyGames developer účet** | nahrát pilot do jejich QA nástroje, ověřit SDK, detekci a reklamu (riziko 1 v ROZHRANI) | T2 | minuty | zdarma, nic se tím nevydává |
| 4 | **GameDistribution a GameMonetize účty** | ověřit dynamické načtení SDK v jejich QA a `gameId` pro test; u GD zapnout rewarded | T2–T3 | GD QA až 3 týdny při vydání | zdarma; výplatní a daňové údaje až později (#12) |
| 5 | **Google Play Console, osobní** (25 $) | ověření totožnosti a zařízení trvá dny; bez něj žádný uzavřený test | T3 | dny (ověření) | jméno a adresa se zveřejní (bereš, D17) |
| 6 | **AdMob účet** | GDPR zpráva UMP v „Privacy & messaging“ (bez ní formulář souhlasu nejde vyzkoušet), ID appek pro buildy | T3 | 1 den | testovací reklamy jdou bez účtu; platební profil až #12 |
| 7 | **Firebase projekt** (Hosting `*.web.app`) | zásady soukromí a `app-ads.txt`; URL zásad chce Play i App Store už pro test | T4 | minuty | zdarma; text zásad připraví Továrna, zveřejníš ty |
| 8 | **Apple Developer Program, jednotlivec** (99 $/rok) | App Group, podpis, test na iPhonu, TestFlight | T4 | 1–2 dny schválení | dřív, když chceš X1 na iPhonu hned |
| 9 | **12 testerů s Androidem** (Google účty, e-maily do seznamu) | uzavřený test 14 dní pro obě appky najednou | seznam T4, start s 1. podepsaným AAB (~T5–T6) | 14 dní nepřetržitě | kdo odejde, počítadlo mu běží znovu |
| 10 | **Záloha podpisových klíčů** do správce hesel | upload klíč Androidu a certifikát iOS vytvoří Továrna na Macu mimo git (D16) | při 1. podepsaném buildu (~T5) | minuty | bez zálohy nejde appka aktualizovat |
| 11 | **Testeři TestFlight** (pár Apple ID) a **vaše telefony** pro Z3 (Android i iPhone) | test na skutečných zařízeních (PB2, kritérium M2) | 1. build iOS (~T5–T6) | — | pozvánky posíláš ty |
| 12 | **Platební a daňové profily** (AdMob, CrazyGames, GD, GM: banka, W-8BEN) | až výplaty, stavbu neblokuje | před ostrým vydáním | dny | jen ty, trezor |
| 13 | **Právní kontrola GDPR/COPPA** s Minie | před ostrým vydáním (D18) | před produkcí | — | uzavřený test jen se zkušební reklamou |

**Kritická cesta mobilu:** #5 a #8 → podepsaný build → #9 (14 dní) → žádost o produkci (≤ 7 dní) a App Review. Když #5 nebo #8 sklouzne za T4, posouvá se vydání o stejnou dobu; stavba ne.

**Jedna otázka mimo účty (k rozhodnutí vedoucí, případně Vojtovi):** podmínka P10 „analytika bez cookies a osobních údajů“ vylučuje Firebase Analytics; Hvězdárna chce měřit sezení a mechaniky. Doporučení: v MVP jen konzole obchodů a testy, vrátit se po právní kontrole (OBSAH 4.4).
