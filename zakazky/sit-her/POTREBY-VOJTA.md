# Co je potřeba od Vojty: Síť her

Produkťák · 18. 12. 2026, upraveno po kritikovi F1. Továrna ani Minie nic nezakládají, neregistrují ani neplatí (Pravidlo 1). Pořadí je takové, aby stavba nečekala: do týdne 2 stačí mock, testovací mini hra (V0) a testovací reklamy; účty jsou potřeba na App Group v iPhonu, zkoušku v QA portálů, skutečné souhlasy a podepsané buildy. T = týden od začátku stavby.

| # | Co | Proč a co odblokuje | Nejpozději | Čekání navíc | Poznámka |
|---|---|---|---|---|---|
| 1 | **Xcode z App Store** pod tvým Apple ID (+ simulátory iOS) | build a simulátor iOS pro jádro M2 | T1 | stažení ~10+ GB | na Macu dnes jen Command Line Tools |
| 2 | **OK, ať Továrna nainstaluje JDK a Android command-line tools** do uživatele `hub` | build a emulátor Androidu | T1 | ~1 h | bez sudo a bez účtu, stačí tvoje OK |
| 3 | **Apple Developer Program, jednotlivec** (99 $/rok) | App Group (X1 na iPhonu), podpis, test na iPhonu, TestFlight | T2 | 1–2 dny schválení | bez něj iOS část jádra M2 stojí na simulátoru bez App Group |
| 4 | **CrazyGames developer účet** | nahrát pilot do jejich QA nástroje, ověřit SDK, detekci a reklamu (ROZHRANI, riziko 1) | T2 | minuty | zdarma, nic se tím nevydává |
| 5 | **GameDistribution a GameMonetize účty** | ověřit dynamické načtení SDK v jejich QA a `gameId` pro test; u GD zapnout rewarded | T2–T3 | GD QA až 3 týdny při vydání | zdarma; výplatní údaje až #12 |
| 6 | **Google Play Console, osobní** (25 $) | ověření totožnosti a zařízení trvá dny; bez něj žádný uzavřený test | T3 | dny (ověření) | jméno a adresa se zveřejní (bereš, D17) |
| 7 | **AdMob účet** | GDPR zpráva UMP v „Privacy & messaging“ (bez ní formulář souhlasu nejde vyzkoušet), ID appek pro buildy | T3 | 1 den | testovací reklamy jdou bez účtu; platební profil až #12 |
| 8 | **Firebase projekt** (Hosting `*.web.app`) | zásady soukromí a `app-ads.txt`; URL zásad chce Play i App Store už pro test | T4 | minuty | text zásad připraví Továrna, zveřejníš ty |
| 9 | **12 testerů s Androidem** (Google účty, e-maily do seznamu) | uzavřený test **Hvězdárny hned s jejím prvním podepsaným AAB**, nečeká se na appku 2 (tu Výzkum teprve vybírá); 14 dní se počítá po appkách, appka 2 pak se stejnými lidmi | seznam T4, start s 1. AAB Hvězdárny (~T5–T6) | 14 dní nepřetržitě | kdo odejde, počítadlo mu běží znovu |
| 10 | **Záloha podpisových klíčů** do správce hesel | upload klíč Androidu a certifikát iOS vytvoří Továrna na Macu mimo git (D16) | při 1. podepsaném buildu (~T5) | minuty | bez zálohy nejde appka aktualizovat |
| 11 | **Testeři TestFlight** (pár Apple ID) a **vaše telefony** pro Z3 (Android i iPhone) | test na skutečných zařízeních (PB2, kritérium M2) | 1. build iOS (~T5–T6) | — | pozvánky posíláš ty |
| 12 | **Platební a daňové profily** (AdMob, CrazyGames, GD, GM: banka, W-8BEN) | až výplaty, stavbu neblokuje | před ostrým vydáním | dny | jen ty, trezor |
| 13 | **Právní kontrola GDPR/COPPA** s Minie | před ostrým vydáním (D18); po ní i návrat k analytice (22) | před produkcí | — | uzavřený test jen se zkušební reklamou |

**Kritická cesta mobilu:** #6 a #3 → podepsaný build Hvězdárny → #9 (14 dní) → žádost o produkci (≤ 7 dní) a App Review. Když #6 nebo #3 sklouzne, posouvá se vydání o stejnou dobu; stavba ne (V0 jede na Androidu a simulátoru).

**Analytika:** rozhodnuto 22 (MVP bez analytiky, jen konzole a testy; návrat po právní kontrole). Od Vojty teď nic.
