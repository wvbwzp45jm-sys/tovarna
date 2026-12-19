"""Finální ikona Mirasky, směr B (okno do oblohy). Barvy jen z tokenů Smaragdu."""
import os, subprocess
T = dict(noc="#121A2A", pozadi_tm="#0E1418", plocha2="#222E46", linka="#2C3852",
         srst_sv="#B7C4CF", sodik="#F2992E", oci="#2FB565", oci_z="#7BE3A2", text="#EEE6D3",
         srst="#7D8E9C", zornice="#142027", tlapky="#C08A9A")
OUT = os.path.join(os.path.dirname(__file__), "..", "ikona", "final")
OKNO = "M290 696 L290 418 A222 222 0 0 1 734 418 L734 696 Z"
HV = [(392, 600, 46), (632, 548, 46)]          # dvě menší hvězdy
JISKRA = (500, 404, 104)                       # největší hvězda jako 4cípá jiskra
CARA = "M392 600 L500 404 L632 548"

def okno(fill, ram, pricky):
    s = f'<path d="{OKNO}" fill="{fill}" stroke="{ram}" stroke-width="56" stroke-linejoin="round"/>'
    return s
def parapet(c): return f'<rect x="258" y="688" width="508" height="66" rx="12" fill="{c}"/>'
def jiskra_d(x, y, r, k=0.22):
    q = r * k
    return (f"M{x} {y-r} Q{x+q} {y-q} {x+r} {y} Q{x+q} {y+q} {x} {y+r} Q{x-q} {y+q} {x-r} {y} Q{x-q} {y-q} {x} {y-r}Z")
def souhvezdi(cara, hv, sila=32, zmensi=0):
    x, y, r = JISKRA
    return (f'<path d="{CARA}" fill="none" stroke="{cara}" stroke-width="{sila}" stroke-linecap="round" stroke-linejoin="round"/>'
            + "".join(f'<circle cx="{a}" cy="{b}" r="{c - zmensi}" fill="{hv}"/>' for a, b, c in HV)
            + f'<path d="{jiskra_d(x, y, r - 2 * zmensi)}" fill="{hv}"/>')
def svg(body, bg=None, scale=1.0):
    g = body if scale == 1 else f'<g transform="translate(512 512) scale({scale}) translate(-512 -512)">{body}</g>'
    b = f'<rect width="1024" height="1024" fill="{bg}"/>' if bg else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" width="1024" height="1024">{b}{g}</svg>\n'

POPREDI = okno(T["plocha2"], T["srst_sv"], T["linka"]) + parapet(T["sodik"]) + souhvezdi(T["oci"], T["oci_z"])
POPREDI_TM = okno(T["plocha2"], T["srst_sv"], None) + parapet(T["sodik"]) + souhvezdi(T["oci"], T["oci_z"])
MONO = okno("none", T["text"], None) + parapet(T["text"]) + souhvezdi(T["text"], T["text"], sila=24, zmensi=8)  # vlastní kresba: menší body, větší mezery
ANDROID = 0.86   # rohy parapetu (r 345) × 0,86 = 297 < 313 (kruh 66 dp ze 108 dp)
SPLASH = 0.80    # Android 12+: obsah ikony v kruhu 2/3

def znak(x, y, v):  # znak Minie (znak.svg, viewBox 14 8 72 84), výška v
    k = v / 84
    return (f'<g transform="translate({x} {y}) scale({k}) translate(-14 -8)"><g fill="{T["srst"]}"><circle cx="50" cy="58" r="30"/>'
            f'<path d="M21 50 25 14 49 33zM79 50 75 14 51 33z"/></g><path d="M30 57q8-9 16 0-8 9-16 0zM54 57q8-9 16 0-8 9-16 0z" fill="{T["oci"]}"/>'
            f'<rect x="36.6" y="51" width="2.8" height="12" rx="1.4" fill="{T["zornice"]}"/><rect x="60.6" y="51" width="2.8" height="12" rx="1.4" fill="{T["zornice"]}"/>'
            f'<path d="M46.5 69h7L50 73z" fill="{T["tlapky"]}"/></g>')

def splash(w, h):  # w × h v bodech, motiv 1/3 šířky uprostřed, znak 40 bodů dole
    m = w / 2; k = m / 1024 / SPLASH
    zv = 40; zs = zv * 72 / 84
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w*3}" height="{h*3}"><rect width="{w}" height="{h}" fill="{T["noc"]}"/>'
            f'<g transform="translate({w/2 - 512*k} {h/2 - 512*k}) scale({k})">{svg_body_scaled(SPLASH)}</g>'
            f'{znak(w/2 - zs/2, h - 48 - zv, zv)}</svg>\n')
def svg_body_scaled(s): return f'<g transform="translate(512 512) scale({s}) translate(-512 -512)">{POPREDI}</g>'

def vd(nazev, body_parts, scale):
    """Android VectorDrawable 108 dp: obdélníky/kruhy převedené na cesty."""
    k = 108 / 1024 * scale; o = 54 - 512 * k
    p = lambda d, **a: '  <path android:pathData="%s" %s/>' % (d, " ".join(f'android:{n}="{v}"' for n, v in a.items()))
    def kruh(x, y, r): return f"M{x-r},{y} a{r},{r} 0 1,0 {2*r},0 a{r},{r} 0 1,0 {-2*r},0z"
    rad = []
    for t, d, a in body_parts: rad.append(p(d, **a))
    return (f'<vector xmlns:android="http://schemas.android.com/apk/res/android" android:width="108dp" android:height="108dp" android:viewportWidth="1024" android:viewportHeight="1024">\n'
            f' <group android:scaleX="{scale}" android:scaleY="{scale}" android:pivotX="512" android:pivotY="512">\n' + "\n".join(rad) + "\n </group>\n</vector>\n"), kruh

def vd_casti(fill, ram, pricky, par, cara, hv):
    kruh = lambda x, y, r: f"M{x-r},{y} a{r},{r} 0 1,0 {2*r},0 a{r},{r} 0 1,0 {-2*r},0z"
    c = []
    okno_a = dict(strokeColor=ram, strokeWidth="56", strokeLineJoin="round")
    if fill != "none": okno_a["fillColor"] = fill
    c.append(("o", OKNO, okno_a))
    c.append(("s", "M270,688 h484 a12,12 0 0 1 12,12 v42 a12,12 0 0 1 -12,12 h-484 a12,12 0 0 1 -12,-12 v-42 a12,12 0 0 1 12,-12z", dict(fillColor=par)))
    z = 8 if fill == "none" else 0
    c.append(("c", CARA, dict(strokeColor=cara, strokeWidth="24" if z else "32", strokeLineCap="round", strokeLineJoin="round")))
    for x, y, r in HV: c.append(("h", kruh(x, y, r - z), dict(fillColor=hv)))
    jx, jy, jr = JISKRA; c.append(("j", jiskra_d(jx, jy, jr - 2 * z), dict(fillColor=hv)))
    return c

def zapis(jm, obsah):
    with open(os.path.join(OUT, jm), "w") as f: f.write(obsah)
def png(jm, px, alfa=True):
    src = os.path.join(OUT, jm); dst = os.path.join(OUT, jm.replace(".svg", f"-{px}.png"))
    cmd = ["magick", "-background", "none", "-density", str(72 * px / 1024 * 3), src, "-resize", f"{px}x{px}"]
    if not alfa: cmd += ["-background", T["noc"], "-alpha", "remove", "-alpha", "off"]
    subprocess.run(cmd + ["-depth", "8", dst], check=True)

os.makedirs(OUT, exist_ok=True)
# iOS: plochý čtverec + vrstvy pro Icon Composer
zapis("ios-ikona.svg", svg(POPREDI, T["noc"]))
zapis("ios-tmava.svg", svg(POPREDI_TM, T["pozadi_tm"]))
zapis("ios-tonovana.svg", svg(MONO))
zapis("ios-vrstva-1-pozadi.svg", svg("", T["noc"]))
zapis("ios-vrstva-2-okno.svg", svg(okno(T["plocha2"], T["srst_sv"], T["linka"]) + parapet(T["sodik"])))
zapis("ios-vrstva-3-souhvezdi.svg", svg(souhvezdi(T["oci"], T["oci_z"])))
# Android adaptivní a mono
zapis("android-popredi.svg", svg(POPREDI, scale=ANDROID))
zapis("android-pozadi.svg", svg("", T["noc"]))
zapis("android-mono.svg", svg(MONO, scale=ANDROID))
zapis("mono.svg", svg(MONO))
zapis("play.svg", svg(POPREDI, T["noc"]))
for jm, casti in [("ic_launcher_foreground.xml", vd_casti(T["plocha2"], T["srst_sv"], T["linka"], T["sodik"], T["oci"], T["oci_z"])),
                  ("ic_launcher_monochrome.xml", vd_casti("none", "#FFFFFFFF", None, "#FFFFFFFF", "#FFFFFFFF", "#FFFFFFFF"))]:
    zapis(jm, vd(jm, casti, ANDROID)[0])
zapis("ic_launcher_background.xml", f'<?xml version="1.0" encoding="utf-8"?>\n<!-- --noc -->\n<color xmlns:android="http://schemas.android.com/apk/res/android">{T["noc"]}</color>\n')
zapis("ic_launcher.xml", '<?xml version="1.0" encoding="utf-8"?>\n<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">\n  <background android:drawable="@color/ic_launcher_background"/>\n  <foreground android:drawable="@drawable/ic_launcher_foreground"/>\n  <monochrome android:drawable="@drawable/ic_launcher_monochrome"/>\n</adaptive-icon>\n')
# Splash
zapis("splash-ikona.svg", svg(POPREDI, scale=SPLASH))
zv = 64; zapis("splash-znacka.svg", f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 80" width="600" height="240">{znak(100 - zv*72/84/2, 8, zv)}</svg>\n')
zapis("splash-ios.svg", splash(390, 844))
zapis("splash-android.svg", splash(412, 915))
for jm, px, a in [("ios-ikona.svg", 1024, False), ("ios-tmava.svg", 1024, False), ("ios-tonovana.svg", 1024, True),
                  ("ios-ikona.svg", 180, False), ("android-popredi.svg", 432, True), ("android-pozadi.svg", 432, False),
                  ("android-mono.svg", 432, True), ("play.svg", 512, False), ("splash-ikona.svg", 432, True)]:
    png(jm, px, a)
for jm in ("splash-ios.svg", "splash-android.svg"):
    subprocess.run(["magick", "-density", "96", os.path.join(OUT, jm), "-depth", "8", os.path.join(OUT, jm.replace(".svg", ".png"))], check=True)
print("hotovo", OUT)
