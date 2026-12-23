# Ceny A, opakování za světlo, konec čekání (Vojta 23. 12., Výzkum potvrdil)

Začít až po commitu kresli-vse. Čísla: EKONOMIKA-SVETLA.md oddíly 3, 8 a 11 (oddíl 11 má přednost). Tady je jen to, co k nim patří navíc.

## Postavit
1. Jádro (jadro.py i jadro.js, parita): odměna za souhvězdí rozdělená na kousky podle oddílu 11, doplatek za lepší výsledek, cena podle pořadí, opakování s rozestupy, pojistka 1× denně. Čísla do parametry.json, nic natvrdo. Příplatek za stupeň v parametrech, teď 0.
2. Výběr ze tří s cenami: nejmenší z nabídky je vždy uvnitř, vybrané souhvězdí, na které hráč šetří, v ní zůstane.
3. „Zmapovat znovu“ nese světlo (nahrazuje „bez světla“), seznam Je čas zopakovat nejvýš 3 položky, částka podle výsledku, jaký hráč u souhvězdí má.
4. Výsledek a výběr podle bodů 4 až 6 oddílu 11.
5. Čekání 45 minut pryč i v MIRASKY_RELEASE=1. Projít všechno, co na něm stojí: zásobník, „Dobrou noc“, odpočet, upozornění na připravený kousek, texty nápovědy, případná odměna za reklamu. Nejdřív soupis, pak úprava.
6. Skupiny se nekupují, určují jen pořadí. Dnešní pravidla Snímku noci, montáže a ostatního, co stojí na skupinách, nesmí tiše zmizet.
7. (Čeká na Vojtu přes Minii: zrušit, nebo jiný účinek. Do té doby nestavět, jen soupis.) Doporučeno: vylepšení dalekohledu z nabídky pryč, zaplacené světlo vrátit přesně podle toho, co hráč zaplatil (60 × 1,8^stupeň, stejné zaokrouhlení). Ukázat jednou, proč světla přibylo.
8. Prvních pět souhvězdí: samostatný seznam, který jde měnit. Obsah zatím podle dnešního pořadí. Pětici z oddílu 6 ani novou první návštěvu nestavět.

## Nestavět
Stupně obtížnosti, Okolí, první návštěva, nové spodní ovládání, změny reklam a cen za peníze.

## Rozehrané hry
Podle oddílu 8. Otevřené skupiny a rozdělaná souhvězdí zůstanou navždy bez ceny, nikdo nic neztratí, převod jednou a opakovaně bezpečný, předtím záloha. Funguje i přímý přechod z verze 98ca0b4 a starší.

**Stav po f563a3f:** převod uložení je v hra/prevod.js (1. verze), test tempa dočasně 2–4 týdny. Nový převod navazuje jako další verze; musí jít i z nepřevedeného uložení. Na webu se převod stahuje zvlášť: při výpadku nesmí hra uložení přepsat a musí nabídnout Zkusit znovu, otestovat. Test tempa nastavit podle tabulky v oddílu 11.

## Texty a vzhled
20 jazyků. Vzhled a všechny stavy: `navrhy/ceny-a-odmeny.md` (Design, 23. 12.), snímky a CSS v `navrhy/ceny-snimky/`. Smaragd se nemění.
**Hlavní tlačítko, když hráč nemá na vybrané souhvězdí** (doplnění Továrny, v návrhu chybí mezistavy), první, co platí:
1. je co zopakovat podle rozvrhu → „Zopakovat: … +částka“
2. zbývá opakování mimo rozvrh, které dnes ještě dá světlo → „Zopakovat: … +částka“ se skutečnou menší částkou (0,10 R)
3. má na jiné z trojice → „Zmapovat: …“ to nejlevnější; spoření na vybrané zůstane označené (až třetí, aby jedním klepnutím neutratil, co našetřil; Design)
4. pojistka, nejlevnější „Zdarma“
Tlačítko nesmí nikdy zůstat bez akce, test na všechny čtyři.
**Snímky pro Design po dokončení:** zdarma, našetřeno, hranice cen, 320 px při 200 %, jeden arabsky.

## Testy
Oddíl 8, plus krajní hráč s 0 světla a posunutými hodinami, a kontrola, že 140 ≤ počet kousků ≤ 200. Celá sada, build pod stropem.
