# Kontrola překladů karet Messier: de, nl, fr, it, es

Druhý model po překladatelce. Přečteno všech 110 karet (3 oddíly) v každém z pěti jazyků proti `karty.json` (cs i en); čísla navíc porovnána skriptem. Opravy jsou zapsané v `preklady/*.json`, nic není commitnuté. `hra/texty` beze změny.

Oprav celkem 18: vážné 1, střední 12, drobné 5. Po jazycích: de 2, nl 4, fr 5, it 3, es 4.

## Opravy

| jazyk | karta, oddíl | závažnost | problém | před | po |
|---|---|---|---|---|---|
| de | M53 co_je | střední | gramatika: „seine Tausende Sterne“ | Die Schwerkraft hält seine Tausende Sterne fest zusammen. | Die Schwerkraft hält seine Tausende von Sternen fest zusammen. |
| de | M109 najdi | drobná | termín: „weites Okular“ | M 109 liegt knapp südöstlich davon und passt mit einem weiten Okular ins selbe Feld. | M 109 liegt knapp südöstlich davon und passt mit einem Weitwinkelokular ins selbe Feld. |
| nl | M42 co_je | drobná | kostrbatá věta, „trapezium die“ vypadá jako chyba shody | In het midden schijnt het Trapezium, een groepje zware sterren in de vorm van een trapezium die samen geboren zijn. | In het midden schijnt het Trapezium, een groepje zware sterren die samen geboren zijn en een trapezium vormen. |
| nl | M43 co_je | vážná | vynechaný fakt: mlhovina je malá | Hij wordt gevormd door één enkele zware ster, die met haar licht het gas en stof eromheen boetseert. | Hij is klein en wordt gevormd door één enkele zware ster, die met haar licht het gas en stof eromheen boetseert. |
| nl | M53 co_je | drobná | nepřirozené „de verste bolhopen vanaf de Aarde“ | Het is een van de verste bolhopen vanaf de Aarde. | Het is een van de bolhopen die het verst van de Aarde staan. |
| nl | M109 najdi | střední | termín: „groot oculair“ je velký, ne širokoúhlý okulár | M 109 ligt er net ten zuidoosten van en past met een groot oculair in hetzelfde beeld. | M 109 ligt er net ten zuidoosten van en past met een groothoekoculair in hetzelfde beeld. |
| fr | M8 co_je | střední | špatný rod: „Elle“ odkazuje na „nuage“ (m.) | Elle abrite son propre amas d'étoiles. | Il abrite son propre amas d'étoiles. |
| fr | M18 najdi | střední | věta bez slovesa (chybí „Look“) | Juste sous la nébuleuse Oméga M 17, au-dessus de l'Écu de Sobieski. | Cherche juste sous la nébuleuse Oméga M 17, au-dessus de l'Écu de Sobieski. |
| fr | M77 co_je | střední | shoda: „une galaxie de Seyfert : leur centre“ | C'est une galaxie de Seyfert : leur centre brille extrêmement fort, surtout en rayons X et en ultraviolet. | C'est une galaxie de Seyfert : le centre de ces galaxies brille extrêmement fort, surtout en rayons X et en ultraviolet. |
| fr | M86 co_je | střední | přehnaný fakt: „většina kupy“ přeloženo jako „skoro celá“ | L'amas s'éloigne presque tout entier de nous, mais M 86 se rapproche. | La plus grande partie de l'amas s'éloigne de nous, mais M 86 se rapproche. |
| fr | M109 najdi | drobná | termín: „oculaire large“ | M 109 est juste au sud-est et peut tenir dans le même champ avec un oculaire large. | M 109 est juste au sud-est et peut tenir dans le même champ avec un oculaire grand champ. |
| it | M79 co_je | střední | přehnaný fakt: „most globular clusters“ jako „quasi tutti“ | Quasi tutti si affollano intorno al centro della Galassia, nel Sagittario, ma M 79 è dalla parte opposta del cielo, perché la Terra sta tra lui e quel centro. | La maggior parte si affolla intorno al centro della Galassia, nel Sagittario, ma M 79 è dalla parte opposta del cielo, perché la Terra sta tra lui e quel centro. |
| it | M86 co_je | střední | přehnaný fakt: „most of“ jako „quasi tutto“ | Quasi tutto l'ammasso si allontana da noi, ma M 86 si avvicina. | La maggior parte dell'ammasso si allontana da noi, ma M 86 si avvicina. |
| it | M98 co_je | střední | přehnaný fakt: „most of“ jako „quasi tutto“ | A differenza di quasi tutto l'ammasso, viene verso di noi. | A differenza della maggior parte dell'ammasso, viene verso di noi. |
| es | M13 historie | drobná | nesrozumitelné: po „neobsahuje hvězdy“ následuje „nepodařilo se je rozlišit“ bez podmětu | No se lograron distinguir hasta 1779. | Sus estrellas no se lograron distinguir hasta 1779. |
| es | M86 co_je | střední | přehnaný fakt: „most of“ jako „casi todo“ | Casi todo el cúmulo se aleja de nosotros, pero M 86 se acerca. | La mayor parte del cúmulo se aleja de nosotros, pero M 86 se acerca. |
| es | M88 co_je | střední | význam: „lo más cerca posible“ místo „nejvíc se přiblíží“ | Dentro de 200 a 300 millones de años pasará lo más cerca posible de la galaxia gigante M 87. | Dentro de 200 a 300 millones de años pasará por su punto más cercano a la galaxia gigante M 87. |
| es | M98 co_je | střední | přehnaný fakt: „most of“ jako „casi todo“ | A diferencia de casi todo el cúmulo, viene hacia nosotros. | A diferencia de la mayor parte del cúmulo, viene hacia nosotros. |

## Sledované body

- Blue stragglers (M10, M30): de „Blaue Nachzügler“, nl „blauwe achterblijvers“, fr „traînardes bleues“, it „vagabonde blu“, es „rezagadas azules“. Ustálené termíny, beze změny.
- Starburst (M61): de „Starburst-Galaxie“, nl „starburststelsel“, fr „galaxie à sursaut d'étoiles“, it „galassia starburst“, es „galaxia con brote estelar“. Beze změny.
- Přezdívky M35, M82, M102, M108: ve všech pěti jazycích významově správné; zda jsou zavedené, viz seznam níže.
- Hvězdy s řeckým písmenem: tvary (Zeta Tauri, My/Mu Sagittarii, Alfa/Alpha Persei atd.) jsou v pořádku.
- Jména objektů a souhvězdí v kartách sedí s `data/vystup/messier.json` a `mirasky-data.json`.

## Seznam pro rodilé mluvčí (neměněno)

| jazyk | karta | otázka |
|---|---|---|
| de | M18, M26, M28, M39, M96, M103 | „etwa ein Grad“, „ein halbes Grad“: rod Grad jako jednotky (der/das); Duden dává „der, selten das“, takže by šlo „einen Grad“, „einen halben Grad“. Sjednotit? |
| de | M80 | „bis er auf dessen Oberfläche explodierte“: pro dítě nejasné, co je „er“ (vodík) |
| de | M82 | „So ein wildes Sternemachen“: přirozené? |
| de | M35, M108 | „Schuhschnallenhaufen“, „Surfbrett-Galaxie“: používají se? |
| nl | M11 | „Wilde eendcluster“ (stejně v messier.json): spíš „Wilde-eendcluster“? |
| nl | M88 | „komt het het dichtst bij“: správné, ale kostrbaté |
| nl | M35, M102, M108 | „de Schoengesp“, „Spoelstelsel“, „Surfplankstelsel“: zavedené? |
| fr | M1, M49, M60 | „surtout en janvier/mai“ za „best in“: není to spíš „idéalement“? |
| fr | M61 | „galaxie à sursaut d'étoiles“ vs. „à flambée d'étoiles“ |
| fr | M35, M108 | „amas de la Boucle de chaussure“, „galaxie de la Planche de surf“ |
| it | M35, M108 | „Ammasso Fibbia di Scarpa“, „Galassia Tavola da surf“ |
| es | M36, M37 | „el Cochero“ vedle „Auriga“: pochopí dítě, že je to totéž? |
| es | M35, M108 | „Cúmulo de la Hebilla de Zapato“, „Galaxia de la Tabla de Surf“ |

## Návrhy pro hra/texty (neprovedeno)

- `cele_nebe_slib`, `k_co_je`, `ms_typ_oblak` v de, nl, fr, it, es: význam sedí, chybu jsem nenašla.
- Volitelně fr `cele_nebe_slib`: první věta nemá „všech“. „Les 5 ciels payants de cette offre.“ → „L'ensemble des 5 ciels payants de cette offre.“
- Volitelně it `cele_nebe_slib`: „Tutti i 5 cieli“ → „Tutti e 5 i cieli“.
- Mimo zadané klíče: `k_najdi` je ve fr, it, es v ženském rodě („la trouver“, „trovarla“, „encontrarla“), ale nadpis stojí i nad hvězdokupami (amas, ammasso, cúmulo jsou mužské). Návrh: „Comment le trouver“, „Come trovarlo“, „Cómo encontrarlo“.

## Zdroj (karty.json)

- M63 `najdi`: čeština říká „Na jaře“, angličtina ani `tvrzeni` roční dobu neuvádějí. Překlady jdou podle angličtiny, nechala jsem je.
