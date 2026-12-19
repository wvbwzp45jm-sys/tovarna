#!/usr/bin/env python3
"""Mirasky · náčrty navigace (Výzkum, 19. 12.). Vytvoří zdroj-v1..v3.html, složí je přes sestav.py
a pořídí snímky headless Chromem. Stav se volí v URL: ?s=domov|tah|menu &w=360 &p=200.
Bez argumentu zkusí snímky headless Chromem; v sandboxu Minie Chrome nejede, snímky 19. 12. jsou
z vestavěného prohlížeče (python3 -m http.server v navrhy/, převod JPG→PNG přes magick). Volba --bez-snimku jen sestaví HTML.
Jen tokeny a komponenty Smaragdu; scéna smí mít vlastní barvy (O-mirasky-1). Sloveso je zástupné ‹Akce›."""
import pathlib, random, subprocess, os, sys

TU = pathlib.Path(__file__).resolve().parent
DS = pathlib.Path.home() / "minie/projekty/design-system"

# ---------- scéna (obloha) ----------
random.seed(7)
HVEZDY = "".join(f'<circle cx="{random.uniform(0,390):.0f}" cy="{random.uniform(0,844):.0f}" r="{random.choice([.6,.8,1,1.3])}" opacity="{random.uniform(.35,.9):.2f}"/>' for _ in range(170))

def mapa(cy):
    """Glóbus oblohy se souhvězdími a popisky. cy = střed viditelné části."""
    return f'''<svg class="obloha" viewBox="0 0 390 844" preserveAspectRatio="xMidYMin slice" aria-hidden="true">
<g fill="var(--text)">{HVEZDY}</g>
<g transform="translate(195 {cy})">
 <circle r="250" fill="var(--mir-mapa)" stroke="var(--linka)"/>
 <g fill="none" stroke="var(--sodik)" stroke-width="1.3" opacity=".85">
  <path d="M-170 40 L-120 10 L-90 60 L-140 90 Z"/><path d="M-60 120 L-20 150 L30 130 L60 170"/>
  <path d="M90 -20 L130 10 L170 -10 L150 40 Z"/><path d="M-30 -60 L10 -40 L-10 0 L40 20"/>
  <path d="M-150 -150 L-110 -170 L-60 -150 L-40 -190"/><path d="M80 -150 L120 -180 L160 -160 L190 -200"/>
 </g>
 <g fill="none" stroke="var(--limetka)" stroke-width="3" stroke-linecap="round"><path d="M-40 -90 L-20 -70 L0 -85 L20 -65 L40 -88"/></g>
 <g fill="var(--slabe)" font-size="13" font-family="var(--pismo)">
  <text x="-175" y="20">Vozka</text><text x="-70" y="112">Velryba</text><text x="95" y="-30">Pegas</text>
  <text x="-28" y="-48">Beran</text><text x="-170" y="-180">Velká medvědice</text><text x="60" y="-195">Drak</text>
  <text x="-30" y="-100" fill="var(--text)" font-weight="700">Kasiopeja</text>
 </g>
</g></svg>'''

# Popisky mapy těsně pod HUD: ukazují, že sklo HUD je odstíní (dnes přes ně jde „218 světla“).
POD_HUD = '''<svg class="obloha" viewBox="0 0 390 844" preserveAspectRatio="xMidYMin slice" aria-hidden="true">
<g fill="var(--slabe)" font-size="13" font-family="var(--pismo)"><text x="210" y="74">Malá medvědice</text><text x="300" y="58">Drak</text><text x="18" y="70">Rys</text></g></svg>'''

TAH = '''<svg class="obloha" viewBox="0 0 390 844" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
<g fill="var(--text)">''' + HVEZDY + '''</g>
<g fill="none" stroke="var(--slabe)" stroke-width="1.5" stroke-dasharray="3 6"><path d="M48 470 L92 420 L108 300 L284 325 L330 357 L342 395"/></g>
<g fill="var(--text)"><circle cx="48" cy="470" r="4"/><circle cx="92" cy="420" r="3.5"/><circle cx="108" cy="300" r="4"/><circle cx="284" cy="325" r="4.5"/><circle cx="330" cy="357" r="3.5"/><circle cx="342" cy="395" r="3.5"/></g>
<circle cx="48" cy="470" r="9" fill="var(--limetka)" opacity=".85"/></svg>'''

GLYF_AVATAR = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9 L8 14 L12 10 L16 15 L20 9" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/><g fill="currentColor"><circle cx="4" cy="9" r="1.6"/><circle cx="8" cy="14" r="1.6"/><circle cx="12" cy="10" r="1.6"/><circle cx="16" cy="15" r="1.6"/><circle cx="20" cy="9" r="1.6"/></g></svg>'
HVEZDA = '<svg class="ik-svetlo" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 3.5l2.4 5.6 6.1.5-4.6 4 1.4 5.9L12 16.4l-5.3 3.1 1.4-5.9-4.6-4 6.1-.5z"/></svg>'
def ik(n): return f'<svg class="ikona" aria-hidden="true"><use href="/design-system/ikony.svg#{n}"/></svg>'
def portret(d): return f'<span class="portret"><svg viewBox="0 0 48 48" aria-hidden="true"><path d="{d}" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg></span>'

ZNACKA = '<div class="kapsle znacka"><img src="../ikona/final/ios-ikona.svg" alt=""><b>Mirasky</b></div>'
def svetlo(n=218): return f'<span class="svetlo-hud" aria-label="{n} světla">{HVEZDA}<b>{n}</b></span>'
AVATAR = f'<button class="avatar" type="button" aria-label="Profil: Hvězdář"><span>{GLYF_AVATAR}</span></button>'
MENU = f'<button class="tlacitko ikonove" type="button" aria-label="Menu">{ik("menu")}</button>'
KAPSLE_MAPY = f'<div class="kapsle mapa-ovl" role="group" aria-label="Pohled na oblohu"><button class="tlacitko ikonove" aria-label="Přiblížit">{ik("plus")}</button><button class="tlacitko ikonove" aria-label="Oddálit">{ik("minus")}</button></div>'

VYBER = f'''<div class="list-pozadi nad-scenou"><div class="list domov" role="region" aria-labelledby="vy-t">
 <div class="hlava"><h2 id="vy-t">Co ‹akce› teď?</h2><span class="stitek aktivni"><span class="tecka"></span>3 kousky</span></div>
 <p class="slabe veta">Vyber souhvězdí. Kousky na něj čekají.</p>
 <div class="volby" role="radiogroup">
  <button class="volba" role="radio" aria-checked="true">{portret("M8 30 L18 24 L30 26 L40 18")}<span><b>Beran</b><small>rozkreslené · zbývá 1 kousek</small></span></button>
  <button class="volba" role="radio" aria-checked="false">{portret("M8 14 L18 22 L24 34 L38 40")}<span><b>Býk</b><small>8 hvězd · nad jihem</small></span></button>
  <button class="volba" role="radio" aria-checked="false">{portret("M14 8 L20 22 L30 22 L36 8 M20 22 L18 40 M30 22 L34 40")}<span><b>Orion</b><small>21 hvězd · nad jihem</small></span></button>
 </div>
 <a class="radek" href="#">Všechna souhvězdí<span class="vpravo">2 z 88</span>{ik("dal")}</a>
 <div class="akce-dole"><button class="tlacitko hlavni plne">‹Akce›: Beran</button></div>
</div></div>'''

VYDAVATEL = '<p class="vydavatel"><img src="/design-system/znak/znak.svg" alt="">Mirasky · hra od Minie · verze 0.9</p>'

MENU_LIST = f'''<div class="list-pozadi modal"><div class="list" role="dialog" aria-labelledby="mn-t">
 <div class="hlava"><h2 id="mn-t">Kam dál?</h2><button class="tlacitko ikonove" aria-label="Zavřít">{ik("zavrit")}</button></div>
 <a class="radek" href="#">{ik("hledat")}<span class="roste">Souhvězdí</span><span class="vpravo">2 z 88</span>{ik("dal")}</a>
 <a class="radek" href="#">{HVEZDA}<span class="roste">Za světlo</span><span class="vpravo">218</span>{ik("dal")}</a>
 <a class="radek" href="#">{ik("info")}<span class="roste">Jak hrát</span>{ik("dal")}</a>
 <a class="radek" href="#">{ik("nastaveni")}<span class="roste">Nastavení</span>{ik("dal")}</a>
 {VYDAVATEL}
</div></div>'''

PROFIL_LIST = f'''<div class="list-pozadi modal"><div class="list" role="dialog" aria-labelledby="pr-t">
 <div class="hlava"><a class="radek profil-hlava roste" href="#" aria-label="Profil: Hvězdář, upravit a přenést"><span class="avatar velky"><span>{GLYF_AVATAR}</span></span><span class="roste"><b id="pr-t">Hvězdář</b><small>2 z 88 souhvězdí · 218 světla</small></span>{ik("dal")}</a><button class="tlacitko ikonove" aria-label="Zavřít">{ik("zavrit")}</button></div>
 <a class="radek" href="#">{ik("hledat")}<span class="roste">Souhvězdí</span><span class="vpravo">2 z 88</span>{ik("dal")}</a>
 <a class="radek" href="#">{HVEZDA}<span class="roste">Za světlo</span>{ik("dal")}</a>
 <a class="radek" href="#">{ik("info")}<span class="roste">Jak hrát</span>{ik("dal")}</a>
 <a class="radek" href="#">{ik("nastaveni")}<span class="roste">Nastavení</span>{ik("dal")}</a>
 {VYDAVATEL}
</div></div>'''

PROFIL_OBR = f'''<main class="obrazovka profil-obr">
 <header class="hlavicka"><h1>Profil</h1></header>
 <div class="karta"><div class="hlava"><span class="avatar velky"><span>{GLYF_AVATAR}</span></span><div class="roste"><h2>Hvězdář</h2><p class="slabe">hraje od 12. 12.</p></div><button class="tlacitko">Upravit</button></div>
  <div class="cisla"><div class="cislice"><b>2</b><span>z 88 souhvězdí</span></div><div class="cislice"><b>218</b><span>světla</span></div><div class="cislice"><b>★★★</b><span>nejlepší tah</span></div></div></div>
 <a class="radek karta-radek" href="#">Moje obloha · sdílet obrázek{ik("dal")}</a>
 <a class="radek karta-radek" href="#">Přenést na jiný telefon{ik("dal")}</a>
</main>'''

def lista(aktivni):
    pol = [("Obloha", HVEZDA, '<span class="odznak">3</span>'), ("Souhvězdí", ik("hledat"), ""), ("Profil", ik("profil"), ""), ("Menu", ik("menu"), "")]
    ak = ' aria-current="page"'
    return '<nav class="lista">' + "".join(f'<a href="#"{ak if n == aktivni else ""}>{i}{o}<span>{n}</span></a>' for n, i, o in pol) + '</nav>'

ZONY = '''<div class="zony" aria-hidden="true"><div class="z-start"></div><div class="z-konec"></div><div class="z-dole"></div>
<span class="z-popis z1">32 px bez hvězd (gesto Zpět)</span><span class="z-popis z2">pod HUD žádná hvězda</span><span class="z-popis z3">spodní okraj: domovská lišta</span></div>'''

def hud(start, konec):
    return f'<header class="hud">{start}<div class="kapsle konec">{konec}</div></header>'


def stranka(var):
    if var == "v1":
        h_domov = hud(ZNACKA, svetlo() + AVATAR + MENU)
        h_tah = hud('<div class="kapsle znacka tah"><img src="../ikona/final/ios-ikona.svg" alt=""><span><b>Beran</b><small>kousek 1 ze 3</small></span></div>', svetlo() + AVATAR + MENU)
        menu, lst, tah_extra = MENU_LIST, "", ""
        nazev = "V1 · Rohy a jedno menu"
    elif var == "v2":
        h_domov = hud(ZNACKA, svetlo())
        h_tah = hud('<div class="kapsle znacka tah"><img src="../ikona/final/ios-ikona.svg" alt=""><span><b>Beran</b><small>kousek 1 ze 3</small></span></div>', svetlo() + MENU)
        menu, lst, tah_extra = PROFIL_OBR, lista, ""
        nazev = "V2 · Lišta dole"
    else:
        h_domov = hud(ZNACKA, svetlo() + AVATAR)
        h_tah = hud('<div class="kapsle znacka tah"><img src="../ikona/final/ios-ikona.svg" alt=""><span><b>Beran</b><small>kousek 1 ze 3</small></span></div>', svetlo() + AVATAR)
        menu, lst, tah_extra = PROFIL_LIST, "", ""
        nazev = "V3 · Profil je menu"
    lista_domov = lista("Obloha") if var == "v2" else ""
    lista_profil = lista("Profil") if var == "v2" else ""
    if var == "v2":
        s_menu = f'<div class="stav" data-s="menu">{menu}{lista_profil}</div>'
    else:
        s_menu = f'<div class="stav" data-s="menu"><main class="scena">{mapa(300)}{POD_HUD}{h_domov}{KAPSLE_MAPY}</main>{menu}</div>'
    return f'''<!DOCTYPE html>
<html lang="cs" dir="ltr" data-vetev="studio">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Mirasky · navigace · {nazev}</title>
<link rel="stylesheet" href="/design-system/tokeny.css">
<link rel="stylesheet" href="/design-system/komponenty.css">
<style>{CSS}</style></head>
<body class="{var}">
<div class="sa-horni" aria-hidden="true"><span>21:47</span><i></i><span>●●● 5G</span></div>
<div class="stav" data-s="domov"><main class="scena">{mapa(300)}{POD_HUD}{h_domov}{KAPSLE_MAPY}</main>{VYBER}{lista_domov}</div>
<div class="stav" data-s="tah"><main class="scena tah">{TAH}{h_tah}<p class="napoveda">Veď prst od hvězdy ke hvězdě.</p>{ZONY}</main></div>
{s_menu}
<div class="sa-dolni" aria-hidden="true"><i></i></div>
<script>
const q = new URLSearchParams(location.search), s = q.get("s") || "domov";
document.querySelectorAll(".stav").forEach(e => e.hidden = e.dataset.s !== s);
if (q.get("w") === "360") document.body.classList.add("w360");
if (q.get("p") === "200") document.documentElement.classList.add("p200");
if (q.get("p") === "150") document.documentElement.classList.add("p150");
// mapa se schová, když je nad listem méně než 200 px oblohy (zůstává sevření prsty)
requestAnimationFrame(() => {{
  const st = document.querySelector('.stav:not([hidden])'), l = st.querySelector('.list.domov'), k = st.querySelector('.mapa-ovl'), h = st.querySelector('.hud');
  if (k && !l) k.hidden = true;
  if (l && k && h) {{ const volno = l.getBoundingClientRect().top - h.getBoundingClientRect().bottom;
    if (volno < 200) k.hidden = true; else k.style.top = (l.getBoundingClientRect().top - k.offsetHeight - 12) + 'px'; }}
}});
</script>
</body></html>'''

CSS = r'''
html, body { height: 100%; margin: 0; overflow: hidden; }
body { --sa-t: 47px; --sa-b: 34px; background: var(--noc); }
body.w360 { --sa-t: 24px; --sa-b: 16px; }
html.p200 { font-size: 200%; } html.p150 { font-size: 150%; }
.stav[hidden] { display: none; }
/* Safe area jen jako náčrt zařízení (iPhone 390 × 844: 47 / 34; Android 360: 24 / 16) */
.sa-horni { position: fixed; z-index: 40; inset-inline: 0; top: 0; height: var(--sa-t); display: flex; align-items: center; justify-content: space-between; padding-inline: 28px; font: 600 15px/1 var(--pismo); color: var(--text); pointer-events: none; }
.sa-horni i { width: 120px; height: 34px; border-radius: var(--zaobleni-plne); background: var(--mir-nebe, #000); background: color-mix(in srgb, var(--noc) 10%, black); }
.w360 .sa-horni { font-size: 13px; padding-inline: 16px; } .w360 .sa-horni i { width: 10px; height: 10px; }
.sa-dolni { position: fixed; z-index: 40; inset-inline: 0; bottom: 0; height: var(--sa-b); display: grid; place-items: center; pointer-events: none; }
.sa-dolni i { width: 134px; height: 5px; border-radius: var(--zaobleni-plne); background: var(--text); opacity: .85; }
.w360 .sa-dolni i { width: 90px; height: 4px; }

/* Scéna: vlastní barvy jen tady (O-mirasky-1) */
.scena { --mir-nebe: #06080D; --mir-mapa: #0C1426; position: fixed; inset: 0; height: 100vh; padding: 0; display: block; overflow: hidden; background: var(--mir-nebe); }
.obloha { position: absolute; inset: 0; width: 100%; height: 100%; }

/* HUD: dvě skleněné kapsle v rozích (S5, S8: 12 px od okraje), nikdy přes ně popisky mapy */
.hud { position: absolute; z-index: 12; top: calc(var(--sa-t) + 8px); inset-inline: 12px; display: flex; justify-content: space-between; align-items: flex-start; gap: var(--m-2); }
.kapsle { display: flex; align-items: center; gap: 2px; min-height: var(--dotyk); border-radius: var(--zaobleni-plne);
  background: var(--sklo); -webkit-backdrop-filter: var(--sklo-filtr); backdrop-filter: var(--sklo-filtr); box-shadow: var(--sklo-hrana), var(--sklo-stin); color: var(--text); }
.znacka { gap: var(--m-2); padding: 6px 16px 6px 6px; min-width: 0; }
.znacka img { width: 32px; height: 32px; border-radius: 9px; flex: none; }
.znacka b { font-weight: var(--vaha-nadpis); font-size: var(--vel-m); letter-spacing: -.02em; white-space: nowrap; }
.znacka.tah span { display: flex; flex-direction: column; line-height: 1.15; min-width: 0; }
.znacka.tah small { font-size: var(--vel-s); color: var(--slabe); white-space: nowrap; }
.konec { padding-inline: 14px 0; flex: none; }
.svetlo-hud { display: inline-flex; align-items: center; gap: 4px; padding-inline-end: 6px; font-size: var(--vel-l); font-weight: var(--vaha-nadpis); font-variant-numeric: tabular-nums; }
.ik-svetlo { width: 18px; height: 18px; flex: none; color: var(--sodik); }
.svetlo-hud .ik-svetlo { width: 1em; height: 1em; }
.avatar { width: var(--dotyk); height: var(--dotyk); flex: none; display: grid; place-items: center; padding: 0; border: 0; background: transparent; color: var(--text); border-radius: 50%; }
.avatar > span { width: 34px; height: 34px; border-radius: 50%; display: grid; place-items: center; background: var(--mir-nebe, var(--noc)); background: var(--noc); box-shadow: inset 0 0 0 2px var(--hlavni); }
.avatar svg { width: 22px; height: 22px; }
.avatar.velky, .avatar.velky > span { width: 56px; height: 56px; } .avatar.velky svg { width: 34px; height: 34px; }
.konec .tlacitko.ikonove { color: var(--text); }
/* Písmo ≥ 150 %: značka jen ikonou, číslo zůstává, ovládání 44 px */
.p150 .znacka b, .p200 .znacka b { display: none; } .p150 .znacka, .p200 .znacka { padding: 6px; }
.p200 .znacka.tah span, .p150 .znacka.tah span { display: none; }

/* Ovládání mapy: jedna skleněná kapsle na konci, 12 px nad listem (O-12), sever jen po otočení */
.mapa-ovl { position: absolute; z-index: 11; inset-inline-end: 12px; flex-direction: column; gap: 0; padding: 0; }
.mapa-ovl[hidden] { display: none; }
.mapa-ovl .tlacitko.ikonove { color: var(--text); }

/* Domovský list „Co ‹akce› teď?“: nemodální, bez zatemnění, HUD nezakryje */
.list-pozadi.nad-scenou { background: transparent; pointer-events: none; padding: 0 8px calc(8px + var(--sa-b)); }
.list-pozadi.modal { padding: 0 8px calc(8px + var(--sa-b)); }
.list { pointer-events: auto; max-height: calc(100vh - var(--sa-t) - 8px - 44px - 16px - var(--sa-b) - 8px); }
.list.domov { padding-bottom: 0; }
.hlava { display: flex; align-items: center; gap: var(--m-2); justify-content: space-between; }
.hlava h2 { margin: 0; } .hlava .slabe { margin: 2px 0 0; }
.roste { flex: 1; min-width: 0; }
.veta { margin: var(--m-1) 0 var(--m-3); }
.volby { display: grid; gap: var(--m-2); }
.volba { display: flex; align-items: center; gap: var(--m-3); text-align: start; padding: var(--m-2); border-radius: var(--zaobleni-l); border: 2px solid transparent; background: var(--plocha-2); color: var(--text); font: inherit; }
.volba[aria-checked="true"] { border-color: var(--hlavni); }
.volba b { display: block; font-size: var(--vel-m); } .volba small { color: var(--slabe); font-size: var(--vel-s); }
.portret { width: 48px; height: 48px; flex: none; border-radius: var(--zaobleni-m); background: var(--noc); color: var(--text); display: grid; place-items: center; }
.portret svg { width: 40px; height: 40px; }
.list .radek .ikona, .list .radek .ik-svetlo { flex: none; }
.list a.radek { gap: var(--m-3); }
.list .akce-dole { padding-bottom: var(--m-4); }
.vydavatel { display: flex; align-items: center; justify-content: center; gap: var(--m-2); margin: var(--m-4) 0 0; color: var(--slabe); font-size: var(--vel-s); }
.vydavatel img { width: 20px; height: 20px; }
.p200 .list, .p150 .list { max-height: calc(100vh - var(--sa-t) - 8px - 52px - 16px - var(--sa-b) - 8px); }

/* V2: lišta dole (Smaragd .lista, plovoucí); list stojí nad ní */
.v2 .lista { bottom: calc(12px + var(--sa-b)); }
.v2 .list-pozadi.nad-scenou { padding-bottom: calc(var(--sa-b) + 12px + 64px + 8px); }
.v2 .list.domov { max-height: calc(100vh - var(--sa-t) - 68px - var(--sa-b) - 84px); }
.v2 .lista a { position: relative; } .v2 .lista .ik-svetlo { width: 24px; height: 24px; color: currentColor; }
.v2 .lista .odznak { inset-inline-start: calc(50% + 4px); top: 4px; }
.profil-obr { position: fixed; inset: 0; overflow: hidden; padding: calc(var(--sa-t) + 8px) var(--okraj) 0; background: var(--pozadi); }
.profil-obr .hlava { margin-bottom: var(--m-3); }
.cisla { display: grid; grid-template-columns: repeat(3, 1fr); gap: var(--m-2); }
.karta-radek { margin-top: var(--m-2); }
.profil-hlava { border: 0; gap: var(--m-3); padding-block: 0; } .profil-hlava b { display: block; font-size: var(--vel-l); } .profil-hlava small { color: var(--slabe); font-size: var(--vel-s); }

/* Tah: klidové okraje (jen v náčrtu vidět) */
.tah .napoveda { position: absolute; inset-inline: var(--okraj); bottom: calc(var(--sa-b) + 40px); text-align: center; color: var(--slabe); font-size: var(--vel-ms); margin: 0; }
.zony > div { position: absolute; background: repeating-linear-gradient(135deg, color-mix(in srgb, var(--sodik) 22%, transparent) 0 6px, transparent 6px 12px); }
.z-start { inset-inline-start: 0; width: 32px; top: calc(var(--sa-t) + 64px); bottom: var(--sa-b); }
.z-konec { inset-inline-end: 0; width: 32px; top: calc(var(--sa-t) + 64px); bottom: var(--sa-b); }
.z-dole { inset-inline: 0; bottom: 0; height: calc(var(--sa-b) + 24px); }
.z-popis { position: absolute; font-size: var(--vel-xs); color: var(--sodik); background: var(--noc); padding: 2px 6px; border-radius: var(--zaobleni-s); }
.z1 { inset-inline-start: 36px; top: 560px; } .z2 { inset-inline-start: 36px; top: calc(var(--sa-t) + 70px); } .z3 { inset-inline-start: 36px; bottom: calc(var(--sa-b) + 2px); }
.p200 .z-popis { display: none; }
'''


def main():
    chrome = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    snimky = TU / "snimky"; snimky.mkdir(exist_ok=True)
    profil = pathlib.Path(os.environ.get("TMPDIR", "/tmp")) / "chrome-navigace"
    soubory = {"v1": "v1-rohy", "v2": "v2-lista", "v3": "v3-profil-menu"}
    for v, jm in soubory.items():
        zdroj = TU / f"zdroj-{v}.html"; zdroj.write_text(stranka(v))
        subprocess.run([sys.executable, str(DS / "sestav.py"), str(zdroj), str(TU / f"{jm}.html")], check=True)
        if "--bez-snimku" in sys.argv: continue
        for s, w, h, p in [("domov", 390, 844, ""), ("tah", 390, 844, ""), ("menu", 390, 844, ""), ("domov", 360, 780, ""), ("domov", 390, 844, "200"), ("tah", 360, 780, "200")]:
            q = f"?s={s}" + ("&w=360" if w == 360 else "") + (f"&p={p}" if p else "")
            out = snimky / f"{jm}-{s}-{w}{'-pismo' + p if p else ''}.png"
            subprocess.run([chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={profil}", "--force-device-scale-factor=1",
                            f"--window-size={w},{h}", "--virtual-time-budget=1500", f"--screenshot={out}", f"file://{TU / (jm + '.html')}{q}"],
                           check=True, capture_output=True)
            print(out.name)

if __name__ == "__main__":
    main()
