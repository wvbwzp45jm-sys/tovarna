"""python3 -I sber3.py <FOTKY-125.json> <repo> <pracovni>  → velke/<země>_<město>.jpg (960 px) a vyber.json. Druhý krok po sber2.py (28. 12. 2026).
Stejná pravidla i funkce get() jako sber2.py: jeden dotaz za 30 s, 429 nebo 403 = KONEC, v 14:10 přerušit. Výběr kandidáta je ruční (podle náhledu a názvu souboru)."""
import importlib.util,pathlib,sys
s=importlib.util.spec_from_file_location("sber2",pathlib.Path(__file__).with_name("sber2.py")); M=importlib.util.module_from_spec(s); s.loader.exec_module(M); S,P=M.S,M.P
JINY={"cesko/pardubice":2,"slovensko/banskabystrica":3,"slovensko/povazskabystrica":1,"madarsko/kecskemet":2,"madarsko/szolnok":2,"madarsko/sopron":2,"madarsko/kaposvar":4,"rakousko/villach":4,"nemecko/bremy":3,
"francie/montpellier":1,"francie/toulon":4,"francie/lehavre":1,"italie/janov":2,"italie/florencie":3,"belgie/mechelen":4,"spojenekralovstvi/bristol":1,"spojenekralovstvi/cardiff":3,"spojenekralovstvi/leicester":3,
"spojenekralovstvi/belfast":2,"spojenekralovstvi/nottingham":3,"irsko/drogheda":1,"irsko/dundalk":2,"irsko/ennis":2,"nizozemsko/almere":3,"nizozemsko/tilburg":1}
HLEDEJ={"slovensko/novezamky":'intitle:"Nové Zámky" (námestie OR kostol OR centrum)',"rakousko/sanktpolten":'intitle:"St. Pölten" (Rathausplatz OR Dom OR Rathaus)',"nemecko/essen":'intitle:Essen (Zollverein OR Skyline)',
"francie/saintetienne":'intitle:"Saint-Étienne" (place OR "hôtel de ville") Loire',"italie/verona":'intitle:Verona (Arena OR "Ponte Pietra" OR panorama)',"italie/benatky":'intitle:Venezia ("Canal Grande" OR Rialto)',
"spanelsko/valladolid":'intitle:Valladolid ("Plaza Mayor" OR catedral)',"irsko/tralee":'intitle:Tralee (street OR town OR church OR park)',"irsko/swords":'intitle:"Swords Castle"'}
def main():
    if (P/"KONEC").exists(): sys.exit("Už bylo odmítnuto, podle zadání konec.")
    K=S.nacti("kandidati.json"); V=S.nacti("vyber.json"); N=S.nacti("dohledane.json"); (P/"velke").mkdir(exist_ok=True)
    for x,h in HLEDEJ.items():
        if x in N: continue
        d=S.api("commons.wikimedia.org",generator="search",gsrnamespace=6,gsrlimit=25,gsrsearch=h,**S.II)
        N[x]=[c for p in sorted(d.get("query",{}).get("pages",[]),key=lambda p:p.get("index",0)) if (c:=S.vyber(p,"hledani"))][:8]; S.uloz("dohledane.json",N); print(x,[c["soubor"][5:70] for c in N[x]],flush=True)
    for x in M.seznam:
        if x in HLEDEJ or not K.get(x): continue
        c=K[x][JINY.get(x,0)]; f=P/"velke"/f"{x.replace('/','_')}.jpg"; V[x]=c
        if f.exists(): continue
        d=S.get(c["nahled"].replace("/330px-","/960px-"))
        if d and d[:2]==b"\xff\xd8": f.write_bytes(d)
        else: print("nestaženo",x,c["soubor"],flush=True)
        S.uloz("vyber.json",V)
    S.uloz("vyber.json",V); print("HOTOVO, dotazů",M.dotazu,flush=True)
main()
