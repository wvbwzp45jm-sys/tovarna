# Mirasky: Fatma A, 41, Istanbul, turečtina (29. 12. 2026 večer)
Syntetický uživatel. Zkušební sestavení (podle zadání e2aad1b), 360×640, `?lang=tr`, port 18812. Plynulost, zvuk ani skutečný prst nehodnoceny.

## Log kroků
| # | Vidím / čekám / mate mě | Akce | SEQ |
|---|---|---|---|
| 1 | Tečkovaná čára, zelený kruh, „Yıldızdan yıldıza çiz.“ Jasné. | Kassiopeia jedním tahem: 3 hvězdy, 97 % | 7 |
| 2 | Tři návrhy, vše „Ücretsiz“ | „Sonrakini seç“ → Koç → „Haritala: Koç“ | 7 |
| 3 | Chci zpátky. Nikde šipka ani křížek. Klepnu na „Koç“ vlevo nahoře | Nic, jen se rozehraje nápověda tahu | 2 |
| 4 | Zbývá ☰. V nabídce není „zpět na oblohu“ | Takımyıldızlar → šipka zpět → výběr | 3 |
| 5 | Po 1. čáře je dole velké „Sonra bitir“ | 1 klepnutí, „6 yıldızdan 2 tanesi · gerisi beklesin“ | 7 |
| 6 | Metro, přestup | Načtení po 2. čáře: stejné místo, čáry drží, „Bharani yıldızından devam et. Acele yok.“ | 7 |
| 7 | Po Koçu dám „Devam“, čekám výběr | Přijde lekce „Kuzeyi bul“ bez viditelného přeskočení | 4 |
| 8 | Kepheus už stojí 35 | Start 150 → 115; odchod bez čáry nevrátí nic, Kepheus je pak „Ücretsiz“ | 3 |
| 9 | (Day 30) Jsem v „Orion Bulutsusu“. V ☰ žádné jiné oblohy | Kniha i Işıkla je neukážou; po odchodu na mapu se v ☰ objeví „Gökyüzleri“ | 3 |
| 10 | Kniha nebe v ☰: „Gökyüzü kitabı“, 26/50, filtr Haritalanan | Otevřu hned | 7 |
| 11 | Yunus schválně křivě | 1 hvězda, 66 %, důvod i tlačítko „Yeniden haritala ve aç“ | 7 |
| 12 | Oprava | Zdarma, 97 %, karta otevřená | 7 |
| 13 | Mapa se staženým panelem, + a posun | Jména čtu, navzájem se nekryjí | 5 |

## Úkoly
| Úkol | Našla | Pochopila | Dokončila | Důkaz |
|---|---|---|---|---|
| 1 První souhvězdí, další | ano | ano | ano | kroky 1–2 |
| 2a Zpět bez čáry | ne napoprvé | ne | ano | první klepnutí (název) naprázdno, pak 3 klepnutí: ☰, Takımyıldızlar, šipka |
| 2b Zpět po čáře | ano | ano | ano | 1 klepnutí „Sonra bitir“ na mapu; panel tam nabízí jen „Parçayı bitir“, výběr jiného tlačítko nemá (dál jsem nezkoušela) |
| 2c Načtení uprostřed | ano | ano | ano | po 2. čáře i bez čáry pokračuje na stejném místě |
| 3a Jiné oblohy a ceny | až z mapy | z části | ano | balík $9,99; jednotlivě $1,99 / 2,99 / 3,99 / 1,99 / 2,99; test $0,99; čínská zdarma |
| 3b Kniha nebe | ano | ano | ano | krok 10 |
| 3c Odbytá karta | ano | ano | ano | 66 % → 97 %, „Kilidi açıldı“ |
| 4 Jména | ano | – | z části | viz chyba 4 |

Systémové Zpět při kreslení (nástrojem, historie prohlížeče) otevře nabídku, hru neopustí.

## Chyby
1. **Střední: po načtení se vrátí opuštěné místo, ne poslední obrazovka.** Začni souhvězdí bez čáry → ☰ → Takımyıldızlar → šipka zpět → mapa → načti stránku: jsi zase v kreslení, které jsi opustila. Ověřeno u Küçük Köpek (1×) a u Orion Bulutsusu (2×, jednou i po mezitím dokresleném Yunusu). Postup se neztratil.
2. **Střední: při kreslení a v mlhovině chybí v ☰ „Gökyüzleri“**, z mapy tam je. Kdo hledá odtud, usoudí, že jiné oblohy nejsou. (Může být záměr, pro hráčku je to chyba.)
3. **Střední: bez první čáry není viditelná cesta ven.** „Sonra bitir“ se ukáže až po první čáře. Klepnutí na název i na malou oblohu pod ním (zkoušeno v mlhovině) nic neudělá.
4. **Drobná: jméno zakrývá malý obrazec.** Yunus na mapě leží celý pod svým jménem i po 2× +. Čáry procházejí jmény (Büyükayı, Balıklar, Kassiopeia). Na malé obloze nad panelem jsou jména nahuštěná na čarách.
5. **Drobná: počet hvězd mlhoviny se po načtení změnil** z 0/4 na 0/7, bez hraní (jen jedno náhodné setření prachu). Příčinu neznám, viděno jednou.
6. **Drobná: anglický text v obchodě**: „Sample sky (test)“, „Three well-known asterisms…“. Zřejmě testovací položka, do vydání nepatří.

Konzole: jediná chyba `setPointerCapture … NotFoundError` ze syntetického tahu pomůcky, nepočítám ji hře.

## Jazyk (chyba)
- „Işıkla“ v nabídce a v nadpisu = „se světlem“, visí bez slovesa → „Işığın“ nebo „Işık“.
- „KUTBUNUN ÇEVRESİ“ = „okolí tvého pólu“ → „KUTUP ÇEVRESİ“.
- „En yüksekte 2:10 saatinde, güney yönünde.“ toporné → „Saat 2.10'da güneyde en yüksek konumunda.“ Stejně „Bu gece 2:40 saatine kadar“ → „Bu gece saat 2.40'a kadar“.
- „yarın yeniden“ za ziskem světla: nevím, co zítra → „yarın yine ışık kazanırsın“ (jestli to tak je).
## Jazyk (názor)
- „3 yıldız“ u souhvězdí čtu jako počet hvězd na nebi (Kassiopeia jich má pět) → ikony ★★★. Totéž „en az iki yıldızla haritala“ → „en az 2 yıldız alarak“.
- „Yalnızca yıldızlar“ je v mlhovině východ na mapu, ale nezní tak → „Şimdilik geç“.
- „Bütün gökyüzü“ = „celá obloha“, přitom jde o balík → „Tüm gökyüzleri“. „Haritala“ zní technicky, „Çiz“ je teplejší.

## Výtky (názor)
1. Šipka zpět má být na kreslení od první vteřiny, dole u palce. Všechny cesty ven bez čáry vedou přes pravý horní roh, jednou rukou daleko.
2. Světlo odejde při startu a po odchodu to nic nevysvětlí. „Ücretsiz“ u Kephea má být „Ödendi, devam et“.
3. Čínská obloha zdarma je až dole pod „SENİNKİLER“, za všemi placenými. Balík neříká, kolik ušetřím (jednotlivě 13,95, balík 9,99).
4. V knize nebe vypadá odbytý Yunus stejně jako ostatní. Hvězdy a zamčenou kartu ukáže až detail.
5. Souhlas s reklamou (atrapa) vyskočil hned po nepovedeném souhvězdí, když jsem chtěla další.
## Co potěšilo
- Návrat po přerušení na stejnou hvězdu a „Acele yok.“ Přesně pro metro.
- Nepovedená karta: důvod, kolik chybí („2 yıldız için %4 eksik kaldı“) a oprava zdarma a hned.
- Příběh Yunuse s „Eyüp'ün Tabutu“ zní přirozeně.
## Hlasem Fatmy
„Sakin, güzel bir oyun. Metroda kapanınca kaldığım yerden devam ediyor, buna bayıldım. Ama yanlış takımyıldızı seçince nasıl geri döneceğimi bulamadım, bir geri tuşu koyun lütfen.“ 4/5. Nevzdala to, nejblíž byla v kroku 3.

## Nevyzkoušeno
Hra bez sítě, skutečný telefon a prst, nákup a detail placené oblohy, čtení prachu v mlhovině, větší písmo, načtení po výměně aplikace na Androidu. Zeměpisná šířka 50° je z časového pásma testovacího Macu, ne nález. Postup hry na konci smazán přes Ayarlar → İlerlemeyi sil.
