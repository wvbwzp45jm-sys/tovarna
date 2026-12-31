import pathlib
Z={7129:"Julija je tu sprevod voščenih skulptur. Njihovo rezljanje lahko traja do enega leta.",
6838:"Vsak avgust tu letijo toplozračni baloni, na enem največjih takih festivalov v Evropi.",
7254:"Kepa zlata, ki jo je leta 1799 v bližini našel deček, je njegovi družini služila kot zagozda za vrata.",
7115:"Ime je morda dobila po vetru, ki piha tu. Povezujejo ga tudi z zgodbo o kralju Taksinu."}
for n in (7208,7220,7227): Z[n]="Pripada Ukrajini, vendar je pod rusko okupacijo."
for n in (7238,7241): Z[n]="Tako kot ves Krim pripada Ukrajini, vendar je pod rusko okupacijo."
ids=[]
for f in "13a 13b 13c 14a 14b".split():
    p=pathlib.Path(f"preklad-{f}.tsv"); r=[l.split("\t") for l in p.read_text().splitlines()]
    for x in r:
        assert len(x)==2; ids.append(int(x[0])); x[1]=Z.get(int(x[0]),x[1])
    p.write_text("".join("\t".join(x)+"\n" for x in r))
print(ids==list(range(6744,7313)))
