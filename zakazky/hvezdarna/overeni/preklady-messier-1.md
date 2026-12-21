# Kontrola překladů: Messierův katalog (commit 5c18f08)

Zdroj: hra/texty/*.json (20 jazyků × 11 klíčů), data/vystup/messier.json (22 pojmenovaných objektů ze 110, jména v poli jm).
Ověřeno strojově: všechny zástupné symboly {n} {z} {objekt} {souhvezdi} {typ} sedí ve všech 20 jazycích, počet klíčů je ve všech 507. Typy v datech (galaxie 40, kulova 29, otevrena 29, mlhovina 12) mají všechny odpovídající klíč ms_typ_*.
Závažnost: V = vysoká (chyba, kterou hráč uvidí jako chybu), S = střední, N = nízká (styl, konzistence).
Poznámka k délce: nejdelší věty jsou ms_veta v nl (161), de (156), id (149), fr (144) a novy_cil_m v de (114), fr (113). Jde o odstavec a víceřádkový text, na 375 px se zalomí, nálezy to nejsou. Nejdelší ms_radek je pl (36) a tr (35) a bude se lámat, pokud je seznam úzký. Doporučuji vizuálně ověřit.
Poznámka k pádům: {souhvezdi} je jméno v 1. pádu (stejně jako ve stávajícím mlhovina_radek). V cs, pl by pád chyběl, viz nález "cs, pl".

## Překlady textů

| Závažnost | Jazyk | Klíč | Problém | Návrh |
|---|---|---|---|---|
| V | th | ms_radek, novy_cil_m | Jména souhvězdí už začínají „กลุ่มดาว“ (např. กลุ่มดาวนายพราน), takže vznikne „ในกลุ่มดาวกลุ่มดาวนายพราน“. Stávající mlhovina_radek proto dává jen {souhvezdi}. | ms_radek: „{typ} · {souhvezdi}“; novy_cil_m: „… ถัดไป: {objekt} ใน{souhvezdi}“ |
| V | ja | ms_pristi | „{objekt}を遊ぶ“ je gramaticky špatně (遊ぶ je nepřechodné); navíc tykací „よ“, zatímco ms_veta je v です/ます. | 次は{objekt}をプレイします。 (nebo 次は{objekt}で遊びます。) |
| S | ar | ms_veta | „بخطّ واحد بلا خطوط“ = „jednou čárou bez čar“, rozpor a nesrozumitelné. | „…والعناقيد بضربة واحدة دون رسم خطوط“ |
| S | hi | ms_pristi, ms_veta | „खेलोगे“ je mužský rod, hra oslovuje i dívky (Anička). Stávající texty používají neutrální rozkazy. | ms_pristi: „अगली बार {objekt} खेला जाएगा।“; ms_veta konec: „…टैप करो, वह अगली बार खेलने के लिए चुन लिया जाएगा।“ |
| S | hi | ms_veta | Nový text končí „।“, stávající hindské texty používají „.“ | sjednotit na „.“ |
| S | en | ms_veta | „smoothing the sky“ se rozchází s ustáleným „Brush the dust“ (mlhovina_napoveda); „smoothing“ zní jako uhlazování. | Find nebulae and galaxies by brushing the sky, and clusters with a stroke that draws no lines. Tap an object to play it next. |
| S | es, pt-BR, fr | ms_veta | „alisando / alisando / lissant“ znamená uhlazovat, jinde je „Acaricia / Passe o dedo / Caresse“. | es: acariciando el cielo; pt-BR: passando o dedo no céu; fr: en caressant le ciel |
| S | fr | ms_radek, novy_cil_m | Jména souhvezdí bez členu: „dans Taureau“, „dans Orion“ (fr jména jsou „Taureau“, „Orion“). | „constellation : {souhvezdi}“ (ms_radek), „Prochain : {objekt}, constellation {souhvezdi}.“ |
| S | ru | ms_veta | „находятся поглаживанием“ je nepřirozené pasivum. Jinde se používá „Коснись“, tady „Нажми“. | Туманности и галактики ищи, поглаживая небо, скопления — штрихом без линий. Коснись объекта, и сыграешь его в следующий раз. |
| S | zh-Hant | messier, novy_cil_m, novy_cil_m_hotovo, ms_veta | „梅西耶星表“ je pevninská forma; v Tchaj-wanu běžně „梅西爾星表“ / „梅西爾天體表“. Zbytek zh-Hant je tchajwanský. | 梅西爾星表 |
| N | cs, pl | ms_radek, novy_cil_m | Systémové: „v souhvězdí Labuť“, „w gwiazdozbiorze Łabędź“ vyžaduje 2. pád (Labutě / Łabędzia). Stejný problém je ve stávajících klíčích (mlhovina_radek, roj_napoveda), takže jde o chybu dat, ne nových textů. | Přidat do dat souhvězdí pole s 2. pádem, nebo formulovat „souhvězdí: {souhvezdi}“ |
| N | nl | ms_radek, novy_cil_m | „in Stier“ bez slova sterrenbeeld. | „in het sterrenbeeld {souhvezdi}“ |
| N | ko | ms_pristi | „{objekt}을(를)“, hybrid zbytečný (objekt končí na jméno nebo číslici). | 다음에 플레이할 천체: {objekt} |
| N | zh-Hans, zh-Hant | ms_pristi | „你将玩“ je strojově strnulé. | 下次玩{objekt}。 |
| N | th | ms_veta | „ลากเส้นเดียวโดยไม่มีเส้นเชื่อม“ (jedna čára bez čar) má stejný rozpor jako ar, ale méně rušivě. | หากระจุกดาวด้วยการลากครั้งเดียวโดยไม่ต้องมีเส้นต่อ |
| N | ru | ms_typ_* | Ověřeno: туманность, галактика, шаровое / рассеянное скопление jsou správně. | bez změny |
| N | vše ostatní | ms_typ_*, messier | Termíny ověřeny jako správné: de Kugelsternhaufen / offener Sternhaufen, es/pt cúmulo / aglomerado, fr amas, it ammasso, nl bolhoop / open sterrenhoop, pl gromada kulista / otwarta, tr küresel / açık küme, id gugus bola / terbuka, vi cụm sao cầu / mở, ko 구상 / 산개 성단, ja 球状 / 散開星団, zh 球状 / 疏散星团, hi गोलाकार / खुला तारागुच्छ, ar عنقود كروي / مفتوح, th กระจุกดาวทรงกลม / เปิด. | bez změny |

## Vlastní jména objektů (data/vystup/messier.json)

Pokrytí: cs, en, ru, id, vi 22/22, es, pt-br, ko, nl 21, tr, pl 20, it, ar 19, th 17, fr, ja 16, de 15, hi 12, zh-hans 3, zh-hant 2. Chybějící jméno se zobrazí jen jako „M 31“ (bez záložní angličtiny).

| Závažnost | Jazyk | Objekt | Problém | Návrh |
|---|---|---|---|---|
| S | es | M42 | „Orión nebulosa“ je špatný slovosled. | Nebulosa de Orión |
| S | ar | M31 | „المرأة المسلسلة“ je název souhvězdí, ne galaxie. | مجرة المرأة المسلسلة |
| S | hi | M31, M33, M42, M101 | Míchá anglický přepis (गैलेक्सी, नेबुला) a indické termíny (नीहारिका); typ v ms_typ_galaxie je आकाशगंगा. „ट्राऐन्गुलम“ je těžko čitelné. | M31 देवयानी मंदाकिनी, M33 त्रिभुज मंदाकिनी, M42 ओरियन नीहारिका, M101 पिनव्हील मंदाकिनी (ověřit rodilým mluvčím) |
| S | zh-hans, zh-hant | všechny | Jen 3 resp. 2 jména z 22, ostatní zůstanou „M 1“. Přitom jsou běžná: M1 蟹状星云/蟹狀星雲, M42 猎户座大星云/獵戶座大星雲, M45 昴星团/昴宿星團, M27 哑铃星云/啞鈴星雲, M57 环状星云/環狀星雲, M31 chybí v zh-hant. | doplnit z čínské Wikipedie |
| S | nl | M31, M33 (ale M63, M64, M101 jsou „-stelsel“) | „Andromedanevel“, „Driehoeknevel“ nazývají galaxie „nevel“ (mlhovina), ve hře, která učí rozdíl mezi mlhovinou a galaxií. Nesoulad s „Zonnebloemstelsel“. Také „Driehoeknevel“ má správně „Driehoeksnevel“. | Andromedastelsel, Driehoeksstelsel, ostatní ponechat |
| S | tr | M8 | „Deniz Kulağı Bulutsusu“ nepoznávám jako běžné jméno Lagunové mlhoviny, ověřit. | Lagün Bulutsusu (ověřit) |
| S | vi | M27, M8 | „Tinh vân Dumbbell“ a „Lagoon“ nepřeloženo, ale M76 je „Quả Tạ Nhỏ“. | M27 Tinh vân Quả Tạ; M8 Tinh vân Đầm Phá (ověřit) |
| N | ru | M6, M11, M63, M33, M8, M16 | M6 „Бабочка“ bez rodového slova; velká/malá písmena nejednotně (туманность Лагуна, Туманность Гантель, галактика Подсолнух, Галактика Водоворот). | Скопление Бабочка; sjednotit velké písmeno u rodového slova |
| N | tr | M6, M11, M51, M57 | M6 „Kelebek“ a M11 „Yaban Ördeği“ bez „Kümesi“; M51 „Girdap gökadası“ a M57 „Halka bulutsusu“ malým písmenem. | Kelebek Kümesi, Yaban Ördeği Kümesi, Girdap Gökadası, Halka Bulutsusu |
| N | es, fr, it | M27, M31, M64, M104 | Nejednotná velikost písmen (nebulosa Dumbbell, galaxia de Andrómeda, Galaxia del Ojo negro; fr Galaxie du Sombrero vs galaxie du Tourbillon). | sjednotit na malé písmeno po rodovém slově (es, fr, it) nebo na velké (pt-BR) |
| N | ko | M76 | „작은아령성운“ bez mezery, ostatní „아령 성운“. | 작은 아령 성운 |
| N | it | M6 | „Ammasso Farfalla“, běžněji „Ammasso della Farfalla“. | Ammasso della Farfalla |
| N | cs | M11 | „Divoká kachna“ bez rodového slova. | Hvězdokupa Divoká kachna |
| N | vi | M97 | „Tinh vân Con cú“, malé c. | Tinh vân Con Cú |
| N | data | M24 | Hvězdný oblak ve Střelci má typ „otevřená hvězdokupa“, hráč tak uvidí nepřesný typ. | zvážit vlastní typ „hvězdný oblak“ nebo ponechat |

## Souhrn

Vysoká 2, střední 15, nízká 13 (celkem 30 nálezů; dva řádky „bez změny“ jsou jen potvrzení terminologie).

## Kolo 2 (commit 1ab3e05)

### 1. Převod zh-Hans a zh-Hant (oddíl messier v data/preklady, výstup jm v messier.json)

Strojově: všech 22 jmen mají obě písma, shodnou délku, a každý znak se převádí jednoznačně (状狀 云雲 团團 鸭鴨 鹰鷹 欧歐 叶葉 马馬 恒恆 哑啞 铃鈴 猎獵 户戶 涡渦 环環 猫貓 头頭 风風 车車 阔闊 边邊). Žádný zbylý zjednodušený znak v zh-Hant, žádný tradiční v zh-Hans. 恒/恆 je u Tchaj-wanu správně (恆星雲). Titulek „梅西爾星表“ v zh-Hant je opraven správně.

| Závažnost | Jazyk | Objekt | Problém | Návrh |
|---|---|---|---|---|
| N | zh-Hans, zh-Hant | M17 | „欧米加/歐米加星雲“ je nestandardní přepis; zhwiki používá „欧米茄星云“ / „ω星云“ a běžné jméno je „天鹅星云“ / Tchaj-wan „天鵝星雲“ nebo „馬蹄星雲“. | 天鹅星云 / 天鵝星雲 (nebo 欧米茄星云 / 歐米茄星雲) |
| N | zh-Hans, zh-Hant | M104 | „阔边帽/闊邊帽星系“ je doslovný překlad, běžné je „草帽星系“ (ověřit). | 草帽星系 |
| N | zh-Hant | M20 | „三葉星雲“ je v pořádku, na Tchaj-wanu se používá i „三裂星雲“. | bez změny |

### 2. Nový klíč ms_typ_oblak (20 jazyků)

Klíč existuje ve všech 20 jazycích, bez zástupných symbolů, délka do 15 znaků. Význam „hvězdný oblak“ sedí ve všech. Žádná vada.

| Závažnost | Jazyk | Klíč | Problém | Návrh |
|---|---|---|---|---|
| N | ko | ms_typ_oblak | „별구름“ je doslovné a zní neodborně; astronomický termín je „항성운“. | 항성운 |
| N | ar | ms_typ_oblak | „سحابة نجمية“ je správně, ale vedle „سديم“ (mlhovina) se v běžné řeči zaměňuje; přijatelné. | bez změny |
| N | hi | ms_typ_oblak | „तारा मेघ“ je srozumitelné; odborněji „तारकीय मेघ“. | volitelně तारकीय मेघ |
| N | pl | ms_typ_oblak | „obłok gwiazd“ je správně, v polské astronomii i „gwiazdowy obłok“ / „obłok gwiazdowy“. | bez změny |

Ostatní (cs hvězdný oblak, de Sternwolke, en star cloud, es nube estelar, fr nuage d'étoiles, id awan bintang, it nube stellare, ja 恒星雲, nl sterrenwolk, pt-BR nuvem estelar, ru звёздное облако, th เมฆดาว, tr yıldız bulutu, vi đám mây sao, zh 恒星云 / 恆星雲) jsou v pořádku.

### 3. Kontrola oprav z první tabulky

Opraveno správně (ověřeno v hra/texty a v data/vystup/messier.json): th ms_radek a novy_cil_m (bez zdvojeného „กลุ่มดาว“), ja ms_pristi, ar ms_veta (rozpor odstraněn), hi ms_pristi a ms_veta (neutrální tvar, tečka „.“), en brushing, es acariciando, pt-BR passando o dedo, fr caressant a „constellation :“, ru ms_veta, nl „in het sterrenbeeld“, ko ms_pristi, zh ms_pristi, th ms_veta, zh-Hant 梅西爾. Jména: es M42 Nebulosa de Orión, ar M31 مجرة المرأة المسلسلة, nl M31 Andromedastelsel a M33 Driehoeksstelsel, vi M27 Tinh vân Quả Tạ a M97 Tinh vân Con Cú, ko M76 작은 아령 성운, it M6 Ammasso della Farfalla, tr M6 / M11 / M51 / M57 s rodovým slovem a velkým písmenem, ru M6 Скопление Бабочка, M24 má vlastní typ „oblak“, zh jména doplněna na 22 z 22 (zh-Hans i zh-Hant).

Nové drobnosti po opravách:

| Závažnost | Jazyk | Klíč / objekt | Problém | Návrh |
|---|---|---|---|---|
| S | fr | ms_radek | „{typ} · constellation : Taureau“ je v pořádku, ale mezi „:“ a hodnotou je v řádku HUD zbytečně dlouhé; ověřit zalomení na 375 px. | vizuální kontrola |
| N | nl | ms_radek | Po opravě delší („in het sterrenbeeld {souhvezdi}“), do ~45 znaků. | vizuální kontrola na 375 px |
| N | ru | M8, M11, M16, M17, M33, M63 | Nesjednocená velká písmena u rodového slova (туманность Лагуна vs Туманность Гантель, галактика Подсолнух vs Галактика Водоворот). Nepřevzato. | sjednotit velké písmeno |
| N | es, fr, it | M27, M31, M64, M104 | Nesjednocená velká písmena (nebulosa Dumbbell, galaxia de Andrómeda). Záměrně nepřevzato. | sjednotit |
| N | de | M33 | „Dreiecksnebel“ nazývá galaxii „Nebel“ (jako nl před opravou). | Dreiecksgalaxie / Triangulum-Galaxie |
| N | vi, tr | M8 | Lagoon / „Deniz Kulağı“ zůstalo bez ověření (záměrně nepřevzato). | ověřit rodilým mluvčím |
| N | hi, cs | M31, M33, M42; M11 | hi míchá angličtinu a nīhārikā, cs M11 „Divoká kachna“ bez rodového slova. Nepřevzato (v poznámce je důvod). | rodilý mluvčí; cs: Hvězdokupa Divoká kachna |
| N | cs, pl | ms_radek | Pád souhvězdí (1. místo 2. pádu) zůstává jako systémová chyba dat. | viz kolo 1 |

Souhrn kola 2: 0 vysokých, 1 střední (ověření délky), 12 nízkých (z toho 3 řádky „bez změny“).
