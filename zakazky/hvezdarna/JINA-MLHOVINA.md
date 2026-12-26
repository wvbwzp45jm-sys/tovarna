# Pokaždé jiná mlhovina (Mirasky, zadání 26. 12. 2026)
Podklad: ~/kod/vyzkum/prilezitosti/kola-appek/2026-12-25-kolo2/MIRASKY.md bod 5 (obrázek vedle, pátý sloupec). Dnes se obden vrací jediná mlhovina, vybraná napořád (`stav.mlhovina`).

## Co se změní
Každý večer s Mlhovinou je jiný objekt, ze souhvězdí, které hráč už nakreslil, přednost má nedávno nakreslené a ještě neviděné. Po odkrytí hra řekne jméno a jednu větu, čím je zvláštní. Barva a tvar záře odpovídají skutečnosti.

## Pravidla (rozhodla Továrna)
1. Mění se jen který objekt, jeho vzhled, jméno a věta. Kdy Mlhovina přijde, hlazení, počet hvězd, světlo a měření zůstávají. Hvězdy pod prachem jsou dál náhodné; netvrdíme, že jejich rozmístění je skutečné.
2. Výběr: napřed neviděné z hotových souhvězdí (naposledy nakreslené první), potom nejdéle neviděná. Nikdy dvakrát po sobě stejná, když jsou na výběr dvě. První Mlhovina hráče se vybere jako dnes.
3. Na výsledku jméno, věta a „Mlhoviny: 4 z N“. N = kolik jich je v seznamu, i z nenakreslených souhvězdí.
4. Kresba, ne fotka. Nikde se nevydává za snímek.
5. Rozehraným hráčům se nic neztratí; chybějící nebo poškozená hodnota = zatím viděl jen svou `stav.mlhovina`.
6. Přepínač JINA_MLHOVINA = false ve vydani.js, zapnuté jen ve zkušebním sestavení, Developer to umí vypnout. Vypnuté = chování jako dnes, do puntíku.
7. Nic neposílá hráče ven, nic neodchází z telefonu. Žádné nové stahování.

## Formát (dohoda autorky a vývojářky)
- `hra/mlhoviny/seznam.json`: {"M 42": {"typ": "emisni"|"reflexni"|"obe"|"hvezdokupa", "tvar": "oblak"|"prstenec"|"dvojlalok"|"pruh"|"bublina"|"vejir", "zdroj_typ": "…jen v podkladech, ne tady"}} (zdroje do hry nepatří, klíč zdroj_typ vynechat).
- `hra/mlhoviny/<jazyk>.json` (20 jazyků jako hra/texty): {"M 42": {"jm": "Mlhovina v Orionu", "veta": "…"}}. Objekt, který v seznamu není, se nehraje.
