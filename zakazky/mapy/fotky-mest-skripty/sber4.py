"""python3 -I sber4.py <FOTKY-125.json> <repo> <pracovni>  → devět měst bez vhodného kandidáta ze sber2.py. Stejná funkce get(): jeden dotaz za 30 s, 429 nebo 403 = KONEC, v 14:10 přerušit."""
import importlib.util,pathlib,sys,time
s=importlib.util.spec_from_file_location("sber2",pathlib.Path(__file__).with_name("sber2.py")); M=importlib.util.module_from_spec(s); s.loader.exec_module(M); S,P=M.S,M.P
MAM={"slovensko/novezamky":0,"italie/verona":0,"irsko/swords":0}
HLEDEJ={"rakousko/sanktpolten":"St. Pölten Rathausplatz","nemecko/essen":"Essen Zeche Zollverein","francie/saintetienne":"Saint-Étienne hôtel de ville Loire","italie/benatky":"Venezia Canal Grande Rialto","spanelsko/valladolid":"Valladolid Plaza Mayor","irsko/tralee":"Tralee County Kerry town centre"}
def main():
    if (P/"KONEC").exists(): sys.exit("Už bylo odmítnuto, podle zadání konec.")
    time.sleep(30); N=S.nacti("dohledane.json"); V=S.nacti("vyber.json")
    for x,h in HLEDEJ.items():
        if N.get(x): continue
        d=S.api("commons.wikimedia.org",generator="search",gsrnamespace=6,gsrlimit=25,gsrsearch=h,**S.II)
        N[x]=[c for p in sorted(d.get("query",{}).get("pages",[]),key=lambda p:p.get("index",0)) if (c:=S.vyber(p,"hledani"))][:8]; S.uloz("dohledane.json",N); print(x,[c["soubor"][5:80] for c in N[x]],flush=True)
    for x in (*MAM,*HLEDEJ):
        if not N.get(x): continue
        c=N[x][0]; f=P/"velke"/f"{x.replace('/','_')}.jpg"; V[x]=c
        if not f.exists():
            d=S.get(c["nahled"].replace("/330px-","/960px-"))
            if d and d[:2]==b"\xff\xd8": f.write_bytes(d)
            else: print("nestaženo",x,flush=True)
        S.uloz("vyber.json",V)
    print("HOTOVO, dotazů",M.dotazu,flush=True)
main()
