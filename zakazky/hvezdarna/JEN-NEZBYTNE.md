# Mirasky: jen to, co hráč zrovna potřebuje

Kontrola podle PLATFORMA.md, oddíl 1 (26. 12. 2026). Kód jsem jen četla, nic v něm není změněné. Čísla řádků platí k dnešnímu stavu `~/kod/mirasky/hra`, `cs.json` je `texty/cs.json`.

- **A (39):** jasně pryč, může jít rovnou do Továrny.
- **B (48):** Vojta to mohl schválit, nebo to něco učí. Nechat a ukázat mu před a po.
- Kde je v textu tří teček, je znění zkrácené. Čísla v příkladech jsou ze zkušební hry nebo ilustrační.

## Tabulka

| Obrazovka | Prvek | Dnešní znění | A/B | Proč | Co se tím změní |
|---|---|---|---|---|---|
| Kreslení | `kousek`, hra.js:480, cs.json:10 | kousek 1 z 1 | A | Souhvězdí má jediný kousek, řádek nic neříká. | U jednoho kousku je v kapsli jen jméno. U více kousků počet zůstává, říká, kolik zbývá. |
| Kreslení | `roj_radek`, hra.js:498, cs.json:49 | 5. 1. · bonus 15 s · 3 z 8 | A | Datum je dnešek a „bonus 15 s“ je vnitřní pravidlo, hráč podle něj nic neudělá. | Zůstane jen „3 z 8“. |
| Kreslení | `expozice_radek`, hra.js:493, cs.json:39 | kolem Polárky · 0° | B | Stupně při tahu naživo říkají, jak dlouhý je oblouk, „kolem Polárky“ opakuje nápovědu dole. | Zůstaly by jen stupně, a to až od začátku tahu. |
| Kreslení | `mlhovina_hud`, hra.js:488, cs.json:37 | 0/5 · Perseus | B | Počet říká, kolik zbývá najít. Souhvězdí učí, kde mlhovina leží, ale je i na výsledku. | Zůstal by jen počet. |
| Kreslení | `novy_stupen_4`, hra.js:639, cs.json:27 | Hvězdy teď svítí jako na skutečném nebi. | A | Popisuje, co je vidět, a hráč s tím nic neudělá. Kód ukazuje jen první novinku na řadě, tahle ji zabere. | Klíč se vynechá, ostatní novinky zůstanou. |
| Kreslení | `expozice_proti`, `expozice_po`, hra.js:636, cs.json:40–41 | Opiš palcem oblouk kolem Polárky, proti směru hodin. Dál se exponuje sama, nejdéle 8 hodin. | B | První věta říká, co udělat. Druhá učí, ale opakuje se u každé fotky. | Druhá věta jen u první fotky. |
| Kreslení | `nove_letadlo`, `nove_vlacek`, `nove_mraky`, hra.js:639, cs.json:29–31 | Nové: letadla. Tah je nechytá a hvězdy zůstanou na místě. | B | Učí novou překážku, ukáže se jednou. Dalo by se zkrátit. | „Letadla tah nechytá.“ |
| Výsledek | `v-cisla`, `c_presnost`, hra.js:1588; `v-souhrn`, hra.js:1649 | ★★ přesnost, hned pod tím ★★ 85 % · +75 světla | A | Tytéž hvězdičky dvakrát pod sebou. | Dlaždice přesnosti zmizí, zůstane souhrn. Rozbalený list se zkrátí a pomůže to i uříznutému řádku. |
| Výsledek | `v-cisla`, `tva_obloha`, hra.js:1593 | 42/88 Tvá obloha +1 | B | Odměna po dokončení, ale nic se podle ní nerozhoduje a postup je i v pruhu níž. Vznikla z testu hráčů UT1, ne z Vojtova schválení. | Po zrušení přesnosti by zmizela celá řada dlaždic. |
| Výsledek | `v-pruh`, hra.js:1728 a 1663 | Dnes nad tebou · 7 z 8, vpravo 88 % · +1 | A | Procenta i „+1“ opakují „7 z 8“ a délku pruhu. | Zůstane „Dnes nad tebou · 7 z 8“ a pruh. |
| Výsledek | `v-stitek`, `stitek_karta_odemcena`, index.html:72, hra.js:1603, cs.json:432 | Karta odemčená | A | Totéž říká hlavní tlačítko Otevřít kartu. | Štítek se neukáže, když je vidět tlačítko. Pro čtečku se odemčení ohlásí dál. |
| Výsledek | `v-tip`, `vysledek_tip`, index.html:98, hra.js:1657, cs.json:433, 512 | Tažením nahoru: podrobnosti, sdílení, Dobrou noc | A | Návod k ovládání se ukazuje po každém kreslení. Vysvětlivka patří jen na poprvé. | Zmizí po prvním rozbalení. Dobrou noc musí zůstat dosažitelná i pak. |
| Výsledek | `v-chybelo`, `chybelo`, hra.js:1646, cs.json:527 | Do 3. hvězdičky chybělo 5 %. | B | Láká zkusit to znovu, hvězdičky Vojta schválil 20. 12. Procenta jsou ale už o řádek výš. | Ukázat, jen když chybí málo (do 10 %). |
| Výsledek | `v-veta`, `veta_vysoko` a další, hra.js:1594, cs.json:307–311, 187 | Býk je teď nad obzorem. Aldebaran svítí oranžově, nad jihovýchodem. | B | Učí a je až po rozbalení. První půlka se kryje s „Kdy je vidět“ na kartě. | Zůstala by jen věta o hvězdě. |
| Výsledek | `v-vysvetli`, `prvni_hvezdicky`, `prvni_svetlo`, hra.js:1599, cs.json:351–352 | Hvězdičky ukazují, jak přesně máš zmapované celé souhvězdí. Čím přesněji kreslíš, tím víc světla. Světlo se za peníze koupit nedá. | B | Učí a ukáže se jen jednou. Poslední věta s prvním výsledkem nesouvisí. | Vynechat jen „Světlo se za peníze koupit nedá.“ |
| Výsledek | `v-denni`, `denni_hotovo`, `denni_serie`, hra.js:1652, cs.json:385–387 | Dnešní souhvězdí je hotové · Série: 3 | B | Sérii schválil Vojta 20. 12. („1 a, 2 a“). „je hotové“ hráč právě viděl. | Zůstalo by „Série: 3“. |
| Výsledek | `v-rocni`, `v_pocet`, rocninebe.js:88, rocninebe-texty.json:21 | Zimní nebe: 5 ze 6 souhvězdí | B | Třetí počítadlo na jednom výsledku, ale říká, že obraz je skoro celý. | Ukázat, jen když chybí jedno nebo je obraz celý. |
| Výsledek | `v-okoli`, `okoli_pocet`, okoli.js:168, cs.json:550 | Co je vedle? 6 blízkých souhvězdí | A | Počet nic nerozhoduje, v otevřené obrazovce je znovu. Platí i pro kartu. | Zůstane řádek „Co je vedle?“ se šipkou. |
| Výsledek mlhoviny | `v-veta`, `mlhovina_radek`, hra.js:1625, cs.json:36 | v souhvězdí Perseus · 5 z 5 hvězd | A | Počet je hned pod tím i v dlaždici 5/5 mladé hvězdy. | Zůstane „v souhvězdí Perseus“. |
| Výsledek mlhoviny | `c_jadro`, hra.js:1623, cs.json:58 | ×2 jádro | A | Vnitřní název násobiče. Nikde není řečeno, co je jádro a co ×2 znamená. | Dlaždice zmizí, odměna je započtená ve světle. |
| Výsledek mlhoviny | `c_svetla` v dlaždici, hra.js:1623, cs.json:56 | +100 světla v dlaždici a znovu +100 světla v souhrnu | A | Stejná informace podruhé. | Zůstane souhrn. |
| Výsledek mlhoviny | `v-mlh-kresba`, `kresba`, jinamlhovina.js:281, jinamlhovina-texty.json:21 | Obrázek je kresba podle skutečného tvaru. | B | Poctivě říká, že to není fotka. Opakuje se u každé mlhoviny. | Jen u první, v Knize nebe zůstane. |
| Výsledek mlhoviny | `v-mlh-n`, `pocet`, jinamlhovina.js:285, jinamlhovina-texty.json:21 | Mlhoviny: 17 z 29 | B | Bylo v zadání „jiná mlhovina“, sbírku ale ukazuje Kniha nebe. | Počet jen v Knize nebe. |
| Noční fotka | `vv-radek`, `snimek_radek`, hra.js:2908, cs.json:47 | Polárka · 8 h 0 min · oblouk 120° | A | Hodiny i stupně jsou hned pod tím v dlaždicích, a to jednou bez popisku. | Řádek zmizí, zůstanou dlaždice a dlaždice hodin dostane popisek. |
| Noční fotka | `c_kvalita`, hra.js:1632, cs.json:59 | 198° oblouk (výsledek večer) | B | Oblouk hráč právě nakreslil, ale určuje, kolik světla ráno dostane. Ráno se navíc ukázalo 120°, čísla tedy nesedí. | Buď říct, co víc stupňů přinese, nebo dlaždici vynechat. |
| Tip na večer a Další | `m-tip-dalsi`, `coPribehy`, `coZpameti`, `coMoje`, `co`, `coAtlas`, tip.js:161–162, tip-texty.json:21 | příběhy · zpaměti · moje · barvy · atlas | A | Šedý výčet zůstává i po rozbalení, kde jsou tytéž řádky pod ním. Při 130 % se láme na dva řádky. | Po rozbalení zmizí. Sbalený výčet nechat, říká, co je uvnitř. |
| Tip na večer a Další | `cas_zopakovat_veta`, index.html:109, cs.json:522 | Tolik obvykle dostaneš. | A | Šedý podtitulek, „+52“ se světlem u řádku je srozumitelné samo. | Oddíl má jen nadpis a řádky. Pro čtečku zůstane popis u čísla. |
| Tip na večer a Další | `m-obloha-t`, `obloha_zmenit`, hra.js:1864, cs.json:458, oblohy/index.json | Obloha: Dnešní obloha (IAU) · změnit | A | „IAU“ je odborný název a „změnit“ říká totéž co šipka. | „Obloha: Dnešní obloha“ a šipka. Platí i pro nadpis v Oblohách. |
| Tip na večer a Další | `m-pristi`, `dnes_v_noci`, hra.js:1909, cs.json:53 | Dnes v noci Kvadrantidy. | B | Roj je vzácný a stojí za zmínku, ale je i v Dnešní noci. Řádek není odkaz. | Přesunout jako poznámku k řádku Dnešní noc. |
| Tip na večer a Další | `m-novy-cil`, `novy_cil_m`, hra.js:1907, messier.js:136, cs.json:494 | Nový cíl: druhý atlas, Messierův katalog · 0 z 110. Příště … v souhvězdí …. | B | Po 88 souhvězdích říká, co dál. Je dlouhá a počet není potřeba. | „Další cíl: Messierův katalog“ a šipka. |
| Tip na večer a Další | `m-rocni`, `m-pribeh`, `pocet`, rocninebe.js:57, pribehy.js:68 | Zimní nebe 4 ze 6, Příběh: Královna, která se chlubila 5 ze 6 | B | Počet říká, že chybí málo. Zadání kola 3 počítá s počty dole. | Ukázat počet, až když je něco hotové. |
| Tip na večer a Další | `m-tip`, `naposledy`, tip.js:32 a 71, tip-texty.json:21 | Poslední kreslení: před 5 týdny. Najdeš tvar bez čar? | B | Tip Vojta schválil 26. 12. Datum vysvětluje, proč je na řadě, výzva se kryje s tlačítkem. | Zůstalo by jen „Naposledy před 5 týdny“. |
| Výběr | `vidnoKratce`, vyber.js:86–87, cs.json:249–251 | Dnes vidět celou noc | B | Pomáhá vybrat, co je dnes na nebi, a učí. Vojta schválil „Kdy je vidět“ na kartě, k výběru jsem schválení nenašla. | Podtitulek jen u těch, která dnes nejsou vidět celou noc. |
| Výběr | `denni_serie`, hra.js:612, cs.json:386 | Série: 3 | B | Schválená série. Podle čísla se nic nerozhoduje. | Zobrazit až na výsledku. |
| Souhvězdí (atlas) | `souhvezdi_titulek`, hra.js:2179, a řádek Kniha nebe, kniha.js:155 | Souhvězdí · 40 z 88 a pod tím Kniha nebe 40 z 88 | A | Stejný počet dvakrát pod sebou. | Kniha nebe je bez počtu. |
| Souhvězdí (atlas) | `navrh_radek`, hra.js:2248, cs.json:270 | 8 hvězd · nad jihozápadem | A | Počet hvězd nic nerozhoduje. Směr pomáhá hledat. | Zůstane „nad jihozápadem“. |
| Souhvězdí (atlas) | `atlas_hotovo`, `atlas_zamcena`, hra.js:2245, cs.json:435–436 | hotovo · karta zamčená, vedle štítek Zmapovat znovu | A | „hotovo“ je vidět z nakreslené siluety a štítek říká totéž podruhé. Při větším písmu se řádek láme na tři. | Zůstane „karta zamčená“ nebo hvězdičky a jeden štítek. |
| Souhvězdí (atlas) | `a-hledani-napoveda`, `hledani_napoveda`, index.html:135, hra.js:2183, cs.json:357 | Najdi, co znáš. Třeba Velký vůz. a hned pod tím Stačí začátek jména… | A | Při prvním otevření jsou dvě nápovědy k jednomu poli. | Zůstane jedna: „Stačí začátek jména, třeba Velký vůz.“, jen poprvé. |
| Souhvězdí (atlas) | `a-veta`, `atlas_veta`, hra.js:2185, cs.json:91 | Tvá obloha z 50° severní šířky. Klepnutím ukážeš skupinu na obloze. | B | Druhá věta učí skryté gesto, první opakuje Nastavení. Stačí jednou. | Jen druhá věta a jen poprvé. |
| Souhvězdí (atlas) | nadpisy skupin, hra.js:2198 | Zvěrokruh · 5 z 12 | B | Říká, kolik ve skupině zbývá. Vojtovo schválení jsem k počtu nenašla. | Počet jen u rozdělaných skupin. |
| Souhvězdí (atlas) | `ms_veta`, messier.js:168, cs.json:507 | Objekty najdeš hlazením, hvězdokupy M 7, M 44 a M 45 tahem bez čar. Klepni na objekt a zahraješ ho příště. | A | Dlouhý návod stojí v seznamu pořád a kreslení má vlastní nápovědu. | Zůstane „Klepni na objekt a zahraješ ho příště.“, jen poprvé. |
| Kniha nebe | `c_spojeno`, `album_chybi`, stranky.js:73–77, cs.json:54, 394 | Zmapováno / Chybí pod každým z 88 obrázků | A | Plná a čárkovaná silueta to ukazuje, a nad mřížkou je filtr. | Text zůstane jen pro čtečku. |
| Kniha nebe | `ms_typ_mlhovina`, kniha.js:109, cs.json:497 | mlhovina pod názvem Mlhovina v Orionu | A | Opakuje název. | Druh jen tam, kde není ve jméně. |
| Kniha nebe | `popis` u vlastních, kniha.js:145, moje-texty.json:21 | Moje souhvězdí v oddílu Moje souhvězdí | A | Podtitulek opakuje nadpis oddílu. | Zůstane jen vlastní jméno. |
| Kniha nebe | `al-pruh`, `milnik_dalsi`, `al-milniky`, stranky.js:63–67, cs.json:398 | Další milník: 50, 40 z 50, a štítky 10 25 50 88 | B | Album Vojta schválil 20. 12. („A ano zařaď“). Milník je tu ale třikrát: text, pruh a štítky. | Zůstal by pruh se štítky. |
| Kniha nebe | `kresby`, kniha.js:111, kniha-texty.json:21 | Kde chybí fotka, je kresba podle skutečného tvaru. | B | Poctivost u obrázků. | Přesunout do Zdrojů a licencí dole. |
| Kniha nebe | `kn-skoky`, `skok`, kniha.js:84 a 97–142 | Souhvězdí: 40 z 88, Mlhoviny: 16 z 29, Příběhy: … | B | Schválené v kole 3. Skoky slouží k pohybu, počty jsou navíc. | Skoky bez počtů. |
| Kniha nebe | `prichazi`, kniha.js:120, kniha-texty.json:21 | Přicházejí samy po kreslení, jen ne za úplňku a pár dní kolem něj. | B | Vysvětluje, proč mlhoviny nejdou vybrat. Je až po rozbalení. | Beze změny, nebo jen „Přicházejí samy po kreslení.“ |
| Karta souhvězdí | `k-stitek`, `k_odemceno`, index.html:323, hra.js:2072, cs.json:345 | Odemčená | A | Příběh i fotky jsou otevřené pod ním. | Štítek zmizí. |
| Karta souhvězdí | `k-stav` a `k-pruh`, hra.js:2059–2065, cs.json:257, 62 | Zatím nezmapované · 4 kousky, pod tím 0 ze 4 | A | Totéž dvakrát, silueta je navíc čárkovaná. | Před začátkem jen „4 kousky“ bez pruhu. Rozdělané jen pruh „1 ze 4“. |
| Karta souhvězdí | `k-hvezda`, `udaj`, hra.js:2025 a 2075 | 2,22 mag · K0-IIIa | B | Odborné údaje učí zvídavého hráče, ostatní jim nerozumí. PLATFORMA patří o klepnutí dál. | Zůstalo by jméno hvězdy, údaje do sbaleného oddílu. |
| Karta souhvězdí | `za_veta`, zaostri.js:86, cs.json:563 | Zaostři dalekohled, pod tím Souhvězdí Labuť: je tu něco k vidění. | A | Šedý podtitulek bez obsahu, jméno je v nadpisu karty. | Zůstane „Zaostři dalekohled“. |
| Karta souhvězdí | `misto_vzdy`, stranky.js:109 a 121, cs.json:388 | U tebe (50°) nikdy nezapadá, střed vystoupí až 80° nad obzor. | B | Učí, ale text karty často říká totéž pro Česko. | Věta jen tam, kde to text karty neříká. |
| Karta souhvězdí | `k_zdroje_uvod`, stranky.js:142, cs.json:319 | Texty jsou vlastní, napsané z faktů z těchto zdrojů. Fotky ESO… | B | Licence musí zůstat a je sbalená. Kredit je i u každé fotky. | Beze změny, nebo jen v Titulcích a licencích. |
| Zaostři | `za_objekt`, zaostri.js:121, cs.json:609 | Objekt: …, Vyfoceno: 5. ledna 2027 | B | Jméno objektu učí a datum je vzpomínka. Popisky řádků by stačilo spojit. | „Mlhovina …, 5. ledna 2027“ na jednom řádku. |
| Zaostři | `za_pozn`, zaostri.js:122 a 144, cs.json:565 | Fotka je z velké hvězdárny. Malým dalekohledem uvidíš méně. | B | V zadání ovládání, poctivé a učí. Je na dvou místech, po vyfocení i na kartě. | Jen po prvním vyfocení, na kartě zůstane kredit. |
| Hvězdy podle barvy | `zadani`, barvy-texty.json:21 | Seřaď hvězdy od nejžhavější po nejchladnější. Klepni na hvězdu a skočí na zvýrazněné místo. | B | Učí, ale vrací se při každé další pětici a kraje jsou popsané Nejžhavější a Nejchladnější. | Celý návod jen poprvé. |
| Hvězdy podle barvy | jména souhvězdí pod hvězdami, barvy.js | Alpheratz, modrá, Andromeda | B | Učí, kam hvězda patří. Při 130 % na 360×640 je v poli pět třířádkových dlaždic. Slovo barvy musí zůstat kvůli barvosleposti. | Souhvězdí až po umístění. |
| Celé nebe zpaměti | `pocet` na začátku, zpameti-texty.json:21 | Zpaměti: 0 souhvězdí | A | Nula hned pod nadpisem Celé nebe zpaměti nic neříká. | Počet se objeví od prvního hotového. |
| Celé nebe zpaměti | `zbyva`, zpameti-texty.json:21 | Tady jich znáš ještě 42. Nic se nepočítá na čas a kdykoli jde skončit. | B | Uklidňuje, ale je tu pořád a tlačítko Pro dnešek stačí říká totéž. | Druhá věta jen poprvé. |
| Příběhy a Roční nebe | `radek`, `pocet` a `chybi`, rocninebe.js:102–107, rocninebe-texty.json:21 | Zimní nebe: 4 ze 6 a pod tím Chybí Orion a Býk. | A | Jmenný výčet říká víc než počet. | V nadpisu zůstane „Zimní nebe“, výčet pod ním. Platí i pro příběh (pribehy.js:68). |
| Příběhy a Roční nebe | `mytus`, `historie`, pribehy.js:177, pribehy-texty.json:21 | Báje / Skutečná historie | B | Odlišuje pověst od skutečnosti, to učí. | Štítek jen u skutečné historie, bájí je většina. |
| Příběhy a Roční nebe | `nejdriv`, pribehy.js:191, rocninebe.js:109 | Nejdřív dokonči: Zimní nebe. | B | Vysvětluje, proč to nejde hned. | Beze změny. |
| Kvíz | `kz-uvod`, `kviz_uvod`, kvizhra.js:26, cs.json:362 | Vítej zpátky. Tři rychlé otázky z tvé oblohy, nebo rovnou hraj. | B | Otevře se sám po návratu, takže hráč má vědět proč. Tři tečky a Přeskočit to ale ukazují. | Jen při prvním kvízu. |
| Kvíz | `kz-skore`, `kviz_vysledek`, kvizhra.js:85, cs.json:374 | Kvíz: 1 ze 3 | B | Tři barevné tečky nahoře ukazují jen postup, správné odpovědi ne. | Vynechat, správnost poznačit v tečkách. |
| Kvíz | `kz-pristi`, kvizhra.js:88–89, cs.json:375–376 | Zítra znovu: Rydlo a Oltář. Za pár dní: Honicí psi. | B | Učení opakováním, které Vojta chtěl. Rozvrh ale hráč neovlivní. | Zůstalo by „Zítra znovu: Rydlo a Oltář.“ |
| Dnešní noc | `nc-vidno`, `noc_vidno`, hra.js:1927, cs.json:401 | Dnes v noci je vidět 49 z 88 souhvězdí | B | Obrazovku Vojta schválil 20. 12. Počet nic nerozhoduje. | Nadpisem by byl seznam „Dnes nad tebou“. |
| Dnešní noc | `noc_mesic`, index.html:303, cs.json:402 | Měsíc, pod tím Měsíc ubývá, nov bude 7. ledna. | A | Nadpis opakuje první slovo věty. | Karta má jen větu, nadpis zůstane pro čtečku. |
| Profil a Sdílet | `p-obloha`, `p-cisla`, `p-album-n`, hra.js:2614, 2840, 2845 | Moje obloha 40 z 88, dlaždice 40 zmapováno, Kniha nebe 40 z 88 | A | Stejné číslo třikrát na jedné obrazovce. | Zůstane jen v nadpisu. |
| Profil a Sdílet | `c_svetla` v `p-cisla`, hra.js:2840 | 900 světla | A | Zůstatek je v kapsli nahoře a v obchodě, tady se neutrácí. | Dlaždice zmizí. |
| Profil a Sdílet | `p-cisla` dny a `p-hvezdicky`, hra.js:2840–2843, cs.json:396–397 | 1 den hry, Hvězdičky za přesnost: 0 | B | Statistiky Vojta schválil 20. 12. Nula ale nic neříká. | Ukázat až od první hvězdičky a od druhého dne. |
| Profil a Sdílet | `sdilet_veta` v Profilu, index.html:560, cs.json:316 | Obrázek tvé oblohy, bez jména a polohy. | A | Stejná věta je hned po klepnutí v náhledu (index.html:527), kde se rozhoduje. | Zůstane jen v náhledu. |
| Profil a Sdílet | `nic_neposila`, index.html:552, cs.json:125 | Nic se neposílá na server. | B | Uklidňuje u jména a obrázku. Říká to i Soukromí. | Nechat jen v Soukromí. |
| Menu a Jak hrát | `mn-svetlo-n`, `mn-pocet2`, hra.js:2276 | Za světlo 900, Souhvězdí 40 z 88 | A | Světlo svítí v kapsli nad menu, počet je v nadpisu další obrazovky. | Řádky bez čísel. |
| Menu a Jak hrát | `vydavatel`, hra.js:1133, cs.json:438 | Mirasky · hra od Minie · verze 1.0 | A | Verzi v menu hráč nepotřebuje, je i dole v Nastavení. Značku Vojta schválil 19. 12. | „Mirasky · hra od Minie“. |
| Menu a Jak hrát | `jak_svetlo`, `zdarma_veta`, index.html:264–265, cs.json:305, 326 | Za každý zmapovaný kousek dostaneš světlo… Světlo se za peníze koupit nedá. | B | Učí a hráč si to otevřel sám. O penězích mluví i Za světlo a Oblohy. | Větu o penězích nechat jen u obchodu. |
| Menu a Jak hrát | `jak_veta`, index.html:266, cs.json:147 | Prohrát nejde. | B | Šedá věta pod hranou displeje, ale uklidní hráče, který se bojí chyby. | Přesunout k první větě návodu. |
| Nastavení | `n-poloha-veta`, `bez_polohy_veta`, hra.js:2730, cs.json:226 | Podle polohy telefonu, pod tím Platí, když polohu vypneš nebo nepovolíš. | A | Věta patří k ručnímu výběru, u vypnutého přepínače nedává smysl. | Při vypnuté poloze bude řádek bez podtitulku. |
| Nastavení | `n-obloha-veta`, `obloha_veta`, `obloha_rucne`, hra.js:2752, cs.json:117, 324 | Podle časového pásma telefonu: 50° severní šířky. Polohu nepotřebuju. | A | Šířka je hned nad tím ve výběru a poslední věta nic neřeší. | Zůstane „Podle časového pásma telefonu.“, při ruční volbě nic. |
| Nastavení | `n-poslat`, `stat_poslat`, index.html:417–418, cs.json:295; `n-napsat`, index.html:409 | Napsat vývojářům a dole Poslat zpětnou vazbu vývojářům, e-mail a Kopírovat adresu | A | Dvě cesty k témuž na jedné obrazovce. | Zůstane Napsat vývojářům, adresa je v něm (index.html:168). Statistiky se přiloží tam. |
| Nastavení | `n-stat-souhrn`, `stat_souhrn`, hra.js:2677, cs.json:293 | 12 záznamů · 0 vzkazů | A | Vnitřní počítadlo, hráč neví, co je záznam. | Řádek zmizí, smazání má dál svoje potvrzení. |
| Nastavení | `zen_veta`, index.html:388, cs.json:381 | Po tahu bez hvězdiček a čísel. Světlo i rekordy se počítají dál. | B | Bez vysvětlení by nikdo nevěděl, co je Zen. Druhá věta je navíc. | Zůstala by první věta. |
| Oblohy a Za světlo | `ob_pocet` u řádku, obchod.js:85 a 115, cs.json:491 | Dnešní obloha (IAU), 88 obrazců | B | U placených říká, co za cenu dostanu, a to musí zůstat. U základní oblohy zdarma nic nerozhoduje. | Počet jen u placených. |
| Oblohy a Za světlo | `bl-navic`, `bl-obsah`, `bl-popis`, index.html:196–208, obchod.js:293–294 | popis, Co uvidíš navíc a Co je uvnitř | B | Obsah před nákupem má být úplný, ale totéž říká třemi oddíly. | Popis a jeden oddíl se seznamem. |
| Oblohy a Za světlo | `mas_svetla`, hra.js:2572, cs.json:77 | Máš 900 světla. | B | Rozhoduje se podle toho, na celé obrazovce kapsle nahoře není. | Beze změny, případně jen číslo se značkou v hlavičce. |
| Moje noc | `mn_cas_veta`, `mn_misto_veta`, `mn_soukromi`, index.html:226–232, cs.json:447, 449, 453 | Seznam je v telefonu, poloha se nezjišťuje. a dole Datum a místo zůstanou jen v telefonu. | A | Totéž o soukromí dvakrát na jednom formuláři. | U místa zůstane „Napiš začátek jména obce.“, soukromí jednou dole. |
| Konec večera | `dobrou_noc_veta`, hra.js:1790, cs.json:70 | Obloha na tebe počká. | B | Nic neřeší, ale je to rozloučení a tón hry. Zmizí samo. | Beze změny, nebo tichý konec bez hlášky. |

## Uříznuté řádky na 360×640

| Kde | Písmo | Co je uříznuté | Návrh |
|---|---|---|---|
| Výsledek, rozbalený | 130 % | „Do 3. hvězdičky chybělo 5 %.“ je napůl schované pod tlačítky, `v-chybelo`, index.html:82. Tlačítka zabírají tři řady. | Vypustit dlaždici přesnosti a štítek (řádky A výše) a znovu změřit. Tři rychlé otázky přesunout z pásu tlačítek do obsahu. |

Pod tlačítky jsem jinou uříznutou řádku nenašla. V rolovacích obrazovkách končí řádek na hraně displeje (Jak hrát při 100 i 130 %, Dnešní noc při 130 %), dá se k němu dojet a tlačítko ho nekryje.

## Co zůstává a proč

- Kdy je vidět na kartě: schválil Vojta. Ceny, Zdarma, podmínky nákupu, Obnovit nákupy, potvrzení smazání, chyby, autoři a licence fotek, popisky pro čtečku.
- „Teď máš na: …“ na výsledku: hráč podle toho vybírá.
- Slovo barvy u hvězd: bez něj barvoslepý hráč nehraje.

## Co jsem neověřila naživo

- Roj a jeho kartu, seznam Messierova katalogu, Moje noc a hotový nález v Zaostři (fotka se v náhledu nespustila) jsem posoudila jen z kódu a textů.
- Malý displej jsem měřila při roztaženém listu nahoře, ne při každé poloze rolování. Dalekohled jen v úvodním stupni.
- Prošla jsem češtinu. Delší jazyky (němčina, francouzština) můžou řádky lámat jinak.
- Otoč nebe a Domaluj jsou vynechané, prošly zvlášť.
