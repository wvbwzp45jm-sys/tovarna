"""python3 -I sber2.py <FOTKY-125.json> <repo> <pracovni> [--zkus]  → kandidati.json + nahledy. Navazuje na rozdělanou práci.
Poslední povolený pokus (Minie 28. 12. 2026): nejdřív v 10:00, přerušit nejpozději ve 14:15, jeden dotaz za 30 s, bez osobních údajů v hlavičce. 429 nebo 403 = konec napořád
(vznikne soubor KONEC a skript se už nespustí). 503 a maxlag: počká se, jak dlouho server řekne (Retry-After), nejvýš třikrát.
Málo dotazů: hlavní fotka z Wikidat po 50 městech, hledání v Commons jen tam, kde nevyhoví, jeden náhled na město."""
import datetime,importlib.util,json,pathlib,sys,time,urllib.request,urllib.parse,urllib.error
s=importlib.util.spec_from_file_location("sber",pathlib.Path(__file__).with_name("sber.py")); S=importlib.util.module_from_spec(s); A=sys.argv; sys.argv=[A[0],"/dev/null","/","/"]; s.loader.exec_module(S)
seznam=json.loads(pathlib.Path(A[1]).read_text()); repo,P=pathlib.Path(A[2]),pathlib.Path(A[3]); zkus="--zkus" in A
ROZESTUP=30; posl=0; dotazu=0
def otevri(url): return urllib.request.urlopen(urllib.request.Request(url,headers=S.UA),timeout=60)
def konec(e):
    (P/"KONEC").write_text(f"{datetime.datetime.now():%F %T} odmítnuto {e.code}, Retry-After {e.headers.get('Retry-After')}\n"); print("KONEC",e.code,flush=True); sys.exit(9)
def get(url,pokus=0):
    global posl,dotazu
    assert urllib.parse.urlsplit(url).scheme=="https" and urllib.parse.urlsplit(url).hostname in S.HOSTY,url
    if datetime.datetime.now()>=datetime.datetime(2026,12,28,14,10) and datetime.date.today()==datetime.date(2026,12,28): print("PŘERUŠENO 14:10, příště naváže",flush=True); sys.exit(3)   # Mac se v 15:00 vypíná
    time.sleep(max(0,ROZESTUP-(time.time()-posl))); dotazu+=1; cekat=None
    try:
        with otevri(url) as r: d=r.read(30_000_000)
        if d[:1]==b"{" and json.loads(d).get("error",{}).get("code")=="maxlag": cekat=r.headers.get("Retry-After") or 60
        else: return d
    except urllib.error.HTTPError as e:
        if e.code in(429,403): konec(e)
        if e.code!=503: print("HTTP",e.code,url[:120],flush=True); return None
        cekat=e.headers.get("Retry-After") or 120
    except OSError as e: print("SIT",e,flush=True); return None
    finally: posl=time.time()
    if pokus>=2: print("vzdávám po třech",url[:100],flush=True); return None
    try: cekat=int(cekat)
    except ValueError: cekat=600
    time.sleep(max(cekat,ROZESTUP)); return get(url,pokus+1)
S.get=get; S.P=P
def main():
    if (P/"KONEC").exists(): sys.exit("Už bylo odmítnuto, podle zadání konec.")
    if not zkus and datetime.datetime.now()<datetime.datetime(2026,12,28,10,0): sys.exit("Nejdřív 28. 12. v 10:00.")
    (P/"nahledy").mkdir(parents=True,exist_ok=True); import re
    Q=S.nacti("q.json"); K=S.nacti("kandidati.json"); qid={}
    for x in seznam:
        m=re.findall(r"wikidata\.org/wiki/(Q\d+)",(repo/f"data/karty/mesto/{x}.json").read_text())
        if m: qid[x]=m[0]
        else: print("bez Wikidat:",x)
    if zkus: print("měst",len(seznam),"s Wikidaty",len(qid),"hotovo Q",len(Q),"kandidátů",len(K)); return
    chybi=[x for x in qid if x not in Q]
    for n in range(0,len(chybi),50):
        kus=chybi[n:n+50]; d=S.api("www.wikidata.org",action="wbgetentities",ids="|".join(qid[x] for x in kus),props="claims|labels",languages="en")
        for x in kus:
            e=d.get("entities",{}).get(qid[x])
            if not e: continue
            v=lambda p:[c["mainsnak"]["datavalue"]["value"] for c in e.get("claims",{}).get(p,[]) if "datavalue" in c["mainsnak"]]
            Q[x]={"q":qid[x],"en":e.get("labels",{}).get("en",{}).get("value"),"p18":v("P18"),"kat":v("P373")}
        S.uloz("q.json",Q)
    # města bez odkazu na Wikidata: podle jména článku, jeden dotaz; popis se vypíše ke kontrole člověkem
    T={"spojenekralovstvi/newcastleupontyne":"Newcastle upon Tyne","irsko/swords":"Swords, Dublin","irsko/bray":"Bray, County Wicklow","nizozemsko/groningen":"Groningen"}
    zb={x:T.get(x,x.split("/")[1].capitalize()) for x in seznam if x not in qid and x not in Q}
    if zb:
        d=S.api("www.wikidata.org",action="wbgetentities",sites="enwiki",titles="|".join(zb.values()),props="claims|labels|sitelinks|descriptions",languages="en",sitefilter="enwiki")
        podle={e["sitelinks"]["enwiki"]["title"]:e for e in d.get("entities",{}).values() if e.get("sitelinks")}
        for x,n in zb.items():
            e=podle.get(n)
            if not e: print("bez Q",x,n,flush=True); continue
            v=lambda p:[c["mainsnak"]["datavalue"]["value"] for c in e.get("claims",{}).get(p,[]) if "datavalue" in c["mainsnak"]]
            Q[x]={"q":e["id"],"en":e.get("labels",{}).get("en",{}).get("value"),"p18":v("P18"),"kat":v("P373")}; print(x,e["id"],e.get("descriptions",{}).get("en",{}).get("value"),flush=True)
        S.uloz("q.json",Q)
    prvni={"File:"+Q[x]["p18"][0].replace("_"," "):x for x in Q if x not in K and Q[x]["p18"]}; t=list(prvni)
    for n in range(0,len(t),50):
        d=S.api("commons.wikimedia.org",titles="|".join(t[n:n+50]),**S.II)
        for p in d.get("query",{}).get("pages",[]):
            c=S.vyber(p,"P18"); x=prvni.get(p["title"])
            if c and x: K[x]=[c]
        S.uloz("kandidati.json",K)
    print("z Wikidat vyhovuje",len(K),"z",len(Q),flush=True)
    slova='(panorama OR view OR skyline OR square OR castle OR "old town" OR cathedral OR harbour)'
    for x in Q:
        if x in K: continue
        q=Q[x]; hledej=f'deepcat:"{q["kat"][0]}" {slova}' if q["kat"] else f'intitle:"{q["en"]}" {slova}'
        d=S.api("commons.wikimedia.org",generator="search",gsrnamespace=6,gsrlimit=25,gsrsearch=hledej,**S.II)
        K[x]=[c for p in sorted(d.get("query",{}).get("pages",[]),key=lambda p:p.get("index",0)) if (c:=S.vyber(p,"hledani"))][:5]; S.uloz("kandidati.json",K); print(x,len(K[x]),flush=True)
    for x in seznam:
        for n,c in enumerate(K.get(x,[])[:1]):
            f=P/"nahledy"/f"{x.replace('/','_')}_{n}.jpg"
            if f.exists(): continue
            d=get(c["nahled"])
            if d and d[:2]==b"\xff\xd8": f.write_bytes(d)
    print("HOTOVO, dotazů",dotazu,flush=True)
if __name__=="__main__": main()
