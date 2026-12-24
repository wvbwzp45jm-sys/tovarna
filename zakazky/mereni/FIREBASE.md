# Firebase do dvou her (Capacitor 9): rešerše 24. 12. 2026

**[D]** doloženo odkazem, **[O]** odhad nebo právní názor, **[?]** nedoloženo. Nejsme právníci.

## Verdikt
Vlastní tenký most (Swift/Kotlin), Firebase startuje až po vlastním souhlasu, bez konfiguračních souborů nedělá nic. Hotovo a ověřeno do 3. 1. je reálné, pokud budou soubory do 28. 12. [O]. Výsledky A/B testů do vydání nebudou [O].

## 1. iOS
- Pozdní `configure()` po souhlasu doporučil i člen týmu Firebase; samotné vypínací klíče nezabránily volání Installations [D](https://github.com/firebase/firebase-ios-sdk/issues/15513).
- Pády před konfigurací se nezachytí [O]. Co udělají `first_open`/`session_start` při pozdním startu, ověřit v DebugView [?].
- Pojistky v Info.plist: `FIREBASE_ANALYTICS_COLLECTION_ENABLED`=NO (dočasné), `..._DEACTIVATED` nepoužít (trvalé), `GOOGLE_ANALYTICS_IDFV_COLLECTION_ENABLED`=NO [D](https://firebase.google.com/docs/analytics/configure-data-collection); `FirebaseCrashlyticsCollectionEnabled`=NO [D](https://firebase.google.com/docs/crashlytics/ios/customize-crash-reports); `FirebaseDataCollectionDefaultEnabled`=NO [D](https://github.com/firebase/firebase-ios-sdk/blob/main/FirebaseCore/Sources/FIRApp.m); `FirebaseAutomaticScreenReportingEnabled`=NO [D](https://firebase.google.com/docs/analytics/screenviews); `GOOGLE_ANALYTICS_DEFAULT_ALLOW_AD_STORAGE`, `_AD_USER_DATA`, `_AD_PERSONALIZATION_SIGNALS`=false [D](https://developers.google.com/tag-platform/security/guides/app-consent?platform=ios).
- Bez IDFA: produkt SPM `FirebaseAnalyticsCore` (staré WithoutAdIdSupport zrušeno ve verzi 12) [D](https://firebase.google.com/support/release-notes/ios).
- AdMob SDK linkuje AdSupport [D](https://github.com/googleads/swift-package-manager-google-mobile-ads/blob/main/Package.swift). Core neobsahuje IdentitySupport, takže by IDFA číst neměl [O](https://github.com/google/GoogleAppMeasurement/blob/main/Package.swift). Bez ATT je IDFA stejně nulové [D](https://developer.apple.com/app-store/user-privacy-and-data-use/).
- `ad_impression` přichází automaticky z AdMobu [D](https://support.google.com/analytics/answer/9234069). AdMob s Firebase nepropojovat; zda to událost vypne, ověřit [?].

## 2. Android
- `FirebaseInitProvider` odstranit (`tools:node="remove"`), po souhlasu volat `initializeApp` [D](https://firebase.blog/posts/2017/03/take-control-of-your-firebase-init-on/). Raději s prostředky z `google-services.json` než s ručními `FirebaseOptions` (Analytics je nejspíš potřebuje) [?].
- Manifest: `firebase_analytics_collection_enabled`=false, `google_analytics_adid_collection_enabled`=false [D](https://firebase.google.com/docs/analytics/android/configure-data-collection); `firebase_crashlytics_collection_enabled`=false [D](https://firebase.google.com/docs/crashlytics/android/customize-crash-reports); `google_analytics_automatic_screen_reporting_enabled`=false [D](https://firebase.google.com/docs/analytics/screenviews).
- Oprávnění AD_ID přidává Analytics [D](https://support.google.com/analytics/answer/11593727). `tools:node="remove"` ho vezme i AdMobu, rozhodnout podle reklam.
- Gradle pluginy google-services i Crashlytics aplikovat jen když JSON existuje (šablona her to pro google-services už dělá); jinak build selže [D](https://github.com/firebase/firebase-android-sdk/issues/6230).
- Hry mají minSdk 26 a iOS 16, stačí to; Firebase 13 chce iOS 15 a Xcode 26.2 [D](https://firebase.google.com/support/release-notes/ios).

## 3. Moduly
`@capacitor-firebase/{analytics,crashlytics,remote-config}` 9.0.0, Capacitor 9, SPM, Apache-2.0; bez IDFA přes trait `AnalyticsWithoutAdIdSupport` [D](https://github.com/capawesome-team/capacitor-firebase/blob/main/packages/analytics/README.md). **Na iOS ale všechny tři volají `FirebaseApp.configure()` už při načtení modulu, jakmile je v appce plist** [D](https://github.com/capawesome-team/capacitor-firebase/blob/main/packages/analytics/ios/Sources/FirebaseAnalyticsPlugin/FirebaseAnalytics.swift). To porušuje podmínku souhlasu, proto vlastní most (start, událost, obrazovka, config, odvolání).

## 4. Velikost a start
Oficiální čísla jsem nenašel [?]. Odhad všech tří: iOS +3 až 8 MB, Android +1 až 3 MB [O]. Crashlytics na Androidu jednou naměřen asi 150 kB [D](https://github.com/firebase/firebase-android-sdk/issues/4235). Uživatel hlásil `configure()` 400–600 ms [D](https://github.com/firebase/firebase-ios-sdk/issues/13675). Změřit před a po.

## 5. Remote Config, A/B, cena
- A/B Testing vyžaduje Analytics [D](https://firebase.google.com/docs/ab-testing/abtest-config). Bez souhlasu hráč dostane výchozí hodnoty.
- Varianta se drží podle Installation ID (dokumentováno pro web, pro mobil [O]); po smazání vznikne nové, nesvázané [D](https://firebase.google.com/docs/projects/manage-installations).
- Výchozí interval stažení 12 h [D](https://firebase.google.com/docs/remote-config/android/get-started). Start neblokovat: aktivovat minulé hodnoty, stáhnout na pozadí [D](https://firebase.google.com/docs/remote-config/loading).
- Analytics, Crashlytics, A/B i Remote Config jsou na Sparku zdarma (RC kvóta dle ceníku) [D](https://firebase.google.com/pricing).

## 6. Obchody
- Privacy manifest je povinný pro Crashlytics, Remote Config, Installations, Core [D](https://developer.apple.com/support/third-party-SDK-requirements/).
- App Store [O, mapování]: ID, Usage Data, Crash/Diagnostics, Coarse Location; nepropojeno s identitou. Podklady [Firebase](https://firebase.google.com/docs/ios/app-store-data-collection), [Analytics](https://support.google.com/analytics/answer/10285841). AdMob se přiznává zvlášť.
- Data safety: interakce, pády, diagnostika, ID, přibližná poloha; volitelné [O]; [Analytics](https://support.google.com/analytics/answer/11582702), [Firebase](https://firebase.google.com/docs/android/play-data-disclosure).
- ATT kvůli Firebase bez IDFA a bez reklamního propojení není potřeba [O](https://developer.apple.com/app-store/user-privacy-and-data-use/); AdMob posoudit zvlášť.

## 7. Souhlas
- I Crashlytics a Remote Config ukládají a čtou v zařízení; hry běží i bez nich, proto souhlas [O]. V ČR platí opt-in [D](https://uoou.gov.cz/media/seminare-uoou/prezentace/2024-06-12-p04-praxe-uoou-v-oblasti-cookies.pdf), výklad k aplikacím [O].
- **Vlastní otázka**, ne UMP. UMP umí `analytics_storage` pro EHP, UK a Švýcarsko, jen spolu s reklamním consent mode [D](https://support.google.com/admob/answer/16053245), a Google chce Firebase spustit před UMP [D](https://developers.google.com/admob/ios/privacy/consent-mode). Vlastní účely v UMP [?]. Nastavit `GOOGLE_ANALYTICS_TCF_DATA_ENABLED`=false (Android `google_analytics_tcf_data_enabled`) [D](https://developers.google.com/tag-platform/security/guides/implement-TCF-strings).

## 8. Odvolání a smazání
Vypnout sběr obou, `resetAnalyticsData` [D](https://firebase.google.com/docs/reference/swift/firebaseanalytics/api/reference/Classes/Analytics), `deleteUnsentReports`, `Installations.delete()`, příště Firebase vůbec nespouštět. Vypnutí Crashlytics platí až od dalšího startu [D](https://firebase.google.com/docs/crashlytics/ios/customize-crash-reports). Smazání FID nemaže data Analytics; ostatní mizí do 180 dnů [D](https://firebase.google.com/docs/projects/manage-installations). Serverová data Analytics řešit v konzoli [O].

## 9. Limity GA4
500 jmen událostí na uživatele appky, 25 parametrů, jména 40 znaků, hodnoty 100; 25 uživatelských vlastností (24/36 znaků) [D](https://support.google.com/analytics/answer/9267744). Vlastní dimenze: 50 událostních, 25 uživatelských, 10 položkových; 50 metrik [D](https://support.google.com/analytics/answer/10075209).

## A. Poloha a text pro hráče
- Analytics z IP odvozuje zemi, region i město (se souřadnicemi města). U EU/UK/CH IP neukládá ani neloguje [D](https://support.google.com/analytics/answer/12017362).
- „Granular location and device data“ jde vypnout po regionech: zmizí město a souřadnice (a detaily zařízení) [D](https://support.google.com/analytics/answer/12017362). Zemi vypnout nejde (žádná volba; region v seznamu odstraněných není) [O]. Remote Config navíc posílá kód země a časové pásmo [D](https://firebase.google.com/docs/android/play-data-disclosure).
- „Polohu neposíláme“ **není pravda**. „Přesnou polohu“ platí pro statistiky, pokud je volba vypnutá ve všech regionech. Věta nesmí zahrnovat reklamy (AdMob má vlastní sběr).
- **cs:** „Pro statistiky neposíláme tvou přesnou polohu. Google z IP adresy odhadne jen zemi a oblast.“
- **en:** “For statistics, we don’t send your precise location. Google uses your IP address to estimate only your country and region.”

## B. Identifikátory (bez IDFA/GAID)
| Identifikátor | Kdo | Vypnout |
|---|---|---|
| App instance ID | Analytics [D](https://support.google.com/analytics/answer/11593727) | jen s Analytics; reset jde |
| Installation ID | RC, Crashlytics [D](https://firebase.google.com/support/privacy), Analytics [O] | ne, jen smazat |
| Crashlytics UUID, session ID | Crashlytics [D](https://firebase.google.com/support/privacy) | jen s Crashlytics |
| IDFV | Analytics, když chybí IDFA [D](https://support.google.com/analytics/answer/11593727) | plist klíč IDFV=NO |
| SSAID (Android) | Analytics [?] | `google_analytics_ssaid_collection_enabled`=false; klíč mám jen z [react-native-firebase](https://github.com/invertase/react-native-firebase/blob/main/packages/analytics/android/src/main/AndroidManifest.xml), ne od Googlu |

## C. Věk
Hranice čl. 8 ([sekundární přehled](https://privacydesign.ch/kb/ages/), ověřit u právníka):
- **13:** Belgie, Dánsko, Estonsko, Finsko, Lotyšsko, Portugalsko, Švédsko, UK ([zákon](https://www.legislation.gov.uk/eur/2016/679/article/8))
- **14:** Rakousko, Bulharsko, Kypr, Itálie, Litva, Španělsko
- **15:** Česko, Francie, Řecko, Slovinsko
- **16:** Chorvatsko, Německo, Maďarsko, Irsko, Lucembursko, Malta, Nizozemsko, Polsko, Rumunsko, Slovensko

- Čl. 8 platí pro službu nabízenou přímo dítěti, když je základem souhlas [D](https://www.legislation.gov.uk/eur/2016/679/article/8). Na analytiku ve hře 13+ se tedy nejspíš vztahuje [O]; chce „přiměřené úsilí“ o ověření souhlasu rodiče.
- **Doporučení [O]:** neutrální dotaz na rok narození (nic předvyplněného); pod 16 (v nejasném roce taky) otázku neukazovat a neměřit; uložit jen ano/ne. Jeden práh 16 nepotřebuje znát zemi. Věta „je mi aspoň 16“ v otázce je slabší; práh po zemích je zbytečně složitý.
- UMP `tagForUnderAgeOfConsent`: formulář se nezobrazí, do reklamních požadavků se volba nepřenáší [D](https://developers.google.com/admob/android/privacy/gdpr). Analytics tím neřídí [O].
- Play: 13–15 mohou být v některých zemích děti, pak platí Families a neutrální věková brána [D](https://support.google.com/googleplay/android-developer/answer/9867159).
- Apple: zákaz analytiky třetích stran (s výjimkami) míří na Kids a appky primárně pro děti [D](https://developer.apple.com/app-store/review/guidelines/).
- Zvláštní pravidlo Analytics pro 13–16 jsem nenašel [?].

## Architektura
JS `mereni` → vlastní most. Stav „nezeptáno/ne“: nic se neinicializuje. „Ano“: `configure`, povolit sběr (reklamní consent denied), RC na pozadí. Chybí soubory: nic. Události před souhlasem neukládat.

## Pět rizik
1. SDK se spustí samo (hotový modul, provider, AdMobem přitažené měření). Ověřit síťovým záznamem na čisté instalaci.
2. AdMob × Analytics: reklamní ID, `ad_impression`, konflikt verzí (Android používá nový ads-mobile-sdk) [?].
3. Věk a text souhlasu: právní nejistota.
4. Málo souhlasů: Crashlytics i A/B budou mít slabá data [O].
5. Chybějící dSYM/mapping a konfigurace odhalené pozdě.

## Co musí člověk
- Firebase: projekt, appky iOS/Android, GA4, stáhnout plist a JSON.
- GA4: vypnout granular location ve všech regionech, Google signals, sdílení dat a reklamní propojení; retence, dimenze.
- Crashlytics a Remote Config zapnout; A/B experiment založit.
- App Store Connect a Play Console: štítky, Data safety, cílový věk; zásady soukromí.
- Potvrdit věkový práh a text.
