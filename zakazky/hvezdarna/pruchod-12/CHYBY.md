# Chyby z průchodu 12 hráčů

Řazení: závažnost × počet hráčů. Stav: ověřit / opravit / otázka / hotovo (commit).

| # | Závažnost | Hráči | Co | Rozhodnutí vedoucí |
|---|---|---|---|---|
| 1 | blokuje | Fatma B | „Stačí“ na větveném obrazci: hláška „4 z 7 hvězd · zbytek počká“, ale uloží se 0 a příště se kreslí od začátku. | V kódu potvrzeno (jadro.js dokonci). Pravidlo Vojta 19. 12.: kousek platí až se všemi hranami, jinak nic nepřidá a **počká**. Pravidlo zůstává, oprava: zapamatovat spojené hrany rozdělaného kousku a pokračovat od nich; hláška musí říkat pravdu. |
| 2 | blokuje | Fatma B | Návrat po 15+ min uprostřed tahu větveného obrazce: spojené čáry zmizí beze slova. | Stejná oprava jako 1 (uložit rozdělané hrany při skrytí appky). |
| 3 | vážná | Fatma B | Nečitelný JSON v uložení: nová hra bez hlášky, záloha se nepoužije. | Opravit: zkusit zálohu a říct to. |
| 4 | vážná | Fatma B | Bez sítě karta tvrdí „ještě píšu a přijde v další verzi“. | Ověřit po b9c0ebb a v appce (texty jsou uvnitř); text nesmí lhát. |
| 5 | vážná | Fatma B | Zdroje a licence česky v turecké hře; obchod a názvy oblohy anglicky; souhvězdí latinsky. | Jména řeší jmena-jazyky; nadpisy a věty ve Zdrojích přeložit. |

Další nálezy jsou v zaznamy/*.md, doplní se po dávce.
