# Zadání: Catlight: Blues Run Home

Velikost: L (nový produkt na základě staré hry, zhuštěno na jednu noc) · Stav: návrh 16. 12., B0 rozhodne vedoucí s kritikem, Vojta ráno · Repo: `~/kod/catlight` (nové; studio se nemění) · Náhled: `~/minie/projekty/tovarna/nahledy/catlight/` → Domov › Víc › Náhledy
Podklady: `~/kod/studio/produkty/blues/` (BRIEF, BRAND, DESIGN, NAPADY, NAZEV-ROZBOR, ROZHODNUTI, STAV, TEST, `kod/index.html`, `test/*.jpg`)

## Problém
Vojta 16. 12. večer: „přes noc postav znovu hru o kočkách, ráno verze k odzkoušení“. Stará hra Blues Run Home má hotové postavy a mechaniky, ale na telefonu Vojtou neprošla (11. 12.: „kočky moc velké, v kleci se nevlezou, nedá se to hrát“), nápovědy vedly špatně a jádro „světlo = nebezpečí“ platilo v každé místnosti jinak. Nový název **Catlight** dělá ze světla hlavní pravidlo: kde svítí, tam tě vidí.

## Pro koho a kdy
| Kdo | Situace | Zařízení | Jak dlouho |
|---|---|---|---|
| Vojta | ráno zkouší verzi z noci, pak občas pro radost a pro test studia | iPhone (hlavně), počítač | 5–15 min |
| Anička | zkusí, když jí to Vojta ukáže; zná skutečné Naoko a Hamleta | telefon | 2–10 min |
| hosté, kamarádi (později) | někdo jim podá telefon | cizí telefon | 2–5 min, bez návodu |

Nikdo z nich nebude číst návod. Hraje se jednou rukou nebo dvěma palci na výšku, někdy na šířku a na počítači klávesnicí.

## Hlavní úkoly hráče (podle četnosti)
1. **Dostat obě kočky ven z úrovně, aniž je zasvítí světlo** (každý pokus).
2. **Poznat na první pohled, kde je bezpečno** (tma) a kde nebezpečí (lampa, baterka) (neustále během hry).
3. **Přepnout kočku a použít, co umí jen ona** (Naoko proleze mříží, Hamlet žuchne na páku nebo vypínač) (několikrát za úroveň).
4. **Po chycení hned zkusit znovu** (1–5× za úroveň).
5. **Zahrát úroveň znovu kvůli hvězdičkám, nebo pokračovat, kde skončil** (při každém otevření).

## Cíl (měřitelný)
Měří tester na 390 × 844 dotykem (pointer `touch`) v režimu `?test=1`, Vojta ráno na telefonu (Z3).

- **Pochopení bez návodu:** nový hráč udělá v úrovni 1 první správný krok (přepne kočku nebo jde do tmy místo do světla) do **30 s** od klepnutí na Hrát, bez otevření „Jak hrát“. Cíl jasný do 10 s (H3).
- **Délka úrovně:** první dohrání **1–3 min**, opakované se znalostí < 60 s. Celá ranní verze (3 úrovně) 5–10 min.
- **Rodinná obtížnost:** každé časové okno ≥ **3 s** v úrovni 1, ≥ 1,5 s jinde (H2). Kdekoli, kde hra vybízí čekat, na hráče nedosáhne světlo.
- **Nápověda = chování** ve všech úrovních (H1, PB3). Žádná klávesa v textu na dotykovém zařízení.
- **Ovládání palcem:** vše herní v dolních 40 % výšky na výšku, na šířku po stranách. **Žádný dotykový cíl pod 44 × 44 px**, Akce a Přepnout ≥ 64 px, mezery ≥ 8 px (P2).
- **60 fps na telefonu:** výpočet + vykreslení snímku p95 < 8 ms v Chrome s CPU throttlingem 4× (měřitelné i ve skrytém panelu přes `?test=1`); na iPhonu plynulé podle Vojty.
- **Načtení < 1 s** na domácí Wi‑Fi přes Domov, celá hra včetně písma < 400 kB.
- **Bez externích zdrojů:** 0 požadavků mimo vlastní origin (písma Smaragdu přibalená), po prvním načtení hraje offline.
- **PWA:** manifest a ikona větve Studio, jde přidat na plochu, spouští se na celou obrazovku; service worker jen ve vlastní podsložce s verzí cache (PB10, PB11).
- **Rozložení:** bez rolování a bez přetečení na 320 × 568, 390 × 844, na šířku 844 × 390, tablet 820 × 1180, počítač 1280 × 800; HUD a texty ne přes pant (R12).
- **Hvězdičky přežijí zavření** (localStorage); 0 chyb v konzoli (T2); `prefers-reduced-motion` vypne otřesy a záblesky.

## V rozsahu na ráno
**Minimum (bez něj se nepředává):**
- Úvod podle šablony Hra (název, 1 věta, Hrát, Jak hrát).
- **Úroveň 1 úplná:** obě kočky, jejich rozdílné schopnosti, přepínání, pes s baterkou, lampa a vypínač (mechanika světla), chycení = znovu úroveň.
- Pauza, výsledek se 3 hvězdičkami a časem, uložení do localStorage.
- Dotyk i klávesnice, test režim `?test=1` s `hra.tik/stav/ovladani` (převzít ze staré hry).

**Cíl:** 3 úrovně (2: shoď plechovku a hluk, 3: Mňau a jistič na čas, konec kapitoly), výběr úrovní se zámky.

**Volitelně, jen když zbyde čas po zelené bráně cíle:** procedurální zvuk (převzít ze staré hry, výchozí vypnutý).

## Mimo rozsah
- Účty, platby, reklamy, žebříčky, server, cokoli veřejného (žádné zveřejnění, obchody s aplikacemi, doména).
- Kapitola 2, editor úrovní, nové postavy, multiplayer.
- Ladění hudby a zvukový design (volitelné výše).
- Změny ve Studiu (`~/kod/studio`) a ve Smaragdu. Odchylka UI od Smaragdu se jen zapíše jako návrh pro správce DS.
- Ochranné známky a dostupnost názvu (NAZEV-ROZBOR: neprověřeno, rozhoduje Vojta mimo továrnu).

## Rizika
| Riziko | Dopad | Co s tím |
|---|---|---|
| L zakázka za jednu noc | nehotové ráno | nejdřív minimum až do brány B4/B5, teprve pak úrovně 2–3 |
| Skrytý panel škrtí rAF (11. 12.: 1,5 fps), časování nejde ověřit | špatná obtížnost | test jen přes `?test=1` + `hra.tik`, fps měřit časem snímku, ne rAF |
| Skutečný dotyk na telefonu přes noc nikdo nezkusí | stejné selhání jako 11. 12. | pointer události `touch` na 390 × 844 i 320 × 568; Vojta ráno = Z3, výslovně řečeno v předání |
| Dva vizuální systémy (BRAND hry vs. Smaragd) | nesoulad UI | scéna smí vlastní paletu BRAND, UI (menu, tlačítka, texty, ikona, úvod) jen Smaragd `data-vetev="studio"` (README: Větve; H4) |
| PWA pod cestou Domova `/projekty/tovarna/catlight/` | SW chytí starou verzi nebo zasáhne Domov | scope jen podsložka, verze cache, před testem odregistrovat (PB10) |
| Recyklace starého kódu přenese staré chyby | H1, nesouměrná pravidla | převzít jen sprity, test API a ovládání; pravidla světla a úrovně psát znovu |
| Název „CatLight“ už nese nástroj pro vývojáře | jen při zveřejnění | soukromě nevadí, mimo rozsah |

## Co nevíme
- Jestli Vojta po opravě 11. 12. starou hru vůbec zkusil (STAV: „čeká na Vojtu“) a co přesně ho bavilo, nebo nebavilo kromě velikosti koček.
- Výkon pixel art vykreslování na jeho iPhonu (Bayer dithering celé scény každý snímek).
- Jestli Anička bude hrát a na jakém telefonu.
- Jestli má Catlight časem nahradit Blues ve Studiu, nebo jít vedle.

## Otázky pro Vojtu
Přes noc rozhodne vedoucí s kritikem podle doporučení, Vojta ráno potvrdí nebo změní.

1. **Vztah ke staré hře:** a) Catlight je nová verze té samé hry: stejný příběh, Naoko, Hamlet A a Bručoun, Blues Run Home je podtitul *(doporučuji, NAZEV-ROZBOR doporučení 1)* b) samostatná nová hra, Blues zůstává vedle.
2. **Grafika scény:** a) pixel art z 11. 12. s menšími kočkami (Naoko ~18 px, Hamlet ~26 px při dlaždici 16 px) *(doporučuji: poslední schválený směr, prošel testem hratelnosti)* b) vektor z 10. 12. c) nový styl.
3. **Pravidlo světla:** a) jedno pravidlo ve všech úrovních: ve světle (lampa i baterka) tě pes uvidí, když na tebe dohlédne, ve tmě ne; vypínače a jističe světlo berou *(doporučuji: jádro názvu, stará hra ho měla v každé místnosti jinak)* b) jako dřív: vidí jen kužel baterky, lampy jen v jedné místnosti.
4. **Rozložení mechanik do 3 úrovní:** a) 1: světlo, vypínač, schopnosti koček · 2: + shoď plechovku a hluk běhu · 3: + Mňau a jistič na čas, konec kapitoly; hvězdičky všude *(doporučuji: všech 5 schválených mechanik, jedna nová na úroveň)* b) zachovat 4 místnosti jako dřív.
5. **Logo a úvod:** a) zatím slovní značka „Catlight“ v písmu Smaragdu, pod ní „Blues Run Home“, oči z původního loga jako jediný obraz; nové logo až v samostatné zakázce *(doporučuji: přes noc nevznikne dobré logo a staré nese jiný název)* b) staré logo BLUES RUN HOME beze změny.

## Brána B0 (kritik)
<doplní vedoucí po kritikovi>
