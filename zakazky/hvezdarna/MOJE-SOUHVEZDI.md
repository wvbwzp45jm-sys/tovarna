# Moje souhvězdí (Mirasky, zadání 26. 12. 2026)
Podklad: hratelná zkouška Výzkumu ~/kod/vyzkum/prilezitosti/moje-souhvezdi/ (README.md, zdroj.html, moje.jpg). Vojta ho 25. 12. zařadil, Minie 26. 12.: varianta a) i s hledáním bez čar, stavět bez čekání. Staví se na větvi Celého nebe zpaměti a používá jeho kreslení od hvězdy ke hvězdě.

## Hra
1. **Kreslení:** hráč posouvá skutečné nebe (svoje místo a čas podle hry, ne Praha) a táhne čáry mezi libovolnými hvězdami. „Zpět o čáru“, „Hotovo“. Jeho zelená souhvězdí jsou vidět tiše vedle. Nejméně 3 hvězdy a 2 čáry, nejvíc 20 hvězd, všechno spojené.
2. **Jméno:** hráč ho napíše (do 24 znaků, čistí se mezery a neviditelné znaky). Bez jména „Moje souhvězdí“. Jde kdykoli přejmenovat nebo smazat, smazání s dotazem.
3. **Zůstane na jeho nebi** oranžově vedle zelených, na mapě ho jde tiše zapnout a vypnout. Karta řekne pravdivé věci: z kterých souhvězdí má hvězdy, která je nejjasnější, kdy je večer celé nad obzorem (z místa hráče; z místa, odkud celé nevyjde, to klidně řekne). Neposílá ven.
4. **Najít bez čar:** jiný měsíc, nebe pootočené, čáry i jména pryč, hráč klepne na některou jeho hvězdu. Po druhém omylu kroužek, „Ukázat“ kdykoli. Jen měsíce, kdy je celé aspoň 10° nad obzorem; když žádný není, hledání se nenabídne. „Jiný měsíc“ hraje znovu.
5. Nejvýš pět vlastních. Nabídne se až po pátém celém souhvězdí, řádkem na mapě vedle Celého nebe zpaměti.

## Pravidla
- **Jen v telefonu.** Jméno ani čáry nesmí do obrázku „Sdílet“, do upozornění, měření, chybových zpráv ani názvů souborů. Test to hlídá.
- Jméno se vkládá jen jako text, nikdy jako HTML.
- Žádné světlo, hodnocení, počítání chyb ani řada dní. Do postupu, atlasu a počtu „34 z 88“ se nepočítá. Ukládá se jen meta.moje.
- Přepínač MOJE_SOUHVEZDI = false, zapnuté jen ve zkušebním sestavení, Developer umí vypnout. Vypnuté = hra jako dnes, uložená vlastní souhvězdí se neztratí.
- Funguje na jakékoli zapnuté obloze (čáry jsou mezi hvězdami, ne mezi obrazci); „z kterých souhvězdí“ podle zapnuté oblohy.
- Čtečka a klávesnice: hvězdy jde vybírat ze seznamu nejjasnějších v záběru. 20 jazyků, velké písmo, 320 px, arabština.
