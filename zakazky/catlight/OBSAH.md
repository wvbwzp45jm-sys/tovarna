# Obsah a struktura: Catlight: Blues Run Home

Fáze 1 · 16. 12. 2026 · podle ZADANI.md (doporučené volby 1a–5a) · zdroj: `~/kod/studio/produkty/blues/`

## 1. Hlavní úkoly (podle četnosti)
1. Dostat obě kočky ven, aniž je zasvítí světlo.
2. Poznat, kde je bezpečno (tma) a kde nebezpečí (světlo).
3. Přepnout kočku a použít její schopnost.
4. Po chycení hned zkusit znovu.
5. Pokračovat, kde skončil, nebo hrát znovu kvůli hvězdičkám.

## 2. Inventura
Důležitost: 3 = bez toho hra nefunguje, 2 = ranní cíl, 1 = volitelné. Kdo: V = Vojta, A = Anička, H = host (všichni hráči potřebují všechno, sloupec říká, kdo na tom nejvíc závisí).

### Postavy
| Prvek | Zdroj | Jak často | Důl. | Kam |
|---|---|---|---|---|
| Naoko: menší, rychlejší, proleze mříží a šachtou, cvakne vypínač | BRIEF, DESIGN 5, sprite `mkCat` | stále | 3 | scéna |
| Hamlet (varianta A): větší, pomalejší, žuchne na páku nebo vypínač a drží ho, shodí plechovku | ROZHODNUTÍ 10. 12., DESIGN 5 | stále | 3 | scéna |
| Bručoun: buldok s baterkou, kužel, trasa, reakce „?“ | BRAND, DESIGN 5, `mkDog` | stále | 3 | scéna |
| Portrét aktivní a čekající kočky | DESIGN 3, `drawPortrait` | při přepnutí | 3 | tlačítko Přepnout |

### Mechaniky
| Mechanika | Zdroj | Úroveň | Důl. |
|---|---|---|---|
| **Světlo = vidí tě:** lampa nebo kužel baterky + pes na tebe dohlédne (raycast) → 0,6 s odpočet → chycení. Ve tmě neviditelná (jen oči). Jedno pravidlo všude. | NAZEV-ROZBOR, BRAND, DESIGN 4 a 6 (`litSees` dřív jen m3) | 1–3 | 3 |
| Vypínač / jistič: zhasne lampy (Naoko cvakne na čas, Hamlet drží, dokud leží) | NAPADY 4, DESIGN m3 | 1–3 | 3 |
| Přepnutí koček, druhá čeká a nekoliduje | BRIEF, DESIGN 3 | 1–3 | 3 |
| Úkryt ve tmě s viditelným stavem „schováno“ (zelené oči + kroužek) | TEST retest m1 (úkryt neznámý), DESIGN 6 | 1–3 | 3 |
| Chycení = znovu úroveň, bez životů | ROZHODNUTÍ 10. 12. | 1–3 | 3 |
| Plížení (lehký tah joysticku / Shift) | NAPADY 1 | 1–3 | 2 |
| Hluk běhu jako kruh, pes jde za zvukem | NAPADY 1 | od 2 | 2 |
| Shoď plechovku (Hamlet, návnada) | NAPADY 2 | od 2 | 2 |
| Mňau: zavolá druhou kočku (BFS), slyší i pes | NAPADY 3, DESIGN m4 | 3 | 2 |
| Hvězdičky 3 za úroveň | NAPADY 6 | 1–3 | 3 |

### Úrovně (návrh pro designéra, přesné mapy dělá on)
| Úroveň | Učí (nejvýš 1 nová věc + základ) | Převzato z | Důl. |
|---|---|---|---|
| **1 Cela** | tma vs. světlo, přepnutí, Naoko mříží, Hamlet drží vypínač a lampa zhasne, jeden pes s krátkou trasou, jeden úkryt. Bez posouvání beden a klínu. Okno ≥ 3 s. | m1 + m3 (zjednodušeno) | 3 |
| **2 Skladiště** | + shoď plechovku, hluk běhu | m2 | 2 |
| **3 Rampa** | + Mňau, jistič na čas, obě kočky do zóny východu; konec kapitoly, světla Prahy, teaser „Kapitola 2: cesta do Nových Butovic“ | m4 | 2 |

### Obrazovky a ovládání
| Prvek | Zdroj | Jak často | Důl. |
|---|---|---|---|
| Hrát (pokračuje na nejvyšší odemčenou úroveň) | DESIGN 1, Smaragd Hra | každé otevření | 3 |
| Jak hrát: 3 pravidla obrázkem (světlo vidí, kočky umí každá něco, přepnutí) + ovládání pro dotyk / klávesy | nové | jednou | 2 |
| Výběr úrovní: 3 dlaždice, hvězdy, zámek | STAV krok 5 | občas | 2 |
| Plovoucí joystick vlevo (mrtvá zóna 12 %, plížení pod 55 %) | DESIGN 3 | stále | 3 |
| Akce (kontextový popisek: Cvaknout, Žuchnout, Shodit), Přepnout s portrétem, Mňau jen v úrovni 3 | DESIGN 3 | stále | 3 |
| HUD: vlevo nahoře název úrovně, vpravo nahoře pauza, třetí údaj lesklá věc (sebráno / ne) | Smaragd Hra (nejvýš 3 údaje v rozích) | stále | 3 |
| Nápověda: 1 věta nahoře pod názvem, ne přes spodní třetinu; texty zvlášť pro dotyk a klávesy | TEST (toast zakrýval plochu, „M /“ na dotyku) | při události | 3 |
| Pauza: Pokračovat, Znovu úroveň, Úrovně, Zvuk (jen když je zvuk) | DESIGN 3, Smaragd (max 4 volby) | občas | 2 |
| Chycení: „Viděl tě.“ + Znovu | BRAND hlášky | 1–5× za úroveň | 3 |
| Výsledek: 3 hvězdy, čas `.cislice`, rekord, Další úroveň / Hrát znovu | Smaragd Hra | po každé úrovni | 3 |
| Klávesy: šipky/WASD, Shift plížení, mezerník Akce, Tab/Q Přepnout, M Mňau, Esc pauza | DESIGN 3 | desktop | 2 |
| Zvuk procedurální WebAudio, výchozí vypnutý | DESIGN Zvuk | – | 1 |

### Data
| Údaj | Kde | Pozn. |
|---|---|---|
| Hvězdy po úrovních (nejlepší, sjednocené přes pokusy) | localStorage `catlight.v1` = `{verze:1, hvezdy:{"1":[1,0,1]}, cas:{"1":74.2}, odemceno:2, zvuk:0}` | try/catch, v soukromém režimu se jen nepamatuje |
| Hvězda 1: obě kočky venku | – | |
| Hvězda 2: **nezahlédli tě** (ani jednou nezačal odpočet) | – | nahrazuje „bez chycení“, které po restartu úrovně nedávalo smysl (TEST retest) |
| Hvězda 3: lesklá věc ve tmě mimo hlavní cestu | – | |
| Nejlepší čas úrovně | stejný klíč | „rekord“ ve výsledku |
| Poslední vstup (dotyk / klávesy) | paměť | volí text nápovědy |

## 3. Mapa obrazovek
Hloubka nejvýš 2, každý hlavní úkol do 2 klepnutí z úvodu (Hrát = 1, Úrovně › úroveň = 2).

```
Úvod ──Hrát──► Hra (úroveň n) ──► Výsledek ──Další──► Hra (n+1) … ──► Výsledek + konec kapitoly
 │  └─Úrovně─► Výběr úrovní ──┘  │  ▲ pauza ↕            └─Hrát znovu / Úrovně
 └─Jak hrát (list)               └─► Chycení ──Znovu──┘
```

| Obrazovka | Šablona Smaragdu | Jeden hlavní úkol | Hlavní akce |
|---|---|---|---|
| Úvod | Hra (úvod) | začít hrát | Hrát |
| Jak hrát | Hra (menu), list zespodu | pochopit 3 pravidla | Rozumím |
| Výběr úrovní | Hra (menu), 3 dlaždice | vybrat úroveň kvůli hvězdám | dlaždice úrovně |
| Hra | Hra (`.scena` + HUD + ovládání) | dostat kočky ven | (Akce ve scéně) |
| Pauza | Hra (menu, max 4 volby) | vrátit se nebo začít znovu | Pokračovat |
| Chycení | Hra (menu, překryv) | zkusit znovu | Znovu |
| Výsledek | Hra (výsledek: `.cislice`, rekord, Hrát znovu) | vidět hvězdy a jít dál | Další úroveň |
| Konec kapitoly | Hra (výsledek, varianta) | uzavřít kapitolu | Hrát znovu od začátku |

Na šířku a na počítači: scéna přes celé okno, ovládání po stranách, menu uprostřed nejvýš 400 px. Na skládačce a Duu jde přes pant jen scéna.

## 4. Ze staré hry převzít
- **Postavy a sprity:** generátor pixel artu (`mkCat`, `mkDog`, `outline`, `rim`, `blit`) se zmenšenými rozměry z 11. 12. a hitboxy r = 15 / 19 světových px; paleta scény z BRAND.md (`noc`, `beton`, `zed`, `sodik`, `oci`…).
- **Ovládání:** plovoucí joystick, plížení pod 55 %, kontextový popisek Akce, `lastInput` pro texty nápovědy.
- **Logika:** raycast výhledu, 0,6 s odpočet, BFS cesta pro Mňau, stavy psa `slysi/hleda`, reset úrovně po chycení.
- **Test režim** `?test=1`, `hra.tik(n)`, `hra.stav`, `hra.ovladani()`, `hra.snimek()` (bez něj nejde přes noc ověřit časování).
- **Tón a hlášky** z BRAND.md („Viděl tě. Zkus to znovu.“, „Venku. Vzduch voní jako svoboda.“), oči z loga jako obraz úvodu.
- **Volitelně:** procedurální zvuk `sfx` (nikdo ho neposlouchal, proto výchozí vypnutý).

## 5. Vyřadit (s důvodem)
| Co | Proč |
|---|---|
| 4. místnost (zůstávají 3 úrovně) | čas jedné noci; mechaniky m3 a m4 se slijí do úrovně 3 |
| Posouvání bedny 2–3× a klín u vrat v m1 | zdlouhavé kroky bez napětí, bedna pak blokovala řadu psa (TEST) |
| Světlo lamp jen v jedné místnosti (`litSees`) | rozpor s jádrem Catlight; jedno pravidlo všude |
| Počítadlo chycení přes restarty a hvězda „bez chycení“ | po restartu nedávala smysl; nahrazeno „nezahlédli tě“ |
| Toast nápovědy přes spodní třetinu | zakrýval plochu v bodě rozhodování (TEST) |
| Texty s klávesami na dotyku („M /“) | H1 |
| Místa k čekání ve výhledu psa, neoznačené úkryty | hráč čekal a byl chycen (TEST m1) |
| Logo BLUES RUN HOME jako hlavní, `system-ui` a vlastní UI tokeny v menu | nový název; UI podle Smaragdu větve Studio (H4) |
| Vektorová verze, hudba jako povinná část | mimo ranní rozsah |
| Teleport přes test API | v testu jen pointer události (PB2) |

## 6. Poučení ze staré hry (pro designéra a testera)
1. Velikost koček a průchody se ověřují dotykem na 390 × 844, ne v náhledu na počítači (Vojta 11. 12.).
2. Každá věta nápovědy se v testu zkusí udělat přesně podle ní (H1 = 4, mříže 11. 12.).
3. První nápověda úrovně musí ukazovat na první krok, ne na mechaniku, kterou hráč ještě nepotřebuje (m4).
4. Kde se má čekat, musí být vidět, že je to bezpečné (úkryt, zelené oči).
5. Jednodlaždicové pruhy, kde druhá kočka zablokuje první, nedělat (m3).
6. Časování ověřovat jen přes `hra.tik`, skrytý panel škrtí snímky.
7. Na mobilu nad mapou zůstával prázdný pruh a Rozvodna byla příliš tmavá: kamera má svírat okraj mapy a tma nesmí schovat cestu, jen kočky.
