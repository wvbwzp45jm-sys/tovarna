
# Recepty na připravené stavy (atrapa, port 18902), ověřil Jaroslav B

Vše zkoušeno na sestavení 35d588b, 390×768, cs.

## Základ (společný)
1. Na atrapě spusť hru a dohraj první kousek (stačí 2 s podržet hvězdu), ať vznikne uložení.
2. Otevři `http://localhost:18902/parametry.json` (hra neběží, nepřepíše ti uložení).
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
Santa se má ukázat po dokončeném tahu (viz jaroslav-b.json, jestli se povedlo).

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

## O11, S39, S40 poškozené uložení (na parametry.json, bez pomocníků navíc)
```js
localStorage['sit:mirasky:postup']='{"a":1}';                 // se zálohou: hláška a záloha
localStorage.removeItem('sit:mirasky:zaloha');                 // navíc: „Postup nejde načíst“
localStorage['sit:mirasky:postup']='{xx';                      // nečitelné: tiše nová hra (chyba)
```
