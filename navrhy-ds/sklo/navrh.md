# Smaragd 2.0 „Sklo“ (D30) · návrh

Vojta 18. 12.: „Domov nadesignuj v novém Apple Liquid Glass, včetně UX pravidel a guidelines.“
Stav: náhled na živém Domově (vrstva `sklo.css` + `sklo.js` nad Smaragdem 1.10). Smaragd ani Domov se nezměnily. Čeká na OK.

Je to převzetí principů Liquid Glass (iOS 26 a další), ne kopie Applu: písmo zůstává Bricolage, barvy a ikony Smaragdu, žádné SF Symbols ani prvky Applu.
Zdroje: Apple HIG, Materials (developer.apple.com/design/human-interface-guidelines/materials) a přehled Liquid Glass z WWDC 2025. Shrnutí níž je z mé znalosti těch materiálů, stránky jsem dnes neotvírala (Apple je skládá JavaScriptem, minule vrátily jen titulek).

## Princip: dvě vrstvy

1. **Obsah** (karty, řádky, text, čísla) zůstává pevný, neprůhledný a čitelný. Tady se nic nemění.
2. **Ovládání** pluje nad obsahem a je ze skla: lišta, titulek po odrolování, kulatá tlačítka v záhlaví (Zpět, Obnovit), list, toast. Obsah pod ním prosvítá, rozmazaný a sytější.

## UX pravidla (do README, oddíl Sklo)

**S1 · Sklo jen pro ovládání, které pluje.** Nikdy pro karty, řádky, hlášky, pole ani přepínač v obsahu. Když prvek roluje s obsahem, není to sklo.
**S2 · Sklo na skle nikdy.** Uvnitř skleněného prvku jsou jen ikony, text a tónované zvýraznění, žádný další skleněný prvek.
**S3 · Dvě síly skla.** Běžné `--sklo` (plocha 64 %) pro lištu a tlačítka; husté `--sklo-huste` (86 %) všude, kde se čte víc než 1 řádek (list, toast). Čitelnost má přednost před efektem.
**S4 · Tónovat jen jednu věc.** Zelené sklo `--sklo-zelene` jen pro aktivní položku navigace a hlavní akci ve skle. Nikdy celé lišty ani listy.
**S5 · Kapsle a soustředné rohy.** Plovoucí prvky jsou kapsle (`--zaobleni-plne`) nebo kruhy. Vnitřní roh = vnější roh − odsazení (lišta 32, položka v ní kapsle; list 32 na telefonu, 28 na široké).
**S6 · Ovládání ustupuje obsahu.** Při rolování dolů se lišta zmenší na ikony, nahoru se hned vrátí. Velký nadpis odroluje a jeho místo zaujme skleněný titulek nahoře.
**S7 · Okraj rolování místo čar.** Obsah se pod lištou a pod horním okrajem rozplyne do pozadí (přechod), žádná linka.
**S8 · Odsazení od okrajů.** Lišta 16 px od boků a 12 nad spodním okrajem telefonu; list 8 px od okrajů; postranní panel 12 px. Nic skleněného se nelepí na hranu displeje.
**S9 · Přístupnost je povinná.** Omezit průhlednost → sklo je pevné. Vyšší kontrast → pevné s 2px obrysem. Omezit pohyb → bez zmenšování a posunů (globální pravidlo Smaragdu). Bez `backdrop-filter` → pevné. Text na skle musí mít kontrast AA i na nejhorším obsahu pod ním (proto husté sklo pod textem).
**S10 · Výkon.** Nejvýš 4 skleněné prvky naráz na obrazovce, žádné sklo v seznamech a nekonečných animacích.

## Co se mění v komponentách

| Prvek | Teď (1.10) | Sklo (2.0) |
|---|---|---|
| Spodní lišta | přes celou šířku u spodní hrany, čára nahoře | plovoucí kapsle 64 px, max 420 px, aktivní položka v zeleném skle, při rolování se zmenší na ikony |
| Postranní panel (≥840) | pevný sloupec s čárou | plovoucí skleněná deska, rohy 28, 12 px od okrajů |
| Nadpis obrazovky | roluje pryč | roluje pryč a objeví se skleněná kapsle s názvem nahoře |
| Zpět, Obnovit | průhledné kulaté | skleněné kruhy |
| List | deska přilepená ke spodku | plovoucí deska z hustého skla 8 px od okrajů, rohy 32; od 840 px boční deska 12 px od okrajů |
| Toast | tmavý pruh | skleněná kapsle nad lištou |
| Karty, řádky, úkoly, přepínač | beze změny | beze změny (S1) |

Nové tokeny: `--sklo`, `--sklo-huste`, `--sklo-filtr` (blur 22 + saturace 180 %), `--sklo-hrana` (světlá hrana nahoře), `--sklo-stin`, `--sklo-zelene`; `--vyska-listy` 60 → 88.

## Co sklo v prohlížeči neumí
Applové sklo láme světlo (čočka na okrajích) a reaguje na pohyb. Na webu jde rozmazání, sytost, světlá hrana a stín. Lom přes SVG filtr umí jen Chrome, ne Safari na iPhonu, takže ho nepoužívám: na telefonu by vypadal jinak než jinde. `prefers-reduced-transparency` Safari zatím nepozná (Chrome ano), pevné sklo pak zajistí jen vyšší kontrast.

## Ověřeno (náhled na živém Domově)
- 390 světlý: Přehled, Úkoly po odrolování (lišta zmenšená, titulek nahoře). Snímky `prehled-390.jpg`, `ukoly-390-rolovani.jpg`.
- 390 tmavý: list Brzy výsledky. Snímek `list-390-tmavy.jpg`.
- 1280 světlý: Přehled s plovoucím panelem, kontrola Továrny zelená (kontrast, dotyk). Snímek `prehled-1280.jpg`.
- Na skutečném iPhonu neověřeno: plynulost rozmazání při rolování a safe area u spodní hrany.

## Po OK
1. Kritik (čistý kontext) na S1–S10 a CSS.
2. Smaragd 2.0: tokeny a komponenty, README oddíl Sklo, ukázka DS.
3. Domov: chování ze `sklo.js` do app.js (rolování, titulek), cache; ověřit na iPhonu.
