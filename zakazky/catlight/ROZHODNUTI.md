# Rozhodnutí: Catlight: Blues Run Home

Drobnosti jedním řádkem. U zadání, směru, architektury a odchylek od Smaragdu všech 5 polí.

## 2026-12-16 · Zadání (návrh produkťáka, čeká na B0)
- **Varianty:** otázky 1–5 v ZADANI.md, přes noc platí doporučené volby a), Vojta je ráno potvrdí nebo změní.
- **Podle čeho:** ROZHODNUTÍ Blues (3/4 shora, rodinné, chycení = znovu místnost, pixel art, Hamlet A, 5 mechanik, menší kočky), NAZEV-ROZBOR (světlo = nebezpečí), TEST.md, H1–H4, PB2, PB3.
- **Námitka kritika:** (1) Rozsah: L za noc jen tehdy, když minimum = úroveň 1 + úvod + pauza/výsledek + PWA se zeleným dotykovým testem v noci; úrovně 2–3 jen jako bonus, nikdy na úkor odladění úrovně 1. (2) Ranní test na iPhonu zadání nepokrývá: v noci se testuje jen Chrome emulace, ne WebKit (multitouch joystick + Akce nikdy neověřen, long-press výběr a lupa, dvojklep zoom, gesto zpět od okraje, výška s lištou Safari). Domov má manifest se scope „/“ a SW na „/sw.js“: otevřeno z nainstalovaného Domova hra běží v jeho okně a na plochu přidat nejde (nutno otevřít odkaz v Safari) a Domovův SW (network-first) hru zachytává, dokud se nezaregistruje vlastní. (3) Úroveň 1 učí najednou tmu a světlo, přepínání, mříž, vypínač a psa, což odporuje „nejvýš 1 nová věc“ a ohrožuje cíl 30 s. K otázkám: 1a souhlas; 2a souhlas s výhradou (18/26 px prošlo testerem, ne Vojtou; dithering scény předpočítat do vrstvy, ne každý snímek); 3a souhlas, ale texty musí říkat „ve tmě tě nevidí, ale slyší“, jinak hluk v úrovni 2 působí jako porušení pravidla; 4a souhlas s úpravou (v úrovni 1 nejdřív tma a pes, vypínač až jako druhý krok s vlastní nápovědou); 5a souhlas.
- **Jak ověřeno:** B0 kritik; ráno Vojta.
- **Rozhodl:** vedoucí (přes noc), Vojta ráno
- **Brána B0:** pustit s úpravou: minimum = úroveň 1 + PWA, úrovně 2–3 až po zelené B5 úrovně 1; CSS touch-action, user-select a overscroll vypnout; v předání Vojtovi „otevři odkaz v Safari, pak Sdílet › Přidat na plochu“ a výslovně, že iOS a multitouch jsou neověřené (Z3).

## Drobnosti (produkťák, 16. 12.)
- Kód v novém repu `~/kod/catlight`, studio beze změny; sestavený náhled do `~/minie/projekty/tovarna/nahledy/catlight/` (Domov › Náhledy).
- Ze staré hry se kopírují sprity, ovládání a test API; pravidla světla a úrovně se píšou znovu (staré chyby H1).
- Hvězda 2 = „nezahlédli tě“ místo „bez chycení“ (TEST retest: po restartu ztrácela smysl).
- Zvuk mimo minimum i cíl, výchozí vypnutý, jen když zbyde čas.
- 3 úrovně místo 4; bedny a klín z m1 vyřazeny (OBSAH 5).
- Diagnóza staré hry nahrazena TEST.md a snímky `blues/test/*.jpg` z 11. 12.; nové snímky a výchozí recenze se nedělají (stará hra se nepřestavuje, jen bere jako vstup).

## 2026-12-16 22:00 · B0 za Vojtu: zadání přijato s úpravami kritika
- **Varianty:** otevřená rozhodnutí 1–5 (a/b) z produkťáka
- **Podle čeho:** zadání Vojty přes Minie (přes noc, ráno hratelné), ROZHODNUTI staré hry, VKUS, verdikt kritika B0
- **Rozhodnuto:** 1a, 2a, 3a, 4a, 5a. Úpravy: (1) tvrdé minimum = úvod + úroveň 1 odladěná + pauza + výsledek + localStorage + ?test=1 + PWA + dotykový test 390×844 a 320×568; úrovně 2–3 jen když minimum projde; (2) úroveň 1 učí po krocích: nejdřív tma a pes, pak vypínač s vlastní nápovědou; (3) texty „ve tmě tě nevidí, ale slyší“; (4) CSS: touch-action none na scéně, user-select none, overscroll-behavior none, bez zoomu dvojklepem; (5) dithering scény předpočítat do vrstvy; (6) hra má vlastní service worker a manifest se scope své složky; v předání Vojtovi „otevři v Safari, Sdílet → Přidat na plochu“ a výslovně: WebKit a multitouch neověřené (Z3).
- **Námitka kritika:** viz B0 výše
- **Jak ověřeno:** B4/B5 v prohlížeči; Z3 Vojta ráno
- **Rozhodla:** vedoucí s kritikem, Vojta ráno potvrdí
