# Catlight: Blues Run Home · stav po noční stavbě (16.–17. 12.)

**Pro Vojtu ráno:** ovládání je jiné, než jsi chtěl. Výchozí je B (klepni, kam má kočka jít). Ovládání A (joystick) zapneš adresou `?ovladani=a`. Na iPhonu otevři http://127.0.0.1:8765/projekty/tovarna/catlight/ přes Domov v Safari, pak Sdílet → Přidat na plochu. WebKit a víc prstů naráz jsem neověřila (testy běžely v Chromiu prohlížeče náhledu).

Repo: ~/kod/catlight (nepushnuté). Náhled: ~/minie/projekty/tovarna/nahledy/catlight/ (nasazuje `./nasad.sh`).

## Co funguje a jak je to ověřené
- **Úroveň 1 Cela:** výhra skutečnými klepnutími (pointer události na plátně): 800 × 600 (2 hvězdy), iframe 390 × 844 (měřítko ×2, víčko, 3 hvězdy, 22,6 s), iframe 320 × 568 (×1,5, cesta přes tlačítko Cvaknout, 2 hvězdy). Po opravách cesty jsem výhru zopakovala (2 hvězdy, 19,1 s, uložení do `catlight.v1` sedí).
- **Klepnutí ze startu rovnou na východ:** 8 z 8 fází psa bez zahlédnutí. Kočka jde přes úkryt a zastaví před lampou na (5,12) s nápovědou.
- **Chycení:** odvážné klepnutí do světla vede k chycení a obrazovce Chycení. Po druhém chycení se ukáže tip k vypínači. Znovu vrátí místnost na začátek.
- **Pauza:** tlačítko, Esc a Enter fungují, fokus padne na Pokračovat. Při skrytí stránky (visibilitychange) se hra pozastaví a čas stojí (ověřeno mimo `?test=1`).
- **Úvod, Jak hrát, Úrovně, Výsledek, Konec kapitoly:** prošla jsem je očima na snímcích. Konec ukazuje 6 z 9 hvězd a celkový čas.
- **Úroveň 2 Skladiště:** Hamlet shodí plechovku, pes jde na zvuk a obě kočky dojdou ven bez zahlédnutí. Bez plechovky kočka čeká a nápověda řekne, proč.
- **Úroveň 3 Rampa:** Naoko dojde od brány k jističi bez zahlédnutí v 10 z 10 fází. Jistič + Mňau: v okně „pes jde dole doleva“ projde Hamlet za Naoko 11 z 11, mimo okno občas chycení. Proto nápověda okno přímo říká.
- **Klávesnice:** šipky (chůze), Tab a Q (přepnutí), Esc (pauza). Klik myší na dlaždici pošle kočku.
- **Ovládání A (`?ovladani=a`):** joystick hýbe kočkou, při vychýlení nad 0,8 běží, po puštění zastaví.
- **Rozložení:** 320 × 568, 390 × 844, 820 × 1180 (×3), na šířku 844 × 390 (sloupce, ×1,5), 600 × 250 (upozornění na malé okno). Pás se dvěma sloty v úrovni 3 se vejde i na 320 px (dva řádky).
- `[hidden]` opravdu skrývá (computed `display: none` u bAkce, bMnau, bPrepnout).
- `node --check` hra.js a sw.js prošel, manifest je platný JSON, `kontrola.py ~/kod/catlight`: bez nálezů. Všechny soubory i /design-system/ vrací přes Domov 200. V konzoli hry nejsou chyby.

## Co neověřené nebo chybí
- **Service worker a offline:** prohlížeč náhledu nezaregistruje žádný SW, ani Domovův `/sw.js`. Kód je hotový, hra bez SW funguje.
- **Zvuk** není (nebyl v minimu).
- **Safari, iOS, PWA na ploše, multitouch a safe-area na skutečném telefonu.**
- **Tlačítka mají 44 px, ne 64** (bez odchylek O1–O5, otázka je v ROZHODNUTI.md).

## Známé chyby a slabiny
- Nápověda po cvaknutí v úrovni 1 říká „Klepni na východ“, i když Hamlet ještě čeká u lampy. Hamlet sám vyrazí, jakmile zhasne, takže to nevadí, ale věta ho nezmiňuje.
- Pozdní Mňau v úrovni 3 mimo ověřené okno může vést k chycení. Je to záměrná výzva, nápověda o tom mluví.
- Oči na Úvodu jsou SVG kresba, na velkém displeji působí trochu ploše.
- Pes v úrovni 2 (stanoviště) se bez plechovky nikdy neotočí, kočka pak čeká, dokud hráč nezasáhne (nápověda to říká).

Otázky a rozhodnutí ze stavby jsou v ROZHODNUTI.md (16. 12. v noci).
