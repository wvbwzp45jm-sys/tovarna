# Mirasky 24. 12., balík B: pět stupňů obtížnosti

Zdroj: ZIVE-ZADANI.md verze 5, volba 3; EKONOMIKA-SVETLA.md oddíl 7 (přečíst celý) a oddíl 3 (opakování). Až po balíku A.
**Přesná čísla, pomoc, ústupek, věty a testy: `PODKLAD-V5-STUPNE-NAVSTEVA-KUKATKO.md` oddíly 1 a 2. Kde se liší od textu níž, platí podklad.**

- **Stupeň nového souhvězdí** určuje pořadí = kolik jich hráč už dokončil (1.–5., 6.–15., 16.–30., 31.–55., 56.–88.), ne skupina, do které patří. Hranice do parametrů. Stejné hranice mají ceny, držet je na jednom místě.
- Co je vidět, podle tabulky v oddílu 7. Volba 4 platí ve všech stupních: hvězdy souhvězdí jsou vidět vždy. Stupeň 4 bere jen zvýraznění (skutečný jas mezi ostatními), stupeň 5 navíc rozšiřuje výřez a přidá slabší hvězdy okolo.
- **Start je vyznačený vždy.**
- **Pomoc** ve všech stupních: po 6 s váhání nebo 2 chybných hvězdách se rozsvítí další hvězda a čára k ní. Zdarma. Dnešní nápovědy v kódu nejdřív najít a sjednotit, ne přidat druhou.
- **Ubrání:** po 2 nových souhvězdích pod 1★ o stupeň níž, po 2 na 3★ zpátky. Hráči to neoznamovat, cena se nemění.
- **Opakování v rozvrhu** je o stupeň těžší než minule, nejvýš 5. Mimo rozvrh ve stupni prvního dokreslení. Přesně: stupeň prvního dokreslení + `stav.opak[id].k`, nejvýš 5. Příplatek `ceny.opakovani.zaStupen` = 0,1 za stupeň nad prvním (oddíl 3); částka na výběru a na výsledku musí sedět.
- **„Vždy s čarami“** v Nastavení → přístupnost, odměna stejná.
- Překážky (letadlo, mraky, mlha) jdou se stupněm jako dnes, ale nikdy v prvních pěti.
- **Rozehraná hra:** nic se neubírá. Rozdělaný kousek dokončit ve stupni, ve kterém začal. Neznámý minulý stupeň u opakování = 1.
- Prémiové oblohy s méně obrazci: hranice podle pořadí na té obloze, stačí to samé pravidlo.
- Texty `novy_stupen_2` až `_5` přepsat, aby odpovídaly tabulce, 20 jazyků. Nová věta se ukáže jednou.
- `data/jadro.py` a `hra/jadro.js` ve shodě. Simulace ekonomiky přepočítat a napsat dopad na tempo.

Hotovo: testy ke každé odrážce, stará uložení projdou, hra.js do stropu. Naživo snímek každého stupně na 390 px.
