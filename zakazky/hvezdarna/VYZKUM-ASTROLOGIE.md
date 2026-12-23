# Mirasky: astrologie, horoskop, obloha narození a onboarding

Výzkum, 23. 12. 2026. **Návrh, nic se nestaví a nic neplatí, dokud Vojta neřekne ano.**
Obrázky: `navrhy/astrologie/` (onboarding, karta-byk, profil-a-horoskop). Přílohy se zdroji: `~/kod/vyzkum/prilezitosti/idle-s-novym-pravidlem/astrologie/` (TRADICE, HOROSKOP, KONKURENCE, PERSONY, POLOHY).

## Shrnutí
Astrologii udělat jako **jednu vrstvu s jedním vypínačem**. Kdo ji nechce, nikde ji neuvidí. Most mezi oběma světy je věta „najdi své znamení na skutečné obloze“: lidé to v astronomických appkách sami hledají a nic se tím netvrdí. Horoskop skládat z předem napsaných vět podle skutečných planet, jednou týdně, zdarma. Datum narození na začátku nepotřebujeme, stačí klepnout na znamení.

## 1. Karty: oddíl „Podle tradice“
| Tradice | Karet z 88 | Co říká | Zdroj pro vlastní texty |
|---|---|---|---|
| Západní | 12 | znamení, živel, vládnoucí planeta | volná díla a přehledy |
| Řecká (Ptolemaios) | 50 | hvězdy mají povahu planet | překlad Ashmand 1822, volné dílo |
| Babylonská | 17 | předchůdci zvěrokruhu, znamení pro zemi | jen fakta, nové překlady chráněné |
| Indická | 12 znamení, 19 s „noclehem“ Měsíce | Měsíc každou noc nocuje u jiných hvězd; důležitý je ten při narození | překlad 1885 |
| Čínská | 16 a Velká medvědice | 28 úseků nebe, čtyři velká zvířata, hvězda podle zvířete roku | staré texty volné |

- Oddíl dostane **50 karet**, zbylých 38 ne. Tam by to bylo vymyšlené.
- Rozsah asi 100 až 150 krátkých vět, krát 20 jazyků (odhad). Zatím je dohledaný výklad jen pro Býka. U ostatních karet známe hlavně příslušnost, výklady potřebují další rešerši.
- **Znamení není souhvězdí.** Znamení je dvanáctina dráhy Slunce počítaná od jara, souhvězdí jsou skutečné hvězdy. Zemská osa se pomalu stáčí, takže se proti sobě posunuly asi o jedno (v průměru 27°). Slunce navíc prochází i Hadonošem (letos 1. až 18. 12.), který znamením není. Tuhle větu dostane každá z 12 karet. Hra vždy napíše, jestli mluví o znamení, nebo o skutečné obloze. První verze příkladu to pletla: Venuše je ve znamení Štíra, ale na obloze stojí ve Vahách.
- Každá věta začíná „Podle…“. Nic o zdraví, penězích a osudu.

## 2. Horoskop: tři cesty
| | 1. Hotové věty podle skutečných planet | 2. Model v telefonu | 3. Server s Claude |
|---|---|---|---|
| Cena na hráče měsíčně | 0 | 0 | denně 1,6 centu, týdně 0,2 centu (Haiku 5.5), k tomu server |
| Pro 100 000 hráčů měsíčně | 0 | 0 | denně asi 1 590 USD, týdně 230 USD |
| 20 jazyků | ano | Apple 13 z 20, bez češtiny | ano, kvalita u nás neměřená |
| Bez internetu | ano | ano | ne |
| Co odejde z telefonu | nic | u Applu nic | znamení nebo datum, jazyk a IP adresa |
| Obchody | nejjednodušší | **Google zakazuje v appkách, kam mají přístup lidé pod 18; hra je 13+** | souhlas s předáním AI, tlačítko „nahlásit“ |
| Když text vyjde špatně | zachytí se před vydáním | nikdo ho předem neviděl | jde vypnout, hráč ho už mohl číst |
| Stavba, AI minuty (odhad; cesta 1 Továrna, 2 a 3 Výzkum) | 85–120 | 120–180 a k tomu cesta 1 | 60–120 a server |

**Doporučuji cestu 1.** AI texty napíše a druhá AI zkontroluje předem, telefon je jen skládá. Asi 160 celých vět, v 20 jazycích 3 200. **Nejsilnější důvod proti:** po čase se začnou opakovat. Proto týdně, ne denně, a poslední věta je vždy o skutečné obloze, která se mění.
**Apple** nové appky na věštění přijímá, jen když jsou výrazně jiné. Horoskop proto nepatří do názvu, popisku ani na první snímky v obchodě.

**Příklad (Býk, 28. 12. až 3. 1., polohy spočítala hra):**
> Slunce je ve znamení Kozoroha. Podle tradice je to země jako Býk a mluví se u něj o trpělivosti.
> Venuše, která podle tradice Býku vládne, je ve znamení Štíra, přesně naproti. Čte se to jako pozvánka víc naslouchat druhým. Na skutečné obloze ji ráno najdeš ve Vahách.
> Měsíc ubývá, noci budou tmavší. Najdi skutečného Býka: ve 20 hodin je vysoko na jihovýchodě. Poznáš ho podle oranžového Aldebaranu.

Směr a hodina se počítají podle místa: v Jakartě je Býk na severovýchodě. Bez světla za přečtení (oslabilo by nové ceny) a bez vlastních oznámení.

## 3. Obloha narození a Moje noc
- **Jedna funkce, ne dvě.** Placená Moje noc už datum, čas, místo, planety i Měsíc umí. Přibude v ní jen nápověda „třeba noc, kdy ses narodil/a“ a při zapnuté vrstvě, ve kterém znamení byl Měsíc.
- Datum se ukládá na jednom místě v profilu a čtou ho obě funkce. Moje noc se ptá na „noc, kterou chceš vidět“. Že jde o narození, vědět nepotřebuje, takže ani tady nezjistíme věk. Předvolba se proto nabídne jen slovem v nápovědě.
- **Bez času jen to, co jde určit.** Příklad: 14. 5. 1994 přešel Měsíc během dne z Blíženců do Raka. Hra pak ukáže obě možnosti a nic nedopočítá. Ascendent bez času neukáže vůbec.
- **Únik, který je potřeba ošetřit už dnes:** datum i místo z Moje noc se podle kódu ukládají k postupu, a ten je celý v přenosovém kódu. Kdo kód někomu pošle, pošle i je. Návrh: do kódu je nedávat, nebo to napsat u tlačítka. Zálohu telefonu do iCloudu a Googlu jsem neověřovala.

## 4. Onboarding
### „Co tě na obloze láká?“
Tři odpovědi: **Hvězdy a vesmír · Znamení a horoskop · Obojí**, pod nimi **„Chci jen kreslit“** místo Přeskočit. Vojtovy čtyři (astronom, nadšenec do hvězd, astrolog, nadšenec do horoskopů) se liší hlavně tím, jestli člověk chce znamení, nebo ne. „Jsem astronom“ by mnoho lidí o sobě neřeklo.
| | Hvězdy, nebo jen kreslit | Znamení | Obojí |
|---|---|---|---|
| Vrstva | vypnutá | zapnutá | zapnutá |
| Karta | jako dnes | „Podle tradice“, jedna zvolená tradice, ostatní za klepnutím | stejně |
| Znamení týdne, znamení v profilu | ne | ano | ano |
| Pořadí souhvězdí | podle místa | znamení brzy | znamení brzy |
| Kreslení, světlo, obtížnost, ceny, oblohy, oznámení | **stejné** | **stejné** | **stejné** |

### Kdy se ptát
- **A: na začátku.** Asi pět klepnutí před prvním tahem a první souhvězdí může být těžké.
- **B: po prvním souhvězdí (doporučuji).** Na obrázku je Kasiopeja pro Prahu, na jihu to bude první souhvězdí tamního nebe. Hráč už ví, co hra je, a otázka je odměna, ne překážka.
Kolik lidí by na otázce odešlo, doložené není. Změřit v uzavřeném testu.

### Datum, nebo znamení
**Neptat se na datum, ale nechat vybrat znamení z 12 obrázků.** Kdo ho nezná, zadá den a měsíc. Rozdělaný krok hra uchová. Nezjistíme tak věk. Podle amerických pravidel totiž odpověď s rokem pod 13 znamená, že o dítěti víme a nesmíme mu dát běžnou reklamu (můj výklad, ne právníka). Minie navrhla ptát se na datum jen zájemců o znamení: směr je správný, výběr znamení je ještě kratší.

### Moje znamení
- **Opravdu lehká, jeden tah:** Beran a Panna. Přijdou hned jako druhé souhvězdí.
- **Dva krátké kousky:** Býk, Rak, Váhy. Přijdou jako poslední z první pětice.
- **Větší, dva kousky, 9 a 11 hvězd:** Kozoroh a Vodnář. Hned po první pětici.
- **Těžká, tři až šest kousků:** Blíženci, Lev, Štír, Střelec, Ryby. Také až po první pětici. Čekají v nabídce tří jako cíl a kreslí se s plnou nápovědou.
- **Pod obzorem:** kreslit jde vždy, hra jen poctivě napíše „teď není vidět, večer ho najdeš od března“. Štír a Střelec v Česku večer celé dost vysoko nevystoupí nikdy.
- „Ukázat na obloze“ musí mít odpověď i pro znamení, které na daném místě nevyjde celé (Štír v Německu i v Česku): ukáže, kolik z něj a kdy vyjde.
- Persony chtěly těžká znamení nejdřív zkrácená. Nenavrhuji to, Vojta chce kreslit vždy celé.
- Cena je stejná jako u jiného souhvězdí na stejném místě v pořadí.

### Tradice podle hráče
Předvybrat podle jazyka, jedním klepnutím změnit. Podle polohy ne: v Praze žijí i Číňané.
- **Čína:** zvíře roku **není souhvězdí** a hra to má říct, jinak hráč roku Buvola čeká, že dostane Býka. Doložené je něco hezčího: každému zvířeti roku patří jedna ze sedmi hvězd Velkého vozu. Hráč tedy klepne na své zvíře, rok nezadává, a dostane skutečnou hvězdu na nebi.
- **Indie:** hvězdy, u kterých byl Měsíc při narození, potřebuje celé datum a často i čas. Patří do Moje noc, ne na začátek. Na začátku indické znamení.
- **Japonsko:** podobné hvězdy podle Měsíce jsou doložené slaběji, zatím nedělat.

### Profil
Znamení jako obrázek, kde je dnes večer, kdy je vidět, jak je daleko a kdy v něm Slunce skutečně je. Hvězdy jednoho souhvězdí jsou různě daleko, proto nejjasnější hvězda a jedno srovnání (Aldebaran 65, Plejády 444 světelných let).

## 5. Persony
Pět umělých hráčů prošlo obě pořadí na obrázcích (všechny hrál jeden agent, je to odhad, ne důkaz).
- **B vyhrálo 4 : 1.** A chtěla jen Sofia, která horoskopy čte denně.
- **Vrstva na začátku vypnutá: 4 z 5.** Sofii stačí, že ji zapne svou odpovědí. Karta s tradicí při vypnuté vrstvě nikoho neruší, protože není vidět.
- **Tři odpovědi stačily třem,** jednomu napůl. Tereze chyběla možnost jen kreslit, tu jsem doplnila. Čtyři Vojtovy odpovědi nepomohly nikomu z pěti.
- **Kvůli týdennímu horoskopu by se vrátila jen Sofia, a to na pár týdnů.** Horoskop tedy nečekejme jako důvod k návratu, je to doplněk.
- Opraveno podle nich: rozdíl znamení a souhvězdí v profilu i horoskopu, jedna tradice na kartě, směry podle místa. Obrázky jsou už po opravě, persony viděly předchozí.

## 6. Otázky pro Vojtu
1. **Onboarding:** A) otázka na začátku, B) po prvním souhvězdí *(doporučuji)*, C) neptat se, vrstvu nabídnout jen v profilu.
2. **Horoskop:** A) hotové věty, týdně, zdarma *(doporučuji)*, B) přes server, denně a pokaždé jinak, C) žádný horoskop, jen karty a znamení v profilu.

Třetí otázka je u vize (VIZE.md).

## 7. Pracnost (odhad Továrny 23. 12.)
| Část | AI minuty | Na čem to stojí |
|---|---|---|
| Otázka, výběr z 12 znamení, vypínač | 35–50 | až po nových cenách a seznamu prvních souhvězdí |
| „Podle tradice“ na 50 kartách, znamení v profilu | 70–110 | výklady se zdroji pro 49 karet dodá Výzkum, **v odhadu nejsou** |
| Týdenní horoskop ze 160 celých vět | 85–120 | oddělit data planet od placené Moje noc, dopočítat znamení planet a otestovat hranice |
| **Celkem** | **190–280** | s překlady a druhou kontrolou, souběžně kratší |

Hindštinu, thajštinu a arabštinu má před vydáním přečíst rodilý mluvčí. Únik data a místa přenosovým kódem Továrna v kódu potvrdila, oprava je v plánu hned po cenách.

## 8. Co ověřené není
Kvalita textů ve 20 jazycích, výklady pro 49 dalších karet, chování konkurence (appky jsem neinstalovala), právní výklad. Pracnost je odhad, nic se nezkoušelo stavět.
