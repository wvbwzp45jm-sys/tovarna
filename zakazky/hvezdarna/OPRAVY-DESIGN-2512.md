# Mirasky: opravy po kontrole Designu (25. 12. večer)

Kde: `~/kod/mirasky-zaostri`, větev `zaostri`, napřed `git merge --ff-only` z `~/kod/mirasky` main (b18fc1f). Bez nativních změn. Dvě části, každá vlastní commit.

## A. Dalekohled (první, jde dnes v noci k testerům)
- A1 Na hotové fotce nesmí být vymyšlené hvězdy: při `s.hot` pole hvězd (POLE) nekreslit. Fotka je skutečný snímek s kreditem.
- A2 Kredit a věta „Fotka je z velké hvězdárny“ se při hraní neukazují, objeví se až po vyfocení. Na kartě zůstávají. Uvolněné místo dostane okulár (320 px) a kolečka (písmo 200 %).
- A3 Karta „Tvůj nález“: kredit podle Smaragdu: `small` bez display:block, uvnitř `<span>Foto: <a>autor</a></span>`, `<a>licence</a>`, `<span>úprava</span>`. Licence má odkaz na znění (vezmi ho z dat, nebo z místa, kde hra už licence odkazuje). Stejný zápis i po vyfocení. Kde odkazy nejsou povolené, zůstane text (H.odkaz).
- A4 „Zkusit ostřeji“ na kartě patří do `.tlacitka` (mezera 12 px).
- A5 `.za-akce > .tlacitko` má `flex: 1 1 auto` místo `1 1 8em`; „Nechat na jindy“ se na 320 px česky nesmí lámat.
- A6 Místo „Zaostřeno.“ po vyfocení „Vyfoceno.“, ve všech 20 jazycích, přirozeně (u nízké ostrosti si věta nesmí odporovat).

## B. Společné obrazovky (za přepínačem SPOLECNE, zůstává vypnutý)
- B1 Smazat postup: text vždy před tlačítky, pořadí všude stejné: Smazat postup, pod ním Zrušit. Zrušit přesouvání tlačítek; místo toho 500 ms po otevření potvrzení nebere klepnutí (ani klávesu). Když se text nevejde, list se posouvá.
- B2 Obchod, Po jednom: jedno rozložení, obrázek vedle textu a cena pod textem. Základ 7.5rem ze Smaragdu: `.ob-odkaz` calc(72px + var(--m-3) + 7.5rem), `.ob-odkaz > .obchod-popis` bez vlastního flex-basis.
- B3 Nepovedený nákup: pod hláškou chybí linka před další položkou.
- C1 Nastavení, Aplikace: linka i mezi „Smazat statistiky“ a „Soukromí a reklama“.

## Snímky do ~/minie/data/hlaseni/mirasky-kontrola-2/
Dalekohled: M 34 (Per) na začátku stupně 1 a stupně 2; hotová fotka; karta s nálezem; 320 px česky stupeň 3; písmo 200 % na 390 px stupeň 3; výsledek s řádkem „Zaostři dalekohled“ vedle Jasné noci.
Společné: Smazat postup česky 390 a arabsky 320 při 200 %, obchod Po jednom a nepovedený nákup na 390 a 320, konec Developeru.
