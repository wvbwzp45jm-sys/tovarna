syntetický uživatel · hypotézy, ne důkaz

### Persona: Margit · okrajová
- **Jméno, věk:** Margit, 67
- **Země, jazyk:** Německo (Hamburg), němčina
- **Zařízení a šířka:** Samsung Galaxy A (slabší Android), 360 px, systémové písmo 200 %, „Bewegung reduzieren“ zapnuté
- **Situace (kde, kdy, ruka, zvuk):** večer v křesle před spaním, telefon v obou rukou, brýle na čtení, zvuk spíš ztlumený
- **Nálada a čas:** klidná, unavená, má 10–15 minut, nespěchá
- **Zkušenost (co hraje, co smazal a proč):** idle hru nikdy nehrála; má Solitaire a Mahjong „pro seniory“, Mahjong smazala kvůli reklamám a hlasu, který chválil; Sky Map používala na balkoně, ale nové verze jsou na ni moc „přeškrtané“
- **Proč to otevřel:** miluje hvězdy, chodila s mužem do planetária; chce najít Velký vůz a Orion, které zná z dětství
- **Vzdá to, když:** text je malý nebo uříznutý, věci zmizí dřív, než je dočte, nebo má strach, že něco omylem koupí
- **Citace (5, doslova, s URL):**
  - „Aber wenn man nach sowas simplen wie den großen Waagen sucht und es vor lauter Strichen nicht mehr erkennen kann, dann ist es schlicht unbrauchbar!“ (Google Play, Sky Map, recenze z 12. 10. 2026, https://play.google.com/store/apps/details?id=com.google.android.stardroid&hl=de&gl=DE)
  - „Es wäre vielleicht cool, wenn man die Objekte anklicken könnte und ein link zu Wikipedia oder so hinterlegt wäre.“ (Google Play, Sky Map, 4★, https://play.google.com/store/apps/details?id=com.google.android.stardroid&hl=de&gl=DE)
  - „Nach dem fünften oder sechsten Spiel kommt nun leider auch viel und lange Werbung … Aber positiv bleibt die augenschonende Kartengestaltung.“ (App Store DE, Solitärspiel für Senioren, https://apps.apple.com/de/app/id1664162753)
  - „Seit dem letzten Update sagt immer eine nervige Stimme „great“ oder sowas ähnliches. Das nervt ja total!“ (App Store DE, Vita Mahjong für Senioren, https://apps.apple.com/de/app/vita-mahjong-f%C3%BCr-senioren/id6468921495)
  - „Ich habe 6,95 bezahlt,,geändert hat sich nichts.“ (App Store DE, Vita Mahjong für Senioren, tamtéž URL)
  - Poznámka k citacím: všechny jsou skutečně stažené dnes (curl, 20. 12. 2026). Věk 60+ ale žádný z recenzentů výslovně neuvádí; u dvou her „für Senioren“ je to jen cílová skupina appky, u Sky Map jde o dlouholeté uživatele. Persona tedy stojí na citacích z prostředí starších hráčů, ne na ověřeném věku autorů.

### Sezení: Margit · Galaxy A, 360×780 · de · syntetický uživatel · s ovládáním
Omezení: velké písmo 200 % jsem emulovala přes `font-size: 200%` na kořeni stránky, protože hra **vlastní nastavení velikosti písma nemá** (to je nález). Tahy umí nástroj jen mezi dvěma body, souhvězdí jsem tedy kreslila po úsecích hvězda → hvězda. Jazyk se vzal z prohlížeče (angličtina), němčinu jsem musela přepnout ručně. Návrat jsem simulovala tlačítkem Developer → „Simulate visit 2“.

**Náhled obchodu, prvních 10 s:** tmavá ikona s hvězdami, „Mirasky“. Myslím si, že je to hvězdná mapa jako Sky Map, jen hezčí. Slovo „Idle“ mi nic neříká.
**Nainstaloval bys?** spíš ano · kvůli hvězdám a skutečným souhvězdím · přesvědčilo by mě „ohne Werbung, ohne Käufe“ hned v popisu a screenshot s velkým písmem.
**Cíl:** najít a nakreslit Velký vůz nebo Orion, dozvědět se o něm něco, pochopit „Licht“ a jestli se platí, zvětšit písmo a zklidnit hru.  **Vzdám to, když:** nepřečtu text nebo uteče dřív, než ho dočtu, nebo uvidím cenu v eurech.

**Prvních 10 s v prototypu:** hra je anglicky („Trace from star to star.“), přestože jsem Němka. Nahoře vlevo „Cassiopeia, piece 1 of 1“, uprostřed pět hvězd spojených tečkovanou čarou. Co dělat, chápu z čar: spojit tečky. Anglický text ale skoro nečtu a hledám, kde je němčina.

| # | Přemýšlím nahlas | Akce | SEQ 1–7 |
|---|---|---|---|
| 1 | „Alles Englisch. Wo stelle ich Deutsch ein?“ Tři čárky vpravo nahoře jsou menu, to znám. | menu → Settings → dolů → Language → Deutsch | 4 |
| 2 | V nastavení hledám „Schriftgröße“. Nic takového tu není, jen Töne, Musik, Vibration, Bewegung reduzieren. | prošla jsem celé nastavení | 2 |
| 3 | Chci zapnout „Bewegung reduzieren“, ale přepínače jsou blízko u sebe a já jsem omylem zapnula „Musik“. Musela jsem to vrátit. | klepnutí, oprava | 3 |
| 4 | Nastavuju Hamburg: „Breitengrad 55°“. Přes pole s výběrem přeběhla hláška „Du bist unter einem anderen Himmel…“ a překryla nadpis. Nevím, jestli jsem něco rozbila. | výběr 55° | 4 |
| 5 | S písmem na 200 % je seznam nastavení čitelný, ale řádky se slepily (Töne/Musik bez mezery) a přepínače zůstaly malé. | — | 4 |
| 6 | „So spielst du“: krásně čitelné, s obrázky. Věta „Licht lässt sich nicht mit Geld kaufen“ mě uklidnila. Věta „Eine Sternschnuppe erlischt nach kurzer Zeit, sei schnell“ mě vyděsila, rychlá nejsem. | menu → So spielst du | 5 |
| 7 | Kreslím Kassiopeiu. Po prvním úseku hra napsala „Mach bei Ruchbah weiter. Es eilt nicht.“ To se mi líbí. Ale co je „Ruchbah“? Pomohl zelený kroužek. | 4 tahy | 6 |
| 8 | „Fertig: Kassiopeia“ a +99 Licht. Přes nadpis ale přeběhl štítek „Steckbrief freigesch…“, uříznutý a přes text. | — | 5 |
| 9 | Steckbrief: „Spektralklasse K0-IIIa“ nechápu. Dál je ale nádherný text: královna z Etiopie, Tycho Brahe 1572, čínské jméno. To bych si četla každý večer. | Steckbrief öffnen, scroll | 6 |
| 10 | Hledám Velký vůz. V menu „Sternbilder“, seznam „Heute über dir“: Kassiopeia, Widder, Fuhrmann, Perseus, Stier, Walfisch, Andromeda, Orion. **Großer Wagen ani Großer Bär nikde.** Hledací pole není, i když v menu je u Sternbilder lupa. | menu → Sternbilder → Alle | 2 |
| 11 | V uzavřených skupinách vidím vždy jen dvě jména („Jagdhunde, Kleiner Löwe…“). Jestli je Velký vůz za zámkem, to nevím. | scroll seznamem | 2 |
| 12 | Aspoň Orion! Klepnu, Steckbrief se otevřel uprostřed stránky (nahoře jsem nic neviděla). | Orion → Einzeichnen | 4 |
| 13 | Orion má 3 „Stücke“. Na první pohled ho nepoznávám, první kus vypadá jako lichoběžník bez pásu. Až v druhém kusu je pás, to je můj Orion! | 7 tahů | 5 |
| 14 | Třetí kus, štít: hvězdy jsou tak blízko u sebe, že prstem trefuju sousední. Hra mě poslala „Mach beim Stern im grünen Kreis weiter“. | 6 tahů | 3 |
| 15 | Orion hotový. Steckbrief: pás, Beteigeuze, Rigel, M42, Osiris, štír. Krásné, přesně co chci vědět. | Steckbrief | 6 |
| 16 | „Am Himmel zeigen“. Čekám Orion na obloze. Místo toho vyjel panel „Wohin jetzt? Andromeda“ a na mapě svítí zeleně Andromeda. Orion nevidím. V seznamu stojí „Orion im Nordwesten · unter dem Horizont“, v Steckbriefu „am höchsten um 23:30 im Süden“. Tak kde? | Am Himmel zeigen, zoom, posun mapy | 2 |
| 17 | Na mapě je „Kleiner Bär“, ale „Großer Bär“ ne. Klepnutí na souhvězdí na mapě nic neudělá. | klepnutí do mapy | 1 |
| 18 | Klepnu na hvězdičku s číslem: „Licht bekommst du für genaue Züge. Mit Geld kann man es nicht kaufen.“ Dobře, ale bublina zmizela, než jsem ji dočetla podruhé. | klepnutí na Licht | 5 |
| 19 | „Für Licht“: tady se Licht vyměňuje za skupiny a „Fernrohr“. „Ein neues Stück alle 43 Min. statt 45 Min.“ Takže se tu čeká? A „Tierkreis“ se otevře po **3** souhvězdích, ale v seznamu stálo **5**. Zmatek. | menu → Für Licht | 3 |
| 20 | Profil: přezdívka „Margit“, obrázek ze souhvězdí. Obrázky jsou malé a bez jmen, nevím, který je Orion. „Es wird nichts an einen Server gesendet“ mě potěšilo. | Profil | 5 |
| 21 | Návrat: „Willkommen zurück. Inzwischen sind 3 Stücke dazugekommen.“ Hra mi sama vybrala „W..“ (Widder, název uříznutý). Já chtěla Velký vůz. | simulace 2. návštěvy, nakreslila jsem Widder | 4 |

**Události:**
- (0:30) zmatení: hra v angličtině, němčina schovaná v Settings → Language
- (1:30) frustrace: v nastavení není velikost písma, omylem zapnutá hudba
- (3:00) radost: „Es eilt nicht.“ a čistě vykreslená Kassiopeia
- (4:00) „aha“: příběh Kassiopeie, Tycho Brahe
- (5:00) frustrace: Velký vůz v seznamu není a hledat nejde
- (8:00) radost: Orionův pás ve druhém kusu, Steckbrief s Osiridem
- (9:00) zmatení: „Am Himmel zeigen“ ukáže Andromedu, Orion na mapě nenajdu
- (11:00) zmatení: „43 Min. statt 45 Min.“ a 3 vs. 5 souhvězdí
- (13:00) **opuštění téhle večerní chvilky:** po návratu mi hra vnutila Widder s uříznutým jménem a Velký vůz pořád nikde. Telefon odkládám. Zítra to zkusím ještě jednou, kvůli příběhům.

**Návrat:** spíš ano, ale jen kvůli Steckbriefům a jen když najdu Velký vůz. Přírůstek „3 Stücke“ mě nijak netáhne, nevím, co ty kusy jsou. Kdyby hra po návratu nabídla „Heute Abend im Süden: Orion, schau mal raus“, vrátila bych se jistě.
**Výsledek:** cíl 1 splnila napůl (Orion ano, Velký vůz nenašla) · cíl 2 splnila (Steckbrief) · cíl 3 splnila (Licht nejde koupit, hra je zdarma, reklama jen dobrovolná) · cíl 4 splnila napůl (Bewegung reduzieren ano, velikost písma ve hře chybí) · SUS 55 · NPS 6
**Důvody NEhrát (≥ 2):**
1. Nenajdu souhvězdí, které znám nejlíp (Großer Wagen), a hledat se nedá.
2. Hláška přes nadpis a bubliny, které mizí, mě znejistí. Mám pocit, že něco přehlížím.
3. „Stücke“, „43 Min.“, „Fernrohr-Montierung ab dem 4. Tag“ zní jako hra na čekání, ne jako hvězdy.
**Recenze (hlasem persony):** ★★★☆☆ „Die Geschichten zu den Sternbildern sind wunderschön, und ich habe Orion endlich selbst nachgezeichnet. Aber den Großen Wagen finde ich nirgends, eine Suche gibt es nicht, und die Schrift kann man im Spiel nicht größer stellen. Kaufen muss man nichts, das ist gut.“
**Kamarádovi:** „Wenn du die Geschichten magst, schau es dir an. Aber den Großen Wagen hab ich nicht gefunden.“

**Pro Výzkum:**
- výtka 1: **seznam Sternbilder + menu (lupa)** · Velký vůz / Velká medvědice v nabídce chybí, pole pro hledání není, uzavřené skupiny ukazují jen 2 jména · opuštění (hlavní důvod, proč hra pro Němku nad 60 nefunguje: Großer Wagen je to první, co zná) · nápad: hledání podle jména včetně lidových názvů (Großer Wagen → Großer Bär), Velký vůz jako první nebo druhé souhvězdí pro severní oblohu
- výtka 2: **Einstellungen** · chybí velikost písma ve hře, přepínače jsou malé a těsně u sebe (omylem zapnutá Musik), při 200 % se řádky slepí · zdržení, mrzutost · nápad: volba „Schrift: normal / groß / sehr groß“, větší řádky a přepínače
- výtka 3: **štítek „Steckbrief freigeschaltet“ / „Freigeschaltet“** · přejíždí přes nadpis „Fertig: …“ a přes název v hlavičce Steckbriefu, je uříznutý a zůstává viset · mrzutost, pocit chyby · nápad: štítek pod nadpis nebo jen jako odznak, při velkém písmu zalamovat
- výtka 4: **hlavička hry (levá pilulka)** · při velkém písmu jen „Kas…“, „Ori…“, „W..“ a „Stü…“, takže nevím, co kreslím · zdržení · nápad: název souhvězdí na samostatném řádku nad plochou, pilulku nechat jen pro ikonu
- výtka 5: **bubliny a hlášky (Licht, „Du bist unter einem anderen Himmel“)** · zmizí za ~4 s, hláška o šířce přeběhla přes pole Breitengrad · mrzutost, persona ji nestihne dočíst · nápad: při Bewegung reduzieren / velkém písmu nechat bubliny do klepnutí
- výtka 6: **„Am Himmel zeigen“ a mapa** · ukáže panel s Andromedou místo Orionu, na mapě nejsou vidět mnou nakreslená souhvězdí, klepnutí na souhvězdí nic nedělá, seznam (Nordwesten, unter dem Horizont) odporuje Steckbriefu (23:30 im Süden) · zmatení · nápad: po „Am Himmel zeigen“ zavřít panel a vycentrovat a zvýraznit vybrané souhvězdí, v seznamu psát večerní polohu
- výtka 7: **„Für Licht“ vs. seznam** · podmínka „3 Sternbilder“ proti „5 Sternbilder“, „43 Min. statt 45 Min., etwa 6 % mehr Sterne pro Stunde“ · zmatení · nápad: jedno číslo a jedna věta bez procent
- výtka 8: **Orion, 3. kus (štít)** · hvězdy blízko u sebe, prst se netrefí · zdržení · nápad: při malé vzdálenosti přiblížit nebo zvětšit zásahovou plochu
- výtka 9: **první spuštění** · jazyk podle prohlížeče, ne podle zařízení nebo regionu (Hamburg → angličtina) · zmatení hned na začátku · nápad: brát jazyk systému, případně výběr jazyka při prvním startu
- potěšilo 1: **Steckbrief** (Kassiopeia, Orion) · příběh, historie, foto ESO/Webb, jiná kultura (Osiris, čínské Shen) · důvod se vracet každý večer
- potěšilo 2: **texty o penězích a klidu** · „Licht lässt sich nicht mit Geld kaufen“, „Das Spiel ist kostenlos. Eine Werbung startest du nur selbst“, „Es eilt nicht.“, „Verlieren geht nicht.“ · zbavují strachu z nákupu, přesně to, co Margit potřebuje
- potěšilo 3: **kreslení** · zelený kroužek a šipka u další hvězdy, tečkovaná předloha, 3 hvězdičky i za pomalé tahy

**Co mi chybí (Margit):**
1. **Hledání souhvězdí podle jména** včetně lidových názvů (Großer Wagen, Himmels-W, Siebengestirn).
2. **Velikost písma ve hře** a větší ovládací prvky (přepínače, ikony, avatary).
3. **„Heute Abend sichtbar“ pro můj večer:** krátký seznam „was sehe ich jetzt vom Balkon“, s polohou v čase, kdy hraju, ne ráno.
4. **Režim „Nur schauen“ / balkon:** nakreslené souhvězdí ukázat na mapě velké, ideálně s natočením telefonu k nebi (jako Sky Map).
5. **Předčítání Steckbriefu** (text na hlas) a možnost uložit si oblíbený příběh.
6. **Bubliny, které nezmizí**, dokud je neodklepnu, a možnost hlášku znovu zobrazit.
7. **Vysvětlení „Stück“** jedním obrázkem: proč je Orion na tři kusy a co se děje, když nehraju.

**Hypotézy a skutečný signál, který je potvrdí nebo vyvrátí:**
- H1: starší hráči na severní polokouli hledají jako první Velký vůz; když ho hra nenabídne, odcházejí. Signál: v testu s 3–5 lidmi 60+ první úkol „najdi Großer Wagen“, měřit, kolik ho najde do 60 s; v recenzích hvězdných appek četnost „Großer Wagen“ / „Big Dipper“.
- H2: chybějící velikost písma ve hře škodí méně, než se zdá, protože hra respektuje systémové písmo (rem), ale rozbíjí hlavičku a štítky. Signál: snímky obrazovky od hráčů s písmem 150–200 %, kolik obrazovek má uříznutý text.
- H3: Steckbrief je pro tuhle skupinu hlavní důvod návratu, ne Licht ani Stücke. Signál: poměr otevření Steckbriefu k dokončeným souhvězdím u hráčů 55+ a jejich návrat D1.
- H4: věta „Licht lässt sich nicht mit Geld kaufen“ snižuje obavy z nákupu. Signál: zmínky o „Abzocke / In-App-Käufe“ v recenzích po vydání oproti srovnatelným klidným hrám.

**Jistota:** nízká · váha ve skóre: 0
