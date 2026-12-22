
# Recepty na připravené stavy (atrapa, port 18902), ověřil Jaroslav B

Vše zkoušeno na sestavení 35d588b, 390×768, cs.

## Základ (společný)
1. Na atrapě spusť hru a dohraj první kousek (stačí 2 s podržet hvězdu), ať vznikne uložení.
2. Otevři `http://localhost:18902/prazdna` (hra neběží, nepřepíše ti uložení).
3. Vlož pomocníky (jednou na každé načtení stránky):

```js
window.K='sit:mirasky:postup';
window.S=()=>JSON.parse(localStorage[K]);
window.H=d=>(new Date(d).getTime()-new Date(d).getTimezoneOffset()*6e4)/36e5-262968; // herní hodiny od 1. 1. 2000
window.U=async(f,kdy)=>{const o=S(); const d=await (await fetch('/data.json')).json(); o.meta.ladeni=Object.assign(o.meta.ladeni||{},{posunH:(new Date(kdy)-Date.now())/36e5}); const T=H(kdy); o.stav.doplneno=T; o.stav.mechanika=true; o.meta.obKonecH=T-1; o.meta.nastaveni.kviz=false; f&&f(o.stav,o.meta,d,T); o.ulozeno=Date.now(); localStorage[K]=JSON.stringify(o); localStorage['sit:mirasky:zaloha']=localStorage[K];};
window.tier=(s,n)=>{s.otevrene=Array.from({length:n},(_,i)=>i+1)};
localStorage.zaklad=localStorage.zaklad||localStorage[K]; localStorage[K]=localStorage.zaklad;
```
4. Spusť recept a otevři `http://localhost:18902/?lang=cs`.
Kvíz je receptem vypnutý (`nastaveni.kviz=false`). Po snímku obrazovky nástrojem se může obloha posunout (viz chyba s `resize` v jaroslav-b.md), před tahem udělej nový snímek.

## O04, F17, F18 Mlhovina (čas 2027-01-02T12:00, mimo úplněk)
```js
await U((s,m,d,T)=>{tier(s,2); s.start=T-96; s.mlhovina=null; s.montaz=false; s.zasobnik=0; s.posledni=T-1; s.posledniNova='zaklad'; s.predchoziNova=false; s.posledniMlhovina=null; s.zaverka=null},'2027-01-02T12:00')
```
Přejeď prstem vodorovně sem a tam po celé ploše (x 80 až 310, y 190 až 530): „+160 světla“. F18: tlačítko „Jen hvězdy“ dá obyčejný kousek.

## O05, F19, pak O06, F20 Expozice a roj Kvadrantidy (2027-01-02T22:00)
```js
await U((s,m,d,T)=>{tier(s,3); s.start=T-240; s.montaz=true; s.mlhovina=null; s.zasobnik=0; s.posledni=T-1; s.posledniNova='zaklad'; s.predchoziNova=false; s.zaverka=null},'2027-01-02T22:00')
```
Opiš oblouk proti směru hodin kolem středu kruhu (střed asi 195,300, poloměr 110). Hned po něm naskočí roj (klepej na meteory, „0 z 8“). Po roji výsledek Expozice.

## O08 Vyvolání snímku (ráno po Expozici, 2027-01-03T08:00)
Po receptu výše (neobnovuj základ):
```js
await U((s,m,d,T)=>{s.zasobnik=1.5; s.zaverka={t:H('2027-01-03T00:00'),kvalita:0.99}; s.predchoziNova=false},'2027-01-03T08:00')
```

## F13 až F16 překážky, F09, F11
```js
window.najdiN=async(moz,chci)=>{const J=await import('/jadro.js'); for(let n=1;n<500;n++){const r=J.nahoda(S().stav.seed,n); if(r()<0.35&&moz[Math.floor(r()*moz.length)]===chci) return n}};
window.prekazka=async(druh,tierN,kdy,moz)=>{const n=await najdiN(moz,druh); await U((s,m,d,T)=>{tier(s,tierN); s.start=T-720; s.zasobnik=3; s.n=n; s.posledni=T-10; s.montaz=false; s.mlhovina=null; s.zaverka=null; for(const t of s.otevrene) for(const id of s.tiery[t-1]) s.postup[id]=0; s.vybrane=null},kdy)};
await prekazka('letadlo',2,'2027-01-10T12:00',['letadlo']);            // letadlo vidět po 6 s
await prekazka('vlacek',3,'2027-01-10T17:30',['letadlo','vlacek']);    // řada teček po ~20 s; kousek větší než displej: dvojklep vedle, pak „Kde jsou?“ (F09, F10)
await prekazka('mraky',4,'2027-01-10T12:00',['letadlo','mraky']);      // oranžové mraky přeletí během prvních ~15 s; „Dalekohled“ + držet prst = kruh (F11)
await prekazka('mlha',6,'2027-01-10T12:00',['letadlo','mraky','mlha']); // opar u obzoru
```
(Vždy jen jeden z řádků, každý na čistém základu.)

## O47 Santa (2026-12-22T22:00)
```js
await U((s,m,d,T)=>{tier(s,2); s.start=T-240; s.zasobnik=3; s.posledni=T-10; s.santa=null; s.montaz=false; s.mlhovina=null; s.zaverka=null},'2026-12-22T22:00')
```
Ověřeno: po tahu přijde roj Ursid, „Přeskočit“, ve výsledku sáně (`#santa`), klepnutí dá +25 světla.

Oprava (jaroslav-a, db6eb66, port 18910): Santa se ukáže jen u souhvězdí ze skupiny 2 a výš, proto v receptu dej `tier(s,3)` a dohraj skupiny 1 a 2 (`for(const id of [...s.tiery[0],...s.tiery[1]]) s.postup[id]=999`).

## S16, F58, F59, F61, O16 všech 88 a Messier
```js
await U((s)=>{for(const k in s.postup) s.postup[k]=999; s.zasobnik=3},'2026-12-22T12:00')
```
Atlas, dole „Messierův katalog“, klepnout na M 1, mapa „Zmapovat: M 1“, přejet plochu: karta s fotkou.

## S20 prázdné album
```js
await U((s,m)=>{for(const k in s.postup) s.postup[k]=0; m.obNavsteva=2; m.navstevy=2; m.odemcene={}; m.rekordy={}},'2026-12-22T12:00')
```

## S10, S11, F31 prázdný zásobník
```js
await U((s)=>{s.zasobnik=0},'2026-12-22T12:00')
```

## O11, S39, S40 poškozené uložení (na prazdna, bez pomocníků navíc)
```js
localStorage['sit:mirasky:postup']='{"a":1}';                 // se zálohou: hláška a záloha
localStorage.removeItem('sit:mirasky:zaloha');                 // navíc: „Postup nejde načíst“
localStorage['sit:mirasky:postup']='{xx';                      // nečitelné: tiše nová hra (chyba)
```
Od sestavení 73a3d7f už nečitelné uložení novou hru tiše nezaloží: se zálohou ji načte, bez zálohy zobrazí „Postup nejde načíst“ (Kenji A).

## Jasná noc: F44, S31, S32, S35 (2027-01-10T12:00, kousek Rak)
```js
await U((s,m,d,T)=>{tier(s,2); s.start=T-240; s.zasobnik=3; s.posledni=T-10; s.montaz=false; s.mlhovina=null; s.zaverka=null; m.souhlas=true; m.reklamaOsobni=false; m.jasna={den:0,n:0}; m.obNavsteva=2; m.navstevy=2},'2027-01-10T12:00')
```
Kousek dokonči skutečným tahem (podržení dá 0 hvězd a Jasná noc se nenabídne). Na 390×768 hvězdy asi (105,440), (208,366), (285,190), (251,564) a (240,315); vždy ověř snímkem.
Bez parametru dostaneš „+100 světla navíc“, `?lang=cs&sit-reklama=skipped` hlášku „nedoběhla“, `?sit-reklama=unavailable` hlášku „nenačetla“ a nabídka zmizí.
S35: `Object.defineProperty(navigator,'onLine',{configurable:true,get:()=>false}); dispatchEvent(new Event('offline'))` nabídku skryje.

## Kvíz: F48, F49, F50, S23
```js
await U((s,m,d,T)=>{tier(s,2); s.start=T-240; for(const id of s.tiery[0].slice(0,5)) s.postup[id]=999; s.zasobnik=3; s.posledni=T-10; m.obNavsteva=3; m.navstevy=3; m.obKonecH=T-20; m.nastaveni.kviz=true; m.kviz=null; m.kvizStav={}; m.souhlas=true},'2027-01-10T12:00')
```
S23 („Kvíz vypneš v Nastavení“): stejně, ale `m.kvizStav={preskoceno:3,odPreskoceni:2}`. Pořadí otázek se po obnovení mění, pro 3 ze 3 poznávej obrázky.

## F47, S08 denní série
```js
await U((s,m,d,T)=>{s.zasobnik=0; s.posledni=T-1; const D=Math.floor(T/24); m.denni={den:D-1,id:'Ari',n:5,hotovo:D-5,posledni:D-5,posun:1}},'2027-01-10T12:00')
```
Mapa: „Dnešní souhvězdí“, podržet hvězdu 2,3 s (panel prohlížeče musí být vidět). Druhý den: totéž s `'2027-01-11T12:00'` a `s.zasobnik=0`.

## S15 vše z otevřené skupiny hotovo
```js
await U((s,m,d,T)=>{tier(s,1); s.start=T-240; for(const id of s.tiery[0]) s.postup[id]=999; s.zasobnik=3},'2027-01-10T12:00')
```

## F43 nabídka výměny ve výsledku
Recept Jasná noc a navíc `m.videno=m.videno.filter(x=>x!=='ob_vymena'); s.dalekohled=0; s.svetlo=117`. Po tahu rozbal výsledek tažením nahoru.

## F92 tichá nabídka upozornění, F100 plán
```js
await U((s,m,d,T)=>{m.upozorneni={zap:false,odmitnuto:H('2027-01-05T12:00'),znovu:1,typy:{}}; m.obNavsteva=3; m.navstevy=3; m.obKonecH=H('2027-01-10T11:00'); s.zasobnik=1},'2027-01-10T12:00')
```
Navíc smaž `localStorage['sit:_sit:mirasky:upoz-povoleno']` a otevři `?lang=cs&sit-upoz=1`. Přepínač je ve výsledku po tahu. Plán: `meta.upozPlan` po odchodu ze hry.

## S29, S30, O41 souhlas
Recept Jasná noc a navíc `m.souhlas=false`. Po tahu „Další kousek“: klepnutí mimo kartu = odložit, „Odmítnout“ = S30.

## S53, S54 nesetmí se, nov
`await U((s,m)=>{m.sirkaRucne=70; s.misto.sirka=70; m.poloha={zap:false}},'2027-06-21T23:00')` a Dnešní noc. Nov: čas `'2027-01-07T21:00'`.

## O23 až O27, S24, S25 obchod bez nákupů
`m.vlastnene=[]`. Na release (18802) jsou ceny „–“ (S24); uložení tam přeneseš přes `window.name` (stejná karta).

## S43 omezení pohybu (čistý start)
Po smazání uložení na `prazdna` vlož `index.html` přes `document.write` s podvrženým `matchMedia` pro `prefers-reduced-motion`; Nastavení pak má „Omezit pohyb“ zapnuté.

## Pozor
- Hra při odchodu ze stránky ukládá: `localStorage` měň jen na `prazdna`.
- Nákupy z dřívějška zůstávají v `meta.vlastnene`.
- Podržení hvězdy a 30s strop tahu běží jen, když se panel prohlížeče překresluje (ve skrytém panelu nemusí).
