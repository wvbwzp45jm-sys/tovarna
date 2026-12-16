# Směr: Catlight: Blues Run Home · fáze 2 (noční zhuštěná verze)

Stav: 16. 12. 2026 v noci, designér. Vychází ze ZADANI.md, OBSAH.md a z rozhodnutí „B0 za Vojtu“ v ROZHODNUTI.md (1a–5a a úpravy 1–6). Smaragd 1.3, šablona Hra, větev `studio`.

Varianty se liší **ovládáním, kamerou a rozvržením herní obrazovky**. Pravidla hry, úroveň 1, texty, HUD a obrazovky okolo hry mají všechny tři stejné. Úroveň 1 je rozepsaná v DETAIL.md. Náčrty ukazují stejnou úroveň 1 se zástupnou grafikou: barvy z tokenů, ve hře budou sprity ze staré hry.

**Klikací náhled:** `http://127.0.0.1:8765/projekty/tovarna/catlight-smer/` (smer-a, smer-b, smer-c), v Domově je to dlaždice Náhledy. Náčrty jsou v `navrhy/smer-a|b|c/index.html` a sdílejí soubory `navrhy/spolecne/scena.js` a `ram.css`.

## Co mají všechny tři společné

- **Jedno pravidlo světla (3a):** ve světle lampy nebo baterky tě pes uvidí, když na tebe dohlédne, a ve tmě ne. Do 0,6 s ve světle stihneš uskočit, potom tě pes chytí a úroveň začne znovu. Ve tmě tě pes neuvidí, ale uslyší, když běžíš blízko něj (kruh hluku 2,5 dlaždice). Úroveň 1 je postavená tak, že vyznačená cesta vede dál než 2,5 dlaždice od psa, takže věta „slyší“ v ní nelže, i když ji hráč zatím nepotřebuje.
- **Úroveň 1 učí po krocích (B0 úprava 2):** v kroku 1 jsou jen tma a pes s úkrytem za bednou, v kroku 2 lampa a vypínač s vlastní nápovědou. Mříž a víčko jsou mimo hlavní cestu (hvězda 3). Mapa je v DETAIL.md.
- **HUD má 3 údaje v rozích:** vlevo nahoře název úrovně a pod ním nápověda na 1 větu, vpravo nahoře Pauza a štítek „Víčko 0/1“. Nápověda nikdy neleží ve spodních 40 %.
- **Obrazovky:** Úvod, Jak hrát, Výběr úrovní, Hra, Pauza, Chycení, Výsledek, Konec kapitoly. Menu a pauza mají nejvýš 4 volby a jsou uprostřed, široké nejvýš 400 px.
- **CSS podle B0 úpravy 4:** `.scena { touch-action: none }`, `user-select: none`, `-webkit-touch-callout: none`, `overscroll-behavior: none`, bez zoomu dvojklepem.
- **Klávesnice:** šipky nebo WASD, mezerník pro Akci, Tab nebo Q pro přepnutí, Esc pro pauzu. Shift v A a C znamená plížení, v B běh, protože tam je výchozí chůze tichá.

---

## Varianta A · Klasika (joystick a dvě tlačítka)

**Mapa obrazovek:** Úvod → Hra (scéna přes celou obrazovku, kamera sleduje aktivní kočku) ⇄ Pauza, Chycení, Výsledek. Ostatní obrazovky jsou stejné jako ve společném základu.

**Proč:**
1. Je to ovládání, které stará hra už má (DESIGN 3) a které prošlo testem velikostí 11. 12., takže se nejméně staví znovu.
2. Joystick dává přímý pocit kočky: lehký tah je plížení, plný tah běh. Uhýbání před kuželem se hraje reflexem.
3. Měřítko ×3 je ověřené (dlaždice 48 px, Naoko asi 54 px) a postavy jsou na telefonu nejčitelnější ze všech tří variant.

**Co obětuje:** na dotyku se hraje jen dvěma rukama a joystick spolu s Akcí potřebuje multitouch, který na iPhonu nikdo neověřil.

**Rozvržení na výšku 390 × 844:**
- Scéna jde přes celou obrazovku v měřítku ×3. Kamera drží aktivní kočku ve 40 % výšky a mapa svírá okraje, takže prázdná tma zbude jen pod mapou, kde je ovládání.
- HUD je nahoře.
- Spodních 40 % (338 px) zabírá ovládání:
  - vlevo zóna joysticku, začíná 24 px od levého okraje, joystick Ø 104 px vzniká pod palcem,
  - vpravo Akce Ø 76 px, 20 px od okraje a 32 px nad safe area,
  - Přepnout Ø 64 px vlevo nad Akcí, mezera 12 px.

**Rozvržení na šířku 844 × 390:**
- Scéna jde přes celou obrazovku v měřítku ×2 (12 dlaždic na výšku) a kamera sleduje kočku v obou osách.
- Zóna joysticku je levá třetina, Akce a Přepnout stojí nad sebou v pravé třetině.
- HUD je v rozích a nápověda vlevo nahoře je široká nejvýš 40 % šířky.

**Jak plní B0:**
- *Učení:* na startu pulzuje obrys joysticku a nápověda zní „Táhni palcem vlevo dole. Drž se tmy.“ Kroky úrovně jsou společné.
- *Multitouch:* joystick a tlačítka sledují každý svůj `pointerId`, a protože je nutný současný stisk (běh + Akce), je to riziko. V noci se dá ověřit jen v Chrome emulaci a na WebKitu je to Z3.
- *Gesta iOS:*
  - Zóna začíná 24 px od kraje kvůli gestu zpět od okraje v Safari. Celé ho to nevyřeší, plně pomůže až plocha (PWA).
  - Dlouhé držení joysticku hlídají `user-select` a `touch-callout`.
  - Rychlé ťukání na Akci hlídá `touch-action: none` proti zoomu.

**Riziko na jednu noc:** stavba nízké, ověření vysoké. Kód se převezme, ale současný dotyk dvěma prsty a gesto zpět se v noci neověří, a právě tady hra 11. 12. selhala („nedá se to hrát“). Ovládání navíc zakrývá spodek scény, kde je v úrovni 1 lampa a východ, takže kamera musí kočku vytahovat nahoru.

**Náčrt:** `navrhy/smer-a/index.html`. Naoko jde k vypínači, Hamlet čeká v úkrytu a Akce ukazuje „Cvaknout“.

---

## Varianta B · Jedním palcem (klepni, kam jít)

**Mapa obrazovek:** stejná jako ve společném základu. Rozdíl je jen ve Hře: **celá úroveň je vidět najednou**, bez kamery.

**Proč:**
1. Host bez návodu pochopí „klepni, kam má kočka jít“ hned a hraje jednou rukou, i když druhou drží kafe nebo kočku.
2. Celá úroveň je vidět najednou, takže na první pohled poznáš, kde je tma a kde světlo (hlavní úkol 2), a hádanka se dá naplánovat. Odpadá kamera i prázdný pruh nad mapou ze staré hry.
3. Hraje se vždy jedním dotykem, takže zmizí riziko multitouch a gest z B0 a tester může v noci hrát skutečnými klepnutími na souřadnice dlaždic (PB2).

**Co obětuje:** chybí plynulé uhýbání a plížení palcem. Napětí stojí na tom, *kdy* klepneš, ne jak rychle uhneš. Klepe se i do horní části mapy, takže porušuje pravidlo zadání „vše herní v dolních 40 %“. Do dolních 40 % se vejde jen pás s přepínačem a akcí. Tuhle odchylku od zadání musí potvrdit Vojta.

**Ovládání:**
- **Klepnutí na podlahu:** kočka tam dojde nejkratší cestou po dlaždicích (BFS ze staré hry). Na scéně se kreslí čárkovaná cesta a kroužek cíle.
- **Klepnutí na předmět** (vypínač, mříž, plechovka): kočka k němu dojde a použije ho. Naoko cvakne, Hamlet si lehne.
- **Klepnutí na druhou kočku** nebo na přepínač dole kočku přepne.
- **Zastavení před světlem:** když cesta vede do světla lampy, které pes právě vidí, kočka se zastaví na jeho kraji a nápověda řekne „Ve světle tě uvidí. Zhasni lampu, nebo klepni znovu.“ Druhé klepnutí ji pošle i světlem. Kužel baterky hra nehlídá, ten je na tvém načasování.
- **Vstát:** Hamlet vstane, když klepneš kamkoli jinam nebo na kontextové tlačítko „Vstát“.
- **Chůze a běh:** jedno klepnutí znamená tichou chůzi (75 % rychlosti ze staré hry). Dvojí klepnutí na stejný cíl do 350 ms znamená běh, který je rychlejší, ale pes ho slyší do 2,5 dlaždice. Žádné tlačítko navíc.
- **Klávesnice** vede kočku přímo jako ve variantě A, ale šipky znamenají tichou chůzi a Shift se šipkami běh.

**Rozvržení na výšku 390 × 844:**
- HUD je nahoře, asi 100 px.
- Úroveň 12 × 16 dlaždic stojí uprostřed v měřítku ×2 (384 × 512 px, dlaždice 32 px, Naoko asi 36 px, Hamlet asi 52 px).
- Dole je pás s přepínačem `Naoko | Hamlet` (výška 64 px, pod jménem stav „schovaná“, „drží vypínač“). V úrovni 3 přibude tlačítko Mňau.
- Vpravo v pásu se objeví kontextové tlačítko 64 px („Cvaknout“, „Lehnout“, „Vstát“), jen když kočka stojí u předmětu.
- Na 320 × 568 je měřítko ×1,5 (288 × 384).

**Rozvržení na šířku 844 × 390:**
- Úroveň stojí uprostřed v měřítku ×1,5 (288 × 384), jinak ×1.
- Levý sloupec: název a nápověda.
- Pravý sloupec: Pauza, Víčko, přepínač koček svisle (2 × 64) a kontextové tlačítko.
- Palce jsou po stranách a scéna je volná.

**Jak plní B0:**
- *Učení:* na startu pulzuje kroužek na úkrytu a nápověda zní „Klepni za bednu. Tam tě pes neuvidí.“ Prvním správným krokem je jedno klepnutí, takže cíl 30 s je reálný.
- *Multitouch:* není potřeba. Druhý současný dotyk se ignoruje.
- *Gesta iOS:*
  - Hraje se jen klepnutím, nic se netáhne od okraje a nic se nedrží dlouho.
  - Dvojité klepnutí na mapu blokuje `touch-action: none` (jinak by stránka zoomovala).
  - Na kraj obrazovky se klepat nemusí, protože mapa má po stranách 3 px a víc.

**Riziko na jednu noc:** stavba střední a ověření nízké. Nově vzniká převod klepnutí na dlaždici, chůze po cestě, náhled cesty, zastavení před světlem a předmět jako cíl (odhadem 150–200 řádků). Hitbox koček se nemění a cesta vede středy dlaždic, takže jednodlaždicové průchody jsou bezpečné. Riziko pro hru: dlaždice 32 px je menší než 44, proto se klepnutí přichytí k nejbližší průchozí dlaždici a předměty mají plochu 48 × 48. Předměty od sebe proto musí být aspoň 2 dlaždice, což úroveň 1 splňuje.

**Náčrt:** `navrhy/smer-b/index.html`. Hamlet leží na vypínači a drží tmu, Naoko jde po čárkované cestě k východu a pes je otočený doprava.

---

## Varianta C · Dva palce, dvě kočky (bez přepínání)

**Mapa obrazovek:** stejná jako ve společném základu, ale bez Přepnout a bez Mňau. Úvod a Jak hrát učí „levý palec Naoko, pravý Hamlet“.

**Proč:**
1. Každý palec vede jednu kočku jako v Brothers, takže spolupráce koček je přímo v rukou a mezi kočkami se nepřepíná.
2. Na tabletu a na šířku můžou hrát dva lidé na jednom zařízení, Vojta za Naoko a Anička za Hamleta.
3. Žádná tlačítka akcí: Naoko cvakne vypínač dotykem a Hamlet si lehne, když na vypínači zastaví. Obrazovka je nejčistší.

**Co obětuje:** hraje se jen oběma rukama. Mění se hlavní úkol 3 ze zadání (přepnout kočku) a Mňau ztrácí smysl, protože úroveň 3 by se musela vymyslet znovu.

**Rozvržení na výšku 390 × 844:**
- HUD je nahoře.
- Úroveň stojí v měřítku ×2 hned pod nápovědou a její spodek (řádky 13–15, východ) zajíždí pod zóny palců.
- Spodních 40 % dělí dvě zóny tahu, vlevo Naoko a vpravo Hamlet. Každá je široká 50 % mínus 28 px a začíná 24 px od kraje.

**Rozvržení na šířku 844 × 390:**
- Úroveň stojí uprostřed v měřítku ×1,5.
- Levá třetina je zóna Naoko a pravá třetina zóna Hamleta.
- Na šířku je to nejlepší ze tří variant, na výšku nejhorší.

**Jak plní B0:**
- *Učení:* krok 1 (tma a pes) se hraje jednou kočkou a druhá zatím spí, ožije až v kroku 2.
- *Multitouch:* dva současné tahy jsou jádro hry, takže jde o nejvyšší riziko ze všech tří variant.
- *Gesta iOS:* tahy začínají u obou okrajů, takže hrozí zpět i vpřed od okraje. Odstupy 24 px gesto jen zmírní.

**Riziko na jednu noc:** stavba i ověření vysoké. Úroveň 1 i úroveň 3 by se musely vymyslet znovu a dva současné tahy se v Chrome emulaci ověřují špatně. Do rána by hotová nebyla ani úroveň 1 s jistotou.

**Náčrt:** `navrhy/smer-c/index.html`. Naoko je v úkrytu, Hamlet u cely, nad mapou jsou popisky jmen a dole dvě zóny palců.

---

## Srovnání

| | A Klasika | B Jedním palcem | C Dva palce |
|---|---|---|---|
| Ruce | dvě | jedna | dvě (nebo dva hráči) |
| Kamera | sleduje kočku, ×3 | celá úroveň, ×2 | celá úroveň, ×2 |
| Multitouch nutný | ano (běh + Akce) | ne | ano (jádro) |
| Gesto zpět od okraje | riziko vlevo | ne | riziko vlevo i vpravo |
| Host bez návodu do 30 s | musí najít joystick | jedno klepnutí | musí pochopit dvě zóny |
| Mění zadání | ne | ne (plížení = přepínač) | ano (úkol 3, Mňau) |
| Stavba přes noc | nízká | střední | vysoká |
| Ověření v noci | slabé (WebKit, multitouch) | dobré (klepnutí na souřadnice) | slabé |

## Doporučení: B · Jedním palcem

- **Zadání:** hosté hrají „bez návodu“ a „jednou rukou“ a první krok zvládnou do 30 s. Úkol 2 „poznat na první pohled, kde je bezpečno“ splní celá úroveň na obrazovce líp než kamera. Cena: B porušuje pravidlo „vše herní v dolních 40 %“, protože se klepe i do horní části mapy. Zmírní to dvě věci. Úroveň 1 se hraje hlavně v řádcích 5–14, tedy ve spodních 2/3. A klepnutí se přichytí k nejbližší průchozí dlaždici, takže stačí klepnout zhruba. Vojta to potvrdí ráno spolu se směrem.
- **B0:** kritik jako hlavní nepokryté riziko jmenoval multitouch joysticku s Akcí a gesta iOS. B obě rizika odstraní místo toho, aby je odkládal na Z3.
- **Noc:** tester může hrát skutečnými pointer klepnutími na dlaždice, takže brána „hotovo až po testu skutečným ovládáním“ (PB2) je v noci splnitelná. U A by v noci zůstala jen emulace tahu.
- **Vkus:** „nedá se to hrát“ (11. 12.) a „hratelnost dotykem má přednost před detailem“. Vojta „nechce řešit pixely ani rozložení tlačítek“ a B má nejméně ovládacích prvků.
- **Co ztratíme a jak to vrátit:** přímé uhýbání a plynulé plížení. Klávesnice zůstává přímá a jako pozdější rozšíření jde přidat „táhni prstem a kočka jde za prstem“. Pořád jde o jeden dotyk, ale ne přes noc.
- **Kdyby B v noci nestihla projít B4:** záchrana je A, protože se joystick ze staré hry dá vrátit bez změny úrovně. C nedoporučuji, mění zadání a do rána ji nestihneme.

## Návrhy odchylek od Smaragdu (pro správce DS, rozhodne Vojta)

| ID | Co | Proč | Varianta |
|---|---|---|---|
| O1 | `.herni`: kulaté tlačítko 64 / 76 px | zadání chce Akci a Přepnout ≥ 64 px, Smaragd má jen 44 | A (B jen kontextové tlačítko) |
| O2 | joystick / zóna tahu | komponenta v Smaragdu není | A, C |
| O3 | `.prepinac` ve hře s výškou 64 px a druhým řádkem stavu | přepínač koček je herní ovládání (≥ 64) | B |
| O4 | ikona `pauza` | v sadě chybí, náčrt používá textové tlačítko „Pauza“ (vyhovuje i bez odchylky) | všechny |
