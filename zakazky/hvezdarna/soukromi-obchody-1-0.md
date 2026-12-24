# Soukromí a reklama v 1.0: pravidla Applu a Googlu (ověřeno 24. 12. 2026 v oficiální dokumentaci)

**Souhlas s texty:** Vojta 24. 12. (přes Minii): „Text na polohu bez té reklamy, jenom prostě hra podle polohy nastaví oblohu nad tvým místem. A jasně sledování kvůli reklamám to udělej pro Apple i pro Google, tak jak je potřeba podle jako guidelines.“ Text o sledování zůstal, jak byl.

## Pravidlo → jak to je ve hře
| Pravidlo | Zdroj | Stav |
|---|---|---|
| V Evropě napřed formulář Googlu, hned po něm žádost Applu | support.google.com/admob/answer/10114020 | sedělo; nově žádost Applu nepřijde, když Google neodpověděl |
| Stav souhlasu zjistit při každém spuštění | developers.google.com/admob/ios/privacy, …/android/next-gen/privacy | **opraveno** (dřív až po první otázce); reklamu to nenačte |
| Reklama až po canRequestAds | tamtéž | sedělo (hra/admob.js), AdMob se do té doby ani nespustí |
| Volbu z formuláře čte SDK samo, „npa“ ji zpřísní | support.google.com/admob/answer/9760862 | **opraveno**: npa jde jen na iPhonu bez povoleného sledování, i po restartu |
| Změna volby v Nastavení, když ji UMP chce | developers.google.com/admob/ios/privacy | sedělo; propadlý souhlas se nově zeptá znovu |
| Žádná odměna, nátlak ani obrazovka napodobující žádost | HIG Privacy; App Review 5.1.1 (iv), 5.1.2 (i) | sedělo: před žádostí Applu nic vlastního není, hra jede stejně |
| Účel žádosti jasně a krátce, bez polohy jde místo vybrat ručně | HIG Privacy; 5.1.5, 5.1.1 (iv) | sedí |
| Přesná ani přibližná poloha z telefonu nejde do reklam | developers.google.com/admob/ios/targeting (výchozí je zapnuto) | vypnuto v CapacitorView.swift, v KartaReklamaPlugin.kt i při startu AdMobu |
| Certifikovaný souhlas v EHP, Británii a Švýcarsku | support.google.com/admob/answer/13554116 | UMP ho splňuje; **zprávu musí Vojta zapnout v AdMobu** |
| Android: AD_ID v manifestu | support.google.com/googleplay/android-developer/answer/6048248 | přidává SDK samo, ve sloučeném manifestu je; povolení k poloze appka na Androidu nemá |

## Google Play, Data safety (vyplňuje Vojta)
Sbírá se a sdílí přes reklamy Googlu (developers.google.com/admob/android/next-gen/privacy/play-data-disclosure): přibližná poloha (odhad z IP adresy), interakce v appce, diagnostika a pády, ID zařízení (reklamní ID, app set ID). Účel: reklama, analytika, ochrana proti podvodům. Šifrováno při přenosu: ano. Hra sama nic na server neposílá. V Play Console „používá reklamní ID“: ano, reklama.

## App Store, App Privacy (vyplňuje Vojta)
Podle manifestu Google SDK 13.13: přibližná poloha, ID zařízení (**použito ke sledování: ano**), údaje o reklamách, interakce, výkon, pády, další diagnostika. Účel hlavně reklama třetí strany a analytika. Přesná poloha: neuvádět, zůstává v telefonu.

## Neověřeno
Skutečné formuláře Googlu a žádost Applu na telefonu; ostrá zpráva UMP v AdMobu ještě není. Stránky neříkají nic o odměně za souhlas u Googlu, hra ji nedává.
