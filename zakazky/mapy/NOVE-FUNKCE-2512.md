# Mapemo: čtyři nové funkce (25. 12. 2026)
Vojta 25. 12. přes hlavní Minii: „Ano platí“ (postavit hned 1, 2, 5 a 6; Výpravu nestavět, zkoušku dělá Výzkum; Celý kout později).
Obrázek: `~/minie/data/hlaseni/mapemo-navrhy-2026-12-25.jpg`. Podklad: `~/kod/vyzkum/prilezitosti/kola-appek/2026-12-25/MAPEMO.md`. Větev `spojeni` po dokončení OBTIZNOST-DRUHY-DEN.

Každá funkce má **vlastní přepínač** v `app/prepinace.js` (`KAM_PRISTE`, `CO_TO_BUDE`, `DENIK`, `VZPOMINKA`) a vlastní commit. Hotová a otestovaná = zapnutá (hraje se v TestFlightu), nedodělaná = vypnutá. Vypnutá = hra přesně jako dnes, hlídá test. Pořadí stavby 6, 5, 1, 2: každá jde do main sama.

**6 Vzpomínka z karty.** Po zopakování země (ne po prvním nakreslení) jedna krátká věta z její karty na výsledku, jen když je karta odemčená. Mezi návštěvami se střídají, stejná věta se nevrací hned. Hotové znění z karet, nic nového nepsat. Zdroj je na kartě, klepnutí ji otevře. Kde se nevejde nad tlačítka, neukáže se. Nikdy zároveň s řádkem o nové kartě.

**5 Deník atlasu.** Konec dne: počet zemí celého světa, kilometry nakreslených hranic, kolik zemí umí bez bodů, a jedna věta, co se dnes zlepšilo (první tři hvězdy, těžší stupeň, víc procent). Kilometry počítej z obrysů, které už ve hře jsou, zaokrouhli a říkej „asi“; společnou hranici dvou nakreslených zemí nezapočítej dvakrát. Když se nic nezlepšilo, větu vynech. Žádná série dnů, žádná výčitka. Nahrazuje dnešní řádky, nepřidává se k nim.

**1 Kam příště.** Když je opakování hotové a smí se přidat nová země: výběr ze tří (soused nakreslené · jiný soused, nejlíp od jiné země · úplně jinde), u každé tvar, jméno a proč („soused Turecka“). Vybraná se ukáže na mapě, pak jedno hlavní tlačítko „Kreslit Řecko“. Výběr drží celý den, ať se po zavření nemění. Platí všechny dnešní brzdy (kolik zemí za den, tři čekající zpaměti, zámky světadílů), nic se neobchází. Nahrazuje nabídku jedné nové země v kartě Dnes a na konci dne, úvodní výběr první země zůstává. Když jsou k dispozici méně než tři, nabídne kolik je.

**2 Co to bude?** Obrys se kreslí sám, hráč vybírá ze čtyř zemí. Čím dřív, tím líp. Nabídka na konci dne nebo v kartě Dnes, když už nic jiného nečeká; nejvýš jednou denně, kolo trvá asi 20 sekund, jde kdykoli odejít. Tři špatné možnosti jsou podobně velké nebo sousední, ne nesmysly; mezi zeměmi, které hráč už viděl, a pár nových. Špatná odpověď nic nebere, obrys jede dál a hráč zkusí znovu. Neovlivní učení ani rozvrh, jen se uloží nejlepší čas. Bez spěchu: omezený pohyb kreslí po kusech bez animace a čtečka dostane slovní nápovědu místo obrysu (poloha, sousedé), jinak ji hrát nejde. Správná země nabídne „Přidat do atlasu“ jen když to brzdy dovolí. Vybírej jen země, které hra vydává, hranice jako všude jinde.

## Společné
- **Soulad s druhým dnem:** nová země je po výběru „jen obtažená“ a platí pro ni OBTIZNOST-DRUHY-DEN. Hádání není nakreslení.
- Na obrazovce nejvýš jedno zelené tlačítko, v kartě jedna akce. Konec dne nesmí mít víc než tři tlačítka: přednost má Kam příště, pak města, pak Co to bude?. Co se nevejde, počká na jindy.
- Vzhled jen ze Smaragdu. Texty ve všech 20 jazycích, čísla a seznamy přes `Intl`.
- Start 1150 kB se nezvedá: každá funkce je vlastní soubor načítaný až potom.
- Uložený postup z TestFlightu beze ztráty, nová pole zpětně slučitelná. Rozvrh, hodnocení a `jadro/` se nemění. Žádné nativní soubory.
- 360 × 800, 390 × 844, tablet na šířku, písmo 200 %, čtečka, klávesnice, arabština zprava (jazyky mimo cs a en jen v náhledu).
