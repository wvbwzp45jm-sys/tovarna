# Mirasky: společné obrazovky ze Smaragdu (25. 12. 2026)
Schválil Vojta 24. 12. („Schvaluju“, „Společná hvězdička ano“). Větev `spolecne` v `~/kod/mirasky-spolecne`.
Pravidla: `~/minie/projekty/design-system/README.md`, oddíly „Společné obrazovky her a appek“ a „Karta věci“. Vzor stavby: Nastavení, obchod a Developer v `~/kod/mapy/app/` a `~/minie/projekty/tovarna/nahledy/mapemo-vzhled/`. Přehled odchylek: `~/minie/data/hlaseni/smaragd-obe-hry-2026-12-25.md` (C1 až C3).

**Všechno za jedním přepínačem `SPOLECNE`, výchozí vypnuto,** stejným způsobem jako znamení a přenos (vývojářské menu ho umí zapnout pro zkoušku). Vypnuto = hra vypadá a chová se přesně jako dnes, doloženo testem.

1. **Nastavení (C1):** skupiny a pořadí Zvuk a vibrace, Čtení a pohyb, Hra (připomínky poslední), Aplikace, verze dole. Všechny dnešní volby zůstávají, žádná se neztratí ani nezmění význam. Titulky a zdroje zůstanou dosažitelné.
2. **Smazat postup (C2):** ve vlastní kartě, vždy s potvrzením, které říká, co zmizí a že to nejde vrátit. Smaže jen postup hry. Nákupy, jazyk a volby Nastavení zůstávají, o nákup nikdo nepřijde. Potvrzovací tlačítko nesmí ležet tam, kde bylo první.
3. **Karta souhvězdí (C3):** nejvýš dvě tlačítka, „Zmapovat znovu“ jako řádek dál.
4. **Obchod:** pořadí a stavy podle tabulky. Obchod zůstává vypnutý, nákupy jen zkušební atrapa.
5. **Developer:** pořadí skupin podle tabulky, anglicky. Žádná dnešní funkce nezmizí.
6. **Konec onboardingu:** jen porovnej s pravidlem a oprav, co nesedí; průběh prvního dne neměň.
7. **Hvězdička** ze společné sady (`hvezda`, `hvezda-plna`). Když je tvar už shodný, jen napiš.
8. **Zdroje bez holých adres** i u Messierů, rojů, obchodu a Slavných nocí. V main je na to pomocník `citace` v `hra/stranky.js`, použij ho. Tohle jediné platí i bez přepínače.

Meze: žádné nativní soubory, balíčky ani projekt Xcode. `hra.js` má strop 286 720 B a volných asi 2,4 kB, nový kód patří do modulů načítaných až potom. Uložený postup hráčů z TestFlightu se nemění. Nové texty ve všech jazycích hry. Horoskop, znamení, reklama a měření zůstávají vypnuté. Hlavní tlačítko přilepené dole zůstává.
