#!/usr/bin/env python3
"""Tradiční čínština: jména, která zkazil starý převod ze zjednodušeného písma (采→採, 舍→捨, 布→佈, 于→於, 范→範). Opraví seznam jmen i všechny překlady; opakovat lze."""
import glob, json, pathlib
Z = pathlib.Path(__file__).resolve().parent; T = str.maketrans("採捨佈於範", "采舍布于范")
p = Z / "jmena/jmena/zh-Hant.json"; J = json.loads(p.read_text(encoding="utf-8")); m = Z / "prace/zh-Hant/jmena-opravena.json"
zmeny = json.loads(m.read_text(encoding="utf-8")) if m.is_file() else {}
for t in J:
    for k, v in J[t].items():
        n = v.translate(T)
        if n != v: zmeny[v] = n; J[t][k] = n
zmeny.update({"於默河": "于默河", "佈雷角": "布雷角", "於默奧": "于默奧"})
# tchajwanské podoby místo pevninských a dnešní jména místo starých, z vlastní znalosti
TW = {"australie/sydney": "雪梨", "australie/brisbane": "布里斯本", "francie/toulouse": "土魯斯", "nemecko/drazdany": "德勒斯登", "svycarsko/lucern": "琉森", "mexiko/tijuana": "提華納",
      "rakousko/salcburk": "薩爾斯堡", "spojenekralovstvi/leeds": "里茲", "spojenekralovstvi/sheffield": "雪菲爾", "cernahora/podgorica": "波德戈里察", "kuba/santiagodecuba": "古巴聖地牙哥",
      "ukrajina/zaporozi": "札波羅熱", "ukrajina/mykolajiv": "米科拉伊夫", "ukrajina/cernihiv": "切爾尼希夫",
      "jihoafricka/emalahleni": "埃馬拉萊尼", "jihoafricka/mbombela": "姆博貝拉", "mongolsko/cingis": "成吉思汗市"}
STARE = {"jihoafricka/emalahleni", "jihoafricka/mbombela", "mongolsko/cingis", "kuba/santiagodecuba"}   # staré jméno smí na kartě zůstat ve větě
for k, n in TW.items():
    v = J["mesta"][k]
    if v != n and k not in STARE: zmeny[v] = n
    J["mesta"][k] = n
zmeny.update({"聖地亞哥": "聖地牙哥", "涅曼河": "尼曼河", "德涅斯特河": "聶斯特河", "默茲河": "馬士河", "西里西亞": "西利西亞", "普羅克萊蒂耶山脈": "詛咒山脈"})   # řeky a pohoří jedním přepisem
q = Z / "jmena/rucne.json"; r = q.read_text(encoding="utf-8"); R = json.loads(r); R["zh-Hant"].update({"mesta/" + k: [n, "z vlastní znalosti: tchajwanská nebo dnešní podoba místo štítku"] for k, n in TW.items()})
q.write_text(json.dumps(R, ensure_ascii=False, indent=1 if r[2:4] == ' "' else 2) + ("\n" if r.endswith("\n") else ""), encoding="utf-8")
p.write_text(json.dumps(J, ensure_ascii=False, indent=1), encoding="utf-8"); m.write_text(json.dumps(zmeny, ensure_ascii=False, indent=1), encoding="utf-8")
for f in [Z / "prace/zh-Hant/hotovo.json", *map(pathlib.Path, glob.glob(str(Z / "prace/zh-Hant/preklad-*.tsv")))]:
    s = a = f.read_text(encoding="utf-8")
    for x, y in zmeny.items(): s = s.replace(x, y)
    if s != a: f.write_text(s, encoding="utf-8"); print(f.name)
print(len(zmeny), zmeny)
