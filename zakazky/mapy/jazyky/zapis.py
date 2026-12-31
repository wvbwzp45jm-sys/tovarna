#!/usr/bin/env python3
"""Zapíše nový jazyk do seznamů hry (nezapíná ho). python3 -X utf8 -I zapis.py <jazyk> [kořen Mapema]; druhé spuštění nic nezmění.
Seznamy VSE_JAZYKY, jméno jazyka, pojistka startu, Nová Guinea, zásady, jména vnitřních států, počty ve zkouškách."""
import json, os, pathlib, re, sys
J = sys.argv[1]; K = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else os.path.expanduser("~/kod/mapy-karty-preklad"))
NOVE = json.loads((pathlib.Path(__file__).resolve().parent / "zapis.json").read_text(encoding="utf-8")); N = NOVE[J]
def uprav(f, fn):
    p = K / f; a = p.read_text(encoding="utf-8"); b = fn(a); assert a != b, f"{f}: nic se nezměnilo"; p.write_text(b, encoding="utf-8")
def seznam(m): return m[1] + ", ".join(f'"{x}"' for x in sorted({*re.findall(r'"([^"]+)"', m[2]), J})) + m[3]
if f'"{J}"' in re.search(r"VSE_JAZYKY = \[.*?\]", (K / "app/nastaveni.js").read_text())[0]: sys.exit("už zapsaný")
n = len(re.findall('"', re.search(r"VSE_JAZYKY = \[.*?\]", (K / "app/nastaveni.js").read_text())[0])) // 2
uprav("app/nastaveni.js", lambda s: re.sub(r"(VSE_JAZYKY = \[)(.*?)(\])", seznam, s.replace(f"Všech {n} jazyků", f"Všech {n + 1} jazyků"), count=1))
uprav("skripty/karty.py", lambda s: re.sub(r"(?m)^(VSE_JAZYKY = \()(.*?)(\))$", seznam, s, count=1))
uprav("app/nastaveni-obrazovka.js", lambda s: s.replace(', xx: "Xx (test)"', f', {json.dumps(J) if "-" in J else J}: {json.dumps(N["jmeno"], ensure_ascii=False)}, xx: "Xx (test)"', 1))
uprav("app/staty.js", lambda s: re.sub(r'(papuanovaguinea: \["Nová Guinea", "New Guinea", \{)', lambda m: m[1] + f'"{J}": {json.dumps(N["guinea"], ensure_ascii=False)}, ', s, count=1))
def poj(s):
    r = ", ".join(f"{k}: {json.dumps(v, ensure_ascii=False)}" for k, v in N["pojistka"].items()); k = json.dumps(J) if "-" in J else J
    return re.sub(r"(?m)^(    sv: \{ start:.*)$", lambda m: m[1] + f"\n    {k}: {{ {r} }},", s, count=1)
uprav("app/pojistka.js", poj)
uprav("app/zasady.js", lambda s: re.sub(r"(PRELOZENE = \[.*?)\]", lambda m: m[1] + f', "{J}"]', s, count=1))
uprav("testy/jazyky_test.mjs", lambda s: s.replace(f"seznam jazyků: {n},", f"seznam jazyků: {n + 1},").replace(f"VSE_JAZYKY.length, {n})", f"VSE_JAZYKY.length, {n + 1})").replace('sv: "sv-SE"', f'sv: "sv-SE", {json.dumps(J) if "-" in J else J}: "{N["telefon"]}"', 1))
uprav("testy/jen_nezbytne_test.mjs", lambda s: s.replace(f"vse.length, {n})", f"vse.length, {n + 1})").replace(f"new Set(vse).size, {n})", f"new Set(vse).size, {n + 1})"))
uprav("testy/federace_test.mjs", lambda s: re.sub(r"(JMENA(?:\.usa|\.nemecko|\[z\])\)\.length, )(\d+)", lambda m: m[1] + str(int(m[2]) + 1), re.sub(r"jména (států|všech osmi zemí) v [^:]*?(?=:)", r"jména \1 ve všech přeložených jazycích", s.replace(f"f.length, {n})", f"f.length, {n + 1})"))))
for d in sorted((K / "data/federace").glob("*/jazyky")):
    v = json.loads((d / "sv.json").read_text(encoding="utf-8"))["tvary"]; v.update({k: x for k, x in N["federace"].items() if k in v})
    (d / f"{J}.json").write_text(json.dumps({"tvary": v}, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
print(J, "zapsaný,", n + 1, "jazyků")
