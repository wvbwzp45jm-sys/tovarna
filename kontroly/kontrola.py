#!/usr/bin/env python3
"""Statická kontrola kódu podle pravidel [A] továrny (pravidla/RECENZE.md).

Použití: python3 kontrola.py <složka nebo soubory…> [--json]
Kontroluje .css, .js, .html (mimo node_modules, zálohy a design-system):
  K1  hex barvy mimo tokeny, emoji v textech rozhraní
  R2  px hodnoty mezer (margin, padding, gap, inset…) mimo škálu 4 px
  P3  font-size pod 12 px
  O1  alert(), confirm(), prompt()
  CM  color-mix() bez záložního řádku nad sebou (iOS < 16.2)
Exit kód 1 = něco našla. Bez závislostí.
"""
import json, pathlib, re, sys

PRESKOC = ("node_modules", "zaloha", "design-system", "dist", ".git", "vendor", "screenshoty")
HEX = re.compile(r"(?<![\w&])#(?:[0-9a-fA-F]{3,4}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})\b")
MEZERA = re.compile(r"\b(margin|padding|gap|row-gap|column-gap|inset|top|right|bottom|left)(?:-[a-z]+)?\s*:\s*([^;}{]+)")
PX = re.compile(r"(-?\d+(?:\.\d+)?)px")
PISMO = re.compile(r"font-size\s*:\s*(\d+(?:\.\d+)?)px")
PISMO_JS = re.compile(r"fontSize\s*[:=]\s*['\"]?(\d+(?:\.\d+)?)(?:px)?")
DIALOG = re.compile(r"\b(alert|confirm|prompt)\s*\(")
EMOJI = re.compile("[\U0001F300-\U0001FAFF\U00002600-\U000027BF\U0001F000-\U0001F2FF⭐⬆↔-↪]")
KOMENTAR_CSS = re.compile(r"/\*.*?\*/", re.S)


def soubory(cesty):
    for c in cesty:
        p = pathlib.Path(c).expanduser()
        kandidati = [p] if p.is_file() else p.rglob("*")
        for f in kandidati:
            if f.suffix in (".css", ".js", ".html", ".htm") and f.is_file() and not any(x in f.parts or any(x in part for part in f.parts) for x in PRESKOC):
                yield f


def kontroluj(f):
    nalezy = []
    text = f.read_text(errors="replace")
    radky = text.splitlines()
    je_css = f.suffix == ".css"

    def pridej(i, pravidlo, co):
        nalezy.append({"soubor": str(f), "radek": i + 1, "pravidlo": pravidlo, "co": co, "ukazka": radky[i].strip()[:120]})

    for i, r in enumerate(radky):
        cisty = KOMENTAR_CSS.sub("", r) if je_css else r
        s = cisty.strip()
        if s.startswith("//") or s.startswith("<!--"):
            continue
        # K1 hex barvy (ignoruj theme-color v <meta>, odkazy #kotva v href a id selektory v CSS)
        if "theme-color" not in cisty and "href=" not in cisty:
            for m in HEX.finditer(cisty):
                if je_css and re.match(r"\s*[{,]", cisty[m.end():] or "{") and ":" not in cisty[:m.start()]:
                    continue  # selektor #id
                if not je_css and not re.search(r"(color|background|fill|stroke|border|shadow)", cisty, re.I):
                    continue  # v JS a HTML jen tam, kde jde o barvu
                pridej(i, "K1", f"hex barva {m.group(0)}")
        # R2 mezery
        if je_css or "style" in cisty:
            for m in MEZERA.finditer(cisty):
                for px in PX.findall(m.group(2)):
                    v = abs(float(px))
                    if v not in (0, 1, 2) and v % 4:
                        pridej(i, "R2", f"{m.group(1)} {px}px mimo škálu 4 px")
        # P3 písmo
        for m in list(PISMO.finditer(cisty)) + list(PISMO_JS.finditer(cisty)):
            if float(m.group(1)) < 12:
                pridej(i, "P3", f"písmo {m.group(1)} px")
        # O1 dialogy
        if f.suffix == ".js" or "<script" in text:
            if DIALOG.search(cisty) and not re.search(r"\.(alert|confirm|prompt)\s*\(", cisty):
                pridej(i, "O1", "alert/confirm/prompt místo toastu nebo listu")
        # K1 emoji v řetězcích rozhraní (JS/HTML)
        if not je_css and EMOJI.search(cisty):
            pridej(i, "K1", "emoji v rozhraní")
        # color-mix bez zálohy
        if je_css and "color-mix(" in cisty:
            vlastnost = cisty.split(":")[0].strip()
            predchozi = radky[i - 1] if i else ""
            if vlastnost and vlastnost not in predchozi and cisty.count(";") < 2:
                pridej(i, "CM", "color-mix() bez záložního řádku")
    return nalezy


def main():
    argv = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not argv:
        print(__doc__); sys.exit(2)
    vse = [n for f in soubory(argv) for n in kontroluj(f)]
    if "--json" in sys.argv:
        print(json.dumps(vse, ensure_ascii=False, indent=1))
    else:
        souhrn = {}
        for n in vse:
            souhrn[n["pravidlo"]] = souhrn.get(n["pravidlo"], 0) + 1
            print(f'{n["pravidlo"]:3} {n["soubor"]}:{n["radek"]}  {n["co"]}  │ {n["ukazka"]}')
        print("—" * 40)
        print("Souhrn:", ", ".join(f"{k} {v}×" for k, v in sorted(souhrn.items())) or "bez nálezů")
    sys.exit(1 if vse else 0)


if __name__ == "__main__":
    main()
