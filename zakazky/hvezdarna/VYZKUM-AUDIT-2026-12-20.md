# Mirasky: audit hry, panel person a návrh zapracování · Výzkum 20. 12. 2026

Zadání Vojty: „Projdi celou současnou aplikaci a navrhni další vylepšení a featury, které tam teď chybí. Nech tu hru hrát své persony a navrhni zapracování feedbacku.“

Podklady ve složce `uzivatele-vyzkum-2026-12-20/`:
- sezení `sofia.md`, `kenji.md`, `margit.md`,
- mezery ve funkcích a srovnání s konkurencí `FEATURY.md`.

Hrálo se na `mirasky-hra/?ukazka=1`, každá persona na vlastním originu. **Syntetičtí uživatelé dávají hypotézy, ne důkaz.** Omezení nástroje: tah jde jen mezi dvěma body, list nejde vytáhnout tahem a čekání 45 min v ukázce nenastalo.

| Persona | Typ | Zařízení, jazyk | Výsledek | SUS | NPS |
|---|---|---|---|---|---|
| Sofía, 34, Madrid, metro | typická | Pixel 412, es | dohrála 8 min, nejblíž opuštění u Lva (chybí vodítko) | 63 | 6 |
| Kenji, 27, Ósaka, fronta | netrpělivý | iPhone 390, ja | vzdal po ~60 s v obchodě („dalekohled 45 → 43 min“) | 60 | 4 |
| Margit, 67, Hamburk, večer | okrajová (200 % písmo, méně pohybu, poprvé u žánru) | Galaxy A 360, de | vzdala ve 13. min, Velký vůz nenašla | 55 | 6 |

Shodně je potěšilo: hra začíná hned tahem, bez návodu a bez reklamy. Reklama je jen dobrovolná, „světlo nejde koupit za peníze“. Líbilo se jim i oddálení na celou oblohu s nakresleným tvarem a karty souhvězdí, které Margit vrátí zítra.

## 1. Silné signály (aspoň 2 persony nebo opakovaně z UT)
1. **Jazyk a místní kontext.** Hra se Sofíe otevřela anglicky, `?lang` ignoruje a uložené `cs` má přednost. Přepínač jazyka je až dole v Nastavení a Kenji musel 5× klepnout a rolovat. Některé texty zůstaly nepřeložené („This group is still closed.“, „Developer“). Karta mluví o střední Evropě a šířce 50°, i když Kenji hraje v Ósace, a v části o jiných kulturách chybí Japonsko. *Persony S a K.*
2. **Start tahu bez vodítka.** U Lva (S) a po návratu u Raka (K) chybí tečkovaná čára, nápověda přitom mluví o čáře, která není vidět. Kenji navíc viděl ~3 s černou obrazovku po načtení a návratu. *S, K.*
3. **Chybí důvod vrátit se zítra.** Sofía chce denní výzvu nebo sérii, Kenji sérii a „dnes nad Ósakou“, Margit „co uvidím dnes večer z balkonu“. *S, K, M.*
4. **Sbírka a hledání.** Margit nenašla Velký vůz ani Velkou medvědici v seznamu, na mapě ani hledáním (lidové jméno). Sofía chce album se šedými chybějícími kartami a statistiky v profilu. Je to i nejčastější nevyřešené přání z UT 1–5 (FEATURY b). *S, M, UT.*
5. **Viditelnost si odporuje.** U Margit je Orion v seznamu „na severozápadě, pod obzorem“ a ve Steckbriefu „23:30 na jihu“. U Sofíe obsahuje „Dnes nad tebou“ i souhvězdí pod obzorem. **Chyba v datech nebo ve výpočtu, ověřit testem.** *S, M.*
6. **Malé a blízké cíle.** Přepínače jsou malé a těsně vedle sebe, Margit omylem zapnula hudbu. „Zmapovat“ a „Ukázat na obloze“ jsou pro palec moc blízko. *S, M, UT (48 dp čeká na relaci Design).*
7. **Chybí výzva, každý tah dá ★★★.** I lajdácký tah dostane „100 %“, Kenji to po pár souhvězdích označil za 作業 (dřinu). Stejně to viděl Daniel ve Výzkumu 18. 12. *K, dřívější panel.* Jde to proti klidu hry, proto doporučuju volitelnou přesnost, ne trest (viz 3).

## 2. Slabší signály (jedna persona)
- Po dokončení kousku 10–20 s nic, dokud hráč neklepne do prázdna. Stalo se Sofíe 4×. *Pravděpodobně chyba, priorita jako u silných.*
- „Ukázat na obloze“ ukázalo Margit Andromedu místo Orionu. *Chyba.*
- Při 200 % se v hlavičce název ořízne na „W..“, „Kas…“, štítek „Steckbrief odemčen“ přejíždí přes nadpis a bubliny mizí za ~4 s (M).
- Ve hře nejde nastavit velikost písma, Margit ji emulovala.
- Vylepšení dalekohledu 45 → 43 min je za odměnu skoro nic (K).
- Zavřená souhvězdí na mapě vypadají, že na ně jde klepnout (S).

## 3. Návrh zapracování (pořadí a odhad AI minut; 1 lidský den ≈ 8–10 AI min)
**A. Opravy hned (chyby, ~25 min)**
1. Po dokončení kousku sám přejít dál nebo ukázat tlačítko „Dál“ (S): 4 min.
2. Vodítko vždy u prvního tahu souhvězdí i po návratu, bez černé obrazovky. Místo tmy se hned ukáže obloha (S, K): 6 min.
3. Sjednotit viditelnost: jeden výpočet pro seznam, „Dnes nad tebou“ i kartu, test 3 lokace × 3 časy (S, M): 8 min.
4. „Ukázat na obloze“ míří na správné souhvězdí (M): 3 min.
5. Nepřeložené texty a kontrola klíčů ve všech 20 jazycích (S): 4 min.

**B. Jazyk a místo (~15 min)**
6. Jazyk zařízení má přednost před uloženým, dokud hráč jazyk sám nezmění. Při prvním spuštění řádek „Jazyk: Español ›“. Karta souhvězdí používá šířku z časového pásma a kulturu podle jazyka, ve v1 aspoň věta o místní obloze (K, S): 15 min. *Navazuje na lidová jména ve v1 (Vojta 18. 12., 2b).*

**C. Sbírka, hledání, návrat (~35 min)**
7. **Hledání souhvězdí** podle jména, i lidového („Großer Wagen“, „Velký vůz“) a bez diakritiky, výsledek se ukáže na obloze (M; doporučovala už VYZKUM-ONBOARDING): 10 min.
8. **Album „Tvá mapa oblohy“:** šedé chybějící karty, milníky sbírky (10, 25, 50, 88) a statistiky v profilu (dny, zmapováno, světlo) (S, FEATURY #4 a #5): 12 min.
9. **„Dnešní noc“ nahoře:** co je dnes vidět z místa hráče, úplněk nebo nov a nejbližší událost (roj, zatmění 2. 8. 2027). Denní souhvězdí, které hráč zmapuje jako bonus, se **sérií bez trestu**: vynechaný den sérii nesmaže, jen ji nenavýší (S, K, M, FEATURY #3): 13 min.

**D. Výzva bez stresu (~12 min)**
10. **Hodnocení podle přesnosti** (★ až ★★★ podle odchylky od čáry). Hvězdičky se sčítají v albu, nikdy nic neberou. Volitelný „Přesný režim“ pro soutěživé, Zen režim bez čísel pro ostatní (K, Daniel, FEATURY #10): 12 min. *Otázka pro Vojtu (níže).*

**E. Přístupnost (~15 min, část přes Design)**
11. Velikost písma ve hře (systémová a vlastní volba 100/130/160 %), hlavička se zalomí místo oříznutí, bubliny zůstanou do klepnutí, když je zapnuté „Méně pohybu“ nebo větší písmo (M): 10 min.
12. Cíle 48 dp a rozestup u přepínačů a dvojice tlačítek na kartě (M, S): 5 min. **Velikost 48 dp jde k projednání v relaci Design** (Smaragd má 44).

**F. Drobnosti (~8 min)**
13. Odměna dalekohledu má být citelná (např. 45 → 35 min, nebo +1 místo v zásobníku) a obchod říká, proč se to vyplatí (K): 4 min.
14. Zavřená souhvězdí na mapě tlumeně a bez dojmu, že jdou klepnout (S): 4 min.

**Celkem ~110 AI min.** A a B se dají pustit hned. C a D jsou nové funkce pro v1. E s částí přes Design.

**Pro v1.1 a později** (FEATURY d):
- **v1.1:** widgety (nejsilnější pro D7, ale nativně ve Swiftu a Kotlinu, 40–50 min), červený noční režim (paleta přes Design), týdenní cíl, Game Center a Play Games (až s účtem Apple Developer), výzva kamarádovi, „Podívej se nahoru“ s kompasem, časovač spánku, záloha systémem, žádost o hodnocení.
- **Ne:** AR s kamerou, žebříčky se serverem (účty, GDPR, 13+), soutěže na sociálních sítích.

## 4. K projednání v relaci Design
48 dp cíle (E12), paleta červeného nočního režimu (v1.1), obrazovka alba a milníků (C8, pokud nepůjde poskládat ze stávajících komponent), widget (v1.1).

## 5. Otázky pro Vojtu
1. **Výzva (D10):** a) hvězdičky podle přesnosti pro všechny a Zen režim jako volba *(doporučuji)*, b) jen volitelný „Přesný režim“, výchozí zůstane bez hodnocení, c) nechat beze změny.
2. **Série (C9):** a) série bez trestu *(doporučuji: drží klid hry)*, b) bez série, jen denní souhvězdí.

**Odpovědi Vojty (20. 12., doslova „1 a, 2 a“):**
- **D10 = a:** hvězdičky podle přesnosti pro všechny, Zen režim bez čísel jako volba. Nic se neodečítá.
- **C9 = a:** denní souhvězdí se sérií bez trestu, vynechaný den sérii nesmaže.

## 6. Kalibrace
Až Vojta nebo Anička projdou stejné úkoly, zapsat sem, co persony trefily a co minuly. Signály v uzavřeném testu:
- podíl hráčů, kteří dokončí 2. souhvězdí,
- návrat D1,
- použití hledání,
- přepnutí jazyka v 1. minutě.
