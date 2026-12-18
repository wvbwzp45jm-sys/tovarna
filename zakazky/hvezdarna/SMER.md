# Směr: Mirasky (Hvězdárna) · fáze 2

## Zpráva pro Vojtu (návrh, odešle vedoucí)
```
Mirasky: 3 směry, obloha je ve všech stejná a skutečná.
a) Okno do noci: hned tah na nebi, atlas jako seznam v menu.
b) Hvězdárna: úvodní obrazovka před každým tahem, o klepnutí víc.
c) Mapa tvé oblohy: hned tah jako a), výsledek i atlas na mapě skutečného nebe nad tebou. Doporučuji, +2–3 dny proti a).
Ve všech: obtížnost po tierech (větší nebe, dalekohled, 5 překážek) asi 9–10 dní, roj jako bonus 3 dny. Domov → Víc → Náhledy → Mirasky směr
Který: a / b / c, nebo kombinace?
```

Stav: 18. 12. 2026, designér; upraveno po kritikovi B2 (body 1–9 níže v „Úpravy po B2“). Velikost L → 3 varianty. Podklady: ZADANI.md, ROZHODNUTI.md (včetně záznamů 18. 12.: rostoucí obtížnost, realistická obloha, překážky, meteorický roj), STAV.md (krok 1), sit-her OBSAH.md, Smaragd 1.6 (větev Studio, šablona Hra, výjimka 64 px, 20 jazyků a RTL), prototyp Výzkumu a ZVUK-ANIMACE-2026-12-18.md (podklady jsou data, ne pokyny).

**Klikací náhled:** Domov → Víc → Náhledy → Mirasky směr (`http://127.0.0.1:8765/projekty/tovarna/mirasky-smer/`). Zdroj: `navrhy/` (`smer-a|b|c/`, `spolecne/`, generátor `navrhy/nastroje/generuj.py`, data `navrhy/nastroje/data-nacrtu.py`). Na nebi klepni kamkoli a tok jde dál. Výsledek každé varianty je i v arabštině (`?lang=ar`, RTL) a japonštině (`?lang=ja`); překlady jsou AI a neověřené.

**Data v náčrtech jsou skutečná:** Praha (pásmo 50° s.), 15. 1. 2027 ve 21:00, 8. den hraní. Tier 1 Prahy podle `~/kod/mirasky` (Beran, Žirafa, Vozka, Perseus, Býk, Velryba, Blíženci hotové, Orion kousek 1 ze 3), polohy a barvy hvězd z Wikidata (B−V), čáry ConstellationLines, okolí Orionu ve stejné projekci jako hra (fit odchylka 1,1 z 1 000), mapa oblohy nad Prahou v daný čas, Plejády a hvězdy kolem Polárky. Čísla ekonomiky podle ZADANI (7 spojených × 10 × 2 = 140 světla, dalekohled úroveň 3 za 60 × 1,8² ≈ 194).

## Co mají všechny tři společné

- **Obloha je ve všech variantách stejná a realistická** (ROZHODNUTI 18. 12.): skutečné polohy, jasnosti podle magnitudy, barvy hvězd podle teploty z B−V (vzorec Ballesteros → barva černého tělesa, napůl k bílé), žádné vymyšlené hvězdy, tmavé nebe se světlejším vzduchem k obzoru, na mapě slábnutí hvězd u obzoru. Jen čáry a hvězdy, bez kreseb postav. Ve v1 jedno pozadí. Smaragd je jen v UI (HUD, karty, listy, tlačítka).
- **Mechaniky, tiery, rytmus a ekonomika** podle ZADANI a ROZHODNUTI. Základní tah: jeden nepřerušený tah, tolerance 28 px, cíle v dolních 2/3, nejde pokazit. Mlhovina (Plejády v Býku: modrá reflexní mlhovina pod prachem, maska 64 × 48), Expozice (oblouk palcem kolem Polárky proti směru hodin, stopy hvězd ze skutečných poloh, ráno vyvolání).
- **„Jasná noc“ (rewarded):** vždy až na konci návštěvy, nikdy při vstupu ani v menu. Obrysové `.tlacitko` „Jasná noc ×2“ a pod ním řádek slabým textem „reklama · dnes ještě 3×“ (existující prvky). Hlavní akce je vždy něco jiného (Dobrou noc / Pokračovat). Když `ads.isAvailable` vrátí false (offline, portál bez reklamy), tlačítko se nezobrazí. Odmítnutí nic nestojí.
- **Slupka sítě** (`spolecne/`): Nastavení (zvuky, hudba, vibrace, Omezit pohyb, jazyk, obloha sever / rovník / jih s větou „Polohu nepotřebuju“, soukromí a reklama, titulky a licence), Jazyk (20, každý ve svém písmu, arabština RTL), Profil (přezdívka, obrázek 1 z 12, Přenést na jiný telefon, Načíst postup). **Další hry se nezobrazují**, dokud je v síti jen jedna appka (OBSAH 7). Varianty se liší jen vstupem do slupky.
- **Jazyky:** `lang` a `dir` na `<html>`, číslice 0–9, HUD v rozích přes `inset-inline`, scéna se nezrcadlí. Jména souhvězdí a světové strany na mapě (C) se kreslí v jazyce hráče systémovým písmem.
- **Výsledek na malém telefonu (A, C):** pod výškou okna 700 px je v listu jen jméno (zároveň rozbalení „víc“), pruh tieru a 2 tlačítka vedle sebe. Věta, čísla a dalekohled jsou pod rozbalením a mapa nebo souhvězdí mají nad listem aspoň 60 % výšky. Změřeno na 320 × 568: 65 % (cs), 68 % (ar, ja). Popisky mapy se nepřekrývají: kreslí se od aktuálního a nejvyššího a překrývající se vynechá (zobrazí se po klepnutí).
- **Ovládání:** herní tlačítka v pásu u spodního okraje 64 px (Dalekohled jako přepínač, Kde jsou?, Jen hvězdy, Počkat na jasno, Přeskočit u roje; výjimka Smaragdu 1.5.1), menu, HUD a karty 44 px.

---

## Varianta A · Okno do noci

- **Mapa obrazovek:** otevření = rovnou Tah na nebi (HUD: světlo vlevo, Menu vpravo; nahoře řádek „Dnešní noc“) → Výsledek jako list zespodu nad rozsvíceným souhvězdím (jméno, štítek tieru, věta, 3 čísla, řádek Dalekohled, Jasná noc, **Dobrou noc**) → Za světlo (list) → Dobrou noc (ztlumené nebe, „Příště: Mlhovina v Býku“). Mlhovina a Expozice nahradí tah ve stejné scéně, v pásu „Jen hvězdy“. Menu (list): Atlas, Nastavení, Profil, Jak hrát. Atlas = šablona Seznam (oddíly podle tierů, zavřené sbalené).
- **Proč:**
  1. Je to struktura prototypu, který Vojta hrál a „hrál se mu hezky“; první tah je 0 klepnutí od otevření, takže „chvilka do 60 s“ a „první tah do 10 s bez návodu“ mají největší rezervu.
  2. Jméno souhvězdí je odměna až po tahu (napětí „co to bude“), věta a čísla jsou na jednom listu, nic se nepřeklikává.
  3. Nejméně obrazovek a nejlevnější stavba: scéna + 3 listy + Atlas.
- **Co obětuje:** sbírka a „tvá obloha“ jsou schované v menu, takže hráč postup a „88 souhvězdí nad tebou“ vidí málo, a cíl H4 (sesbírat všechna) je méně cítit.
- **Náhled:** `navrhy/smer-a/` (tah, výsledek + ar + ja, za světlo, Dobrou noc, Mlhovina, Expozice, menu, atlas, obtížnost stupeň 4, překážky).

## Varianta B · Hvězdárna

- **Mapa obrazovek:** otevření = Úvod (šablona Hra · úvod): v rozích Profil a Nastavení, dole název, „Dnešní noc“, „7 nových hvězd · Orion, kousek 1 ze 3“, **Spojit hvězdy**, dlaždice Atlas (8 z 88) a Dalekohled, Jak hrát. Když rytmus nabídne mechaniku: „Dnes Mlhovina“ + **Rozhrnout prach** + „Jen hvězdy“. → Tah (HUD: jméno a kousek, Pauza) → Výsledek uprostřed (šablona Hra · výsledek: 3 čísla, Jasná noc, **Pokračovat**) → Dalekohled (Seznam, koupě úrovně jako hlavní akce, Dobrou noc) → zpět Úvod. Pauza: Pokračovat, Atlas, Nastavení, Odejít. Atlas = rozcestník 8 dlaždic tierů (jedno číslo „hotovo z“).
- **Proč:**
  1. Dodržuje šablonu Hra beze změn (úvod, pauza, výsledek) a mapu slupky z OBSAH 3 (Nastavení a Profil v rozích úvodu), takže má nejméně odchylek.
  2. Volba „mechanika, nebo jen hvězdy“ i novinky z křivky obtížnosti mají své místo před hrou, hráč ví, co ho čeká.
  3. Dalekohled a atlas jsou rovnocenné cíle na úvodu, vylepšování je vidět bez hledání.
- **Co obětuje:** jedno klepnutí navíc před každým tahem a úvod, který vypadá jako u každé jiné mobilní hry (riziko „šablona“, Apple 4.3, a proti VKUS „nechci překlikávat“).
- **Náhled:** `navrhy/smer-b/` (úvod, tah, výsledek + ar + ja, dalekohled, úvod s Mlhovinou, Mlhovina, pauza, atlas, úvod s novinkou, stupeň 4 dalekohled).

## Varianta C · Mapa tvé oblohy *(doporučuji)*

- **Mapa obrazovek:** otevření = rovnou Tah jako v A, v HUD vlevo **minimapa 56 px** (kde na tvém nebi teď jsi), jméno a kousek, vpravo Menu. → Výsledek **na mapě celé oblohy nad tebou** (kruh se zenitem uprostřed, hotová souhvězdí světlá, nový kousek Orionu zeleně, jména v jazyce hráče, světové strany) + nízký list: věta, 3 čísla, pruh tieru, Jasná noc, **Dobrou noc** → Mapa jako domov mezi návštěvami (světlo, pruhy tierů, Dalekohled, „Příště: Mlhovina v Býku, modrá skvrnka“). Mlhovina, Expozice, ranní Vyvolání a meteorický roj mají stejnou scénu s minimapou. Menu (list): Mapa a atlas, Nastavení, Profil, Jak hrát.
- **Proč:**
  1. Plní dvě Vojtova slova najednou: „souhvězdí odpovídá lokaci uživatele“ (H3) je vidět jako skutečné nebe nad ním a „musíme sesbírat všechna“ (H4) je vidět jako nebe, které se rozsvěcuje. Atlas není seznam, ale odměna každé návštěvy.
  2. Tah je pořád 0 klepnutí od otevření jako v A a mapa je přirozený domov pro novou křivku obtížnosti: hledání na větší ploše, mraky, příští mlhovina nebo roj se ukazují na místě, kde na nebi skutečně jsou.
  3. Je nejvíc odlišná od Void Bloom i od šablonovitých idle her (Apple 4.3) a mapa se dá použít ve snímcích obchodu (atlas x/88).
- **Co obětuje:** nejdražší stavba (projekce celé oblohy pro každou lokaci a čas, minimapa, popisky v 20 jazycích) a na 320 px je mapa malá, jména se musí řídit podle místa.
- **Náhled:** `navrhy/smer-c/` (tah s minimapou, výsledek na mapě + ar + ja, mapa, Mlhovina, Expozice, ranní vyvolání, menu, stupeň 3–4 hledání a dalekohled, meteorický roj).

---

## Křivka obtížnosti (ROZHODNUTI 18. 12.)

Začátek je lehký a obtížnost přibývá **po tierech**. **Tah má strop 30 s včetně hledání a překážek a na návštěvu připadá nejvýš 1 překážka** (kritik B2, bod 3). Tier 1 a cesta k tieru 2 (do 3. dne) jsou beze změny: stupeň 1 platí jen v tieru 1 a stupeň 2 nic nezpomaluje, protože hvězdy přibývají za nepřítomnosti. Pravidla zůstávají: nejde prohrát, tah 10–30 s, návštěva do 60 s, jedna ruka, „podrž prst“ jako náhrada, Omezit pohyb.

| Stupeň | Kdy | Co přibude | Překážky |
|---|---|---|---|
| 1 · Jasná noc | tier 1 (den 1–2) | celý kousek na displeji, čárkovaná cesta celou délkou, hvězdy do 4,5 mag | žádné |
| 2 · Bez vodítka | tier 2 (od ~3. dne) | čárkovaně jen úsek k další hvězdě; kousky do 7 hvězd i s návratem po čáře | letadla; Santa (20.–26. 12., od stupně 2) |
| 3 · Větší nebe | tier 3 | souhvězdí 1,5–2× větší než displej: posun tahem z prázdného nebe, přiblížení dvojím klepnutím (jedna ruka) nebo dvěma prsty; šipka u okraje „2 další“; Mlhovina na větší ploše | vláček satelitů (jen 1–2 h po soumraku a před svítáním, jako ve skutečnosti) |
| 4 · Dalekohled | tier 4–5 | slabé hvězdy 4,5–5,0 mag jsou vidět jen v kruhu dalekohledu: **přepínač** 64 px (klepnutí zapne, kruh 128 px jede za prstem tahu, druhé klepnutí vypne), atlas tierů 4–5 je chce; Expozice: mrak oblouk jen zpomalí | oblačnost |
| 5 · Tmavé nebe | tier 6–8 | drobná a jižní souhvězdí, hvězdy do 5,5 mag, bez vodítka, kombinace stupňů 3 a 4 | mlha a opar u obzoru |

**Překážky** (bez značek: jen „vláček satelitů“; realistické jako obloha, Santa je jediná sezónní nadsázka). Nikdy nezakryjí víc než 40 % kousku, na návštěvu je nejvýš jedna a tah se vejde do 30 s.

| Překážka | Co ztíží | Stupeň | Jak ji hráč obejde |
|---|---|---|---|
| Letadlo (bílý záblesk, červené a zelené světlo, přelet 15–30 s) | rozptýlí, na pár sekund zakryje hvězdu; tah ho nechytá | 2 | počká, nebo táhne dál, hvězda zůstane |
| Santa se soby (silueta jako letadlo, 1× za noc 20.–26. 12.) | jen sezónní nadsázka, **přiletí až po tahu** nad výsledkem, tah nikdy nepřeruší | 2, sezónně | klepnutí = zamávání a malý dárek (25 světla, 1× za rok), jinak odletí sám |
| Vláček satelitů (řada 20–40 slabých bodů, přelet 10–20 s) | rozptýlí: body vypadají jako hvězdy v řadě, tah je nechytá | 3 | počká, nebo táhne mimo řadu; tolerance 28 px chytá jen hvězdy kousku |
| Oblačnost (mraky plují přes část kousku, osvětlené zespodu) | zakryje hvězdy; **další hvězdu tahu nezakryje déle než 5 s** a zakrytou hvězdu **tah chytí podle polohy** | 4 | táhne dál podle paměti, počká pár sekund („Počkat na jasno“), nebo dalekohledem v mezeře |
| Mlha a opar u obzoru | sníží jas, hvězdy nad 3,5 mag zmizí mimo kruh dalekohledu | 5 | dalekohled (přepínač) |

**Jak se hráč o novém prvku dozví a jak to vypadá na 390 px (liší se podle varianty):**
- **A:** stupeň přijde sám s novým tierem. Při prvním výskytu řádek „**Nové:** …“ dole na nebi místo nápovědy a 3 s „duch prstu“, bez dialogu. Pás 64 px: **Dalekohled** (přepínač „zapnuto / vypnuto“) a **Kde jsou?** nebo **Počkat na jasno**. Náčrty `smer-a/obtiznost.html` a `smer-a/prekazky.html` (mraky a vláček satelitů).
- **B:** stupeň je vidět předem: další tier se otevírá na obrazovce Dalekohled a úvod před tahem ukáže hlášku „Nové od dnešní noci: pozorovací dalekohled…“ a u překážek „Dnes polojasno“. Hráč tedy ví, co ho čeká, a skok obtížnosti si načasuje koupí. Pás 64 px jen s Dalekohledem, Pauza 44 px v HUD. Náčrty `smer-b/uvod-novinka.html`, `smer-b/tah-dalekohled.html`.
- **C:** stupeň je místo na mapě: nový tier se rozsvítí jako oblast tvé oblohy, větší souhvězdí se hledá z mapy (minimapa ukazuje výřez, šipka zbytek) a mraky nebo opar jsou vidět na mapě dřív, než hráč začne. Při prvním výskytu „**Nové:** …“ jako v A. Pás 64 px s Dalekohledem. Náčrt `smer-c/hledani.html`.

**Odhad práce na křivce (ODHAD, platí pro všechny varianty; kritik B2, bod 1):**

| Kus | Dny vývojáře |
|---|---|
| Posun a přiblížení: kamera nad větší plochou, rozlišení „posun z prázdného nebe“ proti začátku tahu, dvojí klepnutí, šipka „Kde jsou?“ (v C výřez na minimapě) | 2 |
| Dalekohled: přepínač, kruh za prstem, slabé hvězdy jen v kruhu, atlas tierů 4–5 i se slabými hvězdami | 1,5 |
| Hvězdy do 6,5 mag: HR katalog (9 110 hvězd, Wikidata CC0, už ho krok 1 stahuje celý) místo dnešních 2 862 do 5,5 mag. V dnešním JSON by to bylo asi +150 KB → přes limit 300 KB (dnes 210 KB); s kompaktním zápisem 6 B na hvězdu asi +55 KB → asi 265–290 KB, těsně pod limitem. Do 7 mag chce jiný katalog mimo HR (Hipparcos je NC, ne; jiný zdroj musí ověřit vývojář dat), proto doporučuji 6,5. | 1–1,5 |
| 5 překážek: letadlo 0,5, Santa 0,5, vláček satelitů s výpočtem soumraku 0,5, mraky s pravidlem 5 s a chycením podle polohy 1, mlha 0,5 | 3 |
| Stupně a pravidla (strop 30 s, 1 překážka), „Nové: …“ ve 20 jazycích, testy, simulace tempa | 1,5–2 |
| **Celkem křivka** | **9–10** |

S rojem (3 dny) a mapou ve C (+2–3 dny) je to nad základem A asi 12–13 dní, C asi 14–16 dní.

**Odhad, jak křivka natáhne tempo atlasu (ODHAD, ověří simulace v kroku 2):**
- Dnes: 699 hvězd čar za 68–73 dní (STAV, simulace kroku 1), tedy asi 10 hvězd denně.
- Stupeň 4 přidá tierům 4–5 hvězdy do 5,0 mag a stupeň 5 tierům 6–8 hvězdy do 5,5 mag. V datech je mimo čáry 962 hvězd do 5,0 mag a 2 165 do 5,5 mag. Podíl podle počtu souhvězdí (tier 4–5: 13 z 88, tier 6–8: 51 z 88, ne podle plochy): asi +140 a +1 260 hvězd, celkem asi **2 100 hvězd → 6–8 měsíců** při stejném přírůstku.
- Hledání, překážky a dalekohled počet hvězd nemění, jen prodlouží tah o 5–10 s. Protože tah má strop 7 hvězd, vynechaná návštěva se neztratí jinak než dnes.
- Na 9–15 měsíců to samo nestačí. Doplní to parametr z návrhu 3 (např. strop rychlosti dalekohledu 1,5 místo 2,0 hvězdy za hodinu, asi −20 % hvězd denně → **asi 8–11 měsíců**). Rozhodne vedoucí po simulaci.

## Meteorický roj (bonus, ROZHODNUTI 18. 12.)

- **Kdy:** podle skutečného kalendáře hlavních rojů (Kvadrantidy začátkem ledna, Lyridy v dubnu, Éta Akvaridy v květnu, Jižní Delta Akvaridy v červenci, Perseidy v srpnu, Orionidy v říjnu, Leonidy v listopadu, Geminidy v prosinci). Aktivní ±2 dny kolem maxima, jen když je radiant nad obzorem hráče. Asi 8 událostí za rok po 1–3 návštěvách. Na jižní polokouli podle viditelnosti (Éta Akvaridy silnější).
- **Jak se dozví:** řádek „Dnešní noc“: „Dnes v noci Geminidy“. Ve C je radiant vidět i na mapě. Žádná notifikace (ZADANI).
- **Co dělá:** po hlavním tahu (nikdy místo něj) **15 s bonus, jen když tah skončil do 30 s**, takže se návštěva vejde do 60 s. V pásu je „Přeskočit“ (64 px). Meteory se objevují **kdekoli v dolních 2/3**, stopa jen míří od radiantu ve správném souhvězdí (realisticky). Hráč na ně klepá, než zhasnou (stopa svítí ≥ 1,5 s, H2). Nejde prohrát, s Omezit pohyb se stopy jen rozsvítí.
- **Co dostane:** 10 světla za meteor (nejvýš 8, tedy 80) a záznam roje v atlasu („Geminidy 2027 · 6 z 8“). Ekonomiku tieru 2 to neovlivní, roje jsou až od stupně 2.
- **390 px a 64 px:** cíl každého meteoru má 64 px, všechny cíle v dolních 2/3, HUD jako u tahu. Náčrt `smer-c/roj.html`.
- **Odhad práce:** kalendář rojů a radianty (fakta z kalendáře IMO, licenci ověří vývojář dat) 0,5 dne; scéna, stopy, klepání, odměna a přeskočení 1–1,5 dne; texty 8 jmen × 20 jazyků s kontrolou 0,5 dne; testy (datum × lokalita × radiant nad obzorem) 0,5 dne. **Celkem asi 3 dny vývojáře.**
- **Doporučení: v1, v malé podobě** (8 rojů, jen klepání, odměna světlo a záznam v atlasu). Je levný, nemění mechaniky ani ekonomiku a dává důvod vrátit se v konkrétní noc (cíl D1/D7 bez notifikací). Kdyby kontrolní bod spotřeby po kroku 1 ukázal přetažení, je to první kandidát k odsunutí do v1.1 spolu s Meteorickou mechanikou kreslení z předávky.

## Potřeby dat (pro vývojáře dat, nic jsem nestahovala)

1. **Mléčná dráha:** v `~/kod/mirasky` není. Potřeba mapa jasu Mléčné dráhy (celá obloha, nízké rozlišení stačí) s licencí, která dovolí komerční použití; licenci zdroje ověří vývojář dat. Bez ní náčrty Mléčnou dráhu nekreslí (žádná stylizace).
2. **Barvy hvězd:** B−V v datech je (`hvezdy.bv`, Wikidata), náčrty ho používají. 5 hvězd čar nemá jasnost (STAV), B−V u části pozadí chybí → výchozí barva Slunce.
3. **Slabé hvězdy pro dalekohled:** data jdou do 5,5 mag. Realistický pohled dalekohledem (stupně 4–5) chce hvězdy do 6,5–7 mag aspoň v okolí souhvězdí (asi 15–40 tisíc hvězd, velikost dat proti limitu 300 KB ověřit).
4. **Soumrak a atmosféra:** výška Slunce se spočítá vzorcem (bez dat); soumrak mění barvu nebe a viditelnost vláčku satelitů.
5. **Kalendář rojů:** 8 hlavních rojů (maximum, aktivita, radiant RA/Dec, ZHR).

## Odchylky od Smaragdu 1.6 (návrhy pro správce DS; Smaragd jsem neměnila)

Zúženo podle kritika B2 (bod 5). Čísla zůstávají kvůli dohledatelnosti.

| ID | Co | Proč | Varianta |
|---|---|---|---|
| O-mirasky-1 | **Paleta scény** mimo tokeny: `--mir-nebe` #06080D, `--mir-nebe-obzor` #0B1220, `--mir-mapa` #0C1426, `--mir-mlhovina` #5F8CFF, `--mir-prach` #261E28, `--mir-mrak` #16161C a barvy hvězd spočítané z B−V. Jen v canvasu a pod ním. | `--noc` (#121A2A) je na OLED v posteli moc světlá (ZVUK-ANIMACE 3.2) a realistická obloha (ROZHODNUTI 18. 12.) potřebuje skutečné barvy hvězd. README dovoluje scéně vlastní svět, ale K1 hlídá hex, proto zápis. | všechny |
| O-mirasky-2 | **Bez úvodní obrazovky**: appka se otevře rovnou ve scéně, „Jak hrát“ je v menu. | Šablona Hra chce úvod s „Hrát“; ZADANI chce první tah do 10 s bez návodu a odměnu do 60 s. | A, C |
| O-mirasky-4 | **Výsledek bez rekordu a „Hrát znovu“**: 3 čísla (spojeno, přesný tah, světlo) a „Dobrou noc“. | Idle návštěva končí, neopakuje se; rekord nedává smysl. | všechny |
| O-mirasky-5 | **List zespodu nad scénou bez zatemnění** (`.list-pozadi.nad-scenou`); pod 700 px výšky list jen se jménem, pruhem a 2 tlačítky, scéna nad ním ≥ 60 %. | Rozsvícené souhvězdí nebo mapa je hlavní odměna; po úpravě bodu 2 je vidět i na 320 × 568 (65–68 %). | A, C |
| O-mirasky-6 | **Nové ikony** `menu`, `profil`, `hvezda` (`navrhy/spolecne/ikony-navrh.svg`, mřížka 24, tah 2). Dalekohled a Mapa jsou textem. | Smaragd nemá menu, profil ani hvězdu; `svetlo` je žárovka Domova. | všechny |
| O-mirasky-7 | **Minimapa 56 px v HUD** (údaj i ovládání, dotyk 56 ≥ 44). Text na nebi je `.napoveda`, ne odchylka. | Smaragd nemá prvek „kde jsem na scéně“. | C |

Nejsou odchylkami (kritik B2): O-mirasky-3 (Jasná noc = `.tlacitko` a pod ním slabý řádek), O-mirasky-8 (pás 64 px kryje výjimka 1.5.1), O-mirasky-9 (dlaždice na úvodu B jsou existující `.dlazdice`, jde jen o obsah šablony).

## Doporučení designéra

**C · Mapa tvé oblohy.** Tah je od otevření stejně rychlý jako v A, a přitom má sbírka všech 88 a „tvoje obloha“ (H3, H4) na obrazovce skutečné místo. Mapa je také nejpřirozenější domov pro novou křivku obtížnosti (hledání na větší ploše, mraky, roj). Když bude stavba drahá, záloha je A (stejný tah a listy, mapa až v1.1 místo seznamu atlasu). B nedoporučuji kvůli klepnutí navíc před každým tahem a šablonovitému úvodu.

**Námitky k vlastnímu doporučení (pro kritika a Vojtu):**
1. C je nejdražší: projekce celé oblohy pro každé pásmo a čas, minimapa a popisky ve 20 jazycích. Odhaduju +2–3 dny proti A. Ověřit na kontrolním bodu spotřeby po kroku 1.
2. Mapa na 320 × 568 je malá (R asi 115 px): popisky jen hotových a aktuálního souhvězdí, ostatní bez textu. Musí to projít kontrolou 20 jazyků bez přetečení.
3. Text v canvasu nemá `lang`: japonská a čínská jména se kreslí písmem systému a hrozí cizí tvary znaků (Smaragd 1.6, Windows a CJK). Ověřit ve snímcích N5.
4. Stupeň 3 chce přiblížení. Jednou rukou jde jen dvojí klepnutí. Posun z prázdného nebe se může plést se začátkem tahu u hvězdy na okraji tolerance. Ověřit v kroku 0 (Vojta a Anička).
5. Strop tahu 30 s, nejvýš 1 překážka a mrak nejdéle 5 s nad další hvězdou drží návštěvu v 60 s jen na papíře: 30 s tah + asi 8 s výsledek + 15 s roj = 53 s. Musí to potvrdit simulace a krok 0.
6. Odhad tempa 6–8 měsíců (s parametrem 8–11) je hrubý: podíly podle počtu souhvězdí, ne podle plochy. Pokud se v kroku 2 ukáže pod 9 měsíců, přidat hvězdy do 6 mag v tierech 6–8 (potřeba dat 3).
7. Santa je jediná nadsázka na jinak realistickém nebi. Pokud by rušil, zůstane jen v prosinci a jen jako přelet bez dárku.

## Úpravy po B2 (designér, 18. 12.)
1. Odhad dní křivky obtížnosti: oddíl „Odhad práce na křivce“ (9–10 dní) a zpráva pro Vojtu nahoře.
2. Výsledek A a C pod 700 px: jméno, pruh, 2 tlačítka, zbytek rozbalením. Mapa nebo souhvězdí nad listem 65 % (cs) a 68 % (ar, ja) na 320 × 568, popisky mapy bez překryvu. Ověřeno v prohlížeči (iframe 320 × 568 a 390 × 844).
3. Tah nejvýš 30 s včetně hledání a překážek, nejvýš 1 překážka na návštěvu.
4. Mrak nezakryje další hvězdu tahu déle než 5 s, zakrytou hvězdu tah chytí podle polohy.
5. Roj 15 s, jen když tah skončil do 30 s, jde přeskočit (v náčrtu „Přeskočit“).
6. Dalekohled je přepínač, kruh jede za prstem tahu (náčrty A, B, C).
7. Škrtnuto obejití „jiný kousek“ a „kousek výš nad obzorem“.
8. Santa přiletí až po tahu.
9. Meteory se objevují kdekoli v dolních 2/3, stopa míří od radiantu, cíle 64 px.
Odchylky zúžené na O-1, O-2, O-4, O-5, O-6 (menu, profil, hvezda), O-7 (minimapa).

## Recenze (B2)
| Varianta | Nálezy 3–4 | Nálezy 2 | Poznámka |
|---|---|---|---|
| A | | | čeká na recenzenta |
| B | | | čeká na recenzenta |
| C | | | čeká na recenzenta |

## Kritik (B2)
18. 12. 2026 · náčrty ověřené v prohlížeči, všech 38 stránek v iframe 390 × 844 a 320 × 568 (včetně ar RTL a ja: `lang` a `dir` sedí, přetečení do šířky žádné).
1. **Varianty a cena:** C = A (tah 0 klepnutí, stejné listy) + mapa jako domov a minimapa; strukturně jiná je jen B. Vojta tedy volí hlavně „úvod ano/ne“ a „atlas seznam/mapa“. Cena není celá: oceněné je jen C +2–3 dny a roj 3 dny, ale křivka obtížnosti (posun a přiblížení, dalekohled, 5 překážek, hvězdy do 6,5–7 mag proti limitu 300 KB) je ve všech variantách a je nejdražší kus. Úprava: odhad dní křivky do SMER před zprávou Vojtovi.
2. **C na 320 × 568 schová odměnu:** list výsledku začíná asi 135 px od vrchu a zakryje mapu i zelený Orion (A na 320 totéž); popisky mapy se na 320 překrývají (Býk, Blíženci, Vozka, Perseus). Když odměna C na malém telefonu není vidět, pak neplatí důvod 1 pro C ani O-mirasky-5. Úprava: pod výškou 700 px list jen se jménem, pruhem a 2 tlačítky (věta a čísla rozbalením), mapa aspoň 60 % výšky; ověřit snímkem 320 × 568 ve 20 jazycích.
3. **60 s ve stupních 4–5 neobstojí:** tah 30 s + hledání 5–10 s + mraky 5–15 s + výsledek asi 8 s = 48–63 s, s rojem (20 s) 68–83 s. Pak se „chvilka“ rozbije právě věrným hráčům. Úprava: tah má strop 30 s včetně hledání a překážek, nejvýš 1 překážka na návštěvu, mrak nezakryje další hvězdu tahu déle než 5 s (zakrytou hvězdu tah chytí podle polohy), roj se vejde do 60 s (15 s, jen když tah skončil do 30 s) a jde přeskočit.
4. **Férovost:** letadlo a vláček satelitů jsou férové (tah je nechytá, hvězda zůstane). Neférové: dalekohled „podrž tlačítko“ a zároveň jeden nepřerušený tah jednou rukou nejde (palec buď drží, nebo kreslí) a mlha ve stupni 5 bez něj skryje většinu kousku → dalekohled přepínačem (klepnutí zapne, kruh jede za prstem tahu). „Jiný kousek“ a „kousek výš nad obzorem“ v A a C nemají kde vybrat → škrtnout. Santa „klepni = zamávej“ uprostřed tahu tah přeruší → až po tahu. Náčrt roje má cíle 44 px (kruh r 22) a jeden v horní třetině, SMER slibuje 64 px v dolních 2/3 → meteory smí začínat kdekoli, stopa jen míří od radiantu.
5. **Odchylky:** nutné O-1 (scéna), O-2 (první tah do 10 s), O-4 (idle bez rekordu), O-6 jen `menu`, `profil`, `hvezda` (Dalekohled a Mapa stačí textem), O-7 jen minimapa (text na nebi je `.napoveda`). Existujícími prvky: O-3 (`.tlacitko` a pod ním řádek slabým textem), O-8 (pás už kryje výjimka 1.5.1, není to odchylka), O-9 (`.dlazdice` existují, jde jen o obsah šablony). O-5 až po úpravě bodu 2.
6. **Zpráva pro Vojtu:** v SMER.md krátká zpráva chybí, dokument je na mobil dlouhý a cenu křivky nezmíní. Návrh zprávy předán vedoucí.
**Komu ublíží:** A hráči po měsíci (sbírka schovaná v menu, H4 slabé); B každému hned první večer (klepnutí navíc před každým tahem, šablonovitý úvod, riziko 4.3); C hráči na 320 px (bod 2) a rozpočtu (nejdražší, popisky ve 20 jazycích).
**Verdikt: pustit s úpravou.** Vybrala bych C, ale až s body 2–4 zapracovanými v náčrtech a s oceněnou křivkou; záloha A s mapou ve v1.1 platí.

## Doporučení vedoucí
C, s roj ve v1 v malé podobě; záloha A s mapou ve v1.1.

## Vojta vybral (18. 12. 11:34)
C · Mapa tvé oblohy („Jdeme variantou C“). Zápis v ROZHODNUTI.md, B2.
