# Rozhodnutí: Catlight: Blues Run Home

Drobnosti jedním řádkem. U zadání, směru, architektury a odchylek od Smaragdu všech 5 polí.

## 2026-12-16 · Zadání (návrh produkťáka, čeká na B0)
- **Varianty:** otázky 1–5 v ZADANI.md, přes noc platí doporučené volby a), Vojta je ráno potvrdí nebo změní.
- **Podle čeho:** ROZHODNUTÍ Blues (3/4 shora, rodinné, chycení = znovu místnost, pixel art, Hamlet A, 5 mechanik, menší kočky), NAZEV-ROZBOR (světlo = nebezpečí), TEST.md, H1–H4, PB2, PB3.
- **Námitka kritika:** (1) Rozsah: L za noc jen tehdy, když minimum = úroveň 1 + úvod + pauza/výsledek + PWA se zeleným dotykovým testem v noci; úrovně 2–3 jen jako bonus, nikdy na úkor odladění úrovně 1. (2) Ranní test na iPhonu zadání nepokrývá: v noci se testuje jen Chrome emulace, ne WebKit (multitouch joystick + Akce nikdy neověřen, long-press výběr a lupa, dvojklep zoom, gesto zpět od okraje, výška s lištou Safari). Domov má manifest se scope „/“ a SW na „/sw.js“: otevřeno z nainstalovaného Domova hra běží v jeho okně a na plochu přidat nejde (nutno otevřít odkaz v Safari) a Domovův SW (network-first) hru zachytává, dokud se nezaregistruje vlastní. (3) Úroveň 1 učí najednou tmu a světlo, přepínání, mříž, vypínač a psa, což odporuje „nejvýš 1 nová věc“ a ohrožuje cíl 30 s. K otázkám: 1a souhlas; 2a souhlas s výhradou (18/26 px prošlo testerem, ne Vojtou; dithering scény předpočítat do vrstvy, ne každý snímek); 3a souhlas, ale texty musí říkat „ve tmě tě nevidí, ale slyší“, jinak hluk v úrovni 2 působí jako porušení pravidla; 4a souhlas s úpravou (v úrovni 1 nejdřív tma a pes, vypínač až jako druhý krok s vlastní nápovědou); 5a souhlas.
- **Jak ověřeno:** B0 kritik; ráno Vojta.
- **Rozhodl:** vedoucí (přes noc), Vojta ráno
- **Brána B0:** pustit s úpravou: minimum = úroveň 1 + PWA, úrovně 2–3 až po zelené B5 úrovně 1; CSS touch-action, user-select a overscroll vypnout; v předání Vojtovi „otevři odkaz v Safari, pak Sdílet › Přidat na plochu“ a výslovně, že iOS a multitouch jsou neověřené (Z3).

## Drobnosti (produkťák, 16. 12.)
- Kód v novém repu `~/kod/catlight`, studio beze změny; sestavený náhled do `~/minie/projekty/tovarna/nahledy/catlight/` (Domov › Náhledy).
- Ze staré hry se kopírují sprity, ovládání a test API; pravidla světla a úrovně se píšou znovu (staré chyby H1).
- Hvězda 2 = „nezahlédli tě“ místo „bez chycení“ (TEST retest: po restartu ztrácela smysl).
- Zvuk mimo minimum i cíl, výchozí vypnutý, jen když zbyde čas.
- 3 úrovně místo 4; bedny a klín z m1 vyřazeny (OBSAH 5).
- Diagnóza staré hry nahrazena TEST.md a snímky `blues/test/*.jpg` z 11. 12.; nové snímky a výchozí recenze se nedělají (stará hra se nepřestavuje, jen bere jako vstup).

## 2026-12-16 22:00 · B0 za Vojtu: zadání přijato s úpravami kritika
- **Varianty:** otevřená rozhodnutí 1–5 (a/b) z produkťáka
- **Podle čeho:** zadání Vojty přes Minie (přes noc, ráno hratelné), ROZHODNUTI staré hry, VKUS, verdikt kritika B0
- **Rozhodnuto:** 1a, 2a, 3a, 4a, 5a. Úpravy: (1) tvrdé minimum = úvod + úroveň 1 odladěná + pauza + výsledek + localStorage + ?test=1 + PWA + dotykový test 390×844 a 320×568; úrovně 2–3 jen když minimum projde; (2) úroveň 1 učí po krocích: nejdřív tma a pes, pak vypínač s vlastní nápovědou; (3) texty „ve tmě tě nevidí, ale slyší“; (4) CSS: touch-action none na scéně, user-select none, overscroll-behavior none, bez zoomu dvojklepem; (5) dithering scény předpočítat do vrstvy; (6) hra má vlastní service worker a manifest se scope své složky; v předání Vojtovi „otevři v Safari, Sdílet → Přidat na plochu“ a výslovně: WebKit a multitouch neověřené (Z3).
- **Námitka kritika:** viz B0 výše
- **Jak ověřeno:** B4/B5 v prohlížeči; Z3 Vojta ráno
- **Rozhodla:** vedoucí s kritikem, Vojta ráno potvrdí

## 2026-12-16 v noci · Brána B2: pustit s úpravou (směr B, A jako záložní přepínač)
- **Varianty:** A klasický joystick + 2 tlačítka, B jedním palcem (klepni, kam jít), C dvě kočky dvěma palci; designér doporučil B (SMER.md, DETAIL.md, náčrty navrhy/smer-a|b|c)
- **Podle čeho:** ZADANI.md, B0 s úpravami, VKUS.md (11. 12. „nedá se to hrát“, hratelnost dotykem před detailem), BRIEF Blues („dotykový joystick a 2 tlačítka“), kritik.md
- **Námitka kritika:** Shrnutí: B mění ovládání na klepni-kam-jít s celou úrovní na obrazovce, protože odstraní multitouch a gesta iOS a dá se v noci ověřit skutečnými klepnutími. A: ublíží Vojtovi ráno na iPhonu, pokud selže multitouch nebo gesto zpět (přesně neověřitelné místo z 11. 12.). B: ublíží Vojtovi, který si výslovně přál joystick a 2 tlačítka, a hostovi, kterého autocesta zavede do kuželu. C: ublíží všem, mění zadání a do rána nevznikne. (1) Odchylka od zadání se v SMER tváří jako žádná (tabulka „Mění zadání: ne“, přitom porušuje dolních 40 %, Akce/Přepnout ≥ 64 a BRIEF): když ji Vojta ráno objeví sám, ztratí důvěru v bránu → v předání první větou „ovládání je jiné, než jsi chtěl, A zapneš `?ovladani=a`“, tabulku opravit. (2) Napětí: BFS jde nejkratší cestou a zastaví jen před lampou, ne před kuželem; když host klepne ze startu rovnou na východ, cesta vede přes trasu psa a chycení bude působit jako vina hry („kočka šla sama“) → tester to zkusí skutečným klepnutím; jestli to chytí bez varování, zastavit i před dlaždicí v aktuálním kuželu (stejný mechanismus jako u lampy). Časování „kdy klepneš“ zůstává, stavba 150–200 řádků je s pathDir ze staré hry na noc reálná, pokud úrovně 2–3 počkají. (3) Smaragd: O1–O5 přes noc ne. B jde bez nich: kontextová akce i přepínač jako existující `.tlacitko` / `.prepinac` 44 px (hlavní cesta je stejně klepnutí na předmět a kočku ve scéně, plocha 48 × 48), stav kočky („drží vypínač“) do nápovědy nebo popiskem nad kočkou v canvasu, Pauza slovem, hvězdy a zámek textem („2 ze 3 hvězd“, „Zamčeno“) nebo kresbou v canvasu jen uvnitř scény, ne v menu. Rozpor se zadáním (≥ 64 px) zapsat jako otevřenou otázku pro Vojtu spolu s O1–O5. (4) Záloha A: vstup oddělit od pohybu (klepnutí → cíl/cesta, joystick i šipky → směr; obojí krmí stejný pohyb kočky a stejné `akce()`/`prepni()`), renderer s parametrem měřítka a posunem kamery od začátku, přepínač `?ovladani=a|b` a `hra.ovladani()` vracející prvky obou režimů. Joystick převzít ze staré hry a kreslit do scény, tlačítka A jen `.tlacitko` 44 px. Tak je přepnutí ráno otázka parametru, ne přestavby.
- **Jak ověřeno:** kritik nad SMER/DETAIL/náčrty (jen čtení); tester skutečnými klepnutími přes `hra.bodDlazdice` vč. „klepni ze startu na východ“; Z3 Vojta ráno na iPhonu
- **Rozhodl:** vedoucí s kritikem přes noc, Vojta ráno potvrdí B, nebo přepne na A
- **Brána B2:** pustit s úpravou: B jako výchozí, bez odchylek od Smaragdu (44 px komponenty, text, kresba ve scéně), zastavení i před aktuálním kuželem, pokud test ukáže nevysvětlitelné chycení, vstupní vrstva a `?ovladani=a` připravené pro záložní A, odchylka od BRIEF a dolních 40 % výslovně první větou v předání.

## 2026-12-16 · Směr za Vojtu: B (jedním palcem), A jako záložní přepínač
- **Varianty:** A joystick + 2 tlačítka / B klepni, kam jít / C dvě kočky dvěma palci
- **Podle čeho:** ZADANI (30 s bez návodu, ověřitelnost přes noc), B0 (multitouch a iOS gesta neověřitelné), verdikt kritika B2
- **Rozhodnuto:** B s úpravami kritika: pathfinding zastaví kočku i před dlaždicí v aktuálním kuželu baterky (stejně jako u lampy); vstup oddělený od pohybu, `?ovladani=a|b`, renderer s měřítkem a kamerou, joystick A kreslený ve scéně; bez odchylek O1–O5 od Smaragdu (jen `.tlacitko`/`.prepinac` ≥ 44 px, pauza slovem, hvězdy a zámek textem nebo ve scéně); O1–O5 čekají jako návrh pro Vojtu. Úrovně 2–3 až po projití minima.
- **Námitka kritika:** B je odchylka od Vojtova „joystick + 2 tlačítka“, od „dolních 40 %“ a ≥ 64 px – v předání první věta: „ovládání je jiné, než jsi chtěl, A zapneš ?ovladani=a“
- **Jak ověřeno:** tester skutečnými klepnutími na 390×844 a 320×568, včetně klepnutí ze startu rovnou na východ
- **Rozhodla:** vedoucí s kritikem, Vojta ráno

## 2026-12-16 v noci · Vývojář: drobnosti a otázky ze stavby (směr B)
- **Otázka pro Vojtu, ovládání ≥ 64 px:** přepínač koček a kontextová akce jsou podle B2 bez odchylek, tedy `.prepinac` a `.tlacitko` 44 px (ne 64). O1–O5 dál čekají na tvé OK.
- **Zastavení před kuželem (otázka, postaveno nejjednodušeji, co v testu nechytilo nikoho bez varování):** samotné „zastav před dlaždicí v kuželu“ nestačilo, kočka zastavila uprostřed haly a kužel ji tam zametl (3 z 8 klepnutí ze startu na východ skončila chycením). Proto: (1) cesta se hlídané zóně (dlaždice, kam kužel za obchůzku dosáhne, vážené tím, jak často) i světlu lampy vyhýbá, pokud jde jinudy; (2) před vstupem do zóny kočka počká na kraji, dokud ji celou nestihne přejít; (3) když se pes otočí, pokračuje sama (stejně jako po zhasnutí lampy); druhé klepnutí na stejný cíl ji pošle hned. Výsledek: klepnutí ze startu na východ 8 z 8 bez zahlédnutí, kočka jde přes úkryt a zastaví před lampou na (5,12). Nová věta nápovědy při čekání u kuželu: „Kočka počká, až se pes otočí. Klepni znovu, jestli spěcháš.“ (v úrovni 2, kde se pes neotočí: „Pes kouká přímo sem a neotočí se. Odlákej ho: Hamlet shodí plechovku vpravo nahoře.“). Otázka: chceš místo samočinného pokračování spíš „vždy klepni znovu“ (víc napětí, víc chycení)?
- **Klepnutí na kočku, která je už venku:** nepřepne na ni, ale pošle aktivní kočku k východu (jinak klepnutí na východ, kde Hamlet čeká, nečekaně přepínalo).
- **Přichycení u ×1,5:** plocha předmětu a kočky 48 × 48 přesahuje do sousedních dlaždic. Když je klepnutí blíž středu dlaždice pod prstem, vyhraje dlaždice (jinak klepnutí vedle vypínače položilo Hamleta na vypínač).
- **Naoko a vypínač:** jde na nejbližší sousední dlaždici, při shodě raději do východu. Hamlet jde na vypínač a lehne si.
- **Lampy jsou zavěšené** (kočky i pes pod nimi projdou), protože v úrovni 3 vede trasa psa x 9 přes lampu (9,6).
- **Nápověda po cvaknutí 2, když Hamlet čeká u vypínače 1** (v DETAIL chybí): „Tma jen na chvíli. Přepni na Hamleta a klepni na východ.“
- **Úroveň 3, nápověda u jističe:** DETAIL „Cvakni jistič a hned zavolej Hamleta Mňau“ v testu vedla k chycení ve 3 z 8 časů (Hamlet jde přes halu, kudy jde pes nahoru). Ověřené okno je „pes jde dole doleva“ (11 z 11), proto zní: „Až pes půjde dole doleva, cvakni jistič a hned zavolej Hamleta Mňau.“
- **Úroveň 3, mapa** (DETAIL dával jen souřadnice): kotec x 1–2, y 1–2 s branou (3,2), víčko (6,1) v kapse za mříží (7,1), V (10,2), J (9,13), východ x 8–10, y 15. Lampy svítí na obdélník x 2–9, y 4–11, sloupce x 1 a x 10 a řádky 12–14 jsou tmavé.
- **Zvuk** se nestavěl (mimo minimum), Pauza má proto 3 volby.
- **Service worker:** v prohlížeči náhledu se nedá zaregistrovat žádný SW (ani Domovův `/sw.js`, „unknown error when fetching the script“), takže offline je neověřené. Hra bez SW funguje.

## 2026-12-16 v noci · Brána B4: pustit s úpravou
- **Shrnutí:** hra pro ranní iPhone je technicky v pořádku (node --check OK, kontrola.py bez nálezů, curl 200 s `Cache-Control: no-cache`, ~260 kB i s písmy, 0 externích zdrojů, SW se scope své složky, bez `vh`, safe-area v HUD i pásu, visibilitychange/pagehide pauzují, localStorage v try, AudioContext není, DPR ≤ 3 nad bufferem LW × LH s předpočítanou vrstvou světla, `?ovladani=a` a zastavení před kuželem jsou, úroveň 1 učí vypínač až u řady 11). Ráno ji ale můžou shodit tyto body:
- **(1) Blokující, jen text:** STAV.md:3 posílá Vojtu na `http://127.0.0.1:8765/…`, to je na iPhonu sám telefon. Má tam být Tailscale adresa Domova (`https://minie.tail697977.ts.net/projekty/tovarna/catlight/`, z kritika neověřitelné, sandbox ji blokuje; ověřit curl z hubu). Jen přes HTTPS se SW vůbec zaregistruje.
- **(2) Domov smaže cache hry:** ~/kod/domov/app/sw.js:13 v activate maže všechny cache kromě své, tedy i `catlight-1`. Při příštím zvýšení verze Domova přijde Catlight o offline. Oprava v Domově: mazat jen `x.startsWith("domov-")` (mimo zakázku, zapsat jako úkol Domova).
- **(3) Zoom dvojklepem mimo scénu:** `touch-action: none` platí jen pro `.scena`; překryvy v `#vrstva` (Úvod, Pauza, Výsledek) ho nemají a iOS od verze 10 ignoruje `user-scalable=no`, `dblclick` preventDefault zoom nezastaví. hra.css:3 přidat `html { touch-action: manipulation; }`.
- **(4) Samovolná pauza:** hra.js:1394 pauzuje při každém `visualViewport` resize; v Safari (ne z plochy) se lišta při klepnutí u spodního okraje (pás!) umí rozbalit → hra spadne do Pauzy. Pauzovat jen při změně orientace nebo rozměru > 80 px.
- **(5) Ovládání A a víc prstů:** hra.js:1343 a 1345 berou `click`; iOS při druhém prstu na joysticku `click` často nepošle. Pro A přidat `pointerdown` na bAkce/bPrep (s `touch-action: none`).
- **(6) Drobnosti:** hra.js:1402 blokuje touchmove všude, takže Jak hrát/Úrovně nejdou rolovat, kdyby přetekly na 568 × 320 na šířku (ověřit); manifest `orientation: portrait` odporuje rozložení na šířku (Android zamkne); v STAV doplnit, že hra z plochy má vlastní úložiště, hvězdy ze Safari se nepřenesou.
- **Jak ověřeno:** čtení kódu, node --check, kontrola.py, curl 127.0.0.1:8765 (index, hra.js, sw.js, manifest, písma 200); iPhone a Tailscale neověřeny.
- **Brána B4:** pustit s úpravou: (1) a (3) před ránem povinně, (4) doporučeno, (2) jako úkol Domova, (5)–(6) až podle Z3.

## 2026-12-17 · Opravy po B5 (tester), změna úrovně 3
- **Rozhodnuto:** K1–K7 opraveny (catlight-3 až -8). Úroveň 3: jistič přesunut vedle východu (9,14), tma 10 s místo 6, nápověda „Teď!“ ve správnou chvíli – okno pro jedno cvaknutí 10,5 s z 20,7 s oběhu (dřív ~1 s). Varování „Pozor…“ 3 s před chycením.
- **Jak ověřeno:** vývojář klepáním v iframe 390/320/844×390 a ?ovladani=a, simulace v Node; Z3 (iPhone) dál neověřeno
- **Rozhodla:** vedoucí (změna mapy úrovně 3 – Vojtovi na vědomí)
