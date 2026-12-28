# Margit, 58, Vídeň: poslední souhvězdí a konec (28. 12. 2026), syntetický uživatel
Mirasky 1.0, 390×844, cs, hrac-jedno.localhost:18795. Stav z Developeru (`jedno`, pak `cele`). Kreslení skutečnými tahy, všechny šly.
Pozor: skok z Developeru dává „hotovo“ bez hvězdiček (karty zamčené), 1 den hry a neviděné úvodní lekce. Co z toho plyne, je značeno (D?).

## Log (SEQ 1–7)
| # | Margit nahlas | Akce | SEQ |
|--|--|--|--|
|1| „Najdi sever? Mlhovina? Já chci to poslední.“ (D?) | tah k Polárce, Pokračovat, mlhovina | 3 |
|2| „Kolik mi chybí? Aha, v profilu 87 z 88.“ | avatar > Tvá mapa oblohy > Chybí | 4 |
|3| „Síť. Pod obzorem. Chybí 70? Ještě šetřit?“ | karta Sítě, Šetřit na | 3 |
|4| „Chtěla jsem Síť a vyskočilo Zimní nebe.“ | Hotovo | 3 |
|5| „Na mapě ji nevidím.“ | domů, karta „Kam teď?“, klepnutí na Síť nic | 2 |
|6| „Tak Orion znovu.“ 20 hvězd, +264 světla | Zopakovat: Orion | 5 |
|7| „Zmapovat: Síť 140.“ Bez čar, pak se ukázala nápovědná čára, 5 hvězd | 6 čar | 5 |
|8| „Celé nebe je zmapované, 88 z 88. Hezké!“ | Celé tvoje nebe | 6 |
|9| „Co teď?“ | Dnes večer, Další | 5 |
|10| „Zavřela jsem a otevřela: jen tmavý prach.“ | načtení, hlazení | 3 |

## Úkoly
| Úkol | Našla sama | Pochopila | Dokončila | Důkaz |
|--|--|--|--|--|
|1 poznat, že chybí jedno, a najít na mapě| ano, až v profilu / mapa ne | napůl | ne (mapa) | domů jen „Síť 140, Chybí 70, Šetříš“, profil „87 z 88“; Síť z 50° s. š. nevychází |
|2 dokreslit| ano | ano | ano | „Hotovo: Síť ★★★ 99 %“, „Celé nebe je zmapované“ |
|3 nebe, kniha, karta| ano | ano | ano | „88 z 88“, obě polokoule, karta s fotkami a příběhem, „Přístroje na nebi 14 ze 14“ |
|4 co dál| ano | ano | ano | opakování +33, zpaměti, Cesta po nebi, Moje souhvězdí, Messier, Oblohy |
|5 znovu otevřít| – | ne hned | ano | otevře rovnou „Mlhovina v Orionu 0/8“ |
|6 celé nebe| ano | ano | ano | otevře rovnou M 44; „Všechna souhvězdí máš zmapovaná“, „88 z 88“ |

## Odpovědi na hlavní otázky
- **Konec:** důstojný. Po posledním tahu jiskry a kruh, „Hotovo: Síť“, za chvíli karta „Celé nebe je zmapované, 88 z 88“. Stránka „Celé tvoje nebe“ (první a poslední souhvězdí s datem, „čára po čáře“) je opravdové finále, ale je až za tlačítkem a karta vypadá jako běžné „hotovo“.
- **Zítra přijít:** ano. Zpaměti, opakování, mlhoviny, Messier 0→110, noční fotka za 250, další oblohy (čínská ukázka zdarma).
- **Slepá ulička / prázdno / nula / „další souhvězdí“:** nenašla jsem. „Rozkreslená: Zatím tu nic není“ je v pořádku. Závažná chyba žádná.

## Chyby
- **Střední:** odložený příběh nebo obraz nahradí to, na co jsem klepla. Postup: stav `jedno` > karta Sítě > „Šetřit na: Síť“ = „Zimní nebe“; po Orionu „Teď máš na: Síť“ = „Lovec a štír“; po 88/88 karta Sítě > „Ukázat na obloze“ = „Přístroje na nebi“ (přes něj toast „Síť · Dnes v noci je pod obzorem“).
- **Střední:** po návratu ze stránek zůstal list „Dnes večer“ sbalený pod okrajem: vidět jen nadpis a „Všechna souhvězdí máš zmapovaná“, tlačítka až po klepnutí na úchyt (tažení v testu nezabralo).
- **Střední (ověřit):** konzole 2× `TypeError: Cannot set properties of null (setting 'bezi')`, pribehy.js (`snimek`), po práci s příběhy. Na obrazovce bez následků.
- **Drobná:** „Celé nebe zpaměti“: „Tady jich znáš ještě 88“ nedává smysl (zní jako zbývá / znám).
- **Drobná:** klepnutí na cílovou kartu „Síť … Šetříš“ na hlavní obrazovce nic neudělá; „Šetříš“ zůstává, i když už mám dost.
- **Drobná:** kroužek minimapy vlevo nahoře nemá popis a klepnutí při první mlhovině nic viditelného neudělalo.
- **(D?) ověřit na poctivém postupu:** „Zopakovat: Orion +33“ vyplatilo +264; 86 karet „hotovo“ a zároveň „karta zamčená“; „1 den hry“ proti „Večery s dokončeným souhvězdím: 88“; mlhovina v Orionu jednou 0/5, podruhé 0/8; `cele` otevírá M 44 nejdřív bez textu a hlavička se láme na 3 řádky.

## Výtky
1. Hlavní obrazovka neřekne „zbývá poslední souhvězdí“. Opuštění ne, ale chybí napětí. Pomohlo by „87 z 88, poslední: Síť“.
2. Poslední souhvězdí stojí 140 světla a mně chybělo 70: před cílem musím opakovat (zdržení). Poslední bych dala zdarma.
3. Síť na mé mapě není a nikdy nevyjde; „Ukázat na obloze“ to neukáže. Karta to říká až dole („z Česka nevychází vůbec“). Napsat nahoru a ukázat jižní polokouli.
4. Po 88/88 otevře hra po spuštění rovnou prach nebo M 44, bez slova, že je to nová kapitola. Chci nejdřív své nebe a „Nový cíl: Messier“.
5. „Nový cíl“ je drobný text úplně dole pod „Další“; vedle toho „29 neobjevených mlhovin“ a „Messier 0 ze 110“ (dva počty, vztah nejasný).

## Potěšilo
- „Celé tvoje nebe“ s oběma polokoulemi, daty a klepnutím na jméno.
- Karta Sítě: fotky galaxií, Lacaille, čínská jména; nápovědná čára, když váhám.

SUS 75, NPS 8 (dojem syntetického hráče, hypotéza). Recenze (4★): „Celé nebe mám a bylo to krásné. Jen to poslední jsem na obloze nenašla a pak nevěděla, proč hladím prach.“
Nevyzkoušeno: Sdílet a „Dobrou noc“ (tažení listu), nákup obloh (obchod „se nenačetl“), noční fotka, Domaluj postavu, Dnešní noc, Otoč nebe, Hvězdy podle barvy.
