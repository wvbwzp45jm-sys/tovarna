# Tereza A, průchod 12 hráčů (D3, sestavení c2cf164)

Persona: 34, Brno, cs, iPhone 390, v posteli před spaním, zvuk vypnutý, čte zběžně. Vestavěný prohlížeč, 390×768, `?lang=cs`, release na 18807. Karta nebyla skrytá. Posun času +16 h a +24 h přes `meta.ladeni.posunH`. Tahy myší a syntetické, ne prstem.

Upozornění k části A: při čtení oddílu „Jak testovat“ se mi omylem vypsaly i tabulky O01 až O54. Průchod naslepo u obrazovek proto není úplně čistý.

## A. Průběh

1. Start (~5 s): rovnou obloha, „Veď prst od hvězdy ke hvězdě“, zelená hvězda. Jasné hned. Souhlas ani nabídka nic.
2. Kasiopeja na čtyři tahy, „Hotovo“, ★★★, +100 světla. Potěšilo.
3. Karta: foto, příběh, „Jak ho najít“. Přečetla jen kousek.
4. „Kam teď?“, Vozka kousek 1 ze 2 (bez textu, bez zelené hvězdy, přesto pochopitelné). Po tahu „Kousek je zmapovaný“, Dobrou noc.
5. Tažení výsledku nahoru: dostupné, ukáže podrobnosti a „Obloha počká“.
6. 2. návštěva (+16 h): „Vítej zpátky. Mezitím přibyly 3 kousky.“, Vozka dokončena, Beran. Minimapa. Žádný souhlas (web).
7. Dnešní noc: srozumitelná (Orion, Vozka, Býk, Měsíc, Ursidy). Oblohy: čtyřikrát „Cenu teď nejde načíst“, „(IAU)“ jí nic neříká. Ukázka Kallistó (19 hvězd) je na ni před spaním dlouhá, vrátila se přes Zpět.
8. 3. návštěva (+24 h): Rychlý kvíz 3/3, +20 světla. „Za pár dní: Vozka, Kasiopeja a Beran.“ nepochopila (co bude za pár dní?). Perseus kousek 1.

**Místo zmatení:** „Za pár dní: …“ po kvízu; „bez světla“ v záhlaví ukázky; nápověda „Tažením nahoru: … Dobrou noc“, když Dobrou noc je vidět rovnou.
**Skončila by:** dobrovolně po 2 až 3 kouscích (Dobrou noc). Nevzdala to.
**Vrátila by se:** ano. Žádný odpočet, trest ani nabídka přes obrazovku.

## B. Podle soupisu

Atrapa na 18907 (souhlas, reklama, nákupy, upozornění, připravené stavy), release na 18807 (první průchod, vývojářské menu). Šířky 320 až 1024 px a 844×390, jazyky podle potřeby. Pro O10 a S28 jsem na stejných portech dočasně servírovala kopie ve scratchpadu s odebraným souborem. Stavy po 215 položkách jsou v tereza-a.json.

Poctivě k metodě: tahy a dva prsty jsou syntetické, offline a skrytí karty simulované, stavy připravené úpravou uložení. Prázdná obloha, kterou jsem občas viděla pár vteřin po spuštění tahu z mapy, zmizela po snímku obrazovky; beru ji jako vlastnost skryté kresby v prohlížeči a mezi chyby ji nedávám.

## Chyby (rozpor se soupisem nebo textem hry)

| Položka | Co se stalo | Jak zopakovat | Závažnost | Důkaz |
|---|---|---|---|---|
| O14, S44, S49 | Dlouhý kredit fotky (nedělitelný řetězec) vyčnívá z karty; při 160 % se celá karta posouvá do stran | cs 390 px 100 %: karta Rajka (341 > 308 px). 320/390 px a 160 %: Rajka, Mikroskop, Jižní trojúhelník; v de a ru i další | vážná (při 100 % drobná) | snimky/tereza-a/karta-rajka-390-100-kredit-pres-ramecek.jpg |
| S51 | Na šířku se kousek zarámuje maličký (celý Perseus asi 30×90 px, hvězdy 6 až 30 px od sebe), tahat se to skoro nedá | 844×390, otevřít hru s rozehraným Perseem; dvakrát stejně | vážná | snimky/tereza-a/na-sirku-844x390-maly-kousek.jpg |
| S22, F85 | Zen slibuje "Po tahu bez hvězdiček a čísel", ale ve výsledku zůstává "Dnes nad tebou · 4 z 8", "50 % · +1" a "dnes ještě 3×" | Nastavení, Zen, dokončit kousek, vytáhnout výsledek | drobná, jednou | text výsledku |
| S44, S49 | Nadpis se láme uprostřed slova | 320 px a 160 %: de "Griechische Mythen I"; ru "Конфиденциальность" (i 390 px) | drobná | měření šířek všech obrazovek |
| S06 | Po obnovení stránky spojená část kousku zůstane; SOUPIS píše, že rozdělaný začne znovu (chování je lepší, opravit spíš soupis) | spojit 2 hvězdy, obnovit | drobná (soupis) | "Pokračuj od Mahasim. Nikam to nespěchá." |
| F54 | #13 | | drobná | |
| F75 | Po "Kopírovat kód" jsem neviděla žádné potvrzení | Profil, Přenést, Kopírovat kód | drobná, jednou | schránku jsem neověřila |

Podle závažnosti: blokuje 0, vážná 2, drobná 5 (z toho #13 už známá a S06 jen soupis).

## Záměr nebo vzhled (názor persony)

- "Za pár dní: Vozka, Kasiopeja a Beran." po kvízu: nevím, co za pár dní bude.
- Pod výsledkem je "★★★ · +120 světla", i když totéž ukazují dlaždice nad tím.
- "Tažením nahoru: podrobnosti, sdílení, Dobrou noc" i ve chvíli, kdy Dobrou noc vidím.
- "Platí, když polohu vypneš nebo nepovolíš." pod přepínačem polohy se čte jako hádanka.
- Prázdný zásobník: tlačítko "Zmapovat: Perseus" vypadá aktivně, teprve po klepnutí řekne, že je to za 45 minut.
- "bez světla" v záhlaví ukázky a "(IAU)" u oblohy nic neříkají.
- de 320 px a 160 %: šipka u "Sternbilder" v menu spadne na druhý řádek.
- 840 a 1024 px: boční list výsledku je ze dvou třetin prázdný.
- Po 88/88 je mapa zahlcená jmény.
- Chybový blok při nenačtených datech: nad ním dál stojí "Načítám oblohu".

## Ověření oprav

| Číslo | Výsledek | Důkaz |
|---|---|---|
| 1 | drží | po "Stačí" zůstalo meta.rozdelane |
| 2 | drží | změna šířky hotová souhvězdí nesmazala |
| 6 | drží | z ukázky vede Zpět na výchozí oblohu |
| 16 | drží | 840 px: menu a profil klikatelné |
| 23 | drží | id: "8 j", ne "8 h" |
| 24 | drží | po vypnutí polohy se vrátila ruční jižní volba |
| 25 | drží | release bez data.json v id: jen indonéská věta bez výpisu (výpis má jen atrapa) |
| 26 | drží | en 390 a id 412 px při 160 %: "piece 2 of 2", "Seluruh garis · tanpa cahaya" celé |
| 27 | drží | stejnou větu dvakrát jsem pod výsledkem neviděla |
| 28 | drží | od 600 px stojí "Klepni na nadpis: ..." |
| 29 | drží | id všude "bagian" |
| 30 | drží | "Selesai" 3 ze 3 po změně polokoule, čísla po Jasné noci sedí, "mulai hari ke-4" jednou |
| 31, 32, 33 | otázka | jen číslo |
| 34 | drží | de "Sti": Stier a Grabstichel, žádné české tvary |
| 35 | drží | snímek noci "8 h" a "8 h 0 min" |
| 36 | drží | získané hvězdy oranžové |
| 37 | drží | text po ruční volbě sedí ("50°", ne "50,1°") |
| 38 | drží | de 430 px 160 %: "Ganzer Umriss · ohne Licht" celé |
| 39 | drží zčásti | čísla sedí (+160 a +160), řádek "Jasná noc · +80 světla navíc" je ale na spodní hraně listu pod tlačítky, napůl čitelný (snimky/tereza-a/jasna-noc-radek-pod-tlacitky.jpg) |
| 40 | drží zčásti | "2 Spieltage", statistiky v de bez češtiny, šipka v menu nepřesahuje; prázdný filtr "Rozdělaná" a rámeček M 56 nešlo ověřit |
| 41 | drží | 200 %, 360 px: štítek je pod nadpisem |
| 42 | drží | hi "इन्डस", ar "5 أشكال", hi Soukromí má "।" |
| 43 | drží | ja 320 px 160 %: nadpis mapy vodorovně |
| 44 | drží | 200 % a 360 px: v záhlaví žádné "Mira…" (šipku "ほか" jsem nezkoušela) |
| 45 | drží | ja: "M 24 恒星雲" |
| 46 | otázka | jen číslo |

Neověřeno z oprav: 3 až 5, 7 až 12, 17 až 22 (D1 jsem brala jen namátkou; 11 a 17 s poznámkou "ověřit v D3" jsem nezkoušela).

## Co jsem neověřila

18 položek "jen telefon". Dál S05 (skrytí na 20 minut), S43 (systémové omezení pohybu), S42 a F81 (účinek omezení pohybu), F60 (vrstva Messierů na mapě), F75 (schránka).

## Kde by persona skončila

Dobrovolně po 2 až 3 kouscích přes Dobrou noc. V posteli na výšku nic z chyb ji nezastaví; nejspíš by ji odradilo jen otočení telefonu na bok. Vrátila by se.
