# Smaragd 2.2 · písmo podle systému

Stav: návrh po kritikovi (19. 12., verdikt „pustit s úpravou“, úpravy zapracované níž), čeká na Vojtovo OK. Smaragd zatím beze změny.
Náhled před a po: `smaragd-2.2-nahled.html` (živě http://127.0.0.1:8765/projekty/tovarna/smaragd-2.2/), vrstva s přesným CSS: `smaragd-2.2/vrstva.css`.

## Problém
Uživatelský test Mirasky, kolo 3 (`zakazky/hvezdarna/UZIVATELE.md`): Jaroslav (70, velké písmo) zvětšil kořen na 125 % (simulace v testu, ne nastavení telefonu) a nezměnilo se nic. Šedé popisky měly 12–14 px. Totéž hlásila Layla v kole 1. Příčina je ve Smaragdu: škála `--vel-*` v tokeny.css je v px, takže nastavení velikosti písma v systému nebo prohlížeči na ni nepůsobí. Hra si to převedla sama jako O-mirasky-16 (mirasky 412a44b, `hra/hra.css`). Tento návrh z ní bere převod škály a minimum 14 pro šedé popisky.

Změřeno dnes (kořen 125 a 150 %, ar RTL, 390 i 1280): Domov i Catlight mají text pořád 16 px a nejmenší šedý text 12 px (Domov: lišta, štítek, popisky čísel). Zvětšení nic neudělá.

## Návrh
1. **Škála písma v rem** (tokeny.css), při kořeni 16 px přesně dnešní hodnoty, takže výchozí vzhled se nemění:
   `--vel-xs .75rem · --vel-s .875rem · --vel-ms .9375rem · --vel-m 1rem · --vel-karta 1.1875rem · --vel-l 1.25rem · --vel-cislo 1.375rem · --vel-xl 1.75rem · --vel-xxl 2.5rem`.
2. **Šedé popisky nejméně `--vel-s`** (14 px při 100 %). V komponenty.css se z `--vel-xs` na `--vel-s` mění: `.oddil`, `.cislice span`, `.pole small`, `.bublina small`, `.md th`, popisky lišty `.lista a` a štítek `.stitek` (základní štítek je šedý text na ploše, kritik). Tím jsou pokryté všechny šedé texty `--vel-xs` v komponenty.css. `--vel-xs` zůstává jen pro odznak, iniciály osoby a kód. README: ř. 75 „Škála: 12 štítky a lišta … Nikdy pod 12 px“ se změní na „Škála (rem, hodnoty při 100 %): 12 odznak a iniciály · 14 popisky, štítky a lišta · … **Šedý text (`--slabe`) nikdy pod `--vel-s`, nic pod `--vel-xs`.**“ a ř. 86 „nejmenší zůstává 12 px“ na „nejmenší je `--vel-xs`“.
3. **Text v pevném rámečku roste s ním:** `.odznak` (výška 18 px) a `.osoba` (22 px) dostanou rozměry v em (1.5em, 1.84em). Při 100 % je to 18 a 22 px jako dnes.
4. **Velké písmo (kolem 150 % a víc):** hlavička karty `.karta > h2` se smí zalomit (`flex-wrap: wrap`), jinak by při 200 % na 360 px vytlačila tlačítko „Všechny 6“ z karty. Popisek lišty roste nejvýš do 18 px (`min(var(--vel-s), 18px)`), protože čtyři popisky by jinak přetekly a význam nese ikona. iOS to u lišty dělá stejně.
5. **Rozestupy zůstávají v px.** Řádkování je už bez jednotek (`--radkovani` 1.5), proložení v em a výšky řádků jsou `min-height`, takže rostou s textem samy. Mezery `--m-*`, okraje a dotyková plocha 44 px tvoří mřížku a dotykové cíle. Kdyby rostly s písmem, na 390 px by při 150 % ubraly textu šířku, a právě tu potřebuje nejvíc (podobně jako Apple HIG u Dynamic Type).

## Dopad (měřeno 19. 12., vrstva vložená do živých stránek, ar RTL)
| text / nejmenší šedý text (px) | 100 % | 125 % | 150 % |
|---|---|---|---|
| Domov 390, dnes | text 16, šedé min 12 | beze změny | beze změny |
| Domov 390, 2.2 | text 16, šedé min 14 | 20 / 17,5 | 24 / 21 |
| Domov 1280, 2.2 | jako 390 | 20 / 17,5 | 24 / 21 |
| Catlight 390 a 1280, 2.2 | 16 / 14 | 20 / 17,5 | 24 / 21 |

- Domov (Přehled, Soutěže s listem Všechny, Nákupy, Úkoly): na 390 i 1280 a při 100, 125 i 150 % nic nepřetéká a nic není mimo okno. Kritik chtěl i 200 % na 360 px: bez bodu 4 tam přetekla hlavička karty a lišta (stránka 402 px na 356). S bodem 4 je na Přehledu, Soutěžích (i s listem), Nákupech a Úkolech všechno uvnitř a lišta má 65 px, takže zabírá 77 z rezervy 112 px (`--vyska-listy` a `padding-bottom` mohou zůstat v px). Na 1280 při 200 % je všechno uvnitř. Dlouhé názvy v řádcích při 150 % končí výpustkou (`.na-radek`, stejně jako dnes).
- Catlight: start, HUD a pás nepřetékají při 150 % (390, 1280) ani při 200 % na 360. Pás má 94 px a jména koček se vejdou. Mimo Smaragd zbývá jeden šedý popisek 12 px, stav kočky (`.pas .prepinac small` v hra.css). Po schválení ho převedu na `--vel-s`, při 150 % se vejde. Navíc má Catlight ve viewportu `maximum-scale=1, user-scalable=no`, takže si ho starší hráč nezvětší ani prsty. To je mimo DS a předám to Catlightu k opravě.
- Mirasky: O-mirasky-16 tím zaniká, škála a minimum 14 přejdou do DS. Odsazení v rem, která si hra převedla sama (4.75rem apod.), zůstávají ve hře.
- Kontrast se nemění, mění se jen velikosti. Výchozí vzhled při 100 % je kromě 7 šedých textů z bodu 2 shodný (ověřeno: text 16, lišta 64, list beze změny).

## Co 2.2 nevyřeší
Na iPhonu se rem neřídí nastavením Velikost textu (Dynamic Type). Safari ho do webu pouští jen přes `font: -apple-system-body` a výchozí hodnota tam je 17 px, ne 16, takže by se při výchozím nastavení zvětšilo všechno. Na iPhonu dnes funguje zvětšení stránky přes aA v Safari, a to i s px. Jisté je, že 2.2 pomůže při nastavení velikosti písma v prohlížeči na počítači (Chrome, Firefox, Edge) a při zvětšení kořene, jaké použili testeři. Jak se chová Android, je potřeba ověřit na skutečném telefonu (písmo 130 %: dnes, s 2.2 a s 2.2 plus `<meta name="text-scale" content="scale">`, který podle kritika Chrome potřebuje, aby rem převzal písmo systému. Neověřeno, ověřit i vliv `-webkit-text-size-adjust: 100%` v komponenty.css). **Že 2.2 Jaroslavovi pomůže na telefonu, proto zatím netvrdíme.** Dynamic Type je případný samostatný krok po zkoušce na skutečném iPhonu.

## Otázka pro Vojtu
Přijmout Smaragd 2.2 (písmo v rem, šedý text nejméně 14 včetně štítků a lišty, zalomení hlavičky karty)? Doporučuji ano: při 100 % se mění jen 7 šedých textů z 12 na 14 px a Domov i Catlight vydrží 150 % (390, 1280) i 200 % (360). Na telefonu to ještě ověříme na skutečném Androidu a iPhonu.
