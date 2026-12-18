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
   menu: "القائمة", svetla: "ضوء", sv: "ش,ج,ق,غ", mapa: "سماؤك" },
 ja: { _titulek: "Mirasky · 結果", nazev: "オリオン座", tier: "今夜の空", kus: "3つのうち1つ目",
   veta: "三つ星のベルトを締めた狩人。足もとのリゲルは青白く、肩のベテルギウスはオレンジ色に輝きます。",
   c1: "つないだ星", c2: "正確な線", c3: "光", dal: "大きな望遠鏡", dal2: "レベル3 · 1時間あたりの星が増える",
   jasna: "晴れた夜 ×2", jasna2: "広告 · 今日はあと3回", vice: "星座についてもっと", noc: "おやすみなさい", dale: "続ける",
   toast: "ここで約30秒の広告が流れます。見終わると光 +140。", tier1: "今夜の空 · 8つ中7つ",
   menu: "メニュー", svetla: "光", sv: "北,南,東,西", mapa: "あなたの空" }
}"""

# Toast na střední šířce v polovině u konce řádku, jako list (Smaragd 1.7 D23; B3 nález 3)
# Smaragd 1.7 D23 (čeká na Vojtovo OK): na 704–839 px modální listy a toasty v POČÁTEČNÍ půlce.
# Kdyby Vojta D23 odmítl, stačí D23 = False a znovu spustit generátor: vše zůstane v koncové půlce jako před 1.7.
D23 = True
STREDNI_TOAST = """
@media (min-width: 600px) and (max-width: 839px) {
  .toast { left: 75%; max-width: calc(50% - 2 * var(--okraj)); }
  .toast:dir(rtl) { left: 25%; }
}
""" + ("""@media (min-width: 704px) and (max-width: 839px) {
  .toast { left: 25%; }
  .toast:dir(rtl) { left: 75%; }
}
""" if D23 else "")
TEXTY_TAH = """{
 ar: { _titulek: "Mirasky · رسم", nazev: "الجبار", kus: "الجزء 1 من 3 · فوق الجنوب الشرقي", napoveda: "مرّر إصبعك بحركة واحدة من نجم إلى نجم.", menu: "القائمة", mapa: "سماؤك" },
 ja: { _titulek: "Mirasky · ひと筆", nazev: "オリオン座", kus: "3つのうち1つ目 · 南東の空", napoveda: "ひと筆で星から星へ指をすべらせて。", menu: "メニュー", mapa: "あなたの空" }
}"""
TEXTY_MAPA = """{
 ar: { _titulek: "Mirasky · خريطة", obloha: "سماؤك · 8 من 88", nadobzorem: "فوق الأفق الآن 45 كوكبة.", atlas: "الأطلس حسب المجموعات", otevrene: "مفتوحة 2 من 8", cena: "194 ضوء",
   dal: "التلسكوب · المستوى 3", tier: "فوقك الليلة", tier1: "7 من 8", pristi: "في المرة القادمة: سديم في الثور، بقعة زرقاء. نجوم جديدة بعد نحو 3 ساعات.",
   svetla: "ضوء", menu: "القائمة", sv: "ش,ج,ق,غ" },
 ja: { _titulek: "Mirasky · 地図", obloha: "あなたの空 · 88のうち8", nadobzorem: "いま地平線の上に45の星座。", atlas: "グループ別の星図", otevrene: "8のうち2が開放", cena: "光 194",
   dal: "望遠鏡 · レベル3", tier: "今夜の空", tier1: "8のうち7", pristi: "次回：おうし座の星雲、青いしみ。新しい星はおよそ3時間後。",
   svetla: "光", menu: "メニュー", sv: "北,南,東,西" }
}"""

JASNA = ('<div class="jasna"><button class="tlacitko" type="button" onclick="ukazToast(T(\'toast\', \'' + TOAST_REKLAMA + '\'))">'
         '<span data-t="jasna">Jasná noc ×2</span></button><p class="slabe" data-t="jasna2">reklama · dnes ještě 3×</p></div>')
VICE_JS = "<script>document.querySelectorAll('details.vice').forEach(function (d) { if (innerHeight >= 700) d.open = true; });</script>"

CISLICE = ('<div class="cislice"><div><b>7</b><span data-t="c1">spojeno</span></div>'
           '<div><b>×2</b><span data-t="c2">přesný tah</span></div><div><b>+140</b><span data-t="c3">světla</span></div></div>')

PRUH_TIER = '<div class="pruh"><span data-t="tier1">Dnes nad tebou · 7 z 8</span><span class="vpravo"><bdi>87 %</bdi></span><div class="stopa"><div style="width:87.5%"></div></div></div>'
STITEK_TIER = '<span class="stitek aktivni"><span class="tecka"></span><span data-t="tier">Dnes nad tebou</span></span>'


def hud(zacatek, konec):
    return f'<header class="hud"><div class="zacatek">{zacatek}</div><div class="konec">{konec}</div></header>'


SVETLO = lambda n: f'<span class="svetlo">{n} <small data-t="svetla">světla</small></span>'
MENU_A = f'<a class="tlacitko ikonove" href="menu.html" aria-label="Menu" data-t-label="menu">{ik("menu", True)}</a>'


def scena(obsah, popis="Mirasky, noční obloha"):
    return f'<main class="scena" data-sablona="hra" aria-label="{popis}">\n<canvas id="platno" aria-hidden="true"></canvas>\n{obsah}\n</main>'


HLEDANI_JS = "var b = MO.hledani(p, {}); MO.pozadi(p); MO.hledani(p, { lupa: [b[5][0] + 18, b[5][1] + 14], sipka: true });"
PAS_64 = lambda prvni, druhy: f'<nav class="pas" aria-label="Herní ovládání">{prvni}{druhy}</nav>'
DALEKOHLED_PREP = ('<div class="prepinac" role="group" aria-label="Dalekohled"><button type="button" aria-pressed="false" '
                   'onclick="var z = this.getAttribute(\'aria-pressed\') === \'true\'; this.setAttribute(\'aria-pressed\', !z); window.DAL = !z; dispatchEvent(new Event(\'resize\'));">Dalekohled</button></div>')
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
<div class="list-pozadi nad-scenou"><div class="list" role="region" aria-labelledby="nazev">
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
<div class="list-pozadi nad-scenou"><div class="list" role="region" aria-labelledby="n">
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
/* Střední (skládačka rozložená) a široká: list jako panel nejvýš 400 px, na střední celý v polovině u konce řádku,
   aby přes ohyb nešel text ani ovládání (Smaragd 1.4); scéna smí přes ohyb, HUD je v rozích. */
@media (min-width: 600px) {
  .list-pozadi { padding: var(--okraj); }
  .list-pozadi .list { max-width: 400px; border-radius: var(--zaobleni-xl); }
}
@media (min-width: 600px) and (max-width: 839px) {
  .list-pozadi { justify-content: flex-end; padding-inline-start: calc(50% + var(--okraj)); }
  /* .pas a .list-pozadi.nad-scenou (výsledek, mapa) zůstávají u konce řádku i po D23 (kritik 1.7) */
  .stred { justify-items: start; padding-inline-end: calc(50% + var(--okraj)); }
  .napoveda { inset-inline-end: calc(50% + var(--okraj)); }
  .pas { justify-content: flex-end; padding-inline-start: calc(50% + var(--okraj)); }
}
@media (min-width: 840px) { .list-pozadi.nad-scenou { justify-content: flex-end; align-items: center; } }
""" + ("""/* D23 (Smaragd 1.7): modální listy (Menu, Jak hrát) a Atlas od 704 px v počáteční půlce, pod 704 jako dřív */
@media (min-width: 704px) and (max-width: 839px) {
  .list-pozadi:not(.nad-scenou), .list-pozadi.pocatek { justify-content: flex-start; padding-inline: var(--okraj) calc(50% + var(--mezera-mrizky) / 2); }
}
""" if D23 else "") + STREDNI_TOAST + """
.list.atlas { max-height: 52dvh; }
.nahled-sceny { width: 88px; height: 64px; flex: none; display: block; border-radius: var(--zaobleni-m); background: var(--mir-nebe); }
.pas .prepinac { padding: var(--m-1); }
.pas .prepinac button { min-height: 64px; min-width: 64px; padding: 0 var(--m-5); font-size: var(--vel-m); }
.hud .zacatek.s-mapou > div { min-width: 0; }
@media (min-width: 600px) and (max-width: 839px) {
  .hud .zacatek { max-inline-size: calc(50% - var(--okraj)); }
}
.zamavat { position: absolute; z-index: 2; width: 64px; height: 64px; border: 0; background: transparent; border-radius: 50%; cursor: pointer; }
.zamavat:focus-visible { outline: 2px solid var(--hlavni); }
.system { max-width: 320px; }
.system .slabe { font-size: var(--vel-s); }
"""
MINIMAPA_JS = """
var mm = document.getElementById('minimapa'); if (mm) { var q = MO.platno(mm); MO.mapa(q, { cx: q.W / 2, cy: q.H / 2, R: q.W / 2 - 1, zvyraznit: 'Ori', svetove: ['', '', '', ''] }); }"""


def smer_c():
    d = "smer-c/"
    menu = f'<a class="tlacitko ikonove" href="menu.html" aria-label="Menu" data-t-label="menu">{ik("menu", True)}</a>'

    def hud_c(nazev, pod):
        return hud(f'<a href="mapa.html" aria-label="Tvá obloha" data-t-label="mapa"><canvas class="minimapa" id="minimapa"></canvas></a><div><h1 class="na-radek">{nazev}</h1><p class="slabe na-radek">{pod}</p></div>', menu).replace('class="zacatek"', 'class="zacatek s-mapou"', 1)

    zapis(d + "tah.html", stranka("Mirasky · C · Tah", scena(
        hud_c('<span data-t="nazev">Orion</span>', '<span data-t="kus">kousek 1 ze 3 · nad jihovýchodem</span>') +
        '\n<p class="napoveda" data-t="napoveda">Veď prst jedním tahem od hvězdy ke hvězdě.</p>'),
        kresli("MO.pozadi(p); MO.tah(p, { spojeno: 4, prst: true });" + MINIMAPA_JS, "vysledek.html"), styl=STYL_C, texty=TEXTY_TAH))

    zapis(d + "vysledek.html", stranka("Mirasky · C · Výsledek na mapě", scena(
        hud(SVETLO(354), menu) + f"""
<div class="list-pozadi nad-scenou"><div class="list nizky" role="region" aria-labelledby="nazev">
  <details class="vice"><summary><h2 id="nazev"><span data-t="nazev">Orion</span> · <span data-t="kus" class="slabe">kousek 1 ze 3</span></h2></summary>
  <p data-t="veta">{VETA}</p>
  {CISLICE}
  </details>
  {PRUH_TIER}
  <div class="tlacitka">{JASNA}<a class="tlacitko hlavni" href="mapa.html" data-t="noc">Dobrou noc</a></div>
</div></div>"""), VICE_JS + kresli("""MO.pozadi(p, { ridke: true });
var sv = T('sv', 'S,J,V,Z').split(','), m = MO.oblast(p, { max: p.W * 0.40 });
MO.mapa(p, { cx: m.cx, cy: m.cy, R: m.R, zvyraznit: 'Ori', popisky: true, jazyk: window.JAZYK, svetove: sv });"""),
        texty=TEXTY_VYSLEDEK, styl=STYL_C))

    zapis(d + "mapa.html", stranka("Mirasky · C · Mapa", scena(
        hud(SVETLO(354), menu) + f"""
<div class="list-pozadi nad-scenou"><div class="list nizky" role="region" aria-labelledby="n">
  <details class="vice"><summary><h2 id="n" data-t="obloha">Tvá obloha · 8 z 88</h2></summary>
  <p class="slabe" data-t="nadobzorem">Nad obzorem je teď 45 souhvězdí.</p>
  <a class="radek" href="atlas.html" aria-label="Atlas po skupinách, otevřené 2 z 8" data-t-label="atlas"><span data-t="atlas">Atlas po skupinách</span><span class="vpravo" data-t="otevrene">otevřené 2 z 8</span>{ik("dal")}</a>
  <a class="radek" href="vylepseni.html" aria-label="Dalekohled, úroveň 3 za 194 světla" data-t-label="dal"><span data-t="dal">Dalekohled · úroveň 3</span><span class="vpravo" data-t="cena">194 světla</span>{ik("dal")}</a>
  </details>
  <div class="pruh"><span data-t="tier">Dnes nad tebou</span><span class="vpravo" data-t="tier1">7 z 8</span><div class="stopa"><div style="width:87.5%"></div></div></div>
  <p class="slabe" style="text-align:center;margin-top:var(--m-2)" data-t="pristi">Příště: Mlhovina v Býku, modrá skvrnka. Nové hvězdy asi za 3 hodiny.</p>
</div></div>"""), kresli("""MO.pozadi(p, { ridke: true });
var m = MO.oblast(p, { max: p.W * 0.40 });
MO.mapa(p, { cx: m.cx, cy: m.cy, R: m.R, popisky: true, mlhovina: true, jazyk: window.JAZYK, svetove: T('sv', 'S,J,V,Z').split(',') });""", "mlhovina.html") + VICE_JS,
        styl=STYL_C, texty=TEXTY_MAPA))

    zapis(d + "mlhovina.html", stranka("Mirasky · C · Mlhovina", scena(
        hud_c("Plejády", "v Býku · 3 ze 6 hvězd") + """
<p class="napoveda">Hlaď prach prstem. Schovávají se pod ním mladé hvězdy.</p>
<nav class="pas" aria-label="Volba návštěvy"><a class="tlacitko jemne" href="tah.html">Jen hvězdy</a></nav>"""),
        kresli("MO.pozadi(p); MO.mlhovina(p, { nalezene: [0, 1, 2], stopa: [[.3,.4],[.36,.45],[.42,.5],[.48,.52],[.55,.5],[.5,.42],[.44,.38],[.62,.46]], prst: [.62, .46] }); MO.podText(p);" + MINIMAPA_JS, "expozice.html"), styl=STYL_C))

    zapis(d + "expozice.html", stranka("Mirasky · C · Expozice", scena(
        hud_c("Expozice", "kolem Polárky · 140°") + """
<p class="napoveda">Opiš palcem oblouk kolem Polárky, proti směru hodin. Dál se exponuje sama, nejdéle 8 hodin.</p>
<nav class="pas" aria-label="Volba návštěvy"><a class="tlacitko jemne" href="tah.html">Jen hvězdy</a></nav>"""),
        kresli("MO.pozadi(p, { ridke: true }); MO.expozice(p, { uhel: 140, cy: p.H * 0.52 });" + MINIMAPA_JS, "vyvolani.html"), styl=STYL_C))

    zapis(d + "hledani.html", stranka("Mirasky · C · Stupeň 3–4: hledání a dalekohled", scena(
        hud_c("Orion", "kousek 2 ze 3 · 2 hvězdy mimo") + """
<p class="napoveda"><b>Nové:</b> slabé hvězdy uvidíš jen dalekohledem. Klepni na něj, kruh pojede za prstem.</p>""" +
        PAS_64(DALEKOHLED_PREP, "")),
        kresli("var b = MO.hledani(p, {}); MO.pozadi(p); MO.hledani(p, { lupa: window.DAL ? [b[5][0] + 18, b[5][1] + 14] : null, sipka: true });" + MINIMAPA_JS), styl=STYL_C))

    zapis(d + "roj.html", stranka("Mirasky · C · Meteorický roj (bonus)", scena(
        hud_c("Kvadrantidy", "3. 1. · bonus 15 s · 2 z 8") + """
<p class="napoveda">Klepni na meteor, než zhasne. Létají od Pastýře, nízko na severu.</p>
<nav class="pas" aria-label="Bonus"><a class="tlacitko jemne" href="mapa.html">Přeskočit</a></nav>"""),
        kresli("MO.pozadi(p); MO.tah(p, { hotovo: true, cele: true }); MO.meteory(p, { radiant: [-60, 40], pocet: 5, zachycene: 2 });" + MINIMAPA_JS, "mapa.html"), styl=STYL_C))

    zapis(d + "vyvolani.html", stranka("Mirasky · C · Ranní vyvolání", scena(
        hud(SVETLO(469), menu) + """
<div class="list-pozadi nad-scenou"><div class="list nizky" role="region" aria-labelledby="n">
  <h2 id="n">Snímek z noci</h2>
  <p class="slabe">Polárka · 7 h 20 min · oblouk 110°</p>
  <div class="cislice"><div><b>7 h 20</b><span>expozice</span></div><div><b>0,9</b><span>kvalita oblouku</span></div><div><b>+99</b><span>světla</span></div></div>
  <div class="tlacitka"><a class="tlacitko hlavni" href="tah.html">Spojit nové hvězdy</a></div>
</div></div>"""), kresli("MO.pozadi(p, { ridke: true }); MO.expozice(p, { uhel: 110, cy: p.H * 0.32, vyvolano: true });"), styl=STYL_C))

    zapis(d + "menu.html", stranka("Mirasky · C · Menu", scena(
        hud(SVETLO(354), menu) + f"""
<div class="list-pozadi"><div class="list" role="dialog" aria-labelledby="n">
  <h2 id="n">Menu</h2>
  <a class="radek" href="mapa.html">{ik("hvezda", True)}<span style="flex:1">Tvá obloha</span><span class="vpravo">8 z 88</span>{ik("dal")}</a>
  <a class="radek" href="../spolecne/nastaveni.html">{ik("nastaveni")}<span style="flex:1">Nastavení</span>{ik("dal")}</a>
  <a class="radek" href="../spolecne/profil.html">{ik("profil", True)}<span style="flex:1">Profil</span>{ik("dal")}</a>
  <a class="radek" href="jak-hrat.html">{ik("info")}<span style="flex:1">Jak hrát</span>{ik("dal")}</a>
  <div class="tlacitka"><a class="tlacitko jemne" href="tah.html">Pokračovat</a></div>
</div></div>"""), kresli("MO.pozadi(p, { ridke: true }); MO.mapa(p, { cx: p.W / 2, cy: 64 + (p.W * 0.36), R: p.W * 0.36 });"), styl=STYL_C))


# ---------------------------------------------------------------- C · detail (fáze 3)
def smer_c_detail():
    d = "smer-c/"
    menu = f'<a class="tlacitko ikonove" href="menu.html" aria-label="Menu" data-t-label="menu">{ik("menu", True)}</a>'

    def hud_c(nazev, pod, mapa_js=True):
        return hud(f'<a href="mapa.html" aria-label="Tvá obloha" data-t-label="mapa"><canvas class="minimapa" id="minimapa"></canvas></a><div><h1 class="na-radek">{nazev}</h1><p class="slabe na-radek">{pod}</p></div>', menu).replace('class="zacatek"', 'class="zacatek s-mapou"', 1)

    def minimapa(**o):
        args = ", ".join(f"{k}: {v}" for k, v in o.items())
        return ("\nvar mm = document.getElementById('minimapa'); if (mm) { var q = MO.platno(mm); "
                f"MO.mapa(q, {{ cx: q.W / 2, cy: q.H / 2, R: q.W / 2 - 1, svetove: ['', '', '', ''], {args} }}); }}")

    def vysledek_list(nazev, kus, cisla, pruh, tlacitka, extra=""):
        return f"""
<div class="list-pozadi nad-scenou"><div class="list nizky" role="region" aria-labelledby="nazev">
  <details class="vice"><summary><h2 id="nazev">{nazev} · <span class="slabe">{kus}</span></h2></summary>
  {cisla}{extra}
  </details>
  {pruh}
  <div class="tlacitka">{tlacitka}</div>
</div></div>"""

    def cislice(a, b, c, popisy=("spojeno", "přesný tah", "světla")):
        return (f'<div class="cislice"><div><b>{a}</b><span>{popisy[0]}</span></div>'
                f'<div><b>{b}</b><span>{popisy[1]}</span></div><div><b>{c}</b><span>{popisy[2]}</span></div></div>')

    def pruh(text, vpravo, pct):
        return f'<div class="pruh"><span>{text}</span><span class="vpravo">{vpravo}</span><div class="stopa"><div style="width:{pct}%"></div></div></div>'

    dobrou = '<a class="tlacitko hlavni" href="mapa.html">Dobrou noc</a>'
    mapa_vysl = lambda extra="": kresli("MO.pozadi(p, { ridke: true }); var m = MO.oblast(p, { max: p.W * 0.40 }); MO.mapa(p, { cx: m.cx, cy: m.cy, R: m.R, zvyraznit: 'Ori', popisky: true });" + extra)

    # --- První spuštění = stupeň 1 (prázdný stav, den 1)
    zapis(d + "prvni.html", stranka("Mirasky · C · První spuštění (stupeň 1)", scena(
        hud_c("Beran", "5 ze 6 hvězd · vysoko nad jihozápadem") +
        '\n<p class="napoveda">Veď prst jedním tahem od hvězdy ke hvězdě.</p>'),
        kresli("MO.pozadi(p); MO.kus(p, { id: 'Ari', n: 5, spojeno: 0, voditko: 'cele', duch: true });" + minimapa(zvyraznit="'Ari'", hotovo="'nic'"), "prvni-vysledek.html"), styl=STYL_C))

    zapis(d + "prvni-vysledek.html", stranka("Mirasky · C · První výsledek (prázdná mapa)", scena(
        hud(SVETLO(100), menu) + vysledek_list("Beran", "5 ze 6 hvězd",
            '<p>Beran má jen pár jasných hvězd. Hamal je oranžový obr, svítí ti nad jihozápadem.</p>' + cislice(5, "×2", "+100"),
            pruh("Dnes nad tebou", "0 z 8", 0),
            dobrou.replace("mapa.html", "mapa-prvni.html"))),
        VICE_JS + kresli("MO.pozadi(p, { ridke: true }); var m = MO.oblast(p, { max: p.W * 0.40 }); MO.mapa(p, { cx: m.cx, cy: m.cy, R: m.R, zvyraznit: 'Ari', hotovo: 'nic', popisky: true });"), styl=STYL_C))

    zapis(d + "mapa-prvni.html", stranka("Mirasky · C · Mapa první den (prázdný stav)", scena(
        hud(SVETLO(100), menu) + """
<div class="list-pozadi nad-scenou"><div class="list nizky" role="region" aria-labelledby="n">
  <h2 id="n">Tvá obloha · 0 z 88</h2>
  <p class="slabe">Oranžově je dnešních 8 souhvězdí nad tebou. Beran svítí napůl.</p>
  <p class="slabe" style="text-align:center;margin-top:var(--m-2)">Příště: dokončíš Berana. Nové hvězdy asi za 3 hodiny.</p>
</div></div>"""), kresli("MO.pozadi(p, { ridke: true }); var m = MO.oblast(p, { max: p.W * 0.40 }); MO.mapa(p, { cx: m.cx, cy: m.cy, R: m.R, zvyraznit: 'Ari', hotovo: 'nic', tier: 1, popisky: true });", "druha.html"), styl=STYL_C))

    # --- Druhá návštěva: po tahu jednou souhlasy (UMP → ATT), pak se Jasná noc zapne (Vojta 18. 12., oddíl 9)
    zapis(d + "druha.html", stranka("Mirasky · C · Druhá návštěva", scena(
        hud_c("Beran", "poslední hvězda · pak Žirafa") +
        '\n<p class="napoveda">Veď prst jedním tahem od hvězdy ke hvězdě.</p>'),
        kresli("MO.pozadi(p); MO.kus(p, { id: 'Ari', n: 6, spojeno: 5, prst: true, voditko: 'cele' });" + minimapa(zvyraznit="'Ari'", hotovo="'nic'"), "souhlas-ump.html"), styl=STYL_C))

    zapis(d + "druha-vysledek.html", stranka("Mirasky · C · Druhý výsledek, Jasná noc zapnutá", scena(
        hud(SVETLO(160), menu) + vysledek_list("Beran", "hotovo",
            '<p>Beran má jen pár jasných hvězd. Hamal je oranžový obr, svítí ti nad jihozápadem.</p>' + cislice(3, "×2", "+60"),
            pruh("Dnes nad tebou", "1 z 8", 12.5), JASNA + dobrou)),
        VICE_JS + kresli("MO.pozadi(p, { ridke: true }); var m = MO.oblast(p, { max: p.W * 0.40 }); MO.mapa(p, { cx: m.cx, cy: m.cy, R: m.R, zvyraznit: 'Ari', hotovo: 'nic', popisky: true });"), styl=STYL_C))

    # --- Souhlasy: UMP → ATT, jednou při druhé návštěvě po tahu (ne při vstupu, ne při první návštěvě)
    zapis(d + "souhlas-ump.html", stranka("Mirasky · C · Souhlas s reklamou (UMP)", scena(
        hud(SVETLO(100), '') + """
<div class="stred ztmavit"><section class="karta system" aria-labelledby="n" role="dialog">
  <p class="slabe">2. návštěva, po tahu, jen jednou. Zástupce formuláře Google UMP: vzhled a texty dodává Google.</p>
  <h2 id="n">Mirasky žádá o souhlas s použitím tvých údajů</h2>
  <p>Reklama za světlo může být osobní, nebo obecná. Odmítnout jde vždy.</p>
  <div class="tlacitka">
    <a class="tlacitko" href="souhlas-att.html">Souhlasím</a>
    <a class="tlacitko" href="souhlas-att.html">Nesouhlasím</a>
    <a class="tlacitko jemne" href="#" onclick="ukazToast('Možnosti: podrobné volby účelů (formulář Google).'); return false;">Možnosti</a>
  </div>
</section></div>"""), kresli("MO.pozadi(p, { ridke: true }); var m = MO.oblast(p, { max: p.W * 0.40 }); MO.mapa(p, { cx: m.cx, cy: m.cy, R: m.R, zvyraznit: 'Ari', hotovo: 'nic', popisky: true }); MO.ztlum(p, 0.3);"), styl=STYL_C))

    zapis(d + "souhlas-att.html", stranka("Mirasky · C · Sledování na iPhonu (ATT)", scena(
        hud(SVETLO(100), '') + """
<div class="stred ztmavit"><section class="karta system" aria-labelledby="n" role="dialog">
  <p class="slabe">Jen iPhone, hned po UMP. Zástupce systémového dialogu: nadpis a tlačítka dává Apple, náš je jen druhý odstavec.</p>
  <h2 id="n">Povolit, aby Mirasky sledovala vaši aktivitu v aplikacích a na webech jiných společností?</h2>
  <p>Reklamu za světlo pak můžu vybrat podle toho, co tě zajímá. Když odmítneš, světlo dostaneš stejně.</p>
  <div class="tlacitka">
    <a class="tlacitko" href="druha-vysledek.html">Požádat aplikaci o nesledování</a>
    <a class="tlacitko" href="druha-vysledek.html">Povolit</a>
  </div>
</section></div>"""), kresli("MO.pozadi(p, { ridke: true }); var m = MO.oblast(p, { max: p.W * 0.40 }); MO.mapa(p, { cx: m.cx, cy: m.cy, R: m.R, zvyraznit: 'Ari', hotovo: 'nic', popisky: true }); MO.ztlum(p, 0.3);"), styl=STYL_C))

    # --- Reklama „jasná noc“: zhlédnuto, přeskočeno, nedostupné; offline
    zapis(d + "reklama-zhlednuto.html", stranka("Mirasky · C · Jasná noc zhlédnuta", scena(
        hud(SVETLO(494), menu) + vysledek_list("Orion", "kousek 1 ze 3", cislice(7, "×2", "+280"),
            PRUH_TIER, '<div class="jasna"><p class="stitek aktivni" style="justify-content:center"><span class="tecka"></span>Jasná noc · +140 světla navíc</p><p class="slabe">dnes ještě 2×</p></div>' + dobrou)),
        VICE_JS + mapa_vysl() + "<script>setTimeout(function () { ukazToast('Jasná noc: +140 světla navíc.'); }, 300);</script>", styl=STYL_C))

    zapis(d + "reklama-preskoceno.html", stranka("Mirasky · C · Jasná noc přeskočena", scena(
        hud(SVETLO(354), menu) + vysledek_list("Orion", "kousek 1 ze 3", CISLICE, PRUH_TIER, JASNA + dobrou)),
        VICE_JS + mapa_vysl() + "<script>setTimeout(function () { ukazToast('Reklama nedoběhla, tak světlo navíc není. Světlo z tahu máš.'); }, 300);</script>", styl=STYL_C))

    zapis(d + "reklama-nedostupna.html", stranka("Mirasky · C · Jasná noc nedostupná", scena(
        hud(SVETLO(354), menu) + vysledek_list("Orion", "kousek 1 ze 3", CISLICE, PRUH_TIER, dobrou)),
        VICE_JS + mapa_vysl() + "<script>setTimeout(function () { ukazToast('Reklama se teď nenačetla. Světlo z tahu máš.'); }, 300);</script>", styl=STYL_C))

    zapis(d + "offline.html", stranka("Mirasky · C · Výsledek offline", scena(
        hud(SVETLO(354), menu) + vysledek_list("Orion", "kousek 1 ze 3", CISLICE, PRUH_TIER, dobrou)),
        VICE_JS + mapa_vysl(), styl=STYL_C))

    # --- Pauza: skrytí appky během tahu a návrat
    zapis(d + "pauza.html", stranka("Mirasky · C · Návrat po skrytí", scena(
        hud_c("Orion", "kousek 1 ze 3 · nad jihovýchodem") +
        '\n<p class="napoveda">Pokračuj od Bellatrix.</p>'),
        kresli("MO.pozadi(p); var b = MO.tah(p, { spojeno: 5 }); var c = p.c; c.strokeStyle = MO.B.limetka; c.lineWidth = 1.5; c.beginPath(); c.arc(b[4][0], b[4][1], 28, 0, 7); c.stroke();" + MINIMAPA_JS, "vysledek.html"), styl=STYL_C))

    # --- Načítání a chyba
    zapis(d + "nacitani.html", stranka("Mirasky · C · Načítání (studený start)", scena(
        hud('<canvas class="minimapa" id="minimapa" aria-hidden="true"></canvas><div style="width:120px"><span class="kostra nadpis"></span><span class="kostra kratka"></span></div>', menu).replace('class="zacatek"', 'class="zacatek s-mapou"', 1) +
        '\n<p class="sr" role="status">Načítám oblohu</p>'),
        kresli("MO.pozadi(p); var mm = document.getElementById('minimapa'), q = MO.platno(mm); q.c.strokeStyle = MO.B.linka; q.c.beginPath(); q.c.arc(q.W / 2, q.H / 2, q.W / 2 - 1, 0, 7); q.c.stroke();", "tah.html"), styl=STYL_C))

    zapis(d + "chyba.html", stranka("Mirasky · C · Chyba načtení postupu", scena(
        hud(SVETLO(340), '') + f"""
<div class="stred ztmavit"><section class="karta" data-sablona="stav" aria-labelledby="n">
  <div class="prazdne" style="padding:var(--m-4) var(--m-2)">
    <svg class="ikona" aria-hidden="true"><use href="{DS}/ikony.svg#pozor"/></svg>
    <b id="n">Poslední návštěva se neuložila</b>
    Uložený postup byl poškozený, tak jsem načetla zálohu z 7:12. Chybí jen 7 hvězd Orionu, přibudou znovu.
    <a class="tlacitko hlavni" href="tah.html">Pokračovat</a>
  </div>
</section></div>"""), kresli("MO.pozadi(p); MO.ztlum(p, 0.2);"), styl=STYL_C))

    # --- Atlas na mapě (tiery) a hodně dat
    tiery = [("Dnes nad tebou", "7 z 8", 87.5, ""), ("Zvěrokruh", "1 z 9", 11, ""),
             ("Kolem tvého pólu", "zavřené", 0, "200 světla · 5 z předchozí skupiny · máš 1"), ("Tvá obloha: další měsíce", "zavřené", 0, "350 světla · 5 z předchozí skupiny"),
             ("Tvá obloha: celý rok", "zavřené", 0, "550 světla · 5 z předchozí skupiny"), ("Drobná na tvé obloze", "zavřené", 0, "800 světla · 5 z předchozí skupiny"),
             ("Druhá polokoule: velká", "zavřené", 0, "1 100 světla · 5 z předchozí skupiny"), ("Druhá polokoule: drobná", "zavřené", 0, "1 500 světla · 5 z předchozí skupiny")]
    radky = []
    for i, (n, v, pct, pod) in enumerate(tiery, 1):
        podt = f'<br><span class="slabe">{pod}</span>' if pod else ""
        radky.append(f'<a class="radek" href="atlas.html?tier={i}" data-tier="{i}"><span style="flex:1">{n}{podt}</span><span class="vpravo">{v}</span>{ik("dal")}</a>')
    zapis(d + "atlas.html", stranka("Mirasky · C · Mapa a atlas (skupiny)", scena(
        hud(SVETLO(354), menu) + f"""
<div class="list-pozadi nad-scenou pocatek"><div class="list atlas" role="region" aria-labelledby="n">
  <header class="hlavicka-pod" style="padding:0"><a class="tlacitko ikonove" href="mapa.html" aria-label="Zpět na mapu">{ik("zpet")}</a><h2 id="n" style="margin:0">Atlas · 8 z 88</h2></header>
  <p class="slabe">Tvá obloha z 50° severní šířky. Klepnutím ukážeš skupinu na mapě.</p>
  <section>{''.join(radky)}</section>
  <h3 class="oddil" id="roje">Roje</h3>
  <div class="radek"><span>Kvadrantidy 2027</span><span class="vpravo">2 z 8</span></div>
</div></div>"""), kresli("""MO.pozadi(p, { ridke: true });
var t = +(new URLSearchParams(location.search).get('tier') || 2), m = MO.oblast(p, { max: p.W * 0.40 });
document.querySelectorAll('[data-tier]').forEach(function (a) { if (+a.getAttribute('data-tier') === t) a.setAttribute('aria-current', 'true'); });
MO.mapa(p, { cx: m.cx, cy: m.cy, R: m.R, tier: t, popisky: true });"""), styl=STYL_C))

    zapis(d + "mapa-88.html", stranka("Mirasky · C · Mapa, celý atlas (hodně dat)", scena(
        hud(SVETLO("48 210"), menu) + f"""
<div class="list-pozadi nad-scenou"><div class="list nizky" role="region" aria-labelledby="n">
  <details class="vice"><summary><h2 id="n">Tvá obloha · 88 z 88</h2></summary>
  <p class="slabe">Nad obzorem je teď 45 souhvězdí, všech 88 máš v atlasu. Popisky, které by se překryly, ukáže klepnutí.</p>
  <a class="radek" href="atlas.html" aria-label="Atlas po skupinách, otevřené 8 z 8"><span>Atlas po skupinách</span><span class="vpravo">otevřené 8 z 8</span>{ik("dal")}</a>
  <a class="radek" href="atlas.html#roje" aria-label="Roje, 14 z 16"><span>Roje</span><span class="vpravo">14 z 16</span>{ik("dal")}</a>
  </details>
  {pruh("Celý atlas", "88 z 88", 100)}
  <p class="slabe" style="text-align:center;margin-top:var(--m-2)">Nový cíl: druhý atlas, Messierův katalog · 0 z 110. Příště M42 v Orionu.</p>
</div></div>"""), VICE_JS + kresli("MO.pozadi(p, { ridke: true }); var m = MO.oblast(p, { max: p.W * 0.40 }); MO.mapa(p, { cx: m.cx, cy: m.cy, R: m.R, hotovo: 'vse', popisky: true });"), styl=STYL_C))

    # --- Za světlo (dalekohled a tiery)
    zapis(d + "vylepseni.html", stranka("Mirasky · C · Za světlo", scena(
        hud(SVETLO(354), menu) + """
<div class="list-pozadi nad-scenou"><div class="list" role="region" aria-labelledby="n">
  <h2 id="n">Za světlo</h2>
  <p class="slabe">Máš 354 světla.</p>
  <div class="radek"><span>Větší dalekohled · úroveň 3<br><span class="slabe">1,25 hvězdy za hodinu místo 1</span></span><button class="tlacitko" type="button" onclick="ukazToast('Koupeno. Zbývá 160 světla.')">Koupit · 194</button></div>
  <div class="radek"><span>Kolem tvého pólu<br><span class="slabe">7 souhvězdí · 200 světla · 5 z předchozí skupiny · máš 1</span></span><button class="tlacitko" type="button" disabled>200</button></div>
  <div class="radek"><span>Montáž dalekohledu<br><span class="slabe">koupeno 4. den · otevírá Expozici</span></span></div>
  <div class="tlacitka"><a class="tlacitko jemne" href="mapa.html">Zavřít</a></div>
</div></div>"""), kresli("MO.pozadi(p, { ridke: true }); var m = MO.oblast(p, { max: p.W * 0.40 }); MO.mapa(p, { cx: m.cx, cy: m.cy, R: m.R, popisky: true });"), styl=STYL_C))

    # --- Jak hrát
    zapis(d + "jak-hrat.html", stranka("Mirasky · C · Jak hrát", scena(
        hud(SVETLO(354), menu) + """
<div class="list-pozadi"><div class="list" role="dialog" aria-labelledby="n">
  <h2 id="n">Jak hrát</h2>
  <div class="radek"><canvas class="nahled-sceny" id="j1" aria-hidden="true"></canvas><span>Spoj hvězdy jedním tahem.</span></div>
  <div class="radek"><canvas class="nahled-sceny" id="j2" aria-hidden="true"></canvas><span>Hlaď prach, najdeš mladé hvězdy.</span></div>
  <div class="radek"><canvas class="nahled-sceny" id="j3" aria-hidden="true"></canvas><span>Opiš oblouk kolem Polárky.</span></div>
  <div class="radek"><canvas class="nahled-sceny" id="j4" aria-hidden="true"></canvas><span>Klepni na meteor, než zhasne.</span></div>
  <p class="slabe">Hvězdy přibývají, i když nehraješ. Prohrát nejde.</p>
  <div class="tlacitka"><a class="tlacitko jemne" href="tah.html">Zpět ke hvězdám</a></div>
</div></div>"""), kresli("""MO.pozadi(p, { ridke: true });
function mini(id, f) { var q = MO.platno(document.getElementById(id)); MO.pozadi(q); f(q); }
mini('j1', function (q) { MO.tah(q, { spojeno: 4, prst: true, box: { x: 8, y: 6, w: q.W - 16, h: q.H - 12 } }); });
mini('j2', function (q) { MO.mlhovina(q, { nalezene: [0, 1], stopa: [[.3,.4],[.4,.5],[.5,.5]] }); });
mini('j3', function (q) { MO.expozice(q, { uhel: 120, cy: q.H * 0.5, R: q.H * 0.36 }); });
mini('j4', function (q) { MO.meteory(q, { radiant: [-30, -20], pocet: 3, zachycene: 1 }); });"""), styl=STYL_C))

    # --- Křivka obtížnosti: stupně 2, 3 a 5 (1 = prvni.html, 4 = hledani.html)
    zapis(d + "stupen-2.html", stranka("Mirasky · C · Stupeň 2: bez vodítka", scena(
        hud_c("Orion", "kousek 1 ze 3 · nad jihovýchodem") +
        '\n<p class="napoveda"><b>Nové:</b> čárkovaně je jen cesta k další hvězdě.</p>'),
        kresli("MO.pozadi(p); MO.tah(p, { spojeno: 3, prst: true, voditko: 'usek' });" + MINIMAPA_JS, "prekazka-letadlo.html"), styl=STYL_C))

    zapis(d + "stupen-3.html", stranka("Mirasky · C · Stupeň 3: větší nebe", scena(
        hud_c("Orion", "kousek 2 ze 3 · 2 hvězdy mimo") +
        '\n<p class="napoveda"><b>Nové:</b> souhvězdí je větší než displej. Posuň nebe prstem z prázdného místa, nebo dvakrát klepni.</p>' +
        PAS_64('<button class="tlacitko" type="button" onclick="ukazToast(\'Nebe se posune ke zbytku souhvězdí.\')">' + ik("hledat") + 'Kde jsou?</button>', "")),
        kresli("MO.pozadi(p); MO.hledani(p, { slaba: -1, sipka: true });" + minimapa(zvyraznit="'Ori'", vyrez="['Ori', 0.34, 0.5, 0.1]"), "prekazka-satelity.html"), styl=STYL_C))

    zapis(d + "stupen-5.html", stranka("Mirasky · C · Stupeň 5: tmavé nebe a mlha", scena(
        hud_c("Malý lev", "3 slabé hvězdy · nízko nad severovýchodem") +
        '\n<p class="napoveda"><b>Nové:</b> opar u obzoru. Slabé hvězdy ukáže dalekohled.</p>' +
        PAS_64(DALEKOHLED_PREP, "")),
        kresli("var b = MO.kus(p, { id: 'LMi', spojeno: 1 }); MO.pozadi(p); MO.mlha(p); MO.kus(p, { id: 'LMi', spojeno: 1, voditko: 'usek', mezMag: 3.5, lupa: window.DAL ? [b[1][0] + 14, b[1][1] - 10] : null });" +
               minimapa(zvyraznit="'LMi'"), "vysledek.html"), styl=STYL_C))

    # --- Překážky (nejvýš 1 na návštěvu)
    zapis(d + "prekazka-letadlo.html", stranka("Mirasky · C · Překážka: letadlo (stupeň 2)", scena(
        hud_c("Orion", "kousek 1 ze 3 · nad jihovýchodem") +
        '\n<p class="napoveda"><b>Nové:</b> letadla. Tah je nechytá a hvězdy zůstanou na místě.</p>'),
        kresli("MO.pozadi(p); var b = MO.tah(p, { spojeno: 3, prst: true, voditko: 'usek' }); MO.letadlo(p, { x: b[3][0] + 30, y: b[3][1] - 12, dx: -1, dy: 0.2 });" + MINIMAPA_JS, "stupen-3.html"), styl=STYL_C))

    zapis(d + "prekazka-satelity.html", stranka("Mirasky · C · Překážka: vláček satelitů (stupeň 3)", scena(
        hud_c("Orion", "18:40 · hodinu po soumraku") +
        '\n<p class="napoveda"><b>Nové:</b> vláček satelitů. Tah chytá jen hvězdy souhvězdí.</p>'),
        kresli("MO.pozadi(p); MO.tah(p, { spojeno: 2, prst: true, voditko: 'usek' }); MO.prekazky(p, { vlacek: [p.W * 0.02, p.H * 0.44, p.W * 0.98, p.H * 0.62] });" + MINIMAPA_JS, "hledani.html"), styl=STYL_C))

    zapis(d + "prekazka-mraky.html", stranka("Mirasky · C · Překážka: oblačnost (stupeň 4)", scena(
        hud_c("Orion", "kousek 2 ze 3 · polojasno") +
        '\n<p class="napoveda"><b>Nové:</b> mraky. Za pár sekund odplují, zakrytou hvězdu tah chytí i tak.</p>' +
        PAS_64(DALEKOHLED_PREP, "")),
        kresli("MO.pozadi(p); MO.tah(p, { spojeno: 3, voditko: 'usek' }); MO.prekazky(p, { mraky: [0.35, 0.36] });" + MINIMAPA_JS, "stupen-5.html"), styl=STYL_C))

    zapis(d + "santa.html", stranka("Mirasky · C · Santa (20.–26. 12., po tahu)", scena(
        hud(SVETLO(354), menu) + vysledek_list("Orion", "kousek 1 ze 3", CISLICE, PRUH_TIER, JASNA + dobrou) +
        '\n<button class="zamavat" id="santa" type="button" aria-label="Santa se soby, zamávat" onclick="ukazToast(\'Santa zamával zpátky. +25 světla.\')"></button>'),
        VICE_JS + kresli("""MO.pozadi(p, { ridke: true }); var m = MO.oblast(p, { max: p.W * 0.40 });
MO.mapa(p, { cx: m.cx, cy: m.cy, R: m.R, zvyraznit: 'Ori', popisky: true });
var sx = m.cx + m.R * 0.3, sy = Math.max(p.H / 3 + 60, m.cy + m.R * 0.55);
MO.santa(p, { x: sx, y: sy, s: 0.9 }); var bt = document.getElementById('santa'); bt.style.left = (sx - 4) + 'px'; bt.style.top = (sy - 60) + 'px';"""), styl=STYL_C))


# ---------------------------------------------------------------- Slupka sítě (společná)
# Na střední (600–839) obsah ve dvou sloupcích .mrizka, hlavička v prvním: přes střed okna (ohyb) nic (Smaragd 1.4, B3 nález 1)
STYL_SLUPKA = """
@media (min-width: 600px) and (max-width: 839px) {
  .obrazovka > .hlavicka-pod, .obrazovka > .uvod-vlevo { max-inline-size: calc((100% - var(--mezera-mrizky)) / 2); }
}
.mrizka > div > .karta:last-child, .mrizka > div > .karta { margin-bottom: var(--mezera-mrizky); }
""" + STREDNI_TOAST
JAZYKY = [("cs", "Čeština"), ("en", "English"), ("zh-Hans", "简体中文"), ("zh-Hant", "繁體中文"), ("es", "Español"), ("pt-BR", "Português (Brasil)"),
          ("fr", "Français"), ("de", "Deutsch"), ("ja", "日本語"), ("ko", "한국어"), ("ru", "Русский"), ("it", "Italiano"), ("tr", "Türkçe"),
          ("ar", "العربية"), ("hi", "हिन्दी"), ("id", "Bahasa Indonesia"), ("th", "ไทย"), ("vi", "Tiếng Việt"), ("pl", "Polski"), ("nl", "Nederlands")]


def slupka():
    zpet = f'<a class="tlacitko ikonove" href="javascript:history.back()" aria-label="Zpět">{ik("zpet")}</a>'
    obal = lambda sablona, obsah: f'<main class="obrazovka" data-sablona="{sablona}" style="height:100%;overflow:auto">{obsah}</main>'
    zapis("spolecne/nastaveni.html", stranka("Mirasky · Nastavení", obal("formular", f"""
  <header class="hlavicka-pod">{zpet}<h1>Nastavení</h1></header>
  <div class="mrizka"><div>
  <section class="karta">
    <label class="spinac">Zvuky<input type="checkbox" checked></label>
    <label class="spinac">Hudba<input type="checkbox" checked></label>
    <label class="spinac">Vibrace<input type="checkbox" checked></label>
    <label class="spinac">Omezit pohyb<input type="checkbox"></label>
  </section>
  <section class="karta">
    <div class="radek" style="display:block"><span>Tvoje obloha</span>
      <div class="prepinac" role="group" aria-label="Tvoje obloha" style="margin-top:var(--m-2)"><button aria-pressed="true">Sever</button><button aria-pressed="false">Rovník</button><button aria-pressed="false">Jih</button></div>
      <p class="slabe">Podle časového pásma telefonu: 50° severní šířky. Polohu nepotřebuju.</p></div>
  </section>
  </div><div>
  <section class="karta">
    <a class="radek" href="jazyk.html"><span>Jazyk</span><span class="vpravo">Čeština</span>{ik("dal")}</a>
    <a class="radek" href="#" onclick="ukazToast('Otevře formulář souhlasu Google (jen v appce).'); return false;"><span>Soukromí a reklama</span>{ik("dal")}</a>
    <a class="radek" href="#" onclick="ukazToast('Titulky: data hvězd, čar a jmen s licencemi.'); return false;"><span>Titulky a licence</span>{ik("dal")}</a>
  </section>
  </div></div>"""), scena=False, styl=STYL_SLUPKA, skripty='<script src="../spolecne/jazyk.js"></script>'))

    radky = []
    for kod, jm in JAZYKY:
        dirr = ' dir="rtl"' if kod == "ar" else ""
        vpravo = f'<span class="vpravo">{ik("hotovo")}</span>' if kod == "cs" else ""
        radky.append(f'<a class="radek" href="#" aria-current="{"true" if kod == "cs" else "false"}"><span lang="{kod}"{dirr}>{jm}</span>{vpravo}</a>')
    zapis("spolecne/jazyk.html", stranka("Mirasky · Jazyk", obal("seznam", f"""
  <header class="hlavicka-pod">{zpet}<h1>Jazyk</h1><span class="slabe">20</span></header>
  <div class="mrizka"><section class="karta">{''.join(radky[:10])}</section><section class="karta">{''.join(radky[10:])}</section></div>"""), scena=False, styl=STYL_SLUPKA, skripty='<script src="../spolecne/jazyk.js"></script>'))

    zapis("spolecne/profil.html", stranka("Mirasky · Profil", obal("detail", f"""
  <header class="hlavicka-pod">{zpet}<h1>Profil</h1></header>
  <div class="mrizka"><div>
  <section class="karta" style="text-align:center">
    <div style="width:72px;height:72px;margin:0 auto var(--m-3);border-radius:50%;background:var(--plocha-2);display:grid;place-items:center;color:var(--hlavni)"><svg class="ikona" style="width:36px;height:36px" aria-hidden="true"><use href="../spolecne/ikony-navrh.svg#hvezda"/></svg></div>
    <h2>Noční pozorovatel 4821</h2>
    <p class="slabe">Stejný profil mají všechny naše hry na tomhle telefonu.</p>
  </section>
  <h2 class="oddil">Jiný telefon</h2>
  <section class="karta">
    <p>Postup přeneseš kódem nebo QR, i mezi Androidem a iPhonem. Nic se neposílá na server.</p>
    <div class="tlacitka" style="display:flex;flex-direction:column;gap:var(--m-2);margin-top:var(--m-3)">
      <button class="tlacitko hlavni" type="button" onclick="ukazToast('Ukáže QR a Sdílet kód.')">Přenést na jiný telefon</button>
      <button class="tlacitko" type="button" onclick="ukazToast('Skenovat QR nebo vložit kód; před přepsáním náhled.')">Načíst postup</button>
    </div>
  </section>
  </div><div>
  <section class="karta">
    <a class="radek" href="#" aria-label="Přezdívka, Noční pozorovatel 4821, upravit"><span>Přezdívka</span><span class="vpravo na-radek">Noční pozorovatel 4821</span>{ik("dal")}</a>
    <a class="radek" href="#"><span>Obrázek</span><span class="vpravo">1 z 12</span>{ik("dal")}</a>
  </section>
  </div></div>"""), scena=False, styl=STYL_SLUPKA, skripty='<script src="../spolecne/jazyk.js"></script>'))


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
    R = lambda h, t, v="": radek("smer-c/" + h, t, v)
    c = "".join([
        karta("C · Návštěva", "Vybraný směr (B2, 18. 12.). Otevře se rovnou na tahu, výsledek je na mapě skutečné oblohy nad tebou.", [
            R("prvni.html", "První spuštění, stupeň 1", "den 1"), R("prvni-vysledek.html", "První výsledek, prázdná mapa"), R("mapa-prvni.html", "Mapa první den", "prázdný"), R("druha.html", "Druhá návštěva (pak souhlasy)"), R("druha-vysledek.html", "Druhý výsledek, Jasná noc zapnutá"),
            R("tah.html", "Tah s minimapou"), R("tah.html?lang=ar", "Tah · arabsky", "RTL"), R("tah.html?lang=ja", "Tah · japonsky"),
            R("vysledek.html", "Výsledek na mapě"), R("vysledek.html?lang=ar", "Výsledek · arabsky", "RTL"), R("vysledek.html?lang=ja", "Výsledek · japonsky"),
            R("mapa.html", "Mapa jako domov (Dobrou noc)"), R("mapa.html?lang=ar", "Mapa · arabsky", "RTL"), R("mapa.html?lang=ja", "Mapa · japonsky"),
            R("vylepseni.html", "Za světlo")], doporuceno=False),
        karta("C · Mechaniky a bonus", "Stejná scéna s minimapou. Roj je ve v1 v malé podobě, 15 s, dá se přeskočit.", [
            R("mlhovina.html", "Mlhovina"), R("expozice.html", "Expozice"), R("vyvolani.html", "Ranní vyvolání"), R("roj.html", "Meteorický roj", "15 s")]),
        karta("C · Obtížnost a překážky", "Stupně přicházejí s tiery, nejvýš 1 překážka na návštěvu, tah nejvýš 30 s.", [
            R("prvni.html", "Stupeň 1 · Jasná noc"), R("stupen-2.html", "Stupeň 2 · Bez vodítka"), R("stupen-3.html", "Stupeň 3 · Větší nebe", "64 px"),
            R("hledani.html", "Stupeň 4 · Dalekohled", "64 px"), R("stupen-5.html", "Stupeň 5 · Tmavé nebe + mlha", "64 px"),
            R("prekazka-letadlo.html", "Letadlo"), R("prekazka-satelity.html", "Vláček satelitů"), R("prekazka-mraky.html", "Oblačnost", "64 px"),
            R("santa.html", "Santa, jen 20.–26. 12. po tahu")]),
        karta("C · Menu, atlas a slupka", "Menu je list zespodu. Nastavení, Jazyk a Profil jsou slupka sítě.", [
            R("menu.html", "Menu"), R("atlas.html", "Mapa a atlas · skupiny"), R("mapa-88.html", "Celý atlas 88 z 88", "hodně dat"), R("jak-hrat.html", "Jak hrát"),
            radek("spolecne/nastaveni.html", "Nastavení"), radek("spolecne/jazyk.html", "Jazyk (20)"), radek("spolecne/profil.html", "Profil a přenos")]),
        karta("C · Reklama, souhlasy a stavy", "Souhlas se ptá jednou, při druhé návštěvě po tahu. První návštěva je bez reklamy i dialogů.", [
            R("souhlas-ump.html", "Souhlas s reklamou (UMP)"), R("souhlas-att.html", "Sledování na iPhonu (ATT)"),
            R("reklama-zhlednuto.html", "Jasná noc · zhlédnuto"), R("reklama-preskoceno.html", "Jasná noc · přeskočeno"), R("reklama-nedostupna.html", "Jasná noc · nedostupná"),
            R("offline.html", "Výsledek offline"), R("pauza.html", "Návrat po skrytí appky"), R("nacitani.html", "Načítání"), R("chyba.html", "Chyba načtení postupu")]),
    ])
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
  <header class="hlavicka"><div><h1>Mirasky · směr C, detail</h1><p class="slabe">Náčrty fáze 3. Praha 15. 1. 2027 ve 21:00, 8. den hraní, skutečná data hvězd. Na nebi klepni kamkoli a tok jde dál. Popis všech obrazovek je v DETAIL.md.</p></div></header>
  {c}
  <details class="karta"><summary>Archiv B2: varianty A a B</summary>{a}{b}</details>
</main>
</body>
</html>
""")


if __name__ == "__main__":
    smer_a(); smer_b(); smer_c(); smer_c_detail(); slupka(); index()
    print("hotovo:", KOREN)
