# Mirasky 24. 12., balík E: otázka, znamení v profilu a týdenní horoskop

Zdroj: ZIVE-ZADANI.md volby 8 a 9; texty a pravidla `podklady/znameni-horoskop/README.md` (přečíst celé), vzor výběru `sloz.py`. Až po balíku D a **až ukázku uvidí Vojta (přes Minii)**. Do té doby se dá stavět jen výpočet s texty jako daty, nic se nepřekládá.
Nový líný modul `hra/znameni.js`, texty `hra/znameni/<jazyk>.json` mimo hlavní slovník.

- **Otázka** jednou po prvním dokresleném celém souhvězdí, až po oslavě a výsledku. Jde přeskočit a změnit v profilu. Rozehraná hra se ptá také jednou, ve stejném místě po příštím souhvězdí. Kreslení se podle odpovědi nemění.
- Kdo zvolí jen hvězdy nebo „Chci jen kreslit“, znamení, horoskop ani datum nikde nepotká.
- **Datum narození se nikdy neukládá** (Výzkum b3a17fc). Den a měsíc slouží jen k výpočtu znamení, pak se zahodí: ani do `meta`, úložiště, přenosového kódu, zálohy, konzole, statistik nebo vzkazu. Hra to slibuje větou „Podle nich najdu tvoje znamení a neuložím je.“ Nepovinné, jde vybrat rovnou znamení. Test: po výběru podle data není datum nikde v uložení, v kódu ani v záloze a pole je po zavření prázdné.
- **Uloží se jen znamení a odpověď na otázku.** V přenosovém kódu být smí, v událostech analytiky a ve vzkazu ne (test). „Začít jako nový uživatel“ je smaže.
- **Znamení v profilu:** obrázek souhvězdí, kde je teď na obloze, karta. Celé vypínatelné.
- **Horoskop** jednou týdně, bez serveru a AI, zdarma. Výběr závisí jen na datu a znamení, počítá se od 28. 12. 2026, stejný týden = stejný text. Planeta, která v týdnu mění znamení, se vynechá. Vysvětlivka „podle tradice“ je vidět vždy.
- **Test shody** se `sloz.py` na všech 104 týdnech × 12 znameních (`polohy-104.json`).
- **Věta o hráčově souhvězdí** (`vecer`, `noc`, `rano`, `slunce`, `necele`, `nizko`): výběr není naprogramovaný. Udělat z dnešního výpočtu viditelnosti, prahy do parametrů a do testu Praha, Sydney, Singapur a Ushuaia v průběhu roku. Každý stav aspoň jednou, žádný případ bez věty.
- **„Klepni a ukážu ti, kterým směrem.“** (`souhvezdi.vecer`, druhá věta): klepnutí otevře mapu oblohy na hráčově souhvězdí. Když to v první verzi nebude, použít kratší znění z Výzkumu: „Tvoje souhvězdí svítí hned po setmění.“ / „Your constellation shines right after dark.“
- Hadonoš není znamení, ale Slunce jím prochází: `rozdil` musí umět i jeho.
- Žádné upozornění na horoskop.

Vzhled od Designu. Tři umělí hráči: kdo horoskopy čte, kdo je odmítá, astronom.

## Vzhled (24. 12.)
`navrhy/znameni-a-horoskop.md`, snímky `znameni-snimky/`. Platí celý. Navíc:
- Kdo zvolil hvězdy nebo kreslení, má v profilu jen řádek „Co tě na obloze láká?“, který otázku otevře znovu. Slova znamení ani horoskop v něm nejsou.
- Vysvětlivka týdne je nahoře pod datem (místo README, které ji má dole).
- Texty jen z aktuálních `cs.json` a `en.json` (7e526ec), sedm popisků je v oddílu `otazka`. Na snímcích jsou staré věty a pracovní němčina, nepřebírat.
- Překládat až po Vojtově ano k tónu horoskopu. Překladatelkám napsat, že `datum_mesic` je kalendářní měsíc, ne těleso.
