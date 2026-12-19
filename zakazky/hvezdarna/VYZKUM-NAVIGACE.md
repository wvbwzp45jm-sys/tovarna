# Mirasky · výzkum navigace a HUD na mobilu

Výzkum (designérka), 19. 12. 2026. Zakázka od Vojty: „Rozložení prvků na mobilu trochu kulhá, počet světla je přikryt ovládáním mapy. Chybí mi tam úplně viditelný profil. Chybí mi tam někde nahoře logo a název appky. Možná i menu dole.“

- **Audit:** hra na `vyzkum.localhost:8765/projekty/tovarna/mirasky-hra/` (vlastní origin, čerstvý stav, po testu smazaný), 390 × 844, 360 × 780, 360 × 640, písmo 150 a 200 %. Snímky jsou v `navrhy/navigace/snimky-hra/`.
- **Náčrty:** `navrhy/navigace/v1-rohy.html`, `v2-lista.html`, `v3-profil-menu.html` (samostatné soubory ze `sestav.py`, stav se volí v URL `?s=domov|tah|menu&w=360&p=200`). Zdroj a generátor: `zdroj-v*.html`, `generuj.py`. PNG jsou v `navrhy/navigace/snimky/`.
- **Měřítko:** Smaragd 2.4 (šablona Hra, Sklo S1–S10, Větve značky 2.3.1, výjimka 64 px), REDESIGN-LISTY.md (jedna vrstva listů, detenty), DETAIL.md (pevná pravidla, HUD), UZIVATELE.md kola 1–5.
- **Sloveso** hlavní akce je v náčrtech zástupné „‹Akce›“.

## 1. Co dnes kulhá

| # | Problém | Kde | Snímek (`snimky-hra/`) |
|---|---|---|---|
| P1 | **Světlo nemá vlastní plochu.** HUD leží přímo na mapě, takže popisky souhvězdí („Malá medvědice“, „Drak“) jdou přes „218 světla“. Ve stejném rohu je kapsle mapy jen 32 px pod číslem a vizuálně je těžší než číslo. Tři věci (světlo, menu, +/−) se perou o jeden roh. | mapa, výsledek | 13, 13b, 01 |
| P2 | **Kapsle mapy se při písmu a malé výšce srazí s ostatním.** Má pevnou polohu `4rem + 32 px` od horního okraje. Při 200 % na 360 × 640 překrývá horní hranu listu, podtitul HUD je oříznutý („3 kousky…“) a mapa nad listem měří 80 px, tedy méně než kapsle sama. | výběr | 10, 11 |
| P3 | **HUD se při větším písmu rozpadá.** Při 150 % jde „připravené“ přes popisek mapy. Při 200 % se titul láme na 2 řádky a štítek „Karta odemčená“ leží přes nadpis „Hotovo: Kasiopeja“. | výsledek | 06, 07 |
| P4 | **Profil je ve 3. úrovni** (Menu › Nastavení › Profil), což porušuje hloubku nejvýš 2. V menu Profil chybí. Kolo 2 (Priya): „profil má jen přezdívku a avatar… není čím se pochlubit“. | menu, nastavení | 02, 03, 04 |
| P5 | **Hra nemá značku.** Po úvodu nikde není ikona ani název. „Tvá obloha“ v nadpisu je název místa, ne značka. Kočka (vydavatel, 2.3.1) v menu chybí. | všude | 01, 02 |
| P6 | **HUD je na každé obrazovce jiný.** Na tahu je jméno a Menu, ale ne světlo. Na mapě je titul, světlo, Menu a pod nimi kapsle. Hráč nemá pevné místo, kam se podívat. | tah, mapa | 12, 01 |
| P7 | **Hvězdy tahu sahají až k okraji.** První hvězda Berana je 24 px od levé hrany, tedy v zóně systémového gesta Zpět (iOS i Android, v Safari navíc Zpět prohlížeče). Tah od okraje může hru opustit. | tah | 12 |
| P8 | **Kousky jsou šedý podtitul** („3 kousky připravené“), přitom jde o zdroj, ze kterého se hraje. | mapa | 01 |

Z UT: druhý list přes výběr (kolo 5, Mia), ovládání se s písmem nezvětšuje (kolo 4, Jaroslav), světlo není vysvětlené (kolo 2, Priya a Tereza) a „Your sky“ v menu vede na totéž co mapa (kolo 5).

## 2. Odpovědi

**Rozložení HUD.** Dvě skleněné kapsle v rozích přes `inset-inline`, 12 px od okraje (S8), pod safe area:
- **začátek:** ikona hry 32 px + „Mirasky“. Na tahu je místo názvu jméno souhvězdí a „kousek 1 ze 3“. Při písmu ≥ 150 % zůstane jen ikona (na tahu jméno přejde do řádku nápovědy dole).
- **konec:** světlo (hvězda `--sodik` + číslo, `aria-label` „218 světla“), profil (avatar), Menu. Slovo „světla“ z HUD odchází, jinak se nevejde 320 px. Vysvětlení dá klepnutí na číslo (toast „Světlo dostáváš za přesný tah. Za peníze se koupit nedá.“), číslo zůstává údaj (K10).
- **kousky** odcházejí z HUD do listu výběru jako `.stitek.aktivni` „3 kousky“ vedle nadpisu. Tam se rozhoduje, na co je použít. Na tahu je „kousek 1 ze 3“.
- **ovládání mapy** je jedna skleněná kapsle (+, −) na konci, **dole**, 12 px nad horní hranou listu, a jezdí s detentem. Sever se ukáže jen po otočení (jako Apple Mapy). Když je nad listem méně než 200 px oblohy (200 %, 360 × 640), kapsle zmizí a zůstane sevření prsty. Na tahu kapsle není.
- Údaje HUD jsou 3 (značka, světlo, profil) a Menu je ovládání. Šablona Hra tak zůstává dodržená.

**Profil vždy vidět:** avatar 34 px v dotyku 44 v koncové kapsli, s obrysem `--hlavni`. Obrázek je ten, který si hráč vybral (1 z 12). Klepnutí otevře **Profil** jako celou obrazovku (Detail): avatar, přezdívka, „hraje od…“, 3 čísla (souhvězdí z 88, světlo, nejlepší tah), Moje obloha · sdílet, Přenést na jiný telefon. Z Nastavení řádek Profil odchází. Od 600 px šířky stojí vedle avataru i přezdívka.

**Spodní navigace: ne.** Doporučuju jedno Menu nahoře (4 volby: Souhvězdí, Za světlo, Jak hrát, Nastavení) a v patičce menu kočku „Mirasky · hra od Minie“ (2.3.1). Proč lišta dole ne (V2):
- Domov hry je vždy obloha s listem a jedním hlavním tlačítkem dole (REDESIGN 3.1). Lišta 88 px pod listem by vedle sebe postavila dva spodní ovládací prvky a sebrala obloze dalších 76 px: na 390 × 844 zbude 204 px místo 280 px, při 150 % jen 31 px místo 107 px.
- Kdyby se lišta schovávala pod listem, je na domově skrytá skoro pořád, takže nenaviguje.
- Na tahu musí lišta zmizet (cíle jsou v dolních 2/3), takže pauza potřebuje stejně Menu nahoře. Menu by pak bylo dvakrát.
- Hra má jen 1 častý cíl (Souhvězdí), a ten už je v listu jako „Všechna souhvězdí“. Další 3 cíle jsou občasné. Lišta se vyplatí při 3–5 rovnocenných a častých cílech.
- Šablona Hra lištu appky zakazuje a V2 by měla 5 skleněných prvků naráz (S10 dovoluje 4).

**Listy a tah:** jedna vrstva. Modální list (menu, profil v V3) nahradí list výběru a ztlumí HUD. Nemodální list nikdy nezajede pod HUD (`max-height` končí 8 px pod kapslemi). Tah má **klidové okraje**: na začátku a konci 32 px bez hvězd (gesto Zpět), dole safe area + 24 px (domovská lišta) a nic pod HUD. Projekce souhvězdí se vejde do tohoto obdélníku. Ve sceně u okrajů není žádné ovládání. Herní pás 64 px zůstává uprostřed dole jen pro mechaniky (Jen hvězdy, Přeskočit).

## 3. Varianty

| | **V1 · Rohy a jedno menu** | **V2 · Lišta dole** | **V3 · Profil je menu** |
|---|---|---|---|
| Nahoře | značka · světlo, avatar, ≡ | značka · světlo | značka · světlo, avatar |
| Dole | list + kapsle mapy | list nad lištou (Obloha · Souhvězdí · Profil · Menu), kousky jako `.odznak` | list + kapsle mapy |
| Profil | avatar → celá obrazovka | cíl lišty | avatar → list s hlavičkou profilu a 4 volbami |
| Obloha nad listem (390 × 844 / 360 × 780 / 390 při 150 %) | 280 / 257 / 107 px | 204 / 181 / 31 px | 280 / 257 / 107 px |
| Mezera v HUD při 320 px | 8 px (těsné, ≥ 340 px bez slova „Mirasky“ jde) | 91 px | 45 px |
| 200 % | značka jen ikonou, číslo roste, list = plný detent, kapsle mapy pryč | `.odznak` „3“ leží přes popisek „Obloha“, obloha 0 px | jako V1 |
| Tah | HUD stejný, žádná lišta | lišta pryč, na konci přibude ≡ | avatar = pauza (nezvyk) |
| Skleněné prvky (S10 ≤ 4) | 4 | 5 ✗ | 4 |
| Smaragd | v šabloně Hra, kromě D-n1 až D-n3 | lišta v Hře je zakázaná | menu s hlavičkou profilu je nové |
| Riziko | 3 ikony vpravo nahoře, mimo dosah palce | 2 spodní vrstvy, malá obloha | hráč nehledá Nastavení pod avatarem a na tahu pauzu pod obličejem |

Snímky (`navrhy/navigace/snimky/`): `v*-domov-390`, `v*-tah-390`, `v*-menu-390`, `v*-domov-360`, `v*-domov-390-pismo200` a `v1-rohy-tah-360-pismo200`.

**Doporučení: V1.** Opraví všechno, co Vojta jmenoval (světlo má vlastní kapsli a kapsle mapy je jinde, profil je pořád vidět, značka je nahoře), drží šablonu Hra, S10 i smyčku s jedním hlavním tlačítkem dole. V3 je čistší (jen 2 ikony vpravo nahoře), ale schovává pauzu a Nastavení pod obličej. Vyplatí se ji dát jako protivariantu do UT kola 6 (úkol „ztlum hudbu“ a „pozastav tah“). Na „menu dole“ odpovídá V1 tím, že nejčastější cíl (Souhvězdí) a hlavní akce už dole v listu jsou.

## 4. K projednání v relaci Design (nic jsem neměnila)

- **D-n1 · značka v HUD šablony Hra.** Ikona hry a název ve startovním rohu jako 1 ze 3 údajů. README dnes značku v HUD nezmiňuje. 2.3.1 dává kočku na úvod a do menu, ne do HUD.
- **D-n2 · sklo pro HUD.** S1 dovoluje sklo jen ovládání. HUD jsou z části údaje (značka, světlo), ale plují nad pohyblivou scénou stejně jako `.sklo-titulek`. Navrhuju S1 doplnit: „HUD hry nad scénou je sklo“.
- **D-n3 · avatar hráče.** Smaragd má `.osoba` jen pro Vojtu a Aničku a ikonu `profil`. Kruh 34 v dotyku 44 s obrysem `--hlavni` a obrázkem ze hry je nový prvek. Zatím jen v CSS hry.
- **D-n4 · kapsle mapy dole** (posun O-12 z horního rohu nad list a schování pod 200 px oblohy). Jde o polohu, ne o tvar.
- **Postřehy k Smaragdu z měření:** `.odznak` v `.lista` při 200 % leží přes popisek, protože odznak roste v em a popisek má strop 18 px (Domov má odznaky v liště taky). `.list .akce-dole` má průhledné pozadí, takže při 200 % je text pod přilepeným hlavním tlačítkem vidět (snímek `v1-rohy-domov-390-pismo200`).

## 5. Postup pro vývojáře (V1)

Odhad: 1 lidský den ≈ 8–10 AI minut.

| # | Změna | Soubory | AI min |
|---|---|---|---|
| 1 | HUD jako 2 skleněné kapsle v rozích (`inset-inline`, 12 px, safe area). Pryč titul „Tvá obloha“ a podtitul s kousky. | index.html, hra.css | 5 |
| 2 | Značka: ikona hry 32 + „Mirasky“; na tahu ikona + jméno + kousek. Při ≥ 150 % jen ikona, jméno do nápovědy. Pod 340 px jen ikona. | index.html, hra.css, hra.js | 3 |
| 3 | Světlo: hvězda + číslo, `aria-label`, klepnutí = toast s vysvětlením | hra.js, texty | 2 |
| 4 | Avatar v HUD (obrázek z profilu) → Profil jako celá obrazovka s čísly, z Nastavení řádek Profil pryč | index.html, hra.js, hra.css | 5 |
| 5 | Menu 4 volby + patička s kočkou „hra od Minie“ a verzí | index.html | 2 |
| 6 | Kapsle mapy dole na konci, 12 px nad listem (sleduje detent přes ResizeObserver), sever jen po otočení, skrytí pod 200 px oblohy | mapa.js, hra.css | 5 |
| 7 | Kousky jako štítek v listu výběru (`hud_kousky` → štítek) | index.html, hra.js | 2 |
| 8 | List nikdy pod HUD (`max-height`), modální list ztlumí HUD, jedna vrstva (REDESIGN 3.2) | hra.css, hra.js | 3 |
| 9 | Tah: klidové okraje 32 / safe area + 24 / pod HUD, projekce souhvězdí do bezpečného obdélníku | kresleni.js, scena.js | 5 |
| 10 | Texty: světlo_vysvetli, profil_aria, vydavatel, mapa_aria × 20 jazyků | texty/*.json | 3 |
| 11 | Testy: 390, 360, 320, písmo 150 a 200 %, ar (RTL rohy), ja, tah od okraje na iOS a Androidu, žádné 2 listy nad sebou | testy | 7 |
| | **Celkem** | | **≈ 42 (asi 4,5 dne)** |

Pořadí: 1, 2, 4 a 6 (to, co Vojta vidí), pak 9 (gesta), 3, 5, 7, 8, 10 a nakonec 11. Na relaci Design se nečeká: D-n1 až D-n4 jsou zatím v CSS hry.

## Sloveso hlavní akce

**Vojta 19. 12. vybral Zmapovat / Chart.** Spojit, Obtáhnout a Nakreslit zamítl („nezní“), z kandidátů Utkat, Zažehnout, Vyvolat a Zmapovat vybral „Zmapovat/Chart“. Rámec: hráč jako navigátor zakresluje svou oblohu do vlastní mapy.
- Tlačítko „Zmapuj: Beran“, výsledek „Zmapováno“, znovu „Zmapovat znovu“, list „Kam teď?“ (místo „Co spojíš teď?“), Atlas = „tvá mapa oblohy“.
- Střet se slovem „mapa“: živý pohled přejmenovat na „obloha“, „mapa“ jen pro hráčův Atlas. V de, nl a fr kartu souhvězdí přejmenovat (Steckbrief / Fiche), protože Karte/Kaart/Carte = mapa.
- Podtitul do obchodů „Chart Your Sky Before Sleep“ (27 znaků, v obchodech volný; „Star Chart“ je jen podstatné jméno konkurenční appky). Změna proti ROZHODNUTI (podtitul „Connect the Stars Before Sleep“) potřebuje Vojtovo OK.
- 20 jazyků, klíče a jistota: navrhy/navigace/SLOVESO.md (it, ar, hi, ko, th a vi dát zkontrolovat rodilému mluvčímu; nl a ru se na tlačítku lámou na 2 řádky).

Poznámka k náčrtu V1: popisky souhvězdí („Drak“) prosvítají pod horními kapslemi. Popisky v pásu HUD skrýt nebo odsunout.
