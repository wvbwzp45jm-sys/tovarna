# Domov · úpravy z revize 18. 12. 2026

Pro relaci Domov. Podklad: `revize-2026-12-18.html` a `smaragd-1.8.md`. Body 1–6 jdou udělat hned ve Smaragdu 1.7. Body 7–9 čekají na Smaragd 1.8 (OK Vojty). Rozložení a navigaci obrazovek drží Továrna (zakázka domov), takže bod 2 a 7 jsou pro ni.

| # | Obrazovka | Úprava | Závažnost | Pravidlo |
|---|---|---|---|---|
| 1 | Úkoly · Pro Vojtu | Text úkolu `.na-dva-radky`, celý text v listu nebo rozbalení. Dnes 5–7 řádků na položku. | 3 | S 1.3 zkrácení, I distill |
| 2 | Soutěže (lišta) | Soutěže otevřené z Přehledu rozsvítí v liště „Projekty“. Rozsvítit Přehled (odkud se přišlo) a „Zpět“ vést na Přehled. *Navigace → Továrna.* | 3 | S navigace 1.2 |
| 3 | Nákupy | Skupina s 1 položkou bez vlastní karty: skupiny „Po termínu“ a „S termínem“ v jedné kartě se dvěma `h3`. Úvodní věta „V seznamu jsou zatím i svatba a úkoly…“ do `details` nebo pryč. | 2 | I distill, Repeated container |
| 4 | Soutěže · Na vás | Jedna karta „Na vás“, u řádku `.osoba` A/V, místo karet „Aničko“ a „Vojto“ po 1 položce. | 2 | S `.osoba`, Cozi |
| 5 | Soutěže · Výhry | „uplatnit do 2027-04-30“ → „do 30. 4. 2027“ (společná funkce data). Souhrn nahoře rozdělit: hlavní věta + `details` s čísly. | 2 | S formáty |
| 6 | Všude | Uživatelský text: `dir="auto"` na celém textu řádku (`.ukol > span`, `.radek > :first-child`, `h3` dne v kalendáři, dlaždice). Ověřit v `dir="rtl" lang="ar"`: „550 Kč“, „Zítra · so 19. 12.“, „Koťata … · 11. 12.“. | 3 | S 1.6 D15, W3C bidi |
| 7 | Přehled ≥ 1200 px | Po 1.8 D26: tři sloupce a větší dlaždice. *Rozložení → Továrna.* | 2 | 1.8 D26 |
| 8 | Částky | Po 1.8 D24: `kc()`, °C a % jako `<span class="cislo">`. | 3 | 1.8 D24 |
| 9 | List (Soutěže, Všechny) | Po 1.8 D27 nic, list se změní sám. Jen ověřit na 1280 a v RTL. | 2 | 1.8 D27 |

Pro Továrnu (kontroly, ne Domov): `kontroly/prohlizec.js` měří kontrast během přechodu po změně režimu (falešné 1,18 : 1). Před měřením vložit `*{transition:none!important}` nebo počkat na `transitionend`.
