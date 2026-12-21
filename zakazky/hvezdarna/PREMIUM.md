# Mirasky · prémiové oblohy, obchod „Oblohy“

Designérka, 20. 12.
- **Podklad:** VYZKUM-PREMIUM.md, oddíl „Prvních 6 balíčků“ a ceny.
- **Náčrty:** `navrhy/premium/*.html` (rozcestník, karta „Prémiové oblohy“).
- **Snímky:** `snimky/premium/`.
- **Smaragd 2.3.1:** šablony Seznam, Detail a Formulář. Navigace V1 a redesign listů zůstávají.

## 1. Kde Oblohy jsou

- **Menu zůstává jako v redesignu:** Souhvězdí, Za světlo, Jak hrát, Nastavení. Herní smyčka má přednost před prodejem (K5).
- **Oblohy jsou řádek nahoře na obrazovce Souhvězdí** („Obloha: Základní nebe · Další oblohy“) a řádek v Nastavení (s Obnovit nákupy). Peníze a světlo nikdy nejsou na jedné obrazovce. Světlo se za peníze koupit nedá a obrazovka Oblohy to říká.
- **Druhý vchod je řádek „Obloha: Řecké mýty · změnit“** v listu „Co spojíš teď?“. Ukáže se, až má hráč aspoň 2 oblohy. Do té doby list zůstává jako v redesignu, takže hráče bez nákupu nic nepobízí.
- **Žádné vyskakovací nabídky:**
  - nic po tahu;
  - nic v kvízu;
  - nic v onboardingu;
  - nic na výsledku.

  Jediné místo prodeje jsou Oblohy, kam hráč přijde sám.

## 2. Obrazovka Oblohy (Seznam)

| Oddíl | Obsah |
|---|---|
| Hlavička | Zpět, „Oblohy“ a jedna věta: „Jiné nebe ke stejné hře. Každá obloha se platí jednou, bez předplatného.“ |
| Tvoje | Základní nebe (zdarma, štítek „Hraješ“) a koupené oblohy (štítek „Koupeno“ nebo „Hraješ“). Štítek je stav, akce je klepnutí na řádek (K8). |
| Další oblohy | V pořadí vydání. Každý řádek má náhled 56 px, jméno, jednu větu a pod ní tučnou cenu. Cena je na řádku vždy, ne až v detailu. |
| Celé nebe | Vlastní karta: cena a věta „Všech 5 placených obloh z této nabídky. Pozdější oblohy v ceně nejsou.“ (Vojta 21. 12.). Pod ní seznam těch 5 jmen a „Platí se celá cena, i když už nějakou oblohu máš.“ Žádné přeškrtnuté ceny ani „ušetříš“ (K7). V release je karta skrytá, dokud není k mání všech 5. |
| Patička | jemné tlačítko **Obnovit nákupy** (Apple 3.1.1) a věta „Cenu v tvé měně ukazuje App Store nebo Google Play. Světlo se za peníze koupit nedá.“ |

**6 balíčků podle rešerše:**

| # | Balíček | Obsah | USD | Kč v náčrtu |
|---|---|---|---|---|
| 1 | Řecké mýty I | 12 řeckých obrazců podle Arata, příběhy podle Ovidia a Hygina (PD) | 1,99 | 59 |
| 2 | Moje noc | nebe k datu, času a místu, s planetami, roky 1550–2650, vše v telefonu | 2,99 | 89 |
| 3 | Nebe starých kultur | Ptolemaios (CDS, vlastní čáry). Čínská obloha jen po ověření licence, viz níže. | 3,99 | 119 |
| 4 | Slavné noci | Apollo 11, první krok, Halley 1910, zatmění 1999 | 1,99 | 59 |
| 5 | Hvězdy Vlastního světa I | 12 vlastních souhvězdí, až po 7 krocích kontroly a čerstvém kritikovi | 2,99 | 89 |
| 6 | Celé nebe | pevně balíčky 1–5: Řecké mýty I, Moje noc, Ptolemaiovo nebe, Slavné noci, Hvězdy Solné mělčiny; pozdější oblohy ne | 9,99 | 299 |

**Ceny:**
- Kč v náčrtu jsou orientační. Skutečný text ceny dodá obchod (StoreKit `displayPrice`, Play Billing `formattedPrice`) a hra ho nikdy neskládá sama.
- Bez spojení s obchodem je místo ceny pomlčka a hláška „Cenu teď nejde načíst“. Koupit nejde, Obnovit nákupy ano.

**Čínská obloha (K3), riziko k ověření, není to právní závěr:** CC BY-SA 4.0 zakazuje technická omezení práv příjemce a prodej přes obchod s DRM s tím může kolidovat. Pojistka: data čínské oblohy (obrazce a jména) dát zdarma jako BY-SA soubor s prameny a v balíčku prodávat jen hru nad nimi (karty, příběhy, tah). Než to potvrdí právník, balíček 3 vychází jen s Ptolemaiem a čínská obloha je v něm až ve 2. vydání.

**Vyřazené:**
- Aboridžinské, incké a polynéské oblohy nejsou v žádném placeném balíčku (rešerše B: živé vědění, ICIP).
- Al-Súfí, manázil, Almagest a MUL.APIN ze Stellaria jsou vyřazené kvůli licenci NC/ND.
- Barsoom a Lovecraft jsou vyřazené kvůli ochranným známkám.
- Moderní české překlady se nepoužívají. Texty jsou vlastní, z volných děl.

## 3. Detail balíčku (Detail)

Řídí se šablonou Detail: odpověď a akce jsou na první obrazovce.
1. **Náhled oblohy:** velký výřez 16 : 10 s obrazcem balíčku vedle čáry ze Základního nebe, aby byl vidět rozdíl.
2. **Jedna věta, co je jiné než v Základním nebi** (K1): „Jiné obrazce než v Základním nebi: celé postavy, jak je kreslil Aratos, třeba Perseus s mečem a hlavou Medúsy. 12 nových karet s delším příběhem podle Ovidia a Hygina a s prameny.“
   - U **Moje noc** věta jmenuje, co uvidíš navíc: planety, Měsíc v té fázi a datum nad oblohou. Hvězdy se za 500 let posunou jen nepatrně (K4).
   - U **Slavných nocí**: kometa 1910, Měsíc při Apollu 11 a zatmění 1999.
3. **Hlavní tlačítko** nese cenu: „Koupit za {cena}“. Cena je samostatný argument, takže ji překladatel může přesunout (K10). Jemné „Ukázka: Perseus podle Arata“ pustí jedno souhvězdí zdarma. Výsledek ukáže Aratův obrazec vedle základní čáry, bez karty a bez uložení do Tvoje.
4. **Malým písmem:** „Jednorázový nákup přes {obchod}. Na dalším telefonu stačí Obnovit nákupy.“ (App Store nebo Google Play podle platformy, K9)
5. **Co je uvnitř:** seznam všech 12 jmen, nic schovaného.
6. **Prameny** (povinné u B a u volných děl, rešerše A a B).

**Po koupi:**
- hlavní tlačítko se změní na „Hrát na této obloze“ a štítek na „Koupeno“;
- toast „Koupeno: {balicek}“, bez rodu a čísla (K2);
- žádné konfety přes obrazovku.

Při chybě nákupu napíše hra, co se stalo („Nákup se nedokončil, nic se nezaplatilo“), a tlačítko zůstane.

**Moje noc** je navíc Formulář: Datum, Čas, Místo (vyhledání obce v offline seznamu, bez polohy), „Roky 1550 až 2650.“ a hlavní tlačítko „Ukázat moji noc“. Data neopustí telefon (rešerše D). Sdílet jde jen obrázek a ten nenese souřadnice.

## 4. Jak se prémiová obloha hraje

- **Stejný tah.** Kousky, rytmus A, hvězdičky, světlo, varianta B i kvíz fungují beze změny.
- **Jiná obloha** znamená jinou sadu obrazců na stejných hvězdách: řecké postavy podle Arata, čínské asterismy, Ptolemaiovy čáry. Mapa ukáže obrazce té oblohy a HUD má v názvu oblohu („Řecké mýty · 2 z 12“).
- **Vlastní karty:** příběh, prameny a portrét obrazce. Karta je stejná šablona jako karta souhvězdí, jen oddíl Příběh je delší a přibývá oddíl Prameny.
- **Postup se počítá pro každou oblohu zvlášť:** 2 z 12 a 3 z 88 se nesčítají. Světlo je společné. Kvíz se ptá z oblohy, která se právě hraje.
- **Přepnutí oblohy:** řádek „Obloha: … · změnit“ v listu „Co spojíš teď?“ (jen při 2 a více oblohách) a řádek v Souhvězdích vedou na Oblohy. Klepnutí na vlastní oblohu ji zapne a vrátí na výběr. Rozkreslený kousek na staré obloze počká.
- **Moje noc a Slavné noci** jsou nebe, ne sady obrazců. Hraje se na nich se základními souhvězdími, jen hvězdy a planety jsou na místě té noci. Nad výsledkem je navíc datum noci.

## 5. Bez temných vzorů

Měřítko: Smaragd (Tón textů, Hlavní akce) a pravidla obchodů.
- Cena je vždy vidět na řádku i na tlačítku. Nikde není časový limit, odpočet, „jen dnes“ ani falešná sleva.
- Prodej nikdy nepřeruší hru (žádné vyskakovací okno ani nabídka po prohře, prohrát se ani nedá).
- Žádná náhoda (loot box), žádná virtuální měna za peníze. Světlo se nedá koupit.
- „Ne, díky“ se nikde nepíše, protože nikde není dialog s nabídkou. Zpět je vždy vlevo nahoře.
- Ukázka zdarma je skutečná: celé jedno souhvězdí, ne upoutávka.
- Obnovit nákupy je vidět bez rolování na konci krátkého seznamu a je i v Nastavení.
- **Děti:** věk nedává UMP, appka mu jen nastaví příznak. Dodá ho Apple Declared Age Range a Google Family Link (K6). U dětí zůstávají Oblohy vidět, ale nákup schvaluje rodič v obchodě (Ask to Buy, Family Link).

## 6. Kontrola `/impeccable` proti Smaragdu

Delegovaná relace bez sub-agentů, kontrola inline.

| Bod | Stav |
|---|---|
| Šablona Seznam: hlavička, oddíly, řádky s náhledem, nejvýš 1 hlavní akce | ok, na seznamu žádné plné tlačítko |
| Šablona Detail: odpověď a akce na 1. obrazovce, 1 hlavní | ok („Koupit za 59 Kč“, ukázka jemně) |
| Formulář Moje noc: popisky nad poli, 1 hlavní | ok |
| Menu nejvýš 4 | ok, menu se nemění, Oblohy jsou v Souhvězdích a Nastavení |
| Tokeny, žádné nové hex ani třídy | ok, `.cena` a `.stav` jsou rozložení v CSS hry (tučné písmo z tokenů) |
| 360 × 640 | cena a štítek jsou pod textem, řádek se nemačká |
| 200 % | řádky se zalamují, cena zůstává celá, šířka 390 bez vodorovného rolování |
| Kontrast ceny | `--text` na `--plocha` |
| Texty bez rodu | „Hraješ“, „Koupeno“ (štítek, neutrum stavu) a „Koupeno: {balicek}“ jsou v pořádku |
| `kontrola.py premium` | bez nálezů |

**Nálezy z kontroly, opravené před náhledem:**
- **cena vpravo vedle štítku** při 360 a 200 % mačkala text na jedno slovo na řádek, proto je teď pod textem;
- **`.akce-dole` v kartě detailu** dělala tmavý blok, proto je pryč;
- **přilepené tlačítko ve formuláři** zakrývalo pole Místo, proto je pryč;
- **kotva „jednotlivě by stálo 385 Kč“** působila jako nátlak, proto ji nahradila pravdivá věta o tom, co už hráč má.

**Omezení náčrtu:**
- mapa ve `3-hra` kreslí ještě základní obrazce;
- náhledy balíčků 2–6 jsou zástupné portréty základních souhvězdí.

Skutečné náhledy dodá obsah balíčku.

## 7. Náčrty a snímky

| Snímek | Co ukazuje |
|---|---|
| `390-1-oblohy.png` | Tvoje (Hraješ, Otevřít), Další oblohy s cenou pod textem |
| `360-1-oblohy.png` | totéž na 360 × 640 |
| `390-1-oblohy-pismo200.png` | 200 % |
| `390-2-detail.png` | Řecké mýty I: náhled, věta, „Koupit za 59 Kč“, ukázka, co je uvnitř |
| `390-3-hra.png` | hra na Řeckých mýtech po koupi: HUD s oblohou, řádek změnit, Spojit: Perseus |
| `390-4-moje-noc.png` | formulář Moje noc |

## 8. Pro vývojáře (odhad)

| # | Změna | Dní |
|---|---|---|
| 1 | Obloha jako datový balíček (obrazce, karty, prameny), přepínání a postup pro každou oblohu | 2 |
| 2 | Obrazovka Oblohy a Detail, ceny z obchodu, stav bez spojení | 1,5 |
| 3 | Nákup a Obnovit nákupy (StoreKit 2, Play Billing 7), ověření nákupu na zařízení, testy v sandboxu. Celé nebe má vlastní ID a odemyká jen 5 obloh ze seznamu `CELE_NEBE.obsah` (data/oblohy.py); nový balíček se do něj nepřidává. | 2 |
| 4 | Ukázka zdarma (1 souhvězdí bez uložení) | 0,5 |
| 5 | Moje noc: formulář, offline seznam obcí, výpočet (precese, VSOP87) | 3 |
| 6 | Řádek Oblohy v Souhvězdích a v Nastavení | 0,25 |
| 7 | Texty (asi 25 klíčů × 20 jazyků), prameny | 0,75 |
| | **Celkem** (bez obsahu balíčků, ten je samostatná práce a kontrola práv) | **10** |

**Pořadí:** 6, 1, 2, 3 a 4 s balíčkem Řecké mýty I, potom 5 (Moje noc) jako druhé vydání.

**Rozhodne Vojta, než se začne stavět obsah (K11):**
1. Jak se Řecké mýty I liší od Základního nebe (návrh: Aratovy celé postavy a nové karty).
2. Čínská obloha: data zdarma, nebo bez ní, a právník.
3. Moje noc: planety a Měsíc jako hlavní rozdíl.
4. ~~Rozsah Celého nebe~~ Rozhodnuto (Vojta 21. 12., ~/minie/data/rozhodnuti.md): jen 5 dnešních placených obloh, budoucí v ceně nejsou.

## 9. Kritika (20. 12.)

Kritik poslal 11 připomínek a všechny jsem zapracovala:
- K1: rozdíl proti Základnímu nebi
- K2: toast bez shody
- K3: čínská obloha
- K4: konkrétní rozdíl u nocí
- K5: menu beze změny
- K6: zdroj věku
- K7: Celé nebe
- K8: štítek Koupeno
- K9: obchod podle platformy
- K10: cena jako argument
- K11: otázky výše

Snímky `390-1` a `390-2` jsou aktuální. Ve `360-1` a ve 200 % je ještě starý štítek „Otevřít“.
