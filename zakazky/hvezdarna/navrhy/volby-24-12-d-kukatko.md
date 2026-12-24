# Mirasky 24. 12., balík D: Okolí (Kukátko)

Zdroj: ZIVE-ZADANI.md verze 5, volba 2; NAVRH-NEBE-A-OKOLI.md oddíl 2, možnost 1. Obrázek `navrhy/nebe-a-okoli/okoli.png` vlevo. Až po balíku C. Nový líný modul `hra/okoli.js`.
**Přesná pravidla: `PODKLAD-V5-STUPNE-NAVSTEVA-KUKATKO.md` oddíl 4, sousedé `podklady/prvni-navsteva-okoli/sousede.json` (šest ke každému souhvězdí). Kde se liší od textu níž, platí podklad.**

- Dobrovolné tlačítko na výsledku celého souhvězdí. Kdykoli jde odejít, prohrát nejde, nic se nekreslí.
- Kroužek stojí uprostřed, prst posouvá oblohu pod ním. Uvnitř jsou hvězdy jasné, mimo tlumené.
- Když je v kroužku kus souseda, rozsvítí se jeho tvar, jméno a nejjasnější hvězda. Dole „Sousedé: 1 ze 6“.
- **Bez světla.** Nalezený soused zůstane ztlumeně na mapě a přijde do nabídky tří, když je mezi dalšími dvanácti. Cena se nemění.
- Souseda nesmí jít nabídnout dřív, než dovolí pravidla výběru (rozdělané a šetřené souhvězdí mají přednost).
- Klávesnice (šipky posouvají), čtečka ohlásí nalezeného, omezený pohyb bez dojezdů.
- Zavírání, Zpět a uložení nálezů i při odchodu uprostřed.

Hotovo: testy sousedů pro všech 88 souhvězdí i okraje oblohy (póly, 0 h rektascenze), tři umělí hráči. Vzhled potvrdí Design.

## Vzhled a kde se podklady rozcházejí (24. 12. dopoledne)
Vzhled: `navrhy/orientace-a-kukatko.md` oddíl 2. Platí celý, kromě:
- **Počet sousedů** je ze `sousede.json` (šest), ne z makety.
- **Pomoc po 5 s je duch prstu, ne šipka** (Design, konec `orientace-a-kukatko.md`): ukazuje, **kam táhnout prstem**, ne kde soused leží. `.sipka-mimo` tu nepoužívat, jinde znamená „leží tam“.
- **Nalezeno:** hvězda na čáře souseda v kroužku 0,4 s, až po prvním posunu nebe. Klepnutí na jasnou hvězdu souseda ho najde také. **Dva v jednom tahu: ukázat obě jména**, druhé nesmí přepsat první (Výzkum 267b094). Svítí **oba**, jména pod sebou, první ten blíž středu, bez řádku o hvězdě; místo pro dva řádky je stálé (Design, konec `orientace-a-kukatko.md`).
- **Nález uložit hned.** Po novém načtení musí sedět počet i jména, test na to. V prototypu spadl ze 4 na 0 a hráč skončil.
- Nápověda tahu nesmí vést k už nalezenému sousedovi ani zakrývat jeho jméno. Jméno neleží na cizím obrazci, hlavně při 200 %.
- „Další soused“ pro čtečku a ovládání bez tahu podle podkladu Výzkumu.
- Vstup je řádek „Co je vedle?“ na výsledku, stejný řádek i na kartě souhvězdí.
