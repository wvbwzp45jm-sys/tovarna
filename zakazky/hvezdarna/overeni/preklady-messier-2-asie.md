# Kontrola překladů Messier: ja, ko, zh-hans, zh-hant (druhý model, 21. 12. 2026)

Zkontrolováno všech 110 karet ve 4 jazycích proti `karty.json` (cs i en). Po opravách: v každém jazyce 110 objektů, 3 neprázdné oddíly, indent 1. Necommitováno.

Významové chyby nebo špatná čísla v překladech jsem nenašla.

## Opravy

| jazyk | karta | problém | před | po |
|---|---|---|---|---|
| ja | M107 historie | změna zdroje (poslední věta) | M104からM109までの天体は、すべてメシャンが見つけました。カナダの天文学者ヘレン・ソーヤー・ホッグがカタログに加えたのは、1947年になってからです。 | M104からM109までの天体は、メシエの元のカタログにはありませんでした。天文学者たちが加えたのは、20世紀になってからです。 |
| ko | M107 historie | změna zdroje | M104부터 M109까지는 모두 메섕이 찾아냈고, 캐나다 천문학자 헬렌 소여 호그가 1947년에야 목록에 더했어요. | M104부터 M109까지의 천체는 메시에의 원래 목록에는 없었어요. 천문학자들이 20세기에 들어서야 더했어요. |
| zh-hans | M107 historie | změna zdroje | 从 M104 到 M109 的天体都是梅尚发现的，直到 1947 年，加拿大天文学家海伦·索耶·霍格才把它们加进星表。 | M104 到 M109 这几个天体原本不在梅西耶的星表里，到了 20 世纪，天文学家才把它们加进去。 |
| zh-hant | M107 historie | změna zdroje | 從 M104 到 M109 的天體都是梅尚找到的，直到 1947 年，加拿大天文學家海倫·索耶·霍格才把它們加進星表。 | M104 到 M109 原本不在梅西爾的星表裡，到了 20 世紀，天文學家才把它們加進去。 |
| ja | M62 co_je | nesmyslné „asi ... skoro“ | 約120億歳近くで | 120億歳近くで |
| ko | M32 najdi, co_je; M33 co_je; M110 co_je | jméno M31 jinak než v messier.json | 안드로메다은하 | 안드로메다 은하 |
| ja | M22 historie | „amatér“ bez „astronom“ je pro dítě nejasné | アマチュア、アブラハム・イーレ | アマチュア天文家アブラハム・イーレ |
| ko | M22 historie | totéž | 아마추어 아브라함 일레 | 아마추어 천문가 아브라함 일레 |
| ja | M93 historie | titul Chevalier přepsaný tak, že vypadá jako jméno | シュヴァリエ・ダンゴス | 騎士ダンゴス |

M105 si rok 1947 a Hoggovou nechává.

## Zvlášť posuzované

- blue stragglers: ja 青色はぐれ星, ko 청색 낙오성, zh-hans 蓝离散星, zh-hant 藍掉隊星. Zavedené a v kartách vysvětlené, neměněno.
- starburst (M61): ja スターバースト銀河, ko 폭발적 항성생성 은하, zh-hans 星暴星系, zh-hant 星遽增星系. Věta před termínem ho vysvětluje, neměněno.
- Kastor (M35): jde o postavu (má nohy), ne o hvězdu, takže 卡斯托尔 / 卡斯托爾 s „双胞胎中的“ je správně. 北河二 by bylo špatně.

## Pro rodilého mluvčího (neměněno)

1. zh-hans/zh-hant M43: přepis d’Ortous de Mairan 道图斯·德梅朗 / 道圖斯·德梅蘭 (koncové s se francouzsky nečte).
2. zh-hans/zh-hant M57: Darquier 达尔奎耶 / 達爾奎耶, podle výslovnosti spíš 达尔基耶 / 達爾基耶. zh-hant Antoine 安東, možná lépe 安托萬.
3. zh-hans/zh-hant M4, M16, M35: ověřit zavedený přepis de Chéseaux (德谢索 / 德謝索).
4. zh-hant M35: 卡斯托爾, na Tchaj-wanu možná obvyklejší 卡斯托.
5. zh-hant a ko M61: jsou 星遽增星系 a 폭발적 항성생성 은하 srozumitelné pro desetileté dítě?
6. zh-hans M74: 宏伟旋涡, odborně bývá 宏象旋涡星系.
7. zh-hans M9 (a M2): vazba „最…的之一“ zní hovorově.
8. ko M13, M92: karty i jména ve hře mají 허큘리스자리, ale `data/karty/texty/ko.json` používá 헤르쿨레스자리 (odborný název). Sjednotit v celé hře.

## Nesoulad cs a en ve zdroji (překlady se drží en nebo obou, neměněno)

- M5: en vynechává „německý astronom“.
- M10: cs „za letních nocí“, en „on July nights“.
- M38: cs začíná „také tahle patří k Vozce“, en „in winter, find Auriga“.
- M63: en vynechává „na jaře“.

## Návrhy pro hra/texty (neměněno)

- ja `cele_nebe_slib`: 「この商品一覧にある」 zní jako katalog. Návrh: 今回販売する有料の空5つすべて。今後追加される空は価格に含まれません。
- ko `cele_nebe_slib`: srozumitelné, volitelně přirozenější: 이번에 판매하는 유료 하늘 5개 전부. 나중에 나오는 하늘은 가격에 포함되지 않습니다.
- zh-Hans, zh-Hant `cele_nebe_slib`: bez návrhu.
- `k_co_je`, `ms_typ_oblak` ve všech čtyřech: v pořádku.
