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
   menu: "القائمة", svetla: "ضوء", sv: "ش,ج,ق,غ", mapa: "سماؤك", karta: "بطاقة الكوكبة" },
 ja: { _titulek: "Mirasky · 結果", nazev: "オリオン座", tier: "今夜の空", kus: "3つのうち1つ目",
   veta: "三つ星のベルトを締めた狩人。足もとのリゲルは青白く、肩のベテルギウスはオレンジ色に輝きます。",
   c1: "つないだ星", c2: "正確な線", c3: "光", dal: "大きな望遠鏡", dal2: "レベル3 · 1時間あたりの星が増える",
   jasna: "晴れた夜 ×2", jasna2: "広告 · 今日はあと3回", vice: "星座についてもっと", noc: "おやすみなさい", dale: "続ける",
   toast: "ここで約30秒の広告が流れます。見終わると光 +140。", tier1: "今夜の空 · 8つ中7つ",
   menu: "メニュー", svetla: "光", sv: "北,南,東,西", mapa: "あなたの空", karta: "星座カード" }
}"""

# Toast podle hry (Smaragd 2.0, kontrola skla 18. 12.); D23 schválena ve Smaragdu 1.7, přepínač už není potřeba.
STREDNI_TOAST = """
/* Toast: na 600–839 px v počáteční půlce u okraje, při modálním listu v počáteční půlce (704–839) v koncové;
   od 840 px vedle otevřeného bočního listu, jinak uprostřed jako v DS. */
@media (max-width: 599px) {
  body:has(.list-pozadi:not([hidden])) .toast { bottom: auto; top: calc(env(safe-area-inset-top) + 76px); }
}
@media (min-width: 600px) and (max-width: 839px) {
  .toast { left: auto; inset-inline-start: var(--okraj); max-width: calc(50% - var(--okraj) - var(--mezera-mrizky) / 2); transform: translateY(12px); }
  .toast.videt { transform: none; }
}
@media (min-width: 704px) and (max-width: 839px) {
  body:has(.list-pozadi:not(.nad-scenou):not([hidden]), .list-pozadi.pocatek:not([hidden])) .toast { inset-inline-start: calc(50% + var(--mezera-mrizky) / 2); }
}
@media (min-width: 840px) {
  body:has(.list-pozadi:not([hidden])) .toast { left: auto; inset-inline-start: var(--okraj); transform: translateY(12px); max-width: min(36rem, calc(100% - 424px - 2 * var(--okraj))); }
  body:has(.list-pozadi:not(.nad-scenou):not([hidden])) .toast { inset-inline-start: calc(424px + var(--okraj)); }
  body:has(.list-pozadi:not([hidden])) .toast.videt { transform: none; }
}
"""
TEXTY_TAH = """{
 ar: { _titulek: "Mirasky · رسم", nazev: "الجبار", kus: "الجزء 1 من 3 · فوق الجنوب الشرقي", napoveda: "مرّر إصبعك بحركة واحدة من نجم إلى نجم.", menu: "القائمة", mapa: "سماؤك" },
 ja: { _titulek: "Mirasky · ひと筆", nazev: "オリオン座", kus: "3つのうち1つ目 · 南東の空", napoveda: "ひと筆で星から星へ指をすべらせて。", menu: "メニュー", mapa: "あなたの空" }
}"""
TEXTY_MAPA = """{
 ar: { _titulek: "Mirasky · خريطة", obloha: "سماؤك · 8 من 88", nadobzorem: "فوق الأفق الآن 45 كوكبة.", atlas: "الأطلس حسب المجموعات", otevrene: "مفتوحة 2 من 8", cena: "194 ضوء",
   dal: "التلسكوب · المستوى 3", tier: "فوقك الليلة", tier1: "7 من 8", pristi: "في المرة القادمة: سديم في الثور، بقعة زرقاء. الجزء التالي في 21:45.",
   svetla: "ضوء", menu: "القائمة", sv: "ش,ج,ق,غ" },
 ja: { _titulek: "Mirasky · 地図", obloha: "あなたの空 · 88のうち8", nadobzorem: "いま地平線の上に45の星座。", atlas: "グループ別の星図", otevrene: "8のうち2が開放", cena: "光 194",
   dal: "望遠鏡 · レベル3", tier: "今夜の空", tier1: "8のうち7", pristi: "次回：おうし座の星雲、青いしみ。次のかけらは21:45。",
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
/* Smaragd 2.0 Sklo, stejně jako hra.css: modální listy podle DS (sklo, rohy 32/28, odsazení 8/12, D23 od 704,
   od 840 boční list); jen na 600–703 drží hra modální list v půlce. O-mirasky-5: list nad scénou v koncové půlce,
   atlas (.pocatek) od 704 v počáteční, od 840 boční list u konce řádku. */
@media (min-width: 600px) and (max-width: 839px) {
  .list-pozadi.nad-scenou { justify-content: flex-end; padding: 0 8px calc(8px + env(safe-area-inset-bottom)) calc(50% + var(--mezera-mrizky) / 2); }
  .list-pozadi.nad-scenou:dir(rtl) { padding: 0 calc(50% + var(--mezera-mrizky) / 2) calc(8px + env(safe-area-inset-bottom)) 8px; }
  .list-pozadi.nad-scenou .list { border-radius: 32px; }
  .stred { justify-items: start; padding-inline-end: calc(50% + var(--okraj)); }
  .napoveda { inset-inline-end: calc(50% + var(--okraj)); }
  .pas { justify-content: flex-end; padding-inline-start: calc(50% + var(--okraj)); }
}
@media (min-width: 600px) and (max-width: 703px) {
  .list-pozadi:not(.nad-scenou) { justify-content: flex-end; padding-inline-start: calc(50% + var(--mezera-mrizky) / 2); }
}
@media (min-width: 704px) and (max-width: 839px) {
  .list-pozadi.nad-scenou.pocatek { justify-content: flex-start; padding-inline: 8px calc(50% + var(--mezera-mrizky) / 2); }
}
@media (min-width: 840px) {
  .list-pozadi.nad-scenou { justify-content: flex-end; }
  .list-pozadi.nad-scenou .list { animation-name: list-z-boku-rtl; }
  .list-pozadi.nad-scenou .list:dir(rtl) { animation-name: list-z-boku; }
}
""" + STREDNI_TOAST + """
.list.atlas { max-height: 52dvh; }
@media (min-width: 840px) { .list.atlas { max-height: none; } }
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
  <a class="radek" href="karta.html"><span data-t="karta">Karta souhvězdí</span>{ik("dal")}</a>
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
  <p class="slabe" style="text-align:center;margin-top:var(--m-2)" data-t="pristi">Příště: Mlhovina v Býku, modrá skvrnka. Další kousek ve 21:45.</p>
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
        hud_c("Beran", "celé souhvězdí, 6 hvězd · vysoko nad jihozápadem") +
        '\n<p class="napoveda">Veď prst jedním tahem od hvězdy ke hvězdě.</p>'),
        kresli("MO.pozadi(p); MO.kus(p, { id: 'Ari', n: 6, spojeno: 0, voditko: 'cele', duch: true });" + minimapa(zvyraznit="'Ari'", hotovo="'nic'"), "prvni-vysledek.html"), styl=STYL_C))

    zapis(d + "prvni-vysledek.html", stranka("Mirasky · C · První výsledek (celý Beran)", scena(
        hud(SVETLO(100), menu) + vysledek_list("Beran", "celý",
            '<p>Beran má jen pár jasných hvězd. Hamal je oranžový obr, svítí ti nad jihozápadem.</p>' + cislice(6, "×2", "+120"),
            pruh("Dnes nad tebou", "1 z 8", 12.5),
            dobrou.replace("mapa.html", "notifikace.html"))),
        VICE_JS + kresli("MO.pozadi(p, { ridke: true }); var m = MO.oblast(p, { max: p.W * 0.40 }); MO.mapa(p, { cx: m.cx, cy: m.cy, R: m.R, zvyraznit: 'Ari', hotovo: 'nic', popisky: true });"), styl=STYL_C))

    zapis(d + "mapa-prvni.html", stranka("Mirasky · C · Mapa první den", scena(
        hud(SVETLO(100), menu) + """
<div class="list-pozadi nad-scenou"><div class="list nizky" role="region" aria-labelledby="n">
  <h2 id="n">Tvá obloha · 1 z 88</h2>
  <p class="slabe">Beran je celý. Oranžově je dalších 7 souhvězdí nad tebou, klepnutím si jedno vybereš.</p>
  <p class="slabe" style="text-align:center;margin-top:var(--m-2)">Další: Býk. Kousek ve 21:45.</p>
</div></div>"""), kresli("MO.pozadi(p, { ridke: true }); var m = MO.oblast(p, { max: p.W * 0.40 }); MO.mapa(p, { cx: m.cx, cy: m.cy, R: m.R, zvyraznit: 'Tau', hotovo: 'nic', tier: 1, popisky: true });", "druha.html"), styl=STYL_C))

    # --- Druhá návštěva: po tahu jednou souhlasy (UMP → ATT), pak se Jasná noc zapne (Vojta 18. 12., oddíl 9)
    zapis(d + "druha.html", stranka("Mirasky · C · Druhá návštěva", scena(
        hud_c("Býk", "kousek 1 ze 3 · vysoko nad jihem") +
        '\n<p class="napoveda">Veď prst jedním tahem od hvězdy ke hvězdě.</p>'),
        kresli("MO.pozadi(p); MO.kus(p, { id: 'Tau', n: 4, spojeno: 3, prst: true, voditko: 'cele' });" + minimapa(zvyraznit="'Tau'", hotovo="'nic'"), "souhlas-ump.html"), styl=STYL_C))

    zapis(d + "druha-vysledek.html", stranka("Mirasky · C · Druhý výsledek, Jasná noc zapnutá", scena(
        hud(SVETLO(160), menu) + vysledek_list("Býk", "kousek 1 ze 3",
            '<p>Oranžový Aldebaran je oko Býka. Nad ním svítí Plejády, malá modrá hvězdokupa.</p>' + cislice(4, "×2", "+80"),
            pruh("Dnes nad tebou", "1 z 8", 12.5), JASNA + dobrou.replace("mapa.html", "cekani.html"))),
        VICE_JS + kresli("MO.pozadi(p, { ridke: true }); var m = MO.oblast(p, { max: p.W * 0.40 }); MO.mapa(p, { cx: m.cx, cy: m.cy, R: m.R, zvyraznit: 'Tau', hotovo: 'nic', popisky: true });"), styl=STYL_C))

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
        radky.append(f'<a class="radek" href="{"atlas-skupina.html" if i == 1 else f"atlas.html?tier={i}"}" data-tier="{i}"><span style="flex:1">{n}{podt}</span><span class="vpravo">{v}</span>{ik("dal")}</a>')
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
    <label class="spinac">Tlačítka přiblížení a otočení<input type="checkbox"></label>
  </section>
  <section class="karta">
    <label class="spinac">Podle polohy telefonu<input type="checkbox" checked></label>
    <p class="slabe">Teď přibližně 50° severní šířky. Poloha zůstává jen v telefonu.</p>
    <div class="radek" style="display:block"><span>Bez polohy ručně</span>
      <div class="prepinac" role="group" aria-label="Bez polohy ručně" style="margin-top:var(--m-2)"><button aria-pressed="true">Sever</button><button aria-pressed="false">Rovník</button><button aria-pressed="false">Jih</button></div>
      <p class="slabe">Platí, když polohu vypneš nebo nepovolíš. Výchozí je podle časového pásma.</p></div>
  </section>
  </div><div>
  <section class="karta" aria-labelledby="upoz">
    <label class="spinac" id="upoz">Upozornění<input type="checkbox" checked></label>
    <label class="spinac">Obloha je připravená<input type="checkbox" checked></label>
    <label class="spinac">Roj dnes v noci<input type="checkbox" checked></label>
    <label class="spinac">Tmavá noc kolem novu<input type="checkbox" checked></label>
    <p class="slabe">Nejvýš jednou denně, nikdy mezi 22:00 a 7:00.</p>
  </section>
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


# ---------------------------------------------------------------- Přání z telefonu (18. 12.): pohled, karta, čekání, upozornění
STYL_PRANI = """
/* Ovládání pohledu (přiblížení, otočení, sever): svislý sloupec u konce řádku, 64 px (výjimka 1.5.1 jako pás) */
.pohled { position: absolute; z-index: 2; inset-inline-end: var(--okraj); top: 50%; transform: translateY(-50%); display: flex; flex-direction: column; gap: var(--m-2); }
.pohled.nad-mapou { top: calc(64px + var(--m-6)); transform: none; }
.pohled .tlacitko { width: 64px; height: 64px; min-width: 64px; padding: 0; justify-content: center; border-radius: 50%; background: var(--plocha); border: 1px solid var(--linka); }
.pohled .tlacitko .ikona { width: 24px; height: 24px; }
@media (min-width: 600px) and (max-width: 839px) { .pohled.u-listu { inset-inline-end: calc(50% + var(--okraj)); } }
@media (min-width: 840px) { .pohled.u-listu { inset-inline-end: calc(400px + 2 * var(--okraj)); } }
"""
STYL_KARTA = """
.obrazovka.karta-souhvezdi { height: 100%; overflow: auto; }
.portret { display: block; width: 100%; aspect-ratio: 16 / 10; border-radius: var(--zaobleni-m); background: var(--plocha-2); margin-bottom: var(--m-3); }
.foto { margin: 0 0 var(--m-4); }
.foto canvas { display: block; width: 100%; aspect-ratio: 16 / 10; border-radius: var(--zaobleni-m); background: var(--plocha-2); }
.foto figcaption { display: flex; flex-direction: column; gap: 2px; margin-top: var(--m-2); }
.foto small { font-size: var(--vel-s); }
.karta .radek > span:first-child { flex: 1; min-width: 0; }
"""

TEXTY_KARTA = """{
 ar: { _titulek: "Mirasky · بطاقة الجبار", nazev: "الجبار", zpet: "رجوع", portretL: "الجبار: شكل الكوكبة، جزء واحد من 3 مكتمل",
   stav: "الجزء 1 من 3", kdy: "يُرى اليوم من 17:40 إلى 3:10، وأعلى ارتفاع له في 22:50 فوق الجنوب.", pruhT: "أجزاؤك", pruhV: "1 من 3", ukaz: "أرني إياه في السماء", spojit: "صِل الجبار",
   jakH: "كيف تجده", jak: "ابحث عن ثلاثة نجوم في صف واحد، هي حزام الجبار. فوقه منكب الجوزاء البرتقالي، وتحته رِجل الجبار الأبيض المزرق. يشير الحزام إلى الشعرى اليمانية.",
   coH: "ماذا سترى فيه", f1: "M42 · سديم الجبار العظيم", f1t: "مهد للنجوم على بعد 1300 سنة ضوئية، في السيف تحت الحزام. يُرى بالعين المجردة.",
   f1k: "صورة: ESO، CC BY 4.0 · بديل في المسودة", f1L: "سديم الجبار العظيم، صورة", f2: "سديم رأس الحصان", f2t: "غبار داكن أمام هيدروجين متوهج، قرب نجم النطاق. يظهر في الصور فقط.",
   f2k: "صورة: NOIRLab، CC BY 4.0 · بديل في المسودة", f2L: "سديم رأس الحصان، صورة", h1: "منكب الجوزاء", h1v: "عملاق أحمر فائق", h2: "رِجل الجبار", h2v: "عملاق أزرق فائق",
   pribehH: "الحكاية", pribeh: "رأى فيه الإغريق الصياد أوريون. تقول إحدى الروايات إن عقربًا قتله، فوضعته الآلهة في الجهة المقابلة من السماء: حين يشرق العقرب يغرب الجبار.",
   kultH: "في سماوات أخرى", k1: "مصر القديمة", k1t: "ساح، المرتبط بالإله أوزوريس", k2: "الصين", k2t: "شِن، أحد منازل القمر الثمانية والعشرين",
   k3: "شعب لاكوتا", k3t: "الحزام ورِجل الجبار يشكلان «اليد»", k4: "شعب يولنغو (شمال أستراليا)", k4t: "جولبان، زورق فيه ثلاثة إخوة",
   zdrojeH: "المصادر والتراخيص", zdroje: "النصوص من تأليفنا اعتمادًا على مصادر موثقة. الصور: ESO وNOIRLab ‏(CC BY 4.0). الخطوط: ConstellationLines، النجوم: HYG." },
 ja: { _titulek: "Mirasky · オリオン座のカード", nazev: "オリオン座", zpet: "戻る", portretL: "オリオン座の形、3つのうち1つ完成",
   stav: "3つのうち1つ目", kdy: "今日は17:40〜3:10に見え、22:50に南の空で最も高くなります。", pruhT: "あなたのかけら", pruhV: "3つ中1つ", ukaz: "空で見る", spojit: "オリオン座をつなぐ",
   jakH: "見つけ方", jak: "一列に並ぶ3つの星、オリオンのベルトを探しましょう。上にオレンジ色のベテルギウス、下に青白いリゲル。ベルトはシリウスを指しています。",
   coH: "この星座で見られるもの", f1: "M42 · オリオン大星雲", f1t: "1300光年先の星のゆりかご。ベルトの下の剣の部分にあり、肉眼でも見えます。",
   f1k: "写真：ESO、CC BY 4.0 · 下書きの仮画像", f1L: "オリオン大星雲の写真", f2: "馬頭星雲", f2t: "光る水素の前にある暗いちり。アルニタクの近く。写真でしか見えません。",
   f2k: "写真：NOIRLab、CC BY 4.0 · 下書きの仮画像", f2L: "馬頭星雲の写真", h1: "ベテルギウス", h1v: "赤色超巨星", h2: "リゲル", h2v: "青色超巨星",
   pribehH: "物語", pribeh: "ギリシャ人はここに狩人オリオンを見ました。ある話ではサソリに殺されたため、神々は彼を空の反対側に置きました。さそり座が昇るとオリオン座は沈みます。",
   kultH: "ほかの空では", k1: "古代エジプト", k1t: "サフ、オシリス神と結びつく", k2: "中国", k2t: "参（しん）、二十八宿のひとつ",
   k3: "ラコタ族", k3t: "ベルトとリゲルで「手」の形", k4: "ヨルング族（オーストラリア北部）", k4t: "ジュルパン、3人の兄弟が乗るカヌー",
   zdrojeH: "出典とライセンス", zdroje: "文章は確認済みの資料をもとにした独自のものです。写真：ESO、NOIRLab（CC BY 4.0）。線：ConstellationLines、星：HYG。" }
}"""

TEXTY_POHLED = """{
 ar: { _titulek: "Mirasky · خريطة مكبّرة", nazev: "الجبار", kus: "الجزء 1 من 3", kdy: "فوق الجنوب الشرقي، وأعلى ارتفاع في 22:50.", karta: "بطاقة الكوكبة", spojit: "صِل الجبار · الجزء جاهز",
   mensi: "تصغير", vetsi: "تكبير", sever: "العودة إلى الشمال والعرض الأصلي", menu: "القائمة", svetla: "ضوء" },
 ja: { _titulek: "Mirasky · 拡大した地図", nazev: "オリオン座", kus: "3つのうち1つ目", kdy: "南東の空、22:50に最も高くなります。", karta: "星座カード", spojit: "オリオン座をつなぐ · かけらの準備完了",
   mensi: "縮小", vetsi: "拡大", sever: "北と元の表示に戻る", menu: "メニュー", svetla: "光" }
}"""


def smer_c_prani():
    d = "smer-c/"
    menu = f'<a class="tlacitko ikonove" href="menu.html" aria-label="Menu" data-t-label="menu">{ik("menu", True)}</a>'
    zpet_k = lambda href: f'<a class="tlacitko ikonove" href="{href}" aria-label="Zpět" data-t-label="zpet">{ik("zpet")}</a>'

    def pohled(rot, trida="", plus_minus=True):
        pm = (f'<button class="tlacitko ikonove" type="button" aria-label="Oddálit" data-t-label="mensi" onclick="ukazToast(\'Oddálí o krok (−, klávesa −).\')">{ik("minus", True)}</button>'
              f'<button class="tlacitko ikonove" type="button" aria-label="Přiblížit" data-t-label="vetsi" onclick="ukazToast(\'Přiblíží o krok (+, klávesa +).\')">{ik("plus")}</button>') if plus_minus else ""
        return (f'\n<div class="pohled {trida}" role="group" aria-label="Pohled">{pm}'
                f'<button class="tlacitko ikonove" type="button" aria-label="Zpět na sever a výchozí pohled" data-t-label="sever" onclick="ukazToast(\'Zpět na sever a výchozí pohled.\')">'
                f'<svg class="ikona" aria-hidden="true" style="transform:rotate({rot}deg)"><use href="../spolecne/ikony-navrh.svg#sever"/></svg></button></div>')

    def hud_c(nazev, pod):
        return hud(f'<a href="mapa.html" aria-label="Tvá obloha" data-t-label="mapa"><canvas class="minimapa" id="minimapa"></canvas></a><div><h1 class="na-radek">{nazev}</h1><p class="slabe na-radek">{pod}</p></div>', menu).replace('class="zacatek"', 'class="zacatek s-mapou"', 1)

    # --- 1 Pohled: mapa přiblížená a otočená, vybrané souhvězdí
    zapis(d + "mapa-pohled.html", stranka("Mirasky · C · Mapa přiblížená a otočená", scena(
        hud(SVETLO(354), menu) + f"""
<div class="list-pozadi nad-scenou"><div class="list nizky" role="region" aria-labelledby="n">
  <h2 id="n"><span data-t="nazev">Orion</span> · <span class="slabe" data-t="kus">kousek 1 ze 3</span></h2>
  <p class="slabe" data-t="kdy">Nad jihovýchodem, nejvýš ve 22:50.</p>
  <a class="radek" href="karta.html"><span data-t="karta">Karta souhvězdí</span>{ik("dal")}</a>
  <div class="tlacitka"><a class="tlacitko hlavni" href="tah.html" data-t="spojit">Spojit Orion · kousek připravený</a></div>
</div></div>""" + pohled(-35, "nad-mapou u-listu")),
        kresli("""MO.pozadi(p, { ridke: true });
var m = MO.oblast(p, { max: p.W * 0.40 }), z = 2.4, a = -35 * Math.PI / 180, s = MIR.souhvezdi.filter(function (x) { return x.id === 'Ori'; })[0].stred;
var qx = s[0] * Math.cos(a) - s[1] * Math.sin(a), qy = s[0] * Math.sin(a) + s[1] * Math.cos(a), R = m.R * z;
MO.mapa(p, { cx: m.cx - qx * R, cy: m.cy - qy * R, R: R, rot: -35, zvyraznit: 'Ori', popisky: true, popiskyVse: true, mlhovina: true, jazyk: window.JAZYK, svetove: ['S', 'J', 'V', 'Z'] });"""),
        styl=STYL_C + STYL_PRANI, texty=TEXTY_POHLED))

    # --- 1 Pohled: tah na přiblíženém a otočeném nebi (tlačítka pohledu zapnutá v Nastavení)
    zapis(d + "tah-pohled.html", stranka("Mirasky · C · Tah na přiblíženém nebi", scena(
        hud_c("Orion", "kousek 2 ze 3 · přiblíženo 1,35×") +
        '\n<p class="napoveda"><b>Nové:</b> dvěma prsty nebe přiblížíš a otočíš. Tah začíná jen na hvězdě.</p>' + pohled(20)),
        kresli("""MO.pozadi(p); var w = p.W - 112, h = p.H * 0.38, z = 1.35;
MO.kus(p, { id: 'Ori', n: 9, spojeno: 4, prst: true, voditko: 'usek', rot: 20, box: { x: 56 - w * (z - 1) / 2, y: p.H * 0.40 - h * (z - 1) / 2, w: w * z, h: h * z } }); MO.podText(p);
var mm = document.getElementById('minimapa'); if (mm) { var q = MO.platno(mm); MO.mapa(q, { cx: q.W / 2, cy: q.H / 2, R: q.W / 2 - 1, zvyraznit: 'Ori', svetove: ['', '', '', ''] }); }""", "karta.html"),
        styl=STYL_C + STYL_PRANI))

    # --- 2 Karta souhvězdí (Orion; ar, ja)
    def obrazovka_karta(titulek, obsah, js, texty=None, soubor="karta.html"):
        skripty = ((f"<script>window.TEXTY = {texty};</script>\n" if texty else "") + '<script src="../spolecne/jazyk.js"></script>\n'
                   '<script src="../spolecne/data.js"></script>\n<script src="../spolecne/obloha.js"></script>\n'
                   "<script>(function () { function go() {\n" + js + "\n} (document.fonts ? document.fonts.ready : Promise.resolve()).then(go); addEventListener('resize', go); })();</script>")
        zapis(d + soubor, stranka(titulek, f'<main class="obrazovka karta-souhvezdi" data-sablona="detail">{obsah}</main>', scena=False,
                                  styl=STYL_SLUPKA + STYL_KARTA, skripty=skripty))

    def fig(cid, nazev, text, kredit, label, k):
        return (f'<figure class="foto"><canvas id="{cid}" role="img" aria-label="{label}" data-t-label="{k}L"></canvas>'
                f'<figcaption><b data-t="{k}">{nazev}</b><span class="slabe" data-t="{k}t">{text}</span><small class="slabe" data-t="{k}k">{kredit}</small></figcaption></figure>')

    def r2(k, nazev, pod):
        return f'<div class="radek"><span><span data-t="{k}">{nazev}</span><br><span class="slabe" data-t="{k}t">{pod}</span></span></div>'

    obrazovka_karta("Mirasky · Karta souhvězdí Orion", f"""
  <header class="hlavicka-pod">{zpet_k("javascript:history.back()")}<h1 data-t="nazev">Orion</h1></header>
  <div class="mrizka"><div>
  <section class="karta" aria-labelledby="stav">
    <canvas class="portret" id="portret" role="img" aria-label="Orion: tvar souhvězdí, 1 ze 3 kousků hotový" data-t-label="portretL"></canvas>
    <h2 id="stav" data-t="stav">Kousek 1 ze 3</h2>
    <p data-t="kdy">Dnes vidět 17:40–3:10, nejvýš ve 22:50 nad jihem.</p>
    <div class="pruh"><span data-t="pruhT">Tvoje kousky</span><span class="vpravo" data-t="pruhV">1 ze 3</span><div class="stopa"><div style="width:33%"></div></div></div>
    <div class="tlacitka" style="margin-top:var(--m-4)"><a class="tlacitko hlavni plne" href="tah.html" data-t="spojit">Spojit Orion</a><a class="tlacitko jemne plne" href="mapa-pohled.html" data-t="ukaz">Ukázat na obloze</a></div>
  </section>
  <h2 class="oddil" data-t="jakH">Jak ho najít</h2>
  <section class="karta"><p data-t="jak">Najdi tři hvězdy v řadě, Orionův pás. Nad ním svítí oranžová Betelgeuze, pod ním modrobílý Rigel. Pás ukazuje dolů na Sirius.</p></section>
  </div><div>
  <h2 class="oddil" data-t="coH">Co v něm uvidíš</h2>
  <section class="karta">
    {fig("f1", "M42 · Velká mlhovina v Orionu", "Porodnice hvězd 1 300 světelných let daleko, v meči pod pásem. Je vidět i pouhým okem.", "Foto: ESO, CC BY 4.0 · zástupce v náčrtu", "Velká mlhovina v Orionu, fotka", "f1")}
    {fig("f2", "Koňská hlava", "Tmavý prach před svítícím vodíkem, u hvězdy Alnitak. Uvidíš ji jen na fotkách.", "Foto: NOIRLab, CC BY 4.0 · zástupce v náčrtu", "Mlhovina Koňská hlava, fotka", "f2")}
    {r2("h1", "Betelgeuze", "červený veleobr")}{r2("h2", "Rigel", "modrobílý veleobr")}
  </section>
  <h2 class="oddil" data-t="pribehH">Příběh</h2>
  <section class="karta"><p data-t="pribeh">Řekové v něm viděli lovce Óriona. Podle jedné verze ho zabil štír, a tak ho bohové dali na opačnou stranu nebe: když Štír vychází, Orion zapadá.</p></section>
  <h2 class="oddil" data-t="kultH">Na jiných oblohách</h2>
  <section class="karta">{r2("k1", "Starý Egypt", "Sah, spojovaný s bohem Usirem")}{r2("k2", "Čína", "Šen (参), jeden z 28 domů Měsíce")}{r2("k3", "Lakotové", "pás a Rigel tvoří Ruku")}{r2("k4", "Jolngu (sever Austrálie)", "Djulpan, kánoe se třemi bratry")}</section>
  <details class="karta"><summary data-t="zdrojeH">Zdroje a licence</summary><p class="slabe" data-t="zdroje">Texty jsou vlastní, z ověřených zdrojů. Fotky: ESO, NOIRLab (CC BY 4.0). Čáry: ConstellationLines, hvězdy: HYG.</p></details>
  </div></div>""",
        """MO.portret(MO.platno(document.getElementById('portret')), { id: 'Ori', hotovo: 1 });
MO.foto(MO.platno(document.getElementById('f1')), { seed: 11, barvy: ['#c8507e', '#3fa7a0', '#e0a060'] });
MO.foto(MO.platno(document.getElementById('f2')), { seed: 5, barvy: ['#c0304a', '#5060a0'], silueta: true });""", texty=TEXTY_KARTA)

    # Karta nezačatého souhvězdí v zavřené skupině: obsah je vidět hned, chybějící oddíly se neukazují
    obrazovka_karta("Mirasky · Karta souhvězdí Malý lev (nezačaté)", f"""
  <header class="hlavicka-pod">{zpet_k("javascript:history.back()")}<h1>Malý lev</h1></header>
  <div class="mrizka"><div>
  <section class="karta" aria-labelledby="stav">
    <canvas class="portret" id="portret" role="img" aria-label="Malý lev: tvar souhvězdí, zatím 0 ze 3 kousků"></canvas>
    <h2 id="stav">0 ze 3 kousků</h2>
    <p>Dnes nízko nad severovýchodem, nejlíp kolem 2:00. Skupina Drobná na tvé obloze se otevře za 800 světla.</p>
    <div class="tlacitka" style="margin-top:var(--m-4)"><a class="tlacitko hlavni plne" href="mapa-pohled.html">Ukázat na obloze</a></div>
  </section>
  <h2 class="oddil">Jak ho najít</h2>
  <section class="karta"><p>Mezi Velkou medvědicí a Lvem. Jen tři slabé hvězdy, potřebuješ tmavé nebe a chvíli na přivyknutí očí.</p></section>
  </div><div>
  <h2 class="oddil">Co v něm uvidíš</h2>
  <section class="karta"><div class="radek"><span>Praecipua<br><span class="slabe">nejjasnější hvězda, oranžový obr</span></span></div></section>
  <h2 class="oddil">Příběh</h2>
  <section class="karta"><p>Novodobé souhvězdí, zavedl ho Johannes Hevelius roku 1687. Starší příběh nemá.</p></section>
  <details class="karta"><summary>Zdroje a licence</summary><p class="slabe">Texty jsou vlastní, z ověřených zdrojů. Čáry: ConstellationLines, hvězdy: HYG.</p></details>
  </div></div>""", "MO.portret(MO.platno(document.getElementById('portret')), { id: 'LMi', hotovo: 0 });", soubor="karta-nova.html")

    # Atlas: skupina → souhvězdí → karta
    zapis(d + "atlas-skupina.html", stranka("Mirasky · C · Atlas, souhvězdí skupiny", scena(
        hud(SVETLO(354), menu) + f"""
<div class="list-pozadi nad-scenou pocatek"><div class="list atlas" role="region" aria-labelledby="n">
  <header class="hlavicka-pod" style="padding:0"><a class="tlacitko ikonove" href="atlas.html" aria-label="Zpět na atlas">{ik("zpet")}</a><h2 id="n" style="margin:0">Dnes nad tebou · 7 z 8</h2></header>
  <section id="radky"></section>
</div></div>"""), kresli("""MO.pozadi(p, { ridke: true }); var m = MO.oblast(p, { max: p.W * 0.40 });
MO.mapa(p, { cx: m.cx, cy: m.cy, R: m.R, tier: 1, popisky: true });
var sec = document.getElementById('radky'); if (!sec.children.length) MIR.tiery[0].ids.forEach(function (id) {
  var s = MIR.souhvezdi.filter(function (x) { return x.id === id; })[0], a = document.createElement('a'), v = s.hotovo ? '3 ze 3' : id === 'Ori' ? '1 ze 3' : '0 ze 3';
  a.className = 'radek'; a.href = id === 'Ori' ? 'karta.html' : '#'; if (id !== 'Ori') a.onclick = function () { ukazToast('Náčrt má celou kartu jen pro Orion a Malého lva.'); return false; };
  a.innerHTML = '<span>' + s.jm.cs + '</span><span class="vpravo">' + v + '</span><svg class="ikona" aria-hidden="true"><use href="/design-system/ikony.svg#dal"/></svg>'; sec.appendChild(a); });"""), styl=STYL_C))

    # --- 3 Čekání (rytmus, varianta A doporučená) a upozornění
    zapis(d + "cekani.html", stranka("Mirasky · C · Čekání na další kousek", scena(
        hud(SVETLO(212), menu) + f"""
<div class="list-pozadi nad-scenou"><div class="list nizky" role="region" aria-labelledby="n">
  <h2 id="n">Tvá obloha · 8 z 88</h2>
  <div class="pruh"><span>Další kousek</span><span class="vpravo">za 38 min</span><div class="stopa"><div style="width:37%"></div></div></div>
  <p class="slabe">Plná obloha (3 kousky) za 2 h 08. Dám ti vědět.</p>
  <a class="radek" href="mlhovina.html"><span>Mlhovina v Býku<br><span class="slabe">jednou za čekání, kousky nečerpá</span></span>{ik("dal")}</a>
  <a class="radek" href="karta.html"><span>Karta souhvězdí · Orion</span>{ik("dal")}</a>
  <a class="radek" href="atlas.html"><span>Atlas</span><span class="vpravo">otevřené 2 z 8</span>{ik("dal")}</a>
</div></div>"""), kresli("""MO.pozadi(p, { ridke: true }); var m = MO.oblast(p, { max: p.W * 0.40 });
MO.mapa(p, { cx: m.cx, cy: m.cy, R: m.R, zvyraznit: 'Ori', popisky: true });"""), styl=STYL_C))

    zapis(d + "poloha.html", stranka("Mirasky · C · Žádost o polohu (první vlastní otevření mapy)", scena(
        hud(SVETLO(100), '') + """
<div class="list-pozadi"><div class="list" role="dialog" aria-modal="true" aria-labelledby="n">
  <h2 id="n">Ukázat oblohu přesně nad tebou?</h2>
  <p>Stačí mi přibližná poloha, zaokrouhlím ji na 1°. Zůstane jen v telefonu, nikam ji neposílám.</p>
  <p class="slabe">Bez polohy počítám oblohu podle časového pásma, teď 50° severní šířky. Změníš to v Nastavení.</p>
  <div class="tlacitka">
    <a class="tlacitko hlavni" href="mapa.html" onclick="ukazToast('Teď se zeptá systém. Přibližná poloha stačí.')">Použít polohu</a>
    <a class="tlacitko jemne" href="mapa.html">Teď ne</a>
  </div>
</div></div>"""), kresli("MO.pozadi(p, { ridke: true }); var m = MO.oblast(p, { max: p.W * 0.40 }); MO.mapa(p, { cx: m.cx, cy: m.cy, R: m.R, zvyraznit: 'Ari', hotovo: 'nic', popisky: true }); MO.ztlum(p, 0.3);"),
        styl=STYL_C))

    navrhy = [("Býk", "10 hvězd · vysoko nad jihem"), ("Perseus", "9 hvězd · skoro nad hlavou"), ("Orion", "30 hvězd · nad jihovýchodem")]
    zapis(d + "vyber.html", stranka("Mirasky · C · Vyber si další souhvězdí (1. den)", scena(
        hud(SVETLO(120), menu) + f"""
<div class="list-pozadi nad-scenou"><div class="list nizky" role="region" aria-labelledby="n">
  <h2 id="n">Beran je celý · 1 z 88</h2>
  <p class="slabe">Co spojíš dál? Oranžová souhvězdí jsou dnes nad tebou, klepni na jedno na mapě nebo vyber tady.</p>
  {''.join(f'<a class="radek" href="tah.html"><span>{n}<br><span class="slabe">{v}</span></span>{ik("dal")}</a>' for n, v in navrhy)}
  <p class="slabe" style="text-align:center;margin-top:var(--m-2)">První kousek je připravený hned, další ve 21:45.</p>
</div></div>"""), kresli("MO.pozadi(p, { ridke: true }); var m = MO.oblast(p, { max: p.W * 0.40 }); MO.mapa(p, { cx: m.cx, cy: m.cy, R: m.R, hotovo: 'nic', tier: 1, popisky: true });"),
        styl=STYL_C))

    zapis(d + "notifikace.html", stranka("Mirasky · C · Žádost o upozornění (Dobrou noc 1. návštěvy)", scena(
        hud(SVETLO(100), '') + """
<div class="list-pozadi"><div class="list" role="dialog" aria-modal="true" aria-labelledby="n">
  <h2 id="n">Mám ti dát vědět, až přibudou hvězdy?</h2>
  <p>Nejvýš jednou denně a nikdy mezi 22:00 a 7:00. Vypnout to jde v Nastavení.</p>
  <div class="tlacitka">
    <a class="tlacitko hlavni" href="vyber.html" onclick="ukazToast('Teď se zeptá systém (iOS, Android 13+).')">Dávej mi vědět</a>
    <a class="tlacitko jemne" href="vyber.html">Teď ne</a>
  </div>
</div></div>"""), kresli("MO.pozadi(p, { ridke: true }); var m = MO.oblast(p, { max: p.W * 0.40 }); MO.mapa(p, { cx: m.cx, cy: m.cy, R: m.R, zvyraznit: 'Ari', hotovo: 'nic', popisky: true }); MO.ztlum(p, 0.3);"),
        styl=STYL_C))


# ---------------------------------------------------------------- Onboarding (19. 12.): prvních 10 minut, 2. a 3. návštěva
STYL_OB = """
.napoveda.nahore { bottom: auto; top: calc(env(safe-area-inset-top) + 88px); }
.hvezdicky { display: inline-flex; gap: 2px; vertical-align: -0.12em; color: var(--sodik); }
.hvezdicky svg { width: 1.1em; height: 1.1em; fill: currentColor; stroke: none; }
.hvezdicky .prazdna { opacity: 0.3; }
.list .radek .ikona.svetlo-ik { color: var(--sodik); }
.list .tlacitko .ikona { margin-inline-end: var(--m-1); }
/* 200 % písma (kritika #2): list nikdy nepřeteče nahoru, roluje; nad ním zůstane aspoň pruh HUD */
.list-pozadi .list { max-height: calc(100dvh - 88px - env(safe-area-inset-top)); overflow-y: auto; overscroll-behavior: contain; }
"""


def onboarding():
    d = "onboarding/"
    menu = f'<a class="tlacitko ikonove" href="../smer-c/menu.html" aria-label="Menu">{ik("menu", True)}</a>'

    def hud_ob(nazev, pod, svetlo="", mapa=False):
        mm = '<canvas class="minimapa" id="minimapa" aria-hidden="true"></canvas>' if mapa else ""
        h = hud(f'{mm}<div><h1 class="na-radek">{nazev}</h1><p class="slabe na-radek">{pod}</p></div>', (svetlo + menu) if svetlo else menu)
        return h.replace('class="zacatek"', 'class="zacatek s-mapou"', 1) if mapa else h

    def strana(soubor, titulek, telo, js, klik=None, texty=None):
        zapis(d + soubor, stranka("Mirasky · onboarding · " + titulek, scena(telo), kresli(js, klik), styl=STYL_C + STYL_OB, texty=texty))

    prsten = "var c = p.c; c.strokeStyle = MO.B.limetka; c.lineWidth = 3; c.beginPath(); c.arc(X, Y, 26, 0, 7); c.stroke(); c.globalAlpha = .35; c.lineWidth = 8; c.beginPath(); c.arc(X, Y, 34, 0, 7); c.stroke(); c.globalAlpha = 1;"
    mapa_ari = "MO.pozadi(p, { ridke: true }); var m = MO.oblast(p, { max: p.W * 0.40 }); MO.mapa(p, { cx: m.cx, cy: m.cy, R: m.R, zvyraznit: 'Ari', hotovo: 'nic', popisky: true });"

    strana("1-start.html", "1 · Start: rovnou tah", hud_ob("Beran", "vysoko nad jihozápadem") +
           '\n<p class="napoveda nahore">Veď prst od hvězdy ke hvězdě.</p>',
           "MO.pozadi(p); MO.kus(p, { id: 'Ari', n: 6, spojeno: 0, voditko: 'cele', duch: true });", "2-mimo.html")
    strana("2-mimo.html", "2 · Dotek mimo hvězdu", hud_ob("Beran", "vysoko nad jihozápadem") +
           '\n<p class="napoveda nahore">Začni na zářící hvězdě.</p>',
           "MO.pozadi(p); var b = MO.kus(p, { id: 'Ari', n: 6, spojeno: 0, voditko: 'cele' }); var X = b[0][0], Y = b[0][1]; " + prsten +
           " c.fillStyle = 'rgba(238,230,211,.18)'; c.beginPath(); c.arc(p.W * 0.5, p.H * 0.33, 22, 0, 7); c.fill();", "3-zvednuti.html")
    strana("3-zvednuti.html", "3 · Prst zvednutý uprostřed", hud_ob("Beran", "3 ze 6 hvězd") +
           '\n<p class="napoveda nahore">Pokračuj od zářící hvězdy. Nikam to nespěchá.</p>' +
           PAS_64('<a class="tlacitko jemne" href="4-svetlo.html">Stačí</a>', ""),
           "MO.pozadi(p); var b = MO.kus(p, { id: 'Ari', n: 6, spojeno: 3, voditko: 'cele' }); var X = b[2][0], Y = b[2][1]; " + prsten, "4-svetlo.html")
    strana("4-svetlo.html", "4 · Světlo vzniklo", hud_ob("Beran", "kousek 1 ze 2", SVETLO(46)) + f"""
<div class="list-pozadi nad-scenou"><div class="list nizky" role="region" aria-labelledby="n">
  <h2 id="n">Beran · kousek 1 ze 2</h2>
  <p><span class="hvezdicky" aria-label="2 ze 3 hvězdiček" role="img"><svg class="plna" aria-hidden="true"><use href="../spolecne/ikony-navrh.svg#hvezda"/></svg><svg class="plna" aria-hidden="true"><use href="../spolecne/ikony-navrh.svg#hvezda"/></svg><svg class="prazdna" aria-hidden="true"><use href="../spolecne/ikony-navrh.svg#hvezda"/></svg></span> Přesný tah</p>
  <div class="radek"><svg class="ikona svetlo-ik" aria-hidden="true"><use href="{DS}/ikony.svg#svetlo"/></svg><span style="flex:1"><b>+46 světla</b><br><span class="slabe">Čím přesněji kreslíš, tím víc světla. Světlo se nekupuje za peníze.</span></span></div>
  <div class="tlacitka"><a class="tlacitko hlavni" href="5-beran.html">Další kousek</a></div>
</div></div>""", mapa_ari)
    beran = lambda: "MO.pozadi(p, { ridke: true }); var m = MO.oblast(p, { max: p.W * 0.40 }), z = 2.2, s = MIR.souhvezdi.filter(function (x) { return x.id === 'Ari'; })[0].stred, R = m.R * z; MO.mapa(p, { cx: m.cx - s[0] * R, cy: m.cy - s[1] * R, R: R, cerstve: 'Ari', hotovo: 'nic', popisky: true });"
    strana("5-beran.html", "5 · Beran celý, karta odemčená", hud_ob("Tvá obloha", "1 z 88", SVETLO(120)) + f"""
<div class="list-pozadi nad-scenou"><div class="list nizky" role="region" aria-labelledby="n">
  <h2 id="n">Hotovo: Beran</h2>
  <p><span class="hvezdicky" aria-label="2 ze 3 hvězdiček" role="img"><svg class="plna" aria-hidden="true"><use href="../spolecne/ikony-navrh.svg#hvezda"/></svg><svg class="plna" aria-hidden="true"><use href="../spolecne/ikony-navrh.svg#hvezda"/></svg><svg class="prazdna" aria-hidden="true"><use href="../spolecne/ikony-navrh.svg#hvezda"/></svg></span> +74 světla · 1 z 88 na tvé obloze</p>
  <a class="radek" href="../smer-c/karta.html"><span style="flex:1">Karta Berana<br><span class="slabe">příběh, hvězdy a jiné kultury</span></span><span class="stitek ok"><span class="tecka"></span>Odemčená</span>{ik("dal")}</a>
  <div class="tlacitka"><a class="tlacitko hlavni" href="../smer-c/karta.html">Otevřít kartu</a><a class="tlacitko jemne" href="../smer-c/vyber.html">Vybrat další souhvězdí</a></div>
</div></div>""", beran(), "6-navrat.html")
    strana("5b-znovu.html", "5b · Beran celý pod 1 hvězdičkou", hud_ob("Tvá obloha", "1 z 88", SVETLO(64)) + f"""
<div class="list-pozadi nad-scenou"><div class="list nizky" role="region" aria-labelledby="n">
  <h2 id="n">Hotovo: Beran</h2>
  <p><span class="hvezdicky" aria-label="0 ze 3 hvězdiček" role="img"><svg class="prazdna" aria-hidden="true"><use href="../spolecne/ikony-navrh.svg#hvezda"/></svg><svg class="prazdna" aria-hidden="true"><use href="../spolecne/ikony-navrh.svg#hvezda"/></svg><svg class="prazdna" aria-hidden="true"><use href="../spolecne/ikony-navrh.svg#hvezda"/></svg></span> +18 světla · 1 z 88 na tvé obloze</p>
  <p class="slabe">Kartu odemkne tah aspoň na jednu hvězdičku. Zkusit to můžeš kdykoli, bez čekání.</p>
  <div class="tlacitka"><a class="tlacitko hlavni" href="1-start.html">Nakreslit znovu a odemknout</a><a class="tlacitko jemne" href="../smer-c/vyber.html">Vybrat další souhvězdí</a></div>
</div></div>""", beran())
    strana("6-navrat.html", "6 · Zásobník prázdný: návrat", hud_ob("Tvá obloha", "2 z 88", SVETLO(212)) + """
<div class="list-pozadi nad-scenou"><div class="list nizky" role="region" aria-labelledby="n">
  <h2 id="n">Obloha počká</h2>
  <p>Další kousek dnes v 21:45. Celá obloha dnes v 23:15.</p>
  <p class="slabe">Hvězdy přibývají, i když nehraješ.</p>
  <div class="tlacitka"><a class="tlacitko hlavni" href="7-upozorneni.html">Dobrou noc</a></div>
</div></div>""", "MO.pozadi(p, { ridke: true }); var m = MO.oblast(p, { max: p.W * 0.40 }); MO.mapa(p, { cx: m.cx, cy: m.cy, R: m.R, hotovo: ['Ari'], tier: 1, popisky: true });")
    strana("7-upozorneni.html", "7 · Upozornění: vlastní vysvětlení", hud_ob("Tvá obloha", "2 z 88", SVETLO(212)) + """
<div class="list-pozadi"><div class="list" role="dialog" aria-modal="true" aria-labelledby="n">
  <h2 id="n">Mám ti dát vědět?</h2>
  <p>Nejvýš jednou denně, až bude obloha připravená. Nikdy mezi 22:00 a 7:00. Vypneš to v Nastavení.</p>
  <div class="tlacitka"><a class="tlacitko hlavni" href="8-druha.html" onclick="ukazToast('Teď se zeptá systém.')">Povolit upozornění</a><a class="tlacitko jemne" href="8-druha.html">Teď ne</a></div>
</div></div>""", "MO.pozadi(p, { ridke: true }); var m = MO.oblast(p, { max: p.W * 0.40 }); MO.mapa(p, { cx: m.cx, cy: m.cy, R: m.R, hotovo: ['Ari'], tier: 1, popisky: true }); MO.ztlum(p, 0.3);")
    strana("8-druha.html", "8 · 2. návštěva: vítej zpátky", hud_ob("Býk", "kousek 2 ze 3 · vysoko nad jihem", SVETLO(212), mapa=True) +
           '\n<p class="napoveda nahore">Vítej zpátky. Mezitím přibyly 3 kousky.</p>',
           "MO.pozadi(p); MO.kus(p, { id: 'Tau', n: 4, spojeno: 0, voditko: 'cele', duch: true }); var mm = document.getElementById('minimapa'), q = MO.platno(mm); MO.mapa(q, { cx: q.W / 2, cy: q.H / 2, R: q.W / 2 - 1, zvyraznit: 'Tau', svetove: ['', '', '', ''] });", "../smer-c/souhlas-ump.html")
    strana("9-vymena.html", "9 · 2. návštěva: první výměna světla", hud_ob("Tvá obloha", "3 z 88", SVETLO(286)) + f"""
<div class="list-pozadi nad-scenou"><div class="list nizky" role="region" aria-labelledby="n">
  <h2 id="n">Býk · kousek 2 ze 3</h2>
  <p><span class="hvezdicky" aria-label="3 ze 3 hvězdiček" role="img"><svg class="plna" aria-hidden="true"><use href="../spolecne/ikony-navrh.svg#hvezda"/></svg><svg class="plna" aria-hidden="true"><use href="../spolecne/ikony-navrh.svg#hvezda"/></svg><svg class="plna" aria-hidden="true"><use href="../spolecne/ikony-navrh.svg#hvezda"/></svg></span> +74 světla</p>
  <div class="radek"><span style="flex:1"><b>Větší dalekohled</b><br><span class="slabe">Víc nových hvězd za hodinu. Světlo se nekupuje za peníze.</span></span></div>
  <div class="tlacitka"><button class="tlacitko" type="button" onclick="ukazToast('Vyměněno. Dalekohled úroveň 1.')"><svg class="ikona svetlo-ik" aria-hidden="true"><use href="{DS}/ikony.svg#svetlo"/></svg>Vyměnit za 60 světla</button><a class="tlacitko hlavni" href="10-hledani.html">Další kousek</a></div>
</div></div>""", "MO.pozadi(p, { ridke: true }); var m = MO.oblast(p, { max: p.W * 0.40 }); MO.mapa(p, { cx: m.cx, cy: m.cy, R: m.R, zvyraznit: 'Tau', hotovo: ['Ari'], popisky: true });")
    strana("11-navrat3.html", "11 · 3. návštěva: poslední nabídka upozornění", hud_ob("Tvá obloha", "6 z 88", SVETLO(410)) + """
<div class="list-pozadi nad-scenou"><div class="list nizky" role="region" aria-labelledby="n">
  <h2 id="n">Obloha počká</h2>
  <p>Další kousek zítra v 7:30. Celá obloha zítra v 9:00.</p>
  <label class="spinac">Dej mi vědět, až bude obloha připravená<input type="checkbox" onchange="ukazToast(this.checked ? 'Teď se zeptá systém.' : 'Vypnuto.')"></label>
  <p class="slabe">Nejvýš jednou denně, nikdy mezi 22:00 a 7:00. Víckrát se nezeptám, najdeš to v Nastavení.</p>
  <div class="tlacitka"><a class="tlacitko hlavni" href="1-start.html">Dobrou noc</a></div>
</div></div>""", "MO.pozadi(p, { ridke: true }); var m = MO.oblast(p, { max: p.W * 0.40 }); MO.mapa(p, { cx: m.cx, cy: m.cy, R: m.R, hotovo: ['Ari', 'Tau'], tier: 1, popisky: true });")
    strana("10-hledani.html", "10 · 3. návštěva: hledání", hud_ob("Tvá obloha", "5 z 88", SVETLO(340)) + """
<div class="list-pozadi nad-scenou"><div class="list nizky" role="region" aria-labelledby="n">
  <h2 id="n">Najdi, co znáš</h2>
  <label class="pole"><span>Najít souhvězdí</span><input type="search" placeholder="Třeba Velký vůz" autocomplete="off"></label>
  <p class="slabe">Stačí začátek jména, i bez háčků. Najde i lidová jména.</p>
</div></div>""", "MO.pozadi(p, { ridke: true }); var m = MO.oblast(p, { max: p.W * 0.40 }); MO.mapa(p, { cx: m.cx, cy: m.cy, R: m.R, hotovo: ['Ari', 'Tau'], tier: 1, popisky: true });")


# ---------------------------------------------------------------- Kvíz při návratu (19. 12., Vojta)
STYL_KVIZ = """
.kviz { position: absolute; inset: 0; display: flex; flex-direction: column; padding: calc(env(safe-area-inset-top) + 76px) var(--m-4) calc(env(safe-area-inset-bottom) + var(--m-4)); gap: var(--m-3); overflow-y: auto; }
.kviz h2 { margin: 0; font-size: var(--vel-l); }
.kviz .obrys { display: block; width: 100%; aspect-ratio: 1 / 1; max-height: 44dvh; border-radius: var(--zaobleni-m); background: var(--plocha-2); }
.kviz .odpovedi { display: flex; flex-direction: column; gap: var(--m-2); margin-top: auto; }
.kviz .odpovedi .tlacitko { min-height: 56px; justify-content: flex-start; }
.kviz .dlazdice { display: flex; flex-direction: column; gap: var(--m-2); }
.kviz .dlazdice button { position: relative; display: block; width: 100%; min-height: 48px; padding: 0; border: 2px solid var(--plocha-2); border-radius: var(--zaobleni-m); background: none; cursor: pointer; }
.kviz .dlazdice canvas { display: block; width: 100%; height: clamp(120px, 19dvh, 170px); border-radius: calc(var(--zaobleni-m) - 2px); }
.kviz .dlazdice .spravne { border-color: var(--limetka); }
.kviz .dlazdice .zvolene { border-color: var(--srst); }
.kviz .dlazdice .stitek { position: absolute; inset-block-start: var(--m-2); inset-inline-end: var(--m-2); }
.kviz .tlacitka .tlacitko { width: 100%; }
.tecky { display: inline-flex; gap: 6px; } .tecky i { display: block; width: 8px; height: 8px; border-radius: 50%; background: var(--srst); } .tecky i.ted { background: var(--limetka); }
"""


def kviz():
    d = "kviz/"
    def hlava(k):
        tecky = "".join(f'<i class="{"ted" if i < k else ""}"></i>' for i in range(3))
        return hud(f'<div><h1 class="na-radek">Rychlý kvíz</h1><p class="slabe na-radek"><span class="tecky" role="img" aria-label="otázka {k} ze 3">{tecky}</span></p></div>',
                   '<a class="tlacitko jemne" href="../onboarding/8-druha.html">Rovnou hrát</a>')
    def strana(soubor, titulek, telo, js, klik=None):
        zapis(d + soubor, stranka("Mirasky · kvíz · " + titulek, scena(telo), kresli(js, klik), styl=STYL_C + STYL_OB + STYL_KVIZ))
    portret = "var P = function (id, cid, hot) { MO.portret(MO.platno(document.getElementById(cid)), { id: id, hotovo: hot }); };"
    strana("1-obrys.html", "1 · Obrys → jméno", hlava(1) + """
<section class="kviz" aria-labelledby="q">
  <p class="slabe">Vítej zpátky, přibyly 3 kousky. Zatím tři rychlé otázky z tvé oblohy, nebo rovnou hraj.</p>
  <h2 id="q">Které souhvězdí to je?</h2>
  <canvas class="obrys" id="o1" role="img" aria-label="Obrys souhvězdí, 7 hvězd"></canvas>
  <div class="odpovedi"><a class="tlacitko" href="2-jmeno.html">Beran</a><a class="tlacitko" href="2-jmeno.html">Orion</a><a class="tlacitko" href="2-jmeno.html">Býk</a></div>
</section>""", portret + " P('Ori', 'o1', 3);")
    strana("2-jmeno.html", "2 · Jméno → obrys, po chybě", hlava(2) + """
<section class="kviz" aria-labelledby="q">
  <h2 id="q">Kde je Beran?</h2>
  <div class="dlazdice">
    <button type="button" class="zvolene" aria-label="Obrys 1, tvoje volba: Býk"><canvas id="d1"></canvas><span class="stitek">Býk</span></button>
    <button type="button" class="spravne" aria-label="Obrys 2, správně: Beran"><canvas id="d2"></canvas><span class="stitek ok"><span class="tecka"></span>Beran</span></button>
    <button type="button" aria-label="Obrys 3"><canvas id="d3"></canvas></button>
  </div>
  <p role="status">Skoro. Tohle je Beran. Zeptám se zase brzy.</p>
  <div class="tlacitka"><a class="tlacitko hlavni" href="3-mapa.html">Další</a></div>
</section>""", portret + " P('Tau', 'd1', 0); P('Ari', 'd2', 3); P('Gem', 'd3', 0);")
    strana("3-mapa.html", "3 · Kde je na obloze (volitelné)", hlava(3) + """
<p class="napoveda nahore">Kde je teď na obloze Býk? Klepni na mapu.</p>
""" + PAS_64('<a class="tlacitko jemne" href="4-hotovo.html">Ukaž mi</a>', ""),
           "MO.pozadi(p, { ridke: true }); var m = MO.oblast(p, { max: p.W * 0.44 }); MO.mapa(p, { cx: m.cx, cy: m.cy, R: m.R, hotovo: ['Ari', 'Tau', 'Ori'], popisky: false });", "4-hotovo.html")
    strana("4-hotovo.html", "4 · Hotovo a odměna", hud('<div><h1 class="na-radek">Tvá obloha</h1><p class="slabe na-radek">6 z 88</p></div>', SVETLO(425)) + """
<div class="list-pozadi nad-scenou"><div class="list nizky" role="region" aria-labelledby="n">
  <h2 id="n">Kvíz: 2 ze 3</h2>
  <p>+15 světla</p>
  <p class="slabe">Zítra znovu: Beran. Za pár dní: Orion a Býk.</p>
  <div class="tlacitka"><a class="tlacitko hlavni" href="../onboarding/8-druha.html">Hrát</a></div>
</div></div>""", "MO.pozadi(p, { ridke: true }); var m = MO.oblast(p, { max: p.W * 0.40 }); var s = MIR.souhvezdi.filter(function (x) { return x.id === 'Tau'; })[0].stred, z = 1.8, R = m.R * z; MO.mapa(p, { cx: m.cx - s[0] * R, cy: m.cy - s[1] * R, R: R, hotovo: ['Ari', 'Ori'], cerstve: 'Tau', popisky: true });")


# ---------------------------------------------------------------- Redesign listů a výběru (19. 12., Vojta)
STYL_RD = """
.list .hlava-listu { display: flex; align-items: center; gap: var(--m-2); margin-bottom: var(--m-2); }
.list .hlava-listu h2 { flex: 1; min-width: 0; margin: 0; }
.list .hlava-listu .tlacitko.ikonove { margin-inline-end: calc(-1 * var(--m-2)); }
.list .podnadpis { margin: 0 0 var(--m-3); }
.volba { display: flex; align-items: center; gap: var(--m-3); width: 100%; min-height: 72px; padding: var(--m-2) var(--m-3); margin: 0 0 var(--m-2); border: 2px solid var(--plocha-2); border-radius: var(--zaobleni-m); background: var(--plocha-2); color: var(--text); text-align: start; font: inherit; cursor: pointer; }
.volba[aria-checked="true"] { border-color: var(--limetka); }
.volba canvas { flex: none; width: 56px; height: 56px; border-radius: var(--zaobleni-s); }
.volba .co { flex: 1; min-width: 0; display: flex; flex-direction: column; gap: 2px; }
.volba .co b { font-weight: var(--vaha-silna); }
.volba .stitek { flex: none; }
.legenda { display: flex; flex-wrap: wrap; gap: var(--m-2); margin: var(--m-2) 0 var(--m-3); }
.atlas-obr { padding: calc(env(safe-area-inset-top) + var(--m-3)) var(--m-4) var(--m-6); height: 100%; overflow-y: auto; }
.atlas-obr .prepinac { margin: var(--m-3) 0; }
.atlas-obr .radek canvas { flex: none; width: 44px; height: 44px; border-radius: var(--zaobleni-s); }
.atlas-obr .radek .co { flex: 1; min-width: 0; }
.radek .stav { display: block; margin-top: var(--m-1); }
.atlas-obr .radek.zavrene { opacity: .62; }
.list .akce-dole { margin: 0 calc(-1 * var(--m-4)); padding: var(--m-2) var(--m-4) 0; }
.detent { position: absolute; inset-inline-end: var(--m-4); top: calc(env(safe-area-inset-top) + 72px); }
"""

TEXTY_RD = """{
 ar: { _titulek: "Mirasky · اختيار الكوكبة", vyberH: "ماذا ستوصل الآن؟", vyberP: "اختر كوكبة. القطع تنتظرها.", per: "برشاوس", perS: "8 نجوم · فوق الشمال الشرقي", ber: "الحمل", berS: "القطعة 1 من 2", and: "المرأة المسلسلة", andS: "14 نجمًا · جديدة", nove: "جديدة", rozk: "1 من 2", spojit: "صِل: الحمل", vse: "كل الكوكبات", zavrit: "إغلاق" }
}"""


def redesign():
    d = "redesign/"
    menu = f'<a class="tlacitko ikonove" href="#" aria-label="Menu">{ik("menu", True)}</a>'
    def strana(soubor, titulek, telo, js, texty=None):
        zapis(d + soubor, stranka("Mirasky · redesign · " + titulek, scena(telo), kresli(js), styl=STYL_C + STYL_OB + STYL_KVIZ + STYL_RD, texty=texty))
    P = "var P = function (id, hot) { var c = document.getElementById('o-' + id); if (c) MO.portret(MO.platno(c), { id: id, hotovo: hot, bezPozadi: c.clientWidth < 100, okraj: c.clientWidth < 100 ? 14 : 48 }); };"
    mapa = lambda zv, hot: f"MO.pozadi(p, {{ ridke: true }}); var m = MO.oblast(p, {{ max: p.W * 0.40 }}); m.cy = Math.min(m.cy, p.H * 0.30); MO.mapa(p, {{ cx: m.cx, cy: m.cy, R: m.R * 0.86, zvyraznit: '{zv}', hotovo: {hot}, tier: 1, popisky: true }}); "
    def volba(idc, nazev, pod, stitek, zvol=False, t=("", "", "")):
        return (f'<button class="volba" role="radio" aria-checked="{"true" if zvol else "false"}" type="button">'
                f'<canvas id="o-{idc}" aria-hidden="true"></canvas><span class="co"><b data-t="{t[0]}">{nazev}</b><span class="slabe" data-t="{t[1]}">{pod}</span></span>{stitek}</button>')
    # 1 · Výběr: jediné místo, kde se vybírá
    vyber_telo = hud('<div><h1 class="na-radek">Tvá obloha</h1><p class="slabe na-radek">2 z 88 · 3 kousky připravené</p></div>', SVETLO(212) + menu) + f"""
<div class="list-pozadi nad-scenou"><div class="list" role="dialog" aria-labelledby="n">
  <div class="hlava-listu"><h2 id="n" data-t="vyberH">Co spojíš teď?</h2></div>
  <p class="slabe podnadpis" data-t="vyberP">Vyber souhvězdí. Kousky na něj čekají v zásobníku.</p>
  <div role="radiogroup" aria-labelledby="n">
  {volba("Ari", "Beran", "rozkreslené · zbývá 1 kousek", '<span class="stitek aktivni" data-t="rozk">1 ze 2</span>', True, ("ber", "berS", ""))}
  {volba("Per", "Perseus", "8 hvězd · nad severovýchodem", "", False, ("per", "perS", ""))}
  {volba("And", "Andromeda", "14 hvězd · nad severovýchodem", "", False, ("and", "andS", ""))}
  </div>
  <a class="radek" href="3-atlas.html"><span style="flex:1" data-t="vse">Všechna souhvězdí</span>{ik("dal")}</a>
  <div class="tlacitka akce-dole"><a class="tlacitko hlavni" href="2-vysledek.html" data-t="spojit">Spojit: Beran</a></div>
</div></div>"""
    vyber_js = mapa("Ari", "['Cas']") + P + " P('Per', 0); P('Ari', 1); P('And', 0);"
    strana("1-vyber.html", "1 · Výběr: Co spojíš teď?", vyber_telo, vyber_js, texty=TEXTY_RD)
    # 2 · Výsledek: sbalený detent, jedno hlavní tlačítko
    strana("2-vysledek.html", "2 · Výsledek (sbalený detent)", hud('<div><h1 class="na-radek">Tvá obloha</h1><p class="slabe na-radek">3 z 88</p></div>', SVETLO(286) + menu) + f"""
<div class="list-pozadi nad-scenou"><div class="list nizky" role="region" aria-labelledby="n">
  <div class="hlava-listu"><h2 id="n">Hotovo: Perseus</h2><span class="stitek ok"><span class="tecka"></span>Karta odemčená</span></div>
  <p class="podnadpis"><span class="hvezdicky" role="img" aria-label="2 ze 3 hvězdiček"><svg class="plna" aria-hidden="true"><use href="../spolecne/ikony-navrh.svg#hvezda"/></svg><svg class="plna" aria-hidden="true"><use href="../spolecne/ikony-navrh.svg#hvezda"/></svg><svg class="prazdna" aria-hidden="true"><use href="../spolecne/ikony-navrh.svg#hvezda"/></svg></span> +74 světla · 3 z 88</p>
  <div class="tlacitka"><a class="tlacitko hlavni" href="4-karta.html">Otevřít kartu</a></div>
  <p class="slabe" style="text-align:center;margin:var(--m-2) 0 0">Tažením nahoru: podrobnosti, sdílení, Dobrou noc</p>
</div></div>""", "MO.pozadi(p, { ridke: true }); var m = MO.oblast(p, { max: p.W * 0.40 }), z = 2.0, s = MIR.souhvezdi.filter(function (x) { return x.id === 'Per'; })[0].stred, R = m.R * z; MO.mapa(p, { cx: m.cx - s[0] * R, cy: m.cy - s[1] * R, R: R, cerstve: 'Per', hotovo: ['Cas', 'Ari'], popisky: true });")
    # 3 · Atlas jako celá obrazovka (šablona Seznam), stavy jednou legendou
    def r(idc, nazev, pod, stitek, cls=""):
        return f'<a class="radek {cls}" href="4-karta.html"><canvas id="o-{idc}" aria-hidden="true"></canvas><span class="co">{nazev}<br><span class="slabe">{pod}</span></span>{stitek}{ik("dal")}</a>'
    zapis(d + "3-atlas.html", stranka("Mirasky · redesign · 3 · Souhvězdí (celá obrazovka)", f"""
<main class="obrazovka cela" data-sablona="seznam"><div class="atlas-obr">
  <header class="hlavicka-pod" style="padding:0"><a class="tlacitko ikonove" href="1-vyber.html" aria-label="Zpět na oblohu">{ik("zpet")}</a><h1 style="margin:0">Souhvězdí · 3 z 88</h1></header>
  <label class="pole"><span>Najít souhvězdí</span><input type="search" placeholder="Třeba Velký vůz" autocomplete="off"></label>
  <div class="prepinac" role="group" aria-label="Zobrazit"><button type="button" aria-pressed="true">Vše</button><button type="button" aria-pressed="false">Rozkreslená</button><button type="button" aria-pressed="false">Hotová</button></div>
  <h2 class="oddil">Dnes nad tebou · 3 z 8</h2>
  <section class="karta">
    {r("Per", "Perseus", "hotovo · 2 hvězdičky", '<span class="stitek ok"><span class="tecka"></span>Karta</span>')}
    {r("Cas", "Kasiopeja", "hotovo · karta zamčená", '<span class="stitek">Nakreslit znovu</span>')}
    {r("Ari", "Beran", "kousek 1 ze 2", '<span class="stitek aktivni">1 ze 2</span>')}
    {r("Tau", "Býk", "3 kousky · nad jihovýchodem", "")}
  </section>
  <h2 class="oddil">Zvěrokruh · zavřená skupina</h2>
  <section class="karta">
    <p style="margin-top:0">Otevře se za 50 světla po 3 souhvězdích z Dnes nad tebou. Zbývá 1.</p>
    {r("Gem", "Blíženci", "zavřená skupina", "", "zavrene")}
  </section>
</div></main>""", "<script>addEventListener('load', function () { " + P + " ['Cas','Per','Ari','Tau','Gem'].forEach(function (i, k) { P(i, [3,3,1,0,0][k]); }); });</script>", styl=STYL_RD + STYL_KARTA, scena=True))
    # 4 · Karta: detail s jednou hlavní akcí
    zapis(d + "4-karta.html", stranka("Mirasky · redesign · 4 · Karta (detail)", f"""
<main class="obrazovka cela karta-souhvezdi" data-sablona="detail"><div class="atlas-obr">
  <header class="hlavicka-pod" style="padding:0"><a class="tlacitko ikonove" href="1-vyber.html" aria-label="Zpět">{ik("zpet")}</a><h1 style="margin:0">Perseus</h1><span class="stitek ok" style="margin-inline-start:auto"><span class="tecka"></span>Odemčená</span></header>
  <section class="karta">
    <canvas class="portret" id="o-Per" aria-label="Perseus, celé spojené"></canvas>
    <p style="margin:0">Dnes vidět celou noc, nejvýš ve 21:30 nad severovýchodem.</p>
    <div class="tlacitka"><a class="tlacitko hlavni" href="1-vyber.html">Spojit další souhvězdí</a><a class="tlacitko jemne" href="#">Ukázat na obloze</a></div>
  </section>
  <h2 class="oddil">Příběh</h2>
  <section class="karta"><p style="margin:0">Hrdina, který přinesl hlavu Medúsy. Na obloze stojí vedle Andromedy, kterou zachránil.</p></section>
</div></main>""", "<script>addEventListener('load', function () { " + P + " P('Per', 3); });</script>", styl=STYL_RD + STYL_KARTA, scena=True))


# ---------------------------------------------------------------- Prémiové oblohy (20. 12.)
STYL_PR = """
.radek canvas { width: 56px; height: 56px; flex: none; border-radius: var(--zaobleni-m); background: var(--noc); }
.radek .cena { font-weight: 700; white-space: nowrap; color: var(--text); }
.radek .co { flex: 1; min-width: 0; }
.radek .stav { display: block; margin-top: var(--m-1); }
.nahled-oblohy { display: block; width: 100%; aspect-ratio: 16 / 10; border-radius: var(--zaobleni-l); background: var(--noc); }
.pozn { font-size: var(--vel-s); margin: var(--m-2) 0 0; }
.obsah-balicku { columns: 2; column-gap: var(--m-4); margin: 0; padding-inline-start: 1.1em; }
.atlas-obr { padding-bottom: calc(var(--m-6) + 72px); }
"""

def premium():
    d = "premium/"
    P = "var P = function (id, hot) { var c = document.getElementById('o-' + id); if (c) MO.portret(MO.platno(c), { id: id, hotovo: hot, bezPozadi: c.clientWidth < 100, okraj: c.clientWidth < 100 ? 14 : 48 }); };"
    def r(cid, nazev, pod, vpravo, href="2-detail.html"):
        return (f'<a class="radek" href="{href}"><canvas id="o-{cid}" aria-hidden="true"></canvas>'
                f'<span class="co">{nazev}<br><span class="slabe">{pod}</span><span class="stav">{vpravo}</span></span>{ik("dal")}</a>')
    cena = lambda c: f'<span class="cena">{c}</span>'
    # 1 · Oblohy: šablona Seznam
    zapis(d + "1-oblohy.html", stranka("Mirasky · Oblohy · 1 · Seznam", f"""
<main class="obrazovka cela" data-sablona="seznam"><div class="atlas-obr">
  <header class="hlavicka-pod" style="padding:0"><a class="tlacitko ikonove" href="3-hra.html" aria-label="Zpět na oblohu">{ik("zpet")}</a><h1 style="margin:0">Oblohy</h1></header>
  <p class="slabe" style="margin:0">Jiné nebe ke stejné hře. Každá obloha se platí jednou, bez předplatného.</p>
  <h2 class="oddil">Tvoje</h2>
  <section class="karta">
    {r("Cas", "Základní nebe", "88 souhvězdí · zdarma", '<span class="stitek ok"><span class="tecka"></span>Hraješ</span>', "3-hra.html")}
    {r("Lyr", "Moje noc", "nebe k datu a místu, s planetami", '<span class="stitek">Koupeno</span>', "4-moje-noc.html")}
  </section>
  <h2 class="oddil">Další oblohy</h2>
  <section class="karta">
    {r("Per", "Řecké mýty I", "12 souhvězdí s příběhy", cena("59 Kč"))}
    {r("Dra", "Nebe starých kultur", "čínská obloha a Ptolemaios", cena("119 Kč"))}
    {r("Cyg", "Slavné noci", "4 noci z historie", cena("59 Kč"))}
    {r("Peg", "Hvězdy Vlastního světa I", "12 nových souhvězdí", cena("89 Kč"))}
  </section>
  <section class="karta">
    {r("Ori", "Celé nebe", "všechny oblohy vydané v Mirasky", cena("299 Kč"))}
    <p class="slabe pozn">Platí se celá cena, i když už nějakou oblohu máš.</p>
  </section>
  <div class="tlacitka"><button class="tlacitko jemne" type="button">Obnovit nákupy</button></div>
  <p class="slabe pozn">Cenu v tvé měně ukazuje App Store nebo Google Play. Světlo se za peníze koupit nedá.</p>
</div></main>""", "<script>addEventListener('load', function () { " + P + " ['Cas','Lyr','Per','Dra','Cyg','Peg','Ori'].forEach(function (i) { P(i, 3); }); });</script>", styl=STYL_RD + STYL_KARTA + STYL_PR, scena=True))
    # 2 · Detail balíčku: šablona Detail, jedna hlavní akce s cenou
    jmena = ["Perseus", "Andromeda", "Kasiopeja", "Kefeus", "Orion", "Herkules", "Lyra", "Labuť", "Drak", "Pegas", "Býk", "Blíženci"]
    zapis(d + "2-detail.html", stranka("Mirasky · Oblohy · 2 · Detail", f"""
<main class="obrazovka cela" data-sablona="detail"><div class="atlas-obr">
  <header class="hlavicka-pod" style="padding:0"><a class="tlacitko ikonove" href="1-oblohy.html" aria-label="Zpět na Oblohy">{ik("zpet")}</a><h1 style="margin:0">Řecké mýty I</h1></header>
  <section class="karta">
    <canvas class="nahled-oblohy" id="o-Per" aria-label="Náhled: Perseus z balíčku Řecké mýty"></canvas>
    <p style="margin:0">Jiné obrazce než v Základním nebi: celé postavy, jak je kreslil Aratos, třeba Perseus s mečem a hlavou Medúsy. 12 nových karet s delším příběhem podle Ovidia a Hygina a s prameny.</p>
    <div class="tlacitka"><button class="tlacitko hlavni" type="button">Koupit za 59 Kč</button><a class="tlacitko jemne" href="3-hra.html">Ukázka: Perseus podle Arata</a></div>
    <p class="slabe pozn">Jednorázový nákup přes App Store. Na dalším telefonu stačí Obnovit nákupy.</p>
  </section>
  <h2 class="oddil">Co je uvnitř</h2>
  <section class="karta"><ul class="obsah-balicku">{"".join(f"<li>{j}</li>" for j in jmena)}</ul></section>
  <h2 class="oddil">Prameny</h2>
  <section class="karta"><p style="margin:0" class="slabe">Ovidius, Fasti; Hyginus, Astronomica; Aratos, Phainomena. Anglické překlady z volných děl, české texty vlastní.</p></section>
</div></main>""", "<script>addEventListener('load', function () { " + P + " P('Per', 3); });</script>", styl=STYL_RD + STYL_KARTA + STYL_PR, scena=True))
    # 3 · Hra na prémiové obloze: stejný výběr, přepnutí oblohy jedním řádkem
    menu = f'<a class="tlacitko ikonove" href="#" aria-label="Menu">{ik("menu", True)}</a>'
    def volba(idc, nazev, pod, stitek, zvol=False):
        return (f'<button class="volba" role="radio" aria-checked="{"true" if zvol else "false"}" type="button">'
                f'<canvas id="o-{idc}" aria-hidden="true"></canvas><span class="co"><b>{nazev}</b><span class="slabe">{pod}</span></span>{stitek}</button>')
    telo = hud('<div><h1 class="na-radek">Řecké mýty</h1><p class="slabe na-radek">2 z 12 · 3 kousky připravené</p></div>', SVETLO(212) + menu) + f"""
<div class="list-pozadi nad-scenou"><div class="list" role="dialog" aria-labelledby="n">
  <div class="hlava-listu"><h2 id="n">Co spojíš teď?</h2></div>
  <a class="radek" href="1-oblohy.html"><span style="flex:1">Obloha: Řecké mýty</span><span class="slabe">změnit</span>{ik("dal")}</a>
  <div role="radiogroup" aria-labelledby="n">
  {volba("Per", "Perseus", "rozkreslené · zbývá 1 kousek", '<span class="stitek aktivni">1 ze 2</span>', True)}
  {volba("Her", "Herkules", "příběh: dvanáct prací", "")}
  {volba("Lyr", "Lyra", "příběh: Orfeus", "")}
  </div>
  <div class="tlacitka akce-dole"><a class="tlacitko hlavni" href="#">Spojit: Perseus</a></div>
</div></div>"""
    js = "MO.pozadi(p, { ridke: true }); var m = MO.oblast(p, { max: p.W * 0.40 }); m.cy = Math.min(m.cy, p.H * 0.30); MO.mapa(p, { cx: m.cx, cy: m.cy, R: m.R * 0.86, zvyraznit: 'Per', hotovo: ['And', 'Cas'], tier: 1, popisky: true }); " + P + " P('Per', 1); P('Her', 0); P('Lyr', 0);"
    zapis(d + "3-hra.html", stranka("Mirasky · Oblohy · 3 · Hra na prémiové obloze", scena(telo), kresli(js), styl=STYL_C + STYL_OB + STYL_KVIZ + STYL_RD))
    # 4 · Moje noc: šablona Formulář, data zůstávají v telefonu
    zapis(d + "4-moje-noc.html", stranka("Mirasky · Oblohy · 4 · Moje noc", f"""
<main class="obrazovka cela" data-sablona="formular"><div class="atlas-obr">
  <header class="hlavicka-pod" style="padding:0"><a class="tlacitko ikonove" href="1-oblohy.html" aria-label="Zpět na Oblohy">{ik("zpet")}</a><h1 style="margin:0">Moje noc</h1></header>
  <p class="slabe" style="margin:0">Nebe přesně tak, jak bylo nad místem v danou noc. Datum a místo zůstávají v telefonu.</p>
  <label class="pole"><span>Datum</span><input type="date" value="2019-06-21"></label>
  <label class="pole"><span>Čas</span><input type="time" value="22:30"></label>
  <label class="pole"><span>Místo</span><input type="search" placeholder="Město nebo obec" value="Brno"></label>
  <p class="slabe pozn">Roky 1550 až 2650.</p>
  <div class="tlacitka"><button class="tlacitko hlavni" type="button">Ukázat moji noc</button></div>
</div></main>""", "", styl=STYL_RD + STYL_KARTA + STYL_PR, scena=True))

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
            R("prvni.html", "První spuštění, stupeň 1", "den 1"), R("prvni-vysledek.html", "První výsledek, celý Beran"), R("mapa-prvni.html", "Mapa první den"), R("druha.html", "Druhá návštěva (pak souhlasy)"), R("druha-vysledek.html", "Druhý výsledek, Jasná noc zapnutá"),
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
    c += karta("C · Přání z telefonu (18. 12.)", "Přiblížení a otočení oblohy, karta souhvězdí, výběr dalšího souhvězdí, kratší čekání, upozornění a poloha. Popis v DETAIL.md, oddíl Přání z telefonu.", [
        R("mapa-pohled.html", "Mapa přiblížená a otočená, výběr", "64 px"), R("mapa-pohled.html?lang=ar", "Mapa přiblížená · arabsky", "RTL"),
        R("tah-pohled.html", "Tah na přiblíženém nebi, tlačítka pohledu", "64 px"),
        R("karta.html", "Karta souhvězdí · Orion"), R("karta.html?lang=ar", "Karta · arabsky", "RTL"), R("karta.html?lang=ja", "Karta · japonsky"),
        R("karta-nova.html", "Karta · Malý lev, nezačaté", "prázdné oddíly"), R("atlas-skupina.html", "Atlas · souhvězdí skupiny → karta"),
        R("notifikace.html", "Žádost o upozornění (Dobrou noc 1. návštěvy)"), R("vyber.html", "Vyber si další souhvězdí (1. den)"),
        R("cekani.html", "Čekání na další kousek (rytmus A)"), R("poloha.html", "Žádost o polohu (první vlastní otevření mapy)"),
        radek("spolecne/nastaveni.html", "Nastavení · upozornění a tlačítka pohledu")])
    O = lambda h, t, v="": radek("onboarding/" + h, t, v)
    c += karta("Onboarding (19. 12.)", "Prvních 10 minut a 2. a 3. návštěva. Popis v ONBOARDING.md. Na nebi klepni kamkoli a tok jde dál.", [
        O("1-start.html", "1 · Start: rovnou tah"), O("2-mimo.html", "2 · Dotek mimo hvězdu"), O("3-zvednuti.html", "3 · Prst zvednutý uprostřed"),
        O("4-svetlo.html", "4 · Světlo vzniklo"), O("5-beran.html", "5 · Beran celý, karta odemčená"), O("5b-znovu.html", "5b · Pod 1 hvězdičkou: nakreslit znovu"),
        O("6-navrat.html", "6 · Zásobník prázdný: návrat"), O("7-upozorneni.html", "7 · Upozornění: vlastní vysvětlení"),
        O("8-druha.html", "8 · 2. návštěva: vítej zpátky"), O("9-vymena.html", "9 · První výměna světla"), O("10-hledani.html", "10 · 3. návštěva: hledání"), O("11-navrat3.html", "11 · 3. návštěva: poslední nabídka upozornění")])
    K = lambda h, t: radek("kviz/" + h, t, "")
    c += karta("Kvíz při návratu (19. 12.)", "Tři otázky z hotových souhvězdí. Popis v KVIZ.md.", [
        K("1-obrys.html", "1 · Obrys → jméno"), K("2-jmeno.html", "2 · Jméno → obrys, po chybě"), K("3-mapa.html", "3 · Kde je na obloze"), K("4-hotovo.html", "4 · Hotovo a odměna")])
    RD = lambda h, t: radek("redesign/" + h, t, "")
    c += karta("Redesign listů (19. 12.)", "Jedno místo výběru, jeden list, jedno hlavní tlačítko. Popis v REDESIGN-LISTY.md.", [
        RD("1-vyber.html", "1 · Co spojíš teď? (výběr)"), RD("1-vyber.html?lang=ar", "1 · totéž arabsky (RTL)"), RD("2-vysledek.html", "2 · Výsledek, sbalený"), RD("3-atlas.html", "3 · Souhvězdí (celá obrazovka)"), RD("4-karta.html", "4 · Karta s jednou hlavní akcí")])
    PR = lambda h, t: radek("premium/" + h, t, "")
    c += karta("Prémiové oblohy (20. 12.)", "Obchod Oblohy, detail balíčku, hra na jiné obloze a Moje noc. Popis v PREMIUM.md.", [
        PR("1-oblohy.html", "1 · Oblohy (seznam)"), PR("2-detail.html", "2 · Řecké mýty I (detail)"), PR("3-hra.html", "3 · Hra na prémiové obloze"), PR("4-moje-noc.html", "4 · Moje noc (formulář)")])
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
    smer_a(); smer_b(); smer_c(); smer_c_detail(); smer_c_prani(); onboarding(); kviz(); redesign(); premium(); slupka(); index()
    print("hotovo:", KOREN)
