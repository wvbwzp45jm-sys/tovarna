# Smaragd 2.5: společné obrazovky her a appek (návrh)

**Stav: VYDÁNO 24. 12. 2026.** Schválil Vojta 24. 12. přes hlavní Minii („Schvaluju“). Pravidla: README Smaragdu, „Společné obrazovky her a appek (od 2.5)“. Mirasky se převedou samostatně, vydáním se v nich nic nezměnilo.

Maketa: `~/minie/projekty/tovarna/nahledy/mapemo-vzhled/spolecne.js` (`o=sUvod|sNastaveni|sObchod|sDeveloper`, `a=mapemo|mirasky`, `s=1|2`).

## Kostra (jedna, appka dodá data)
| Obrazovka | Pořadí | Co dodá appka |
|---|---|---|
| Onboarding | obrázek, nadpis, jedna až dvě věty, nejvýš dvě tlačítka v `.tlacitka` dole | obrázek ze svého světa, texty, kroky |
| Nastavení | Zvuk a vibrace · Čtení a pohyb · Hra · Aplikace; Smazat postup ve vlastní kartě; dole verze, build, hash | jen řádky skupiny Hra, Připomínky v ní poslední |
| Obchod | všechno dohromady s obrázkem · Po jednom · Tvoje · Obnovit nákupy | jméno, obrázky, položky; cena vždy z obchodu |
| Developer (anglicky) | Build · Time · New user · vlastní část · Sound · Store and ads | vlastní část |

- Skládá se z `.hlavicka-pod`, `.oddil`, `.karta`, `.spinac`, `button.radek.s-sipkou`, `.prepinac`, `.stitek.ok`, `.tlacitka`.
- Řádek, který v appce nic nedělá, se nevykreslí. Developer v ostrém sestavení není vůbec (PLATFORMA C2).
- Hlavní zelené tlačítko je na obrazovce jedno: v obchodě u celku, položky mají obyčejné.

## Nové třídy
Platí znění v `komponenty.css`, blok „Verze 2.5“: `.obchod-polozka` (`.obchod-obrazek`, `.velky`, `.obchod-popis`), `.radek.s-sipkou` s `.text`, `.verze-appky`. Řádek s hodnotou:
```html
<button class="radek s-sipkou"><span class="text"><span>Jazyk</span><span class="vpravo">Čeština</span></span><svg class="ikona" aria-hidden="true"><use href="/design-system/ikony.svg#dal"/></svg></button>
```

## Brána
**Kritik** (nezávislý, 24. 12.): P0 žádný, 8 P1, všechny opravené:
1. dlouhá cena lámala název položky → širší základ, tlačítko spadne pod text
2. řádek s hodnotou lámal popisek → hodnota spadne pod popisek
3. tlačítko s cenou nemělo jméno pro čtečku → `aria-label` „Koupit Afrika, 99 Kč“
4. velikost písma bez jména skupiny a stavu → `role="group"`, `aria-pressed` na každé volbě
5. onboarding používal třídu makety → `.tlacitka` a spodní bezpečná zóna
6. maketa zmenšovala vnitřek karty → přepis odstraněn, krajní položky bez odsazení
7. návrh neodpovídal CSS → sjednoceno, šablony a výjimka v README
8. chyběly stavy obchodu → načítání, nedostupný, čeká na schválení, chyba, koupeno všechno

**Měření** (`mereni.js` v maketě, `await zmer([...])`): 4 obrazovky × 2 hry × 2 větve na 320, 375, 390 a 768 px, písmo 100, 130 a 200 %, k tomu světlý a tmavý režim v obou větvích, cena „1 299,00 Kč“, dlouhé názvy jazyka a stavy obchodu. Bez přetečení, dotyk aspoň 44 px, nejnižší kontrast textu 5,0. Záložní pravidla skla (S9) se netýkají, nové třídy sklo nemají.

**Neověřeno:** telefon, VoiceOver, skutečná arabština. Stav „nákup se nepovedl“ je jen popsaný, v maketě není. Od 600 px zůstává jeden sloupec do 720 px.
