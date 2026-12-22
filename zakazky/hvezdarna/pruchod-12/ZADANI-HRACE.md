# Zadání pro agenta, který hraje jednoho z 12 hráčů

Kontrola na sestavení, ne recenze. Česky a stručně. Hru neopravuj, do repa hry nesahej, nic necommituj.

## Příprava
1. Přečti svou personu v `~/kod/tovarna/pravidla/hraci/HRACI-12.md` (společné vlastnosti druhu + tvoje písmeno), „Technika“ a „Kontrola funkčnosti“ ve skillu `~/kod/tovarna/.claude/skills/uzivatelsky-test/SKILL.md` a v `SOUPIS.md` zatím JEN oddíl „Jak testovat“. Zbytek soupisu otevři až po části A.
2. Hra: zamčená kopie z tvého zadání, `~/kod/mirasky/dist/pruchod-dN` (release a atrapa, commit v souboru COMMIT). Release pusť na svém portu, atrapu na portu +100: `python3 -I -m http.server <port> --bind 127.0.0.1 --directory <složka>` přes Bash s run_in_background. Kopii neměň.
3. Prohlížeč: vestavěný (mcp__Claude_Browser__*). Otevři si vlastní záložku, u každého volání uváděj její tabId. Cizí záložky ani panel nezavírej, `tabs_close` jen na svou. Souběžně běží další hráči.
4. Skrytá záložka nespouští requestAnimationFrame: hra pak stojí. Není to nález. Když `document.hidden`, nahraď ho hned po načtení časovačem (`window.requestAnimationFrame = f => setTimeout(() => f(performance.now()), 16)`), nebo hru spusť ve viditelném iframu stejného původu, a do záznamu to napiš.
5. Šetři voláními: víc kroků v jednom browser_batch nebo javascript_tool, snímky v menším měřítku a jen jako důkaz.

6. **Nic nestahuj (Vojtovi pak na Macu vyskakuje dialog):** v prohlížeči otevírej jen stránku hry (`/` s parametry). Přímo neotevírej soubory `.json`, `.md`, `.txt`, `COMMIT` ani obrázky; obsah čti přes fetch nebo v terminálu. Když potřebuješ stránku stejného původu bez běžící hry, otevři `/prazdna` (odpověď 404). Hned po každém načtení hry vlož odchytávání, uložení Snímku noci, statistik, zálohy i sdílení se pak ověřuje podle `window.__stazeno`:

```js
if(!window.__stazeno){window.__stazeno=[];const c=HTMLAnchorElement.prototype.click;HTMLAnchorElement.prototype.click=function(){if(this.hasAttribute('download')){__stazeno.push([this.download,this.href]);return}return c.call(this)};addEventListener('click',e=>{const a=e.target.closest?.('a[download]');if(a){e.preventDefault();__stazeno.push([a.download,a.href])}},true)}
```

## A. Hraj jako persona (bez soupisu)
Čistá instalace, tvůj jazyk, šířka a písmo. Od prvního spuštění přes souhlas, první tah, výsledek a mapu až k zavření, pak druhá a třetí návštěva (posun času podle „Jak testovat“). Hráči z dávky D1 začnou hned po první návštěvě cílem „podívat se, co se dá v Oblohách koupit, co přesně dostanu, a zjistit, co umí Moje noc“.
Zapisuj po krocích, co vidíš, čekáš a co tě mate, a kde by persona skončila. Když by to vzdala, zapiš místo a důvod a pokračuj dál jako kontrola.

## B. Projdi soupis
Otevři `SOUPIS.md` a projdi všech 215 položek O, F a S. Co jsi viděl v části A, má „našel: ano“. Co jsi otevřel až podle soupisu, má „našel: ne“ s poznámkou „až podle soupisu“.
- Položky T: všude „neověřeno“, důkaz „jen telefon“.
- Položky S: použij simulaci ze soupisu, připravené uložení dělej na portu atrapy a napiš „připravený stav“.
- „dokončil: ano“ smíš dát, jen když výsledek opravdu nastal (stav uložení, text z obrazovky nebo snímek). Z kódu se ano nedává. Co jsi nestihl nebo nešlo, je „neověřeno“ s důvodem. Nic si nedomýšlej.
- Připravené stavy: hotové recepty jsou v `STAVY.md` (port v adresách změň na svůj). Když recept nesedí na novou verzi, oprav ho tam jednou větou, řádky ostatních nemaž.
- Známé chyby: až po části A otevři `CHYBY.md`. U řádků se stavem „hotovo“ zkus chybu znovu vyvolat podle postupu a napiš do svého .md tabulku „Ověření oprav“ (číslo | drží / nedrží / nešlo ověřit | důkaz). Řádky „otázka“ a „jazyky“ znovu nepopisuj, stačí číslo.
- Vývojářské menu (O43) až úplně nakonec.

## Výstup
1. `zaznamy/<hrac>.json`: `{"hrac","commit","zacatek","konec","polozky":{"O01":{"nasel":"ano|ne|neověřeno","pochopil":…,"dokoncil":…,"dukaz":"…"}, …}}`, všech 215 čísel. Ukládej průběžně, ať při přerušení zůstane, co máš.
2. `zaznamy/<hrac>.md`: průběh části A po krocích, místa zmatení, kde by skončil a proč, vrátil by se?, a tabulka chyb: položka | co se stalo | jak to zopakovat | závažnost (blokuje / vážná / drobná) | důkaz. Zvlášť „chyba“ (odporuje soupisu nebo textu hry) a „záměr nebo vzhled“ (názor persony).
3. Snímky jako důkaz chyb do `snimky/<hrac>/`, pokud je nástroj umí uložit; jinak popis a doslovný text.
Každou chybu si před zapsáním zopakuj na čistém stavu a vyluč artefakt testu (syntetický tah, skrytá záložka, posun času). Co zopakovat nejde, označ „jednou“.

Na konci zavři svou záložku a zastav svoje servery. Hlášení pošli až po skutečném dokončení: počty ano / ne / neověřeno po O, F, S, chyby podle závažnosti, kde by persona skončila, a co jsi neověřil a proč.
