# Uživatelský test (syntetičtí uživatelé), Mirasky

Použité persony: Tereza (typická, cs, iPhone 390), Daniel (netrpělivý, en, Pixel 412), Layla (okrajová, ar RTL, 360, větší písmo, Omezit pohyb).

## Kolo 1 (18. 12. 2026 večer, verze mirasky 3ee2ecd, ?ukazka=1)

| Persona | Typ | Zařízení | Jazyk | Výsledek | SUS | NPS | Opustila |
|---|---|---|---|---|---|---|---|
| Tereza, 29, Brno | typická (před spaním) | iPhone 13, 390 | cs | úkoly 1, 3, 4 ano, 2 částečně | ≈50 | 3 | 1:40 u souhlasu s reklamou |
| Daniel, 35, Manchester | netrpělivý, soutěživý | Pixel 7, 412 | en | 1 a 3 ano, 2 ne, 4 vzdal | 55 | 3 | 0:45 u „Next piece in 44 min“ |
| Layla, 58, Káhira | okrajová (RTL, větší písmo, Omezit pohyb) | Android, 360 | ar | 1–3 ano | 60 | 6 | ne (vrátila by se kvůli kartám) |

Metoda: hra v iframe o šířce zařízení, rovné tahy přes left_click_drag, lomené tahy z JS pointer událostí (může zkreslit tah). Hra startovala anglicky, protože iframe má navigator en-US. To je artefakt testu, ne nález.

### Sezení v kostce
- **Tereza.**
  - Prvních 10 s je výborných: tma, jedna věta a čárky.
  - Pak zmatek: „Spojeno.“ po jednom úseku, 32 % jako výčitka, karta ukáže „0 z 1“.
  - Po druhém tahu vyskočil souhlas s reklamou, „Spravovat možnosti“ okno jen zavře. Tady by hru zavřela.
  - Hned potom přišel dialog o poloze.
  - Tah, který nezačne přesně na hvězdě, posune oblohu.
  - „změnit“ u Dalšího nic nenabídne.
  - Potěšila ji karta Orionu s fotkami a výběr na mapě.
  - Recenze ★★: „po minutě po mně chtěla souhlas s reklamou a hned potom polohu … nevím, jestli něco dělám dobře“.
- **Daniel.**
  - Hrál do 5 s. Aha moment: pečlivý tah 74 % a +69 proti ledabylému 21 % a +9.
  - Dokončený Orion 3/3 se nikam nezapočítal (0 z 8, 0 z 88) a nepřišla žádná oslava.
  - Přesnost nemá měřítko.
  - Reklamní okno a poloha na začátku.
  - „Next piece in 44 min“ ho ve frontě odradilo.
  - Toast o nákupu visí dvě kola.
  - Chtěl by osobní rekord, hvězdičky ★–★★★, denní výzvu a žebříček.
  - Recenze ★★: „I finished Orion and it still says 0 of 8??“
- **Layla.**
  - Přepnutí do ar a RTL je bez chyby a Omezit pohyb našla hned.
  - Karta s „السماء العربية“ a Egyptem je důvod se vrátit, „osobní, dospělé“.
  - Vadila jí latinka uvnitř arabštiny (Schedar, Rigel, Hamal, al-Jawzāʾ).
  - Drobné, nahuštěné hvězdy v Orionu, díl 2 a 3 (10–15 px), a hvězdy u kraje, kde je gesto zpět.
  - Gramatika: عالٍ, بنات نعش.
  - „Dobrou noc“ nekončí.
  - Recenze ★★★.

### Souhrn vedoucí
**Silné signály (≥ 2 persony):**
1. **Jeden úsek „dokončí“ celé souhvězdí** (vykreslí ho a ukáže „Spojeno“), ale započte jen spojené hvězdy: karta ukazuje 0 z 1 a „Dnes nad tebou“ zůstává 0. Hlásily to všechny 3. Zbytek po opravě B5 #1: logika je správně, obraz a texty lžou.
2. **Souhlas s reklamou v 1. návštěvě** a „Spravovat možnosti“ jen zavře okno. Hlásily to všechny 3. Odporuje to rozhodnutí „souhlas při 2. návštěvě“, takže jde o chybu.
3. **Přesnost v % bez měřítka** působí jako výčitka. Hlásily to všechny 3.
4. **Dokončené souhvězdí nepohne počítadly a nepřijde oslava.** Hlásili to Daniel a Tereza.
5. **Dialog o poloze hned po reklamě.** Hlásily to všechny 3. Hrozí tu dvě vyskakovací okna za minutu. Pravidlo „při 1. otevření mapy“ rozhodl Vojta, otázka jde jemu.
6. **„Dobrou noc“ a čekání 44 min jsou nejasné**, toast visí. Hlásili to Daniel a Layla.

**Hypotézy (1 persona):**
- tah mimo hvězdu posune oblohu (Tereza);
- „změnit“ nic nenabídne (Tereza);
- latinka v ar a gramatika (Layla);
- drobné hvězdy v Orionu (Layla);
- seznam jazyků není seřazený (Tereza);
- osobní rekord, žebříček a denní výzva (Daniel, přání).

**Co se líbilo všem:** první obrazovka bez tutoriálu, karty souhvězdí s fotkami a jmény jiných kultur. Rozdíl mezi pečlivým a ledabylým tahem funguje jako háček, když ho hráč pochopí.

**Poučení pro agenta:**
- 127.0.0.1:8765 sdílí localStorage s Domovem. Persony mají dostat jen původy bez Domova a mazat jen klíče hry.
- Okno má výšku 768, iframe na 844 a 915 se musí posouvat.
- Lomené tahy jsou syntetické, takže nálezy k tahu ověřit na telefonu.

## Kolo 2 (18.–19. 12. noc, mirasky 317706a, ?ukazka=1)

### Tereza znovu (kalibrace oprav) · iPhone 390 · cs · SUS 60 (z ≈50) · NPS 6 (ze 3) · nevzdala, těsně u kroku 9
- **Opravy fungují:**
  - neúplný tah ukazuje „1 z 5 · dotáhni zbytek“;
  - dokončení dá „+1 na tvé obloze“;
  - výběr přes „změnit“ jde.
- **Výtky:**
  1. Souhlas s reklamou se objeví ve 2. návštěvě uprostřed jiné akce (Menu → Tvá obloha). Velké „Souhlasím“, „Odmítnout“ je až v druhé úrovni. Těsně před opuštěním.
  2. Ťuk na hvězdu při skládání otevře kartu souhvězdí místo spojení.
  3. Nápověda „Veď prst…“ je dole a dá se přehlédnout. Krajní hvězda u okraje je špatně dosažitelná palcem.
  4. „Dobrou noc“ chybí, dokud zbývají připravené kousky (jen „Další kousek“ a „Jasná noc ×2 · reklama“). Hra drží.
  5. „Další návštěva“ rovnou spustí Berana, „změnit“ je drobné a šedé. Chtěla by výběr 2–3 souhvězdí.
  6. „Přesně!“ při 2/3 hvězdičkách, 0 hvězdiček bez vysvětlení, „od 2:30“ vs. „za 43 min“.
- **Potěšilo:** tah a zelené souhvězdí, glóbus, karta „Jak ho najít“ a „Ukázat na obloze“.
- **Recenze:** ★★★ „Spojování hvězd je hrozně uklidňující … Hned druhý večer na mě ale vyskočil souhlas s reklamou … tlačítko Dobrou noc jsem pak nemohla najít.“

### Priya (nová, okrajová) · Redmi 360 · hi · SUS 50 · NPS 4 · v reálu by skončila po ~5 min
- **Výtky:**
  1. Zvednutí prstu ukončí pokus, ale text říká „बाकी पूरा करो“ (dokonči zbytek). Další dotek pak hned otevře výsledek 2/5, a to dvakrát. Hrozí opuštění v první minutě.
  2. Navazování po neúplném pokusu: hvězda na konci čáry zmizí a nedá se chytit, tah posouvá nebe a poslední hvězda je mimo 360 px.
  3. Souhlas s reklamou vyskočil uprostřed tahu a pokus spadl na 0/1.
  4. Světlo a ★ nejsou vysvětlené v „Jak hrát“. „पिछले समूह से 3 · तुम्हारे पास 1“ je nesrozumitelné.
  5. Není čím se pochlubit: profil má jen přezdívku a avatar, žádné sdílení. 6. sloupec avatarů je na 360 px uříznutý.
  6. Indický obsah je tenký. Saptarishi je zamčený (100 světla), karta má jednu větu s českým přepisem „Saptarši“ a „बिग डिपर ढूँढो“. Chybí Arundhatí. Cassiopeia nemá Indii.
- **Potěšilo:** hindská jména a राशि चक्र, plně spojené souhvězdí s jiskrami (+120).
- **Přání:** sdílet obrázek svého nebe, rashi podle data narození, žebříček s kamarádkami.
- **Artefakt testu:** 50° š. podle časového pásma Macu.

### Jonas (nový, „po týdnu“, amatérský astronom) · Fold 720 · de · SUS 50 · NPS 4
- **Chyby:**
  1. **Světlo = NaN** po kousku z několika tahů (Rak). Zůstane tak a „Koupit“ pak nic neudělá.
  2. Po „Další kousek“ při 8/8 je prázdná obrazovka bez nadpisu a tlačítka.
- **Obsah:**
  3. Za „týden“ se neobjevila ani jedna mechanika (Mlhovina, Expozice, roj). „Další návštěva“ v ukázce posune čas jen o ~2 h, takže 13 návštěv = 2. večer.
  4. Nákup skupin je jen pod Dalekohledem, v atlasu u zavřené skupiny tlačítko chybí.
- **Astronomie:**
  5. Barvy hvězd nesedí: Capella „oranžová“ je žlutá, Sadalsuud, Deneb Algedi.
  6. Text „vysoko nad tebou“ se ukazuje i u kousků pod obzorem, „dnes večer“ ve dne.
  7. Hra počítá 50° místo 53,5°, kulminace je o ~30 min dřív.
  8. U Panny stojí „Jungfrau“ jako jméno hvězdy.
  9. Na obrázku Orionu chybí pás tří hvězd, i když ho text popisuje.
- **Zpětná vazba:** „Poslat vývojářům“ stáhne soubor bez adresy.
- **Potěšilo:**
  - mapa a časy viditelnosti sedí se skutečností (Lev 22:30–6:00, kulminace 4:50);
  - karta Orionu.
- **Přání:**
  - ruční zadání šířky nebo města;
  - magnituda a spektrální třída v kartě;
  - tip na objekt do malého dalekohledu.

### Souhrn vedoucí, kolo 2
- **Kalibrace:** Tereza má SUS ≈50 → 60 a NPS 3 → 6, takže opravy kola 1 fungují. Neúplný tah, +1 a výběr už nikdo nehlásil jako problém.
- **Silné signály (≥ 2 persony):**
  1. **Souhlas s reklamou uprostřed akce** (všichni 3). Řeší ROZHODNUTI Síť her 30: ukázat až na výsledku po kousku.
  2. **Zvednutí prstu proti textu „dokonči zbytek“** (Priya, Jonas, částečně Tereza). Po zvednutí nejde navázat, konec čáry není chytitelný a další dotek otevře výsledek.
  3. **Tah mimo hvězdu posune oblohu** (všichni 3).
  4. **Světlo a ★ bez vysvětlení** (Priya, Tereza).
  5. **Konec večera:** „Dobrou noc“ chybí, dokud zbývají kousky, a dva různé časy „od 2:30“ / „za 43 min“ (Tereza, Priya).
  6. **Chybí, čím se pochlubit, a sdílení** (Priya, Daniel v kole 1).
- **Blokující chyby z jedné persony, ale jasné chyby:** NaN světla, mrtvá obrazovka po 8/8, ukázka nedosáhne dne 4, astronomické texty.
- **Hypotézy:**
  - ťuk na hvězdu otevře kartu (Tereza);
  - indický obsah tenký a Saptarishi zamčený (Priya);
  - ruční šířka (Jonas);
  - feedback bez adresy (Jonas).
- **Rozhodnutí vedoucí k bodu 2:** kousek zůstane po zvednutí prstu otevřený. Pokračuje se od poslední spojené hvězdy, ta je zvýrazněná a chytitelná. Výsledek přijde po spojení všech hvězd nebo po klepnutí na „Stačí“. Logika B5 #1 (počítá se jen spojené) platí dál.

## Kolo 3 (19. 12. noc, mirasky c69c72e a karty dávka 2)

### Jaroslav, 70, Olomouc (okrajový, starší, velké písmo, třes) · 390 · cs · SUS 55 · NPS 6
- **Výtky:**
  1. Pevná px: zvětšení rootu na 125 % nezměnilo nic, popisky mají 12–14 px šedě. Hra nerespektuje systémové písmo.
  2. „Koupit · 60“ v „Za světlo“ vyvolá strach z platby. Nikde nestojí „zdarma, nic neplatíš“.
  3. Velký vůz nejde najít podle jména (jen „Velká medvědice“ v zavřené skupině).
  4. „Soukromí a reklama“ jen blikne průhledným toastem a chybí vysvětlení, proč jsou tu reklamy.
  5. Sdílet a zpětná vazba vnukovi nedojdou. Na webu je jen stažení nebo „zůstane v telefonu“, na telefonu by šel Web Share, to je částečně artefakt.
  6. Menší chyby:
     - kamera po tahu odveze aktivní hvězdu k okraji;
     - „Zpět“ v kartě odjede při posunu;
     - panel nejde stáhnout tahem;
     - „Pokračuj od…“ překrývá čáru;
     - Titulky ukazují surový markdown s interní poznámkou.
- **Potěšilo:**
  - karty (magnituda, mýty, Mizar a Alkor);
  - tah odpustí začátek 16–25 px vedle hvězdy;
  - „Prohrát nejde“.

### Mia, 26, Sydney (typická, jih) · iPhone 393 · en · SUS 60 · NPS 5
Pozn.: hra startovala s pražským pásmem a jih se přepínal ručně. Skutečný hráč ze Sydney dostane jih rovnou, takže výtka 1 platí hlavně pro ruční změnu a cestování.
- **Výtky:**
  1. Po přepnutí na jih zůstala otevřená 1. skupina severní: Cas, Ari, Per…
  2. Jižní kříž je ve skupině 6 („Drobná“, 400 světla), přitom je to ikona jihu.
  3. Sdílení „Moje obloha“ ukáže jen poslední souhvězdí, bez náhledu a bez celé oblohy.
  4. Čísla nesedí:
     - atlas 30° při nastavených 35°;
     - „podle časového pásma 50° jižně“;
     - Orion „na severu“ / „na severozápadě“;
     - „kousek 1 ze 3“ po 2. dílu.
  5. Hudba je na webu výchozí vypnutá a nic na ni neupozorní.
- **Hypotézy:**
  - Crux: „nejjasnější Mimosa 1,3“, správně je Acrux 0,76 jako soustava;
  - Orion kreslený v severní orientaci;
  - viditelnost počítaná s pražskou délkou.
- **Potěšilo:**
  - upřímné „pod obzorem, odsud dnes nevyjde“;
  - „Ukázat na obloze“ s jižními popisky;
  - žádné reklamy.

### Souhrn vedoucí, kolo 3
- **Silné signály:**
  1. **Písmo se neřídí systémem**: pevná px. Hlásili Jaroslav a Layla v kole 1.
  2. **„Koupit“ budí strach z peněz**. Hlásili Jaroslav, Tereza v kole 2 a Layla v kole 1. Chybí věta „zdarma, světlo se jen hraje“.
  3. **Sdílení**: obrázek má být celá moje obloha s nakreslenými souhvězdími a náhledem. Hlásili Mia, Jaroslav a Priya v kole 2.
  4. **Nesouhlasící čísla a texty**: kousek X z Y, šířka, směr. Hlásili Mia, Tereza v kole 2 a Daniel v kole 1.
- **Jedna persona:**
  - vyhledávání podle jména a aliasu (Velký vůz);
  - jižní ikony v 1. skupině;
  - přepočet otevřené skupiny při ruční změně polokoule;
  - nabídka hudby;
  - stránka Soukromí a reklama;
  - kamera po tahu odveze hvězdu k okraji;
  - Titulky v surovém markdownu.

## Kolo 4 (19. 12., onboarding)

### Jaroslav (70, velké písmo 200 %, třes) · 390 · cs · SUS 62 · NPS 7 · syntetický uživatel
Nastavení testu: localhost:8765, kořenové písmo 200 %, „Restart onboarding“ a „Simulate visit 2“ jsem spustila kliknutím z JS, protože vývojářský panel v náhledu vidět nebyl. Restart onboardingu nevrátil hru na začátek (začínala jsem u Býka 1/2, ne u Kasiopeji). Lomené tahy u Býka 2/2 a Kasiopeji jsem složila z JS pointer událostí s chvěním ±4 px, rovné tahy přes left_click_drag. Herní klíče jsem na konci obnovila (10) a záložku zavřela.

**5 nejsilnějších výtek:**
1. **„Vítej zpátky. Mezitím přibyly 3 kousky.“ se při 200 % kreslí přes hvězdy Kasiopeji** (2. návštěva, spodní třetina oblohy). Text se zvětšil, hvězdy pod ním ne · musím čekat, až zmizí, nebo kreslit naslepo · nápověda by měla jít nad hvězdy, nebo se pohled posunout.
2. **List „Za světlo“ se při 200 % rozpadá.** Popis zůstane v úzkém sloupci po jednom slově („Otevře se, / až / dokončíš / 3…“) a tlačítko „Vyměnit za 50“ je uříznuté u pravého okraje · přečíst ani trefit nejde · řádek zalomit pod sebe (popis nahoře, tlačítko na celou šířku).
3. **Na začátku tahu chybí nápověda.** „Veď prst od hvězdy ke hvězdě“ přijde až asi po 5 s a do té doby jsou jen tečky a čárky. Nadpis „kousek 1 ze 2 · p…“ je useknutý, takže nevím, kde to na nebi je · nápovědu zobrazit hned a podnadpis zalomit, ne uříznout.
4. **Souhlas s reklamou vyskočí hned po prvním souhvězdí 2. návštěvy** a přes výsledek. Velké zelené „Souhlasím“, bledé „Odmítnout“ a o Googlu ani větu o tom, že hra je zdarma · nedůvěra · ukázat dialog až v klidu (třeba po „Dobrou noc“) a přidat větu „Hra je zdarma, reklamy ji platí“.
5. **Ovládání se s písmem nezvětšuje.** Menu, +/− a kompas zůstávají 44 × 44 px, kroužek hvězdy taky. Hvězdy Býka jsou od sebe 25–45 px, takže se třesoucím se prstem netrefuju · cíle a mezery v tahu zvětšovat s písmem. Spodní list jde zavřít jen klepnutím na hlavičku, tah dolů (myší i JS touch) nic neudělá. Syntetické, otázka pro Vojtu.

**3 věci, které fungují:**
1. Text teď roste s písmem telefonu (rem; v kole 3 byla pevná px). „Hvězdičky ukazují přesnost tahu. Čím přesněji kreslíš, tím víc světla. **Světlo se za peníze koupit nedá.**“ uklidní hned, věta je v listu výsledku, v Jak hrát i v Za světlo.
2. „Koupit · 60“ je teď „Vyměnit za 60 světla“. Strach z placení zmizel.
3. Tah odpouští: začátek 10–15 px vedle hvězdy a chvění ±4 px projdou, „Nikam to nespěchá.“ je přesně pro mě. Po dokončení se list sám sbalí a hlavní tlačítko je velké (342 × 47) „Otevřít kartu“ / „Další kousek“.

**Neověřeno:** Kousek, který nejde jedním tahem, jsem nepotkala. Býk 1/2 a 2/2 i Kasiopeja šly jedním tahem a do limitu 8 snímků se jiný nevešel.

### Mia (26, Sydney, jih 35° j. š.) · 390 × 844 · cs · SUS 55 · NPS 5 · syntetický uživatel
**Příprava (není nález):** onboarding jsem restartovala ve vývojářském menu (Nastavení › 7× verze). Šířku 35° j. š. jsem nastavila v Nastavení a hodnotu v seznamu přes JS. Lomené tahy jsem skládala z JS pointer událostí, první segment byl skutečný tah. Andromedu jsem kvůli kolizi záložek (viz Technika) dohrála na mia.localhost, anglicky a na severu.

**5 nejsilnějších výtek**
1. **První tah pro jižní hráčku je Kasiopeja „pod obzorem“** (hlavička kreslení, i po restartu onboardingu). Po dokončení list tvrdí „Kasiopeja patří k tvé obloze“ a skupinu zařadí jako „Druhá polokoule: drobná · 0 z 3“. Hned v první minutě si hra protiřečí. Dopad: nedůvěra a riziko opuštění. Nápad: na jihu dát jako první tah Jižní kříž nebo Malý vodní had.
2. **Karta Kasiopeji hned po prvním tahu nesedí s tím, co jsem udělala.** Píše „kousek 2 ze 14“, „0 z 13“, „Skupina je zatím zavřená“ a „Tvůj rekord: (88 %)“ s prázdnou hodnotou, přitom jsem právě spojila 5/5. V menu i po dvou dokončených souhvězdích stojí „Tvá obloha 1 z 88“ a Kasiopeja se nepočítá. Dopad: zmatení, nevím, co jsem vlastně získala.
3. **Souhlas s reklamou mi přerušil první oslavu ve 2. návštěvě.** Po „Hotovo: Malý vodní had“ okamžitě vyskočil dialog „Souhlas s reklamou“. Pro mě je to přesně ten moment „nutí mě do reklam“. Odmítnutí proběhlo hladce, ale načasování je špatné. Výměnu (reklama za něco) jsem v té návštěvě nepotkala, takže nevím, k čemu souhlas slouží. Nápad: souhlas zobrazit až po kartě a s jednou větou, k čemu je.
4. **List zespodu nejde skrýt.** Tah za úchyt dolů, myší i dotykem, ho nechá na 145 px se zeleným tlačítkem „Otevřít kartu“ nebo „Dobrou noc“, a ten zakrývá spodní třetinu mapy. Chtěla jsem si v klidu prohlížet svou oblohu. Nápad: třetí, úplně skrytý stav s malou úchytkou.
5. **Kousek, který nejde jedním tahem (Andromeda):** po prvním tahu zbude větev dlouhá asi 25 px mezi dvěma hvězdami těsně u sebe, pod prstem. Tah na ni dvakrát nevzal a vrátila se nápověda „Continue from the glowing star“. Po „Enough“ hra napíše „7 of 7 stars · the rest can wait“, takže všechny hvězdy mám, a přesto prý něco počká. Dopad: zdržení a mrzutost. Nápad: krátké větve brát s větší tolerancí nebo je při pokračování přiblížit. U kreslení se navíc obraz po prvním segmentu posune (kamera jede za tahem), takže tah vedený podle původních poloh hvězd mine. Ověřovala jsem syntetickými tahy, proto to beru jako otázku pro Vojtu.

**Menší:** „Dobrou noc“ v 1. návštěvě sezení neukončí, otevře „Tvá obloha“ a napíše „Připravené jsou 3 kousky“. Nebylo mi jasné, jestli mám pokračovat. Výzvu k upozorněním jsem v první ani druhé návštěvě nepotkala. Po výběru jazyka zůstane seznam jazyků otevřený a moje další klepnutí v Nastavení přepnulo hru do portugalštiny. Portugalský toast „Os grupos agora…“ pak visel dál i v české verzi. Tlačítko kompasu se jmenuje „Zpět na sever“, i když mám nastavený jih.

**3 věci, které fungují**
1. **Nápovědy při prvním tahu:** „Veď prst od hvězdy ke hvězdě“ s animovaným bodem a po přerušení „Pokračuj od Ruchbah. Nikam to nespěchá.“ s tlačítkem „Stačí“. Bez návodu jsem pochopila, co dělat. Klepnutí na hvězdu nic neudělá, pochopila jsem to ale do 5 s.
2. **Jižní obloha po 1. tahu:** „Dnes nad tebou“ nabízí Malý vodní had (nad jihem) a Fénix, mapa má české popisky jižních souhvězdí (Jižní koruna, Tukan, Chameleon) a hotové souhvězdí je na ní zvýrazněné. Tohle je moje obloha.
3. **Světlo a Vítej zpátky:** věta „Světlo se za peníze koupit nedá“ hned uklidní a „Vítej zpátky. Mezitím přibyly 3 kousky.“ je krátké a vlídné. Odmítnout reklamu šlo jedním klepnutím.

**Technika:** Během testu moji záložku převzal jiný agent (navigace na catlight a emulace 390 × 844), takže se iframe ztratil. Herní klíče na localhost:8765 jsem obnovila ze zálohy (10/10, shodné). Záložka tab-22 zůstala otevřená, protože ji používá ten druhý agent. Pozor: Jaroslav ve stejném kole sdílí localStorage na localhost:8765. Pomocnou záložku na mia.localhost jsem vyčistila a zavřela. Použila jsem 8 snímků.
