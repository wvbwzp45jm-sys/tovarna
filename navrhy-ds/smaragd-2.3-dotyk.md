# Smaragd 2.3: dotyková plocha 48 dp na Androidu (návrh)

Stav: jen návrh pro relaci Design systém. Smaragd jsem neměnila. Do schválení platí `--dotyk` 44 px. Na Androidu je to známá odchylka od zadání Hvězdárny (ONBOARDING.md, oddíl 7, kritika #7).

**Proč:** Android (Material) chce aspoň 48 × 48 dp, iOS 44 × 44 pt. Smaragd má `--dotyk: 44px`. Mirasky to měří při 100 %: tlačítka v listu a Menu mají 44, tedy pod 48 dp. Týká se to tlačítek Stačí, Teď ne, Vyměnit, lupy Hledat a Menu. Ve hře to bez odchylky od DS opravit nejde. **Návrh, jedna ze dvou variant:**
- (a) v nativní appce na Androidu `--dotyk: 48px` (například přes `html[data-platforma="android"]`);
- (b) neviditelné rozšíření cíle `::after` s `inset: -2px` u `.tlacitko` a `.ikonove`, bez změny vzhledu. Musí se ohlídat, aby se cíle sousedních tlačítek nepřekrývaly (mezera `--m-*` ≥ 4 px).

Varianta (a) je jednodušší a dobře se měří. Varianta (b) nemění rozložení. **Ověření po schválení:** prohlizec.js s prahem 48 na Androidu při 390 a 320 px, 100 a 200 % v cs, ar a hi.
