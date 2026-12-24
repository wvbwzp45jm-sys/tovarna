# Mirasky 24. 12., balík E: otázka, znamení v profilu a týdenní horoskop

Zdroj: ZIVE-ZADANI.md volby 8 a 9; texty a pravidla `podklady/znameni-horoskop/README.md` (přečíst celé), vzor výběru `sloz.py`. Až po balíku D a **až Minie schválí znění textů**. Do té doby se dá stavět jen výpočet s texty jako daty, nic se nepřekládá.
Nový líný modul `hra/znameni.js`, texty `hra/znameni/<jazyk>.json` mimo hlavní slovník.

- **Otázka** jednou po prvním dokresleném celém souhvězdí, až po oslavě a výsledku. Jde přeskočit a změnit v profilu. Rozehraná hra se ptá také jednou, ve stejném místě po příštím souhvězdí. Kreslení se podle odpovědi nemění.
- Kdo zvolí jen hvězdy nebo „Chci jen kreslit“, znamení, horoskop ani datum nikde nepotká.
- **Datum narození** jen den a měsíc, nepovinné, jde vybrat rovnou znamení. Zůstává v telefonu: nikdy do přenosového kódu, statistik, vzkazu ani záznamu chyb. Totéž pro vybrané znamení a odpověď na otázku (přísnější výklad, po přenosu se to v profilu vybere znovu). „Začít jako nový uživatel“ to smaže.
- **Znamení v profilu:** obrázek souhvězdí, kde je teď na obloze, karta. Celé vypínatelné.
- **Horoskop** jednou týdně, bez serveru a AI, zdarma. Výběr závisí jen na datu a znamení, počítá se od 28. 12. 2026, stejný týden = stejný text. Planeta, která v týdnu mění znamení, se vynechá. Vysvětlivka „podle tradice“ je vidět vždy.
- **Test shody** se `sloz.py` na všech 104 týdnech × 12 znameních (`polohy-104.json`).
- **Věta o hráčově souhvězdí** (`vecer`, `noc`, `rano`, `slunce`, `necele`, `nizko`): výběr není naprogramovaný. Udělat z dnešního výpočtu viditelnosti, prahy do parametrů a do testu Praha, Sydney, Singapur a Ushuaia v průběhu roku. Každý stav aspoň jednou, žádný případ bez věty.
- Hadonoš není znamení, ale Slunce jím prochází: `rozdil` musí umět i jeho.
- Žádné upozornění na horoskop.

Vzhled od Designu. Tři umělí hráči: kdo horoskopy čte, kdo je odmítá, astronom.
