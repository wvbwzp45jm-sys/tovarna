> **Stav 18. 12. večer:** Vojta schválil jen D28 (Vzdušný) a ten vyšel jako Smaragd 1.8. D24–D27 (s úpravami kritika níž) zůstávají návrhem a přejdou do 1.9.

# Návrh · Smaragd 1.8 · z revize 18. 12. 2026

Správce DS (relace Design systém), 18. 12. 2026. Stav: **návrh pro kritika, potom k OK Vojty. Nic se nemění** (CLAUDE.md Minie, pravidlo 12). Soubory Smaragdu jsem neměnila.
Podklad: revize `revize-2026-12-18.html` (zdroj `revize-2026-12-18.src.html`, snímky `revize-2026-12-18/`). Ostrý Domov `127.0.0.1:8765` jsem měřila na 390, 720 a 1280 px, světle i tmavě, Přehled a Úkoly i v `dir="rtl" lang="ar"`. Použila jsem kontrolu továrny `kontroly/prohlizec.js` a vlastní kontrolu podle katalogu impeccable.style/slop. Výchozí verze je Smaragd 1.7.

## Pro Vojtu (5 řádků)

> Revize Smaragdu a Domova: řemeslo drží (kontrast, dotyk, písmo, nic nepřetéká), slabiny jsou v rozložení a obsahu.
> 1. **Zprava doleva:** čísla a český text se v arabštině přeházejí („Kč 550“). Oprava: pravidlo `dir="auto"` a třída `.cislo`.
> 2. **Zaoblení:** sjednotit na škálu (+ 4 px a „pilulka“), zmizí 8 ručních hodnot.
> 3. **Počítač:** list zespodu se od 840 px změní v boční list vpravo a Přehled na širokém okně dostane větší dlaždice a třetí sloupec.
> 4. Domov: 9 úprav (Soutěže v liště, zkrácené úkoly, Nákupy bez zbytečných karet…), udělá je relace Domov.

---

## D24 · Izolace směru textu (oprava 1.6)

**Problém (závažnost 3).** V `dir="rtl"` se český obsah přeskládá. Dlaždice Soutěže ukáže „Kč 550“, nadpis dne ukáže „.Zítra · so 19. 12“ a řádek úkolu „.Koťata › … · 11. 12“. Příčina: `550 Kč` s U+202F je pro bidi EN + CS + L. V RTL odstavci se úzká mezera rozhodne podle okolí a číslo přeskočí za jednotku. U úkolů a nadpisů je základní směr odstavce RTL, ale obsah je latinkou.

**Ověřeno v náhledu (vložené styly v ostrém Domově, 390 px, RTL):**
- `dir="auto"` na nadpisu dne opraví „Zítra · so 19. 12.“.
- Plošné `unicode-bidi: plaintext` na `.radek > span`, `.vpravo`, `.stitek` a `.slabe` je **špatně**: rozdělí datum od textu („· 11. 12.Koťata“). Proto ho nenavrhuji.
- Řádky úkolů po překreslení ztratí vložené `dir`, takže oprava musí být ve vykreslování appky. Ověří relace Domov.

**Návrh:**

```css
/* komponenty.css, blok Základ (1.8, D24): číslo s jednotkou je jeden nedělitelný celek zleva doprava
   (i v RTL; arabské číslice dodá Intl.NumberFormat a písmo). */
.cislo { direction: ltr; unicode-bidi: isolate; white-space: nowrap; }
```

README, oddíl Jazyky (1.6), nové pravidlo: *Text, který nepíše rozhraní (názvy úkolů, položky, jména, poznámky, data z Připomínek), dostane `dir="auto"` na nejbližším prvku, který ho celý obaluje: na celém textu řádku včetně slabého data, ne na jednotlivých kouscích. Částka, teplota a procenta jsou `.cislo`. Plošné `unicode-bidi: plaintext` nepoužívat.*

## D25 · Škála zaoblení

**Problém (závažnost 2, Impeccable „Radius outside DESIGN.md“).** Škála je 8/12/16/24, ale `komponenty.css` píše ručně 3, 4, 5, 6, 7, 9, 11, 15 a 18 px.

| Kde | Teď | 1.8 |
|---|---|---|
| `.ukol input` | 7 px | `--zaobleni-s` (8) |
| `.osoba.oba`, `.odznak`, `.spinac input` | 11 / 9 / 15 px (polovina výšky) | `--zaobleni-plne` |
| `.pruh .stopa` a výplň, `.md code`, `.kostra` | 4 / 5 / 6 px | `--zaobleni-xs` (4) |
| `.list::before` (úchyt) | 3 px | `--zaobleni-plne` |
| `.bublina` | 18 px + roh 6 | `--zaobleni-xl` (24) + roh `--zaobleni-xs` |

```css
/* tokeny.css (1.8, D25) */
--zaobleni-xs: 4px;      /* pruhy, kód, kostra */
--zaobleni-plne: 999px;  /* pilulky: štítek osoby „oba“, odznak, vypínač, úchyt listu */
```

Vzhled se změní jen nepatrně (zaškrtávátko 7 → 8 px, bublina 18 → 24 px). Před OK ukážu náhled před a po.

## D26 · Přehled na široké obrazovce (≥ 1200 px)

**Problém (závažnost 2).** Na 1280 px zabírá Přehled horní třetinu, má 6 stejných dlaždic 160 × 60 a pod nimi prázdno (Impeccable „Identical card grids“). Šablona Přehled (1.3) říká, co ustupuje na úzké obrazovce, ale ne, co přibývá na široké.

**Návrh (pravidlo šablony, komponenta se nemění):**
- Od 1200 px je Přehled ve **třech sloupcích**: Dnes, Čeká a třetí sloupec s jednou kartou souhrnu (Soutěže nebo Rutiny podle toho, kde je stav „pozor“; jinak Soutěže).
- `.dlazdice` v Přehledu od 1200 px: `grid-template-columns: repeat(auto-fill, minmax(200px, 1fr))` a `min-height: 88px`. Číslo zůstává jedno (pravidlo 1.3).
- Pod 1200 px beze změny.

Náhled ukážu po kritikovi. Měřit budu výšku obsahu proti výšce okna, cílem je aspoň 60 % prvního okna.

## D27 · Boční list od 840 px

**Problém (závažnost 2).** Od 840 px vyjede `.list` 560 px zespodu doprostřed okna (1280: x 360–920). Na počítači to působí jako telefon. Android (Adapt layout, kanonická rozložení) a M3 (side sheets) na velkých šířkách mění spodní list na boční.

```css
/* komponenty.css, blok List zespodu (1.8, D27). Do 839 px platí 1.7 (D23). */
@media (min-width: 840px) {
  .list-pozadi { align-items: stretch; justify-content: flex-end; padding: 0; }
  .list { max-width: 400px; max-height: none; height: 100%; border-radius: 0; border-start-start-radius: var(--zaobleni-xl); border-end-start-radius: var(--zaobleni-xl); }
  .list::before { display: none; } /* úchyt jen u listu zespodu */
}
```

V RTL je list vlevo, protože `flex-end` a logické rohy se zrcadlí samy. Animace vyjetí na široké obrazovce: zprava místo zespodu. Zavírání (Zavřít, Esc, klepnutí vedle) se nemění.

## Co neměním (a proč)

- **`.oddil` verzálkami** (Impeccable „Kicker above heading“, „All-caps“): je to štítek oddílu, ne nadtitulek. Pro písma bez latinky platí výjimka 1.6 (D16). Nechávám.
- **Papír Dokumentů `#EEE9E0`** (Impeccable „Cream / beige palette“): je to záměr a jediné místo. README doplní větu „papír jen pro dokumenty a tisk, ne pro rozhraní appek“.
- **Rozmazaná lišta:** jediný skleněný prvek, ne „sklo všude“.
- **Hustota:** volbu kompaktní a pohodlné hustoty nezavádím. Hustotu řeší zkracování (`.na-dva-radky`) a méně karet.

## Otevřené pro kritika

1. D24: stačí pravidlo a `.cislo`, nebo dát `dir="auto"` rovnou do komponent (`.radek > :first-child`, `.ukol > span`)? Ve vloženém náhledu se zachovaly jen nadpisy, protože appka obsah překreslila.
2. D26: má být třetí sloupec v šabloně, nebo jen volba appky?

## Úpravy po kritikovi (18. 12.)

- **D24 · přijmout s úpravou.** `.cislo` nepřidávat jako nové pravidlo, jen připsat do existujícího selektoru `.mono, .cislice b` (komponenty.css ř. 33). Komentář o arabských číslicích opravit podle D19 (číslice `latn`). `dir="auto"` dát do komponent jako výchozí (`.ukol > span`, `.radek > :first-child`), protože v překreslované appce se ruční atribut ztratí. Skutečný dopad je ve hrách a Hvězdárně, Domov RTL neukazuje; ověřit ve hře v `ar`.
- **D25 · přijmout s úpravou.** Bublina zůstává `--zaobleni-l` (16), ne 24. Do tabulky doplnit `.prepinac button` (`calc(--zaobleni-m − 3px)`, soustředné rohy) jako výjimku. Před zavedením projít ruční zaoblení v app.css Domova a v hrách.
- **D26 · vráceno k přepracování.** Přehled používá `.dlazdice.male`, ne `.dlazdice`; třetí sloupec Rutiny odporuje šabloně Přehled; hranice 1200 px je mimo třídy 600/840. Nová verze: na široké víc položek v Dnes a Čeká (5 místo 3), dlaždice beze změny. Případně jako pravidlo šablony, ne volba appky.
- **D27 · přijmout s úpravou.** Boční list od 840 px v počátečním sloupci (vpravo od panelu), ne u pravého okraje, ať 839 a 840 px neskáčou na opačné strany. Doplnit animaci s `prefers-reduced-motion`, `env(safe-area-inset-top)` a ověřit `.akce-dole`. Snímky 839/840 a RTL před OK. Věta k D23: 1.7 řešila jen střední šířku, široká se ukázala až při revizi.

## D28 · Vzdušný Domov · SCHVÁLENO a zavedeno v 1.8 (18. 12.) (Vojta 18. 12.: „moc nahňácaný… velké karty, větší spacingy“)

Zkouška jako vrstva `navrhy-ds/vzdusny/vzdusny.css` nad tokeny a komponentami. Komponenty se nemění, jen rozestupy:

| Co | Teď | Vzdušný |
|---|---|---|
| okraj obrazovky 390 / 600 / 840 | 12 / 24 / 32 | 16 / 32 / 48 |
| mezera mezi kartami | 12 / 16 / 24 | 16 / 24 / 32 |
| vnitřek karty | 16 | 24 |
| zaoblení karty | 16 | 20 |
| nadpis karty | 17 | 19 |
| řádek a úkol | 44 | 52 |
| hlavička obrazovky nahoře | 16 | 32 |
| dlaždice Přehledu | malé, ~56 px | karty 100 px, 3 v řadě |

Ověřeno v živém Domově na 390 px (Přehled, Úkoly, Nákupy): kontrola Továrny zelená, nic nepřetéká, dlaždice bez ořezu. Cena: na první obrazovku se vejde zhruba o čtvrtinu méně; Přehled se stále vejde celý. Snímky `vzdusny/*-ted.jpg` a `*-vzdusny.jpg`.
Další krok po OK: kritik, pak zapsat jako Smaragd 1.8 (tokeny, ne vrstva) a ověřit 720/1280 a tmavý.
