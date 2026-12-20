# Album „Tvá mapa oblohy“: podmínky relace Design (20. 12. 2026)

Album se skládá ze stávajících komponent Smaragdu, nic nového se nezavádí.

- **Statistiky v profilu:** `.cislice` se 3 údaji (dny, zmapováno, světlo).
- **Součet hvězdiček:** jeden řádek textu pod `.cislice`, ne čtvrté číslo. Slovem („Hvězdičky za přesnost: 42“), ne jen znakem ★, číslo v `.cislo` (arabština). V režimu Zen řádek úplně vynechat, bez prázdného místa a vysvětlení.
- **Hvězdičky na kartách v albu** jsou další prvek: jen když je chceme, a pak je poslat Designu spolu s albem.
- **Milníky:** jeden `.pruh` k nejbližšímu milníku, text „Další milník: 25“ a `.vpravo` „18 z 25“, stopa `aria-hidden`. Dosažené jako `.stitek.aktivni`, budoucí jako `.stitek`, stav i textem pro čtečku (`.skryte` „dosaženo“). Ne `.stitek.ok`.
- **Filtr:** `.prepinac` Vše / Zmapované / Chybí.
- **Karty:** `.dlazdice` s odkazy `<a>`: kresba souhvězdí ze hry, název, `<span>` se stavem. Chybějící má kresbu v `--slabe` a stav „Chybí“, název zůstává v `--text`. Opacity celé karty nesnižovat (kontrast). Barva kresby smí být v CSS hry.
- **Klepnutí na chybějící kartu** otevře kartu souhvězdí, není disabled.
- **Prázdné album:** `.prazdne` s tlačítkem na první souhvězdí.
- Sloupce od 150 px, na mobilu nejvýš dva. Hustší mřížka = odchylka, napřed Design.
- **Posouzení:** hotové album poslat Designu na 390 a 320 px, s písmem 200 % a arabsky.

## Dotykové cíle a rozestupy: zatím neměnit
Design navrhuje Vojtovi pro celý Smaragd `.spinac` 52 px s linkou a mezeru v `.tlacitka` 12 px, `--dotyk` zůstane 44. Po Vojtově OK změnit v hra.css u `.list .tlacitka` vlastní `gap` z `--m-2` na `--m-3`.
48 dp je doporučení Androidu, kontrola přístupnosti může tlačítka 44 hlásit. Výjimka jen pro Mirasky by se řešila s Designem zvlášť.
D-n1 a D-n2 čekají na Vojtu, zůstávají jen v CSS hry.

## Posouzení Designem (20. 12.): v pořádku, dvě opravy
- **A.** Při 88 z 88 filtr skrýt a zobrazit vše („Chybí“ je jinak prázdné). Bez nového textu.
- **B.** Po návratu z karty souhvězdí vrátit fokus na kartu alba, ze které hráč přišel (`focus({preventScroll:true})`).
- Filtr neměnit: useknutá slova řeší Smaragd v `.prepinac`, čeká na Vojtovo OK. Nepřepisovat v hra.css ani neměnit slova.
- Jeden sloupec na 320 px i třetí číslo statistik na druhém řádku nechat.
- **Filtr vyřešen ve Smaragdu 2.4.4 (Vojta, 20. 12.):** `.prepinac` slova neusekává, ve hře nic neměnit. Nedávat ho do obalu s pevnou výškou. Známé omezení: při písmu 200 % může změna výběru přidat nebo ubrat řádek. Na iPhonu zkontrolovat filtr alba.
