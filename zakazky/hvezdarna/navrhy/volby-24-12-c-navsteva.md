# Mirasky 24. 12., balík C: první návštěva podle vlastního nebe

Zdroj: ZIVE-ZADANI.md verze 5, volba 1; NAVRH-NEBE-A-OKOLI.md oddíl 1 (přečíst celý, i co je neověřené). Obrázky `navrhy/nebe-a-okoli/orientace-*.png`. Až po balíku B.
**Přesná pravidla a texty: `PODKLAD-V5-STUPNE-NAVSTEVA-KUKATKO.md` oddíl 3, referenční výsledky `podklady/prvni-navsteva-okoli/prvni-navsteva.json`. Kde se liší od textu níž, platí podklad, kromě těchhle dvou bodů:**
- Hvězdičky za orientaci **ne** (podklad navrhuje 3★ do 4°, 2★ do 8°): podle ZIVE-ZADANI jsou hvězdičky jen za celé souhvězdí. Tah do 8° se uzná, dál „zkus to znovu“.
- **Canopus a Achernar stavět** na dva tahy (Výzkum 267b094), viz konec tohohle zadání.

- **Pořadí:** dvě lehká souhvězdí, orientace, souhvězdí vedle pólu, jedno navíc. Do 15° od rovníku pět souhvězdí po sobě, bez orientace.
- **Výběr cesty** podle pravidla v návrhu: hlavní (hvězdy ve 20–22 h aspoň 20°), náhradní (15°), jinak pět souhvězdí. Kde se do 22 h nesetmí, první tmavá hodina, a hra ji napíše.
- **Místo:** hra dnes zná jen šířku z časového pásma, polohu nežádá. Zůstává to tak. Argentina má pásmo pro celou zemi, Ushuaia vlastní: ověřit, jakou šířku která zóna dostane, a co udělá zóna bez známého místa.
- **Prvních pět** jako seznam, který jde měnit (`ceny.prvnich.seznam`), spočítaný jednou při prvním spuštění a uložený. Výběr podle EKONOMIKA-SVETLA.md oddíl 6. Seznam a orientace jsou společné pro ceny i stupeň 1.
- **Orientace není kreslení souhvězdí:** hráč prodlouží čáru k pólu, tah se uzná v okolí skutečného místa, hra říká „přibližně“. Prohrát nejde. Jižní pól je prázdný kroužek, žádná vymyšlená hvězda. Světlo ani hvězdičky nedává, do postupu 88 se nepočítá.
- Věta vždy: „Pod tímhle místem je sever (jih). Najdeš ho i bez kompasu.“
- U slabých souhvězdí na jihu přiznat, že z města venku nemusí být vidět.
- **Rozehraná hra** návštěvu nedostane, prvních pět se nikomu nemění.
- Čísla polohy pólu a odchylek mít v testu z výpočtu, ne opsaná.

Hotovo: testy pro Prahu, Dillí, Mexiko, Singapur, Buenos Aires, Ushuaiu, Sydney, São Paulo ve všech 12 měsících. Tři umělí hráči: Praha, Buenos Aires, Sydney (podle ZIVE-ZADANI i Argentina a Austrálie). Vzhled orientace potvrdí Design.

## Vzhled a kde se podklady rozcházejí (24. 12. dopoledne)
Vzhled: `navrhy/orientace-a-kukatko.md` oddíl 1, snímky `orientace-okoli-snimky/`. Platí celý, kromě:
- **Cíl před zásahem bez popisku** „Polárka“ / „Jižní pól“ a text ho nejmenuje. V testu Výzkumu 4 ze 4 hráčů mířili na popisek a pravidlo přeskočili. Kroužek a tečky zůstávají, popisek se ukáže po zásahu. Text před tahem je z podkladu Výzkumu, věta po zásahu z návrhu Designu.
- **Uznat** konec tahu do 8° od cíle nebo do 44 px, podle toho, co je větší. Hvězdičky žádné.
- „Ukaž mi“ podle Designu (druhý nezdar nebo 10 s klidu). Světlo tím nikdo neztrácí, žádné se nedává.
- **Canopus a Achernar na dva tahy** (podklad oddíl 3, bod 1 až 5): Canopus k Achernaru, pak od Achernaru k rohu. Neplatí tedy věta Designu, že se druhá strana dokreslí sama. Kroužek rohu je vidět od začátku druhého tahu. Vzhled obou tahů, třetí strany a dvou vět po zásahu: konec `orientace-a-kukatko.md`, má přednost před tabulkou v oddílu 1. Zvednutí prstu mezi tahy není chyba, první strana se hned uloží.
  - Uznává se vzdálenost od rohu, ne od pólu. Hra říká „přibližně“.
  - Po zásahu navíc „Venku ho hledej na opačné straně, než je Orion a Sirius.“ Test: platí ve všech místech a měsících, kde se cesta nabízí.
  - Klepnutí místo tahu odpoví „Táhni prstem od jedné hvězdy k druhé.“ Platí i pro sever a Kříž.
  - Při písmu 200 % je na konci vidět i obzor.
- Test čeká pole `poradi` z `prvni-navsteva.json`. `poradi_bez_canopu` je jen záloha, kdyby cesta neprošla hráči.
