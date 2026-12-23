window.T={cs:{hv:n=>`${n} hvězd`,do:'Dnes vidět do 3:00',chybi:n=>`Chybí ${n}`,setri:'Šetříš',zmap:'Zmapovat',cas:'Je čas zopakovat',casv:'Tolik obvykle dostaneš.',znovu:'Zopakovat',sv:'světla',do3:'Do 3. hvězdičky chybělo 12 %.',staci:'Teď máš na',cil:'Šetříš na',kam:'Vybrat další',vic:'Podrobnosti',N:{Ari:'Beran',Per:'Perseus',And:'Andromeda',Cep:'Cefeus',Cas:'Kasiopeja',Aur:'Vozka'}},
de:{do:'Heute sichtbar bis 3:00',chybi:n=>`Es fehlen noch ${n}`,setri:'Sparziel',zmap:'Einzeichnen',cas:'Zeit zum Wiederholen',casv:'So viel bekommst du normalerweise.',znovu:'Wiederholen',sv:'Licht',do3:'Zum 3. Stern fehlten 12 %.',staci:'Das reicht für',cil:'Du sparst auf',kam:'Nächstes wählen',N:{Ari:'Widder',Per:'Perseus',And:'Andromeda',Cep:'Kepheus',Cas:'Kassiopeia',Aur:'Fuhrmann'}}};
window.cenyCss=()=>{document.getElementById('c-css')?.remove();document.body.insertAdjacentHTML('beforeend',`<style id="c-css">
.cena{display:inline-flex;align-items:center;gap:4px;font-weight:600;font-variant-numeric:tabular-nums;white-space:nowrap;color:var(--text)}
.cena svg{width:1.05em;height:1.05em;fill:var(--sodik);flex:none}
.hlavni .cena{color:inherit;margin-inline-start:var(--m-2)}.hlavni .cena svg{fill:currentColor}
.volba{flex-wrap:nowrap}
.volba-hlava{display:flex;flex-wrap:wrap;align-items:baseline;justify-content:space-between;gap:0 var(--m-2)}
.volba-pata{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:2px var(--m-2)}
.volba .stopa{height:8px;border-radius:4px;background:var(--linka);overflow:hidden;margin-top:6px}.volba .stopa>div{height:100%;background:var(--hlavni);border-radius:4px}
.volba.chybi .cena{color:var(--slabe)}.volba.chybi .cena svg{opacity:.65}
.cas-hlava{margin:var(--m-4) 0 0;font-size:var(--vel-m)}.cas-hlava+.slabe{margin:0}
#v-souhrn .hvezdicky{font-size:1.35em;vertical-align:-.2em}
#vysledek .list.zkraceny > a.x-v{display:flex!important}#vysledek .list.zkraceny > .pruh.x-v{display:grid!important}
.tlacitko:has(.cena){flex-wrap:wrap;gap:0 var(--m-2);min-width:0}.hlavni .cena{margin-inline-start:0}
.radek>.dvojice{flex:1;min-width:0;display:flex;flex-wrap:wrap;justify-content:space-between;align-items:baseline;gap:0 var(--m-2)}
.radek:has(>.dvojice){flex-wrap:nowrap}.radek>.ikona{flex:none}
.velke-pismo .volba canvas{display:none}
.velky-zisk{font-weight:600}
</style>`)};
window.cenaEl=(n,p='')=>`<span class="cena"><svg viewBox="0 0 24 24"><use href="#hvezda"/></svg>${p}${n}</span>`;
window.mapaCeny=(L,ma,vyb)=>{const t=T[L];const ceny=[['Ari',80],['Per',100],['And',160]];
 const v=[...document.querySelectorAll('#m-volby .volba')]; document.getElementById('m-kousky').hidden=true;document.getElementById('m-veta').hidden=true;
 v.forEach((b,i)=>{const [id,c]=ceny[i],x=c-ma,cil=id=='And';b.classList.toggle('chybi',x>0);b.setAttribute('aria-checked',String(id==vyb));
  b.querySelector('.stitek')?.remove();
  b.querySelector('.volba-text').innerHTML=`<span class="volba-hlava"><span class="volba-jmeno">${t.N[id]}</span>${cenaEl(c)}</span><span class="volba-pata"><span class="slabe">${x>0?t.chybi(x):t.do}</span>${cil?`<span class="stitek aktivni"><span class="tecka"></span>${t.setri}</span>`:''}</span>${cil&&x>0?`<span class="stopa"><div style="width:${ma/c*100}%"></div></span>`:''}`});
 document.querySelectorAll('.x-cas').forEach(e=>e.remove());
 const rad=[['Cep',35],['Cas',28],['Aur',25]].map(([i,n])=>`<a class="radek x-cas" href="#"><span class="dvojice"><span>${t.N[i]}</span>${cenaEl(n,'+')}</span><svg class="ikona"><use href="/design-system/ikony.svg#dal"/></svg></a>`).join('');
 document.getElementById('m-volby').insertAdjacentHTML('afterend',`<h3 class="cas-hlava x-cas">${t.cas}</h3><p class="slabe x-cas">${t.casv}</p>${rad}`);
 document.getElementById('m-denni').hidden=true;document.getElementById('m-atlas').after(document.getElementById('m-noc'),document.getElementById('m-obloha'));
 const s=document.getElementById('m-spojit'),c=ceny.find(q=>q[0]==vyb)[1];
 s.innerHTML=c<=ma?`<span>${t.zmap}: ${t.N[vyb]}</span>${cenaEl(c)}`:`<span>${t.znovu}: ${t.N.Cep}</span>${cenaEl(35,'+')}`;
 document.getElementById('svetlo-n').textContent=ma};
window.hv=(n)=>`<span class="hvezdicky">${[0,1,2].map(i=>`<svg viewBox="0 0 24 24" class="${i<n?'':'prazdna'}"><use href="#hvezda"/></svg>`).join('')}</span>`;
window.vysCeny=(L,ma,zbyde)=>{const t=T[L];document.getElementById('v-nazev').textContent=t.N.Per;
 document.getElementById('v-souhrn').innerHTML=`<span class="celek">${hv(2)} 78 %</span><span class="tecka-mezi"> · </span><span class="celek velky-zisk">+75 ${t.sv}</span><br><span class="slabe">${t.do3}</span>`;
 document.querySelectorAll('.x-v').forEach(e=>e.remove());
 const st=ma>=80?`<a class="radek x-v" href="#"><span class="dvojice"><span>${t.staci}: ${t.N.Ari}</span>${cenaEl(80)}</span><svg class="ikona"><use href="/design-system/ikony.svg#dal"/></svg></a>`:'';
 document.querySelector('#vysledek .akce-dole').insertAdjacentHTML('beforebegin',st+`<div class="pruh x-v" style="margin-bottom:var(--m-3)"><span>${t.cil}: ${t.N.And}</span><span class="vpravo">${ma} / 160</span><div class="stopa"><div style="width:${ma/160*100}%"></div></div></div>`);
 const b=[...document.querySelectorAll('#vysledek .akce-dole .hlavni')].find(q=>q.offsetWidth)||document.getElementById('tl-noc'); b.textContent=t.kam;
 document.getElementById('svetlo-n').textContent=ma};
window.doMapy=()=>{const s=mirasky.stav;s.svetlo=118;for(const i of ['Cas','Cep','Aur','Tau'])s.postup[i]=99;s.n=12;s.vybrane=null;s.posledni=s.start-1;mirasky.nova();if(mirasky.faze==='kviz')[...document.querySelectorAll('button')].find(b=>/Rovnou hrát|Direkt spielen|Gleich spielen/.test(b.textContent)&&b.offsetWidth)?.click();mirasky.krok(1500);cenyCss();return mirasky.faze};
window.velke=()=>{document.body.insertAdjacentHTML('beforeend','<style>html{font-size:200%!important}</style>');document.documentElement.classList.add('velke-pismo','pismo-velke');dispatchEvent(new Event('resize'));mirasky.krok(300)};
window.cekej=(ms)=>new Promise(r=>setTimeout(r,ms));
window.doVysledku=async()=>{mirasky.meta.souhlas='ano';doMapy();[...document.querySelectorAll('.volba')][1].click();document.getElementById('m-spojit').click();await cekej(800);for(let i=0;i<1;i++){mirasky.krok(3000);if(mirasky.faze==='tah')mirasky.dohraj();await cekej(500);mirasky.krok(8000);await cekej(500);mirasky.krok(4000);}return mirasky.faze+JSON.stringify([mirasky.vysl?.cele,mirasky.vysl?.celek])};0
