"""Baut aus derselben Studio-Datei wie haus_bauen.py die beiden anderen Fassungen des Hauses (seit App 3.22):
- modelle/haus/haus3d.bin  fuer die 3D-Ansicht der App: jede Teilesorte einmal, dazu Platz, Farbe und Stockwerk je Stein
- modelle/haus/haus.glb    fuer AR auf Android (Scene Viewer): nur, was man von aussen sieht, einfache Rundungen, hoechstens 10 MB,
                           ohne Draco (steht nicht in der Liste der unterstuetzten Erweiterungen), zwei Materialien, Farben je Ecke
Aufruf: python3 tools/haus/haus_app.py <Ordner mit model.ldr und model2.ldr aus der .io>   (im Hauptordner des Repos)
Voraussetzung: wie haus_bauen.py, dazu playwright mit Chromium (Sichtprobe fuer die GLB)."""
import sys,os,struct,json
_p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'haus_bauen.py'); _s=open(_p,encoding='utf-8').read(); exec(_s[:_s.index('from pxr import')])
exec(_s[_s.index('def netz('):_s.index('lin=lambda')])
FARB[0]=(27,28,30,255); ORT='modelle/haus/'; L0=teile()+figuren(); KEIN=(0,0,0,0)
# ---------- Stockwerke: 0 bleibt immer stehen, 1 Erdgeschoss, 2 Obergeschoss, 3 Dachboden, 4 Dach (wird zuerst abgenommen)
SEIL={'11477.dat':(588,),'572c02.dat copy 4':(300,)} # Seilrutsche haengt am Dachfenster und geht mit dem Dach
def stock(t,a,b):
    i,c,n=t[:3]; u,o=-b[1],-a[1]; x0,x1,z0,z1=a[0],b[0],a[2],b[2]
    if i>=5000: return 0
    if i>=3700 and ((n=='11477.dat' and u>580) or n.startswith('572c02') or (u>370 and -490<z0 and z1<-440 and 720<x0 and x1<790)): return 4
    if i>=3706: return 0
    haus=x0>=345 and x1<=1225 and z0>=-1160 and z1<=-690; kueche=not haus and x0>=885 and x1<=1235 and z0>=-765 and z1<=-435
    if not(haus or kueche): return 0
    if u>=495 or (haus and o>545):
        innen=x0>=415 and x1<=1145 and z0>=-1085 and z1<=-775
        return 3 if (u<516 and o<530 and haus and c!=15) or (innen and u<585 and c not in (15,71,72)) else 4
    if u>=311: return 2
    if u>=150 or (haus and u>=86 and z0<-765): return 1
    return 0
W=[]; S=[]
for t in L0:
    P=[(c,w) for c,w in welt(t)]; q=np.concatenate([w for _,w in P]); W.append(P); S.append(stock(t,q.min((0,1)),q.max((0,1))))
S=np.array(S); print('Steine je Stockwerk',np.bincount(S))
# ---------- welche Steine man in irgendeiner Stufe sehen kann, und welche Flaechen je Sorte
SEITE="""<canvas id=c width=1600 height=1600></canvas><script type=module>import * as T from './lib/three.module.min.js';
const b=await (await fetch('/_t.bin')).arrayBuffer(), n=b.byteLength/40, P=new Float32Array(b,0,n*9), D=new Float32Array(b,n*36,n), mk=k=>{ let m=0; for(let i=0;i<n;i++) m+=D[i]==k; const p=new Float32Array(m*9), q=new Uint8Array(m*9); let o=0; for(let i=0;i<n;i++) if(D[i]==k){ p.set(P.subarray(i*9,i*9+9),o*9); const v=i+1; for(let j=0;j<3;j++) q.set([v&255,v>>8&255,v>>16],o*9+j*3); o++; } const g=new T.BufferGeometry(); g.setAttribute('position',new T.BufferAttribute(p,3)); g.setAttribute('id3',new T.BufferAttribute(q,3)); return g; };
const R=new T.WebGLRenderer({canvas:c}), M=new T.RawShaderMaterial({glslVersion:T.GLSL3,vertexShader:'in vec3 position,id3;uniform mat4 projectionMatrix,modelViewMatrix;flat out uvec3 q;void main(){q=uvec3(id3);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'precision highp float;flat in uvec3 q;out vec4 o;void main(){o=vec4(vec3(q)/255.,1.);}'}), S=new T.Scene(), A=new T.Mesh(mk(0),M), B=new T.Mesh(mk(1),M); A.frustumCulled=B.frustumCulled=false; S.add(A,B);
const z=new T.WebGLRenderTarget(1600,1600), px=new Uint8Array(1600*1600*4), K=new T.PerspectiveCamera(24,1,10,20000); window.seh=new Uint32Array(n);
window.schau=(e,t,glas)=>{ B.visible=glas; K.position.set(...e); K.lookAt(...t); R.setRenderTarget(z); R.setClearColor(0,1); R.clear(); R.render(S,K); R.readRenderTargetPixels(z,0,0,1600,1600,px); for(let i=0;i<px.length;i+=4){ const v=px[i]|px[i+1]<<8|px[i+2]<<16; if(v) seh[v-1]++; } }; window.ok=1;</script>"""
import threading,http.server
def sehen(T,C,ziele,dw,hoch):
    """wie oft jedes Dreieck aus vielen Blickrichtungen zu sehen ist (nur Vorderseiten, einmal mit und einmal ohne Glas)"""
    from playwright.sync_api import sync_playwright
    daten=(T*np.array([1,-1,-1])).astype(np.float32).tobytes()+np.array([FARB[c][3]<255 for c in C]).astype(np.float32).tobytes()
    class Hd(http.server.SimpleHTTPRequestHandler):
        def log_message(s,*a): pass
        def do_GET(s):
            d={'/_t.bin':daten,'/_t.html':SEITE.encode()}.get(s.path)
            if d is None: return super().do_GET()
            s.send_response(200); s.send_header('content-type','text/html' if 'html' in s.path else 'application/octet-stream'); s.send_header('content-length',str(len(d))); s.end_headers(); s.wfile.write(d)
    sv=http.server.ThreadingHTTPServer(('localhost',0),Hd); threading.Thread(target=sv.serve_forever,daemon=True).start()
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(); g.on('pageerror',lambda e:print('Fehler',e)); g.goto(f'http://localhost:{sv.server_port}/_t.html'); g.wait_for_function('window.ok',timeout=120000)
        for ziel,r in ziele:
            for w in range(0,360,dw):
                for e in hoch:
                    a,f=math.radians(w+e),math.radians(e); o=[ziel[0]+r*math.sin(a)*math.cos(f),ziel[1]+r*math.sin(f),ziel[2]+r*math.cos(a)*math.cos(f)]
                    for gl in (True,False): g.evaluate('v=>schau(...v)',[o,list(ziel),gl])
        seh=np.array(g.evaluate('Array.from(seh)')); b.close()
    sv.shutdown(); return seh
T=np.concatenate([w for P in W for _,w in P]); C=np.concatenate([np.full(len(w),c) for P in W for c,w in P]); J=np.concatenate([np.full(len(w),j) for j,P in enumerate(W) for _,w in P]); zeig=np.zeros(len(L0),bool); offen=np.zeros(len(T),bool)
for st in range(5):
    m=np.where(S[J]<=4-st)[0]; k=sichtbar(T[m],C[m]); offen[m[k]]=True; m=m[k]
    h=sehen(T[m],C[m],[((780,260,900),2600),((520,200,900),1700),((1040,200,860),1700)]+([((760,150,100),1500),((100,120,700),1800)] if st==0 else []),30,(5,35,65)); zeig[np.unique(J[m[h>0]])]=True; print('Stufe',st,k.sum(),'Dreiecke',zeig.sum(),'Steine')
AN=np.r_[0,np.cumsum([sum(len(w) for _,w in P) for P in W])] # Dreiecke je Stein, gleiche Reihenfolge wie geo()
# ---------- haus3d.bin
farben=sorted({c for P in W for c,_ in P}); FI={c:i for i,c in enumerate(farben)}; typen={}; buf=[]; ofs=0
def leg(a):
    global ofs; b=a.tobytes(); b+=b'\0'*(-len(b)%4); buf.append(b); o=ofs; ofs+=len(b); return o
K=40 # Schritte je LDU
for j,t in enumerate(L0):
    if zeig[j]: typen.setdefault(t[2],[]).append(j)
kopf=[]
for n,js in sorted(typen.items()):
    G=geo(n); V=[];N=[];F=[];X=[];o=0; da=np.zeros(sum(map(len,G.values())),bool)
    for j in js: da|=offen[AN[j]:AN[j+1]]
    q=0
    for c,g in G.items():
        g,q=g[da[q:q+len(g)]],q+len(g)
        if not len(g): continue
        v,nn,ix=netz(g,np.zeros(len(g),int)); V.append(v);N.append(nn);X.append(ix+o);o+=len(v); fc=FARB[c][:3]+(255,) if c!=16 else KEIN; F.append(np.tile(np.array(fc,np.uint8),(len(v),1)))
    V=np.concatenate(V);N=np.concatenate(N);X=np.concatenate(X);F=np.concatenate(F); p=np.round(V*K); assert abs(p).max()<32767,n
    js=sorted(js,key=lambda j:(FARB[L0[j][1]][3]<255,S[j])); M=np.array([np.r_[L0[j][4].T.ravel(),L0[j][3]] for j in js],np.float32)
    kopf.append(dict(v=len(V),i=len(X),p=leg(np.c_[p,np.zeros(len(p))].astype(np.int16)),n=leg(np.c_[np.round(N*127),np.zeros(len(N))].astype(np.int8)),f=leg(F) if F.any() else -1,x=leg(X.astype(np.uint32 if len(V)>65535 else np.uint16)),
        m=leg(M),s=leg(np.array([[FI[L0[j][1]],S[j],j%256,j//256] for j in js],np.uint8)),z=len(js),d=int(sum(FARB[L0[j][1]][3]==255 for j in js))))
H=json.dumps(dict(format=1,k=K,farben=[FARB[c] for c in farben],typen=kopf),separators=(',',':')).encode(); H+=b' '*(-len(H)%4)
open(ORT+'haus3d.bin','wb').write(b'HAUS'+struct.pack('<I',len(H))+H+b''.join(buf)); print('haus3d.bin',len(kopf),'Sorten',sum(k['i']//3*k['z'] for k in kopf),'Dreiecke gezeichnet',round(os.path.getsize(ORT+'haus3d.bin')/1e6,2),'MB')
if '--ohne-glb' in sys.argv: sys.exit()
# ---------- haus.glb: einfache Rundungen (LDraw p/8), Sichtprobe von aussen
memo.clear(); _lade=lade
def lade(n):
    k=n[3:] if n.startswith('48/') else n
    if not k.startswith('8/'):
        t=hol('p/8/'+k)
        if t: return t
    try: return _lade(k)
    except KeyError: return _lade(n)
T=[];C=[];J=[]
for j,t in enumerate(L0):
    if zeig[j]:
        for c,w in welt(t): T.append(w);C.append(np.full(len(w),c));J.append(np.full(len(w),j))
T,C,J=map(np.concatenate,(T,C,J)); print('einfach',len(T),'Dreiecke')
seh=sehen(T,C,[((780,300,900),3000),((520,250,900),1700),((1040,250,900),1700),((780,300,380),1700),((760,120,100),1500),((100,120,700),1800)],20,(4,24,50,80))
glas=np.array([FARB[c][3]<255 for c in C])
# Gezaehlt wird je Flaeche am selben Stein, sonst bleiben schmale Splitter offen
n=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]); fl=np.linalg.norm(n,axis=1); n/=np.maximum(fl,1e-9)[:,None]; eb=np.c_[J,np.round(n*50),np.round((n*T[:,0]).sum(1))].astype(np.int64); _,e=np.unique(eb,axis=0,return_inverse=True); e=e.ravel(); k=(np.bincount(e,seh)[e]>=150)&(fl>1e-6); # unter 150 Bildpunkten aus allen 432 Blicken zusammen faellt niemandem auf
print('von aussen',k.sum(),'Dreiecke')
T,C,J,glas=T[k],C[k],J[k],glas[k]
sys.path.insert(0,'tools'); from glb import glb,lin8
NE=[]
for nm,m in (('Steine',~glas),('Glas',glas)):
    # je Farbe zusammenfassen, sonst teilen sich verschiedenfarbige Steine Ecken
    V=[];N=[];X=[];F=[];o=0
    for c in np.unique(C[m]):
        q=m&(C==c); v,nn,ix=netz(T[q],J[q]); V.append(v*np.array([1,-1,-1])*.0004+D);N.append(nn*np.array([1,-1,-1]));X.append(ix+o);o+=len(v);F.append(np.tile(lin8(FARB[c][:3])+[FARB[c][3]*257],(len(v),1)))
    NE.append((nm,*map(np.concatenate,(V,N,F,X)),nm=='Glas'))
glb(ORT+'haus.glb',NE); print('haus.glb',sum(len(x[4]) for x in NE)//3,'Dreiecke',round(os.path.getsize(ORT+'haus.glb')/1e6,2),'MB')
