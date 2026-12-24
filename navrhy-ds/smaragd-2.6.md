# Smaragd 2.6: karta věci

**Stav: VYDÁNO 24. 12. 2026.** Podobu karet schválil Vojta 24. 12. 2026 přes hlavní Minii: na „Platí karty podle návrhu, s fotkou jen u hlavních měst?“ odpověděl „Ano“.

**Proč:** Mapemo je po Miraskách druhá hra s kartami věcí. Stejná stavba nemá být v každé hře psaná znovu.

**Co přibude** (`komponenty.css`, blok „Verze 2.6“): `.karta-foto`, `.karta-stav`, `.karta-udaje`, `.karta-zdroje`, `.hlavicka-pod.se-stitkem`. Hodnoty jsou převzaté z Mirasek (`hra.css` `figure.foto`, `.udaje`, `ul.zdroje`), rozdíl: odkazy v kreditu a zdrojích mají dotyk 44 px, zdroje jsou bez odrážek.

**Jména:** `.foto`, `.udaje` a `.zdroje` nešla použít, stejná mají ve vlastní CSS Mirasky i etikety, které Smaragd načítají. Nová jména nikde v `~/minie/projekty` a `~/kod` nejsou.

**Co se nemění:** žádné staré pravidlo. Mirasky se převedou samostatně.

## Brána
**Kritik** (nezávislý, 24. 12.): „vydat po opravách“, P0 žádný.
- P1 jméno v záhlaví se lámalo i krátké („Vlta / va“) → `flex: 1 1 min-content; overflow-wrap: break-word`.
- P1 dlouhý popisek údaje přetékal → `dt` se smí zalomit.
- P1 README si protiřečilo v počtu akcí → karta věci má nejvýš 2 tlačítka.
- P2 obrázek v odkazu, tlačítku a `picture` má styl; popis kresby, `role="list"`, `<bdi>`, svg 16 : 10, čárka za odkazem a kostra HTML jsou v README; zdroje jsou jen `details.karta`.
Opravy už kritik znovu neviděl.

**Měření** v prohlížeči po opravách: 100 sestav (6 obrazovek, 320 až 768 px, písmo 100 až 200 %, česky i anglicky, výchozí větev, Studio a Dokumenty, světlý i tmavý) bez přetečení, dotyk aspoň 44 px včetně odkazů v kreditu a zdrojích, kontrast nejméně 5,0. Zátěž: 32 případů (dlouhá slova, azbuka, `dir="rtl"`, obrázek na výšku ve 4 obalech) bez přetečení.

**Neověřeno:** telefon, Safari, VoiceOver, skutečná fotka, kontrast na skle listu nad jinou mapou.
