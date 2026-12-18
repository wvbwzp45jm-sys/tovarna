"""Vygeneruje HTML náčrty směru Mirasky (navrhy/smer-a|b|c, spolecne/*.html, index.html).
Spuštění: python3 -I navrhy/nastroje/generuj.py   (data: nejdřív data-nacrtu.py)
Náčrty jsou statické snímky stavů; klepnutí na oblohu posune tok dál."""
import os

KOREN = os.path.normpath(os.path.join(os.path.dirname(__file__), ".."))
DS = "/design-system"


def ik(i, navrh=False):
    src = "../spolecne/ikony-navrh.svg" if navrh else DS + "/ikony.svg"
    return f'<svg class="ikona" aria-hidden="true"><use href="{src}#{i}"/></svg>'


def stranka(titulek, telo, skripty="", styl="", scena=True, texty=None):
    pred = ""
    if texty:
        pred = f"<script>window.TEXTY = {texty};</script>\n<script src=\"../spolecne/jazyk.js\"></script>\n"
    elif scena:
        pred = "<script src=\"../spolecne/jazyk.js\"></script>\n"
    js = ""
    if scena:
        js = "<script src=\"../spolecne/data.js\"></script>\n<script src=\"../spolecne/obloha.js\"></script>\n"
    return f"""<!DOCTYPE html>
<html lang="cs" dir="ltr" data-vetev="studio">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{titulek}</title>
<link rel="stylesheet" href="{DS}/tokeny.css">
<link rel="stylesheet" href="{DS}/komponenty.css">
<link rel="stylesheet" href="../spolecne/ram.css">
{('<style>' + styl + '</style>') if styl else ''}
</head>
<body>
{telo}
<div class="toast" id="toast" role="status"><span></span></div>
{pred}{js}{skripty}
</body>
</html>
"""


def zapis(cesta, obsah):
    p = os.path.join(KOREN, cesta)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(obsah)


def kresli(kod, klik=None):
    k = f"\ndocument.getElementById('platno').addEventListener('click', function () {{ location.href = '{klik}'; }});" if klik else ""
    return f"<script>\nMO.kresli(function (p) {{\n{kod}\n}});{k}\n</script>"


DNESNI_NOC = "Měsíc v první čtvrti · Orion vysoko nad jihovýchodem"
VETA = "Lovec s opaskem ze tří hvězd. Rigel u jeho nohy svítí modrobíle, Betelgeuse v rameni oranžově."
TOAST_REKLAMA = "Tady poběží reklama, asi 30 s. Po zhlédnutí +140 světla."

# Překlady výsledku (AI, neověřené). Číslice vždy 0–9 (Smaragd 1.6, D19).
TEXTY_VYSLEDEK = """{
 ar: { _titulek: "Mirasky · نتيجة", nazev: "الجبار", tier: "فوقك الليلة", kus: "الجزء 1 من 3",
   veta: "صيّاد بحزام من ثلاثة نجوم. رِجل الجبار عند قدمه يلمع أبيض مزرقًا، ومنكب الجوزاء في كتفه برتقالي.",
   c1: "نجوم موصولة", c2: "خط دقيق", c3: "ضوء", dal: "تلسكوب أكبر", dal2: "المستوى 3 · نجوم أكثر كل ساعة",
   jasna: "ليلة صافية ×2", jasna2: "إعلان · 3 مرات أخرى اليوم", vice: "المزيد عن الكوكبة", noc: "تصبح على خير", dale: "متابعة",
   toast: "هنا سيُعرض إعلان لمدة 30 ثانية تقريبًا. بعد المشاهدة ‎+140 ضوء.", tier1: "فوقك الليلة · 7 من 8",
   menu: "القائمة", svetla: "ضوء", sv: "ش,ج,ق,غ", mapa: "خريطة سمائك" },
 ja: { _titulek: "Mirasky · 結果", nazev: "オリオン座", tier: "今夜の空", kus: "3つのうち1つ目",
   veta: "三つ星のベルトを締めた狩人。足もとのリゲルは青白く、肩のベテルギウスはオレンジ色に輝きます。",
   c1: "つないだ星", c2: "正確な線", c3: "光", dal: "大きな望遠鏡", dal2: "レベル3 · 1時間あたりの星が増える",
   jasna: "晴れた夜 ×2", jasna2: "広告 · 今日はあと3回", vice: "星座についてもっと", noc: "おやすみなさい", dale: "続ける",
   toast: "ここで約30秒の広告が流れます。見終わると光 +140。", tier1: "今夜の空 · 8つ中7つ",
   menu: "メニュー", svetla: "光", sv: "北,南,東,西", mapa: "あなたの空の地図" }
}"""

JASNA = ('<div class="jasna"><button class="tlacitko" type="button" onclick="ukazToast(T(\'toast\', \'' + TOAST_REKLAMA + '\'))">'
         '<span data-t="jasna">Jasná noc ×2</span></button><p class="slabe" data-t="jasna2">reklama · dnes ještě 3×</p></div>')
VICE_JS = "<script>document.querySelectorAll('details.vice').forEach(function (d) { if (innerHeight >= 700) d.open = true; });</script>"

CISLICE = ('<div class="cislice"><div><b>7</b><span data-t="c1">spojeno</span></div>'
           '<div><b>×2</b><span data-t="c2">přesný tah</span></div><div><b>+140</b><span data-t="c3">světla</span></div></div>')

PRUH_TIER = '<div class="pruh"><span data-t="tier1">Dnes nad tebou · 7 z 8</span><span class="vpravo">87 %</span><div class="stopa"><div style="width:87.5%"></div></div></div>'
STITEK_TIER = '<span class="stitek aktivni"><span class="tecka"></span><span data-t="tier">Dnes nad tebou</span></span>'


def hud(zacatek, konec):
    return f'<header class="hud"><div class="zacatek">{zacatek}</div><div class="konec">{konec}</div></header>'


SVETLO = lambda n: f'<span class="svetlo">{n} <small data-t="svetla">světla</small></span>'
MENU_A = f'<a class="tlacitko ikonove" href="menu.html" aria-label="Menu" data-t-label="menu">{ik("menu", True)}</a>'


def scena(obsah, popis="Mirasky, noční obloha"):
    return f'<main class="scena" data-sablona="hra" aria-label="{popis}">\n<canvas id="platno" aria-hidden="true"></canvas>\n{obsah}\n</main>'


HLEDANI_JS = "var b = MO.hledani(p, {}); MO.pozadi(p); MO.hledani(p, { lupa: [b[5][0] + 18, b[5][1] + 14], sipka: true });"
PAS_64 = lambda prvni, druhy: f'<nav class="pas" aria-label="Herní ovládání">{prvni}{druhy}</nav>'
DALEKOHLED_64 = '<button class="tlacitko" type="button" aria-pressed="true" onclick="var z = this.getAttribute(\'aria-pressed\') === \'true\'; this.setAttribute(\'aria-pressed\', !z); this.textContent = z ? \'Dalekohled: vypnuto\' : \'Dalekohled: zapnuto\';">Dalekohled: zapnuto</button>'

# ---------------------------------------------------------------- A · Okno do noci
def smer_a():
    d = "smer-a/"
    zapis(d + "tah.html", stranka("Mirasky · A · Tah", scena(
        hud(SVETLO(214), MENU_A) +
        f'\n<p class="dnesni-noc">{DNESNI_NOC}</p>\n<p class="napoveda">Veď prst jedním tahem od hvězdy ke hvězdě.</p>'),
        kresli("MO.pozadi(p); MO.tah(p, { spojeno: 4, prst: true });", "vysledek.html")))

    zapis(d + "vysledek.html", stranka("Mirasky · A · Výsledek", scena(
        hud(SVETLO(354), MENU_A) + f"""
<div class="list-pozadi nad-scenou"><div class="list" role="dialog" aria-labelledby="nazev">
  <details class="vice"><summary><h2 id="nazev"><span data-t="nazev">Orion</span> · <span data-t="kus" class="slabe">kousek 1 ze 3</span></h2></summary>
  <p data-t="veta">{VETA}</p>
  {CISLICE}
  <a class="radek" href="vylepseni.html"><span><span data-t="dal">Větší dalekohled</span><br><span class="slabe" data-t="dal2">úroveň 3 · víc hvězd za hodinu</span></span><span class="vpravo">194</span>{ik("dal")}</a>
  </details>
  {PRUH_TIER}
  <div class="tlacitka">{JASNA}<a class="tlacitko hlavni" href="noc.html" data-t="noc">Dobrou noc</a></div>
</div></div>"""), VICE_JS + kresli("var top = document.querySelector('.list').getBoundingClientRect().top; MO.pozadi(p); MO.tah(p, { hotovo: true, cele: true, popisky: true, box: { x: 60, y: 70, w: p.W - 120, h: top - 100 } });"),
        texty=TEXTY_VYSLEDEK))

    zapis(d + "vylepseni.html", stranka("Mirasky · A · Vylepšení", scena(
        hud(SVETLO(354), MENU_A) + f"""
<div class="list-pozadi nad-scenou"><div class="list" role="dialog" aria-labelledby="n">
  <h2 id="n">Za světlo</h2>
  <p class="slabe">Máš 354 světla.</p>
  <div class="radek"><span>Větší dalekohled · úroveň 3<br><span class="slabe">1,25 hvězdy za hodinu místo 1</span></span><button class="tlacitko" type="button" onclick="ukazToast('Koupeno. Zbývá 160 světla.')">Koupit · 194</button></div>
  <div class="radek"><span>Kolem tvého pólu<br><span class="slabe">7 souhvězdí · chce 5 dokončených ze Zvěrokruhu, máš 1</span></span><button class="tlacitko" type="button" disabled>200</button></div>
  <div class="tlacitka"><a class="tlacitko jemne" href="noc.html">Přeskočit</a></div>
</div></div>"""), kresli("MO.pozadi(p); MO.tah(p, { hotovo: true, cele: true, box: { x: 70, y: 64, w: p.W - 140, h: p.H * 0.30 } });")))

    zapis(d + "noc.html", stranka("Mirasky · A · Dobrou noc", scena(
        hud(SVETLO(354), MENU_A) + """
<div class="dobrou-noc"><h1>Dobrou noc</h1><p>Příště: Mlhovina v Býku.<br>Nové hvězdy asi za 3 hodiny.</p></div>"""),
        kresli("MO.pozadi(p, { jas: 0.6 }); MO.tah(p, { hotovo: true, cele: true }); MO.ztlum(p, 0.55);", "mlhovina.html")))

    zapis(d + "mlhovina.html", stranka("Mirasky · A · Mlhovina", scena(
        hud('<h1>Plejády</h1><p class="slabe">v Býku · 3 ze 6 hvězd</p>', MENU_A) + """
<p class="napoveda">Hlaď prach prstem. Schovávají se pod ním mladé hvězdy.</p>
<nav class="pas" aria-label="Volba návštěvy"><a class="tlacitko jemne" href="tah.html">Jen hvězdy</a></nav>"""),
        kresli("MO.pozadi(p); MO.mlhovina(p, { nalezene: [0, 1, 2], stopa: [[.3,.4],[.36,.45],[.42,.5],[.48,.52],[.55,.5],[.5,.42],[.44,.38],[.62,.46]], prst: [.62, .46] });", "expozice.html")))

    zapis(d + "expozice.html", stranka("Mirasky · A · Expozice", scena(
        hud('<h1>Expozice</h1><p class="slabe">kolem Polárky · 140°</p>', MENU_A) + """
<p class="napoveda">Opiš palcem oblouk kolem Polárky, proti směru hodin. Dál se exponuje sama, nejdéle 8 hodin.</p>
<nav class="pas" aria-label="Volba návštěvy"><a class="tlacitko jemne" href="tah.html">Jen hvězdy</a></nav>"""),
        kresli("MO.pozadi(p, { ridke: true }); MO.expozice(p, { uhel: 140, cy: p.H * 0.52 });", "tah.html")))

    zapis(d + "prekazky.html", stranka("Mirasky · A · Překážky: mraky a vláček satelitů", scena(
        hud(SVETLO('2 870'), MENU_A) + """
<p class="napoveda"><b>Nové:</b> mraky. Za pár sekund odplují, zakrytou hvězdu tah chytí i tak.</p>""" +
        PAS_64(DALEKOHLED_64.replace("{ik_d}", ik("dalekohled", True)).replace('aria-pressed="true"', 'aria-pressed="false"').replace('>Dalekohled: zapnuto<', '>Dalekohled: vypnuto<'), '<a class="tlacitko" href="noc.html">Počkat na jasno</a>')),
        kresli("MO.pozadi(p); MO.tah(p, { spojeno: 3 }); MO.prekazky(p, { vlacek: [p.W * 0.05, p.H * 0.18, p.W * 0.95, p.H * 0.30], mraky: [0.35, 0.28] });", "vysledek.html")))

    zapis(d + "menu.html", stranka("Mirasky · A · Menu", scena(
        hud(SVETLO(354), MENU_A) + f"""
<div class="list-pozadi"><div class="list" role="dialog" aria-labelledby="n">
  <h2 id="n">Menu</h2>
  <a class="radek" href="atlas.html"><span style="flex:1">Atlas</span><span class="vpravo">8 z 88</span>{ik("dal")}</a>
  <a class="radek" href="../spolecne/nastaveni.html">{ik("nastaveni")}<span style="flex:1">Nastavení</span>{ik("dal")}</a>
  <a class="radek" href="../spolecne/profil.html">{ik("profil", True)}<span style="flex:1">Profil</span>{ik("dal")}</a>
  <a class="radek" href="#" onclick="ukazToast('Jak hrát: 4 obrázky bez textu, náčrt v detailu.'); return false;">{ik("info")}<span style="flex:1">Jak hrát</span>{ik("dal")}</a>
  <div class="tlacitka"><a class="tlacitko jemne" href="tah.html">Pokračovat</a></div>
</div></div>"""), kresli("MO.pozadi(p); MO.tah(p, { spojeno: 0 });")))

    zapis(d + "atlas.html", stranka("Mirasky · A · Atlas", atlas_seznam(), scena=False))

    zapis(d + "obtiznost.html", stranka("Mirasky · A · Stupeň 4: dalekohled", scena(
        hud(SVETLO('1 240'), MENU_A) + """
<p class="napoveda"><b>Nové:</b> slabé hvězdy uvidíš jen dalekohledem. Klepni na něj, kruh pojede za prstem.</p>""" +
        PAS_64(DALEKOHLED_64.replace("{ik_d}", ik("dalekohled", True)), '<button class="tlacitko" type="button" onclick="ukazToast(\'Šipka u okraje ukáže, kde je zbytek.\')">' + ik("hledat") + 'Kde jsou?</button>')),
        kresli(HLEDANI_JS, "vysledek.html")))


def atlas_seznam():
    return f"""<main class="obrazovka" data-sablona="seznam" style="height:100%;overflow:auto">
  <header class="hlavicka-pod"><a class="tlacitko ikonove" href="menu.html" aria-label="Zpět do menu">{ik("zpet")}</a><h1>Atlas</h1><span class="slabe">8 z 88</span></header>
  <p class="slabe" style="margin:0 var(--m-1)">Tvá obloha z 50° severní šířky. Pořadí je od nejkratšího tahu.</p>
  <h2 class="oddil">Dnes nad tebou · 7 z 8</h2>
  <section class="karta">
    <div class="pruh"><span>Hotovo</span><span class="vpravo">7 z 8</span><div class="stopa"><div style="width:87.5%"></div></div></div>
    <div class="radek"><span>Orion</span><span class="vpravo">kousek 1 ze 3</span></div>
    <div class="radek"><span>Beran, Žirafa, Vozka, Perseus, Býk, Velryba, Blíženci</span><span class="vpravo">{ik("hotovo")}</span></div>
  </section>
  <h2 class="oddil">Zvěrokruh · 1 z 9</h2>
  <section class="karta">
    <div class="pruh"><span>Hotovo</span><span class="vpravo">1 z 9</span><div class="stopa"><div style="width:11%"></div></div></div>
    <div class="radek"><span>Rak</span><span class="vpravo">{ik("hotovo")}</span></div>
    <div class="radek"><span>Panna, Váhy, Kozoroh, Vodnář, Lev, Štír, Ryby, Střelec</span><span class="vpravo">zbývá 8</span></div>
  </section>
  <h2 class="oddil">Zavřené · 6 oddílů, 71 souhvězdí</h2>
  <section class="karta">
    <div class="radek"><span>Kolem tvého pólu<br><span class="slabe">7 · otevře se za 200 světla a 5 ze Zvěrokruhu</span></span></div>
    <div class="radek"><span>Tvá obloha: další měsíce<br><span class="slabe">3 · za 350 světla</span></span></div>
    <details><summary class="slabe">Další 4 oddíly</summary>
      <div class="radek"><span>Tvá obloha: celý rok · 10</span></div><div class="radek"><span>Drobná na tvé obloze · 10</span></div>
      <div class="radek"><span>Druhá polokoule: velká · 22</span></div><div class="radek"><span>Druhá polokoule: drobná · 19</span></div>
    </details>
  </section>
</main>"""


# ---------------------------------------------------------------- B · Hvězdárna (rozcestník)
STYL_B = """
.uvod { position: absolute; z-index: 2; inset-inline: 0; bottom: 0; padding: 0 var(--okraj) calc(env(safe-area-inset-bottom) + var(--m-4)); max-width: 440px; margin: 0 auto; }
.uvod h1 { font-size: var(--vel-xl); }
.uvod .tlacitko.hlavni { width: 100%; margin-top: var(--m-3); }
.uvod .dlazdice { margin-top: var(--m-3); grid-template-columns: 1fr 1fr; }
.uvod .jak { display: flex; justify-content: center; margin-top: var(--m-1); }
"""


def smer_b():
    d = "smer-b/"
    rohy = (f'<a class="tlacitko ikonove" href="../spolecne/profil.html" aria-label="Profil">{ik("profil", True)}</a>',
            f'<a class="tlacitko ikonove" href="../spolecne/nastaveni.html" aria-label="Nastavení">{ik("nastaveni")}</a>')
    hud_b = f'<header class="hud"><div class="konec">{rohy[0]}</div><div class="konec">{rohy[1]}</div></header>'

    def uvod(obsah):
        return scena(hud_b + f'\n<section class="uvod" data-sablona="hra">{obsah}</section>', "Mirasky, úvod")

    zapis(d + "uvod.html", stranka("Mirasky · B · Úvod", uvod(f"""
  <h1>Mirasky</h1>
  <p class="slabe">{DNESNI_NOC}</p>
  <p><b>7 nových hvězd</b> · Orion, kousek 1 ze 3</p>
  <a class="tlacitko hlavni" href="tah.html">Spojit hvězdy</a>
  <div class="dlazdice"><a href="atlas.html" aria-label="Atlas, 8 z 88">Atlas<span>8 z 88</span></a><a href="dalekohled.html">Dalekohled</a></div>
  <div class="jak"><a class="tlacitko jemne" href="#" onclick="ukazToast('Jak hrát: 4 obrázky bez textu, náčrt v detailu.'); return false;">Jak hrát</a></div>"""),
        kresli("MO.pozadi(p); MO.tah(p, { spojeno: 0, box: { x: 70, y: 90, w: p.W - 140, h: p.H * 0.34 } });"), styl=STYL_B))

    zapis(d + "uvod-mlhovina.html", stranka("Mirasky · B · Úvod s Mlhovinou", uvod(f"""
  <h1>Mirasky</h1>
  <p class="slabe">Měsíc dorůstá · Býk vysoko na jihu</p>
  <p><b>Dnes Mlhovina</b> · Plejády v Býku, 6 skrytých hvězd</p>
  <a class="tlacitko hlavni" href="mlhovina.html">Rozhrnout prach</a>
  <div class="jak"><a class="tlacitko jemne" href="tah.html">Jen hvězdy</a></div>
  <div class="dlazdice"><a href="atlas.html" aria-label="Atlas, 8 z 88">Atlas<span>8 z 88</span></a><a href="dalekohled.html">Dalekohled</a></div>"""),
        kresli("MO.pozadi(p); MO.mlhovina(p, { nalezene: [], stopa: [] });"), styl=STYL_B))

    zapis(d + "uvod-novinka.html", stranka("Mirasky · B · Úvod s novinkou", uvod(f"""
  <h1>Mirasky</h1>
  <p class="slabe">Měsíc couvá · Orion nad jihem</p>
  <div class="hlaska">{ik("info")}<span><b>Nové od dnešní noci:</b> pozorovací dalekohled. Slabé hvězdy uvidíš jen v jeho kruhu.</span></div>
  <p><b>6 nových hvězd</b> · Orion, kousek 2 ze 3</p>
  <a class="tlacitko hlavni" href="tah-dalekohled.html">Spojit hvězdy</a>
  <div class="dlazdice"><a href="atlas.html" aria-label="Atlas, 23 z 88">Atlas<span>23 z 88</span></a><a href="dalekohled.html">Dalekohled</a></div>"""),
        kresli("MO.pozadi(p); MO.tah(p, { spojeno: 0, box: { x: 70, y: 90, w: p.W - 140, h: p.H * 0.26 } });"), styl=STYL_B))

    pauza = '<a class="tlacitko" href="pauza.html">Pauza</a>'
    zapis(d + "tah.html", stranka("Mirasky · B · Tah", scena(
        hud('<h1>Orion</h1><p class="slabe">kousek 1 ze 3</p>', pauza) +
        '\n<p class="napoveda">Veď prst jedním tahem od hvězdy ke hvězdě.</p>'),
        kresli("MO.pozadi(p); MO.tah(p, { spojeno: 4, prst: true });", "vysledek.html")))

    zapis(d + "vysledek.html", stranka("Mirasky · B · Výsledek", scena(f"""
<div class="stred"><section class="karta" aria-labelledby="nazev">
  <h2 id="nazev" data-t="nazev">Orion</h2>
  <p class="slabe">{STITEK_TIER} · <span data-t="kus">kousek 1 ze 3</span></p>
  <p data-t="veta">{VETA}</p>
  {CISLICE}
  <div class="tlacitka">{JASNA}<a class="tlacitko hlavni" href="dalekohled.html" data-t="dale">Pokračovat</a></div>
</section></div>"""), kresli("MO.pozadi(p); MO.tah(p, { hotovo: true, cele: true, box: { x: 80, y: 40, w: p.W - 160, h: p.H * 0.2 } });"),
        texty=TEXTY_VYSLEDEK))

    zapis(d + "mlhovina.html", stranka("Mirasky · B · Mlhovina", scena(
        hud('<h1>Plejády</h1><p class="slabe">3 ze 6 hvězd</p>', pauza) +
        '\n<p class="napoveda">Hlaď prach prstem. Schovávají se pod ním mladé hvězdy.</p>'),
        kresli("MO.pozadi(p); MO.mlhovina(p, { nalezene: [0, 1, 2], stopa: [[.3,.4],[.36,.45],[.42,.5],[.48,.52],[.55,.5],[.5,.42],[.44,.38],[.62,.46]], prst: [.62, .46] });", "dalekohled.html")))

    zapis(d + "tah-dalekohled.html", stranka("Mirasky · B · Stupeň 4: dalekohled", scena(
        hud('<h1>Orion</h1><p class="slabe">kousek 2 ze 3 · 1 slabá hvězda</p>', pauza) +
        '\n<p class="napoveda">Dalekohled je zapnutý: kruh jede za prstem a ukáže slabé hvězdy.</p>' +
        PAS_64(DALEKOHLED_64.replace("{ik_d}", ik("dalekohled", True)), "")),
        kresli(HLEDANI_JS, "vysledek.html")))

    zapis(d + "pauza.html", stranka("Mirasky · B · Pauza", scena(
        hud('<h1>Orion</h1><p class="slabe">kousek 1 ze 3</p>', '') + f"""
<div class="stred ztmavit"><section class="karta" aria-labelledby="n">
  <h2 id="n">Pauza</h2>
  <div class="tlacitka">
    <a class="tlacitko hlavni" href="tah.html">Pokračovat</a>
    <a class="tlacitko" href="atlas.html">Atlas</a>
    <a class="tlacitko" href="../spolecne/nastaveni.html">Nastavení</a>
    <a class="tlacitko jemne" href="uvod.html">Odejít do hvězdárny</a>
  </div>
</section></div>"""), kresli("MO.pozadi(p); MO.tah(p, { spojeno: 4 });")))

    zapis(d + "dalekohled.html", stranka("Mirasky · B · Dalekohled", f"""<main class="obrazovka" data-sablona="seznam" style="height:100%;overflow:auto">
  <header class="hlavicka-pod"><a class="tlacitko ikonove" href="uvod.html" aria-label="Zpět do hvězdárny">{ik("zpet")}</a><h1>Dalekohled</h1><span class="svetlo">354 <small>světla</small></span></header>
  <section class="karta">
    <h2>Větší dalekohled</h2>
    <p class="slabe">Úroveň 2 ze 6 · 1 hvězda za hodinu</p>
    <div class="pruh"><span>Další úroveň: 1,25 hvězdy za hodinu</span><span class="vpravo">194</span><div class="stopa"><div style="width:33%"></div></div></div>
  </section>
  <section class="karta">
    <h2>Kolem tvého pólu</h2>
    <p class="slabe">Nový oddíl atlasu, 7 souhvězdí. Chce 200 světla a 5 dokončených ze Zvěrokruhu, máš 1.</p>
  </section>
  <section class="karta">
    <h2>Montáž dalekohledu</h2>
    <p class="slabe">Koupeno 4. den · otevírá Expozici kolem Polárky.</p>
  </section>
  <div class="akce-dole" style="position:sticky;bottom:0;padding:var(--m-3) 0"><button class="tlacitko hlavni plne" type="button" onclick="ukazToast('Koupeno. Zbývá 160 světla.')">Koupit úroveň 3 · 194</button></div>
  <p style="text-align:center"><a class="tlacitko jemne" href="uvod-mlhovina.html">Dobrou noc</a></p>
</main>""", scena=False, skripty='<script src="../spolecne/jazyk.js"></script>'))

    zapis(d + "atlas.html", stranka("Mirasky · B · Atlas", f"""<main class="obrazovka" data-sablona="seznam" style="height:100%;overflow:auto">
  <header class="hlavicka-pod"><a class="tlacitko ikonove" href="uvod.html" aria-label="Zpět do hvězdárny">{ik("zpet")}</a><h1>Atlas</h1><span class="slabe">8 z 88</span></header>
  <p class="slabe" style="margin:0 var(--m-1) var(--m-3)">Tvá obloha z 50° severní šířky.</p>
  <div class="dlazdice">
    <a href="#" aria-label="Dnes nad tebou, 7 z 8">Dnes nad tebou<span>7 z 8</span></a>
    <a href="#" aria-label="Zvěrokruh, 1 z 9">Zvěrokruh<span>1 z 9</span></a>
    <a href="#" aria-label="Kolem tvého pólu, zavřené">Kolem tvého pólu<span>zavřené</span></a>
    <a href="#" aria-label="Tvá obloha: další měsíce, zavřené">Tvá obloha: další měsíce<span>zavřené</span></a>
    <a href="#">Tvá obloha: celý rok<span>zavřené</span></a>
    <a href="#">Drobná na tvé obloze<span>zavřené</span></a>
    <a href="#">Druhá polokoule: velká<span>zavřené</span></a>
    <a href="#">Druhá polokoule: drobná<span>zavřené</span></a>
  </div>
</main>""", scena=False, skripty='<script src="../spolecne/jazyk.js"></script>'))


# ---------------------------------------------------------------- C · Mapa tvé oblohy
STYL_C = """
.minimapa { width: 56px; height: 56px; border-radius: 50%; flex: none; display: block; }
.hud .zacatek.s-mapou { flex-direction: row; align-items: center; gap: var(--m-2); padding-top: 0; }
.hud .zacatek.s-mapou > div { display: flex; flex-direction: column; gap: 2px; }
.list.nizky { max-height: none; }
.list .radek-svetlo { display: flex; align-items: baseline; justify-content: space-between; gap: var(--m-2); }
"""
MINIMAPA_JS = """
var mm = document.getElementById('minimapa'); if (mm) { var q = MO.platno(mm); MO.mapa(q, { cx: q.W / 2, cy: q.H / 2, R: q.W / 2 - 1, zvyraznit: 'Ori', svetove: ['', '', '', ''] }); }"""


def smer_c():
    d = "smer-c/"
    menu = f'<a class="tlacitko ikonove" href="menu.html" aria-label="Menu" data-t-label="menu">{ik("menu", True)}</a>'

    def hud_c(nazev, pod):
        return hud(f'<a href="mapa.html" aria-label="Mapa tvé oblohy" data-t-label="mapa"><canvas class="minimapa" id="minimapa"></canvas></a><div><h1>{nazev}</h1><p class="slabe">{pod}</p></div>', menu).replace('class="zacatek"', 'class="zacatek s-mapou"', 1)

    zapis(d + "tah.html", stranka("Mirasky · C · Tah", scena(
        hud_c("Orion", "kousek 1 ze 3 · nad jihovýchodem") +
        '\n<p class="napoveda">Veď prst jedním tahem od hvězdy ke hvězdě.</p>'),
        kresli("MO.pozadi(p); MO.tah(p, { spojeno: 4, prst: true });" + MINIMAPA_JS, "vysledek.html"), styl=STYL_C))

    zapis(d + "vysledek.html", stranka("Mirasky · C · Výsledek na mapě", scena(
        hud(SVETLO(354), menu) + f"""
<div class="list-pozadi nad-scenou"><div class="list nizky" role="dialog" aria-labelledby="nazev">
  <details class="vice"><summary><h2 id="nazev"><span data-t="nazev">Orion</span> · <span data-t="kus" class="slabe">kousek 1 ze 3</span></h2></summary>
  <p data-t="veta">{VETA}</p>
  {CISLICE}
  </details>
  {PRUH_TIER}
  <div class="tlacitka">{JASNA}<a class="tlacitko hlavni" href="mapa.html" data-t="noc">Dobrou noc</a></div>
</div></div>"""), VICE_JS + kresli("""MO.pozadi(p, { ridke: true });
var sv = T('sv', 'S,J,V,Z').split(','), top = document.querySelector('.list').getBoundingClientRect().top;
var R = Math.min(p.W * 0.40, (top - 64 - 44) / 2);
MO.mapa(p, { cx: p.W / 2, cy: 64 + 22 + R, R: R, zvyraznit: 'Ori', popisky: true, jazyk: window.JAZYK, svetove: sv });"""),
        texty=TEXTY_VYSLEDEK, styl=STYL_C))

    zapis(d + "mapa.html", stranka("Mirasky · C · Mapa", scena(
        hud(SVETLO(354), menu) + f"""
<div class="list-pozadi nad-scenou"><div class="list nizky" role="region" aria-labelledby="n">
  <details class="vice"><summary><h2 id="n">Tvá obloha · 8 z 88</h2></summary>
  <p class="slabe">Nad obzorem je teď 45 souhvězdí.</p>
  <div class="pruh"><span>Zvěrokruh</span><span class="vpravo">1 z 9</span><div class="stopa"><div style="width:11%"></div></div></div>
  <a class="radek" href="#" onclick="ukazToast('Dalekohled: list zespodu jako ve variantě A.'); return false;"><span>Dalekohled · úroveň 3</span><span class="vpravo">194</span>{ik("dal")}</a>
  </details>
  <div class="pruh"><span>Dnes nad tebou</span><span class="vpravo">7 z 8</span><div class="stopa"><div style="width:87.5%"></div></div></div>
  <p class="slabe" style="text-align:center;margin-top:var(--m-2)">Příště: Mlhovina v Býku, modrá skvrnka. Nové hvězdy asi za 3 hodiny.</p>
</div></div>"""), kresli("""MO.pozadi(p, { ridke: true });
var top = document.querySelector('.list').getBoundingClientRect().top, R = Math.min(p.W * 0.40, (top - 64 - 44) / 2);
MO.mapa(p, { cx: p.W / 2, cy: 64 + 22 + R, R: R, popisky: true, mlhovina: true });""", "mlhovina.html") + VICE_JS,
        styl=STYL_C))

    zapis(d + "mlhovina.html", stranka("Mirasky · C · Mlhovina", scena(
        hud_c("Plejády", "v Býku · 3 ze 6 hvězd") + """
<p class="napoveda">Hlaď prach prstem. Schovávají se pod ním mladé hvězdy.</p>
<nav class="pas" aria-label="Volba návštěvy"><a class="tlacitko jemne" href="tah.html">Jen hvězdy</a></nav>"""),
        kresli("MO.pozadi(p); MO.mlhovina(p, { nalezene: [0, 1, 2], stopa: [[.3,.4],[.36,.45],[.42,.5],[.48,.52],[.55,.5],[.5,.42],[.44,.38],[.62,.46]], prst: [.62, .46] });" + MINIMAPA_JS, "expozice.html"), styl=STYL_C))

    zapis(d + "expozice.html", stranka("Mirasky · C · Expozice", scena(
        hud_c("Expozice", "kolem Polárky · 140°") + """
<p class="napoveda">Opiš palcem oblouk kolem Polárky, proti směru hodin. Dál se exponuje sama, nejdéle 8 hodin.</p>
<nav class="pas" aria-label="Volba návštěvy"><a class="tlacitko jemne" href="tah.html">Jen hvězdy</a></nav>"""),
        kresli("MO.pozadi(p, { ridke: true }); MO.expozice(p, { uhel: 140, cy: p.H * 0.52 });" + MINIMAPA_JS, "vyvolani.html"), styl=STYL_C))

    zapis(d + "hledani.html", stranka("Mirasky · C · Stupeň 3–4: hledání a dalekohled", scena(
        hud_c("Orion", "kousek 2 ze 3 · 2 hvězdy mimo") + """
<p class="napoveda"><b>Nové:</b> souhvězdí je větší než displej. Posuň nebe prstem z prázdného místa.</p>""" +
        PAS_64(DALEKOHLED_64.replace("{ik_d}", ik("dalekohled", True)), "")),
        kresli(HLEDANI_JS + MINIMAPA_JS, "vysledek.html"), styl=STYL_C))

    zapis(d + "roj.html", stranka("Mirasky · C · Meteorický roj (bonus)", scena(
        hud_c("Geminidy", "bonus 15 s · 3 z 8") + """
<p class="napoveda">Klepni na meteor, než zhasne. Létají od Blíženců.</p>
<nav class="pas" aria-label="Bonus"><a class="tlacitko jemne" href="mapa.html">Přeskočit</a></nav>"""),
        kresli("MO.pozadi(p); MO.tah(p, { hotovo: true, cele: true }); MO.meteory(p, { radiant: [-60, 40], pocet: 5, zachycene: 2 });" + MINIMAPA_JS, "mapa.html"), styl=STYL_C))

    zapis(d + "vyvolani.html", stranka("Mirasky · C · Ranní vyvolání", scena(
        hud(SVETLO(469), menu) + """
<div class="list-pozadi nad-scenou"><div class="list nizky" role="dialog" aria-labelledby="n">
  <h2 id="n">Snímek z noci</h2>
  <p class="slabe">Polárka · 7 h 20 min · oblouk 110°</p>
  <div class="cislice"><div><b>7:20</b><span>expozice</span></div><div><b>0,9</b><span>kvalita oblouku</span></div><div><b>+99</b><span>světla</span></div></div>
  <div class="tlacitka"><a class="tlacitko hlavni" href="tah.html">Spojit nové hvězdy</a></div>
</div></div>"""), kresli("MO.pozadi(p, { ridke: true }); MO.expozice(p, { uhel: 110, cy: p.H * 0.32, vyvolano: true });"), styl=STYL_C))

    zapis(d + "menu.html", stranka("Mirasky · C · Menu", scena(
        hud(SVETLO(354), menu) + f"""
<div class="list-pozadi"><div class="list" role="dialog" aria-labelledby="n">
  <h2 id="n">Menu</h2>
  <a class="radek" href="mapa.html"><span style="flex:1">Mapa a atlas</span><span class="vpravo">8 z 88</span>{ik("dal")}</a>
  <a class="radek" href="../spolecne/nastaveni.html">{ik("nastaveni")}<span style="flex:1">Nastavení</span>{ik("dal")}</a>
  <a class="radek" href="../spolecne/profil.html">{ik("profil", True)}<span style="flex:1">Profil</span>{ik("dal")}</a>
  <a class="radek" href="#" onclick="ukazToast('Jak hrát: 4 obrázky bez textu, náčrt v detailu.'); return false;">{ik("info")}<span style="flex:1">Jak hrát</span>{ik("dal")}</a>
  <div class="tlacitka"><a class="tlacitko jemne" href="tah.html">Pokračovat</a></div>
</div></div>"""), kresli("MO.pozadi(p, { ridke: true }); MO.mapa(p, { cx: p.W / 2, cy: 64 + (p.W * 0.36), R: p.W * 0.36 });"), styl=STYL_C))


# ---------------------------------------------------------------- Slupka sítě (společná)
JAZYKY = [("cs", "Čeština"), ("en", "English"), ("zh-Hans", "简体中文"), ("zh-Hant", "繁體中文"), ("es", "Español"), ("pt-BR", "Português (Brasil)"),
          ("fr", "Français"), ("de", "Deutsch"), ("ja", "日本語"), ("ko", "한국어"), ("ru", "Русский"), ("it", "Italiano"), ("tr", "Türkçe"),
          ("ar", "العربية"), ("hi", "हिन्दी"), ("id", "Bahasa Indonesia"), ("th", "ไทย"), ("vi", "Tiếng Việt"), ("pl", "Polski"), ("nl", "Nederlands")]


def slupka():
    zpet = f'<a class="tlacitko ikonove" href="javascript:history.back()" aria-label="Zpět">{ik("zpet")}</a>'
    obal = lambda sablona, obsah: f'<main class="obrazovka" data-sablona="{sablona}" style="height:100%;overflow:auto">{obsah}</main>'
    zapis("spolecne/nastaveni.html", stranka("Mirasky · Nastavení", obal("formular", f"""
  <header class="hlavicka-pod">{zpet}<h1>Nastavení</h1></header>
  <section class="karta">
    <label class="spinac">Zvuky<input type="checkbox" checked></label>
    <label class="spinac">Hudba<input type="checkbox" checked></label>
    <label class="spinac">Vibrace<input type="checkbox" checked></label>
    <label class="spinac">Omezit pohyb<input type="checkbox"></label>
  </section>
  <section class="karta">
    <a class="radek" href="jazyk.html"><span>Jazyk</span><span class="vpravo">Čeština</span>{ik("dal")}</a>
    <div class="radek" style="display:block"><span>Tvoje obloha</span>
      <div class="prepinac" role="group" aria-label="Tvoje obloha" style="margin-top:var(--m-2)"><button aria-pressed="true">Sever</button><button aria-pressed="false">Rovník</button><button aria-pressed="false">Jih</button></div>
      <p class="slabe">Podle časového pásma telefonu: 50° severní šířky. Polohu nepotřebuju.</p></div>
  </section>
  <section class="karta">
    <a class="radek" href="#" onclick="ukazToast('Otevře formulář souhlasu Google (jen v appce).'); return false;"><span>Soukromí a reklama</span>{ik("dal")}</a>
    <a class="radek" href="#" onclick="ukazToast('Titulky: data hvězd, čar a jmen s licencemi.'); return false;"><span>Titulky a licence</span>{ik("dal")}</a>
  </section>"""), scena=False, skripty='<script src="../spolecne/jazyk.js"></script>'))

    radky = []
    for kod, jm in JAZYKY:
        dirr = ' dir="rtl"' if kod == "ar" else ""
        vpravo = f'<span class="vpravo">{ik("hotovo")}</span>' if kod == "cs" else ""
        radky.append(f'<a class="radek" href="#" aria-current="{"true" if kod == "cs" else "false"}"><span lang="{kod}"{dirr}>{jm}</span>{vpravo}</a>')
    zapis("spolecne/jazyk.html", stranka("Mirasky · Jazyk", obal("seznam", f"""
  <header class="hlavicka-pod">{zpet}<h1>Jazyk</h1><span class="slabe">20</span></header>
  <section class="karta">{''.join(radky)}</section>"""), scena=False, skripty='<script src="../spolecne/jazyk.js"></script>'))

    zapis("spolecne/profil.html", stranka("Mirasky · Profil", obal("detail", f"""
  <header class="hlavicka-pod">{zpet}<h1>Profil</h1></header>
  <section class="karta" style="text-align:center">
    <div style="width:72px;height:72px;margin:0 auto var(--m-3);border-radius:50%;background:var(--plocha-2);display:grid;place-items:center;color:var(--hlavni)"><svg class="ikona" style="width:36px;height:36px" aria-hidden="true"><use href="../spolecne/ikony-navrh.svg#hvezda"/></svg></div>
    <h2>Noční pozorovatel 4821</h2>
    <p class="slabe">Stejný profil mají všechny naše hry na tomhle telefonu.</p>
  </section>
  <section class="karta">
    <a class="radek" href="#"><span>Přezdívka</span><span class="vpravo">upravit</span>{ik("dal")}</a>
    <a class="radek" href="#"><span>Obrázek</span><span class="vpravo">1 z 12</span>{ik("dal")}</a>
  </section>
  <h2 class="oddil">Jiný telefon</h2>
  <section class="karta">
    <p>Postup přeneseš kódem nebo QR, i mezi Androidem a iPhonem. Nic se neposílá na server.</p>
    <div class="tlacitka" style="display:flex;flex-direction:column;gap:var(--m-2);margin-top:var(--m-3)">
      <button class="tlacitko hlavni" type="button" onclick="ukazToast('Ukáže QR a Sdílet kód.')">Přenést na jiný telefon</button>
      <button class="tlacitko" type="button" onclick="ukazToast('Skenovat QR nebo vložit kód; před přepsáním náhled.')">Načíst postup</button>
    </div>
  </section>"""), scena=False, skripty='<script src="../spolecne/jazyk.js"></script>'))


# ---------------------------------------------------------------- Rozcestník náčrtů
def index():
    def radek(href, text, vpravo=""):
        v = f'<span class="vpravo">{vpravo}</span>' if vpravo else ""
        return f'<a class="radek" href="{href}"><span>{text}</span>{v}{ik("dal")}</a>'

    def karta(nadpis, veta, radky, doporuceno=False):
        st = ' <span class="stitek aktivni"><span class="tecka"></span>doporučuji</span>' if doporuceno else ""
        return f'<section class="karta"><h2>{nadpis}{st}</h2><p class="slabe">{veta}</p>{"".join(radky)}</section>'

    a = karta("A · Okno do noci", "Appka se otevře rovnou na nebi s hvězdami k tahu. Jméno souhvězdí je odměna až po tahu, všechno ostatní jsou listy zespodu.", [
        radek("smer-a/tah.html", "Tah (otevření appky)"), radek("smer-a/vysledek.html", "Výsledek a Jasná noc"),
        radek("smer-a/vysledek.html?lang=ar", "Výsledek · arabsky", "RTL"), radek("smer-a/vysledek.html?lang=ja", "Výsledek · japonsky"),
        radek("smer-a/vylepseni.html", "Za světlo"), radek("smer-a/noc.html", "Dobrou noc"), radek("smer-a/mlhovina.html", "Mlhovina"),
        radek("smer-a/expozice.html", "Expozice"), radek("smer-a/menu.html", "Menu"), radek("smer-a/atlas.html", "Atlas"),
        radek("smer-a/obtiznost.html", "Obtížnost, stupeň 4: dalekohled", "64 px"), radek("smer-a/prekazky.html", "Překážky: mraky a vláček satelitů", "64 px")])
    b = karta("B · Hvězdárna", "Úvodní obrazovka s nabídkou návštěvy, atlasem a dalekohledem. Hra je vidět jako místo, kam se vracíš.", [
        radek("smer-b/uvod.html", "Úvod (otevření appky)"), radek("smer-b/tah.html", "Tah"), radek("smer-b/vysledek.html", "Výsledek a Jasná noc"),
        radek("smer-b/vysledek.html?lang=ar", "Výsledek · arabsky", "RTL"), radek("smer-b/vysledek.html?lang=ja", "Výsledek · japonsky"),
        radek("smer-b/dalekohled.html", "Dalekohled"), radek("smer-b/uvod-mlhovina.html", "Úvod s Mlhovinou"), radek("smer-b/mlhovina.html", "Mlhovina"),
        radek("smer-b/pauza.html", "Pauza"), radek("smer-b/atlas.html", "Atlas"),
        radek("smer-b/uvod-novinka.html", "Obtížnost: úvod hlásí novinku"), radek("smer-b/tah-dalekohled.html", "Obtížnost, stupeň 4: dalekohled", "64 px")])
    c = karta("C · Mapa tvé oblohy", "Otevře se rovnou na tahu jako A, ale výsledek, atlas i příští návštěva jsou na mapě skutečné oblohy nad tebou.", [
        radek("smer-c/tah.html", "Tah s minimapou (otevření appky)"), radek("smer-c/vysledek.html", "Výsledek na mapě a Jasná noc"),
        radek("smer-c/vysledek.html?lang=ar", "Výsledek · arabsky", "RTL"), radek("smer-c/vysledek.html?lang=ja", "Výsledek · japonsky"),
        radek("smer-c/mapa.html", "Mapa a atlas (Dobrou noc)"), radek("smer-c/mlhovina.html", "Mlhovina"), radek("smer-c/expozice.html", "Expozice"),
        radek("smer-c/vyvolani.html", "Ranní vyvolání"), radek("smer-c/menu.html", "Menu"),
        radek("smer-c/hledani.html", "Obtížnost, stupeň 3–4: hledání a dalekohled", "64 px"), radek("smer-c/roj.html", "Meteorický roj (bonus)")], doporuceno=True)
    s = karta("Společné · slupka sítě", "Stejná ve všech variantách, liší se jen vstup (A a C z menu, B z rohů úvodu). Další hry jsou skryté, dokud je v síti jen jedna appka.", [
        radek("spolecne/nastaveni.html", "Nastavení"), radek("spolecne/jazyk.html", "Jazyk (20)"), radek("spolecne/profil.html", "Profil a přenos")])
    zapis("index.html", f"""<!DOCTYPE html>
<html lang="cs" dir="ltr" data-vetev="studio">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Mirasky · směr (náčrty)</title>
<link rel="stylesheet" href="{DS}/tokeny.css">
<link rel="stylesheet" href="{DS}/komponenty.css">
</head>
<body>
<main class="obrazovka" data-sablona="seznam">
  <header class="hlavicka"><div><h1>Mirasky · směr</h1><p class="slabe">Náčrty na telefon 390 × 844. Praha 15. 1. 2027 ve 21:00, 8. den hraní, skutečná data hvězd. Na nebi klepni kamkoli a tok jde dál.</p></div></header>
  {c}{a}{b}{s}
</main>
</body>
</html>
""")


if __name__ == "__main__":
    smer_a(); smer_b(); smer_c(); slupka(); index()
    print("hotovo:", KOREN)
