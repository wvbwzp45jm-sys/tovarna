# Mirasky: otázka po prvním souhvězdí a znamení v profilu (25. 12. 2026)
Podklad: `navrhy/volby-24-12-e-znameni.md` (pravidla, soukromí) a `navrhy/znameni-a-horoskop.md` oddíly 1 až 3 (vzhled), snímky `navrhy/znameni-snimky/`, texty `podklady/znameni-horoskop/`. Tady je jen to, co se liší.

- **Kde:** `~/kod/mirasky-znameni`, větev `znameni` z main `9294892`. `~/kod/mirasky` se nedotýkej.
- **Vypínač** `ZNAMENI` vzorem `PRENOS` (`hra/vydani.js`, Developer), výchozí vypnuto. Vypnuté = nikde řádek, otázka ani zmínka, v ostrém sestavení nejde zapnout.
- **Horoskop se nestaví:** žádný týden, výklad, kruh ani výpočet planet. Řádek „Tvůj týden podle tradice“ v profilu není a vypínač se jmenuje jen podle znamení. Slovo horoskop není v žádném textu téhle části.
- **Datum narození se nikdy neukládá ani neloguje.** Pole jen den a měsíc, po zavření prázdná. Testy podle podkladu: uložení, záloha, přenosový kód, konzole, vzkaz.
- **Řádek „Teď na obloze“:** věta z dnešního výpočtu viditelnosti pro místo hráče. Když je znamení pod obzorem nebo u Slunce, věta to řekne. Klepnutí natočí oblohu na souhvězdí, jen když je nad obzorem. Test: Praha, Sydney, Singapur, Ushuaia v průběhu roku, žádný případ bez věty.
- **Texty** jen česky a anglicky v líném souboru, ostatní jazyky náhradou angličtinou, dokud je funkce vypnutá. Překlad až později.
- Otázka se neukáže zároveň s jinou nabídkou (Jasná noc, meteory, hudba, upozornění, Okolí): nejvýš jedna najednou, ostatní počkají.
- **Rozpočet:** `hra.js` má 285 951 z 286 720 B. Nový kód do líného `hra/znameni.js`. Potřebné místo uvolni přesunem kusu, který se při startu nepoužívá, do líného modulu beze změny chování, samostatným commitem s testy. Cíl: po dodání aspoň 3 kB volných. Strop neměnit.
- Rozehraným hráčům se nic neztratí, stará uložení z `testy/stara_ulozeni.json` projdou.
- Žádné nativní změny, balíčky, sit-sdk ani Smaragd. Necommitovat `data/vystup/*.json`, `project.pbxproj`, `swiftpm/`, `node_modules`.
- **Hotovo:** commity, celá sada testů čistá s vypnutým i zapnutým přepínačem, vlastní proklikání (nový hráč, rozehraný hráč, každá odpověď, „Neznám ho“, hranice znamení, změna v profilu, vypnutí), 390 px, 320 px s písmem 200 %, na šířku, arabsky. Snímky do `~/minie/data/hlaseni/mirasky-znameni/`, sestavení do `~/kod/mirasky/dist/znameni/`.
