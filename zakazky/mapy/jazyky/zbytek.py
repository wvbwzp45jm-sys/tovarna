"""Po druhém čtení: vypíše řádky aktuálního překladu, které sedí na výraz. python3 -X utf8 zbytek.py <jazyk> <regex>"""
import glob,re,sys
J,R=sys.argv[1:3];d={}
for g in('preklad','oprava'):
    for f in sorted(glob.glob(f'prace/{J}/{g}-*.tsv')):
        for l in open(f,encoding='utf-8'):
            x=l.rstrip('\n').split('\t')
            if x[0].isdigit() and len(x)>=2:d[int(x[0])]=x[1]
for n,t in sorted(d.items()):
    if re.search(R,t):print(f"{n}\t{t}")
