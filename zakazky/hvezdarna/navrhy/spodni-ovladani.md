# Mirasky: spodní ovládání při kreslení (Design systém, 24. 12. 2026)

Schválil Vojta 24. 12. přes Minii: varianta 1, kulatá ikona v rohu u palce. Snímky: `~/minie/data/hlaseni/mirasky-ovladani-1.jpg` a `-6-a-nebo-b.jpg`.
Smaragd se nemění. Schválené odchylky jen pro Mirasky: kulaté tlačítko v rohu, limetka jako stav „zapnuto“ a dvě ikony ve vlastní sadě hry (jako `sever`).

## Co je dole
| Situace | Dole |
|---|---|
| kreslení, nebe ve výchozí poloze | nic, jen dalekohled, pokud má co ukázat (viz Otevřené) |
| hráč posunul, přiblížil nebo otočil nebe | „Celé souhvězdí“, vedle dalekohledu, když tam je |
| přejezd ke kousku, oslava, roj, Mlhovina, Noční fotka hvězd | ani jedno |

„Kde jsou?“ končí. Stačí, Zpět, Jen hvězdy a jazyk zůstávají, jak jsou.

## Kapsle
- Jedna skleněná kapsle, uvnitř 1 nebo 2 tlačítka bez vlastního skla. Vzor je `.pohled`.
- Tlačítko 56 × 56 px, vnitřní okraj kapsle 4 px. Jedno tlačítko = kruh 64 px, dvě = 120 × 64 px. Dotyk je tím víc než 44 px.
- Ikona 28 px, linka 2 px, zaoblené konce, `currentColor`.
- Odsazení od konce řádku 12 px + bezpečná zóna té strany, stejně jako kapsle `.pohled`.
- Odsazení zdola 16 px + `env(safe-area-inset-bottom)`, tedy nad domovskou lištou.
- Pořadí: „Celé souhvězdí“ vlevo, dalekohled u rohu. Dalekohled se proto nikdy neposune, když druhé tlačítko přibude.
- `z-index` jako `.pas`. Prázdná kapsle je `hidden`, nezůstane po ní sklo ani místo.
- Skleněných prvků je nejvýš 4: dvě kapsle HUD, `.pohled` a tahle.

```css
.roh { position: absolute; z-index: 2; display: flex; padding: 4px; border-radius: var(--zaobleni-plne);
  inset-inline-end: calc(12px + env(safe-area-inset-right)); bottom: calc(16px + env(safe-area-inset-bottom));
  background: var(--sklo-huste); -webkit-backdrop-filter: var(--sklo-filtr); backdrop-filter: var(--sklo-filtr);
  box-shadow: var(--sklo-hrana), var(--sklo-stin); }
.roh:dir(rtl) { inset-inline-end: calc(12px + env(safe-area-inset-left)); }
.roh[hidden], .roh button[hidden] { display: none; }
.roh button { width: 56px; height: 56px; padding: 0; border: 0; border-radius: 50%; display: grid; place-items: center; background: none; color: var(--text); }
.roh svg { width: 28px; height: 28px; fill: none; stroke: currentColor; stroke-width: 2; stroke-linecap: round; stroke-linejoin: round; }
.roh button[aria-pressed="true"] { background: var(--limetka); color: var(--na-hlavni); }
```
```html
<symbol id="dalekohled" viewBox="0 0 24 24"><path d="M9.6 8.2 17.4 3.4l3.2 5.4-8.2 4.2z"/><path d="M9.6 8.2 4 11.7l1.6 2.8 6.8-1.5"/><path d="M10.6 13.6 7.5 20.5M11.6 13.4l4.4 7.1"/></symbol>
<symbol id="cele" viewBox="0 0 24 24"><path d="M4 8.5V5.5A1.5 1.5 0 0 1 5.5 4h3M15.5 4h3A1.5 1.5 0 0 1 20 5.5v3M20 15.5v3a1.5 1.5 0 0 1-1.5 1.5h-3M8.5 20h-3A1.5 1.5 0 0 1 4 18.5v-3"/><path d="M7.8 9.5l2 5 2.2-3.5 2.2 3.5 2-5"/></symbol>
```

## Stavy
| Stav | Vzhled |
|---|---|
| vypnuto | obrys ikony v `--text`, bez výplně |
| zapnuto | plná limetka, tmavá ikona, `aria-pressed="true"`. Při kreslení zelený kroužek kolem prstu jako dnes |
| stisk, zaostření | jako ostatní tlačítka hry, rámeček zaostření se nesmí oříznout kapslí |
| nedostupné | **neukazuje se.** Žádná šedá ikona ani hláška |

- Barva přejde za `--rychle`. „Celé souhvězdí“ se objeví prolnutím za `--rychle`, s omezeným pohybem hned.
- Nový kousek začíná s vypnutým dalekohledem, jako dnes.
- Tah začatý na nebi pokračuje i přes kapsli.

## „Celé souhvězdí“
- Objeví se až po hráčově gestu, klávese nebo +/−: posun nad 24 px, měřítko o víc než 5 %, otočení o víc než 5°. Vyhodnotit po zvednutí prstů.
- Samo přiblížení hry na drobný kousek ho neukáže. `vychoziNebe()` nestačí, nehlídá posun.
- Klepnutí ukáže celé souhvězdí a pak najede na kousek jako na začátku tahu. Hotové čáry zůstanou. Tlačítko zmizí, fokus přejde na plátno.

## Čtečka
- Dalekohled: `aria-label` „Dalekohled“ (klíč `dalekohled`), stav nese `aria-pressed`, do popisku ho nepsat.
- Druhé: nový klíč `cele_souhvezdi`, „Celé souhvězdí“, přeložit do všech jazyků. Klíč `kde_jsou` zrušit.
- Ikony `aria-hidden="true"`. Text na obrazovce tlačítka nemají.

## Leváci, jazyky, na šířku, velké písmo
- **Leváci:** kapsle zůstává v koncovém rohu, nastavení strany nepřidávat. Ke kreslení ji nikdo nepotřebuje a výchozí pohled vrátí i dvojí klepnutí na nebe.
- **Arabština:** zrcadlí se do levého dolního rohu. Ikony se nezrcadlí.
- **Na šířku:** stejná velikost i roh, navíc výřez displeje na straně. Od `.pohled` (+/−) nejmíň 12 px.
- **Písmo 200 %:** velikost v px, neroste. Není v ní text.
- **Se Stačí nebo Zpět:** na telefonu na výšku by se na střed vedle dvou ikon nevešly. Když je kapsle vidět, zarovnat pás na začátek řádku a nechat vpravo místo na kapsli a 8 px mezeru. Dlouhý popisek se zalomí.
- **Nápověda:** končí nad kapslí, když je vidět, jinak smí níž. Záběr kousku počítá s rohem jako s obsazeným jen, když je tam dalekohled.

## Texty, které přestanou platit
`novy_stupen_4` a `novy_stupen_5` říkají, že slabé hvězdy ukáže jen dalekohled. Se stále viditelnými hvězdami je to nepravda, přepsat nebo zrušit ve všech jazycích.

## Otevřené: má dalekohled při kreslení zůstat?
Když jsou spojované hvězdy vidět vždy, dalekohled ke kreslení nepomáhá. Ve stupních 4 a 5 by v kroužku ukázal jen slabší hvězdy okolo (5,0 až 6,0 mag). Ptá se Design systém přes Minii. Tlačítko postavte, ale jeho zobrazení řiďte jednou podmínkou, ať jde vypnout jedním řádkem. Do TestFlightu až po odpovědi.

## Snímky ke kontrole
390 px: výchozí, dalekohled zapnutý při tahu, po posunutí nebe. 320 px při 200 % německy se Stačí a oběma ikonami. Na šířku. Arabsky.

Rozměry kapsle, ikony a barvy jsou z makety vyzkoušené 23. 12. v běžící hře. Prahy gest, souběh se Stačí a CSS výš v téhle podobě vyzkoušené nejsou.
