# Meteory: zadání vzhledu od Designu (22. 12. večer)

Hodnoty jsou výchozí. Výjimka ze Smaragdu není potřeba. Dvě pasti v dnešním kódu:
- světlo za meteor ber z J.PARAM.svetlo.meteor (dnes 10, 6 z 8 = +60);
- při roji se na pozadí kreslí obloha posledního cíle (plan.cil), ne radiantu.

## 1. Radiant
- Po dobu roje pohled na skutečnou oblohu kolem radiantu (souhvězdí z conRadiantu), radiant vodorovně uprostřed a asi ve 22 % výšky volné plochy. Potom vrátit původní pohled (potřebuje ho oslava kousku; hlídat i přiblížený drobný kousek).
- Hvězdy souhvězdí trochu jasnější, bez čar. V místě radiantu měkká bílá záře (--text, krytí asi 12 %, průměr 60 px), nehybná. Žádný kroužek ani terč.
- Pod ni malé jméno souhvězdí tlumeně, jako popisky na mapě.
- Když přepnutí pohledu nejde: jen záře a jméno, bez hvězd.

## 2. Dráhy
- Z volné plochy (spodek HUD + 12 px až horní okraj nápovědy − 24 px), ne z H.
- Vějíř ±75° od svislice dolů, na šířku ±85°. 8 výsečí, každá jednou, zamíchané pořadí, po sobě jdoucí aspoň 40° od sebe.
- Začátek 40–90 px od radiantu, délka 110–160 px, dál od radiantu delší. Hlava nejméně 24 px od boku. Dráha kratší než 90 px: strmější úhel.
- Konec nejníž v 75 % volné plochy. Let 0,9 s, dohasínání a dotyk 32 px kolem hlavy beze změny.

## 3. Konec (asi 2,4 s, nejde přeskočit, viz Bez přeskakování)
Uprostřed volné plochy, text přímo na obloze, bez panelu a skla.
- 0–0,9 s: 8 malých teček, chycené se po jedné rozsvítí limetkově a „6 z 8“ (.cislice) dočítá s nimi. Tečky, ne hvězdičky.
- 0,9–1,3 s: „+60 světla“ s ikonou světla v --sodik.
- 1,3–1,8 s: stojí.
- 1,8–2,4 s: „+60“ dojede ke kapsli světla nahoře křivkou q²(3−2q) a zeslábne, teprve pak se nahoře změní číslo. Bez odskoku a částic.
- DOM, ne canvas. Vizuál aria-hidden, čtečka jednou celou větu. Řádek ve výsledku nechat.

## 4. Nula (1,6 s)
Osm tlumených teček, „Tentokrát všechny uletěly.“ běžným písmem, menší „0 z 8“ v .slabe. Bez „+0 světla“, zvuku, vibrace a červené.

## 5. Ostatní stavy
- Omezit pohyb: konečný stav hned, 2 s, pak výsledek, číslo nahoře rovnou.
- Zen: jen tečky, bez čísel.

## Snímky na kontrolu
320×568 při 100 a 200 %, 568×320, jeden RTL. V každém: průběh se všemi 8 dráhami přes sebe (ladicí překryv), konec 6 z 8, nula.

## Bez přeskakování (Vojta 22. 12., přes Minii; má přednost před Designem)
„přeskočit jde úplně do prdele, ty animace nejsou tak dlouhé. Aby to člověk musel přeskakovat.“
- Pryč tlačítko Přeskočit u meteorů i jeho texty, pokud se jinde nepoužívají. Roj (15 s) skončí sám a přejde do konce s výsledkem.
- Pryč přeskočení klepnutím: přiblížení kousku, oslava kousku i celého souhvězdí, konec roje.
- Klepnutí nebo začátek tahu během animace nic nepokazí, hráč kreslí hned po dojezdu.
- Beze změny: „Rovnou hrát“ u kvízu, omezení pohybu, zavření a zpět, dva prsty u přiblížení (ruční pohled není přeskočení).
- Klepnutí během závěru nic nedělá a nepropadne na výsledek pod ním. Přejezd jeden prst ignoruje, tah začne až novým dotykem po dojezdu.
- Oslava dílčího kousku vždy 1,2 s (Design, délka podle přesnosti by prozrazovala hodnocení). Celé souhvězdí zůstává 4,6 s (Vojta chtěl slavit déle). Omezený pohyb 0,8 a 2 s beze změny.

## Nakreslené souhvězdí zůstává (Vojta 22. 12., přes Minii; mění bod 1)
„mělo by tam zůstat to namalovaný souhvězdí.“
- Pohled se NEPŘEPÍNÁ na oblohu radiantu. Během roje i konce je vidět souhvězdí, které hráč právě kreslil, i s čarami a právě dokončeným kouskem, trochu ztlumené (výchozí krytí asi 0,5), ať se nepletou s meteory.
- Po drobném kousku se nejdřív vrátí pohled na celé souhvězdí, pak začne roj.
- Radiant nahoře podle náhradní varianty Designu: jen měkká záře a jméno souhvězdí, bez domalovaných hvězd.
