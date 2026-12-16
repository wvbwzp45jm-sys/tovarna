# Rozhodnutí: Domov (přestavba)

Drobnosti jedním řádkem. U zadání, směru, architektury a odchylek od Smaragdu všech 5 polí.

## <datum> · <co>
- **Varianty:**
- **Podle čeho:** <ID pravidla / cíl zadání / VKUS>
- **Námitka kritika:**
- **Jak ověřeno:** <měření, test, snímek>
- **Rozhodl:** vedoucí / Vojta

## 2026-12-16 · Domov je první zakázka továrny, velikost L
- **Varianty:** zkušební zakázka LEGO hlídač, pak Domov / rovnou Domov
- **Podle čeho:** Vojtovo rozhodnutí (iMessage 16. 12. 9:54, „3. Domov“)
- **Námitka kritika:** — (rozhodl Vojta)
- **Jak ověřeno:** retrospektiva po zakázce posoudí, co továrna chybí, protože neprošla zkušební zakázkou
- **Rozhodl:** Vojta

## 2026-12-16 · Zadání: co rozhodl produkťák sám (Vojtovi jen 5 otázek)
- **Varianty:** ptát se Vojty na všechno / rozhodnout drobnosti a ptát se jen na směr
- **Podle čeho:** produktak.md (nejvýš 5 otázek), VKUS (pravidla Přehledu a dlaždic zůstávají, nesouhlas jen jako otázka 3)
- **Rozhodnuto:** bez přepínače Vojta/Anička se „čí věc“ píše do obsahu (štítek V/A/oba, „Vojta: 12 úkolů“); výdělek knih a soutěží zůstane vidět v jejich dlaždici (VKUS 13. 12. „nevidím knihy“), karta Čísla jako samostatná karta zanikne; Rohlík a Home Assistant mimo rozsah; rozložení pro široké displeje a šablony obrazovek jako žádost do relace Design systém (Smaragd dnes říká „zvláštní desktopové rozvržení zatím neděláme“)
- **Námitka kritika:** čeká na B0
- **Jak ověřeno:** DIAGNOZA-TEST.md oddíly 5–6, server.py prehled(), README Smaragdu
- **Rozhodl:** produkťák, Vojta může přebít

## 2026-12-16 · Brána B0: zadání pustit s úpravou
- **Varianty:** zadání podle produkťáka / rozdělit na A (mobil) + B (široké) / jedno zadání, stavba po etapách
- **Podle čeho:** PB6 (štíhlost), PB9, VKUS 13. 12., Vojta 16. 12. (všechny velikosti zařízení)
- **Námitka kritika:** přeplácané (zápis do Připomínek, úklid dat, nový zdroj), cíle kolidují s VKUS, chybí ochrana dat a Aničky
- **Jak ověřeno:** zápis do Připomínek a úklid dat vyřazeny; přidán cíl „datový kontrakt“ (diff /api/prehled) a Aniččin průchod; kolize s VKUS jako otázka 1 pro Vojtu; drátěný náčrt Přehledu se skutečnými daty před B1. Rozdělení A/B nepřijato: struktura pro všechny velikosti najednou, stavba po etapách.
- **Rozhodl:** vedoucí
