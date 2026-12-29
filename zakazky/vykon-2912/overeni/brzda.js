window.__f={q:new Map(),i:0,dalsi:0};window.requestAnimationFrame=(f)=>{__f.q.set(++__f.i,f);return __f.i;};window.cancelAnimationFrame=(i)=>{__f.q.delete(i);};
window.__snimek=(t)=>{if(t<__f.dalsi||!__f.q.size)return;__f.dalsi=Math.max(t,__f.dalsi+16.7);const q=[...__f.q.values()];__f.q.clear();for(const f of q){try{f(t);}catch(e){console.error(e);}}document.body&&document.body.offsetHeight;};
Object.defineProperty(window,'devicePixelRatio',{get:()=>+(new URLSearchParams(location.search).get('dpr')||3)});
(()=>{const q=new URLSearchParams(location.search),N=+(q.get('cpu')||1),z=window.__m={prace:0,n:0,max:0,cpu:N,dlouhe:[],hotovo:null,brzda:true};
const ready=()=>{if(window.mirasky)return mirasky.faze==='tah';const b=document.querySelector('#m-akce .hlavni');return !!b&&!!b.offsetWidth;};
const ch=new MessageChannel();let last=performance.now(),k=0;
ch.port1.onmessage=()=>{const t=performance.now(),g=t-last;if(g>1){z.prace+=g;z.n++;if(g*N>200)z.dlouhe.push([Math.round(last),Math.round(g*N)]);if(g>z.max)z.max=g;if(N>1&&z.brzda){const e=t+g*(N-1);while(performance.now()<e);}
if(z.hotovo===null&&ready())z.hotovo={t:Math.round(performance.now()),prace:Math.round(z.prace*N),max:Math.round(z.max*N),bajty:performance.getEntriesByType('resource').reduce((s,x)=>s+x.encodedBodySize,0),souboru:performance.getEntriesByType('resource').length};}
last=performance.now();__snimek(last);ch.port2.postMessage(0)};ch.port2.postMessage(0);
const beh=q.get('beh');if(beh!==null){const posli=async()=>{const i=+beh;for(let j=0;j<300&&!z.hotovo;j++)await new Promise(r=>setTimeout(r,100));await new Promise(r=>setTimeout(r,2500));
const m=performance.memory;z.brzda=false;const u=await (await fetch('/__v?d='+encodeURIComponent(JSON.stringify({i,h:z.hotovo,dl:z.dlouhe,heap:m&&m.usedJSHeapSize,u:location.host})))).text();if(u)location.href=u;};setTimeout(posli,0);}
})();
window.__tah=async(el,body,id=7)=>{const c=(t,p)=>el.dispatchEvent(new PointerEvent(t,{pointerId:id,isPrimary:true,pointerType:'touch',bubbles:true,cancelable:true,clientX:p[0],clientY:p[1],width:12,height:12,pressure:.5,buttons:t==='pointerup'?0:1}));
const raf=()=>new Promise(r=>requestAnimationFrame(r)),I=[],P0=__m.prace,N0=performance.now();c('pointerdown',body[0]);let l=await raf();for(const p of body.slice(1)){c('pointermove',p);const t=await raf();I.push(t-l);l=t;}c('pointerup',body.at(-1));
const s=[...I].sort((a,b)=>a-b),q=x=>Math.round(s[Math.floor(x*(s.length-1))]);return{snimku:I.length,median:q(.5),p95:q(.95),max:q(1),pod30fps:Math.round(100*I.filter(x=>x>34).length/I.length)+' %',praceNaSnimek:+((__m.prace-P0)*__m.cpu/I.length).toFixed(1)};};
window.__klid=async(n=90)=>{const raf=()=>new Promise(r=>requestAnimationFrame(r));let l=await raf();const I=[];for(let i=0;i<n;i++){const t=await raf();I.push(t-l);l=t;}I.sort((a,b)=>a-b);return{median:Math.round(I[n>>1]),p95:Math.round(I[Math.floor(n*.95)])};};
window.__cara=(b,n)=>{const o=[];for(let i=1;i<b.length;i++){const k=Math.max(1,Math.round(n/(b.length-1)));for(let j=0;j<k;j++)o.push([b[i-1][0]+(b[i][0]-b[i-1][0])*j/k,b[i-1][1]+(b[i][1]-b[i-1][1])*j/k]);}o.push(b.at(-1));return o;};
window.__pamet=()=>({heapMB:+((performance.memory?.usedJSHeapSize||0)/1e6).toFixed(1),platnaMB:+([...document.querySelectorAll('canvas')].reduce((s,c)=>s+c.width*c.height*4,0)/1e6).toFixed(1),obrazkyMB:+([...document.images].reduce((s,i)=>s+i.naturalWidth*i.naturalHeight*4,0)/1e6).toFixed(1),platen:document.querySelectorAll('canvas').length,prvku:document.querySelectorAll('*').length,dpr:devicePixelRatio});
window.__klik=(t)=>{const b=[...document.querySelectorAll('button,a')].filter(x=>x.checkVisibility()&&x.textContent.trim().startsWith(t)).pop();b?.click();return !!b;};
window.__scen=async(delsi)=>{const c=n=>new Promise(r=>setTimeout(r,n)),R={},cpu=__m.cpu;
const mer=async(k,f,ms=2500)=>{const p=__m.prace;__m.max=0;await f();await c(ms);R[k]={prace:Math.round((__m.prace-p)*cpu),nejdelsi:Math.round(__m.max*cpu)};};
if(window.mapemo){const m=mapemo;
[...document.querySelectorAll('#m-akce .hlavni')].filter(x=>x.checkVisibility()).pop()?.click();await c(2000);
const e=document.elementFromPoint(68,208);R.tah=await __tah(e,__cara([[68,208],[120,226],[238,232],[300,260],[340,225],[340,265],[300,350],[262,370],[190,385],[130,358]],120));R.p1=__pamet();
m.stav.prvni.hotovo=true;m.stav.odemceno=true;await m.A.odemkni();
await mer('atlas',()=>m.jdi('atlas'),3000);R.posun=await __tah(document.elementFromPoint(190,250),__cara([[300,250],[80,250],[300,300],[90,200]],120));R.p2=__pamet();
await mer('karty',()=>m.jdi('karty'));await mer('zeme',()=>m.jdi('tvar',{id:'polsko'}));R.p3=__pamet();
await mer('kresba',async()=>{m.kresli({id:'polsko',st:2,rezim:'novy'});await c(1200);m.nakresli();m.hotovo();},3000);
if(delsi){for(const id of ['nemecko','cesko','italie','spanelsko','francie','japonsko','indie','brazilie','kena','egypt','norsko','turecko']){m.jdi('tvar',{id});await c(700);m.kresli({id,st:1,rezim:'novy'});await c(700);m.nakresli();m.hotovo();await c(900);m.jdi('atlas');await c(700);}R.p4=__pamet();}
}else{const m=mirasky;for(let i=0;i<50&&m.faze!=='tah';i++)await c(100);const b=m.cile();R.cile=b.length;const e=document.elementFromPoint(...b[0]);
R.tah=await __tah(e,__cara(b,120));await c(4000);R.p1=__pamet();R.faze=m.faze;for(let i=0;i<60&&m.faze!=='vysledek';i++){if(m.faze==='tah'&&i%10===9)m.dohraj();await c(300);}
await mer('mapa',()=>m.nova(),3000);R.faze2=m.faze;R.posun=await __tah(document.elementFromPoint(190,240),__cara([[280,240],[90,240],[280,280],[100,180]],120));R.p2=__pamet();
await mer('seznam',()=>document.getElementById('m-atlas')?.click());{const k=[...document.querySelectorAll('#a-skupiny canvas')];R.nahledu=[k.filter(x=>x.width!==300).length,k.length];R.viditelnost=document.visibilityState;}await mer('karta',()=>m.karta('Cas'));R.p3=__pamet();
if(delsi){for(const id of ['Ori','Tau','Leo','UMa','Cyg','Lyr','Per','And','Gem','Vir','Sco','Sgr']){m.karta(id);await c(700);}m.nova();await c(1500);R.p4=__pamet();}}
R.klid=await __klid(60);return R;};
window.__pust=(i,plan)=>{(async()=>{await new Promise(r=>setTimeout(r,3500));let d;try{d=await __scen(false);}catch(e){d={chyba:String(e)};}
__m.brzda=false;const u=await(await fetch('/__s?d='+encodeURIComponent(JSON.stringify({i,u:location.host,l:new URLSearchParams(location.search).get('lang'),d})))).text();if(u)location.href=u;})();};
{const i=new URLSearchParams(location.search).get('scen');if(i!==null)__pust(+i);}
;(()=>{const s=window.__snimek;window.__js={t:0,n:0};window.__snimek=(t)=>{const a=performance.now();s(t);const d=performance.now()-a;if(d>.05){__js.t+=d;__js.n++;}};
window.__c=n=>new Promise(r=>setTimeout(r,n));
window.__priprav=async()=>{const m=mirasky,b=m.cile();await __tah(document.elementFromPoint(...b[0]),__cara(b,60));for(let i=0;i<80&&m.faze!=='vysledek';i++){if(m.faze==='tah'&&i%10===9)m.dohraj();await __c(200);}m.nova();await __c(2500);return m.faze;};
window.__posun=async()=>{const p=__m.prace,j=__js.t,v=document.visibilityState,t=performance.now();const r=await __tah(document.elementFromPoint(190,240),__cara([[280,240],[90,240],[280,280],[100,180]],120));return{vid:v+'/'+document.visibilityState,pod30:r.pod30fps,med:r.median,celkem:+((__m.prace-p)/120).toFixed(2),hra:+((__js.t-j)/120).toFixed(2)};};})();
;window.__F=(n=3e6)=>{const t=performance.now();let x=0;for(let i=0;i<n;i++)x+=Math.sin(i)*Math.sqrt(i);return +(performance.now()-t).toFixed(1);};
window.__seznam=async()=>{const p=await __priprav();__F();const f0=__F(),R=[];for(let i=0;i<3;i++){const u=[];let bezi=true;const m=new MessageChannel();let l=performance.now();const t0=l;m.port1.onmessage=()=>{const t=performance.now();if(t-l>2)u.push([Math.round(l-t0),+(t-l).toFixed(1)]);l=performance.now();bezi&&m.port2.postMessage(0);};m.port2.postMessage(0);
document.getElementById('m-atlas').click();const k=performance.now()-t0;await __c(1200);bezi=false;const pl=[...document.querySelectorAll('#a-skupiny canvas')];R.push({klik:+k.toFixed(1),nejdelsi:Math.max(...u.map(x=>x[1])),soucet:+u.filter(x=>x[0]<300).reduce((s,x)=>s+x[1],0).toFixed(1),nahledu:pl.filter(x=>x.width!==300).length});if(i<2){document.getElementById('a-zpet').click();await __c(700);}}
return JSON.stringify({p,vid:document.visibilityState,rychlost:[f0,__F()],R});};
