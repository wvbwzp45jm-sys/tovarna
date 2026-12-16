---
name: recenze-designu
description: Jak továrna spouští nezávislou recenzi designu (brány B2, B3, B5 a diagnóza): co dát recenzentovi, co mu nedat, jak zapsat nálezy a rozhodnout o bráně.
---
# Recenze designu

1. **Připrav vstup:** snímky (soubory) nebo cesty k HTML náčrtům, ZADANI.md a výstup `automaticke-kontroly`. **Nedávej** SMER.md, ROZHODNUTI.md, zdůvodnění designéra ani konverzaci. Recenzent hodnotí výsledek, ne záměr.
2. **Zavolej recenzenta vždy znovu** (nový agent, bez historie). U variant směru zamíchej pořadí a pojmenuj je neutrálně (X, Y, Z).
3. Recenzent zapíše nálezy do RECENZE.md (ID pravidla, místo, důkaz, závažnost 0–4, náprava).
4. **Ověř si 2–3 nejzávažnější nálezy sama** na snímku nebo v kódu. Recenzent se může mýlit. Nález, který neplatí, označ jako „neplatí, protože…“ a neodstraňuj ho.
5. **Rozhodnutí o bráně:** všechna [A] zelená, žádná 3–4 a dvojky s opravou nebo s důvodem v ROZHODNUTI.md.
6. **Učení:** když Vojta později najde chybu, kterou recenze nechytila, přidej do `pravidla/RECENZE.md` vzorový případ nebo nové pravidlo (s datem a původem).
