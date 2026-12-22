# Hvězdičky jen za celé souhvězdí (CHYBY.md 85)

Vojta 22. 12. večer (přes Minii): „Sjednotit - mělo by to být vždy jen výsledek celého souhvězdí, tedy celé se ti to počítá do celkového výsledku. Ten se ti ukáže až celé dokreslíš“. Dělá se až PO prvním TestFlightu.

**Chování**
- Kousek, který souhvězdí nedokončí: žádné hvězdičky ani procenta, jen že je kousek hotový a kolik zbývá. Světlo beze změny.
- Dokončení: hvězdičky a procenta za celek (meta.celky), stejné číslo na výsledku, kartě, v atlase i profilu. „Zmapovat znovu“ stejně.
  POZOR: karta drží nejlepší rekord, takže po horším opakování by výsledek toho pokusu a karta měly jiné číslo. Navrhnout, jak to říct (pokus a rekord), a ukázat Minii.

**Kde to dnes stojí na kousku** (hra.js, stav e3057ec)
- oslava nad oblohou: hvezdyEl(p) a „hodnoceni_1–4“ (1250, 1278–1282), zvuk a vibrace podle p (1284)
- výsledek: v-cisla (1500), v-souhrn (1549), zvonek odemčení (1529)
- odemčení karty: J.odemyka(vysl.tah.presnost) (1367) = přesnost POSLEDNÍHO kousku ≥ 40 % → PRAVIDLO HRY, čeká na Vojtu
- světlo za tah: svetloZaTah (jadro.js 494) podle kousku, zůstává
- statistiky „play“ (1377): hvězdičky za kousek, rozlišit kousek a celek
- texty ve 20 jazycích: prvni_hvezdicky, vysvetli_svetlo, jak_1b (přesnost tahu), karta_zamcena_proc („tah aspoň na jednu hvězdičku“)
- prověřit: denní souhvězdí, výzvy, sdílení, Zen, první vysvětlení, souhvězdí se Snímkem noci (bez přesnosti), starší uložení bez celku

**Před vydáním:** vzhled probrat s Designem; snímky výsledku po prvním a po posledním kousku Minii.
