---
name: automaticke-kontroly
description: Automatické kontroly továrny bez AI (pravidla [A]): statická kontrola kódu (kontrola.py) a kontrola vykreslené stránky v prohlížeči (prohlizec.js) na maticí velikostí. Použij na bránách B2–B5 a po každé změně.
---
# Automatické kontroly

## Statická kontrola kódu
```bash
python3 ~/kod/tovarna/kontroly/kontrola.py <složka nebo soubory>
```
Hlídá: hex barvy mimo tokeny (K1), mezery mimo škálu 4 px (R2), písmo pod 12 px (P3), emoji v rozhraní (K1), `alert()` (O1), `color-mix()` bez záložního řádku. Výstup: seznam nálezů s ID pravidla a řádkem. Exit kód 1 = něco našla.

## Kontrola vykreslené stránky
V prohlížeči (vestavěný prohlížeč: `javascript_tool`, nebo Playwright) vlož obsah `~/kod/tovarna/kontroly/prohlizec.js` a vyhodnoť výraz. Vrátí JSON:
- `pretece` — vodorovné přetečení (R2)
- `malyDotyk` — ovládací prvky menší než 44 × 44 px (P2), prvky v textu odstavce zvlášť
- `malePismo` — text pod 12 px (P3)
- `kontrast` — text pod 4,5:1 (velký pod 3:1) proti skutečnému pozadí (P1)
- `hlavniTlacitka` — víc než jedno `.tlacitko.hlavni` (R3)
- `emoji` — emoji v textu rozhraní (K1); u dat z ~/minie jde jen o upozornění
- `bezNazvu` — tlačítka, odkazy a pole bez přístupného názvu (P4)
- `nadOhybem` — co je vidět bez rolování (pro R4)

Konzoli zkontroluj zvlášť (`read_console_messages`, jen chyby; T2).

## Matice velikostí (Z1)
| Název | Šířka × výška | Třída |
|---|---|---|
| malý telefon | 320 × 568 | kompaktní |
| Android | 360 × 800 | kompaktní |
| iPhone | 390 × 844 | kompaktní |
| skládačka složená | 344 × 882 | kompaktní |
| skládačka rozložená | 720 × 840 | střední |
| tablet na výšku | 820 × 1180 | střední |
| tablet na šířku / dva displeje | 1180 × 820 | široká |
| počítač | 1280 × 800 | široká |

Na každé velikosti světlý režim, na iPhonu a počítači i tmavý. Dva displeje s pantem prohlížeč nenasimuluje: kontroluj kód (`viewport-segments`) a na Android emulátoru skládačku.
