"""python3 -I zapoj.py <repo> <pracovni>: stažené fotky s popiskem (popisky.txt) → WebP a údaje v kartách. Nic nestahuje."""
import json,pathlib,re,subprocess,sys,tempfile
R,P=pathlib.Path(sys.argv[1]),pathlib.Path(sys.argv[2]); sys.path.insert(0,str(R/"skripty")); import karty,karty_fotky
AUTOR={"spanelsko/murcia":"Mac (Wikimedia Commons)","spojenekralovstvi/liverpool":"Tagishsimon","belgie/mechelen":"WO2~commonswiki (Wikimedia Commons)","spanelsko/vigo":"Dantadd, Kanchelskis"}
VYREZ={"francie/bordeaux":"100%x62%+0+0"}
def autor(x,c):
    a=AUTOR.get(x) or re.sub(r"\s*\(talk\)$","",re.sub(r"^User:\s*","",c["autor"])).strip()
    if x.startswith(("spojenekralovstvi/","irsko/")) and " by " in a: a=a.rsplit(" by ",1)[1]   # Geograph: „název by jméno“
    a=re.sub(r"\s*\(User:[^)]*\)$","",a); return re.sub(r"^nl:Gebruiker:","",a)
V=json.loads((P/"vyber.json").read_text()); celkem=0; hotovo=[]
for l in pathlib.Path(__file__).with_name("popisky.txt").read_text().splitlines():
    x,cs,en=l.split("|"); f=P/"velke"/f"{x.replace('/','_')}.jpg"; k=R/f"data/karty/mesto/{x}.json"
    if x not in V or not f.exists(): print("bez fotky",x); continue
    d=json.loads(k.read_text()); c=V[x]; assert "foto" not in d or d["foto"]["original"]==c["stranka"],x
    with tempfile.TemporaryDirectory() as t:
        m=pathlib.Path(t)/"m.png"; upravy=["zmenseno"]
        subprocess.run(["magick",str(f),"-auto-orient",*(["-gravity","North","-crop",VYREZ[x],"+repage"] if x in VYREZ else []),str(m)],check=True)
        w,h=map(int,subprocess.check_output(["magick","identify","-format","%w %h",str(m)]).split())
        if w/h>1.9: subprocess.run(["magick",str(m),"-gravity","Center","-crop",f"{int(h*1.9)}x{h}+0+0","+repage",str(m)],check=True)   # široká panoramata: prostředek
        if w/h>1.9 or x in VYREZ: upravy.append("oriznuto")
        ven=R/"data/karty/fotky/mesto"/f"{x}.webp"; n=karty_fotky.preved(m,"mesto",ven)
    foto={"soubor":f"fotky/mesto/{x}.webp","autor":autor(x,c),"licence":c["licence"],"original":c["stranka"],"upravy":upravy,"popis":{"cs":cs,"en":en},"otisk":karty.otisk(ven.read_bytes())}
    if c["licence"].startswith("CC BY-SA"): foto["sdilet_stejne"]=True
    d["foto"]=foto; k.write_text(json.dumps(d,ensure_ascii=False,indent=FORM)+"\n") if (FORM:=1 if k.read_text().startswith('{\n "') else 2) else None
    celkem+=n; hotovo.append(x)
print(len(hotovo),"fotek",celkem,"B"); (P/"zapojeno.txt").write_text(" ".join(hotovo))
