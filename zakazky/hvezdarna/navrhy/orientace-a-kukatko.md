# Mirasky: orientace a Kukátko, vzhled (Design systém, 24. 12. 2026)

Doplňuje `volby-24-12-c-navsteva.md` a `volby-24-12-d-kukatko.md`, pravidla nemění. Smaragd se nemění, nové ikony nejsou.
Snímky a maketa: `orientace-okoli-snimky/`. Hvězdy jsou ze skutečných dat hry, kreslení je maketa přes běžící hru.

**Společná řeč obou obrazovek:** bílý kroužek (`--text`) = místo, které se hledá. Limetkový kroužek = tady začni, nebo nalezeno. Tečkovaně = kudy, plná limetka = nakreslil hráč.

## 1. Orientace
Pohled k obzoru, sever nebo jih svisle pod pólem. Nebe je `nebe` jako jinde, země je plocha `--plocha` s linkou 1 px `--text` 30 %. Žádné stromy ani zelená.

| Prvek | Vzhled |
|---|---|
| vodicí obrazec | čáry `--text` 45 %, 1,3 px, popisek 14 px `--text` 75 % |
| start | dnešní limetkový kroužek, poloměr 26 px |
| cesta | tečky [2, 7], 2 px, `--text` 70 %, až k cíli |
| cíl | kroužek poloměr 22 px, 2 px, `--text`. Na severu je v něm Polárka, na jihu je **prázdný** |
| popisek cíle | „Polárka“ nebo „Jižní pól“, 14 px, tučně. Vyhne se čárám a okraji (12 px), na snímcích se u trojúhelníku ještě kříží |
| trojúhelník | Canopus–Achernar plně 45 %, druhá strana tečkovaně 35 %. Hráč vede jen jednu čáru, od Canopu |

**Po zásahu,** v tomhle pořadí: čára a kroužek zezelenají, u trojúhelníku se druhá strana dokreslí sama, z cíle sjede k obzoru tečkovaná svislice (600 ms) s trojúhelníčkem 14 px a slovem „Sever“ / „Jih“ (18 px, tučně), dole věta a „Pokračovat“. S omezeným pohybem hned všechno najednou.

- Uznat konec tahu do 44 px od cíle nebo v okruhu z výpočtu, podle toho, co je větší. Čára pak doskočí na střed kroužku.
- Vedle: čára zmizí, tečky zůstanou, žádná hláška. Po druhém nezdaru nebo 10 s klidu tlačítko „Ukaž mi“, které čáru dokreslí. Je to i cesta pro čtečku a klávesnici.
- HUD: „Najdi sever“ / „Najdi jih“, bez podřádku a bez minimapy.
- **Nebe se po zásahu nemá hnout:** záběr počítá s výškou věty i tlačítka už při kreslení. Jediná výjimka je níž u malého displeje.

**Texty (cs)**
| Kde | Při kreslení | Po zásahu |
|---|---|---|
| Velký vůz | Prodluž čáru od Velkého vozu až k Polárce. | Pod tímhle místem je sever. Najdeš ho i bez kompasu. |
| Jižní kříž | Prodluž delší osu Jižního kříže. | Pod tímhle místem je přibližně jih. Najdeš ho i bez kompasu. |
| Canopus a Achernar | Veď čáru od Canopu do třetího rohu trojúhelníku. | stejně jako Jižní kříž |

Kasiopeju jsem nekreslila. Platí pro ni stejné prvky: limetkový kroužek u krajní hvězdy, tečky kolmo k Polárce.
Větu, že slabá souhvězdí z města nemusí být vidět, sem nedávat. Patří ke kreslení těch souhvězdí.

**Malý displej a velké písmo**
- Když jsou vodicí hvězdy blíž než 44 px (Kříž), kreslí se v přiblížení bez ohledu na obzor. Po zásahu se záběr oddálí, ať je obzor vidět.
- Při `.velke-pismo` HUD bez názvu (`.bez-jmena`) a bez slova u obzoru, je ve větě. Trojúhelníček zůstává.
- „Pokračovat“ přes celou šířku, 44 px.

## 2. Kukátko
**Tlačítko na výsledku:** řádek `a.radek`, „Co je vedle?“, vpravo „5 sousedů“ a po hledání „1 z 5“, šipka. Pod „Teď máš na“ a pruhem šetření, i ve sbaleném listu. Ne třetí tlačítko, ta už jsou dvě. Počet v množných tvarech jazyka (česky 4 sousedé, 5 sousedů; na snímku je tvar špatně). Když souhvězdí nemá souseda k nalezení, řádek se neukáže.

**Obrazovka**
- HUD: jméno dokresleného souhvězdí, podřádek „Sousedé: 1 z 5“. Dole už se počet neopakuje.
- Kroužek stojí uprostřed volné plochy mezi HUD a spodním textem. Poloměr 36 % šířky, nejvýš 150 px, na výšku se musí vejít celý. Linka 2,5 px. Výchozí pole je asi 26° na průměr.
- **Bílý, když se hledá, limetkový, když v něm soused je.** Kromě barvy to říká i jméno dole.
- Mimo kroužek jedna vrstva `nebe` 62 %. Hvězdy jednotlivě neztlumovat.
- Dokreslené souhvězdí a dřív nalezení: čáry `--text` 60 %, 1,5 px, pod ztlumením.
- Nalezený: celý tvar limetkou 2,5 px se září, i mimo kroužek, nad ztlumením. Nejjasnější hvězda má bílý kroužek poloměr 12 px. Jakmile z kroužku odjede, zešedne jako ostatní nalezení.
- Dole jméno (`h2`) a `.slabe` „Aldebaran, oranžová hvězda“. Hvězda bez vlastního jména: řádek vynechat. Místo je pevné, jméno se nekreslí do nebe, tak se nekříží s čarami.
- Než něco najde: „Posouvej nebe pod kroužkem.“
- „Hotovo“ dole uprostřed, 64 px, `--sklo-huste`. Kdykoli, vrací na výsledek.
- Nalezeno všechno: „To jsou všichni sousedé.“ a „Hotovo“ se změní na hlavní tlačítko.

**Chování**
- Za nalezené platí, když je v kroužku nejjasnější hvězda souseda, nebo aspoň dvě jeho hvězdy, po 300 ms. Rychlé přejetí nic nespustí.
- Při otevření se nesmí nic najít samo: nález platí až po prvním posunu nebe.
- Dva sousedi najednou: rozsvítí se ten, jehož hvězda je blíž středu.
- Po 10 s bez nálezu šipka u okraje kroužku k nejbližšímu nenalezenému (`.sipka-mimo`).
- Posouvá jeden prst, přiblížení dvěma smí zůstat. Šipky na klávesnici posunou o třetinu kroužku.
- Čtečka: `role="status"` na spodním textu, „Býk. Aldebaran, oranžová hvězda. Sousedé 2 z 5.“
- Zen: beze změny, nic se tu nehodnotí.

**Velké písmo:** kroužek se zmenší (320 × 640 px, 200 %: poloměr asi 89 px), text dole se neusekává. Záběr počítat s místem pro nález, ať kroužek při nálezu nezmění velikost. Maketa tohle při 200 % nedodržela, na snímcích se kroužek zmenší ze 106 na 89 px.

## Neověřeno
Celé je to maketa: gesta, prahy, doskok a pohyb nikdo nezkusil. Nenafocené: Kasiopeja, na šířku, arabština, „Ukaž mi“, šipka a všichni nalezení. Výsledek s řádkem „Co je vedle?“ jen na 390 px.
V arabštině se zrcadlí HUD a texty, **nebe nikdy**.

## Snímky ke kontrole
Obě obrazovky 390 px a 320 px při 200 % německy, Kasiopeja, na šířku, jeden stav arabsky, výsledek s „Co je vedle?“ i pruhem šetření.

## Změny po nočním testu (Továrna a Design systém, 24. 12.), platí před textem výš
- **Popisek cíle až po zásahu.** Při kreslení jen bílý kroužek a tečky, věta cíl nejmenuje: „Prodluž čáru od Velkého vozu až do kroužku.“
- **Nápověda v Kukátku po 5 s ukazuje tah prstu, ne polohu souseda.** Proto ne `.sipka-mimo` u okraje (ta jinde znamená „leží tam“), ale duch prstu jako v první návštěvě: limetková tečka 8 px vyjede ze středu kroužku směrem tahu o 60 % poloměru, 1,2 s, dvakrát, a zmizí při doteku. S omezeným pohybem stojící tečka a šipka od ní ve směru tahu.
- Sousedů je šest: „Sousedé: 1 z 6“.
- Nález: hvězda na čáře souseda v kroužku 0,4 s, nebo klepnutí na jeho jasnou hvězdu. Až po prvním posunu nebe.

## Změny po testu Výzkumu 267b094 (24. 12.), platí před textem výš
**Canopus a Achernar na dva tahy**
- 1. tah: limetkový kroužek u Canopu, bílý u Achernaru, mezi nimi tečky. Plná vodicí čára 45 % z tabulky odpadá, hráč by neměl co kreslit. Roh zatím není vidět.
- 2. tah: první strana zůstane plnou limetkou, limetkový kroužek se přesune k Achernaru, bílý prázdný se objeví v rohu, mezi nimi tečky.
- Po zásahu: třetí stranu (roh–Canopus) ukázat jen tečkovaně 35 %. Není limetková, hráč ji nekreslil.
- „Venku ho hledej na opačné straně, než je Orion a Sirius.“ je druhý odstavec `.slabe` pod hlavní větou. Záběr s jeho výškou počítá už při kreslení, ať se nebe po zásahu nehne.
- Při `.velke-pismo` obě věty najednou zakryjí obzor. Proto po sobě: hlavní věta a „Pokračovat“, pak na stejném místě druhá věta a „Pokračovat“.

**Dva sousedi jedním tahem**
- Rozsvítit oba, ne jen toho blíž středu: limetka znamená „nalezeno“ a dole jsou obě jména. Každý má bílý kroužek u své jasné hvězdy a zešedne, až sám odjede z kroužku.
- Dole dvě jména pod sebou, každé vlastní řádek `h2`, první ten blíž středu. Řádek o hvězdě se u dvou vynechá. Bez spojky „a“, nemusí se překládat.
- Místo dole počítat na dva řádky vždy, kroužek pak velikost nemění.
- Čtečka: „Býk. Blíženci. Sousedé 3 z 6.“
