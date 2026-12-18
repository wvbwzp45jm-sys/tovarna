# Rozhraní `sit-sdk` (návrh)

Fáze 1, krok 1 M1 · produkťák a vývojář · 18. 12. 2026 · stav: **zmrazené v1.0 (`apiVersion 1.0.0`, `profileSchema 1`), 18. 12. 2026, obsah zmrazen v commitu 940d390; aktuálně `apiVersion 1.1.0` (`profileSchema 1` beze změny) s doplněním chování podle ROZHODNUTI.md 25**; každá další změna jen přes ROZHODNUTI.md (24) · úpravy po kritikovi F1 (body 1–7, oddíl na konci) zapracované. Úkoly a obrazovky v OBSAH.md. Rozhodnutí v ROZHODNUTI.md (20–25).

## 1. Rozhodnutí: vlastní tenké adaptéry, Bridge jako záloha

**Doporučení: B) vlastní `sit-sdk` s vlastními adaptéry** pro CrazyGames, GameDistribution, GameMonetize a native (Capacitor + AdMob). Playgama Bridge nepoužít jako základ; nechat ho jen jako možný další adaptér (`portal: bridge`) pro další portály. Kill kritérium „třetí hra > 2 dny“ už nevede na Bridge (ten by ulehčil jen CrazyGames a GameDistribution), ale na **zjednodušení sdk nebo ubrání portálu** (ROZHODNUTI 23).

### Co jsem ověřila (18. 12. 2026)
| Zdroj | Zjištění |
|---|---|
| npm `@playgama/bridge` 2.5.3 (12. 12. 2026), balíček rozbalený v `$TMPDIR` | licence LGPL-3.0; `dist/playgama-bridge.js` 413 kB; adaptéry: CrazyGames, GameDistribution, Poki, Y8, Yandex, Playgama, Standalone, MSN, Lagged… **GameMonetize ne, Capacitor/AdMob ne** (v kódu AdMob jen jako parametr Samsung Instant Plays) |
| GitHub `playgama/bridge` README | 24 platforem, GameMonetize mezi nimi není; CDN build stahuje adaptér platformy za běhu; konfigurace `playgama-bridge-config.json` vedle `index.html` |
| API Bridge (přes tessl registry, sekundární) | `bridge.advertisement.showRewarded()`, stavy `loading/opened/closed/rewarded/failed`; `bridge.storage` `local_storage` a `platform_internal`; `bridge.platform.language`; mimo známé platformy `mock` |
| CrazyGames SDK v3 (docs.crazygames.com) | skript `sdk.crazygames.com/crazygames-sdk-v3.js`, `SDK.init()`; `ad.requestAd('midgame'|'rewarded', {adStarted, adFinished, adError})`, `adError` i při nevyplnění (`code: 'unfilled'`), za `adError` neodměňovat; `game.loadingStart/Stop`, `gameplayStart/Stop`, `happytime`, `settings.muteAudio`; `user.isUserAccountAvailable`, `getUser()`, `systemInfo.locale`; data modul jako localStorage (`getItem/setItem`), host → localStorage |
| GameDistribution (GD-HTML5 wiki) | `main.min.js` z CDN, `GD_OPTIONS {gameId, onEvent}`; `SDK_GAME_PAUSE/START`, `SDK_REWARDED_WATCH_COMPLETE`, `SDK_GDPR_*`; `gdsdk.showAd()` a `showAd('rewarded')`, `preloadAd('rewarded')` vrací Promise (resolve = konec, reject = neodměnit); reklama jen po vstupu hráče a mimo hraní; rewarded se musí zapnout v jejich panelu |
| GameMonetize (README `MonetizeGame/GameMonetize.com-SDK`) | `api.gamemonetize.com/sdk.js`, `SDK_OPTIONS {gameId, onEvent}`, `SDK_GAME_PAUSE/START/READY`, `sdk.showBanner()` (video mezi koly); **rewarded v README není** (komunitní integrace hlásí totéž) |
| npm Capacitor | `@capacitor/core` 9.2.0 (11. 12. 2026), `@capacitor/preferences` 9.0.2, `@capacitor/device` 9.0.2 |
| `@capacitor-community/admob` 9.1.0 (16. 12. 2026, MIT) | pro Capacitor 9, iOS 16+, Android API 26+; banner, interstitial, rewarded, rewarded interstitial; UMP `requestConsentInfo`, `showConsentForm`, `showPrivacyOptionsForm`; ATT `trackingAuthorizationStatus`, `requestTrackingAuthorization` (samostatný ATT plugin netřeba); Info.plist `GADApplicationIdentifier`, `SKAdNetworkItems`, `NSUserTrackingUsageDescription` |

Prototyp nebyl potřeba: rozhodlo to, co Bridge **nepokrývá**, ne jak se chová.

### Varianty
| | A) Bridge pod `sit-sdk` | **B) vlastní adaptéry** | C) mix: Bridge pro CrazyGames a GameDistribution, vlastní GameMonetize a native |
|---|---|---|---|
| pokrytí M1 | 2 ze 3 portálů, GameMonetize stejně vlastní | 3 ze 3 | 3 ze 3 |
| pokrytí M2 (native) | nic, adaptér stejně vlastní | ano | vlastní |
| práce M1 (O) | ~8–9 dní | **~10–12 dní** | ~9–10 dní |
| závislosti | LGPL knihovna 413 kB, CDN adaptér za běhu, jejich model stavů | jen SDK portálů | obojí |
| native | CDN stahování kódu za běhu by v appce porušilo Apple 2.5.2 → musel by být vypnutý | čisté | čisté |
| údržba | změny Bridge + změny portálů | změny 3 portálů (malé SDK) | nejvíc míst, kde se může něco rozbít |

**Podle čeho:** ZADANI M1 (3 portály z jednoho buildu), M2 (native se stejným API), P4 „nestavět API, které pilot nepoužije“; kill kritérium „třetí hra > 2 dny“ upravené rozhodnutím 23.
**Proč B:** Bridge ušetří nejvýš ~2 dny na dvou adaptérech, ale GameMonetize a celý native stejně píšeme sami, takže by `sit-sdk` musel stejně překládat stavy dvou světů. Vlastní adaptéry jsou malé (každé SDK má 3–6 volání), jedno API pro portal i native, nic se nestahuje za běhu. Rozhraní si z Bridge bere to dobré (stavy reklamy, `isSupported` příznaky, `mock`), takže případný adaptér Bridge pro další portály je jeden soubor navíc, ne přepis her.
**Riziko B:** a) detekce portálu podle domény a dynamické načtení jejich SDK nemusí projít QA GameDistribution / GameMonetize (možná chtějí statický `<script>`); ověřit hned po založení účtů (POTREBY-VOJTA #4 a #5); záloha: build s oběma statickými značkami a nečinným SDK, které se nehodí; b) GameMonetize bez rewarded → v hrách odměna jen kde `isAvailable('rewarded')`; c) údržba změn SDK portálů na nás (~0,5 dne ročně na portál, O).
**Odhad (O, práce Továrny):** M1 jádro (init, detekce, události, pauza a zvuk, save, i18n, mock a `?test=1`) 4–5 dní, adaptér CrazyGames 1,5, GameDistribution 1, GameMonetize 1, rozšíření `kontroly/` o jazyky a glyfy 1,5, napojení pilotu 1 → **10–12 dní**. M2 část sdk: AdMob + UMP + ATT 3 dny, Preferences, životní cyklus a jazyk zařízení 1, Další hry 1,5, plugin `sit-profil` (Android provider, iOS App Group) + QR přenos 4–5, privacy manifest a tabulka štítků 1 → **10–12 dní**. Obojí sedí do odhadů ZADANI.

## 2. Tvar knihovny

- Jeden ES modul `sit-sdk` (bez závislostí v portal módu), adaptéry jako dynamické importy **přibalené v buildu** (nic z cizí domény kromě SDK portálu na portálu). V native buildu jen adaptér `native` a `mock`.
- Repo `~/kod/sit`: `sdk/` (jádro, adaptéry, slupka UI, `sit-texty/`), `capacitor-sit-profil/` (nativní plugin), `sablona-appky/` (Capacitor šablona), `testovaci-hra/` (mini hra pro ověření jádra M2 bez Hvězdárny, OBSAH V0), `katalog/sit-katalog.json`, `kontroly/`.
- Jazyk kódu: identifikátory anglicky (jak je má ZADANI: `ads.show`, `save`, `promo.list`…), dokumentace česky.
- Slupka UI (Nastavení, Jazyk, Další hry, Profil, Přenos) je volitelný modul `sit-sdk/ui`, kreslí do DOM nad canvasem, jen Smaragd (větev `studio`) a tokeny hry.

## 3. API

Všechno asynchronní vrací Promise a **nikdy nevyhazuje kvůli platformě**: co mód neumí, hlásí příznakem `isSupported` / `isAvailable` a vrací bezpečnou hodnotu.

### 3.0 Verze
- `sit.apiVersion` (řetězec semver, první zmrazená `1.0.0`). Přidání metody, události nebo pole = minor; změna nebo odebrání = major a vždy zápis do ROZHODNUTI.md (24).
- **Verze schématu profilu** `profileSchema` (celé číslo, start 1) je součástí každého zápisu do App Group / provideru a každého kódu přenosu. Sourozenci poběží s různými verzemi sdk, proto: appka čte jen schéma ≤ svému a neznámá pole zachová; zapisuje vždy aspoň schéma, které čte nejstarší známý sourozenec (`minReaderSchema` v zápisu); novější schéma než umí = profil jen čte přes známá pole a nepřepisuje ho. Zvýšení schématu = zápis do ROZHODNUTI.

### 3.1 Start a platforma
```js
import { Sit } from 'sit-sdk';
const sit = await Sit.init({
  game: 'hvezdarna',                 // id hry = jmenný prostor uložení
  version: '1.0.0',
  languages: ['en','zh-Hans','zh-Hant','es','pt-BR','fr','de','ja','ko','ru','it','tr','ar','hi','id','th','vi','pl','nl','cs'],
  texts: (lang) => import(`./texty/${lang}.json`),
  portals: { gamedistribution: { gameId: '…' }, gamemonetize: { gameId: '…' } },
  native: { interstitial: '…', rewarded: '…', testAds: true },   // ID z sit.appka.json při buildu
  mode: 'auto',                      // 'auto' | 'portal' | 'native' | 'mock'
});
sit.platform.mode        // 'portal' | 'native' | 'mock'   ('web' jen rezervováno)
sit.platform.id          // 'crazygames' | 'gamedistribution' | 'gamemonetize' | 'android' | 'ios' | 'mock'
sit.platform.capabilities // { rewarded, interstitial, externalLinks, promo, profileTransfer, cloudSave, privacyOptions }
```
**Detekce (`auto`):** `Capacitor.isNativePlatform()` → native; jinak doména a `document.referrer` (CrazyGames, GameDistribution, GameMonetize; přesné domény ověřit v QA nástrojích) → portal s adaptérem; `localhost`, `127.0.0.1` a `file:` → `mock`; **jakákoli jiná doména (rehost, cizí iframe) → `portal` s `id: 'unknown'` bez adaptéru**, tedy nejpřísnější režim: bez odkazů ven, bez profilu a Dalších her, reklama vždy `unavailable`, uložení lokálně. Parametr `?sit-mod=` platí jen v `mock` a s `?test=1`, jinde se ignoruje.
**Start a souhlas jsou dvě věci:** `init` čeká nejvýš 5 s **jen na síť a SDK** (načtení skriptu portálu, `AdMob.initialize` bez čekání na hráče); hra se pak spustí, i když reklama ještě není. Souhlas (3.6) běží mimo tento limit a čeká na hráče, jak dlouho chce. Reklama se dobije později a sdk vyšle `ads-ready` (`capabilities.rewarded` / `interstitial` se přepnou na true). Do té doby `isAvailable` vrací false.

### 3.2 Hra a události
```js
sit.game.loadingDone();          // CrazyGames loadingStop; native skryje splash
sit.game.gameplayStart();        // po pauze i na začátku kola
sit.game.gameplayStop();         // menu, pauza, konec kola
sit.game.happy();                // CrazyGames happytime, jinde nic
sit.events.emit('round_end', { level: 3 });   // pevný seznam názvů (OBSAH 4.4), bez osobních údajů
sit.events.on('pause',  ({ reason }) => …);   // 'ad' | 'background' | 'portal'
sit.events.on('resume', () => …);
sit.events.on('mute',   ({ muted }) => …);    // reklama, CrazyGames settings.muteAudio, nastavení
sit.events.on('language', ({ lang, dir }) => …);
sit.events.on('ads-ready', ({ rewarded, interstitial }) => …);
sit.game.registerAudio(audioContext);  // sdk ho po reklamě a návratu obnoví
```
Hra pauzu a zvuk řídí **jen** přes `pause/resume/mute`. sdk vyšle `pause` s důvodem:
- `ad`: před každou reklamou;
- `background`: native odchod appky do pozadí (`@capacitor/app` `pause`);
- `hidden`: na portálu i v native `visibilitychange` na `hidden`;
- `back`: tlačítko nebo gesto Zpět na Androidu (`@capacitor/app` `backButton`); hra dostane `pause`, sdk otevře menu pauzy hry, druhé Zpět v menu pauzy appku zavře (`App.exitApp`);
- `portal`: pauza vyžádaná portálem (`SDK_GAME_PAUSE`).
**Zvuk po reklamě:** po celoobrazovkové reklamě ve WKWebView zůstává `AudioContext` ve stavu `interrupted`/`suspended`. sdk při každém `resume` zavolá `resume()` na registrovaném kontextu (`registerAudio`, lze víc kontextů) a znovu při prvním dotyku, když to systém nepustí hned. Hra, která používá `<audio>`, si přehrávání obnovuje sama v `resume` (kontrakt hry).

### 3.3 Reklama
```js
sit.ads.isAvailable('rewarded')  // boolean, okamžitý (přednačteno / portál umí)
const r = await sit.ads.show('rewarded', { placement: 'jasna-noc' });
// r: 'watched' | 'skipped' | 'unavailable'   — nikdy reject
await sit.ads.show('interstitial', { placement: 'konec-kola' });
```
Pravidla v sdk: interstitial ne v prvních 60 s po startu a ne častěji než 1× za 120 s v native (portály mají vlastní strop); `show` během běžící reklamy vrátí `unavailable`; po `show` se přednačte další.

| Výsledek | CrazyGames | GameDistribution | GameMonetize | Native (AdMob) | mock |
|---|---|---|---|---|---|
| `watched` | `adFinished` | resolve + `SDK_REWARDED_WATCH_COMPLETE` (rewarded) / resolve (interstitial) | `SDK_GAME_PAUSE` a pak `SDK_GAME_START` | rewarded: událost odměny; interstitial: zavřeno | `?sit-reklama=watched` |
| `skipped` | (neumí rozlišit, nevrací) | resolve bez `WATCH_COMPLETE` | — | rewarded zavřený bez odměny | `?sit-reklama=skipped` |
| `unavailable` | `adError` (i `unfilled`) | reject | nepřišla pauza do 3 s (ověřit) | chyba načtení, offline, bez souhlasu a bez nepersonalizované | `?sit-reklama=unavailable` |
| rewarded | ano | ano (zapnout v panelu GD) | **ne** → `isAvailable` false | ano | ano |

### 3.4 Uložení
```js
await sit.save.get('stav')            // objekt nebo null
await sit.save.set('stav', { … })     // JSON, cíl ≤ 50 kB na hru
await sit.save.remove('stav')
sit.save.backend                      // 'crazygames-data' | 'local' | 'preferences' | 'memory'
```
Klíče se ukládají pod `sit:<game>:<klíč>`. CrazyGames: data modul (host i přihlášený); GD, GM: localStorage, při jeho nedostupnosti paměť (`memory`) a `save.isPersistent = false`; native: `@capacitor/preferences`. Zápis je debounce 1 s a hned při `pause`.

### 3.5 Profil a přenos
```js
const u = await sit.user.get();
// { id, nickname, avatar, source: 'network'|'crazygames'|'guest' }
sit.user.canEdit                       // native true
await sit.user.update({ nickname, avatar })
sit.user.canTransfer                   // jen native
const code = await sit.user.exportCode();   // { text, qr }  obsahuje profil + save této hry
const res  = await sit.user.importCode(text, { preview: true });
// { status: 'ok'|'invalid'|'older'|'other-game', preview: {…} }  potvrzení: importCode(text, { apply: true })
sit.user.knownGames()                  // id appek sítě, které profil zná (pro „Hraješ“)
```
Automatické převzetí při prvním startu appky dělá `init`: plugin `sit-profil` přečte profil sourozence (iOS: `UserDefaults(suiteName: "group.<tým>.sit")`; Android viz níže).
**Android, jak se sourozenci najdou:** ne seznamem balíčků (appky vydané později by starší appka neviděla), ale vlastní akcí sítě. Každá appka má nečinnou exportovanou službu chráněnou oprávněním `signature` s `<intent-filter><action android:name="<prefix>.sit.action.SIT_APP"/></intent-filter>` a v manifestu `<queries><intent><action android:name="<prefix>.sit.action.SIT_APP"/></intent></queries>`. `queryIntentServices` vrátí balíčky všech sourozenců včetně budoucích; jejich `ContentProvider` (autorita `<balíček>.sitprofil`, oprávnění `signature`) je pak viditelný. `<prefix>` = předpona balíčků sítě, určí se se jménem vývojáře v Play. Když sourozenec není, vznikne nový profil. Na portálu `source: 'crazygames'` (jméno z `getUser()`, jen když `isUserAccountAvailable`) nebo `'guest'`.

### 3.6 Souhlasy
```js
sit.consent.status    // { ads: 'personalized'|'non-personalized'|'unknown', att?: 'authorized'|'denied'|'not-determined'|'restricted' }
sit.consent.canShowPrivacyOptions      // native: UMP privacyOptionsRequirementStatus === REQUIRED
await sit.consent.showPrivacyOptions()  // Nastavení → Soukromí a reklama
sit.consent.privacyPolicyUrl           // native, z sit.appka.json; portal null
```
Pořadí v native `init`: UMP `requestConsentInfo` (každý start, debug geografie v `?test=1`) → `showConsentForm`, když je potřeba → iOS `requestTrackingAuthorization` při `not-determined` → první načtení reklamy → `ads-ready`. `AdMob.initialize` (`tagForUnderAgeOfConsent: false`, `tagForChildDirectedTreatment: false`, obojí v konfiguraci) běží hned při `init` a jen na něj se vztahuje limit 5 s; reklama se nežádá dřív, než UMP dovolí (`canRequestAds`). Souhlas na hráče čeká bez limitu a hru neblokuje. Portál: souhlas řeší portál, `SDK_GDPR_*` z GameDistribution se promítnou do `status`.

### 3.7 Jazyk
```js
sit.i18n.lang              // 'cs'
sit.i18n.dir               // 'ltr' | 'rtl'
sit.i18n.languages         // 20 kódů
sit.i18n.t('hvezdy.pocet', { n: 3 })   // ICU-lite: {n, plural, one {…} other {…}} přes Intl.PluralRules
sit.i18n.number(1284)      // Intl.NumberFormat
await sit.i18n.set('ar')   // uloží volbu, vyšle 'language'
```
Pořadí zdrojů: ruční volba > uložená > portál (`systemInfo.locale` na CrazyGames) / zařízení (`Device.getLanguageCode()`) > `navigator.languages` > `en`. Chybějící klíč: fallback na EN a v `?test=1` hláška do konzole.

### 3.8 Další hry
```js
sit.promo.isSupported                   // jen native a jen když katalog má ≥ 1 jinou appku (jediný příznak, žádné promo.count)
const hry = await sit.promo.list();     // [{ id, name, tagline, icon, genre, playing }]  bez sebe sama, jen platforma zařízení
sit.promo.shouldShowCard()              // karta ve výsledku: nejvýš 1× denně, nikdy v prvním sezení; kartu kreslí slupka z promo.list()
await sit.promo.open(id, { from: 'menu'|'result' })   // listing obchodu s parametry kampaně; offline → 'offline'
```
Zdroj `sit-katalog.json` v binárce (verze, appky, jména ve 20 jazycích, ikony, `android.package`, `ios.appId`).

## 4. Konfigurace appky (`sit.appka.json`, mimo tajemství)
`{ game, appName, android: { package, admobAppId, units }, ios: { bundleId, admobAppId, units, appGroup }, privacyPolicyUrl, ageRating: "13+" }`. Podpisové klíče a hesla jen mimo git (D16), cesta přes proměnnou prostředí.

## 5. Co sdk nedělá
Nákupy, bannery, žebříčky, přihlášení, vlastní server, odesílání událostí, web mód (jen rezervovaný), Poki. Každé rozšíření jen se zápisem do ROZHODNUTI.md (zmrazené rozhraní).

## 6. Rizika rozhraní (ověřit v prvním týdnu stavby)
1. Detekce domén portálů a dynamické načtení SDK projde QA GameDistribution a GameMonetize (účty, POTREBY-VOJTA krok 3).
2. GameMonetize bez rewarded a bez rozlišení „nedostupné“ (časový limit 3 s je odhad).
3. iOS App Group vyžaduje placený Apple účet (capability na App ID); bez něj nejspíš nejde ani v simulátoru s podpisem, proto Apple Developer na T2 (POTREBY-VOJTA #3).
4. Limit dat CrazyGames data modulu (cíl ≤ 50 kB).
5. Capacitor 9 je čerstvý (9.2.0 z 11. 12.), AdMob plugin 9.1.0 z 16. 12.; když narazíme, verze 8 je podporovaná (AdMob v8).
6. Stejná slupka v appkách vs. Apple 4.3: slupka je vedlejší a bere vzhled hry (OBSAH 8.3).

## Kritik F1 (18. 12., čistý kontext)
**Shrnutí:** jedno API `sit-sdk` s vlastními tenkými adaptéry (3 portály + native) se zmrazí před souběhem M1 a M2; MVP bez analytiky (22).
1. **Zmrazit až po 5 doplňcích, jinak se API změní pod rukama:** a) verzování: `sit.apiVersion` + pravidlo (přidání = minor, změna/odebrání = zápis do ROZHODNUTI) a **verze schématu profilu v App Group / provideru**; sourozenci poběží s různými verzemi sdk, a když verze chybí, novější appka zapíše profil, který starší nepřečte; b) `init` „nejvýš 5 s, pak bez reklam“ se tluče s formulářem UMP a ATT (čekají na hráče) → limit jen na síť a SDK, souhlas mimo něj, reklama se dobije později (událost `ads-ready`); c) zvuk: po celoobrazovkové reklamě ve WKWebView zůstane `AudioContext` přerušený → obnovu při `resume` dělá sdk, nebo ji výslovně uvést v kontraktu hry, jinak hra po reklamě mlčí; d) neznámá doména → `mock` je v produkci špatně (rehost, cizí iframe); výchozí má být nejpřísnější portal bez adaptéru (bez odkazů ven, reklama `unavailable`); e) `visibilitychange` na portálu a tlačítko Zpět na Androidu do `pause`. Drobnost: OBSAH `promo.card()` / `promo.count` vs. ROZHRANI `shouldShowCard()`, sjednotit. Platformní výjimky ve hře nevidím, vše jde přes `capabilities`.
2. **Android `<queries>` se seznamem balíčků** nepokryje appky vydané později → Hvězdárna neuvidí appku 2 („Hraješ“, provider). Použít `<queries><intent>` s vlastní akcí sítě, ne jména balíčků.
3. **Bridge vs. vlastní adaptéry: zdůvodnění pevné** (GameMonetize ani native Bridge nemá, CDN adaptér vs. Apple 2.5.2). Vyprázdnilo se ale kill kritérium „třetí hra > 2 dny → Bridge“: Bridge by ulehčil jen CrazyGames a GD, native ne → přepsat na „zjednodušit sdk / ubrat portál“ (změna ZADANI přes ROZHODNUTI).
4. **Soukromí:** UMP → ATT → AdMob, 3.2.2 (žádné odměny napříč) i 2.5.2 (katalog jako data) rozpoznané. Chybí: App Privacy nemá Coarse Location, kterou Data safety uvádí (AdMob z IP), sjednotit podle návodu Google k AdMob; „mazání: data zůstávají v zařízení“ neplatí pro data AdMob; `NSPrivacyTracking: true` chce i `NSPrivacyTrackingDomains`; sken QR = další plugin (ML Kit / kamera) do tabulky štítků a manifestu.
5. **Úkoly ověřitelné** s výhradami: N6 promo vs. organické (Install Referrer, iOS `ct`) se ukáže až v konzoli po vydání → do přijetí jen „odkaz nese parametry“; V1 ≤ 1 den lze změřit až u 2. hry; X1 na iPhonu stojí na #8 (App Group bez placeného účtu nejspíš nejde). Pojistka B0 „jádro M2 na testovací mini hře“ v OBSAH ani ROZHRANI není → doplnit jako V0.
6. **Analytika:** OBSAH rozhodnutí 22 neodporuje (4.4: native nic neodesílá, portál jen hooky), ale je zastaralý: 4.4 „Otevřené (P10)“, 8.2 a poslední odstavec POTREBY přepsat na „rozhodnuto 22“; řádek inventury „události → Výzkum“ klame (Výzkum je v MVP nedostane); úkol 4 ZADANI a H4 (podíl hráčů s druhou hrou) v MVP změřit nejdou → zapsat jako dopad 22.
7. **Pořadí pro Vojtu:** #2 nemusí být krok správce (JDK a Android command-line tools jdou do uživatelského účtu bez sudo, stačí OK); #8 dřív (T2), pokud má X1 na iPhonu běžet už s jádrem; uzavřený test Hvězdárny spustit s jejím prvním AAB a nečekat na appku 2 (Výzkum ji teprve vybírá), 14 dní se počítá po appkách.
**Verdikt: pustit s úpravou.** Zmrazit po doplnění 1a–e a 2 (malé zápisy do ROZHRANI, ~půl dne); 3–7 opravit v textech, stavbu neblokují.
