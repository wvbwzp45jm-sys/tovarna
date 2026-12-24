// Maketa Design systému (orientace a Kukátko). Jen kreslí přes běžící hru, nic v ní nemění.
const K=await import('/projekty/tovarna/mirasky-hra/kresleni.js'), D=await import('/projekty/tovarna/mirasky-hra/data.js');
const u=new URL('/projekty/tovarna/mirasky-hra/data.json',location.href), d0=await (await fetch(u)).json(), data=D.rozbal(d0,await D.nactiBinarni(d0,u)), H=data.hvezdy, R=Math.PI/180;
const S=(id)=>data.souhvezdi.find(s=>s.id===id), $=(i)=>document.getElementById(i);
window.OK_data=data;
const nej=(ra,dec)=>{let b=0,m=9;for(let i=0;i<H.ra.length;i++){if((H.mag[i]??9)>4)continue;const q=Math.hypot((H.ra[i]-ra)*15*Math.cos(dec*R),H.dec[i]-dec);if(q<m){m=q;b=i}}return b};
const T={cs:{sever:'Sever',jih:'Jih',polarka:'Polárka',jpol:'Jižní pól',vuz:'Velký vůz',kriz:'Jižní kříž',nS:'Najdi sever',nJ:'Najdi jih',
 u:{praha:'Prodluž čáru od Velkého vozu až k Polárce.',sydney:'Veď čáru od Canopu do třetího rohu trojúhelníku.',ushuaia:'Prodluž delší osu Jižního kříže.'},
 h:{praha:'Pod tímhle místem je sever. Najdeš ho i bez kompasu.',sydney:'Pod tímhle místem je přibližně jih. Najdeš ho i bez kompasu.',ushuaia:'Pod tímhle místem je přibližně jih. Najdeš ho i bez kompasu.'},
 pokr:'Pokračovat',ukaz:'Ukaž mi',sous:(n,z)=>`Sousedé: ${n} z ${z}`,okoli:'Posouvej nebe pod kroužkem.',staci:'Hotovo',b:{oranzova:'oranžová hvězda',modra:'modrá hvězda'},co:'Co je vedle?',zZ:(n,z)=>n?`${n} z ${z}`:`${z} sousedů`},
 de:{sever:'Norden',jih:'Süden',polarka:'Polarstern',jpol:'Himmelssüdpol',vuz:'Großer Wagen',kriz:'Kreuz des Südens',nS:'Finde Norden',nJ:'Finde Süden',
 u:{praha:'Verlängere die Linie vom Großen Wagen bis zum Polarstern.',sydney:'Zieh die Linie von Canopus zur dritten Ecke des Dreiecks.',ushuaia:'Verlängere die lange Achse des Kreuzes.'},
 h:{praha:'Unter dieser Stelle ist Norden. Du findest ihn auch ohne Kompass.',sydney:'Unter dieser Stelle ist ungefähr Süden. Du findest ihn auch ohne Kompass.',ushuaia:'Unter dieser Stelle ist ungefähr Süden. Du findest ihn auch ohne Kompass.'},
 pokr:'Weiter',ukaz:'Zeig es mir',sous:(n,z)=>`Nachbarn: ${n} von ${z}`,okoli:'Verschiebe den Himmel unter dem Kreis.',staci:'Fertig',b:{oranzova:'orangefarbener Stern',modra:'blauer Stern'},co:'Was ist daneben?',zZ:(n,z)=>n?`${n} von ${z}`:`${z} Nachbarn`}};
$('ok-css')?.remove();document.head.insertAdjacentHTML('beforeend',`<style id="ok-css">
#ok-cv{position:absolute;inset:0;width:100%;height:100%;z-index:1}
#ok-dole{position:absolute;z-index:2;inset-inline:0;bottom:0;display:flex;flex-direction:column;align-items:center;gap:var(--m-3);padding:var(--m-3) var(--okraj) calc(env(safe-area-inset-bottom) + var(--m-4));text-align:center}
#ok-dole p{margin:0;text-wrap:balance;color:var(--text);font-size:var(--vel-m)}
#ok-dole h2{margin:0;font-size:var(--vel-l)}
#ok-dole .slabe{color:var(--slabe);font-size:var(--vel-ms)}
#ok-dole .tlacitko{min-height:64px;min-width:64px}
#ok-dole .tlacitko.hlavni{width:100%;max-width:420px;min-height:44px}
.velke-pismo .scena.ok #hud-text{display:none}
#ok-dole .tlacitko:not(.hlavni){background:var(--sklo-huste);backdrop-filter:var(--sklo-filtr);border-radius:var(--zaobleni-plne);padding-inline:var(--m-5)}
.scena.ok :is(.napoveda,.pas,.minimapa,.vrstva,.sipka-mimo,.pohled){display:none!important}
</style>`);
function zaklad(nazev,radek,html,mista=[html]){const s=$('scena');s.classList.add('ok');$('ok-cv')?.remove();$('ok-dole')?.remove();
 $('nazev').textContent=nazev;$('radek').textContent=radek;$('radek').hidden=!radek;
 s.insertAdjacentHTML('beforeend','<canvas id="ok-cv"></canvas><div id="ok-dole" role="status">'+html+'</div>');
 const cv=$('ok-cv'),q=devicePixelRatio||1,W=cv.clientWidth,V=cv.clientHeight;cv.width=W*q;cv.height=V*q;const c=cv.getContext('2d');c.scale(q,q);const B=K.barvy(s);
 const o=s.getBoundingClientRect(),dv=$('ok-dole');let dole=1e9;for(const m of mista){dv.innerHTML=m;dole=Math.min(dole,dv.getBoundingClientRect().top-o.top)}dv.innerHTML=html;const nah=Math.max(...[...s.querySelectorAll('.hud .kapsle')].map(e=>e.getBoundingClientRect().bottom))-o.top;
 c.fillStyle=B.nebe;c.fillRect(0,0,W,V);return{c,B,W,V,dole,nah}}
const mlecna=(c,W,V,inv)=>{for(let y=0;y<V;y+=6)for(let x=0;x<W;x+=6){const p=inv(x+3,y+3);if(!p)continue;c.fillStyle=`rgba(200,210,235,${.22*K.jasMlecne(data,((p[0]%360)+360)%360,p[1])})`;c.fillRect(x,y,6,6)}};
const popis=(c,B,t,x,y,W,{b=0,a=1,al='center',v=14}={})=>{const px=K.pismo(v);c.font=`${b?600:400} ${px}px ${B.pismo}`;c.textAlign=al;const w=c.measureText(t).width;if(al==='center')x=Math.max(w/2+12,Math.min(W-w/2-12,x));c.lineJoin='round';c.lineWidth=4;c.strokeStyle=K.rgba(B.nebe,.85);c.strokeText(t,x,y);c.fillStyle=K.rgba(B.text,a);c.fillText(t,x,y);return w};

const MISTA={praha:{lat:50.1,lst:3.12,az:0},sydney:{lat:-33.9,lst:3.2,az:180},ushuaia:{lat:-54.8,lst:5.63,az:180}};
window.orientace=(kde,L='cs',hot=0)=>{const M=MISTA[kde],t=T[L],sev=kde==='praha';
 const {c,B,W,V,dole,nah}=zaklad(sev?t.nS:t.nJ,'',hot?`<p>${t.h[kde]}</p><button class="tlacitko hlavni">${t.pokr}</button>`:`<p>${t.u[kde]}</p>`,[`<p>${t.h[kde]}</p><button class="tlacitko hlavni">${t.pokr}</button>`,`<p>${t.u[kde]}</p>`]);
 const altaz=(ra,dec)=>{const h=(M.lst-ra)*15*R,d=dec*R,f=M.lat*R;return[Math.asin(Math.sin(d)*Math.sin(f)+Math.cos(d)*Math.cos(f)*Math.cos(h)),Math.atan2(-Math.sin(h)*Math.cos(d),Math.sin(d)*Math.cos(f)-Math.cos(d)*Math.sin(f)*Math.cos(h))]};
 const a0=20*R,pr=(al,az)=>{const z=az-M.az*R,k=2/(1+Math.sin(a0)*Math.sin(al)+Math.cos(a0)*Math.cos(al)*Math.cos(z));return[k*Math.cos(al)*Math.sin(z),k*(Math.cos(a0)*Math.sin(al)-Math.sin(a0)*Math.cos(al)*Math.cos(z)),k]};
 const uma=[[11.062,61.75],[11.031,56.38],[11.897,53.69],[12.257,57.03],[12.9,55.96],[13.399,54.93],[13.792,49.31]].map(([a,b])=>nej(a,b));
 const kriz=[[12.519,-57.11],[12.443,-63.1],[12.795,-59.69],[12.252,-58.75]].map(([a,b])=>nej(a,b));
 const can=nej(6.399,-52.7),ach=nej(1.629,-57.24),pol=sev?[H.ra[nej(2.53,89.26)],H.dec[nej(2.53,89.26)]]:[0,-90];
 const vod=sev?[uma[1],uma[0]]:kde==='sydney'?[can]:[kriz[0],kriz[1]], obr=sev?uma:kde==='sydney'?[can,ach]:kriz;
 const surf=i=>pr(...altaz(H.ra[i],H.dec[i])),P0=pr(...altaz(...pol));
 const body=[...obr.map(surf),P0],xs=body.map(p=>p[0]),yh=pr(0,M.az*R)[1];
 const vp=document.documentElement.classList.contains('velke-pismo');let zem=vp?dole-8:Math.max(dole-K.pismo(18)-34,V*.55);const okr=vp?44:34,mx=Math.max(...xs),mn=Math.min(...xs);
 const hor=nah+K.pismo(14)+40;let s=Math.min((W-2*okr)/(mx-mn),(zem-hor)/(Math.max(...body.map(p=>p[1]))-yh));
 let y0=yh;const a1=vod.map(surf),kr1=a1[1]?Math.hypot(a1[0][0]-a1[1][0],a1[0][1]-a1[1][1]):9;
 if(!hot&&kr1*s<44){const ys=body.map(p=>p[1]);y0=Math.min(...ys);const d2=$('ok-dole').getBoundingClientRect().top-$('scena').getBoundingClientRect().top;zem=d2-K.pismo(14)-50;s=Math.min((W-2*okr)/(mx-mn),(zem-hor)/(Math.max(...ys)-y0));zem=hor+(zem-hor+(Math.max(...ys)-y0)*s)/2}
 const cx=W/2-(mx+mn)/2*s, Q=p=>[cx+p[0]*s,zem-(p[1]-y0)*s];
 for(let i=0;i<H.ra.length;i++){if((H.mag[i]??9)>5)continue;const [al,az]=altaz(H.ra[i],H.dec[i]);if(al<0)continue;const p=pr(al,az);if(p[2]>6)continue;const[x,y]=Q(p);if(x<-9||x>W+9||y<-9)continue;K.hvezda(c,x,y,H.mag[i],H.bv[i])}
 // země: rovná silueta, stejná barva v celé hře
 c.beginPath();for(let a=-90;a<=90;a+=3){const[x,y]=Q(pr(0,(M.az+a)*R));a===-90?c.moveTo(x,y):c.lineTo(x,y)}c.lineTo(W+900,V+900);c.lineTo(-900,V+900);c.closePath();c.fillStyle=getComputedStyle($('scena')).getPropertyValue('--plocha')||'#141B2A';c.fill();
 c.beginPath();for(let a=-90;a<=90;a+=3){const[x,y]=Q(pr(0,(M.az+a)*R));a===-90?c.moveTo(x,y):c.lineTo(x,y)}c.strokeStyle=K.rgba(B.text,.3);c.lineWidth=1;c.stroke();
 const O=obr.map(i=>Q(surf(i))),p=Q(P0),G=vod.map(i=>Q(surf(i))),tk=()=>{c.setLineDash([2,7]);c.lineCap='round'},kon=()=>{c.setLineDash([]);c.lineCap='butt'};
 const se=K.rgba(B.text,.45);
 if(sev){K.cara(c,[O[0],O[1],O[2],O[3],O[0]],se,1.3);K.cara(c,[O[3],O[4],O[5],O[6]],se,1.3)}else if(kde==='ushuaia'){K.cara(c,[O[0],O[1]],se,1.3);K.cara(c,[O[2],O[3]],se,1.3)}else K.cara(c,[O[0],O[1]],se,1.3);
 const od=G[G.length-1],ang=Math.atan2(p[1]-od[1],p[0]-od[0]),r=22,kr=[p[0]-Math.cos(ang)*r,p[1]-Math.sin(ang)*r];
 if(!hot){tk();K.cara(c,[od,kr],K.rgba(B.text,.7),2);if(G[1])K.cara(c,G,K.rgba(B.text,.7),2);if(kde==='sydney'){const e=O[1],a2=Math.atan2(p[1]-e[1],p[0]-e[0]);K.cara(c,[e,[p[0]-Math.cos(a2)*r,p[1]-Math.sin(a2)*r]],K.rgba(B.text,.35),2)}kon();
  c.strokeStyle=B.text;c.lineWidth=2;c.beginPath();c.arc(...p,r,0,7);c.stroke();c.strokeStyle=B.limetka;c.lineWidth=2.5;c.beginPath();c.arc(...G[0],26,0,7);c.stroke()}
 else{K.cara(c,[...G,kr],B.limetka,3,true);if(kde==='sydney'){const e=O[1],a2=Math.atan2(p[1]-e[1],p[0]-e[0]);K.cara(c,[e,[p[0]-Math.cos(a2)*r,p[1]-Math.sin(a2)*r]],B.limetka,3,true)}
  c.strokeStyle=B.limetka;c.lineWidth=2.5;c.beginPath();c.arc(...p,r,0,7);c.stroke();
  const h=Q(pr(0,M.az*R));tk();K.cara(c,[[p[0],p[1]+r],h],K.rgba(B.text,.7),2);kon();
  c.fillStyle=B.text;c.beginPath();c.moveTo(h[0]-7,h[1]-9);c.lineTo(h[0]+7,h[1]-9);c.lineTo(h[0],h[1]);c.fill();if(!vp)popis(c,B,sev?t.sever:t.jih,h[0],h[1]+K.pismo(18)+6,W,{b:1,v:18})}
 obr.forEach((i,k)=>K.hvezda(c,...O[k],H.mag[i],H.bv[i]));if(sev)K.hvezda(c,...p,2,.6);
 popis(c,B,sev?t.polarka:t.jpol,p[0],p[1]-r-10,W,{b:1});
 const pod=(a,b)=>{const x=(Math.min(...a.map(q=>q[0]))+Math.max(...a.map(q=>q[0])))/2,y=Math.max(...a.map(q=>q[1]));popis(c,B,b,x,y0===yh?Math.min(zem-8,y+K.pismo(14)+14):y+K.pismo(14)+22,W,{a:.75})};
 if(kde==='sydney'){popis(c,B,data.jmenaHvezd[can],O[0][0],O[0][1]-34,W,{a:.75});popis(c,B,data.jmenaHvezd[ach],O[1][0],O[1][1]-14,W,{a:.75})}else pod(O,sev?t.vuz:t.kriz);
 return JSON.stringify({s:Math.round(s),pol:p.map(Math.round),cil:G.map(g=>g.map(Math.round)),zem:Math.round(zem),dole:Math.round(dole)})};

const jm=(id,L)=>{const j=S(id).jm[L];return typeof j==='string'?j:j.stitek};
// stred: kam je natočené kukátko; nalez: souhvězdí v kroužku; mam: dřív nalezená
window.kukatko=(L='cs',stred=[5.55,2],nalez=null,mam=[])=>{const t=T[L],sous=['Gem','Eri','Tau','Lep','Mon'],n=mam.length+(nalez?1:0);
 let h='';if(nalez){const i=S(nalez).hv.reduce((a,b)=>(H.mag[b]??9)<(H.mag[a]??9)?b:a);h=`<div><h2>${jm(nalez,L)}</h2><p class="slabe">${data.jmenaHvezd[i]}, ${t.b[data.barvyHvezd[i]]||''}</p></div>`}else h=`<p>${t.okoli}</p>`;
 const kn=`<button class="tlacitko">${t.staci}</button>`,{c,B,W,V,dole,nah}=zaklad(jm('Ori',L),t.sous(n,5),h+kn,[`<div><h2>X</h2><p class="slabe">X</p></div>`+kn,h+kn]);
 const vol=dole-nah-24,r=Math.min(W*.36,vol/2-4,150),X=W/2,Y=nah+12+vol/2,s=r/(Math.tan(13*R/2)*2);
 const [ra0,de0]=[stred[0]*15*R,stred[1]*R];
 const pr=(ra,dec)=>{const a=ra*15*R-ra0,d=dec*R,k=2/(1+Math.sin(de0)*Math.sin(d)+Math.cos(de0)*Math.cos(d)*Math.cos(a));return k>4||k<0?null:[X-s*k*Math.cos(d)*Math.sin(a),Y-s*k*(Math.cos(de0)*Math.sin(d)-Math.sin(de0)*Math.cos(d)*Math.cos(a))]};
 const inv=(x,y)=>{const a=-(x-X)/s,b=-(y-Y)/s,ro=Math.hypot(a,b)||1e-6,g=2*Math.atan(ro/2),d=Math.asin(Math.cos(g)*Math.sin(de0)+b*Math.sin(g)*Math.cos(de0)/ro);return[(ra0+Math.atan2(a*Math.sin(g),ro*Math.cos(de0)*Math.cos(g)-b*Math.sin(de0)*Math.sin(g)))/R,d/R]};
 mlecna(c,W,V,inv);
 for(let i=0;i<H.ra.length;i++){if((H.mag[i]??9)>5.5)continue;const p=pr(H.ra[i],H.dec[i]);if(p&&p[0]>-9&&p[0]<W+9&&p[1]>-9&&p[1]<V+9)K.hvezda(c,...p,H.mag[i],H.bv[i])}
 const tvar=(id,b,w,z)=>{const q=S(id),P=k=>pr(H.ra[q.hv[k]],H.dec[q.hv[k]]);for(const l of q.cary)for(let i=1;i<l.length;i++){const a=P(l[i-1]),e=P(l[i]);if(a&&e)K.cara(c,[a,e],b,w,z)}};
 ['Ori',...mam].forEach(id=>tvar(id,K.rgba(B.text,.6),1.5));
 c.fillStyle=K.rgba(B.nebe,.62);c.beginPath();c.rect(0,0,W,V);c.arc(X,Y,r,0,7,true);c.fill('evenodd');
 if(nalez){tvar(nalez,B.limetka,2.5,true);S(nalez).hv.forEach(i=>{const p=pr(H.ra[i],H.dec[i]);if(p)K.hvezda(c,...p,H.mag[i],H.bv[i])});
  const i=S(nalez).hv.reduce((a,b)=>(H.mag[b]??9)<(H.mag[a]??9)?b:a),p=pr(H.ra[i],H.dec[i]);c.strokeStyle=B.text;c.lineWidth=2;c.beginPath();c.arc(...p,12,0,7);c.stroke()}
 c.strokeStyle=nalez?B.limetka:B.text;c.lineWidth=2.5;c.beginPath();c.arc(X,Y,r,0,7);c.stroke();
 return JSON.stringify({r:Math.round(r),Y:Math.round(Y),nah:Math.round(nah),dole:Math.round(dole)})};
window.velkeP=()=>{document.body.insertAdjacentHTML('beforeend','<style>html{font-size:200%!important}</style>');document.documentElement.classList.add('velke-pismo','pismo-velke');dispatchEvent(new Event('resize'));mirasky.krok(300)};

window.vysledekOkoli=async(L,n)=>{mirasky.meta.souhlas='ano';mirasky.krok(3000);if(mirasky.faze==='tah')mirasky.dohraj();await new Promise(r=>setTimeout(r,500));mirasky.krok(9000);await new Promise(r=>setTimeout(r,700));mirasky.krok(4000);radekOkoli(L,n);return mirasky.faze+mirasky.vysl?.cele};
window.radekOkoli=(L,n)=>{$('ok-radek')?.remove();$('v-setris').insertAdjacentHTML('afterend',`<a class="radek x-v" id="ok-radek" href="#"><span>${T[L].co}</span><span class="vpravo">${T[L].zZ(n,4)}</span><svg class="ikona" aria-hidden="true"><use href="/design-system/ikony.svg#dal"/></svg></a>`)};
