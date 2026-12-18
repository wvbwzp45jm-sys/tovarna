# Uživatelský test (syntetičtí uživatelé), Mirasky

Použité persony: Tereza (typická, cs, iPhone 390), Daniel (netrpělivý, en, Pixel 412), Layla (okrajová, ar RTL, 360, větší písmo, Omezit pohyb).

## Kolo 1 (18. 12. 2026 večer, verze mirasky 3ee2ecd, ?ukazka=1)

| Persona | Typ | Zařízení | Jazyk | Výsledek | SUS | NPS | Opustila |
|---|---|---|---|---|---|---|---|
| Tereza, 29, Brno | typická (před spaním) | iPhone 13, 390 | cs | úkoly 1, 3, 4 ano, 2 částečně | ≈50 | 3 | 1:40 u souhlasu s reklamou |
| Daniel, 35, Manchester | netrpělivý, soutěživý | Pixel 7, 412 | en | 1 a 3 ano, 2 ne, 4 vzdal | 55 | 3 | 0:45 u „Next piece in 44 min“ |
| Layla, 58, Káhira | okrajová (RTL, větší písmo, Omezit pohyb) | Android, 360 | ar | 1–3 ano | 60 | 6 | ne (vrátila by se kvůli kartám) |

Metoda: hra v iframe o šířce zařízení, rovné tahy přes left_click_drag, lomené tahy z JS pointer událostí (může zkreslit tah). Hra startovala anglicky, protože iframe má navigator en-US. To je artefakt testu, ne nález.

### Sezení v kostce
- **Tereza.**
  - Prvních 10 s je výborných: tma, jedna věta a čárky.
  - Pak zmatek: „Spojeno.“ po jednom úseku, 32 % jako výčitka, karta ukáže „0 z 1“.
  - Po druhém tahu vyskočil souhlas s reklamou, „Spravovat možnosti“ okno jen zavře. Tady by hru zavřela.
  - Hned potom přišel dialog o poloze.
  - Tah, který nezačne přesně na hvězdě, posune oblohu.
  - „změnit“ u Dalšího nic nenabídne.
  - Potěšila ji karta Orionu s fotkami a výběr na mapě.
  - Recenze ★★: „po minutě po mně chtěla souhlas s reklamou a hned potom polohu … nevím, jestli něco dělám dobře“.
- **Daniel.**
  - Hrál do 5 s. Aha moment: pečlivý tah 74 % a +69 proti ledabylému 21 % a +9.
  - Dokončený Orion 3/3 se nikam nezapočítal (0 z 8, 0 z 88) a nepřišla žádná oslava.
  - Přesnost nemá měřítko.
  - Reklamní okno a poloha na začátku.
  - „Next piece in 44 min“ ho ve frontě odradilo.
  - Toast o nákupu visí dvě kola.
  - Chtěl by osobní rekord, hvězdičky ★–★★★, denní výzvu a žebříček.
  - Recenze ★★: „I finished Orion and it still says 0 of 8??“
- **Layla.**
  - Přepnutí do ar a RTL je bez chyby a Omezit pohyb našla hned.
  - Karta s „السماء العربية“ a Egyptem je důvod se vrátit, „osobní, dospělé“.
  - Vadila jí latinka uvnitř arabštiny (Schedar, Rigel, Hamal, al-Jawzāʾ).
  - Drobné, nahuštěné hvězdy v Orionu, díl 2 a 3 (10–15 px), a hvězdy u kraje, kde je gesto zpět.
  - Gramatika: عالٍ, بنات نعش.
  - „Dobrou noc“ nekončí.
  - Recenze ★★★.

### Souhrn vedoucí
**Silné signály (≥ 2 persony):**
1. **Jeden úsek „dokončí“ celé souhvězdí** (vykreslí ho a ukáže „Spojeno“), ale započte jen spojené hvězdy: karta ukazuje 0 z 1 a „Dnes nad tebou“ zůstává 0. Hlásily to všechny 3. Zbytek po opravě B5 #1: logika je správně, obraz a texty lžou.
2. **Souhlas s reklamou v 1. návštěvě** a „Spravovat možnosti“ jen zavře okno. Hlásily to všechny 3. Odporuje to rozhodnutí „souhlas při 2. návštěvě“, takže jde o chybu.
3. **Přesnost v % bez měřítka** působí jako výčitka. Hlásily to všechny 3.
4. **Dokončené souhvězdí nepohne počítadly a nepřijde oslava.** Hlásili to Daniel a Tereza.
5. **Dialog o poloze hned po reklamě.** Hlásily to všechny 3. Hrozí tu dvě vyskakovací okna za minutu. Pravidlo „při 1. otevření mapy“ rozhodl Vojta, otázka jde jemu.
6. **„Dobrou noc“ a čekání 44 min jsou nejasné**, toast visí. Hlásili to Daniel a Layla.

**Hypotézy (1 persona):**
- tah mimo hvězdu posune oblohu (Tereza);
- „změnit“ nic nenabídne (Tereza);
- latinka v ar a gramatika (Layla);
- drobné hvězdy v Orionu (Layla);
- seznam jazyků není seřazený (Tereza);
- osobní rekord, žebříček a denní výzva (Daniel, přání).

**Co se líbilo všem:** první obrazovka bez tutoriálu, karty souhvězdí s fotkami a jmény jiných kultur. Rozdíl mezi pečlivým a ledabylým tahem funguje jako háček, když ho hráč pochopí.

**Poučení pro agenta:**
- 127.0.0.1:8765 sdílí localStorage s Domovem. Persony mají dostat jen původy bez Domova a mazat jen klíče hry.
- Okno má výšku 768, iframe na 844 a 915 se musí posouvat.
- Lomené tahy jsou syntetické, takže nálezy k tahu ověřit na telefonu.

## Kolo 2 (18.–19. 12. noc, mirasky 317706a, ?ukazka=1)

### Tereza znovu (kalibrace oprav) · iPhone 390 · cs · SUS 60 (z ≈50) · NPS 6 (ze 3) · nevzdala, těsně u kroku 9
- **Opravy fungují:**
  - neúplný tah ukazuje „1 z 5 · dotáhni zbytek“;
  - dokončení dá „+1 na tvé obloze“;
  - výběr přes „změnit“ jde.
- **Výtky:**
  1. Souhlas s reklamou se objeví ve 2. návštěvě uprostřed jiné akce (Menu → Tvá obloha). Velké „Souhlasím“, „Odmítnout“ je až v druhé úrovni. Těsně před opuštěním.
  2. Ťuk na hvězdu při skládání otevře kartu souhvězdí místo spojení.
  3. Nápověda „Veď prst…“ je dole a dá se přehlédnout. Krajní hvězda u okraje je špatně dosažitelná palcem.
  4. „Dobrou noc“ chybí, dokud zbývají připravené kousky (jen „Další kousek“ a „Jasná noc ×2 · reklama“). Hra drží.
  5. „Další návštěva“ rovnou spustí Berana, „změnit“ je drobné a šedé. Chtěla by výběr 2–3 souhvězdí.
  6. „Přesně!“ při 2/3 hvězdičkách, 0 hvězdiček bez vysvětlení, „od 2:30“ vs. „za 43 min“.
- **Potěšilo:** tah a zelené souhvězdí, glóbus, karta „Jak ho najít“ a „Ukázat na obloze“.
- **Recenze:** ★★★ „Spojování hvězd je hrozně uklidňující … Hned druhý večer na mě ale vyskočil souhlas s reklamou … tlačítko Dobrou noc jsem pak nemohla najít.“

### Priya (nová, okrajová) · Redmi 360 · hi · SUS 50 · NPS 4 · v reálu by skončila po ~5 min
- **Výtky:**
  1. Zvednutí prstu ukončí pokus, ale text říká „बाकी पूरा करो“ (dokonči zbytek). Další dotek pak hned otevře výsledek 2/5, a to dvakrát. Hrozí opuštění v první minutě.
  2. Navazování po neúplném pokusu: hvězda na konci čáry zmizí a nedá se chytit, tah posouvá nebe a poslední hvězda je mimo 360 px.
  3. Souhlas s reklamou vyskočil uprostřed tahu a pokus spadl na 0/1.
  4. Světlo a ★ nejsou vysvětlené v „Jak hrát“. „पिछले समूह से 3 · तुम्हारे पास 1“ je nesrozumitelné.
  5. Není čím se pochlubit: profil má jen přezdívku a avatar, žádné sdílení. 6. sloupec avatarů je na 360 px uříznutý.
  6. Indický obsah je tenký. Saptarishi je zamčený (100 světla), karta má jednu větu s českým přepisem „Saptarši“ a „बिग डिपर ढूँढो“. Chybí Arundhatí. Cassiopeia nemá Indii.
- **Potěšilo:** hindská jména a राशि चक्र, plně spojené souhvězdí s jiskrami (+120).
- **Přání:** sdílet obrázek svého nebe, rashi podle data narození, žebříček s kamarádkami.
- **Artefakt testu:** 50° š. podle časového pásma Macu.
