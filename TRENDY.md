# Radar trendů UI/UX

Aktualizuje zvěd jednou měsíčně. Položky „použít“ jdou jako podnět ke správci DS, nic se nepřebírá samo. Nejvýš 20 položek.

Poslední aktualizace: 2026-12-16 (výchozí stav z průzkumu, ~/minie/projekty/tovarna/pruzkum.md)

| Stav | Co | Proč pro nás | Zdroj |
|---|---|---|---|
| použít | Třídy velikosti okna 600/840 a kanonická rozvržení (seznam-detail, podpůrný panel) | jedna logika pro web, Android i iPad; Vojta chce tablety a skládačky | m3.material.io (window size classes, canonical layouts) |
| použít | Skládačky a dva displeje: CSS `viewport-segments` a `env(viewport-segment-*)` | obsah nesmí ležet přes pant | Chrome for Developers (Viewport Segments API) |
| použít | Formát tokenů DTCG 2025.10 | jeden zdroj tokenů pro CSS, Swift, Compose | designtokens.org |
| použít | Přístupnost od začátku (WCAG 2.2 AA, cíl 24 px minimum, fokus nezakrytý) | už v pravidlech P1–P5 | w3.org/WAI |
| zkusit | Pružný, vypnutelný pohyb (Material 3 Expressive) | živější přechody, vždy s `prefers-reduced-motion` | m3.material.io |
| zkusit | View Transitions API | plynulé přechody mezi obrazovkami PWA bez knihovny | web.dev |
| zkusit | Bento mřížka na přehledech | dobrá pro široké obrazovky, ale jen pro souměřitelné bloky (K3) | různé |
| sledovat | Apple Liquid Glass (průhledné vrstvy) | kritizovaná čitelnost; nanejvýš v navigaci a s neprůsvitnou variantou | developer.apple.com (WWDC 2025) |
| sledovat | Proměnná písma | menší stahování; Bricolage proměnné je | web.dev |
| sledovat | Rozhraní generovaná AI za běhu | zajímavé pro Minie, zatím nezralé | NN/g |
