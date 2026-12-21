# Playbook továrny

Krátká závazná pravidla z vlastní zkušenosti. Každé má ID, datum, původ a musí jít zkontrolovat. Pravidlo, které 3 zakázky nic nechytilo, se maže. Nejvýš 2 strany.

| ID | Pravidlo | Jak se kontroluje | Původ |
|---|---|---|---|
| PB1 | Nejdřív zadání a struktura, pak kód. Nový požadavek se zařadí do existující šablony a obrazovky, nový prvek jen s důvodem v ROZHODNUTI.md. | B1: mapa obrazovek; diff bez nových tříd mimo Smaragd | Domov rostl po kouscích (13. 12.) |
| PB2 | „Hotovo“ až po testu skutečným ovládáním na mobilní velikosti. Test přes API nebo skript ho nenahrazuje. | TEST.md má řádek Z1 s ručním průchodem | Blues, 11. 12. |
| PB3 | Rozpor mezi nápovědou a chováním je vždy blokující. | H1 = 4 | Blues, 11. 12. |
| PB4 | Recenze dvakrát: na náčrtu (B2/B3) a na hotovém (B5). | RECENZE.md má obě brány | Review Domova 11. 12. našlo 21 problémů až po stavbě |
| PB5 | Nikdo nehodnotí vlastní práci. Recenzent a kritik vždy nový agent bez historie. | skill recenze-designu | výzkum LLM soudců (sebe-preference) |
| PB6 | Volej jen role, které fáze potřebuje. Paralelně jen nezávislé kusy. | RETRO: spotřeba podle fází | týdenní limit padl za 3 dny (12. 12.); Anthropic: multiagent ~15× tokenů |
| PB7 | Předávky mezi rolemi jen přes šablony (ZADANI, OBSAH, SMER, DETAIL, RECENZE, TEST). | složka zakázky | MAST 2025: selhání hlavně na předávkách |
| PB8 | Varianty směru se liší strukturou nebo navigací, ne barvou. | B2 recenzent | zadání továrny |
| PB9 | Návrhy a testy se skutečnými daty (dlouhé názvy, prázdno, 100 položek), ne lorem ipsum. | B3 stavy | review Domova: 60položkový seznam, surový markdown |
| PB10 | Před testem odregistrovat service worker a smazat cache, jinak testuješ starou verzi. | skill test-na-zarizeni | Domov 13. 12. |
| PB11 | Na ostrém serveru Domova netestovat vlastní kopii serveru; změna app/ = nová verze cache v sw.js. | kontrola diffu | ~/kod/domov/CLAUDE.md |
| PB12 | Cizí hry a appky jen jako inspirace mechanik a vzorů, nic se nekopíruje. | kritik B2 | Studio, hranice |
| PB13 | Na přílohy v iMessage nespoléhat: Zprávy v macOS je tiše zahazují (ani 644, ani kopie ve stav/imessage/ nepomohly, 16. 12.). Náhledy posílat jako odkaz do Domova (Víc → Náhledy) a ve zprávě popsat varianty tak, aby se dalo vybrat i bez obrázků. Až Minie přílohy opraví, ověřit doručení u Vojty. | vedoucí před odesláním | Domov 16. 12., směr: snímky nedorazily 2× |
| PB14 | Simulátory a emulátory pouštěj jen po jednom (web → iOS → Android) a hned po testu je vypni (`xcrun simctl shutdown all`, `adb emu kill`, `gradlew --stop`). Těžké stavby jen v noci nebo když Mac nikdo nepoužívá. Vývoj pro obě platformy může běžet zároveň. | TEST.md má řádek, že bylo vypnuto; stav/zatez.json | Vojta 20. 12.: 2 simulátory přes 24 h, load ~20, zamrzly Zprávy |

- **Zpětná vazba a analytika od začátku (Vojta, 18. 12.):** každá nová hra nebo appka má od první verze sběr zpětné vazby od uživatelů a analytiku událostí (se souhlasem, bez osobních údajů). U Sítě her viz zakazky/sit-her/ROZHODNUTI.md 27.

## Syntetičtí uživatelé (Vojta, 18. 12.)
Vojta: „Chtěl bych do továrny přidat uživatele … Agenta, který se chová, uvažuje jako uživatel … Není to testing, je to user testing.“
- Role `uzivatel`, skill `uzivatelsky-test`, šablona `sablony/UZIVATEL.md` a zdroje v `pravidla/UZIVATELE-ZDROJE.md`.
- Pouští se po každé hratelné verzi, vždy se 3 personami a v každém kole aspoň s jednou novou.
- Výsledek je hypotéza: silné signály jdou do návrhu, slabé jako otázka do testovací karty pro Vojtu.

**Doplnění (Vojta 21. 12.):** Výzkum s 12 hráči testuje hypotézy, Továrna staví, a proto s nimi rovnou testuje, jestli hotová feature funguje. Po každé feature 3 hráči na skutečném sestavení (našel, pochopil, dokončil, s důkazem), před TestFlightem a před vydáním všech 12. Postup je ve skillu `uzivatelsky-test`, hráči v `pravidla/hraci/`.
