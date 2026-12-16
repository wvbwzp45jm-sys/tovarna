#!/usr/bin/env python3
"""Generátor náčrtů směru Domova (varianty A, B, C) ze skutečných dat /api/prehled. Verze 2 (po B2).
Použití: python3 generuj-nacrty.py prehled.json [cilova_slozka]
Vyrobí domov-a|b|c/index.html a domov-a/nejhorsi-den.html (2 dnešní věci + hláška, data upravená jen v náčrtu)."""
import json, re, sys, html, os, copy
from datetime import date

D0 = json.load(open(sys.argv[1]))
VYSTUP = sys.argv[2] if len(sys.argv) > 2 else os.path.expanduser("~/minie/projekty/tovarna/nahledy")

EMOJI = re.compile("[\U0001F000-\U0001FAFF☀-➿⬀-⯿️‍⃣]")
def cisty(t):
    return re.sub(r"\s+", " ", EMOJI.sub("", t).replace("`", "")).strip()
e = lambda t: html.escape(str(t))
NB = " "
kc = lambda n: f"{n:,.0f}".replace(",", NB) + NB + "Kč"
cislo = lambda n: f"{n:,}".replace(",", NB)
ik = lambda i: f'<svg class="ikona" aria-hidden="true"><use href="/design-system/ikony.svg#{i}"/></svg>'
DNY = ["po", "út", "st", "čt", "pá", "so", "ne"]
POPIS = {"mostly cloudy": "oblačno", "cloudy": "zataženo", "partly cloudy": "polojasno", "clear": "jasno", "sunny": "slunečno", "rain": "déšť"}


def priprav(d):
    """Z API odvodí vše, co náčrty potřebují. Nic nepřeformulovává, jen zkracuje a třídí."""
    m = {}
    ted = date.fromisoformat(d["ted"][:10]); m["ted"] = ted
    p = re.search(r"max ([\d,]+).*?min ([\d,]+).*?°C,([^,]+)", d["pocasi"])
    mx, mn = (round(float(x.replace(",", "."))) for x in p.group(1, 2))
    m["souhrn"] = f"{DNY[ted.weekday()]} {ted.day}. {ted.month}. · {mn}–{mx}{NB}°C, {POPIS.get(p.group(3).strip().lower(), '')}"

    def datum(s):
        dd, mm, rr = [int(x) for x in s.replace(" ", "").split(".") if x]
        return date(rr, mm, dd)
    doma = {"proslo": [], "dnes": [], "tyden": [], "pozdeji": [], "opravit": []}
    for s in d["pripominky"]:
        if s["nazev"] not in ("Domácí práce", "Opravit"): continue
        for x in s["polozky"]:
            cast = cisty(x["text"]).split(" › ")
            pol = {"text": cast[-1], "nad": cast[0] if len(cast) > 1 else "", "termin": None}
            if s["nazev"] == "Opravit": doma["opravit"].append(pol); continue
            if not x["termin"]: doma["pozdeji"].append(pol); continue
            t = datum(x["termin"]); pol["termin"] = t
            if x["proslo"]: doma["proslo"].append(pol)
            elif t == ted: doma["dnes"].append(pol)
            elif (t - ted).days <= 7: doma["tyden"].append(pol)
            else: doma["pozdeji"].append(pol)
    for k in d["kalendar"]:
        r = re.match(r"(\d{1,2}:\d\d) (.*?)(?: \[.*\])?$", cisty(k))
        if not r: continue
        for x in doma["dnes"]:
            if x["text"] == r.group(2).strip(): x["cas"] = r.group(1); break
        else: doma["dnes"].append({"text": r.group(2), "cas": r.group(1), "termin": ted, "nad": ""})
    m["doma"] = doma; m["pocet_doma"] = sum(len(v) for v in doma.values())

    otevrene = [u for u in d["ukoly_vojta"] if not u["hotovo"]]
    m["otevrene"], m["hotove"] = otevrene, [u for u in d["ukoly_vojta"] if u["hotovo"]]
    sk = []
    for u in otevrene:
        n = re.sub(r"^\d+\.\s*", "", u["skupina"])
        if not sk or sk[-1][0] != n: sk.append((n, []))
        sk[-1][1].append(u)
    m["skupiny"] = sk

    probl = d["ulohy"].get("problemy") if isinstance(d.get("ulohy"), dict) else []
    probl = probl if isinstance(probl, list) else []
    m["hlasky"] = list(d.get("upozorneni") or []) + [x.get("nazev", "") for x in probl]
    return m


def nazev_ukolu(t):
    """Na Přehledu jen název úkolu: text do první dvojtečky (nebo celé, když dvojtečka není)."""
    t = cisty(t)
    return t.split(":")[0] if ":" in t[:60] else t

def datum_cz(m, x):
    t = f"{x.day}. {x.month}."
    if x.year != m["ted"].year: return t + f" {x.year}"
    return f"{DNY[x.weekday()]} {t}" if abs((x - m["ted"]).days) <= 7 else t


# ---------- společné bloky ----------
def dlazdice(d, trida="dlazdice male tri"):
    # Pravidlo (B2, S1): jediný druh čísla = skutečně získané Kč, ukazuje se jen když je > 0.
    # Nula ani odhad (Knihy očekávají 17 167 Kč) se neukazují, protože svádějí. LEGO výdělek v datech nemá.
    ziskano = {"Knihy": d["knihy"]["penize"]["vydelano"], "Soutěže": d["souteze_stat"]["celkem"]["ziskano_kc"]}
    rada = [("Knihy", "dokument", "/projekty/knizni-nakupy/"), ("Soutěže", "soutez", "#souteze"), ("LEGO", "cena", "/projekty/lego-hlidac/"),
            ("Rodokmeny", "projekty", "/projekty/rodokmen/"), ("Budovy", "domacnost", "/projekty/dum-puchlovice/"), ("Všechny", "dal", "#projekty")]
    h = f'<nav class="{trida}" aria-label="Projekty">'
    for n, i, u in rada:
        c = ziskano.get(n) or 0
        al = ' aria-label="Všechny projekty"' if n == "Všechny" else (f' aria-label="{n}, získáno {kc(c)}"' if c else "")
        h += f'<a href="{u}"{al}>{ik(i)}<b class="nazev">{n}</b>' + (f'<span>{kc(c)}</span>' if c else "") + "</a>"
    return h + "</nav>"

def hlaska(m):
    if not m["hlasky"]: return ""
    t = m["hlasky"][0] if len(m["hlasky"]) == 1 else f"{len(m['hlasky'])} věci potřebují pozornost"
    return f'<a class="hlaska pozor jedna" href="#minie">{ik("pozor")}<span>{e(cisty(t))}</span>{ik("dal")}</a>'

def hlavicka(nadpis, pod, id_h1="", obnovit=True):
    return (f'<header class="hlavicka"><div><h1{id_h1}>{nadpis}</h1><p class="slabe">{pod}</p></div>'
            + (f'<button class="tlacitko ikonove" aria-label="Obnovit">{ik("obnovit")}</button>' if obnovit else "") + "</header>")

def hlavicka_pod(nadpis, zpet="Zpět"):
    return (f'<header class="hlavicka-pod"><button class="tlacitko ikonove" aria-label="{zpet}" data-zpet>{ik("zpet")}</button>'
            f'<h1>{nadpis}</h1></header>')

def tlacitko_karty(text, href, label):
    return f'<a class="tlacitko v-zahlavi" href="{href}" aria-label="{label}">{text}</a>'

def radky_dnes(m):
    """Karta Dnes: nejvýš 2 řádky stejného typu (a.radek) a stejného tvaru „co · počet · názvy“.
    Více dnešních věcí se nesčítá do dalších řádků, ale do jednoho („Dnes 2 · A, B“)."""
    dd, pr = m["doma"]["dnes"], m["doma"]["proslo"]
    h = ""
    if dd:
        cas = dd[0].get("cas", "") if len(dd) == 1 else ""
        h += (f'<a class="radek jeden" href="#ukoly-dnes"><span class="text"><b>Dnes {len(dd)}</b> · {e(", ".join(x["text"] for x in dd))}</span>'
              f'<span class="vpravo">{cas}{ik("dal")}</span></a>')
    if pr:
        h += (f'<a class="radek prosle jeden" href="#ukoly-proslo"><span class="text"><b>Po termínu {len(pr)}</b> · {e(", ".join(x["text"] for x in pr))}</span>'
              f'<span class="vpravo">{ik("dal")}</span></a>')
    return h or '<div class="prazdne"><b>Dnes nic.</b>Užij si to.</div>'

def ukol(u, jeden=False, nazev=False):
    t = nazev_ukolu(u["text"]) if nazev else cisty(u["text"])
    return f'<label class="ukol{" jeden" if jeden else ""}"><input type="checkbox"{" checked" if u["hotovo"] else ""}><span class="text">{e(t)}</span></label>'

def karta_dnes(m):
    return f'<section class="karta"><h2>{ik("dnes")}Dnes <span class="stitek">z Připomínek</span></h2>{radky_dnes(m)}</section>'

def karta_vojta(m, odkazy=False):
    n = len(m["otevrene"])
    if odkazy:
        obsah = "".join(f'<a class="radek jeden" href="#ukoly-vojta"><span class="text">{e(nazev_ukolu(u["text"]))}</span><span class="vpravo">{ik("dal")}</span></a>' for u in m["otevrene"][:3])
    else:
        obsah = "".join(ukol(u, True, True) for u in m["otevrene"][:3])
    return (f'<section class="karta"><h2>{ik("ukol")}Pro Vojtu <span class="osoba" aria-label="Vojta">V</span>'
            f'{tlacitko_karty(f"Všechny {n}", "#ukoly-vojta", f"Všechny úkoly pro Vojtu, {n}")}</h2>{obsah}</section>')

# ---------- Úkoly ----------
def radek_doma(m, p, prosle=False):
    vpravo = p.get("cas") or (datum_cz(m, p["termin"]) if p["termin"] else "")
    nad = f'<span class="slabe"> · {e(p["nad"])}</span>' if p["nad"] else ""
    return f'<div class="radek{" prosle" if prosle else ""}"><span>{e(p["text"])}{nad}</span><span class="vpravo">{vpravo}</span></div>'

def skupina(nazev, klic, rad, pocet, sbalit=False, oddil="oddil"):
    if not pocet: return ""
    if sbalit:
        return f'<section class="skupina" id="{klic}"><div class="karta"><details><summary>{e(nazev)} ({pocet})</summary>{rad}</details></div></section>'
    return f'<section class="skupina" id="{klic}"><h3 class="{oddil}">{e(nazev)} ({pocet})</h3><div class="karta">{rad}</div></section>'

def sk_doma(m, nazev, klic, sbalit=False):
    pol = m["doma"][klic]
    return skupina(nazev, f"ukoly-{klic}", "".join(radek_doma(m, p, klic == "proslo") for p in pol), len(pol), sbalit)

def pozn_doma(d):
    cas = d["export_cas"][11:16].lstrip("0")
    return f'<p class="slabe pozn">{ik("info")}Z Připomínek, jen ke čtení · odškrtni v Připomínkách · stav z {cas}</p>'

def sk_vojta(m, sbalit_od=None):
    h = ""
    for i, (n, uu) in enumerate(m["skupiny"]):
        h += skupina(n, f"vojta-{i}", "".join(ukol(u) for u in uu), len(uu), sbalit_od is not None and i >= sbalit_od)
    h += skupina("Hotovo", "vojta-hotovo", "".join(ukol(u) for u in m["hotove"]), len(m["hotove"]), True)
    return h

def panel_nadpis(nazev, osoba):
    os_ = '<span class="osoba oba">oba</span>' if osoba == "oba" else '<span class="osoba" aria-label="Vojta">V</span>'
    return f'<h2 class="panel-nadpis">{nazev} {os_}</h2>'

def ukoly_s_prepinacem(d, m):
    """A i C: na kompaktní přepínač Doma · Pro Vojtu, od 600 px oba seznamy vedle sebe bez přepínače."""
    doma = (pozn_doma(d) + sk_doma(m, "Po termínu", "proslo") + sk_doma(m, "Dnes", "dnes") + sk_doma(m, "Tento týden", "tyden")
            + sk_doma(m, "Opravit", "opravit") + sk_doma(m, "Později", "pozdeji", True))
    return f"""<main class="obrazovka prehledova" data-sablona="seznam" data-obrazovka="ukoly" hidden>
{hlavicka('Úkoly · Doma', f'Doma {m["pocet_doma"]} · Pro Vojtu {len(m["otevrene"])}', ' id="ukoly-nadpis"', False)}
<div class="prepinac jen-kompaktni" role="group" aria-label="Seznam"><button type="button" data-volba="doma" aria-pressed="true">Doma</button><button type="button" data-volba="vojta" aria-pressed="false">Pro Vojtu</button></div>
<div class="mrizka uk-sloupce">
<div data-panel="doma">{panel_nadpis("Doma", "oba")}{doma}</div>
<div data-panel="vojta">{panel_nadpis("Pro Vojtu", "V")}{sk_vojta(m, len(m["skupiny"]) - 1)}</div>
</div>
</main>"""

def ukoly_b(d, m):
    """B: bez přepínače. Kompaktní: podle naléhavosti (dnes a prošlé doma, Pro Vojtu, později doma). Od 600 px Doma | Pro Vojtu."""
    nalehave = pozn_doma(d) + sk_doma(m, "Po termínu", "proslo") + sk_doma(m, "Dnes", "dnes")
    pozdeji = sk_doma(m, "Tento týden", "tyden", True) + sk_doma(m, "Opravit", "opravit", True) + sk_doma(m, "Později", "pozdeji", True)
    return f"""<main class="obrazovka prehledova" data-sablona="seznam" data-obrazovka="ukoly" hidden>
{hlavicka('Úkoly', f'Doma {m["pocet_doma"]} · Pro Vojtu {len(m["otevrene"])}', ' id="ukoly-nadpis"', False)}
<div class="mrizka uk-sloupce b-poradi">
<div class="b-doma">{panel_nadpis("Doma", "oba")}{nalehave}<div class="b-pozdeji-sirka">{pozdeji}</div></div>
<div class="b-vojta" id="ukoly-vojta">{panel_nadpis("Pro Vojtu", "V")}{sk_vojta(m, 1)}</div>
<div class="b-pozdeji-kompakt">{panel_nadpis("Doma později", "oba")}{pozdeji.replace('id="ukoly-', 'id="k-ukoly-')}</div>
</div>
</main>"""

# ---------- obrazovky úrovně 2 a Projekty (kvůli S4, S5: odkaz X otevře X) ----------
def obrazovka_souteze(d):
    s = d["souteze_stat"]; c = s["celkem"]
    souhrn = cisty(d["souteze"].split("\n")[0].replace("SOUHRN:", "")).strip()
    souhrn = souhrn[0].upper() + souhrn[1:]
    vyhry = "".join(f'<div class="radek"><span>{e(v["nazev"])}<span class="slabe"> · {e(v["stav"])}</span></span><span class="vpravo">{kc(v["hodnota_kc"])}</span></div>' for v in reversed(s["vyhry"]))
    return f"""<main class="obrazovka" data-sablona="detail" data-obrazovka="souteze" hidden>
{hlavicka_pod("Soutěže", "Zpět na Přehled")}
<p class="odpoved">{e(souhrn)}</p>
<section class="karta"><h2>{ik("soutez")}Výhry ({len(s["vyhry"])})</h2>{vyhry}</section>
<div class="cislice"><div><b>{cislo(c["hrano"])}</b><span>hráno</span></div><div><b>{cislo(c["cekame"])}</b><span>čeká na los</span></div><div><b>{str(c["win_rate"]).replace(".", ",")}{NB}%</b><span>úspěšnost</span></div><div><b>{kc(c["ziskano_kc"])}</b><span>získáno</span></div></div>
<p class="slabe">Náčrt: brzy výsledky, kdo hraje a graf po týdnech jsou v OBSAH.md, tady sbalené.</p>
</main>"""

def obrazovka_projekty(d, m):
    p = {x["slozka"]: x for x in d["projekty"]}
    pocet = lambda s, j: f'{p[s]["pocet"]} {j}' if p.get(s, {}).get("pocet") else ""
    rad = [("Knihy", "dokument", "/projekty/knizni-nakupy/", ""), ("Soutěže", "soutez", "#souteze", ""), ("LEGO", "cena", "/projekty/lego-hlidac/", ""),
           ("Rodokmeny", "projekty", "/projekty/rodokmen/", pocet("rodokmen", "osob")), ("Budovy", "domacnost", "/projekty/dum-puchlovice/", pocet("dum-puchlovice", "domů")),
           ("Majetek", "info", "#majetek", f'{d["majetek"]["polozek"]} věcí'), ("Náhledy z Továrny", "hra", "/projekty/tovarna/", "")]
    radky = "".join(f'<a class="radek" href="{u}"><span class="s-ikonou">{ik(i)}{n}</span><span class="vpravo">{v}{ik("dal")}</span></a>' for n, i, u, v in rad)
    upoz = len(m["hlasky"])
    stav = f"{upoz} {'upozornění'}" if upoz else "vše běží"
    return f"""<main class="obrazovka" data-sablona="seznam" data-obrazovka="projekty" hidden>
{hlavicka("Projekty", "Všechno, co Minie a Vojta staví", "", False)}
<section class="karta">{radky}</section>
<h2 class="oddil">Minie</h2>
<section class="karta"><a class="radek" href="#minie"><span class="s-ikonou">{ik("rutiny")}Stav Minie</span><span class="vpravo">{stav}{ik("dal")}</span></a></section>
</main>"""

def obrazovka_minie(d, m):
    u = d["ulohy"]; cl = u["claude"]["ulohy"]; ld = u["launchd"]["rutiny"]
    spatne = [x for x in cl + ld if x.get("stav") != "ok"]
    cas = u["claude"]["cas"][11:16].lstrip("0")
    odp = ("Rutiny běží" if not spatne else f"{len(spatne)} rutin potřebuje pozornost") + f" · kontrola {cas}"
    upoz = "".join(f'<div class="hlaska pozor">{ik("pozor")}<span>{e(cisty(t))}</span></div>' for t in m["hlasky"])
    lim = d.get("limity")
    limity = (f'<div class="radek"><span>Limity Claude</span><span class="vpravo">5h: zbývá {lim["pet_hodin_zbyva"]}{NB}% (do {lim["pet_hodin_do"]}) · týden: zbývá {lim["tyden_zbyva"]}{NB}%</span></div>'
              if isinstance(lim, dict) else "")  # bez pole `limity` se řádek nevykreslí vůbec
    seznam = lambda xx: "".join(f'<div class="radek"><span>{e(cisty(x["nazev"]))}</span><span class="vpravo">{e(x.get("kdy", ""))}</span></div>' for x in xx)
    return f"""<main class="obrazovka" data-sablona="detail" data-obrazovka="minie" hidden>
{hlavicka_pod("Stav Minie")}
<p class="odpoved">{e(odp)}</p>
{upoz}
{f'<section class="karta">{limity}</section>' if limity else ''}
<section class="karta"><details><summary>Úlohy Minie ({len(cl)})</summary>{seznam(cl)}</details></section>
<section class="karta"><details><summary>Rutiny Macu ({len(ld)})</summary>{seznam(ld)}</details></section>
</main>"""

def obrazovka_jine():
    return ('<main class="obrazovka" data-sablona="stav" data-obrazovka="jine" hidden>'
            '<header class="hlavicka"><div><h1 id="jine-nadpis">Nákupy</h1></div></header>'
            f'<div class="karta"><div class="prazdne">{ik("info")}<b>Mimo náčrt směru</b>Tahle obrazovka se mezi variantami neliší, je popsaná v OBSAH.md.</div></div></main>')

def lista():
    cile = [("prehled", "kocka", "Přehled"), ("ukoly", "ukol", "Úkoly"), ("nakupy", "nakupy", "Nákupy"), ("projekty", "projekty", "Projekty")]
    return '<nav class="lista" aria-label="Sekce">' + "".join(f'<a href="#{k}" data-cil="{k}">{ik(i)}{n}</a>' for k, i, n in cile) + "</nav>"


CSS = """
/* Lepidlo náčrtu: jen tokeny Smaragdu. Každé pravidlo je v SMER.md, oddíl „Odchylky pro správce DS“ (O1–O7). */
[hidden] { display: none !important; }
/* O3: zkrácení na 1 řádek */
.jeden { min-width: 0; }
.jeden .text { flex: 1; min-width: 0; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
a.radek .vpravo { display: inline-flex; align-items: center; gap: var(--m-1); }
a.radek .vpravo .ikona, a.radek > .ikona { width: 16px; height: 16px; }
a.radek.prosle, a.radek.prosle .ikona { color: var(--chyba); }
/* O2: hláška jako odkaz na 1 řádek */
.hlaska.jedna { color: var(--text); text-decoration: none; align-items: center; min-height: var(--dotyk); }
.hlaska.jedna span { flex: 1; min-width: 0; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.hlaska.jedna .ikona { margin-top: 0; }
/* O1: obrysové tlačítko karty v záhlaví, záhlaví se tím nezvětší */
.karta > h2 .tlacitko.v-zahlavi { margin: calc(-1 * var(--m-3)) 0 calc(-1 * var(--m-3)) auto; padding: 0 var(--m-3); font-size: var(--vel-s); letter-spacing: 0; }
.karta > h2 .osoba { margin-left: var(--m-1); }
.karta > h2 .stitek { margin-left: var(--m-1); letter-spacing: 0; }
/* O4: dlaždice na kompaktní pevně 3 sloupce, od 600 px 6 v řadě */
.dlazdice.male.tri { grid-template-columns: repeat(3, minmax(0, 1fr)); }
@media (min-width: 600px) { .dlazdice.male.tri { grid-template-columns: repeat(6, minmax(0, 1fr)); } }
.dlazdice.male .nazev { font-weight: var(--vaha-silna); overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.dlazdice.male a span { font-size: var(--vel-xs); }
.prehled-blok { margin-top: var(--m-3); }
/* Úkoly */
.pozn { display: flex; gap: var(--m-2); align-items: flex-start; margin: var(--m-2) var(--m-1) 0; }
.pozn .ikona { width: 16px; height: 16px; margin-top: 2px; }
.skupina .karta { margin: 0; }
.skupina h3.oddil { margin-top: var(--m-4); }
.skupina + .skupina > .karta:first-child { margin-top: var(--m-2); }
.skupina > .karta > details > summary { color: var(--text); }
/* O5: úkol na víc řádků, checkbox nahoře, nejvýš 3 řádky */
.skupina .ukol { align-items: flex-start; padding: var(--m-2) 0; }
.skupina .ukol input { margin-top: 1px; }
.skupina .ukol .text { display: -webkit-box; -webkit-box-orient: vertical; -webkit-line-clamp: 2; overflow: hidden; }
.ukol .text { flex: 1; }
.panel-nadpis { display: flex; align-items: center; gap: var(--m-2); font-size: var(--vel-karta); margin: var(--m-4) var(--m-1) 0; }
.uk-sloupce { margin-top: var(--m-2); }
@media (max-width: 599px) { .jen-kompaktni + .uk-sloupce .panel-nadpis { display: none; } }
@media (min-width: 840px) { .mrizka.uk-sloupce { grid-template-columns: repeat(2, minmax(0, 1fr)); } } /* O6 */
@media (min-width: 600px) { .jen-kompaktni { display: none; } .uk-sloupce > [data-panel] { display: block !important; } }
/* Úrovně 2 */
.odpoved { font-size: var(--vel-m); font-weight: var(--vaha-silna); margin: var(--m-2) var(--m-1) var(--m-3); }
.s-ikonou { display: inline-flex; align-items: center; gap: var(--m-3); }
.s-ikonou .ikona { color: var(--slabe); }
.obrazovka > .hlaska { margin-bottom: var(--m-2); }
"""

JS = """
const obrazovky = [...document.querySelectorAll("[data-obrazovka]")];
const SEKCE = { prehled: "prehled", ukoly: "ukoly", nakupy: "nakupy", projekty: "projekty", souteze: "projekty", minie: "projekty", majetek: "projekty" };
const NAZVY = { prehled: "Přehled", ukoly: "Úkoly", nakupy: "Nákupy", projekty: "Projekty", souteze: "Soutěže", minie: "Stav Minie", majetek: "Majetek" };
function volba(k, uloz) {
  document.querySelectorAll("[data-volba]").forEach(b => b.setAttribute("aria-pressed", b.dataset.volba === k));
  document.querySelectorAll("[data-panel]").forEach(p => p.hidden = p.dataset.panel !== k);
  const h = document.getElementById("ukoly-nadpis");
  if (h) h.textContent = matchMedia("(min-width: 600px)").matches ? "Úkoly" : k === "vojta" ? "Úkoly · Pro Vojtu" : "Úkoly · Doma";
  if (uloz) try { localStorage.setItem("domov-ukoly", k); } catch (_) {}
}
function ukaz() {
  const h = decodeURIComponent(location.hash.slice(1)) || "prehled";
  let cil = h.startsWith("ukoly") ? "ukoly" : h;
  if (!document.querySelector(`[data-obrazovka="${cil}"]`)) cil = "jine";
  obrazovky.forEach(o => o.hidden = o.dataset.obrazovka !== cil);
  const sekce = SEKCE[h.startsWith("ukoly") ? "ukoly" : h] || "projekty";
  document.querySelectorAll(".lista a").forEach(a => a.dataset.cil === sekce ? a.setAttribute("aria-current", "page") : a.removeAttribute("aria-current"));
  document.title = (NAZVY[h.startsWith("ukoly") ? "ukoly" : h] || "Domov") + " · Domov (náčrt __V__)";
  const jn = document.getElementById("jine-nadpis"); if (jn) jn.textContent = NAZVY[h] || "Nákupy";
  if (cil === "ukoly" && document.querySelector("[data-volba]")) {
    let k = h === "ukoly-vojta" ? "vojta" : (h === "ukoly-dnes" || h === "ukoly-proslo") ? "doma" : null;
    if (!k) try { k = localStorage.getItem("domov-ukoly"); } catch (_) {}
    volba(k || "doma");
  }
  const kotva = cil === "ukoly" && h !== "ukoly" && document.getElementById(h);
  if (kotva && kotva.offsetParent) kotva.scrollIntoView(); else scrollTo(0, 0);
}
document.querySelectorAll("[data-volba]").forEach(b => b.addEventListener("click", () => volba(b.dataset.volba, true)));
document.querySelectorAll("[data-zpet]").forEach(b => b.addEventListener("click", () => history.length > 1 ? history.back() : (location.hash = "prehled")));
document.addEventListener("change", ev => { const l = ev.target.closest(".ukol"); if (l) l.classList.toggle("hotovo", ev.target.checked); });
matchMedia("(min-width: 600px)").addEventListener("change", ukaz);
addEventListener("hashchange", ukaz); ukaz();
"""

def stranka(d, m, v, nazev, css, prehled, ukoly):
    return f"""<!DOCTYPE html>
<html lang="cs">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Přehled · Domov (náčrt {v})</title>
<link rel="stylesheet" href="/design-system/tokeny.css">
<link rel="stylesheet" href="/design-system/komponenty.css">
<style>{CSS}{css}</style>
</head>
<body>
<!-- Náčrt směru Domova, varianta {v} · {nazev}. Skutečná data z /api/prehled ({d['ted']}). Statické, nic se neukládá. -->
<div class="aplikace">
{lista()}
{prehled}
{ukoly}
{obrazovka_souteze(d)}
{obrazovka_projekty(d, m)}
{obrazovka_minie(d, m)}
{obrazovka_jine()}
</div>
<script>{JS.replace("__V__", v)}</script>
</body>
</html>
"""

# =============== A · Karty ===============
def varianta_a(d, m):
    p = f"""<main class="obrazovka prehledova" data-sablona="prehled" data-obrazovka="prehled">
{hlavicka("Přehled", m["souhrn"])}
{hlaska(m)}
<div class="mrizka a-karty prehled-blok">{karta_dnes(m)}{karta_vojta(m)}</div>
{dlazdice(d)}
</main>"""
    css = "@media (min-width: 840px) { .mrizka.a-karty { grid-template-columns: repeat(2, minmax(0, 1fr)); } } /* O6 */"
    return stranka(d, m, "A", "Karty", css, p, ukoly_s_prepinacem(d, m))

# =============== B · Jeden seznam ===============
def varianta_b(d, m):
    n = len(m["otevrene"])
    p = f"""<main class="obrazovka prehledova" data-sablona="prehled" data-obrazovka="prehled">
{hlavicka("Přehled", m["souhrn"])}
{hlaska(m)}
<section class="karta prehled-blok" aria-label="Co čeká">
<div class="b-dve">
<div><h3>{ik("dnes")}Dnes doma <span class="stitek">z Připomínek</span></h3>{radky_dnes(m)}</div>
<div><h3>{ik("ukol")}Pro Vojtu <span class="osoba" aria-label="Vojta">V</span>{tlacitko_karty(f"Všechny {n}", "#ukoly-vojta", f"Všechny úkoly pro Vojtu, {n}")}</h3>{"".join(ukol(u, True, True) for u in m["otevrene"][:3])}</div>
</div></section>
{dlazdice(d)}
</main>"""
    css = """
.b-dve h3 .ikona { color: var(--slabe); }
.b-dve h3 { font-size: var(--vel-karta); display: flex; align-items: center; gap: var(--m-2); min-height: var(--dotyk); }
.b-dve > div + div { margin-top: var(--m-2); }
.b-dve h3 .tlacitko.v-zahlavi { margin-left: auto; padding: 0 var(--m-3); font-size: var(--vel-s); letter-spacing: 0; }
@media (min-width: 600px) { .b-dve { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: var(--mezera-mrizky); } .b-dve > div + div { margin-top: 0; } }
/* Úkoly B: kompaktní pořadí naléhavost → Pro Vojtu → později doma; od 600 px Doma | Pro Vojtu */
.b-pozdeji-sirka { display: none; }
@media (min-width: 600px) { .b-pozdeji-kompakt { display: none; } .b-pozdeji-sirka { display: block; } }
"""
    return stranka(d, m, "B", "Jeden seznam", css, p, ukoly_b(d, m))

# =============== C · Jen čtení ===============
def varianta_c(d, m):
    p = f"""<main class="obrazovka prehledova" data-sablona="prehled" data-obrazovka="prehled">
{hlavicka("Přehled", m["souhrn"])}
{hlaska(m)}
<div class="mrizka a-karty prehled-blok">{karta_dnes(m)}{karta_vojta(m, odkazy=True)}</div>
{dlazdice(d)}
</main>"""
    css = "@media (min-width: 840px) { .mrizka.a-karty { grid-template-columns: repeat(2, minmax(0, 1fr)); } } /* O6 */"
    return stranka(d, m, "C", "Jen čtení", css, p, ukoly_s_prepinacem(d, m))


def nejhorsi_den(d):
    """Nejhorší reálný den (kritik B2): 2 dnešní věci, 2 prošlé, 1 dlouhá hláška. Mění jen kopii dat v náčrtu."""
    d = copy.deepcopy(d)
    for s in d["pripominky"]:
        if s["nazev"] == "Domácí práce":
            for x in s["polozky"]:
                if "modrý záchod" in x["text"]: x["termin"] = "16. 12. 2026"
    d["upozorneni"] = ["Záloha na GitHub: domov: chybí klíč pro GitHub. Minie zkusí znovu v noci, do té doby se nic nezálohuje."]
    return d

if __name__ == "__main__":
    m = priprav(D0)
    for v, f in [("a", varianta_a), ("b", varianta_b), ("c", varianta_c)]:
        os.makedirs(os.path.join(VYSTUP, f"domov-{v}"), exist_ok=True)
        open(os.path.join(VYSTUP, f"domov-{v}", "index.html"), "w").write(f(D0, m))
    dn = nejhorsi_den(D0); mn = priprav(dn)
    open(os.path.join(VYSTUP, "domov-a", "nejhorsi-den.html"), "w").write(varianta_a(dn, mn).replace("(náčrt A)", "(náčrt A, nejhorší den)"))
    print("doma", {k: len(x) for k, x in m["doma"].items()}, "nejhorší dnes", len(mn["doma"]["dnes"]), "vojta", len(m["otevrene"]))
