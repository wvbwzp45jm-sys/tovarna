# Mapemo: jen to, co hráč zrovna potřebuje

Kontrola podle PLATFORMA.md, oddíl 1 (26. 12. 2026). Hru jsem prošla v češtině na 360×640 a 390×844, sestavení `e6e1bc8`. Main `d4a17fa` se od něj liší jen textem zásad. Kód jsem jen četla, nic v něm není změněné. Čísla řádků platí k `~/kod/mapy/app`, `cs.json` je `texty/cs.json`.

- **A (42):** zbytečné nebo dvakrát, může jít rovnou do Továrny.
- **B (40):** Vojta to mohl schválit, nebo to něco učí. Nechat a ukázat mu před a po.
- Kde je v textu tří teček, je znění zkrácené. Čísla v příkladech jsou ze zkušební hry nebo ilustrační.
- Závěr dne má vlastní návrh, který čeká na Vojtu, proto je celý v B.

## Tabulka

| Obrazovka | Prvek | Dnešní znění | A/B | Proč | Co se tím změní |
|---|---|---|---|---|---|
| První návštěva | `rada.navZkus`, prvni.js:88, cs.json:316 | A je na mapě! Teď to zkus bez čáry. Kroužky ti zůstanou. | A | Prostřední věta je totéž co tlačítko Zkusit bez čáry pod ní. | „A je na mapě! Kroužky ti zůstanou.“ |
| První návštěva | `m-karta-nova` v první návštěvě, karta.js:224, karty-texty/cs.json:43 | Odemkla se ti karta: Česko | A | Řádek nejde otevřít a hráč ještě neví, co karta je. Nic s ním neudělá. | Zmizí. Karta zůstane odemčená a najde ji v atlasu. U dalších zemí řádek zůstává. |
| První návštěva | `navsteva.vyber`, cs.json:339 | Česko máš. Vyber na mapě další zemi, nebo začni u sousedů. | A | Česko je vybarvené na mapě a souseda nabízí tlačítko i oranžový obrys. Po znovunačtení navíc píše Česko, i když poslední bylo Polsko. | „Vyber další zemi.“ |
| První návštěva | `m-zpameti`, app.js:254, cs.json:326 | Umím to zpaměti | B | Zkušenému ušetří krok. Nový hráč ale ještě neví, co je „to“, a je to jediné tlačítko na obrazovce. | Vynechat, zpaměti přijde samo hned další den. |
| Kreslení | `m-tah`, `m-smaz-caru` před první čarou, app.js:241–242, cs.json:70, 71 | Vrátit tah, Smazat (šedá, nejdou zmáčknout) | A | Před první čarou není co vracet ani mazat. | Objeví se s první čarou. Místo pod nimi zůstane, papír se nepohne. |
| Kreslení | `pokyn.ukazkaDrzi`, cs.json:395 | Prohlédni si tvar. Až si ho zapamatuješ, klepni na tlačítko. | A | Druhá věta opakuje jediné tlačítko Mám to, kreslím. | „Zapamatuj si tvar.“ |
| Kreslení | `pokyn.1uz`, `pokyn.bodyuz`, app.js:273–287, cs.json:61, 63 | Obtáhni čáru dokola až k začátku. Začni u plného kroužku. | B | Učí ovládání, ale je u každé země znovu. | Celý pokyn u prvních dvou kreseb každého stupně, pak jen po chvíli bez tahu. Čtečka ho má vždy. |
| Kreslení | `pokyn.kus`, app.js:281, cs.json:59 | Doplň kus: Mazury a Suwałki. Doprava skoro jako podle pravítka, jen na konci mírně dolů. | B | Jméno i pomůcka učí tvar. Na malém telefonu jsou to ale tři až čtyři řádky a kus je vidět na malé mapce. | „Mazury a Suwałki: skoro rovně doprava, na konci dolů.“ |
| Kreslení a všechny mapy | čísla stupňů na rámu mapy, mapa-kresli.js:67 | 14°, 16°, 18°, 48° až 52° | B | Rám patří ke vzhledu „Vytištěný atlas“, který Vojta vybral 24. 12. Podle čísel se nic nerozhoduje a jsou na každé mapě. | Rám a síť zůstanou, čísla zmizí. |
| Výsledek | `rada.sedi`, vysledek.js:85, cs.json:85 | Sedí celý. (vedle ★★★ a 100 %) | A | Potřetí totéž. | Řádek zmizí, čtečka ho dál ohlásí. Při nižším výsledku rada zůstane. |
| Výsledek | `srovnani.rekord`, vysledek.js:90, cs.json:93 | Tvůj nejlepší výsledek v tomhle stupni, předtím 68 %. | A | „V tomhle stupni“ je vnitřní dělení hry a věta zabere dva řádky. | „Nejlepší výsledek, předtím 68 %.“ |
| Výsledek | `srovnani.minule`, vysledek.js:89, cs.json:92 | Předtím 62 %, teď 74 %. | A | Procento „teď“ stojí o řádek výš u hvězdiček. | „Předtím 62 %.“ |
| Výsledek | `srovnani.nejlepsi`, vysledek.js:90, cs.json:94 | Nejlíp v tomhle stupni: 100 %. | B | Připomíná starý výsledek, když se nepovedlo. Hráč podle toho nic neudělá, rekord je na kartě. | Vynechat. |
| Výsledek | procento vedle hvězdiček, vysledek.js:129 | ★★☆ a vpravo 77 % | B | Dvě známky za jednu kresbu. Procento ukáže malé zlepšení, hvězdičky ne. | Zůstanou hvězdičky, procento až na kartě a při zlepšení. |
| Výsledek | `rada.kdeKus`, `rada.kus`, vysledek.js:85–87, cs.json:398, 86 | Nejvíc uhýbá kousek vpravo nahoře, asi o 126 km. | B | Rada je hlavní nápad hry. Kousek je ale na mapě oranžový a kilometry nic nerozhodují. | „Nejvíc uhýbá kousek vpravo nahoře.“ |
| Výsledek | `m-cele-znovu`, vysledek.js:134, cs.json:103 | Celé znovu nad tlačítky Těžší stupeň a Procvičit ten kus | B | Třetí volba, se sdílením čtvrtá. | Na výsledku dvě tlačítka, celé znovu z karty země. |
| Výsledek | `m-sdilet-kresbu`, app.js:119, cs.json:384 | Sdílet obrázek | B | Sdílení je společná funkce, ale nabízí se i u jedné hvězdičky a bere řádek, kvůli kterému tlačítka sjedou pod okraj. | Jen u tří hvězdiček. |
| Výsledek | `m-vzpominka`, vzpominka.js:37–39 | Voda odtud teče do tří moří: Severního, Baltského a Černého. | B | Učí a Vojta ji schválil 25. 12. Zadání říká, že když se nevejde nad tlačítka, neukáže se. Na 360×640 se ukázala a tlačítka jsou uříznutá. | Zůstane, jen když se s tlačítky vejde. |
| Výsledek | `m-karta-nova`, karta.js:208, karty-texty/cs.json:4 | Karta je odemčená: Rakousko | B | Novinka, jde otevřít a karty Vojta schválil. Jméno je i v nadpisu. | „Otevřít kartu“ a šipka. |
| Atlas | `m-na-rade` a oranžový obrys, atlas-mapa.js:158, cs.json:351 | Na řadě: Německo | A | Karta Dnes přitom chce nejdřív opakovat a zemi si hráč stejně vybírá ze tří. Dvě různé rady na jedné obrazovce. | Řádek zmizí. Obrys jen tehdy, když je nová země opravdu na řadě. |
| Atlas | nadpis karty Dnes, atlas.js:143, cs.json:12 | Dnes nad jediným tlačítkem Vybrat další zemi | A | Nadpis nad jedním tlačítkem nic nepřidá. | Zůstane jen tam, kde je pod ním seznam. Pro čtečku vždy. |
| Atlas | `m-zbytek` bez tlačítka, atlas.js:151 a 154, cs.json:153 | Ještě 1 počká na zítřek. | A | Před opakováním s tím hráč nic neudělá. | Ukáže se až po dnešní dávce, vedle tlačítka Zopakovat i zbytek. |
| Atlas | řádek měst v kartě Dnes, mesta-obrazovky.js:80–81, cs.json:297, 298 | Města: Polsko, k zopakování: 5, pod tím Zopakovat města | A | Řádek a tlačítko říkají totéž, počet nic nerozhoduje. | Jedno tlačítko „Zopakovat města: Polsko“. |
| Atlas | důvod u země, atlas.js:150, cs.json:151, 22, 20 | dnes bez čáry, čas na zopakování, minule to nesedělo | B | Vysvětluje rozvrh hry. Hráč klepne na Zopakovat tak jako tak. | Zůstanou jen jména zemí. |
| Atlas | `dnes.blednou`, atlas.js:150, cs.json:146 | Barvy trochu vybledly. Každou obnovíš jedním nakreslením. | B | Učí, proč mapa bledne, ale vrací se každý den. | Jen první dva dny. |
| Atlas | počty zamčených světadílů, atlas-mapa.js:152, cs.json:174 | Afrika 52 tvarů, Asie 43 tvarů | A | Hráč s nimi nic neudělá, a že jsou zamčené, se dozví až po rozbalení. | „zamčené“. |
| Atlas | počty v listu Světadíl, atlas-mapa.js:133, cs.json:257 | Evropa 4 z 54 tvarů, Afrika zamčené · 52 tvarů | A | O řádek výš na mapě stojí 4 ze 41 zemí. Dvě různá čísla pro totéž. | Jen jméno, fajfka nebo „zamčené“. |
| Atlas | stav země v oblasti, atlas-mapa.js:144, cs.json:32, 259 | v atlasu, ještě nenakreslené | A | Mapa nahoře to ukazuje barvou a u většiny řádků je stejný text. | Text jen tam, kde se dá něco udělat: bledne, zkus znovu. Pro čtečku zůstane všude. |
| Atlas | počty oblastí, atlas-mapa.js:155, cs.json:256 | Střední Evropa 4 z 8, Západní Evropa 0 z 6 | B | Říká, kolik v oblasti zbývá, ale nuly jsou u pěti řádků ze šesti. | Počet jen u rozdělaných oblastí. |
| Atlas | `m-sdilet`, app.js:119, cs.json:384 | Sdílet obrázek mezi mapou a kartou Dnes | B | Odsouvá hlavní tlačítko na malém telefonu na spodní okraj. | Ikona vedle + a −. |
| Atlas | řádek Karty, karta.js:77–78, karty-texty/cs.json:45 | Karty 4 z 303 | B | Sbírka láká, ale podle čísla se nic nerozhoduje. | „Karty“ a šipka, počet by pak nebyl nikde. |
| Atlas, vrstva Města | počty u zemí, mesta-obrazovky.js:94, cs.json:282 | 0 z 15 u 41 zemí | A | Samé nuly, dokud hráč města nehrál. | Počet jen tam, kde už nějaké umí. |
| Atlas, vrstva Města | `mesta.atlasUmis`, mesta-obrazovky.js:100, cs.json:301 | Evropa · umíš 0 z 586 měst | B | Postup, ale velké číslo proti nule spíš odradí. | „Evropa“, počet až od prvního města. |
| Výběr další země | `kam.soused`, kam.js:83, cs.json:419 | soused: Turecko | B | V zadání z 25. 12. Vojtou schváleno („u každé tvar, jméno a proč“). Mapa pod výběrem to ukazuje. | Vynechat. |
| Seznam a hledání | `m-druh`, atlas.js:166, cs.json:164 | Stát pod jménem Španělsko | A | U zemí to nic nepřidá a nad seznamem je filtr Země, Řeky, Ostrovy. | Druh zůstane u řek, ostrovů a území. |
| Seznam a hledání | `atlas.nenakresleno`, atlas.js:164, cs.json:32 | ještě nenakreslené u 50 z 54 | A | Místo obrysu jsou jen tečky, je to vidět. | Text jen pro čtečku. |
| Seznam a hledání | `atlas.ceka`, `atlas.zitra`, atlas.js:164, cs.json:33, 141 | 7 kusů bledne, zítra 6 kusů | A | „Kusy“ jsou vnitřní dělení obrysu, počet nic nerozhoduje. | „bledne“, jinak nic. |
| Seznam a hledání | `m-pocet`, atlas.js:140, cs.json:171 | Nakresleno 4 z 54 | A | Třetí počet na obrazovce, při hledání se navíc nemění podle výsledku. | Zmizí, pro čtečku zůstane. |
| Seznam a hledání | `m-svetadil`, atlas.js:138, cs.json:169 | Světadíl: Evropa | B | Výběr světadílu je i nahoře u mapy. S jedním odemčeným není z čeho vybírat. | Ukázat až od druhého světadílu. |
| Karta země | štítek Odemčená, karta.js:116, karty-texty/cs.json:3 | Odemčená | A | Příběh i fotka jsou otevřené pod ním. Stejně u Mirasek. | Štítek zmizí. |
| Karta země | `karta-stav` u nové země, karta.js:124, karty-texty/cs.json:5 | Zatím nenakreslené, pod tím Nakreslit Francii | A | Tlačítko říká totéž. | Řádek zmizí. |
| Karta země | název stupně v tlačítku, atlas.js:192, cs.json:51, 41 | Kreslit: S body | A | Vnitřní název stupně, jiný tu hráč vybrat nemůže. | „Kreslit“. |
| Karta země | řádek Města, karta.js:128, cs.json:282 | Města 0 z 15 | A | Nula nic neříká. | „Města“ a šipka, počet od prvního města. |
| Karta země | rozvrh v listu Kusy, atlas.js:195, cs.json:55 | Vrátí se zítra: dnes bez čáry. u všech 7 kusů | A | Vnitřní rozvrh, stejný text sedmkrát, a „zítra“ s „dnes“ si odporují. | Zůstanou jména kusů, nadpis bude „Procvičit kus“. |
| Karta země | procenta v listu Kusy, atlas.js:195 | 100 % u kusu | B | Pomůže vybrat slabý kus, u samých stovek nic neříká. | Jen u kusů pod 80 %. |
| Karta země | `karta-stav`, karta.js:124, cs.json:267 | Polsko si zopakuješ zítra | B | Velký řádek hned pod mapou, ale opakování připomene karta Dnes. | Vynechat. |
| Karta země | `m-ukazat-atlas`, karta.js:131, karty-texty/cs.json:8 | Ukázat v atlasu | B | Mapa se sousedy je na kartě nahoře. Hodí se jen po příchodu ze seznamu. | Klepnutí na mapu na kartě. |
| Karta země | údaj Sousedé, karta.js:135, karty-texty/cs.json:33 | Německo, Česko, Slovensko, Ukrajina, Bělorusko, Litva, Rusko | B | Učí a karty Vojta schválil. Odsouvá tlačítko Kreslit o dva řádky. | Přesunout k příběhu. |
| Mapa měst | doporučení, mesta-obrazovky.js:69, cs.json:286 | Doporučujeme: prvních 5. | A | Prvních 5 je už předvybraných. | Řádek zmizí. |
| Mapa měst | `m-bez-karty`, karta.js:88 a 193–194, karty-texty/cs.json:58 | Kartu má zatím jen prvních 5 měst země. | A | Vysvětluje, co hra ještě nemá. Hráč s tím nic neudělá. | Zmizí. Po klepnutí na město bez karty zůstane jeho místo na mapě. |
| Mapa měst | `m-mesta-umis`, mesta-obrazovky.js:67, cs.json:280 | Umíš 0 z 15 | A | Největší text na obrazovce a je to nula. | Ukáže se od prvního města. |
| Mapa měst | `mesta.kdyUmis`, mesta-obrazovky.js:72, cs.json:308 | Město umíš, až ho trefíš ve dvou různých kolech. Když ho potom mineš, vrátí se k procvičení. | B | Učí pravidlo, ale stojí tu pořád. | Jednou, po prvním kole. Jen první věta. |
| Mapa měst | stav karty u města, karta.js:199, karty-texty/cs.json:41 | zamčená karta u prvních 5 měst | B | Říká, že je co odemknout, ale pětkrát pod sebou. | Zámek jen v obrazovce Karty. |
| Kolo měst | `mesta.kde`, mesta.js:102, cs.json:118 | 1 z 5: kde leží Varšava? Táhni po mapě, bod je nad prstem. | A | Návod k ovládání u každé z pěti otázek i v dalších kolech. | Návod jen u první otázky prvního kola, potom „1 z 5: kde leží Varšava?“ |
| Kolo měst | `mesta.vedle`, mesta.js:107, cs.json:120 | Varšava: vedle o 80 km. Skutečné místo je fialová tečka. | A | Vysvětlivka po každé chybě. | Druhá věta jen poprvé. |
| Kolo měst | zahlášení karty během kola, karta.js:251, karty-texty/cs.json:4 | Karta je odemčená: Praha | A | Za chvíli zmizí, nejde otevřít a souhrn kola ji ukáže znovu. | Zůstane jen v souhrnu. |
| Kolo měst | `m-mesta-minute`, mesta.js:116, cs.json:309 | Vedle: Varšava (80 km), Krakov (307 km), Vratislav (295 km), … | A | Mapa nad tím má u každého města jméno i čáru k tvému bodu. Tři řádky textu. | Zůstane „Sedí 0 z 5.“ a mapa. Výčet jen pro čtečku. |
| Kolo měst | `m-leg2`, mesta.js:101, cs.json:292, 293 | tvůj bod, skutečné místo | A | Legenda po každém kole. U kreslení se ukazuje jen dvakrát. | Stejně jako u kreslení: první dvě kola. |
| Kolo měst | `mesta.trefa`, mesta.js:107, cs.json:119 | Praha: trefa, vedle jen o 1 km. | B | Kilometry potěší přesného hráče, ale „trefa“ a „vedle“ si odporují. | „Praha: trefa.“ |
| Kolo měst | `m-karty-kola`, karta.js:260–261, karty-texty/cs.json:42 | Odemčené karty a řádek za každé město | B | Karty jdou otevřít. Čtyři řádky ale vytlačily tlačítka pod okraj. | Jeden řádek „Odemčené karty: 4“, ten otevře seznam. |
| Kolo měst | `m-mesto-znovu`, mesta.js:120, cs.json:294 | Zkusit znovu: Krakov | B | Třetí tlačítko, lámané na tři řádky. Minuté město se do dalšího kola vrátí samo. | Zůstanou Další kolo a Na mapu měst. |
| Karta města | `m-karta-zavrit`, karta.js:175, karty-texty/cs.json:18 | Zavřít přes celou šířku | B | List jde stáhnout i zavřít klepnutím vedle. Ne každý to ví. | Beze změny, nebo malý křížek. |
| Karty | `m-karty-pocet`, karty-vsechny.js:54, karty-texty/cs.json:45 | 4 z 303 | A | Stejné číslo je na řádku, kterým sem hráč přišel. Zůstává v jednom z obou míst. | Zmizí odsud. |
| Hádání | `co.popis`, cotobude.js:113, cs.json:422 | Co to bude? a pod tím Obrys se kreslí sám. Poznáš, která země to je? | A | První věta popisuje, co je vidět, druhá opakuje nadpis. | Zůstane nadpis. Místo na odpověď pod ním zůstane prázdné. |
| Hádání | čas, cotobude.js:119, cs.json:425, 426 | Tvůj čas: 1,0 sekundy. Nejlepší čas: 0,8 sekundy. | B | Nejlepší čas je v zadání z 25. 12. Čas se ale ukáže i po dvou špatných odpovědích, kdy nic neříká. | Jen nový nejlepší čas. |
| Závěr dne | karta `m-denik`, denik.js:78, cs.json:407, 408, 409 | Tvůj svět 4 země, Nakreslené hranice asi 5 200 km, Umíš bez bodů | B | Schválený deník z 25. 12., čeká vlastní návrh závěru dne. | Podle návrhu až od třetí země. |
| Závěr dne | `m-pribylo`, denik.js:79, cs.json:412, 414 | Dnes: Polsko, Česko a Slovensko poprvé za tři hvězdičky. | B | Odměna za dnešek, hráč ji ale viděl po každé kresbě. | Zůstat může místo karty s počty, ne vedle ní. |
| Závěr dne | `m-konec-ceka`, zaver.js:20, cs.json:457 | Dnes ještě čeká na zopakování: Česko, Polsko, Slovensko. | B | Vysvětluje tlačítko Zopakovat, jména jsou i v atlasu. | Jen tlačítko „Zopakovat“. |
| Závěr dne | `m-mesta-nabidka`, zaver.js:21, cs.json:406 | Zkus v zemi, kterou znáš, najít pět největších měst. | B | Učí novou část hry, ukáže se jednou. Tlačítko pod ní zní jen Města: Česko. | Zůstane jen tlačítko „Najít města: Česko“. |
| Závěr dne | tlačítka, zaver.js:22–27, cs.json:297, 421, 115 | Města: Česko, Co to bude?, Do atlasu | B | Tři tlačítka, hlavní Do atlasu je na 360×640 celé pod okrajem. | Podle návrhu dvě: Vybrat další zemi a Do atlasu. |
| Moje země | `okoli.popis`, okoli.js:270, cs.json:441 | Od téhle země se mapa rozrůstá k sousedům. | B | Říká, co výběr způsobí, to má zůstat. Nadpis Moje země sám nestačí. | Beze změny, nebo „Odsud se mapa rozrůstá.“ |
| Nastavení | `m-statistiky-souhrn`, platforma.js:50, cs.json:206 | Otevření hry: 3. Kresby: 11. Dny s kreslením: 2. | A | Vnitřní počítadla, podle kterých hráč nic nerozhodne. | Zmizí. Do zprávy vývojářům se dál přiloží. |
| Nastavení | otisk sestavení ve verzi, platforma.js:60 | Mapemo 1.0 · e6e1bc8 | A | Kód sestavení hráči nic neříká a do zprávy vývojářům se verze doplní sama. | „Mapemo 1.0“. V testovací verzi může zůstat v Developeru. |
| Nastavení | list O datech, nastaveni.js:56, cs.json:134 | Kresby a postup zůstávají jen v tomhle zařízení. | A | Totéž je v Zásadách soukromí o dva řádky níž, a pod nadpisem O datech map to mate. | Věta zmizí, zůstane původ map. |
| Nastavení | řádek O datech, nastaveni.js:61, cs.json:132, 133 | O datech a Titulky a licence | B | Natural Earth je na obou místech. Věta o měření a navigaci je jen tady. | Větu přidat do Titulků a licencí, řádek zrušit. |
| Nastavení | `m-statistiky-smazat`, platforma.js:54, cs.json:208 | Smazat statistiky | B | Odkazují na něj zásady. Stejné údaje maže i Smazat postup. | Nabídnout až po vypnutí počítání, zásady upravit zároveň. |
| Napsat vývojářům | prázdné Uložené zprávy, vzkazy.js:51–54, cs.json:220, 221, 223 | Uložené zprávy, Zatím tu žádná není., Zkopírovat | A | Prázdný oddíl a tlačítko, které nemá co kopírovat. | Oddíl se ukáže s první uloženou zprávou. |
| Napsat vývojářům | adresa a Kopírovat adresu, vzkazy.js:46–50, cs.json:218 | mapemoapp@gmail.com, Kopírovat adresu | B | Záchrana, když telefon nemá poštu. Jinak druhá cesta k témuž. | Ukázat, až když se pošta neotevře. |
| Zásady soukromí | první karta, zasady/cs.json, zasady.js:22 | Hra Mapemo pro iPhone, iPad a Android. | A | Hráč ví, v jaké hře je. Na webu věta smysl má. | Ve hře se vynechá, na webu zůstane. |
| Titulky a licence | Smaragd, licence.js:28–29, cs.json:230, 234 | Vzhled a ikony: Smaragd, Náš rodinný design systém. | A | Vnitřní název, žádná licence se k němu neváže. | Oddíl zmizí, autoři písem, map a knihoven zůstanou. |
| Sdílení | nadpis listu, sdileni.js:91, cs.json:385 | Obrázek nad náhledem obrázku | A | Popisuje, co je vidět. | Nadpis zůstane jen pro čtečku. |
| Sdílení | počet na obrázku atlasu, sdileni.js:59, cs.json:254 | Evropa · 4 ze 41 zemí | B | Příjemce podle něj pozná pokrok, mapa ho ale ukazuje taky. | Jen „Tvůj atlas“ a mapa. |

## Uříznuté řádky

Změřeno v prohlížeči, hodnoty jsou přibližné. K tlačítkům se dá dojet rolováním.

| Kde | Displej a písmo | Co je uříznuté | Návrh |
|---|---|---|---|
| Výsledek se slabým kusem, legendou a větou z karty | 360×640, 100 % | Obě hlavní tlačítka, vidět je jen horní třetina | Sdílení jen u tří hvězdiček, věta z karty jen když se vejde. |
| Výsledek s větou z karty | 360×640, 130 % | Obě hlavní tlačítka, asi 40 px pod okrajem | Totéž, a rada bez kilometrů. |
| Souhrn kola měst se čtyřmi odemčenými kartami | 360×640, 100 % | Všechna tři tlačítka, celá pod okrajem | Karty do jednoho řádku, výčet a legenda pryč. |
| Závěr dne se třemi tlačítky | 360×640, 100 % | Do atlasu celé pod okrajem, horní dvě o 12 px | Podle návrhu závěru dne. |
| Závěr dne s opakováním | 360×640, 130 % | Do atlasu a Zopakovat, 31 px pod okrajem | Podle návrhu závěru dne. |

## Co zůstává a proč

- Legenda čar na výsledku: ukáže se jen u prvních dvou výsledků, přesně podle pravidla.
- Jak tvar poznáš, příběh, fotka: karty Vojta schválil 24. 12. a jsou o klepnutí dál. „Zmenšeno, oříznuto“ u fotky chce licence.
- Potvrzení a následky smazání, „Nikam se samy neposílají“, „Odešleš ji ty“, chyby a co s nimi, autoři a licence, popisky pro čtečku.
- Text zásad soukromí kromě první věty.
- „Kresli jen oranžový kus z malé mapky“ se ukáže jednou.

## Mimo zadání, ale stojí za opravu

- Moje země v Nastavení: klepnutí na jinou zemi ji hned změní a hra se znovu načte, bez dotazu. Stalo se mi to omylem (Česko na Černou Horu). Dá se vybrat zpátky, okoli.js:259–261.

## Co jsem neověřila naživo

- Jen z kódu a textů: „Předtím 62 %, teď 74 %“, „soused: …“ ve výběru země, „Nejlepší čas“ v hádání, řádek Umíš bez bodů, první řeka, rady při příliš mnoha nových tvarech, jednorázové oznámení o kartách, čárkované hranice, skládání států z ostrovů, odemčené další světadíly, přenos postupu (vypnutý) a Připomenout zítra (vypnuté).
- Kresby a špendlíky jsem zadávala skriptem, ne prstem. Animace v záložce na pozadí místy nedoběhly, polohu tlačítek jsem proto brala z měření, ne ze snímku.
- Písmo 130 % jen na výsledku, kole měst, kreslení kusu, závěru dne a v atlasu. Na 390×844 jen výsledek, závěr dne, atlas a opakování.
- Prošla jsem češtinu, delší jazyky můžou řádky lámat jinak.
