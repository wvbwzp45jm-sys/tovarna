# Výzkum: onboarding (první minuty) pro Mirasky

Stav: 19. 12. 2026. Každé tvrzení má zdroj. Čísla jsou označena:
**[benchmark]** = data dodavatele nástroje (vlastní vzorek, jiné definice, nejsou srovnatelná mezi sebou),
**[studie]** = recenzovaný výzkum, **[doporučení]** = pravidla platformy nebo praxe bez dat.

## 1. Hrát hned, nebo krátký úvod?

- **Tutoriál pomáhá jen u složitých her.** A/B test na více než 45 000 hráčích, 3 hry a 8 variant: u nejsložitější hry tutoriál prodloužil hraní až o 29 %, u dvou jednodušších her prakticky nic nezměnil. Autoři píšou, že u her, které jde pochopit zkoušením, je tutoriál možná zbytečný. **[studie]** https://grail.cs.washington.edu/projects/game-abtesting/chi2012/
- **Apple:** žádné úvodní obrazovky, menu ani souhlasy při startu. Učit po jednom kroku krátkými pokyny. Další věc ukázat, až hráč tu první zvládne. Nápovědu nechat zopakovat. Hodnocení appky a notifikace neřešit, dokud onboarding neskončí. Nákupy ukázat až po běžném hraní (Two Dots je ukazuje před 10. úrovní). **[doporučení]** https://developer.apple.com/app-store/onboarding-for-games/
- **Progresivní odhalování:** Two Dots v prvních úrovních učí jen spojování teček, čtverce a další mechaniky přidává postupně. **[doporučení/analýza]** https://medium.com/welcome-aboard/analysing-on-boarding-experience-of-a-gaming-app-two-dots-936c9eef7de2
- **Kontextová nápověda a cíl na očích** jsou v Game Accessibility Guidelines na úrovni „intermediate“. Interaktivní tutoriál je „basic“. **[doporučení]** https://gameaccessibilityguidelines.com/full-list/
- **Roblox** bere D1 retenci jako hlavní měřítko úspěchu onboardingu. Radí rychle k zábavě a jen to nutné. **[doporučení]** https://create.roblox.com/docs/production/game-design/onboarding

**Retence pro kontext (vše [benchmark] GameAnalytics, data za rok 2024, 11 600 her):** D1 u horní čtvrtiny 26,5–27,7 %, dolní čtvrtina 10–11,5 %. D7 medián 3,4–3,9 %, horní čtvrtina 7–8 %. Puzzle patří k žánrům s nejlepší střednědobou retencí. https://gamedevreports.substack.com/p/gameanalytics-mobile-gaming-benchmarks
Za rok 2025 shrnutí uvádí další pokles: medián D1 kolem 22 %, D7 pod 4 %. **[benchmark]** https://www.gamigion.com/mobile-gaming-benchmarks-2025/
Liftoff má Casual Gaming Report 2025 za formulářem. Veřejně jsou jen závěry o reklamách, ne o onboardingu. https://liftoff.ai/?p=35032
Pozor: souhrnné benchmarky berte jako kontext, ne jako cíl. **[doporučení]** https://appagent.com/?p=61637
Data, která by přímo spojovala „bez tutoriálu“ s D1/D7 v casual hrách, jsem veřejně nenašla. Tvrdý důkaz je jen studie výše.

## 2. Naučit rytmus „vrať se později“ bez tlaku. Notifikace

- **Idle hry jsou postavené na odchodu a návratu.** Hra hráče posílá pryč a odměňuje ho za návrat. Taxonomie 66 idle her. **[studie]** https://par.nsf.gov/servlets/purl/10061230
- **Neko Atsume:** průzkum na 1 972 hráčích. Zapojení se lépe popisuje jako návyk (jak často se hráč podívá) než jako dlouhé hraní. **[studie]** https://eprints.whiterose.ac.uk/135461
- **Android 13+:** notifikace jsou u nové instalace vypnuté. Google radí počkat, až hráč appku pozná. Ptát se po akci uživatele (třeba ťuknutí na zvoneček), nebo třeba až při 3.–4. spuštění. Předem vysvětlit, k čemu notifikace jsou. Když uživatel dialog jen odsune, nic se nemění. **[doporučení]** https://developer.android.com/develop/ui/views/notifications/notification-permission
- **iOS:** systémový dialog se ukáže jen jednou. Existuje „provisional“ povolení: tiché doručení do Oznamovacího centra bez dialogu, uživatel si ho potom ponechá nebo vypne. **[doporučení]** https://developer.apple.com/documentation/usernotifications/asking-permission-to-use-notifications
- **Míra souhlasu ve hrách:** Android 27,8 %, iOS 20,6 %, tedy výrazně méně než jiné kategorie. Měkká výzva (vlastní obrazovka před systémovým dialogem) podle stejného zdroje souhlas „výrazně zvyšuje“, číslo ale neuvádí. **[benchmark]** https://onesignal.com/mobile-app-benchmarks-2024
- Batch: průměrný souhlas na Androidu klesl za rok z 85 % na 67 %, na iPhonu z 58 % na 56 %. Pokles přisuzuje Androidu 13. **[benchmark]** https://batch.com/blog/case-studies/benchmark-notifications-push-crm-mobile
- Pushwoosh: hry mají nízký souhlas hlavně proto, že se ptají moc brzy a bez vysvětlení. **[benchmark]** https://www.pushwoosh.com/blog/push-notification-benchmarks/

## 3. Přístupnost a starší hráči

- **Kdo hraje:** 66 % hráčů 50+ hraje na telefonu. 75 % hraje pro uvolnění, 73 % kvůli svěží hlavě. **[studie/průzkum AARP]** https://www.aarp.org/research/topics/technology/info-2023/2023-gamers-50-plus.html
- **Velikost cílů:** Apple 44 × 44 pt. Android nejméně 48 × 48 dp a mezery aspoň 8 dp. WCAG 2.2 AA má minimum 24 × 24 CSS px, AAA 44 × 44. **[doporučení]** https://support.google.com/accessibility/android/answer/7101858 · https://smashingmagazine.com/2024/07/getting-bottom-minimum-wcag-conformant-interactive-element-size/
- **Písmo:** čitelná výchozí velikost (basic), nastavitelná velikost (advanced). Xbox XAG 101 radí dát hráči volbu velikosti písma v UI. Pevné px proto nestačí. **[doporučení]** https://gameaccessibilityguidelines.com/full-list/ · https://learn.microsoft.com/en-us/gaming/accessibility/guidelines
- **Tempo:** text posouvá hráč sám, přesné načasování nemá být nutné, hra má mít volbu rychlosti. Ovládání má být velké a s mezerami. Bez blikání. **[doporučení]** https://gameaccessibilityguidelines.com/full-list/
- **Časové limity:** Xbox XAG 116 chce limit pozastavit, prodloužit nebo vypnout. Od verze 3.2 má i pokyny pro dotyk. **[doporučení]** https://learn.microsoft.com/en-us/gaming/accessibility/guidelines

## 4. Měřit onboarding lokálně, bez odesílání

- **Trychtýř:** GameAnalytics měří instalaci, první spuštění, start a dokončení tutoriálu. U každého kroku počítá, kdo prošel a kdo odpadl, a průměrný čas. **[doporučení]** https://www.gameanalytics.com/blog/exploring-gaming-funnels
- Kroky tutoriálu jsou „progression“ události se stavem start / complete / fail. **[doporučení]** https://docs.gameanalytics.com/event-types/progression-events/
- Unity: trychtýř ukáže kroky, které jsou nejasné, těžké nebo trvají déle, než se čekalo. **[doporučení]** https://docs.unity.com/en-us/analytics/funnels
- **Soukromí:** Apple říká, že data zpracovaná jen v zařízení se nepovažují za „sběr“ a do štítku soukromí se neuvádějí. Co se z nich odvodí a odešle, se posuzuje zvlášť. **[doporučení]** https://developer.apple.com/app-store/app-privacy-details/
- Návrh pro Mirasky: v localStorage jen čítače a časová razítka kroků (žádná poloha ani text), shrnutí v ladicím panelu. Hráč nebo tester ho může zkopírovat ručně.

## 5. Hry, ze kterých se dá učit

1. **Monument Valley:** první úroveň je tutoriál, mechaniky učí sám level. Designérka dvojky o tutoriálu řekla, že „vlastně neexistuje“. Kritika: u dvojky některé nové mechaniky chyběly vysvětlit. https://killscreen.com/lea-schonfelder · https://uxdesign.cc/beyond-beauty-best-usability-practices-from-monument-valley-2-fca37ef7c498
2. **Two Dots:** mechaniky přidává po úrovních. Obchod ukáže až po předvedení pomůcky v kontextu. https://developer.apple.com/app-store/onboarding-for-games/
3. **Neko Atsume:** rytmus „polož věc, vrať se později“. Návštěvy trvají sekundy. Zapojení stojí na návyku. https://eprints.whiterose.ac.uk/135461 · https://boingboing.net/2015/12/15/homecoming-games.html
4. **Viridi:** rostliny rostou v reálném čase. Stačí se starat 2–3× týdně, bez odpočtu a bez nepřátel. https://melmagazine.com/en-us/story/app-ed-the-slow-grow · https://store.steampowered.com/app/375950/Viridi/
5. **Alto's Odyssey:** Zen režim bez skóre a úkolů. Nové funkce nesměly přidat nové ovládání. https://www.imore.com/the-evolution-altos-odyssey-q-and-a · https://www.redbull.com/ca-en/altos-odyssey-ios-launch-interview
6. **Sky Guide** (Apple Design Award 2014): bez nastavování se sama srovná s oblohou nad hráčem. Má třídění a filtr objektů. https://apps.apple.com/ie/app/sky-guide/id576588894 · https://www.macrumors.com/2014/06/02/2014-apple-design-awards/
7. **Cats & Soup:** kočky vaří, i když hráč nehraje. Hráči ho popisují jako hru na krátké návštěvy každou hodinu. https://apps.apple.com/us/app/id1581431235 · https://www.taptap.io/post/1721993

## Doporučení pro Mirasky

1. **Hrát hned, bez úvodních obrazovek.** První tah už funguje (tečkovaný průvodce + jedna věta). Nic před něj nepřidávejte. Studie CHI 2012 i Apple to podporují.
2. **„Světlo“ vysvětlit v okamžiku, kdy vznikne.** Po prvním tahu nechat světlo viditelně přiletět do počítadla a připsat jednu větu, třeba „Světlo = jak přesně jsi kreslil/a. Za světlo odemykáš další souhvězdí.“ Žádná obrazovka předem (Apple: po jednom kroku, v kontextu).
3. **„Koupit“ přejmenovat a označit, že to nejsou peníze.** Tlačítko ať ukazuje cenu ve světle s ikonou, třeba „Vyměnit za 30 ✦“, a ne „Koupit“. První výměnu ukázat až po pár tazích a v kontextu, jako u Two Dots. Skutečné peníze ve hře nejsou, ať to tlačítko nikdy nenaznačuje.
4. **Rytmus návratu naučit na konci první návštěvy.** Až hráč vyčerpá zásobník 3 dílků, ukázat klidnou zprávu se skutečným časem: „Další dílek ve 21:40. Obloha počká.“ Žádné odpočty se zvukem a žádné tresty (Neko Atsume, Viridi, XAG 116). Při druhé návštěvě krátce pochválit, že se vrátil/a, a ukázat dílky, které mezitím přibyly.
5. **O notifikace požádat až po akci hráče, nejdřív při 2.–3. návštěvě.** Například přepínač „Dej mi vědět, až bude dílek“ na obrazovce s časem dalšího dílku. Nejdřív vlastní vysvětlení, systémový dialog až po ťuknutí. Na iOS zvážit tiché „provisional“ povolení. Nepouštět ho na stejnou návštěvu jako souhlas s reklamou (ten je ve 2. návštěvě), takže notifikace spíš ve 3. Ve hrách souhlasí jen asi 21–28 % lidí, nezdržovat tím.
6. **Hledání souhvězdí podle jména.** Do sbírky a na oblohu přidat pole „Najít souhvězdí“ s našeptáváním ve všech 20 jazycích (i bez diakritiky). Výsledek ukázat na obloze šipkou ke směru. Sky Guide ukazuje, že lidé chtějí najít konkrétní věc.
7. **Přístupnost jako výchozí stav.** Všechny cíle aspoň 44 pt / 48 dp, mezery 8 dp. Písmo v rem podle systému (Smaragd 2.2 to už dělá), vyzkoušet i s největším Dynamic Type. Při kreslení žádný časový limit. Nápověda „?“ se dá kdykoli znovu otevřít.
8. **Lokální trychtýř v ladicím panelu.** Kroky: spuštění → 1. tah → 1. správné souhvězdí → 1. karta → konec zásobníku → 2. návštěva → otevření hledání → 1. výměna světla. U každého kroku čítač a medián času od spuštění. Jen v zařízení, nic se neposílá (podle Applu to není „sběr“). Testerům ukázat shrnutí na konci testu.
