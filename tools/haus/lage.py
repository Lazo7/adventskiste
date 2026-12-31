"""Prueft die Lage aller Teile im Haus: Steckt der Koerper eines Teils (ohne Noppen) in einem vollen Quader (Stein, Platte, Fliese)?
So fallen Teile mit falschem Nullpunkt auf. Aufruf: python3 tools/haus/lage.py <Ordner mit model.ldr und model2.ldr aus der .io>
In Ordnung und bekannt (Haus 2.1.1): 60596 und 60594 (Tuer- und Fensterrahmen, Noppen gehoeren dort zum Koerper), 2723 und 3024 (unter 2 Einheiten),
3666 (dieselbe Platte liegt in der Studio-Datei zweimal am selben Platz)."""
import sys,os,collections
_p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'haus_bauen.py'); _s=open(_p,encoding='utf-8').read(); exec(_s[:_s.index('from pxr import')])
VOLL=re.compile(r'^(3005|3004|3622|3010|3009|3008|3001|3002|3003|3024|3023|3623|3710|3666|3460|3022|3021|3020|3795|3034|3032|3031|3035|3030|3036|3958|3033|91988|3832|2445|4282|60479|3070b|3069b|3068b|2431|6636|63864|98283|4162|26603|87079)\.dat$')
def koerper(n0):
    L=[]
    def g(n,M,o):
        for z in text(n).splitlines():
            a=z.split()
            if not a: continue
            if a[0]=='1':
                f=' '.join(a[14:]).lower()
                if 'stud' in f: continue
                v=list(map(float,a[2:14])); m=np.array(v[3:]).reshape(3,3); g(f,M@m,M@np.array(v[:3])+o)
            elif a[0] in '34': k=int(a[0]); L.append(np.array(list(map(float,a[2:2+3*k]))).reshape(k,3)@M.T+o)
    g(n0,np.eye(3),np.zeros(3)); P=[t[0]+u*(t[1]-t[0])+v*(t[2]-t[0]) for f in L for i in range(1,len(f)-1) for t in [f[[0,i,i+1]]] for u,v in ((.33,.33),(.1,.1),(.8,.1),(.1,.8),(.5,.25),(.25,.5))]
    return np.array(P)+VERSATZ.get(n0,0) if P else np.zeros((0,3))
T=teile(); K={n:koerper(n) for n in {t[2] for t in T}}; Q={t[0]:K[t[2]]@t[4].T+t[3] for t in T if len(K[t[2]])}
V=[(t[0],t[2],Q[t[0]].min(0),Q[t[0]].max(0)) for t in T if VOLL.match(t[2]) and abs(t[4]).max(0).min()>.999]; A0=np.array([v[2] for v in V]); B0=np.array([v[3] for v in V]); nr=np.array([v[0] for v in V]); R=collections.defaultdict(list)
for t in T:
    if t[0] not in Q: continue
    q=Q[t[0]]; a,b=q.min(0),q.max(0); m=0
    for j in np.where((A0<b-1).all(1)&(B0>a+1).all(1)&(nr!=t[0]))[0]:
        d=np.minimum(q-A0[j],B0[j]-q).min(1).max()
        if d>m: m=d; w=V[j][1]
    if m>1.2: R[t[2]].append((round(float(m),1),t[0],w))
N=collections.Counter(t[2] for t in T)
for n,L in sorted(R.items(),key=lambda x:-max(y[0] for y in x[1])): print(n,len(L),'von',N[n],'Tiefe, Nummer, steckt in:',sorted(L,reverse=True)[:4])
print(len(T),'Teile geprueft')
