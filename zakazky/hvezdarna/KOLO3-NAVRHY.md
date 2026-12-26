# Mirasky: pět nových věcí (Vojta 26. 12. 2026, přes Minii: „Mirasky - všech 5.“)

Podklad: `~/kod/vyzkum/prilezitosti/kola-appek/2026-12-26-kolo3/MIRASKY.md`, obrázek `~/minie/data/hlaseni/mirasky-navrhy-3.jpg` (náčrt, ne závazný vzhled).
Pořadí: 1 Tip na večer, 2 Kniha nebe, 5 Hvězdy podle barvy. Potom 3 Domaluj postavu a 4 Otoč nebe, zkouška Výzkumu je hotová (26. 12.).
Každá věc má vlastní přepínač ve vydani.js (false), ve zkušebním sestavení zapnutý, vypínač v Developeru. S vypnutým se hra nemění. Bez nativních změn. Vše doma, nic není podmíněné pohledem na skutečnou oblohu a nic hráče neposílá ven. Texty ve 20 jazycích v líném JSON, hra.js a start mají strop na doraz. Smaragd.

## 1. Tip na večer
- Nahoře na mapě je vždycky **jen jedna věc**: karta s obrázkem, krátkým nadpisem, jednou větou a hlavním tlačítkem. Pod ní „Zmapovat nové“ a řádek „Další“, kde je zbytek dnešní nabídky (příběhy, zpaměti, moje, čas zopakovat, atlas). Nic nezmizí, jen se schová o klepnutí dál.
- Jedno pravidlo výběru, čistá funkce s testy, v tomhle pořadí: rozkreslené souhvězdí → příběh, kterému chybí jedno dostupné souhvězdí → Zpaměti (aspoň pět hotových, nejdéle nekreslené) → mlhovina, pokud ji dnes jde dostat → Moje souhvězdí (když ještě žádné nemá, nejvýš jednou za čtrnáct dní) → čas zopakovat → zmapovat nové. Dva večery po sobě nikdy stejný druh, rozkreslené má výjimku. Přednost mají jen první dva druhy, mezi ostatními vyhraje ten nejdéle nenabídnutý (oprava po zkoušce 26. 12.: jinak se střídaly jen dva). U Zpaměti obrázek ukazuje jen hvězdy bez čar. V jeden večer se tip nemění, po splnění přijde další.
- Důvod je pravdivý a konkrétní („Kreslil jsi ho před týdnem.“, „Do příběhu Andromeda chybí Cefeus.“). Když druh není k mání, prostě vypadne, hra nevysvětluje proč.
- Obrázek kreslí hra ze svých dat (společné nebeobraz.js), žádné nové soubory.
- Nový hráč (méně než pět hotových) má mapu jako dnes. Hlavní tlačítko na obrazovce je jen jedno.

## 2. Kniha nebe
- Dnešní album „Tvá mapa oblohy“ se rozšíří o oddíly: souhvězdí (jako dnes), mlhoviny a hvězdokupy, příběhy, vlastní souhvězdí. Žádná nová obrazovka. Vstup z profilu zůstává, přidat z atlasu.
- Objevená mlhovina má svou fotku (jen ty, co už ve hře jsou), jméno, druh a jednu větu z dnešních textů. Neobjevená je tmavé políčko se jménem a „ještě neobjevená“, bez návodu, bez výčitky. Hra si odteď pamatuje, které objekty hráč odkryl; dřívější odkryté doplnit, kde to z uložení jde poznat.
- Příběh po otevření přehraje dnešní příběh. Vlastní souhvězdí otevře svou kartu. Jméno od hráče zůstává v telefonu, nesmí do Sdílet.
- Dole počty („Mlhoviny 16 z 29, příběhy 2 z 9“).
- **Poslední stránka:** po 88 z 88 se jednou otevře závěr: celé hráčovo nebe na jedné stránce, datum prvního a posledního souhvězdí (jestli je hra zná), jedna klidná věta. Potom je v knize pořád. Kdo má 88 už dnes, dostane ji při příštím otevření mapy. Nenabízí nákup ani hodnocení.

## 5. Hvězdy podle barvy
- Krátká hra: pět hvězd ze souhvězdí, která hráč zná, přetáhnout nebo naklepat od nejžhavější po nejchladnější. Barvu i spektrum bere hra ze svého katalogu.
- Pořadí určuje spektrum. V pětici musí být mezi sousedy zřetelný rozdíl, hvězdy na hranici se nepoužijí. Po umístění se barva napíše i slovem, nespoléhat jen na barvu (barvoslepost, čtečka).
- Po sestavení jedna věta („Modrá hvězda je žhavější než červená.“). Číslo teploty neříkat, v datech není. Omyl se jen vrátí na místo. Známka není.
- Vstup v „Další“ a jako jeden druh Tipu na večer. Světlo podle zavedeného pravidla pro opakování, ne víc.
- Podklady, výběr pětic a vyřazené hvězdy: PODKLADY.md oddíl 5 a barvy.json (Výzkum, kolo 3). Hra řekne, že barvy jsou zesílené.
- **S tím opravit chybu v dnešní hře:** věta o barvě (hra/hra.js:1690, hra/okoli.js:222) odporuje naměřenému B−V u hvězd Avior, Izar, Aljanah, Albireo, Matar, Bunda. Najít příčinu (nejspíš spektrum průvodce), projít celý katalog, a kde si spektrum a B−V odporují, větu o barvě neříkat. Test na celý katalog.

## 3. Domaluj postavu
Podle `~/kod/vyzkum/prilezitosti/domaluj-a-otoc/README.md` (druhá podoba, domaluj.html jako vzor chování, ne vzhledu). Kresba v souřadnicích hvězd, uložení po každém tahu, guma, zpět, smazání s dotazem, strop 60 tahů po 300 bodech. Vidět na nebi u svých hvězd (stejný přepínač jako Moje souhvězdí), na kartě souhvězdí a v Knize nebe v oddílu Moje. Nabídne se po dokončení souhvězdí nejvýš občas a vždy z karty. Nehodnotí se, světlo nedává. Jen v telefonu: ne do Sdílet, měření ani hlášení chyb. Věta, kde je hlava, zatím jen u osmi souhvězdí ze zkoušky.

## 4. Otoč nebe
Podle téhož README (otoc.html). Obrys jen v rozcvičce, potom losované odhady „Drak: kam za pět hodin?“, po odhadu hráčův tip vedle pravdy a o kolik hodin a kterým směrem. Jen z dokončených souhvězdí, celé v záběru a nad obzorem, vždy v noci. Místo hráče, jih opačně, rovník svisle. Tah blízko středu se nepočítá. Bez známek a počítání chyb. Tlačítka po hodině pro čtečku. Přichází jen jako jeden druh Tipu na večer a v „Další“.
