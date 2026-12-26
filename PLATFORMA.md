# Platforma: co má každá naše appka a hra

Stav kódu k 24. 12. 2026: Mirasky `34c48f9`, Mapemo `e17c2ec` (verze v TestFlightu), příští Mapemo s Evropou `99e8fec` (stále se na něm pracuje).
Zkratky cest: **M/** = `~/kod/mirasky/`, **P/** = `~/kod/mapy/`, **E/** = `~/kod/mapy-evropa/`, **S/** = `~/kod/sit/sdk/src/`.

> Vojta 24. 12.: „všechny nové apky, které budeme dělat, tak musí vycházet z tohohle seznamu a postupně se ty věci do každý musí na začátku dodat. … pokud by se nějaká apka měla vlastně odlišovat, tak proto musí být nějaký důvod a musíme to říct my, ale jinak všechny ty featurey budou mít stejný.“

## 1. Pravidlo

1. **Nová appka nebo hra začíná tímhle seznamem.** Zadání (`sablony/ZADANI.md`, oddíl Platforma) řekne, co z něj je v 1. TestFlightu a co před vydáním.
2. **Výjimku schvaluje jen Vojta.** Relace ji smí jen navrhnout (přes Minii, s důvodem a dopadem). Dokud neodpoví, platí seznam.
3. **Kam se výjimka zapíše:** do `zakazky/<nazev>/ROZHODNUTI.md` jako „Výjimka z platformy: <funkce>“ s datem, důvodem a doslovnými Vojtovými slovy, a jedním řádkem do tabulky níž.
4. „Zatím chybí“ není výjimka. Je to dluh s termínem v oddílu 4.
5. **Nativní část všeho patří už do 1. TestFlightu, vypnutá přepínačem.** Každá změna projektu Xcode nebo pluginů stojí Vojtu nový kód schvalovače.
6. Funkci smí do seznamu přidat nebo z něj vzít jen Vojta. Návrhy jsou na konci oddílu 2.

| Datum | Appka | Výjimka | Důvod | Vojtova slova |
|---|---|---|---|---|
| 24. 12. 2026 | Mapemo | F5 Karty: fotku mají z měst jen hlavní města, ostatní města kartu bez fotky | velikost balíku (asi 20 MB) a shánění fotek s volnou licencí | „Ano“ na otázku „Platí karty podle návrhu, s fotkou jen u hlavních měst?“ |

### Na obrazovce jen to, co hráč zrovna potřebuje (Vojta, 26. 12. 2026)

„Na obrazovkách má být jen info nezbytné pro uživatele. Nic navíc, chceme to víc simple - je to platfomní informace.“ Platí pro všechny appky i hry, hotové i rozdělané.

- **Zkouška pro každý text, číslo a ikonu:** co s ním hráč teď udělá, nebo co by bez něj nepochopil? Když nic, vynechat. Nezmenšovat a nedávat šedě. Patří do kontroly každé nové nebo změněné obrazovky.
- **Na obrazovku nepatří:** vnitřní názvy stupňů a režimů, stejná informace podruhé, vysvětlení toho, co je vidět, a číslo, podle kterého se nic nerozhodne.
- **Podrobnosti a zajímavosti** jsou o klepnutí dál. Vysvětlivka (legenda, nápověda) se ukáže poprvé, potom jen na vyžádání.
- **Zůstává vždy:** cena, co se stane před nákupem a smazáním, chyba a co s ní, autor a licence fotky, popisky pro čtečku.
- Text se vejde celý, nebo tam není. Nikdy uříznutý řádek pod tlačítky, ani na malém telefonu a při písmu 130 %.
- Co Vojta schválil nebo co učí, se samo neodstraňuje: napřed obrázek před a po přes Minii.
- Znění je sladěné s návrhem pro Smaragd (~/minie/data/hlaseni/smaragd-jen-nezbytne.md), který 26. 12. čeká na Vojtovo OK. Když ho upraví, upravit i tady.
- Hotovo, když: kritik prošel obrazovku prvek po prvku a u každého má odpověď.

## 2. Funkce

U každé: **co dělá** · **vzor** · **hotovo, když** · **kdy**. „TF1“ = 1. TestFlight, „vydání“ = před vydáním v obchodě.

### A. První minuty

**A1 Onboarding a první návštěva bez účtu** · TF1
- Otevře se rovnou hra a první úkol. Žádné přihlášení, výběr jazyka, výklad ani dialog. Jedna nápověda = jedna věta, zmizí až po povedené akci. Další věci se ukážou, až je hráč potřebuje. Přerušená první návštěva pokračuje, kde skončila.
- Vzor: `zakazky/hvezdarna/ONBOARDING.md` (kroky a zásady), M/`hra/navsteva.js` (první obsah podle místa), P/`app/prvni.js` (malá čistá verze).
- Hotovo, když: po „Start as a new user“ jde první úkol dokončit bez jediného dialogu a tři umělí hráči ho dokončí bez rady.

**A2 Start bez bliknutí** · TF1
- Úvodní obrazovka telefonu, pozadí WebView i první snímek hry mají stejnou barvu. Data a texty se stahují souběžně, žádné umělé čekání.
- Vzor: M/`hra/index.html` (preload), M/`testy/test_start.py` (strop velikosti a počtu souborů), M/`capacitor.config.json` (`backgroundColor`).
- Hotovo, když: test hlídá strop startu a na záznamu obrazovky z telefonu není bílý ani prázdný snímek.

**A3 Velikost písma a přístupnost** · TF1
- Písmo roste s telefonem i na iPhonu (web to sám neudělá) a jde zvolit v Nastavení. Tlačítka aspoň 44 px, názvy pro čtečku, nic jen barvou.
- Vzor: M/`hra/hra.js` (`systemovePismo`, `nastavPismo`), pravidla P1 až P5 v `pravidla/RECENZE.md`.
- Hotovo, když: na 320 px při 200 % v nejdelším jazyce nic nepřetéká a změna písma v iPhonu se v appce projeví.

**A4 Omezený pohyb** · TF1
- Řídí se telefonem a jde zapnout i v Nastavení. Animace se změní ve střih, nic nepulzuje.
- Vzor: M/`hra/hra.js` (`klidPohyb`, přepínač `n-pohyb`).
- Hotovo, když: se zapnutou volbou se nic nehýbe samo a hra jde dohrát.

**A5 Tablet a na šířku** · tablet TF1, telefon na šířku před vydáním
- Na tabletu a skládačce je rozložení pro širokou obrazovku, ne roztažený mobil. Telefon je v obou appkách nativně zamčený na výšku, na šířku se ukáže jen iPad a web.
- Vzor: M/`hra/hra.css` (600 a 840 px), pravidla R7, R10 a R12.
- Hotovo, když: snímky na 390, 768 a 1280 px a na 844 × 390 nemají přetečení a hlavní akce je vidět.

### B. Zvuk a dotek

**B1 Zvuk a hudba** · TF1
- Zvuk vzniká až po zvednutí prstu, respektuje tichý režim a nechá hrát cizí hudbu („ambient“). Po hovoru a zámku se obnoví. Efekty a hudba mají vlastní vypínač. Chyba zvuk nemá.
- Vzor: P/`app/zvuk.js` (na ničem nezávisí), měření pro iPhone M/`hra/vyvojar.js` (Sound). Vojta potvrdil zvuk na iPhonu u Mirasek.
- Hotovo, když: projdou testy zvuku (P/`testy/sluzby_test.mjs`) a na iPhonu zvuk hraje, po zámku se vrátí a v tichém režimu mlčí.

**B2 Vibrace** · TF1
- Jen jemné druhy při úspěchu a výběru, chyba nevibruje. Vypínač v Nastavení. Bez motorku tiše nic.
- Vzor: P/`app/haptika.js`.
- Hotovo, když: vypnutá nevolá most ani jednou (test) a na telefonu je cítit.

### C. Nastavení a Developer

**C1 Nastavení** · TF1
- Zvuky, hudba, vibrace, pohyb, písmo, jazyk, upozornění, soukromí a reklama, obnovit nákupy (může být v obchodě), napsat vývojářům, titulky a licence, smazat postup, verze. Změna platí hned a přežije zavření.
- Vzor: M/`hra/index.html` (`#nastaveni`), M/`hra/hra.js` (`obnovNastaveni`). Mazání postupu s potvrzením: P/`app/nastaveni.js`.
- Hotovo, když: každý řádek po restartu drží volbu a řádek, který nic nedělá, není vidět.

**C2 Developer** · TF1
- Anglicky, v Nastavení. **Start as a new user** (napřed záloha, další mazání ji nepřepíše), **Restore my progress**, posun dne, odemknout vše, kopie stavu do schránky, stavy zkušebního obchodu a reklamy, zvuk.
- Vzor: M/`hra/vyvojar.js` (smaže všechna úložiště i upozornění dřív, než hra něco přečte), P/`app/vyvojar.js` (kopie stavu, malý rozsah).
- **Pro obchod:** v ostrém sestavení kód vůbec není, nejen skrytý. Žádných 7 klepnutí. Vzor M/`hra/vydani.py`.
- Hotovo, když: nový uživatel = čistá instalace, obnova vrátí totéž (M/`testy/test_novy_uzivatel.py`) a test ostrého balíku Developer nenajde (M/`testy/test_vydani.py`).

**C3 Verze a sestavení v Nastavení** · TF1
- Verze, číslo buildu a krátký hash commitu, ať je ze snímku jasné, co hráč má.
- Vzor: **není**, Mirasky ukazují jen „1.0 · debug“. Návrh: číslo buildu z `@capacitor/app` (`App.getInfo`), hash dosadit při `git archive`; nevyzkoušeno.
- Hotovo, když: hash v appce sedí s `~/minie/stav/testflight*.json`.

### D. Peníze a souhlasy

Ceny a ceník schvaluje jen Vojta. Účty, smlouvy a ID zakládá on.

**D1 Reklamy** · testovací a vypínatelné TF1, skutečná ID vydání
- **Vypínač** pro platformu. Ve zkušebním sestavení jen testovací ID Googlu, v ostrém bez vlastních ID žádné volání.
- **V první návštěvě žádná.** Pak až po souhlasu, nikdy uprostřed hraní. Bez reklamy nezůstane prázdné místo.
- **Odměna za reklamu:** hráč ji spustí sám, předem vidí přesnou odměnu, má denní strop, odměna se hned uloží. Přeskočení nic nebere.
- Vzor: M/`hra/admob.js` (pořadí a ID), M/`hra/reklama.js` (kdy smí být), M/`hra/banner.js` (místo v obsahu), M/`hra/hra.js` (`jasnaPovolena`).
- Hotovo, když: projdou M/`testy/test_admob.py` a `test_reklama_banner.py` a sestavení bez reklamy nezavolá AdMob ani jednou.

**D2 Souhlasy a soukromí** · TF1
- Google (UMP) → sledování Applu (jen iPhone) → start reklamy. Ptá se jednou, od 2. návštěvy, na výsledku. Odmítnout je stejně snadné. V Nastavení věta o stavu a změna volby. Poloha se reklamě nedává.
- `PrivacyInfo.xcprivacy` a texty žádostí ve všech jazycích odpovídají skutečným pluginům. **Zásady soukromí jsou řádek v Nastavení každé appky** (Apple ho vyžaduje, Minie 25. 12.). Adresa na webu je jedno nastavení appky; dokud není, řádek otevře zásady uložené ve hře, vyrobené skriptem z textu Vydavatelství, ne psané podruhé. Vzor: P/`app/zasady.js`, P/`skripty/zasady.py`, `ZASADY` v P/`app/verze.js`. Před vydáním vyplnit jen `ZASADY` adresou webu, řádek pak otevře úplné zásady tam. **Jméno a adresa správce nesmí do repa ani do hry**, jsou jen na zveřejněném webu; na jeho vyplněnou kopii se skript nepouští.
- Vzor: M/`hra/soukromi.js`, M/`ios/App/App/PrivacyInfo.xcprivacy`, M/`testy/test_soukromi.py`, `test_xcode_1_0.py`.
- Hotovo, když: každý stav souhlasu má pravdivou větu a tlačítko jen tam, kde má co udělat.

**D3 Nákupy** · atrapa a nativní most TF1, zkouška v Sandboxu vydání
- Zkušební obchod umí koupeno, zrušeno, čeká na rodiče, chybu, vrácení a pomalou síť. V ostrém sestavení není. **Vypínač** pro platformu.
- Cena jen z obchodu. Koupené se zapíše až po ověření podpisu. **Obnovit nákupy** je vždy po ruce. Vrácené peníze položku zase zamknou.
- Vzor: M/`hra/nakupy.js` (ostrý, stejné rozhraní jako atrapa), M/`hra/nakupy-zkusebni.js`, M/`hra/obchod.js`, M/`ios/App/App/ObchodPlugin.swift`. Android most zatím není.
- Hotovo, když: projde M/`testy/test_nakupy.py` a v Sandboxu na iPhonu nákup, zrušení, obnovení a vrácení.

**D4 Zámky** · TF1, výchozí vše otevřené
- Jediné místo rozhoduje, co je zamčené. Zamčení jde vyzkoušet v Developeru. Co hráč už získal, mu zůstane.
- Vzor: E/`app/zamky.js`.
- Hotovo, když: přepnutí zámku nikde jinde nemění kód a rozehraný obsah zůstane hratelný (test).

**D5 Měření** · vydání, za vypínačem `MERENI`, výchozí vypnuto (Vojta 24. 12. na návrh Firebase se souhlasem hráče: „Ano připrav“)
- **Nejdřív souhlas.** Bez Ano se knihovna nespustí a nic neodejde. Ano a Ne jsou stejně výrazné, zavření je Ne. Jen od 16 let. Vypínač „Měření hry“ v Nastavení, odvolání smaže i číslo instalace.
- Souhlas s reklamou není souhlas s měřením. Dvě otázky nikdy po sobě, reklama a měření nikdy ve stejné návštěvě.
- Jediné místo, odkud se posílá, s pevným seznamem událostí. Nikdy jméno, poloha z telefonu, datum narození, volný text ani reklamní identifikátor.
- **A/B testy jen na vzhled, text a pořadí,** nikdy obtížnost, ceny ani odměny. Varianta drží, bez sítě a souhlasu platí výchozí, start na server nečeká.
- Developer: poslední události, stav souhlasu, ruční varianta.
- Vzor: `~/kod/mirasky-mereni` větev `mereni` (`hra/mereni.js`), zadání `zakazky/mereni/ZADANI.md`, texty `~/kod/studio/SOUKROMI-MERENI.md`.
- Hotovo, když: síťový záznam ukáže, že nic neodejde při prvním spuštění, po Ne ani po vypnutí, a sedí štítky v obchodech, `PrivacyInfo` i zásady.
- Appky, které hrají hlavně děti: knihovny pro reklamu ani měření nedávat, dokud to neprověří Vydavatelství.

### E. Postup a data

**E1 Ukládání a záloha** · TF1
- V appce Capacitor Preferences, na webu localStorage. Zápis se sloučí, při odchodu proběhne hned. Vedle leží poslední dobrý stav. Poškozený stav hru neshodí, zálohu nepřepíše a hráč se to dozví. Starší verze se převede, novější se nepřepíše.
- Vzor: P/`app/ulozeni.js`. Obrazovka „načetla se záloha“: M/`hra/hra.js` (`ukazChybu`).
- Hotovo, když: projdou testy poškození, plného úložiště a starší verze (P/`testy/sluzby_test.mjs`) a uložení z verze v TestFlightu se načte v nové.

**E2 Přenos na jiný telefon** · **za přepínačem, vypnuto, rozhodl Vojta 25. 12.** („Přesun postupu v obou appkalch dek za feature flag. To tam teď být nemusí.“) Není to dluh před vydáním. Vypnutý = nikde řádek, tlačítko ani zmínka v textech, v žádném jazyce; kód a testy zůstávají, zapnout jde v Developeru.
- Bez účtu: kód ke zkopírování, náhled před přepsáním. V kódu nejsou nákupy, vzkazy, poloha ani soukromé údaje, pokud je hráč sám nepřidá.
- Vzor: M/`hra/prenos.js`, S/`profil.js`.
- Hotovo, když: kód z jednoho telefonu obnoví na druhém stejný postup a cizí nebo poškozený kód nic nepřepíše.

**E3 Offline** · TF1
- Celé jádro hraje bez signálu a nic nečeká na síť. Bez sítě se neptá na souhlas a nenabízí reklamu ani nákup.
- Vzor: sestavení bez cizích adres P/`skripty/sestav_app.py`, chování M/`hra/hra.js` (`navigator.onLine`).
- Hotovo, když: v režimu letadlo jde appku otevřít, dohrát a uložit.

**E4 Chyby a diagnostika** · TF1
- Nenačtený kus hry ukáže větu a „Zkusit znovu“, nikdy prázdno. Když se hra nespustí, na obrazovce je příčina, jde ji vyfotit. Nic se neposílá samo.
- Vzor: M/`hra/index.html` (`#diag`), M/`hra/hra.js` (`ukazVypadek`), P/`app/app.js` (`start().catch`).
- Hotovo, když: smazaný soubor v sestavení skončí hláškou, ne prázdnou obrazovkou.

### F. Proč se vrátit

**F1 Denní důvod k návratu** · TF1
- Jeden jasný úkol na dnešek s koncem. Vynechaný den nic nebere, strop brání dluhu.
- Vzor: P/`jadro/opakovani.js` a karta Dnes v P/`app/atlas.js`; denní výběr se sérií bez trestu M/`hra/denni.js`.
- Hotovo, když: simulace 30 dní pauzy nic nesmaže a nezvětší dávku (P/`testy/uceni_test.mjs`).

**F2 Opakování a hvězdičky** · TF1
- 1 až 3 hvězdičky za přesnost, rekord se jen zlepšuje. Hotové se vrací s rozestupy. Hvězdička je společná ze Smaragdu (`#hvezda`, `#hvezda-plna`).
- Vzor: P/`jadro/opakovani.js`; hvězdičky a rekordy M/`hra/rekordy.js`, M/`hra/ceny.js`.
- Hotovo, když: horší pokus nic nesníží a text říká totéž, co hvězdičky.

**F3 Upozornění** · nativní část TF1, texty vydání
- Místní, bez serveru, nejvýš jedno denně, nikdy 22:00 až 7:00. Vlastní otázka po první dobré zkušenosti, pak teprve systémová. Jde zapnout i vypnout v Nastavení. Tři ignorovaná = klid.
- Vzor: M/`hra/upozorneni.js` (čistý plán), S/`upozorneni.js`, M/`testy/test_upoz_nastaveni.py`.
- Hotovo, když: test na 48 hodin dá nejvýš jedno denně mimo noc a na telefonu jedno skutečně přijde.

**F4 Sdílení** · vydání
- Obrázek výsledku 1080 × 1350, napřed náhled. Bez přezdívky, polohy a data.
- **Všechno sdílené nese jméno appky a její ikonu** (Vojta 26. 12.: „vždy při sharu musí být jméno appky a její ikona“). Společná patička: ikona a jméno, čitelné i v malém náhledu ve zprávách, nic nezakrývají. Výslovná výjimka z „jen to, co hráč potřebuje“: na sdíleném obrázku značka zůstává vždy. Sdílený text má v sobě jméno appky.
- Obrázek smí ven jen přes `doPNG()` v `paticka.js` (stejný soubor v M/`hra/` i P/`app/`). Test `sdileni_test.mjs` neprojde, když patička chybí nebo se obrázek vyrábí jinudy.
- Vzor: M/`hra/sdileni.js`. V appce na Androidu neověřeno.
- Hotovo, když: na iPhonu i Androidu dorazí obrázek s ikonou a jménem do Zpráv.

**F5 Karty** · mechanika TF1, obsah postupně do vydání
- Ke každé věci, kterou hráč ve hře získá, patří karta: fotka, krátký text a zdroj. Zamčená ukáže jen jméno a jak ji získat, žádná fakta. Odemkne se sama po získání a zůstane. Otevření karty se nikam nepřipojuje. Věc bez hotové karty prostě kartu nemá, nikdy prázdný rámeček. (Vojta 24. 12.: „Uděláme ke každé zemi, řece, městu, čemukoliv kartu taky? Jako v Mirasky?“)
- Vzor: M/`hra/karty_rozdel.py` (základ a texty po jazycích, načítají se až při otevření), M/`hra/stranky.js` a M/`hra/messier.js` (karta, fotka, kredit), M/`data/karty/`.
- Hotovo, když: každá fotka má kredit a licenci s komerčním užitím, každé tvrzení zdroj, texty jsou ve všech jazycích sady a test najde chybějící i přebývající soubor.

### G. Hlas hráče

**G1 Zpětná vazba** · TF1
- „Napsat vývojářům“ v Nastavení: druh a text, bez hvězdiček. Zůstává v telefonu, dokud ji hráč sám nepošle. Statistiky jen místně, jdou vypnout a smazat.
- **Adresa (Vojta 25. 12.):** „Napsat vývojářům“ otevře hráčovu poštu s hotovou zprávou, v předmětu jméno a verze hry, odešle ji hráč sám. Vedle je adresa s „Kopírovat adresu“ pro telefon bez pošty. Každá appka má vlastní adresu na jednom místě ve svém nastavení, nikdy ve společném kódu: Mirasky `hra/vydani.js` (miraskyapp@gmail.com), Mapemo `app/verze.js` (mapemoapp@gmail.com). Test hlídá, že ve hře není jiná. Nová appka: adresu dodá Vojta, účty nezakládáme.
- Vzor: M/`hra/vzkazy.js`, S/`analytika.js`.
- Hotovo, když: vzkaz jde napsat, poslat i smazat a bez klepnutí nic neodejde.

**G2 Hodnocení v obchodě** · nativní část TF1, odkaz vydání
- Řádek v Nastavení vede na stránku recenze. Systémová výzva po úspěchu, ne v 1. návštěvě, ne po reklamě a nákupu, nejvýš jednou za 14 dní. Žádná otázka na spokojenost předem, žádná odměna.
- Vzor: M/`hra/obchody.js`, M/`hra/vyzva.js`.
- Hotovo, když: projde M/`testy/test_hodnoceni.py` a bez ID appky je řádek v ostré verzi skrytý.

### H. Jazyky a obsah

**H1 Jazyky** · čeština a angličtina TF1, 20 jazyků vydání
- Volba hráče → jazyk telefonu → angličtina. Texty mimo kód, množná čísla podle jazyka, arabština zprava. Změna platí hned.
- Vzor: M/`hra/texty/`, S/`i18n.js`; malá verze P/`app/nastaveni.js` (`vytvorT`).
- Hotovo, když: test najde stejné klíče a čísla ve všech jazycích a žádný použitý klíč nechybí.

**H2 Kontrola obsahu** · TF1
- Dvě vrstvy: skript hlídá tvar a rozpory, **samostatná kontrola faktů** čte jména a tvrzení proti zdrojům. U Mapema našla chyby ve jménech a pomůckách, které testy pustily (E/ `9e85d43`, `363d26b`).
- Vzor: P/`skripty/over_obsah.mjs`; u Mirasek tvrzení s citací v M/`data/karty/`.
- Hotovo, když: každá sada obsahu má záznam, kdo ji proti čemu zkontroloval, a opravy jsou v commitu.

**H3 Licence a zdroje** · TF1
- Jen zdroje s komerčním užitím. Titulky v appce v jazyce hráče, celé texty licencí v repu, licence písem v balíku.
- Vzor: M/`data/licence/`, M/`hra/zdroje.js`, písma P/`skripty/sestav_app.py`.
- Hotovo, když: každý soubor cizího původu má řádek v titulcích.

### I. Sestavení, ověření, obchod

**I1 Projekty iOS a Android** · TF1
- Jeden web pro obě platformy, vždy stejný a nejnovější. Přestaví se před každým buildem. Nativní pluginy ze skupin D, F a G jsou v projektu od začátku.
- Vzor: P/`skripty/kontrola_native.py`, P/`skripty/pred_buildem.sh`, P/`testy/native_test.py`, M/`package.json` (sada pluginů).
- Hotovo, když: kontrola hlásí shodu webu, iOS a Androidu a obě appky se přeloží.

**I2 Ikona a snímky** · ikona TF1, snímky do obchodu vydání
- Ikona bez průhlednosti pro iPhone, vrstvená a jednobarevná pro Android. Snímky ze skutečné hry, jazyk po jazyku.
- Vzor: M/`skripty/ikony_nativni.py`, P/`navrhy/skripty/ikona_final.py`.
- Hotovo, když: projde test ikon a snímek plochy telefonu (světlá, tmavá, tónovaná) schválí Design.

**I3 Testy** · TF1
- Celá sada jedním příkazem, bez sítě. Čistá logika bez DOM. Ostrý i zkušební balík se zkouší jako soubor, ne jen zdroj.
- Vzor: P/`testy/`, M/`testy/`.
- Hotovo, když: vše prošlo před commitem a každá opravená chyba má test.

**I4 Umělí hráči** · TF1
- Po každé funkci 3, před TestFlightem a před vydáním všech 12, vždy na skutečném sestavení.
- Vzor: skill `uzivatelsky-test`, `pravidla/hraci/HRACI-12.md`.
- Hotovo, když: u hlavního úkolu všichni našli, pochopili a dokončili, s důkazem.

**I5 Nahrávání do TestFlightu** · TF1
- Noční rutina staví jen z commitu. Kontroluje otisky projektu a pluginů. Jejich změna = nový kód schvalovače od Vojty. V hlavní větvi jen hotové věci. Do obchodu nahrává zvláštní režim, k recenzi posílá jen Vojta.
- Vzor: `~/minie/skripty/testflight-mapemo.sh`, `testflight.sh`, P/`sprava/`.
- Hotovo, když: `~/minie/stav/testflight*.json` má stav hotovo a commit, který jsme chtěli.

**I6 Kde se nevydává** · vydání
- Jeden seznam zemí s důvodem v zakázce. V obchodě vypnout automatické přidávání nových zemí. Obsah se podle země nevypíná.
- Vzor: `~/kod/vyzkum/prilezitosti/slepe-mapy/hranice/ROZHODNUTI-HRANIC.md` (17 zemí a území).
- Hotovo, když: nastavení v obou obchodech sedí se seznamem (snímek od Vojty).

### Návrhy navíc (nejsou v seznamu, rozhodne Vojta)
1. **Karta „Další hry“** pro křížovou propagaci. Rozhraní má S/`promo.js`, zapnout až s druhou vydanou appkou.
2. **Strop velikosti** stažení hlídaný při sestavení (M/`skripty/sestav_native.py`, 50 MB).
3. **Zkouška přechodu**: uložení z poslední verze v TestFlightu jako trvalý test (M/`testy/stara_ulozeni.json`).
4. **Klidný režim** bez čísel a odměn, jako Zen v Miraskách.
5. **Zálohování kódem v souboru**, ne jen kopírováním textu.

## 3. Poučení z chyb (projít před každým TestFlightem)

- [ ] **`scrollEnabled: false`** vypne na iPhonu posun celé stránky a web to neukáže. Jen pro appky, které posouvají vnitřní prvek (u Mirasek je vypnutý správně, u Mapema nesmí být).
- [ ] **Dočasná složka testu** je pro každý běh vlastní (`mktemp -d`). Dva běhy si jinak přepíšou výsledky.
- [ ] **Výsledek se čte z výpisu, ne z návratového kódu.** `testy/vse.sh` posílá testy do `grep` a `tail`, takže kód 0 nic nedokazuje. Chybějící skupina je taky chyba.
- [ ] **Sestavení běží i v podsložce webu.** Cesty `../` fungují jen v kořeni.
- [ ] **Před `location.reload()`** zapsat a ověřit čtením. V appce jde zápis přes most a nestihne se (M/`hra/prepnuti.js`).
- [ ] **Hlavní větev = noční TestFlight.** Rozdělané věci patří do vlastní kopie.
- [ ] **Smaragd a sit-sdk se do balíku berou z pracovní složky**, ne z commitu. Před nahráním ověřit, že v nich není rozdělaná práce.
- [ ] **Nový soubor ve Swiftu** se u nás poprvé přeloží až při nahrávání. Počítat s jedním pokusem navíc.
- [ ] **`DEVELOPMENT_TEAM`** z Xcode nikdy necommitovat, změní otisk projektu.
- [ ] **`grep -q` za rourou** s `pipefail` náhodně padá. Výstup napřed uložit.
- [ ] **Id ve stránce s předponou** (`m-`), jinak se potkají s ikonami Smaragdu.
- [ ] **Zkouška nesmí přepsat uloženou hru**: v Miraskách `?test=1` zapisuje jen do paměti.
- [ ] **Úklid nepoužitých modulů** v ostrém sestavení může vyhodit i potřebný. Zkoušet ostrý balík.
- [ ] **Zvuk** ověřit na skutečném iPhonu i v tichém režimu.
- **Obchodní sestavení se v testech opravdu spouští** (Mapemo 26. 12.): vypnuté přepínače nechávají pole ve stavu prázdná a zkušební verze takovou chybu nechytí. Každá appka má test, který v obchodní verzi odehraje první kolo a projde hlavní obrazovky (vzor mapy/testy/obchodni_test.mjs).

## 4. Kde jsme: Mirasky a Mapemo

✓ = v kódu, ◐ = částečně, ✗ = chybí. Soubory jsou v oddílu 2, tady jen jiné. ✓ neznamená ověřeno na telefonu.
**Termín vydání nebrzdí nové funkce (Vojta 25. 12.).** Co je schválené, staví se hned, za přepínačem. Odhady v minutách a hodinách podle naměřených časů (přehled karet 22 min, přenos a sdílení 24 min, příprava jazyků 19 min, bez kontroly vedoucí). Zvlášť se uvádí jen čekání na cizí: Apple, Google, smlouvy. „Nativní“ = jedna společná nativní verze, čeká na Vojtův kód.

| Funkce | Mirasky | Mapemo | Mapemo do kdy |
|---|---|---|---|
| A1 Onboarding | ✓ `hra/navsteva.js` | ◐ `app/prvni.js`: hraje se hned, vedení po krocích chybí | další, po Výzkumu a Designu |
| A2 Start | ✓ `testy/test_start.py` | ◐ stejná barva `capacitor.config.json`, bez preloadu a stropu | další |
| A3 Písmo | ✓ `hra/hra.js` | ◐ rem ano, velikost z iPhonu se nečte, volba chybí | další |
| A4 Omezený pohyb | ✓ | ◐ jen podle telefonu (`app/app.js` `klid`) | další |
| A5 Tablet, na šířku | ✓ `hra/hra.css` | ◐ na šířku ano (`app/app.css`), tablet bez vlastního rozložení | vydání |
| B1 Zvuk | ✓ `hra/zvuk.js` | ✓ `app/zvuk.js` | |
| B2 Vibrace | ✓ `hra/hra.js` `hapt` | ✓ `app/haptika.js` | |
| C1 Nastavení | ✓ | ◐ `app/nastaveni.js`: chybí pohyb, písmo, upozornění, reklama, vzkaz, licence, verze | postupně s funkcemi |
| C2 Developer | ◐ chybí kopie stavu | ◐ `app/vyvojar.js`: chybí stavy obchodu a reklamy; ostrá verze ho vypne, ale soubor v balíku zůstane | další, ostrý balík do vydání |
| C3 Verze a hash | ◐ jen „1.0 · debug“ | ✗ | další |
| D1 Reklamy | ◐ hotové s testovacími ID, vlastní ID prázdná (`hra/vydani.json`) | ✗ připravená reklama vyňatá (tag `nativni-s-reklamou`), návrh výjimky čeká na Vojtu | nativní |
| D2 Souhlasy | ◐ chybí adresa zásad, do té doby řádek není | ◐ `PrivacyInfo.xcprivacy`, zásady v Nastavení (uložené ve hře), chybí adresa a správce; souhlas není | nativní |
| D3 Nákupy | ◐ iPhone v kódu, nákup na telefonu neověřený; Android ne | ✗ jen přepínač | nativní, ceny po Vojtovi |
| D4 Zámky | ✓ `hra/oblohy.js` `vlastni` | ◐ `app/zamky.js` jen v E/ | další |
| D5 Měření | ◐ postavené mimo hlavní větev, vypnuté, bez balíčků a účtu | ✗ návrh výjimky: první vydání bez měření i bez reklamy (D1), rozhodne Vojta | kód hotový, čeká na účet a výběr otázky |
| E1 Ukládání | ✓ sit-sdk + `hra/hra.js` | ✓ `app/ulozeni.js` | |
| E2 Přenos | za přepínačem, vypnuto (Vojta 25. 12.) | za přepínačem, vypnuto (Vojta 25. 12.) | není dluh |
| E3 Offline | ✓ | ✓ vše v balíku; režim letadlo na telefonu neověřen | |
| E4 Chyby | ✓ | ◐ `app/app.js`: jen chyba při startu | další |
| F1 Denní důvod | ✓ `hra/denni.js` | ✓ karta Dnes `app/atlas.js` | |
| F2 Opakování, hvězdičky | ✓ `hra/ceny.js`, hvězdička zatím vlastní | ✓ `jadro/opakovani.js` | |
| F3 Upozornění | ✓ `hra/upozorneni.js` | ✗ | nativní |
| F4 Sdílení | ◐ Android neověřen | ✗ | vydání |
| F5 Karty | ✓ souhvězdí, Messier, roje | ✗ | po vzhledu a městech, obsah průběžně |
| G1 Zpětná vazba | ✓ `hra/vzkazy.js` | ✗ | další |
| G2 Hodnocení | ◐ čeká na ID (`hra/obchody.js`) | ✗ | nativní, odkaz do vydání |
| H1 Jazyky | ✓ 20, část nečetl rodilý mluvčí | ◐ 2 (`app/texty/`) | vydání |
| H2 Kontrola obsahu | ✓ `data/karty/` | ◐ opravy jen v E/, záznam o kontrole v repu není | další |
| H3 Licence | ✓ `hra/zdroje.js` | ◐ Natural Earth v Nastavení, licence písem jen v balíku | další |
| I1 iOS a Android | ✓ | ◐ projekty jsou, pluginy jen základní (`package.json`) | nativní |
| I2 Ikona, snímky | ◐ ikona ano, úplnost snímků do obchodu neověřena | ◐ ikona ano, snímky ne | vydání |
| I3 Testy | ✓ `testy/` | ✓ `testy/vse.sh` | |
| I4 Umělí hráči | ✓ | ◐ pět hráčů před 1. TestFlightem, ne všech 12 | před dalším |
| I5 TestFlight | ✓ build 20261224.1121 | ✓ build 20261224.1322 | |
| I6 Kde se nevydává | ◐ Čína a Vietnam jen v zápisu, seznam není | ◐ seznam má Výzkum, v zakázce není | vydání |

### Co Mapemu chybí, v pořadí práce

**1. Hned, jen kód appky**
1. Velikost písma podle iPhonu a volba v Nastavení, přepínač pohybu
2. Verze, číslo buildu a hash v Nastavení
3. Napsat vývojářům a místní statistiky
4. Titulky a licence jako vlastní stránka
5. Chyba za běhu ukáže větu, ne prázdno; preload a strop startu
6. Zámky a opravený obsah z E/ (přijdou s příští verzí)
7. Zkušební obchod a reklama v Developeru, vypnuté přepínačem

**2. Čeká na Výzkum a Design**
8. Onboarding po krocích
9. Hezčí vzhled, k němu rozložení pro tablet a místo pro reklamu

**3. Nativní změny, všechno do jedné verze (jeden kód od Vojty)**
10. Reklama: AdMob, ID appky, `SKAdNetwork`, vlastní banner (Swift a Kotlin)
11. Souhlas Googlu a Applu, texty žádostí po jazycích, nový `PrivacyInfo`
12. Nákupy: most StoreKit 2 (`ObchodPlugin.swift`)
13. Místní upozornění
14. Systémová výzva k hodnocení
15. Sdílení, jen pokud ho Android bez pluginu neumí (napřed ověřit)

**4. Čeká na Vojtu**
16. Ceník a co je zdarma. Bez něj jde postavit atrapa, ne produkty v obchodě.
17. Kód schvalovače pro bod 3, ID reklam, adresa zásad soukromí

**5. Před vydáním**
18. ~~Přenos na jiný telefon~~ za přepínačem, vypnuto, rozhodl Vojta 25. 12.
19. Sdílení obrázku
20. Dalších 18 jazyků
21. Ostrý balík bez Developeru (soubor nesmí být uvnitř)
22. Snímky do obchodu, seznam zemí v zakázce, všech 12 hráčů

## 5. Společný kód, nebo vzor ke kopírování?

**Skutečný stav** (shodné neprázdné řádky, 24. 12.):

| Část | Mirasky | Mapemo | Shodných |
|---|---|---|---|
| zvuk | 276 | 157 | 41 |
| Developer | 245 | 84 | 6 |
| kontrola nativní shody | 53 | 59 | 33 |
| projektové testy Xcode | 131 | 209 | 12 |
| nahrávání do TestFlightu | 178 | 186 | 134 |
| `AppDelegate.swift` | 22 | 22 | 22 |

- **Mirasky** stojí na sit-sdk (ukládání, reklama, souhlas, upozornění, jazyky, přenos, zpětná vazba). Obrazovky k platformě ale drží `hra/hra.js` (3 464 řádků) a moduly jako `vyvojar.js` a `obchod.js` si z ní berou stav i prvky stránky.
- **Mapemo** sit-sdk nepoužívá. Má vlastní malé služby bez závislosti na obrazovkách, most k telefonu volá přímo.
- Už sdílené: sit-sdk (jen Mirasky) a Smaragd (obě).

| | Společný balíček hned | Vzor ke kopírování |
|---|---|---|
| Pro | oprava jednou pro všechny | rychlé, Mirasky se nedotkne |
| Proti | napřed rozebrat `hra.js` Mirasek těsně před vydáním; rozhraní podle dvou appek, které se liší | oprava se musí přenést ručně, kopie se rozejdou |

**Doporučení: vzor ke kopírování, a co už umí sit-sdk, brát ze sit-sdk beze změny.** Mirasky se před vydáním nepřestavují. Společný balíček až s třetí appkou, z částí, které se do té doby opravovaly dvakrát.

**První kroky**
1. Zkopírovaný soubor má v hlavičce `Vzor: <cesta> @ <commit>`. Oprava ve vzoru = úkol pro každou kopii.
2. Zkouška v kopii Mapema: napojit sit-sdk jen na reklamu, souhlas, upozornění a zpětnou vazbu, s `admob.js` z Mirasek. Ukládání Mapema zůstává jeho. Když to nejde bez změny sdk, zastavit a říct Minii.
3. Převzít `vydani.py`, `nakupy.js`, `nakupy-zkusebni.js`, `ObchodPlugin.swift`, `upozorneni.js`, `vyzva.js` a jejich testy.
4. Po vydání Mirasek sepsat, co se opravovalo dvakrát, a z toho navrhnout balíček. Změna sit-sdk jen se souhlasem Minie a zápisem v `zakazky/sit-her/ROZHODNUTI.md`.
