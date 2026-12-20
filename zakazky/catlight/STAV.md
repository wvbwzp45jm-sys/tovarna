# ZASTAVENO (Vojta 20. 12. 2026): Catlight se teď nedělá, možná se k němu vrátíme

- **Nic se nemaže.** Repo `~/kod/catlight` je uložené, bez rozdělaných změn a shodné s náhledem v Domově (hratelný zůstává).
- **Kde navázat:** tři úrovně, úvod, pauza, výsledek a konec kapitoly jsou hotové. Chybí zvuk a ověření na skutečném telefonu (viz „Co neověřené nebo chybí“).
- **Poslední změny 20. 12.:** Smaragd 2.4.3 (mezera tlačítek 12 px), úvod na nízkém displeji se vejde bez očí, přiblížení prsty povolené.
- **Odložené drobnosti:** šedý stav kočky 12 px. HUD podle pravidla „HUD hry“ (Smaragd 2.4.2) převést, až se na něm bude znovu pracovat.
- Nové úkoly sem nikdo nezařazuje bez Vojtova pokynu.

---

# Catlight: Blues Run Home · stav po opravách B5 (17. 12., cache catlight-8)

**Opravy 17. 12. (vývojář, commity 7a63302 až 534833c v ~/kod/catlight):**
- **Úroveň 3 (K2):** jistič je o řádek níž, hned vedle východu (9,14). Naoko na něj klepnutím z dálky dojde do východu (tam ji pes nevidí) a sama necvakne. Tma po jističi trvá 10 s (dřív 6). Nápověda ve východu čeká a ve správné chvíli řekne „Teď! Cvakni jistič a hned zavolej Mňau.“ Když tma končí a Hamlet ještě není venku, řekne „Tma končí. Cvakni jistič znovu“. Hamlet po Mňau dojde až do východu. Chycení v úrovni 3 dává radu hned od prvního chycení. Okno podle simulace: jedno cvaknutí projde od 6,5 s před do 4 s po otočení psa dole doleva (10,5 s z 20,7 s oběhu, dřív asi 1 s); s opakovaným cvaknutím podle nápovědy projde každé načasování.
- **Varování:** když kočka stojí tam, kam pes do 2,5 s dohlédne (nebo pod lampou, když tma končí), nápověda řekne „Pozor, …“ a v pásu je u kočky „pozor!“.
- **Nápovědy (K4):** „Přepni na …“ jen když hráč vede tu druhou, „Obě kočky jsou venku.“, během chycení „Pes tě viděl.“. Každé přepnutí (i klepnutím na druhou kočku) ukáže na 1,5 s „Hraješ za Hamleta/Naoko.“
- **Ovládání A (K1):** joystick je vidět v klidové poloze vlevo dole nad pásem. Tah z joysticku hýbe kočkou, klepnutí jinde do scény kočku pošle jako v B, tažení jinde vytvoří joystick pod prstem. Texty a Jak hrát v A neříkají „Klepni“. Akce, Mňau a Přepnout reagují na `pointerdown` (z klávesnice dál `click`).
- **Pás (K3):** mezi volbami Naoko a Hamlet i mezi tlačítky 8 px, výška 44 px (Akce a Mňau 50). 64 px čeká na Vojtovo OK k odchylce O1.
- **Drobnosti:** na 320 px je scéna i v úrovni 3 ×1,5 (pás v jednom řádku, K6). Jak hrát má jen jedno hlavní tlačítko, Úvod pod listem je `inert` (K7). Text při čekání kočky vysvětluje proč (K5). Nápověda v HUD propouští klepnutí do scény. Ovládání A v úrovni 3 (tři sloty) má pás na výšku ve dvou řádcích (dřív na 390 px Naoko/Hamlet jen 32 px).
- **Ověřeno:** `node --check`, `kontrola.py` bez nálezů, curl 200 (index, hra.js, hra.css, sw.js, manifest). Vlastní záložka, iframe, `?test=1`, pointer události: úrovně 1–3 dohrané klepnutími na 390×844, 320×568, 844×390 a 390×844 s `?ovladani=a` (všude 2 hvězdy, výsledek uložen), konzole bez chyb. Úroveň 3 se zpožděním cvaknutí +0, +1,5 a +2,5 s: 6 ze 6 od otočení psa doleva a 6 ze 6 od „Teď!“ (390 i 320 px), vždy jedním cvaknutím. Jedno klepnutí a přechod na hru i skutečným klikem myší.
- **Neověřeno:** skutečný iPhone (Safari, druhý prst na joysticku + tlačítko, safe-area), service worker.


**Pro Vojtu ráno:** ovládání je jiné, než jsi chtěl. Výchozí je B (klepni, kam má kočka jít). Ovládání A (joystick) zapneš adresou `?ovladani=a`. Na iPhonu otevři https://minie.tail697977.ts.net/projekty/tovarna/catlight/ (doma http://127.0.0.1:8765/projekty/tovarna/catlight/) přes Domov v Safari, pak Sdílet → Přidat na plochu. WebKit a víc prstů naráz jsem neověřila (testy běžely v Chromiu prohlížeče náhledu).

Repo: ~/kod/catlight (nepushnuté). Náhled: ~/minie/projekty/tovarna/nahledy/catlight/ (nasazuje `./nasad.sh`).

## Co funguje a jak je to ověřené
- **Úroveň 1 Cela:** výhra skutečnými klepnutími (pointer události na plátně): 800 × 600 (2 hvězdy), iframe 390 × 844 (měřítko ×2, víčko, 3 hvězdy, 22,6 s), iframe 320 × 568 (×1,5, cesta přes tlačítko Cvaknout, 2 hvězdy). Po opravách cesty jsem výhru zopakovala (2 hvězdy, 19,1 s, uložení do `catlight.v1` sedí).
- **Klepnutí ze startu rovnou na východ:** 8 z 8 fází psa bez zahlédnutí. Kočka jde přes úkryt a zastaví před lampou na (5,12) s nápovědou.
- **Chycení:** odvážné klepnutí do světla vede k chycení a obrazovce Chycení. Po druhém chycení se ukáže tip k vypínači. Znovu vrátí místnost na začátek.
- **Pauza:** tlačítko, Esc a Enter fungují, fokus padne na Pokračovat. Při skrytí stránky (visibilitychange) se hra pozastaví a čas stojí (ověřeno mimo `?test=1`).
- **Úvod, Jak hrát, Úrovně, Výsledek, Konec kapitoly:** prošla jsem je očima na snímcích. Konec ukazuje 6 z 9 hvězd a celkový čas.
- **Úroveň 2 Skladiště:** Hamlet shodí plechovku, pes jde na zvuk a obě kočky dojdou ven bez zahlédnutí. Bez plechovky kočka čeká a nápověda řekne, proč.
- **Úroveň 3 Rampa:** (stav 16. 12., opraveno 17. 12. výš) Naoko dojde od brány k jističi bez zahlédnutí v 10 z 10 fází.
- **Klávesnice:** šipky (chůze), Tab a Q (přepnutí), Esc (pauza). Klik myší na dlaždici pošle kočku.
- **Ovládání A (`?ovladani=a`):** joystick hýbe kočkou, při vychýlení nad 0,8 běží, po puštění zastaví. Od 17. 12. je vidět v klidu a klepnutí do scény funguje.
- **Rozložení:** 320 × 568, 390 × 844, 820 × 1180 (×3), na šířku 844 × 390 (sloupce, ×1,5), 600 × 250 (upozornění na malé okno). Pás se dvěma sloty v úrovni 3 se vejde i na 320 px (dva řádky).
- `[hidden]` opravdu skrývá (computed `display: none` u bAkce, bMnau, bPrepnout).
- `node --check` hra.js a sw.js prošel, manifest je platný JSON, `kontrola.py ~/kod/catlight`: bez nálezů. Všechny soubory i /design-system/ vrací přes Domov 200. V konzoli hry nejsou chyby.

## Co neověřené nebo chybí
- **Service worker a offline:** prohlížeč náhledu nezaregistruje žádný SW, ani Domovův `/sw.js`. Kód je hotový, hra bez SW funguje.
- **Zvuk** není (nebyl v minimu).
- **Safari, iOS, PWA na ploše, multitouch a safe-area na skutečném telefonu.**
- **Tlačítka mají 44 px, ne 64** (bez odchylek O1–O5, otázka je v ROZHODNUTI.md).

## Známé chyby a slabiny
- Nápověda po cvaknutí v úrovni 1 říká „Tma jen na chvíli. Klepni na východ, pak přiveď druhou kočku.“ Když už Hamlet jde, věta „Klepni s Hamletem na východ“ zůstává, i když už jde.
- Cvaknutí jističe mimo okno „Teď!“ může vést k chycení, pokud hráč při „Tma končí“ necvakne znovu. Nápověda to říká.
- Když se nápověda během hry prodlouží na 3–4 řádky, může na 320 px překrýt horní zeď scény (klepnutí ale projde).
- Oči na Úvodu jsou SVG kresba, na velkém displeji působí trochu ploše.
- Pes v úrovni 2 (stanoviště) se bez plechovky nikdy neotočí, kočka pak čeká, dokud hráč nezasáhne (nápověda to říká).

Otázky a rozhodnutí ze stavby jsou v ROZHODNUTI.md (16. 12. v noci).
