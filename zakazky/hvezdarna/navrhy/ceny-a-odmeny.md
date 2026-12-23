# Mirasky: ceny a odměny (Design systém, 23. 12. 2026)

Smaragd se nemění a žádná odchylka není potřeba. Vše je z `.volba` (hra), `.radek`, `.pruh`, `.stitek`, `.tlacitko` a z vašeho symbolu `#hvezda`.
Snímky: `ceny-snimky/`. Nafocené v běžící hře, ceny dosazené maketou (`ceny-snimky/maketa.js`, je v ní i použité CSS). Čísla podle EKONOMIKA-SVETLA.md: Beran 6 hvězd, Perseus 8, Andromeda 14, násobek 1,0.

## Společná pravidla
- **Světlo = ikona hvězdy a číslo** (`.cena`), stejně jako v HUD. Cena bez znaménka, odměna s „+“. Ikonu a číslo nepřekládat a nikdy nezalomit od sebe.
- **Hodnocení = vždy tři hvězdičky.** Na jednom řádku s hodnocením se světlo píše slovem („+75 světla“), ne ikonou, jinak se hvězdy pletou.
- Nikdy minus ani součet po zaplacení. Procenta zaokrouhlit dolů.
- Chybějící částka je slovy („Chybí 42“), ne jen šedou barvou. Červená ani ikona zámku ne, není to chyba.
- Čtečka: „Perseus, cena 100 světla, máš na něj“ / „Andromeda, cena 160 světla, chybí 42, šetříš na ni“. Skloňování obejít větou, která sedí na všechny jazyky.

## 1. Kam teď?
Pořadí v listu: tři souhvězdí, Je čas zopakovat, Všechna souhvězdí, Dnešní noc, Obloha. Dnešní noc a Obloha jdou dolů, aby byla volba i opakování vidět bez posouvání. Štítek „3 kousky“ a řádek „Vyber souhvězdí…“ zmizí.
Tři souhvězdí od nejlevnějšího, pořadí se při klepnutí nemění. Náhled 56 px, vlevo jméno, vpravo cena, pod tím druhý řádek:
| Stav | Druhý řádek | Cena |
|---|---|---|
| má na něj | Dnes vidět do 3:00 (zkráceno, celý čas je na kartě) | plná barva |
| chybí | Chybí 42 | `--slabe` |
| šetří na něj | Chybí 42, štítek `.stitek.aktivni` „Šetříš“ a pruh máš/cena | `--slabe` |
| šetřil a už má | Dnes vidět do 3:00, štítek zůstane, pruh zmizí | plná barva |
| zdarma (1., 2. a pojistka) | jako „má“ | slovo „Zdarma“ místo ikony a čísla |
| rozdělané nebo z otevřené skupiny | dnešní štítek „1 ze 2“ | bez ceny |

- Klepnutí na souhvězdí, na které nemá, ho vybere a rovnou označí „Šetříš“. Žádné další tlačítko ani dotaz. Vždy nejvýš jedno. Výběr dostupného souhvězdí spoření nezruší.
- **Hlavní tlačítko nikdy není šedé.** Má: „Zmapovat: Perseus ★ 100“, cena se strhne až tímhle klepnutím. Nemá: „Zopakovat: Cefeus ★ +35“, tedy první z opakování. Nic k opakování: tlačítko patří pojistce (nejlevnější „Zdarma“).
- Hranice 6., 16., 31., 56.: jednou věta `.slabe` pod nadpisem „Další souhvězdí teď stojí víc.“

## 2. Výsledek
Sbalený list shora:
1. jméno souhvězdí
2. tři hvězdičky, procenta, „+75 světla“ (jen to, co získal)
3. `.slabe`: „Do 3. hvězdičky chybělo 12 %.“ U tří hvězdiček řádek vynechat. Rozdíl počítat ze zobrazených (dolů zaokrouhlených) procent, nejméně 1 %.
4. řádek „Teď máš na: Beran ★ 80 ›“, nejvýš jeden: spořené, když na něj už má, jinak nejdražší dostupné z trojice. Klepnutí otevře Kam teď? s ním vybraným.
5. pruh „Šetříš na: Andromeda 93 / 160“, jen když na něco šetří a ještě nemá
6. „Vybrat další“ → Kam teď?

- Nemá na nic a nešetří: místo 4 a 5 řádek „Je čas zopakovat ›“ s částkou prvního.
- Kousek uprostřed souhvězdí: jen „Zbývá 1 kousek · +10 světla“, bez 3 až 5.
- Opakování: „+28 světla · znovu za 3 dny“. Lepší výsledek: rozdíl přičíst do jednoho čísla. Dnes už bez světla: „Dnes už bez světla“, žádné „+0“.
- V rozbaleném listu zrušit dlaždici „světla“ a „Vyměnit za 50 světla“ (skupiny se nekupují), opakovaly by totéž.

## 3. Je čas zopakovat
Nadpis h3, `.slabe` „Tolik obvykle dostaneš.“ a nejvýš tři `a.radek`: jméno, částka s plus, šipka. Částka je za výsledek, jaký hráč u souhvězdí má. Od nejvyšší. Hvězdičky tu nejsou, pletly by se s ikonou světla. Klepnutí rovnou začne kreslit. Nic splatného: celý oddíl se neukáže. Dnešní souhvězdí, které už je zmapované, patří sem a svůj řádek ztratí.

## Velké písmo a jazyky (změřeno 320 px, němčina, 200 %: nic nepřetéká do šířky)
- Jméno a částka jsou v obalu `flex: 1; flex-wrap: wrap`, šipka mimo něj. Bez obalu spadla šipka na vlastní řádek.
- `.tlacitko` s cenou musí mít `flex-wrap: wrap`, jinak německé tlačítko přeteklo o 36 px.
- Při `.velke-pismo` schovat náhled 56 px a `#mapa .akce-dole` nechat v toku (`position: static`, jako u výsledku). Na snímku je ještě lepivé a zabírá čtvrtinu listu.
- RTL: částka i pruh se zrcadlí samy; neověřeno na snímku.

## Zen
Ceny v Kam teď? zůstanou, bez nich nejde vybrat. Ve výsledku jen „Teď máš na“ a pruh bez čísel.

## Neověřeno
Hra na skutečném telefonu, RTL, šířka od 600 px, stavy „zdarma“, „šetřil a už má“ a hranice cen (jen popsané, ne nafocené).
