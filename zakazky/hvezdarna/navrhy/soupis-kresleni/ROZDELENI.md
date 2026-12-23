# Rozdělení na kousky (23. 12. 2026)

Kousek = jeden tah, nejvýš 8 čar. Podrobnosti a tahy v rozdeleni.json, výpočet data/kousky.py v repu mirasky.

| Obloha | Souhvězdí | Hvězd | Čar | Kousků | S jednou čárou |
|---|---|---|---|---|---|
| Dnešní obloha (IAU) | 88 | 699 | 657 | 159 | 6 |
| Řecké mýty I | 12 | 147 | 148 | 32 | 0 |
| Čínská obloha (ukázka) | 6 | 32 | 28 | 9 | 0 |
| Ptolemaiovo nebe | 48 | 725 | 687 | 150 | 1 |
| Hvězdy Solné mělčiny | 12 | 71 | 61 | 20 | 1 |
| Ukázka: Solná mělčina | 5 | 28 | 27 | 7 | 0 |
| Vzorová obloha (test) | 3 | 13 | 12 | 3 | 0 |

## Dnešní obloha (IAU)

| Souhvězdí | Hvězd | Čar | Kousků | Čar v kousku | Nových hvězd |
|---|---|---|---|---|---|
| Andromeda (And) | 14 | 13 | 4 | 3 + 4 + 3 + 3 | 4 + 4 + 3 + 3 |
| Vývěva (Ant) | 4 | 3 | 1 | 3 | 4 |
| Rajka (Aps) | 4 | 3 | 1 | 3 | 4 |
| Orel (Aql) | 9 | 8 | 2 | 4 + 4 | 5 + 4 |
| Vodnář (Aqr) | 11 | 10 | 2 | 6 + 4 | 7 + 4 |
| Oltář (Ara) | 8 | 8 | 3 | 3 + 3 + 2 | 4 + 3 + 1 |
| Beran (Ari) | 6 | 5 | 1 | 5 | 6 |
| Vozka (Aur) | 8 | 8 | 1 | 8 | 8 |
| Pastýř (Boo) | 9 | 10 | 2 | 5 + 5 | 6 + 3 |
| Velký pes (CMa) | 12 | 13 | 2 | 7 + 6 | 7 + 5 |
| Malý pes (CMi) | 2 | 1 | 1 | 1 | 2 |
| Honicí psi (CVn) | 2 | 1 | 1 | 1 | 2 |
| Rydlo (Cae) | 3 | 2 | 1 | 2 | 3 |
| Žirafa (Cam) | 7 | 6 | 1 | 6 | 7 |
| Kozoroh (Cap) | 9 | 9 | 2 | 5 + 4 | 6 + 3 |
| Lodní kýl (Car) | 11 | 10 | 2 | 5 + 5 | 6 + 5 |
| Kasiopeja (Cas) | 5 | 4 | 1 | 4 | 5 |
| Kentaur (Cen) | 19 | 18 | 4 | 4 + 5 + 5 + 4 | 5 + 5 + 5 + 4 |
| Cefeus (Cep) | 5 | 5 | 1 | 5 | 5 |
| Velryba (Cet) | 13 | 14 | 2 | 7 + 7 | 7 + 6 |
| Chameleon (Cha) | 5 | 5 | 1 | 5 | 5 |
| Kružítko (Cir) | 3 | 2 | 1 | 2 | 3 |
| Rak (Cnc) | 5 | 4 | 2 | 2 + 2 | 3 + 2 |
| Holubice (Col) | 7 | 6 | 2 | 3 + 3 | 4 + 3 |
| Vlasy Bereniky (Com) | 3 | 2 | 1 | 2 | 3 |
| Jižní koruna (CrA) | 6 | 5 | 1 | 5 | 6 |
| Severní koruna (CrB) | 7 | 6 | 1 | 6 | 7 |
| Pohár (Crt) | 8 | 8 | 2 | 3 + 5 | 4 + 4 |
| Jižní kříž (Cru) | 4 | 2 | 2 | 1 + 1 | 2 + 2 |
| Havran (Crv) | 5 | 5 | 1 | 5 | 5 |
| Labuť (Cyg) | 8 | 7 | 2 | 3 + 4 | 4 + 4 |
| Delfín (Del) | 5 | 5 | 1 | 5 | 5 |
| Mečoun (Dor) | 6 | 5 | 2 | 2 + 3 | 3 + 3 |
| Drak (Dra) | 16 | 16 | 2 | 8 + 8 | 8 + 8 |
| Koníček (Equ) | 4 | 3 | 1 | 3 | 4 |
| Eridanus (Eri) | 31 | 30 | 4 | 8 + 8 + 7 + 7 | 9 + 8 + 7 + 7 |
| Pec (For) | 3 | 2 | 1 | 2 | 3 |
| Blíženci (Gem) | 18 | 17 | 5 | 4 + 3 + 4 + 4 + 2 | 5 + 3 + 4 + 4 + 2 |
| Jeřáb (Gru) | 9 | 8 | 3 | 3 + 3 + 2 | 4 + 3 + 2 |
| Herkules (Her) | 13 | 13 | 4 | 3 + 4 + 3 + 3 | 4 + 4 + 3 + 2 |
| Hodiny (Hor) | 8 | 7 | 1 | 7 | 8 |
| Hydra (Hya) | 17 | 17 | 3 | 5 + 6 + 6 | 5 + 6 + 6 |
| Malý vodní had (Hyi) | 4 | 4 | 1 | 4 | 4 |
| Indián (Ind) | 6 | 5 | 2 | 3 + 2 | 4 + 2 |
| Malý lev (LMi) | 3 | 2 | 1 | 2 | 3 |
| Ještěrka (Lac) | 9 | 9 | 2 | 3 + 6 | 4 + 5 |
| Lev (Leo) | 12 | 12 | 3 | 4 + 5 + 3 | 5 + 4 + 3 |
| Zajíc (Lep) | 6 | 5 | 2 | 3 + 2 | 4 + 2 |
| Váhy (Lib) | 7 | 7 | 2 | 4 + 3 | 5 + 2 |
| Vlk (Lup) | 11 | 11 | 2 | 5 + 6 | 6 + 5 |
| Rys (Lyn) | 8 | 7 | 1 | 7 | 8 |
| Lyra (Lyr) | 5 | 5 | 1 | 5 | 5 |
| Tabulová hora (Men) | 4 | 3 | 1 | 3 | 4 |
| Mikroskop (Mic) | 4 | 3 | 1 | 3 | 4 |
| Jednorožec (Mon) | 8 | 7 | 2 | 4 + 3 | 5 + 3 |
| Moucha (Mus) | 6 | 5 | 2 | 2 + 3 | 3 + 3 |
| Pravítko (Nor) | 3 | 2 | 1 | 2 | 3 |
| Oktant (Oct) | 3 | 3 | 1 | 3 | 3 |
| Hadonoš (Oph) | 8 | 8 | 1 | 8 | 8 |
| Orion (Ori) | 21 | 23 | 4 | 7 + 5 + 5 + 6 | 8 + 5 + 3 + 5 |
| Páv (Pav) | 10 | 10 | 2 | 5 + 5 | 6 + 4 |
| Pegas (Peg) | 9 | 9 | 2 | 5 + 4 | 6 + 3 |
| Perseus (Per) | 8 | 7 | 2 | 3 + 4 | 4 + 4 |
| Fénix (Phe) | 7 | 7 | 1 | 7 | 7 |
| Malíř (Pic) | 3 | 2 | 1 | 2 | 3 |
| Jižní ryba (PsA) | 10 | 10 | 2 | 5 + 5 | 6 + 4 |
| Ryby (Psc) | 17 | 18 | 3 | 6 + 6 + 6 | 6 + 6 + 5 |
| Lodní záď (Pup) | 9 | 9 | 2 | 5 + 4 | 6 + 3 |
| Kompas (Pyx) | 3 | 2 | 1 | 2 | 3 |
| Síť (Ret) | 5 | 5 | 1 | 5 | 5 |
| Sochař (Scl) | 4 | 3 | 1 | 3 | 4 |
| Štír (Sco) | 15 | 14 | 3 | 2 + 6 + 6 | 3 + 6 + 6 |
| Štít (Sct) | 4 | 3 | 2 | 2 + 1 | 3 + 1 |
| Had (Ser) | 12 | 12 | 2 | 6 + 6 | 7 + 5 |
| Sextant (Sex) | 3 | 2 | 1 | 2 | 3 |
| Šíp (Sge) | 4 | 3 | 2 | 2 + 1 | 3 + 1 |
| Střelec (Sgr) | 21 | 21 | 6 | 4 + 4 + 3 + 5 + 2 + 3 | 5 + 4 + 2 + 5 + 2 + 3 |
| Býk (Tau) | 8 | 7 | 2 | 4 + 3 | 5 + 3 |
| Dalekohled (Tel) | 3 | 2 | 1 | 2 | 3 |
| Jižní trojúhelník (TrA) | 4 | 4 | 1 | 4 | 4 |
| Trojúhelník (Tri) | 3 | 3 | 1 | 3 | 3 |
| Tukan (Tuc) | 6 | 6 | 1 | 6 | 6 |
| Velká medvědice (UMa) | 19 | 20 | 5 | 4 + 4 + 5 + 3 + 4 | 5 + 4 + 5 + 3 + 2 |
| Malá medvědice (UMi) | 7 | 7 | 1 | 7 | 7 |
| Plachty (Vel) | 11 | 11 | 2 | 6 + 5 | 7 + 4 |
| Panna (Vir) | 5 | 5 | 1 | 5 | 5 |
| Létající ryba (Vol) | 6 | 6 | 1 | 6 | 6 |
| Lištička (Vul) | 3 | 2 | 1 | 2 | 3 |

## Řecké mýty I

| Souhvězdí | Hvězd | Čar | Kousků | Čar v kousku | Nových hvězd |
|---|---|---|---|---|---|
| Velká medvědice (Kallistó) (medvedice-kallisto) | 19 | 20 | 5 | 4 + 4 + 5 + 3 + 4 | 5 + 4 + 5 + 3 + 2 |
| Kasiopeja (kassiopeia) | 5 | 4 | 1 | 4 | 5 |
| Perseus (perseus) | 9 | 8 | 2 | 4 + 4 | 5 + 4 |
| Andromeda (andromeda) | 14 | 13 | 4 | 3 + 4 + 3 + 3 | 4 + 4 + 3 + 3 |
| Pegas (pegasos) | 9 | 9 | 2 | 5 + 4 | 6 + 3 |
| Orion (orion-lovec) | 21 | 23 | 4 | 7 + 5 + 5 + 6 | 8 + 5 + 3 + 5 |
| Strážce medvědice (Bootés) (arktofylax) | 9 | 10 | 2 | 5 + 5 | 6 + 3 |
| Panna (Díké) (panna-dike) | 5 | 5 | 1 | 5 | 5 |
| Klečící (Héraklés) (engonasin) | 14 | 14 | 4 | 3 + 4 + 3 + 4 | 4 + 4 + 3 + 3 |
| Hadonoš s hadem (ofiuchos) | 21 | 21 | 4 | 5 + 4 + 6 + 6 | 6 + 3 + 7 + 5 |
| Drak (drak) | 16 | 16 | 2 | 8 + 8 | 8 + 8 |
| Kéfeus (kefeus) | 5 | 5 | 1 | 5 | 5 |

## Čínská obloha (ukázka)

| Souhvězdí | Hvězd | Čar | Kousků | Čar v kousku | Nových hvězd |
|---|---|---|---|---|---|
| Severní naběračka (beidou) | 7 | 6 | 1 | 6 | 7 |
| Tři hvězdy (shen) | 7 | 6 | 3 | 2 + 2 + 2 | 3 + 2 + 2 |
| Srdce (xin) | 3 | 2 | 1 | 2 | 3 |
| Tkadlena (zhinu) | 3 | 2 | 1 | 2 | 3 |
| Buben u řeky (hegu) | 3 | 2 | 1 | 2 | 3 |
| Luk a šíp (hushi) | 9 | 10 | 2 | 5 + 5 | 6 + 3 |

## Ptolemaiovo nebe

| Souhvězdí | Hvězd | Čar | Kousků | Čar v kousku | Nových hvězd |
|---|---|---|---|---|---|
| Malá medvědice (umi) | 7 | 7 | 1 | 7 | 7 |
| Velká medvědice (uma) | 22 | 22 | 4 | 5 + 4 + 6 + 7 | 6 + 4 + 5 + 7 |
| Drak (dra) | 24 | 23 | 4 | 5 + 5 + 5 + 8 | 6 + 5 + 5 + 8 |
| Kéfeus (cep) | 11 | 10 | 3 | 2 + 4 + 4 | 3 + 4 + 4 |
| Pastýř (boo) | 22 | 21 | 4 | 6 + 5 + 4 + 6 | 7 + 5 + 4 + 6 |
| Severní koruna (crb) | 6 | 5 | 1 | 5 | 6 |
| Klečící (her) | 24 | 23 | 4 | 6 + 5 + 5 + 7 | 7 + 5 + 5 + 7 |
| Lyra (lyr) | 10 | 9 | 2 | 5 + 4 | 6 + 4 |
| Pták (cyg) | 15 | 14 | 3 | 6 + 4 + 4 | 7 + 4 + 4 |
| Kasiopeja (cas) | 10 | 9 | 3 | 3 + 3 + 3 | 4 + 3 + 3 |
| Perseus (per) | 23 | 22 | 5 | 3 + 6 + 5 + 5 + 3 | 4 + 6 + 5 + 5 + 3 |
| Vozka (aur) | 11 | 10 | 2 | 5 + 5 | 6 + 5 |
| Hadonoš (oph) | 18 | 17 | 4 | 3 + 5 + 5 + 4 | 4 + 5 + 5 + 4 |
| Had (ser) | 17 | 16 | 4 | 2 + 3 + 5 + 6 | 3 + 3 + 5 + 6 |
| Šíp (sge) | 5 | 4 | 1 | 4 | 5 |
| Orel (aql) | 6 | 5 | 1 | 5 | 6 |
| Delfín (del) | 7 | 6 | 2 | 2 + 4 | 3 + 4 |
| Předek koně (equ) | 4 | 3 | 1 | 3 | 4 |
| Kůň (peg) | 15 | 15 | 2 | 8 + 7 | 9 + 6 |
| Andromeda (and) | 22 | 21 | 4 | 3 + 8 + 6 + 4 | 4 + 8 + 6 + 4 |
| Trojúhelník (tri) | 4 | 4 | 1 | 4 | 4 |
| Beran (ari) | 13 | 12 | 2 | 6 + 6 | 7 + 6 |
| Býk (tau) | 19 | 18 | 5 | 3 + 2 + 5 + 3 + 5 | 4 + 2 + 5 + 3 + 5 |
| Blíženci (gem) | 16 | 15 | 5 | 3 + 3 + 2 + 4 + 3 | 4 + 3 + 2 + 4 + 3 |
| Rak (cnc) | 8 | 8 | 4 | 2 + 2 + 2 + 2 | 3 + 2 + 2 + 1 |
| Lev (leo) | 18 | 17 | 4 | 3 + 2 + 6 + 6 | 4 + 2 + 6 + 6 |
| Panna (vir) | 14 | 13 | 2 | 5 + 8 | 6 + 8 |
| Klepeta (lib) | 6 | 5 | 2 | 3 + 2 | 4 + 2 |
| Štír (sco) | 19 | 18 | 3 | 5 + 6 + 7 | 6 + 6 + 7 |
| Střelec (sgr) | 20 | 19 | 5 | 3 + 3 + 3 + 5 + 5 | 4 + 3 + 3 + 5 + 5 |
| Kozoroh (cap) | 13 | 12 | 2 | 8 + 4 | 9 + 4 |
| Vodnář (aqr) | 28 | 27 | 6 | 2 + 5 + 5 + 6 + 5 + 4 | 3 + 5 + 5 + 6 + 5 + 4 |
| Ryby (psc) | 24 | 23 | 4 | 5 + 6 + 6 + 6 | 6 + 6 + 6 + 6 |
| Ketos (cet) | 16 | 15 | 4 | 3 + 3 + 5 + 4 | 4 + 3 + 5 + 4 |
| Orion (ori) | 29 | 28 | 5 | 6 + 6 + 5 + 7 + 4 | 7 + 6 + 5 + 7 + 4 |
| Řeka (eri) | 31 | 30 | 5 | 7 + 6 + 6 + 6 + 5 | 8 + 6 + 6 + 6 + 5 |
| Zajíc (lep) | 12 | 12 | 4 | 3 + 2 + 5 + 2 | 4 + 2 + 4 + 2 |
| Pes (cma) | 11 | 10 | 3 | 4 + 3 + 3 | 5 + 3 + 3 |
| Prokyon (cmi) | 2 | 1 | 1 | 1 | 2 |
| Argó (argo) | 39 | 40 | 7 | 6 + 6 + 5 + 5 + 6 + 7 + 5 | 7 + 6 + 5 + 4 + 6 + 6 + 5 |
| Hydra (hya) | 23 | 22 | 3 | 7 + 8 + 7 | 8 + 8 + 7 |
| Pohár (crt) | 7 | 6 | 1 | 6 | 7 |
| Havran (crv) | 7 | 6 | 3 | 2 + 2 + 2 | 3 + 2 + 2 |
| Kentaur (cen) | 34 | 35 | 7 | 3 + 5 + 6 + 6 + 5 + 5 + 5 | 4 + 5 + 5 + 5 + 5 + 5 + 5 |
| Šelma (lup) | 13 | 12 | 3 | 3 + 4 + 5 | 4 + 4 + 5 |
| Oltář (ara) | 5 | 4 | 1 | 4 | 5 |
| Jižní koruna (cra) | 5 | 4 | 1 | 4 | 5 |
| Jižní ryba (psa) | 10 | 9 | 2 | 4 + 5 | 5 + 5 |

## Hvězdy Solné mělčiny

| Souhvězdí | Hvězd | Čar | Kousků | Čar v kousku | Nových hvězd |
|---|---|---|---|---|---|
| Brodařova lampa (dulbet) | 6 | 5 | 2 | 3 + 2 | 4 + 2 |
| Brodařská hůl (stomvel) | 6 | 5 | 1 | 5 | 6 |
| Solné hrablo (rugdal) | 6 | 5 | 2 | 3 + 2 | 4 + 2 |
| Nůše (melsud) | 6 | 5 | 3 | 2 + 2 + 1 | 3 + 2 + 1 |
| Rákos (nyrbol) | 6 | 5 | 2 | 3 + 2 | 4 + 2 |
| Solná pec (bramdet) | 6 | 6 | 1 | 6 | 6 |
| Brodní kameny (rodvem) | 6 | 5 | 1 | 5 | 6 |
| Solný krab (sedvul) | 6 | 5 | 2 | 3 + 2 | 4 + 2 |
| Soumar (kelbod) | 6 | 5 | 2 | 3 + 2 | 4 + 2 |
| Lelek (gyltem) | 5 | 4 | 2 | 2 + 2 | 3 + 2 |
| Plochý člun (tolgad) | 6 | 5 | 1 | 5 | 6 |
| Měch na vodu (stavlum) | 6 | 6 | 1 | 6 | 6 |

## Ukázka: Solná mělčina

| Souhvězdí | Hvězd | Čar | Kousků | Čar v kousku | Nových hvězd |
|---|---|---|---|---|---|
| Brodařova lampa (dulbet) | 6 | 6 | 1 | 6 | 6 |
| Rákos (kesbyl) | 7 | 6 | 2 | 3 + 3 | 4 + 3 |
| Nůše (vagdul) | 5 | 6 | 1 | 6 | 5 |
| Solné hrablo (sebrud) | 5 | 4 | 2 | 2 + 2 | 3 + 2 |
| Brodařská hůl (strelm) | 5 | 5 | 1 | 5 | 5 |

## Vzorová obloha (test)

| Souhvězdí | Hvězd | Čar | Kousků | Čar v kousku | Nových hvězd |
|---|---|---|---|---|---|
| Velký vůz (velky-vuz) | 7 | 7 | 1 | 7 | 7 |
| Orionův pás (pas) | 3 | 2 | 1 | 2 | 3 |
| Letní trojúhelník (letni-trojuhelnik) | 3 | 3 | 1 | 3 | 3 |
