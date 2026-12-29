# Mapemo eb6ec9b: Chiara (podle Dewi A), 32, Bologna, italština, 375×667 (syntetický uživatel, 29. 12. 2026)
Tahy jsou syntetické lomené čáry, přesnost prstu z nich posoudit nejde. Panel byl skrytý, plynulost a zvuk nehodnotím.

## Log kroků
| # | Vidím / čekám / mate mě | Akce | SEQ |
|---|---|---|---|
| 1 | „Iniziamo da casa tua: Italia.“ Hned vím, co mám dělat. | Inizia | 7 |
| 2 | „Solleva il dito quando vuoi e continua dove finisce la linea.“ Přesně pro mě. | půlka Itálie, dítě, nové načtení | 7 |
| 3 | Čára i země na místě. „La tua linea non è ancora arrivata.“ Kam měla dorazit? | dokreslím, uzavře se sama | 6 |
| 4 | „1 di 3“, ještě Sicílie. Myslela jsem, že mám hotovo. | půlka Sicílie, šipka zpět | 5 |
| 5 | Atlas: „Hai un disegno non finito: Sicilia. La tua linea è ancora lì.“ Úleva. | Continua a disegnare | 7 |
| 6 | Sardinie, „Unisci le isole“, Itálie pohromadě. Ani hvězda, ani karta. | Alla mappa | 5 |
| 7 | „Dove vai adesso?“ Tři sousedé s obrysem. | Austria, půlka, nové načtení, čára tam je | 7 |
| 8 | „Cancella“ smaže čáru a nabídne „Recuperala“. | smažu, kreslím znovu: 3★, 100 % | 6 |
| 9 | „Scheda sbloccata: Austria“ | čtu kartu: fotka, tři odstavce | 6 |
| 10 | (pozdní stav) Co je dnes nového? Scegli il prossimo paese, Schede, seznam. | hledám v nabídce, v seznamu i na mapě Itálie | 2 |
| 11 | Kout otevřel technik: prázdný papír, „Disegna a memoria: Austria.“ | nedotáhnu a zvednu prst: čára leží, hra mlčí | 4 |
| 12 | Odejdu a vrátím se, čára tam je. Po novém načtení je papír prázdný. | začínám od nuly | 1 |
| 13 | Rakousko a Česko hrubě, uzavřely se samy. Slovensko jako čtverec vlevo dole: 1★. | Riprova | 5 |
| 14 | Podruhé pořádně: 2★, „va 45 km più in là, direzione sud“. | Vai all'atlante | 5 |

## Úkoly
| Úkol | Našla sama | Pochopila | Dokončila | Důkaz |
|---|---|---|---|---|
| 1. První země a přerušení | ano | ano | ano | po načtení stejná čára i místo (kroky 2–3) |
| 2. Druhá země a karta | ano | ano | ano | Rakousko 100 %, karta přečtená |
| 3. Tutto l'angolo | **ne** | ano | ano, dva pokusy (1★ a 2★) | před prvním dohraným koutem na něj v atlasu není tlačítko |
| 4. Dvakrát zavřít a vrátit se | ano | ano | země ano, **kout ne** | Itálie, Sicílie, Rakousko drží; kout po načtení prázdný |

Uzavření pochopila: čára vrácená k začátku se uzavře, tlačítko nehledala. Špatná země: 1★ ano, rada jen napůl užitečná (chyba 4).

## Chyby
1. **Závažná: rozdělaný kout se po novém načtení ztratí.** Tlačítko Tutto l'angolo dole v atlasu → nakreslit půlku Německa → načíst stránku → hra je v atlasu bez zmínky o rozdělané kresbě → Tutto l'angolo → prázdný papír. Zopakováno třikrát (dvakrát vstup přes technika, jednou tlačítkem). Zmizí i celá hotová země: Rakousko hotové, Česko napůl, po načtení zase „Disegna a memoria: Austria“. Odchod šipkou bez načtení čáru drží. Běžné země přerušení přežijí.
2. **Střední: kout před prvním dohráním nejde najít.** Připravený stav 40 z 41 zemí, domov IT: v atlasu, v nabídce Dove vai adesso? ani na kartě Itálie není. Po dohrání koutu, který otevřel technik, se tlačítko dole v atlasu objevilo. Může to být podmínka hry nebo vlastnost připraveného stavu, příčinu neznám.
3. **Střední: o rozdělaném koutu atlas mlčí** i po odchodu šipkou. U běžné země přitom napíše „Hai un disegno non finito“. Totéž hlásí Lukáš.
4. **Drobná: rada u úplně špatné země míjí hlavní chybu.** Slovensko jako velký čtverec jihozápadně od Rakouska → „Slovacchia: in realtà è più piccolo.“ O tom, že patří na východ, nic. Fialový obrys to ale ukáže.
5. **Drobná: nedotažená čára v koutu nemá nápovědu.** Text zůstane stejný. Běžná země řekne „Continua dalla fine della tua linea fino all'inizio.“

K ověření: `jdi('kout',{id:'francie+italie+svycarsko'})` skončil třikrát v atlasu, i po novém načtení. Kouty cesko+rakousko+slovensko a cesko+nemecko+rakousko se otevřely. Nevím, jestli je špatně id, nebo kout s Itálií chybí.
Prostředí, ne hra: třikrát ERR_CONNECTION_RESET, u prvních dvou ověřeno, že šlo o tokeny.css; hra byla bez vzhledu. Jiná chyba v konzoli není.

## Jazyk (doslova → návrh)
- „Slovacchia: in realtà è più piccolo.“ → „più piccola“. Chyba rodu.
- „Disegna a memoria: Austria. Dove vuoi, andrà al suo posto da solo.“ → „Disegna l'Austria a memoria. Falla dove vuoi: andrà a posto da sola.“ Chyba rodu a useknutá věta.
- „I pezzi sono al loro posto. Le piccole si sono aggiunte da sole.“ → „Le isole più piccole si sono aggiunte da sole.“ „Le piccole“ zní jako holčičky.
- „Esercita un pezzo“ → „Allenati su un tratto“
- „Tutto l'angolo“ → „Tre paesi vicini“. „Angolo“ je roh místnosti, z názvu nepoznám, co to je.
- „La tua linea non è ancora arrivata.“ → „La linea non è ancora chiusa.“
- „va 45 km più in là, direzione sud“ → „va spostata di 45 km verso sud“
- „Austria: ripasso domani“ → „Domani ripassi l'Austria“
- „Annulla“ vedle „Cancella“: obojí může znamenat zrušit → „Indietro di un tratto“ a „Cancella tutto“

## Výtky (názor)
1. V koutu se bojím začít: dítě se ozve a kreslím znovu tři země.
2. Tlačítko koutu je šedý text až pod celým seznamem.
3. Itálie jsou tři kreslení a na konci žádná hvězda ani zmínka o kartě. U Rakouska obojí je.
4. Riprova v koutu začíná od nuly, i když je špatně jen jedna země ze tří.
5. Zelené „Controlla così“ hned po návratu láká odevzdat půlku země.
6. Na kartě je pod nadpisem „Storia“ i poloha Vídně a výška hory, to není historie.

## Co potěšilo
- Přerušení u běžné země: čára drží a atlas to řekne slovy. Smazání jde vrátit („Recuperala“).
- „Uno stivale alto con il tacco, che dà un calcio alla Sicilia.“ Zní to italsky a s humorem.
- Uzavření bez tlačítka a obrys skutečné hranice přes moji kresbu.

**Hlasem Chiary:** „Mentre allatto è perfetta: poso il telefono e ritrovo la linea. Ma nell'angolo ho perso tutto, e lì ho chiuso.“

Nezkoušeno: kout s Itálií, Ora solo con i punti, Esercita un pezzo, Città, 3★ v koutu, Controlla così, další den. Klíče hry v localStorage na portu 18803 jsem na konci smazala.
