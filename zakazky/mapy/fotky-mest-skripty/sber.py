"""python3 -I sber.py <seznam.txt> <repo> <pracovni>  → kandidati.json + nahledy. Navazuje. 429/403 = konec."""
import json,pathlib,re,sys,time,urllib.request,urllib.parse,urllib.error,html
seznam,repo,P=open(sys.argv[1]).read().split(),pathlib.Path(sys.argv[2]),pathlib.Path(sys.argv[3])
UA={"User-Agent":"atlas-photo-fetch/1.0"}; posl=0
HOSTY=("commons.wikimedia.org","upload.wikimedia.org","www.wikidata.org")
def get(url):
    global posl
    assert urllib.parse.urlsplit(url).hostname in HOSTY,url
    time.sleep(max(0,3.2-(time.time()-posl)))
    try:
        with urllib.request.urlopen(urllib.request.Request(url,headers=UA),timeout=60) as r: return r.read(30_000_000)
    except urllib.error.HTTPError as e:
        if e.code in(429,403): print("STOP",e.code,url[:120],flush=True); sys.exit(9)
        print("HTTP",e.code,url[:120],flush=True); return None
    except OSError as e: print("SIT",e,flush=True); return None
    finally: posl=time.time()
def api(h,**k):
    d=get(f"https://{h}/w/api.php?"+urllib.parse.urlencode({"format":"json","formatversion":2,"maxlag":5,**k}))
    return json.loads(d) if d else {}
def uloz(n,x): (P/n).write_text(json.dumps(x,ensure_ascii=False,indent=1))
def nacti(n): return json.loads((P/n).read_text()) if (P/n).exists() else {}
LIC=re.compile(r"CC BY(-SA)? (1\.0|2\.0|2\.5|3\.0|4\.0)( [A-Z]{2})?")
def licence(s):
    s=(s or "").strip()
    if s in("CC0","CC0 1.0"): return "CC0 1.0"
    if s.lower()=="public domain": return "PD"
    s=re.sub(r" ([a-z]{2})$",lambda m:" "+m[1].upper(),s)
    return s if LIC.fullmatch(s) else None
ZLE=re.compile(r"\b(map|mapa|karte|logo|coat|flag|arms|herb|grb|wappen|collage|montage|interior|stamp|postcard|plan|satellite|ruins|destroyed|1[89]\d\d|19\d\ds)\b",re.I)
cist=lambda s:re.sub(r"\s+"," ",html.unescape(re.sub(r"<[^>]+>","",s or ""))).strip()
II=dict(action="query",prop="imageinfo",iiprop="url|size|mime|extmetadata",iiurlwidth=330,iiextmetadatafilter="LicenseShortName|Artist|Attribution|ImageDescription|DateTimeOriginal|Restrictions")
def upload(u):   # tentýž náhled z povoleného hosta, bez měřicích parametrů
    c=urllib.parse.urlsplit(u).path
    return "https://upload.wikimedia.org"+c
def vyber(p,zdroj):
    i=(p.get("imageinfo") or [None])[0]
    if not i or i.get("mime")!="image/jpeg": return
    m={k:v.get("value") for k,v in i.get("extmetadata",{}).items()}
    l=licence(m.get("LicenseShortName")); a=cist(m.get("Attribution")) or cist(m.get("Artist"))
    r=i["width"]/i["height"]
    if not l or not a or re.search(r"unknown|neznám",a,re.I) or len(a)>120 or cist(m.get("Restrictions")): return
    if i["width"]<1200 or not 1.2<=r<=3.2 or ZLE.search(p["title"]): return
    return {"soubor":p["title"],"licence":l,"autor":a,"artist":cist(m.get("Artist")),"popis":cist(m.get("ImageDescription"))[:300],"datum":cist(m.get("DateTimeOriginal"))[:20],
            "pomer":round(r,2),"nahled":upload(i["thumburl"]),"stranka":i["descriptionurl"],"zdroj":zdroj}
def main():
    Q=nacti("q.json"); qid={}
    for x in seznam:
        m=re.findall(r"wikidata\.org/wiki/(Q\d+)",(repo/f"data/karty/mesto/{x}.json").read_text())
        if m: qid[x]=m[0]
    chybi=[x for x in qid if x not in Q]
    for n in range(0,len(chybi),50):
        d=api("www.wikidata.org",action="wbgetentities",ids="|".join(qid[x] for x in chybi[n:n+50]),props="claims|labels",languages="en")
        for x in chybi[n:n+50]:
            e=d.get("entities",{}).get(qid[x])
            if not e: continue
            v=lambda p:[c["mainsnak"]["datavalue"]["value"] for c in e["claims"].get(p,[]) if "datavalue" in c["mainsnak"]]
            Q[x]={"q":qid[x],"en":e["labels"].get("en",{}).get("value"),"p18":v("P18"),"kat":v("P373")}
        uloz("q.json",Q)
    T=dict(l.split("=",1) for l in """spojenekralovstvi/newcastleupontyne=Newcastle upon Tyne
irsko/swords=Swords, Dublin
irsko/bray=Bray, County Wicklow""".splitlines())
    zb={x:T.get(x,x.split("/")[1].capitalize()) for x in seznam if x not in qid and x not in Q}
    if zb:
        d=api("www.wikidata.org",action="wbgetentities",sites="enwiki",titles="|".join(zb.values()),props="claims|labels|sitelinks|descriptions",languages="en",sitefilter="enwiki")
        podle={e["sitelinks"]["enwiki"]["title"]:e for e in d.get("entities",{}).values() if e.get("sitelinks")}
        for x,n in zb.items():
            e=podle.get(n)
            if not e: print("bez Q",x,n); continue
            v=lambda p:[c["mainsnak"]["datavalue"]["value"] for c in e["claims"].get(p,[]) if "datavalue" in c["mainsnak"]]
            Q[x]={"q":e["id"],"en":e["labels"]["en"]["value"],"p18":v("P18"),"kat":v("P373")}
            print(x,e["id"],e.get("descriptions",{}).get("en",{}).get("value"))
        uloz("q.json",Q)
    K=nacti("kandidati.json")
    for n,x in enumerate(seznam):
        if x not in Q or x in K: continue
        q=Q[x]; ven=[]
        def pridej(d,z,kolik):
            for p in sorted(d.get("query",{}).get("pages",[]),key=lambda p:p.get("index",0)):
                c=vyber(p,z)
                if c and c["soubor"] not in {y["soubor"] for y in ven} and sum(y["zdroj"]==z for y in ven)<kolik: ven.append(c)
        if q["p18"]: pridej(api("commons.wikimedia.org",titles="|".join("File:"+f for f in q["p18"][:3]),**II),"P18",2)
        slova='(panorama OR view OR skyline OR square OR castle OR "old town" OR cathedral OR harbour)'
        if q["kat"]: pridej(api("commons.wikimedia.org",generator="search",gsrnamespace=6,gsrlimit=25,gsrsearch=f'deepcat:"{q["kat"][0]}" {slova}',**II),"kategorie",4)
        if len(ven)<5: pridej(api("commons.wikimedia.org",generator="search",gsrnamespace=6,gsrlimit=25,gsrsearch=f'intitle:"{q["en"]}" {slova}',**II),"text",3)
        K[x]=ven[:5]; uloz("kandidati.json",K); print(n,x,len(K[x]),[c["zdroj"] for c in K[x]],flush=True)
    for x in seznam:
        for n,c in enumerate(K.get(x,[])):
            f=P/"nahledy"/f"{x.replace('/','_')}_{n}.jpg"
            if f.exists(): continue
            d=get(c["nahled"])
            if d and d[:2]==b"\xff\xd8": f.write_bytes(d)
    print("HOTOVO",flush=True)
if __name__=="__main__": main()
