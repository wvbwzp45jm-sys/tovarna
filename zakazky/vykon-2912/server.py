import http.server,os,threading,time,gzip,urllib.parse
D=os.path.expanduser('~/kod/mirasky/dist/')
K={18831:(D+'native',0),18832:(D+'mapemo-navrhy',0),18833:(D+'native',1),18834:(D+'mapemo-navrhy',1)}
RTT,BPS=0.15,1.6e6/8      # pomala sit: 150 ms, 1,6 Mb/s
MIME={'.html':'text/html; charset=utf-8','.js':'text/javascript','.mjs':'text/javascript','.css':'text/css','.json':'application/json','.svg':'image/svg+xml','.webp':'image/webp','.jpg':'image/jpeg','.png':'image/png','.woff2':'font/woff2'}
VST=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'brzda.js')).read()
import json,itertools
DIR=os.path.dirname(os.path.abspath(__file__))
PLAN=[(k,h,j,sit,cpu) for k in range(3) for h in ('mirasky','mapemo') for j in ('cs','ja') for sit,cpu in (('rychla',1),('rychla',6),('pomala',6))]
def url(i):
    if i>=len(PLAN): return ''
    k,h,j,sit,cpu=PLAN[i]; port={('mirasky','rychla'):18831,('mapemo','rychla'):18832,('mirasky','pomala'):18833,('mapemo','pomala'):18834}[h,sit]
    return f'http://r{i}x{SAL}.localhost:{port}/index.html?lang={j}&cpu={cpu}&beh={i}'
def surl(i):
    if i>=12: return ''
    h=i//2%2; j=('cs','ja')[i//4%2] if False else ('cs','ja')[(i//4+i%2)%2]
    return f"http://t{i}x{SAL}.localhost:{(18831,18832)[h]}/index.html?lang={j}&cpu=6&scen={i}"+('&test=1' if h else '')
SAL=int(time.time())%100000
open(os.path.join(DIR,'prvni.txt'),'w').write(url(0))
open(os.path.join(DIR,'scen0.txt'),'w').write(surl(0))
Z=threading.Lock(); volno={}
def make(port):
    root,pomalu=K[port]
    class H(http.server.BaseHTTPRequestHandler):
        protocol_version='HTTP/1.1'
        def log_message(s,*a): pass
        def do_GET(s):
            p=urllib.parse.unquote(s.path.split('?')[0]); p='/index.html' if p=='/' else p
            if p=='/__s':
                d=json.loads(urllib.parse.parse_qs(s.path.split('?',1)[1])['d'][0]); open(os.path.join(DIR,'scen.jsonl'),'a').write(json.dumps(d)+'\n')
                n=surl(d['i']+1).encode(); s.send_response(200); s.send_header('Content-Length',str(len(n))); s.end_headers(); s.wfile.write(n); return
            if p=='/__v':
                d=json.loads(urllib.parse.parse_qs(s.path.split('?',1)[1])['d'][0]); d['popis']=PLAN[d['i']]; open(os.path.join(DIR,'vysledky.jsonl'),'a').write(json.dumps(d)+'\n')
                n=url(d['i']+1).encode(); s.send_response(200); s.send_header('Content-Length',str(len(n))); s.end_headers(); s.wfile.write(n); return
            f=os.path.realpath(root+p)
            if not f.startswith(os.path.realpath(root)) or not os.path.isfile(f):
                s.send_response(404); s.send_header('Content-Length','0'); s.end_headers(); return
            b=open(f,'rb').read(); e=os.path.splitext(f)[1]
            if p=='/index.html': b=b.replace(b'<head>',b'<head><script>'+open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'brzda.js'),'rb').read()+b'</script>',1)
            gz=e in('.html','.js','.mjs','.css','.json','.svg')
            if gz: b=gzip.compress(b,6)
            if pomalu:
                time.sleep(RTT)
            s.send_response(200); s.send_header('Content-Type',MIME.get(e,'application/octet-stream')); s.send_header('Content-Length',str(len(b))); s.send_header('Cache-Control','no-store')
            if gz: s.send_header('Content-Encoding','gzip')
            s.end_headers()
            for i in range(0,len(b),8192):
                c=b[i:i+8192]
                if pomalu:
                    with Z:
                        t=max(time.time(),volno.get(port,0)); volno[port]=t+len(c)/BPS
                    time.sleep(max(0,volno[port]-time.time()) if False else max(0,t+len(c)/BPS-time.time()))
                try: s.wfile.write(c)
                except OSError: return
    class S(http.server.ThreadingHTTPServer): request_queue_size=256; daemon_threads=True
    return S(('127.0.0.1',port),H)
ts=[threading.Thread(target=make(p).serve_forever) for p in K]
[t.start() for t in ts]; [t.join() for t in ts]
