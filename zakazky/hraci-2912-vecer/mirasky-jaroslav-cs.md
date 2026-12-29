# Mirasky: Jaroslav B, 70, Olomouc, čeština (29. 12. 2026 večer)
Syntetický uživatel. Zkušební sestavení (podle zadání e2aad1b), 390×760, písmo 200 %, `?test=1&lang=cs`, port 18813.

## Technika (číst první)
- **Na zadané adrese s `test=1` se plátno samo nepřekresluje a nic se neukládá.** Tah se započítá, ale na nebi není vidět; localStorage je prázdný, po načtení 0 světla a znovu Kasiopeja. Stejně i bez zvětšeného písma. Domněnka: dělá to parametr `test=1` (Fatma hrála bez něj a uložení jí fungovalo). Bez `test=1` jsem to nezkoušel, zadání jinou adresu nedovoluje. **Nehlásím to jako chybu hry.**
- Plátno jsem překresloval změnou šířky okna 392 → 390. Živou odezvu tahu, animace a uložení proto posoudit nejde.
- 200 % funguje, texty se zvětší. Pořízení snímku ale písmo vrátí na 16 px, nastavoval jsem ho před každým krokem znovu. Několik mých klepnutí proto minulo (nepočítám je jako nález).
- Stránka načtena 3×; log od č. 2 je z posledního načtení. Tahy jsou syntetické, skutečný třes z nich posoudit nejde.

## Log kroků
| # | Vidím / čekám / mate mě | Akce | SEQ |
|---|---|---|---|
| 1 | „Kresli od hvězdy ke hvězdě.“ Velké, jasné. Název nahoře je „Kasio…“ | Kasiopeja roztřeseně: 3 hvězdy, 93 % (podruhé 92 %), +70 | 7 |
| 2 | „Kam teď?“, vše „Zdarma“. Jsem klidný | Malá medvědice → „Zmapovat“ | 6 |
| 3 | Rozmyslel jsem si to. Dole velké „Zpět“ | 1 klepnutí, výběr. Světlo 70 beze změny, označený je ale zase Cefeus | 6 |
| 4 | Znovu Medvědice, jedna čára, tlačítko se změní na „Dokreslit později“ | Mapa: „2 ze 7 hvězd · zbytek počká“, „Dokončit kousek“ | 7 |
| 5 | Přes ☰ → Souhvězdí → šipka jsem ve výběru. U Medvědice jen „Zdarma“, nic o rozkreslení | „Zmapovat“: čára drží, „Pokračuj od Yildun.“ | 5 |
| 6 | Dokreslím křivě | 2 hvězdy, 73 %, +68, karta | 7 |
| 7 | „Pokračovat“ a místo výběru Velký vůz: „Prodluž spojnici těchhle dvou hvězd pětkrát.“ Co to po mně chce? | Tah po tečkách, Polárka. Hezké | 4 |
| 8 | Cefeus byl zdarma, teď 35. Proč? | Beran za 40: 138 → 98 | 4 |
| 9 | Hned „Zpět“ | Zůstává 98. U Berana „Zdarma“, označený Cefeus, zelené tlačítko „Zmapovat: Cefeus 35“ | 2 |
| 10 | Beran schválně velmi křivě | 1 hvězda, 57 %, vysvětlení a „Zmapovat znovu a odemknout“ | 7 |
| 11 | Oprava, zdarma. Tah ujel o 45 px, půlka se počítala, zbytek jsem dotáhl | 2 hvězdy, 73 %, +28, „znovu zítra“, karta otevřená | 6 |
| 12 | ☰ hledám Oblohy a Knihu nebe | Nejsou tam | 1 |

## Úkoly
| Úkol | Našel sám | Pochopil | Dokončil | Důkaz |
|---|---|---|---|---|
| 1 První souhvězdí | ano | ano | ano | „Hotovo: Kasiopeja“, 93 % |
| 2a Zpět bez čáry | ano | z části | ano | 1 klepnutí; světlo u placeného ne: 138 → 98, bez vysvětlení |
| 2b Zpět po čáře a návrat | ano | ano | ano | „Dokončit kousek“ (viděl), návrat přes výběr (vyzkoušel), čára drží |
| 3 Oblohy, Kniha nebe | **ne** | nešlo ověřit | **ne** | ☰ má jen Souhvězdí, Za světlo, Jak hrát, Nastavení. Zkoušeno: mapa s rozkreslenou Medvědicí, lekce severu, po návratu z karty (3 hotová), čistá mapa (3 hotová) |
| 4 Čitelnost při 200 % | ano | ano | ano, s výtkami | jména se nekryjí, tlačítka se zalomí a text nevypadává; níž |
| 5 Karta a jedna hvězdička | ano | ano | ano | 57 % → 73 %, karta „Odemčená“ |

## Chyby
1. **Střední: zaplacené souhvězdí se po návratu tváří jako cizí a hra nabízí další platbu.** Dvě hotová → Beran za 40 → „Zpět“ bez čáry. Světlo zůstane 98, u Berana je „Zdarma“ (ne „Zaplaceno“) a předvybraný je Cefeus za 35. Kdo klepne na zelené tlačítko, zaplatí podruhé. U mě 1×; „odchod nevrátí nic, pak je Ücretsiz“ má i Fatma u Kefea.
2. **Střední: výběr se po „Zpět“ zapomene.** Malá medvědice → Zmapovat → Zpět: označený je Cefeus. Viděno 2× (i u Berana). Spolu s č. 1 to vede ke špatnému nákupu za světlo.
3. **Střední: Oblohy a Kniha nebe nový hráč v ☰ nemá** (až 3 hotová souhvězdí). Jestli je to záměr, nevím; hra o nich nikde neřekne.
4. **Drobná: „znovu zítra“ odporuje „Zkusit to můžeš kdykoli, bez čekání.“** Beran 1★ → oprava na 2★. Není jasné, co je zítra (nejspíš světlo).
5. **Drobná: rozkreslené souhvězdí není ve výběru poznat.** Medvědice 2 ze 7, ve výběru „Zdarma“ a „Zmapovat“, v seznamu „nad severem“.
6. **Drobná, písmo 200 %:** název se krátí na „Kasio…“, „Mira…“, „Cefe…“; „1 z / 88“ a „DNES NAD TEBOU · 1 / Z 8“ se lámou uprostřed; v Nastavení „160 %“ spadne na druhý řádek; na mapě je „J“ (jih) zpola schované za okrajem nebe.
- Konzole: 1 chyba `setPointerCapture` v `orientace.js`, vyvolal ji umělý prst z pomůcky při lekci severu. Není to nález.

## Jazyk
- „znovu zítra“ → „Další světlo za Berana zítra“ (pokud to tak je).
- „Prodluž spojnici těchhle dvou hvězd pětkrát.“ → „Táhni od zelené hvězdy přes druhou až k bílému kroužku.“
- „Pokračuj od Yildun.“ → „Pokračuj od hvězdy Yildun.“ (stejně „od Ruchbah“)
- „Zdarma“ u zaplaceného → „Zaplaceno“.

## Výtky (názor)
1. „Zaplatil jsem čtyřicet, vrátil se a ono to chce dalších pětatřicet.“ Tady by začal hře nevěřit.
2. Po dvou souhvězdích zdarma přijde cena bez jediného slova.
3. ☰ je bez nápisu. Sám by na ně neklepl, takže by nenašel nic, co je za ním.
4. Lekce severu přijde místo výběru, bez názvu a bez viditelného přeskočení. „Ukaž mi“ jsem v prvním snímku neviděl, později ano.
5. Na oddálené mapě jméno zakryje vlastní obrázek (Cefeus, Perseus). Po dvojím + je to v pořádku. Panel výběru při 200 % zakryje skoro celou mapu.
6. „Jak hrát“ neříká, že karta je od dvou hvězdiček.

## Potěšilo
- Vysvětlení jedné hvězdičky a tlačítko „Zmapovat znovu a odemknout“; oprava nic nestála.
- „Nikam to nespěchá“, „zbytek počká“, „Prohrát nejde“ a „Za peníze se koupit nedá“.
- Tolerance k nepřesnému tahu, velké „Zpět“ a „Dokreslit později“, vše se dalo dorolovat.

**Recenze (syntetická), 4★:** „Pěkné, čitelné i bez brýlí a nehoní mě to. Jen mi to sebralo světlo, když jsem se vrátil, a nikdo mi neřekl proč.“

Nezkoušeno: uložení a návrat po zavření, živá odezva tahu, obsah Obloh a Knihy nebe, noční fotka, reklama, další den, největší písmo z nastavení hry (160 %).
