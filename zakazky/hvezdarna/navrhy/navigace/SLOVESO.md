# Sloveso hlavní akce: Zmapovat / Chart (Výzkum, 19. 12.)

**Vojta zvolil: Zmapovat / Chart.** Hra má mořeplavecký rámec: hráč zakresluje svou oblohu do vlastní mapy, jako to dělali navigátoři. Zamítnuté: Spojit, Obtáhnout, Nakreslit (viz konec).

## 1. Obchody: kolize a podtitul (App Store Search API + Google Play, US, 19. 12.)

- **Chart jako sloveso v názvu ani podtitulu hry se souhvězdími nikdo nemá.** Hledala jsem „chart the stars“, „chart your sky“, „chart constellations“, „star chart game“ a „sky chart“.
- **Kolize je jen v podstatném jménu.** *Star Chart* je velká hvězdná mapa (Education, „20 million people“) a objeví se u každého dotazu se slovem chart. Mirasky v názvu „Star Chart“ mít nesmí.
- **Pozor na horoskopy:** „chart“ v obchodech hodně znamená *birth chart*. U přesné fráze „chart your sky“ vrátí Play jen horoskopové appky (Sounding Sky: Birth Chart 3D, Natalie Chart…). Přesná fráze ale nikde v názvu ani popisu není, iTunes ji nenašel v 0 z 50 výsledků. Hra se od horoskopů odliší tím, že slovo „Constellation Idle“ je přímo v názvu.
- **Podtitul (limit App Store 30 znaků):** doporučuju **„Chart Your Sky Before Sleep“** (27). Nekoliduje a říká „tvoje skutečná obloha“. Záloha: „Chart the Stars Before Sleep“ (28). Pro cs: „Zmapuj svou oblohu před spaním“.

## 2. Texty ve 20 jazycích

Volila jsem kartografická slova („zakreslit do mapy“), ne technické „mapovat“ tam, kde zní úředně. Tlačítko má tvar `{sloveso}: {souhvezdi}`. Při písmu 200 % se na 390 px vejde ~17 latinkových znaků nebo ~9 znaků CJK, delší tlačítka se zalomí na 2 řádky.

| | Tlačítko | Nápověda (1 řádek) | Výsledek | Znovu | Jistota · záloha |
|---|---|---|---|---|---|
| cs | Zmapovat | Zakresli souhvězdí do své mapy, od hvězdy ke hvězdě. | Zmapováno. | Zmapovat znovu | vysoká · Zakreslit |
| en | Chart | Chart the constellation, star by star. | Charted. | Chart again | vysoká · Map |
| de | Einzeichnen | Zeichne das Sternbild in deine Himmelskarte ein, Stern für Stern. | Eingezeichnet. | Neu einzeichnen | stř.-vys. · Kartieren (technické) |
| es | Cartografiar | Cartografía la constelación, de estrella en estrella. | Cartografiada. | Cartografiar de nuevo | stř.-vys. (12 zn.) · Mapear |
| fr | Cartographier | Cartographie la constellation, d'étoile en étoile. | Cartographiée. | Cartographier encore | stř.-vys. (13 zn.) · Tracer |
| it | Cartografa | Disegna la costellazione sulla tua mappa, stella dopo stella. | Cartografata. | Cartografa di nuovo | **střední** (i podst. jm. „kartografka“) · Mappa |
| pl | Zmapuj | Nanieś gwiazdozbiór na swoją mapę, od gwiazdy do gwiazdy. | Zmapowane. | Zmapuj ponownie | vysoká · Nanieś na mapę |
| pt-BR | Mapear | Mapeie a constelação, de estrela em estrela. | Mapeada. | Mapear de novo | vysoká · Cartografar |
| nl | In kaart brengen | Breng het sterrenbeeld in kaart, van ster naar ster. | In kaart gebracht. | Opnieuw in kaart brengen | stř.-vys. (dlouhé) · Intekenen |
| tr | Haritala | Takımyıldızı yıldız yıldız haritana işle. | Haritalandı. | Yeniden haritala | vysoká · Haritaya işle |
| ru | Нанести на карту | Нанеси созвездие на свою карту, от звезды к звезде. | Нанесено на карту. | Нанести заново | stř.-vys. (dlouhé) · Отметить на карте |
| ar | ارسم الخريطة | ارسم الكوكبة على خريطتك، من نجمة إلى نجمة. | رُسمت على الخريطة. | ارسم من جديد | **střední**, RTL · ارسم |
| hi | नक्शे पर उतारो | तारामंडल को तारे से तारे तक अपने नक्शे पर उतारो। | नक्शे पर उतर गया। | फिर से उतारो | **střední** · नक्शा बनाओ |
| id | Petakan | Petakan rasi bintang ini, dari bintang ke bintang. | Terpetakan. | Petakan lagi | vysoká · Gambar di peta |
| ja | 星図に記す | 星から星へ指でたどって、星図に記そう。 | 星図に記しました。 | もう一度記す | střední · 描く |
| ko | 지도에 새기기 | 별에서 별로 이어 나만의 별 지도에 새겨요. | 지도에 새겼어요. | 다시 새기기 | **střední** · 그리기 |
| zh-Hans | 绘入星图 | 从一颗星到下一颗，把星座绘入你的星图。 | 已绘入星图。 | 重新绘制 | stř.-vys. · 点亮 |
| zh-Hant | 繪入星圖 | 從一顆星到下一顆，把星座繪入你的星圖。 | 已繪入星圖。 | 重新繪製 | stř.-vys. · 點亮 |
| th | วาดลงแผนที่ | ลากนิ้วจากดาวไปดาว วาดกลุ่มดาวลงแผนที่ของคุณ | บันทึกลงแผนที่แล้ว | วาดอีกครั้ง | **střední**, bez mezer · วาด |
| vi | Vẽ lên bản đồ | Vẽ chòm sao lên bản đồ của bạn, từ sao này sang sao kia. | Đã vẽ lên bản đồ. | Vẽ lại | střední · Lập bản đồ |

U výsledku stačí rod podle podstatného jména „souhvězdí“ (es/fr/it/pt). Kontrolu rodilým mluvčím potřebují hlavně it, ar, hi, ko, th a vi. Nl a ru mají nejdelší tlačítka a „In kaart brengen: Kassiopeia“ se zalomí.

## 3. Slovník kolem slovesa a střet se slovem „mapa“

| Slovo | Kde ve hře | Příklad |
|---|---|---|
| **zmapovat** | hlavní akce, výsledek, karta | „Zmapovat: Beran“, „Zmapováno.“ |
| **tvá mapa oblohy** | podtitul Atlasu (atlas je kniha map, sedí to) | Atlas · „Tvá mapa oblohy: 23 z 88 zmapováno“ |
| **zápis** | řádek v Atlasu nebo stav souhvězdí v kartě | „Zapsáno do mapy 19. 12.“ (volitelné) |
| **kurz** | výběr, co dál, místo „Co spojíš teď?“ | „Kam teď?“ / „Dnešní kurz: Beran“ |
| **nezmapované** | stav místo „nespojené“ | „Zatím nezmapované · 3 kousky“ |
| tah, hvězdičky, světlo | beze změny | |

**Střet:** hra dnes říká „mapa“ i živému pohledu na oblohu (zpet_mapa „Zpět na mapu“, kviz_c „Klepni na mapu“, atlas_veta „…ukážeš skupinu na mapě“). Kdyby hráč „mapoval“ na „mapě“ a výsledek byl v „mapě“, slovo by znamenalo dvě věci. **Ještě horší střet je v de, nl a fr:** Karte/Kaart/Carte už teď znamená jak mapu, tak *kartu souhvězdí* (de „Sternbildkarte“, nl „Sterrenbeeldkaart“, fr stav_karta „Carte“).

**Řešení:**
1. Živý pohled se bude jmenovat **obloha**: „Zpět na oblohu“, „Klepni na oblohu“, „…ukážeš skupinu na obloze“. Hra už říká „Tvá obloha“, takže to zapadne.
2. Slovo **mapa** zůstane jen pro hráčův výsledek (Atlas = tvá mapa oblohy).
3. **Karta souhvězdí** v de dostane název „Steckbrief“ (Sternbild-Steckbrief), v nl „Fiche“ a ve fr stav_karta „Fiche“ (jako karta_souhvezdi). V ru „карточка“ a v pl „karta“ (vs. „mapa“) jsou v pořádku.

## 4. Klíče, které se změní (cs + 19 jazyků)

- **Sloveso (17):** spojit, spojit_x, spojit_s, spojit_dalsi („Zmapovat další souhvězdí“), c_spojeno, hodnoceni_1, kousek_spojeny („Kousek je zmapovaný“), k_kousek_hotovo („Celé zmapované“), k_zatim_nic, vyber_titulek („Kam teď?“), upoz_obloha, jak_1, jak_svetlo, k_zamceno, znovu_napoveda, vse_spojeno, vse_spojeno_kup.
- **Znovu (2):** stav_znovu („Zmapovat znovu“), znovu_odemknout („Zmapovat znovu a odemknout“).
- **Nápověda (1):** napoveda_tah, např. „Veď prst od hvězdy ke hvězdě a zakresli ji do mapy.“ (volitelné)
- **Střet s mapou (3):** zpet_mapa, kviz_c, atlas_veta, plus nový podtitul Atlasu (nový klíč).
- **Karta, jen de/nl/fr (3):** karta_souhvezdi, stav_karta, stitek_karta_odemcena.
- **Mimo texty:** podtitul v obchodě (ROZHODNUTI.md, ř. 64 a 69) a REDESIGN-LISTY.md („Co spojíš teď?“, „Spojit: X“). Názvy klíčů (`spojit_*`) se měnit nemusí.

## Dřívější kandidáti (zamítnuto)

Spojit/Connect je generické, patří tečkovým hlavolamům. Obtáhnout/Trace a Nakreslit/Draw Vojta zamítl. Rozsvítit/Light up splývá s měnou světlo. Probudit/Awaken se nehodí ke hře před spaním. Vyšít/Stitch je v půlce jazyků nejasné. Další kolo: Utkat/Weave, Zažehnout/Kindle, Vyvolat/Reveal. Vítěz Zmapovat/Chart.
