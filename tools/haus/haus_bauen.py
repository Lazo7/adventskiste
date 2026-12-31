"""Baut modelle/haus/haus.usdz aus der Studio-Datei „21330 - Home Alone.io“ (Rebrickable, liegt nicht im Repo).
Aufruf: python3 tools/haus/haus_bauen.py <Ordner mit model.ldr und model2.ldr aus der .io> [Ausgabe.usdz]
Voraussetzung: pip install usd-core numpy scipy; Teile kommen aus github.com/gkjohnson/ldraw-parts-library (LDraw, CC BY 4.0) und
werden im Temp-Ordner gemerkt. Regeln, die Haus 1.0 gefehlt haben:
- Außenseite je Fläche nach BFC auswerten: Apple AR zeigt nur Vorderseiten, auch wenn die Datei „beidseitig“ sagt.
- Keine Vereinfachung der Netze. Klein wird die Datei, weil nie sichtbare Flächen wegbleiben (sichtbar()).
- Teile in STUDIO haben in Studio einen anderen Nullpunkt als in der LDraw-Bibliothek; ihre Form kommt aus model2.ldr.
- Fuer 2436c liefert Studio gar keine Form mit. Es steht hier als 2436b, um VERSATZ verschoben (Haus 2.1.1).
Danach pruefen: python3 tools/haus/lage.py <Ordner> zeigt Teile, die in anderen stecken."""
import sys,re,os,math,json,tempfile,collections,urllib.request,numpy as np
from scipy import ndimage as nd
IO=sys.argv[1]; ZIEL=sys.argv[2] if len(sys.argv)>2 else 'modelle/haus/haus.usdz'; TMP=os.path.join(tempfile.gettempdir(),'ldraw-teile'); os.makedirs(TMP,exist_ok=True); NETZ='https://raw.githubusercontent.com/gkjohnson/ldraw-parts-library/master/complete/ldraw/'
def hol(p):
    f=os.path.join(TMP,p.replace('/','_'))
    if not os.path.exists(f):
        try: t=urllib.request.urlopen(NETZ+urllib.request.quote(p),timeout=30).read().decode('utf8','replace')
        except Exception as e:
            if '404' not in str(e): raise
            t=''
        open(f,'w').write(t)
    return open(f).read()
def lade(n):
    for p in ('p/','parts/'):
        t=hol(p+n)
        if t: return t
    raise KeyError(n)
def files(p):
    d=collections.OrderedDict(); cur=None
    for z in open(p,encoding='utf-8-sig',errors='replace'):
        z=z.rstrip('\r\n')
        if z.startswith('0 FILE '): cur=z[7:].strip().lower(); d[cur]=[]
        elif z.startswith('0 NOFILE'): cur=None
        elif cur: d[cur].append(z)
    return d
A=files(os.path.join(IO,'model.ldr')); BB=files(os.path.join(IO,'model2.ldr'))
top=[x.split() for x in A['21330.io'] if x.startswith('1 ')]
ERS={'2436c.dat':'2436b.dat','bl_6585.dat':'6585.dat'}
VERSATZ={'2436c.dat':(0,-20,4)} # Halter am Dachrand: Platte buendig mit den Nachbarn, Wand buendig an den Schraegen
# bedruckte Teile und Teile, deren Nullpunkt in Studio anders liegt als in der LDraw-Bibliothek (geprueft mit abgl.py)
STUDIO={'41835pb01.dat','98138pb175.dat','14769pb160.dat','28192.dat','3044c.dat','35157.dat','37695.dat','37762.dat','6014b.dat','68013.dat','90981.dat'}
def text(n):
    n=n.replace('\\','/').lower(); n=ERS.get(n,n)
    if n in A and n!='21330.io': return '\n'.join(A[n])
    if n in STUDIO: return '\n'.join(BB[n])
    try: return lade(n)
    except KeyError:
        for k in (n,n.replace('/','\\'),n.split('/')[-1]):
            if k in BB: return '\n'.join(BB[k])
        print('fehlt',n); return ''
memo={}
def farbe(x): x=int(x,0); return 16 if x==-1 else x # Studio schreibt -1 fuer die Farbe des Steins
UNTEN=re.compile(r'(^|/)stud(4|3|16|4a|3a|4h|4o|4od|4f\d*[nsw]?|4s\d*|4fns|3f\d*)\.dat$')
def geo(n,skip=True):
    """Dreiecke je Farbe, Umlauf so, dass die Vorderseite außen liegt"""
    k=(n.lower(),skip)
    if k in memo: return memo[k]
    G=collections.defaultdict(list); ccw=True; inv=False
    for z in text(n).splitlines():
        a=z.split()
        if not a: continue
        if a[0]=='0':
            if len(a)>1 and a[1]=='BFC':
                if 'CW' in a: ccw=False
                if 'CCW' in a: ccw=True
                if 'INVERTNEXT' in a: inv=True
            continue
        if a[0]=='1':
            c=farbe(a[1]); v=list(map(float,a[2:14])); f=' '.join(a[14:]); i,inv=inv,False
            if skip and UNTEN.search(f.replace('\\','/').lower()): continue
            M=np.array(v[3:]).reshape(3,3); um=(np.linalg.det(M)<0)!=i
            for cc,t in geo(f,skip).items():
                w=t@M.T+np.array(v[:3]); G[c if cc==16 else cc].append(w[:,::-1] if um else w)
        elif a[0] in '34':
            c=farbe(a[1]); m=int(a[0]); p=np.array(list(map(float,a[2:2+3*m]))).reshape(m,3); q=p[None] if m==3 else np.stack([p[[0,1,2]],p[[0,2,3]]]); G[c].append(q if ccw else q[:,::-1]); inv=False
        elif a[0] in '25': inv=False
    if n.lower()=='98138pb175.dat': G={{11:0,5:4,1:15,156:322}.get(c,c):L for c,L in G.items()} # Druckfarben stehen dort in BrickLink-Nummern
    r={c:np.concatenate(L)+VERSATZ.get(n.lower(),0) for c,L in G.items()}; memo[k]=r; return r
FARB={}
for z in hol('LDConfig.ldr').splitlines():
    m=re.search(r'CODE\s+(\d+)\s+VALUE\s+#([0-9A-Fa-f]{6})',z)
    if m: al=re.search(r'ALPHA\s+(\d+)',z); FARB[int(m[1])]=tuple(int(m[2][i:i+2],16) for i in (0,2,4))+(int(al[1]) if al else 255,)
def teile():
    L=[]
    for i,x in enumerate(top): v=list(map(float,x[2:14])); L.append((i,int(x[1]),' '.join(x[14:]).lower(),np.array(v[:3]),np.array(v[3:]).reshape(3,3)))
    return L
def welt(t,**k):
    i,c,n,o,M=t
    for cc,g in geo(n,**k).items():
        w=g@M.T+o; yield (c if cc==16 else cc),(w[:,::-1] if np.linalg.det(M)<0 else w)
SK=78; R45=[1,0,0,0,.7071,-.7071,0,.7071,.7071]; E=[1,0,0,0,1,0,0,0,1]
def fig(torso,legs,hair,hc,short=False,extra=()):
    L=[(SK,(0,-24,0),E,'3626cp01.dat'),(hc,(0,-24,0),E,hair),(torso,(0,0,0),E,'973.dat'),(torso,(-15.552,9,0),[.985,-.17,0,.17,.985,0,0,0,1],'3818.dat'),(torso,(15.552,9,0),[.985,.17,0,-.17,.985,0,0,0,1],'3819.dat'),(SK,(-23.658,27.1,-9.77),[.985,-.12,.12,.17,.696,-.696,0,.707,.707],'3820.dat'),(SK,(23.658,27.1,-9.77),[.985,.12,-.12,-.17,.696,-.696,0,.707,.707],'3820.dat')]
    L+= [(legs,(0,32,0),E,'41879a.dat')] if short else [(legs,(0,32,0),E,'3815.dat'),(legs,(0,44,0),E,'3816.dat'),(legs,(0,44,0),E,'3817.dat')]
    return L+list(extra)
# Farben nach der Anleitung (Beutel 21, 24 und Schlussbild)
F={'kevin':fig(320,28,'62810.dat',19,True),'harry':fig(70,70,'92081.dat',308),'marv':fig(72,72,'41334.dat',0),'kate':fig(84,84,'20877.dat',70),'marley':fig(0,0,'3901.dat',71,extra=[(71,(0,0,0),E,'93223.dat'),(71,(-23.658,24,-14),[1,0,0,0,-1,0,0,0,-1],'3837.dat')])}
# Kopfmitte und Hände aus Haus 1.0 (Meter) → Platz und Blickrichtung bleiben
ALT={'kevin':([.0432,.0286,.2462],[.0526,.0145,.2525],[.0338,.0145,.2525]),'harry':([-.2788,.0302,.189],[-.2733,.0161,.199],[-.2904,.0161,.1911]),'marv':([-.2448,.0302,.189],[-.2332,.0161,.1911],[-.2503,.0161,.199]),'kate':([-.1168,.035,.2262],[-.1088,.0209,.2342],[-.1273,.0209,.2309]),'marley':([.1712,.035,.2262],[.1822,.0209,.2301],[.164,.0209,.235])}
FUSS={'kevin':-8-56,'harry':-72,'marv':-72,'kate':-8-72,'marley':-8-72} # Oberkante Körper: Füße auf dem Boden bzw. auf der Schneeplatte
D=np.array([-.28482,0,-.22901]); ld_=lambda p:(np.array(p)-D)/.0004*np.array([1,-1,-1])
def figuren():
    out=[]; h=np.concatenate(list(geo('3820.dat').values())).reshape(-1,3)@np.array(R45).reshape(3,3).T; hy=26.7+(h[:,1].min()+h[:,1].max())/2
    for j,(n,L) in enumerate(F.items()):
        k,a,b=map(ld_,ALT[n]); v=(a+b)/2-k; w=math.atan2(-v[0],-v[2]); c,s=math.cos(w),math.sin(w); R=np.array([[c,0,s],[0,1,0],[-s,0,c]]); o=np.array([k[0],FUSS[n],k[2]])
        for f,p,M,teil in L: out.append((5000+j,f,teil,R@np.array(p,float)+o,R@np.array(M,float).reshape(3,3)))
    return out
def alles():
    P=[];C=[];I=[]
    for t in teile()+figuren():
        for c,w in welt(t): P.append(w); C.append(np.full(len(w),c)); I.append(np.full(len(w),t[0]))
    return np.concatenate(P),np.concatenate(C),np.concatenate(I)
def punkte(T,s):
    """gleichmäßige Proben je Dreieck (Abstand höchstens s): Dreiecksnummer, Punkt"""
    L=np.linalg.norm(np.stack([T[:,1]-T[:,0],T[:,2]-T[:,1],T[:,0]-T[:,2]],1),axis=2).max(1); n=np.maximum(1,np.ceil(L/s)).astype(int); R=[];Q=[]
    for k in np.unique(n):
        i=np.where(n==k)[0]; a,b=np.meshgrid(np.arange(k+1),np.arange(k+1),indexing='ij'); m=a+b<=k; u=a[m]/k; v=b[m]/k
        if k==1: u=np.r_[u,1/3];v=np.r_[v,1/3]
        for j in range(0,len(i),max(1,2000000//len(u))):
            z=i[j:j+max(1,2000000//len(u))]; t=T[z]; Q.append((t[:,None,0]+(t[:,1]-t[:,0])[:,None]*u[None,:,None]+(t[:,2]-t[:,0])[:,None]*v[None,:,None]).reshape(-1,3).astype(np.float32)); R.append(np.repeat(z,len(u)))
    return np.concatenate(R),np.concatenate(Q)
def sichtbar(T,C,h=4.,raum=18.):
    klar=np.array([FARB[c][3]<255 for c in C]); N=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]); l=np.linalg.norm(N,axis=1); N=N/np.maximum(l,1e-9)[:,None]
    lo=T.min((0,1))-6*h; g=np.ceil((T.max((0,1))+6*h-lo)/h).astype(int)+1; fest=np.zeros(g,bool); print('Gitter',g)
    Z=np.where(~klar)[0]; r,q=punkte(T[Z],h*.5); k=((q-lo)/h).astype(int); fest[k[:,0],k[:,1],k[:,2]]=True
    # Luft, die mit außen zusammenhängt, dazu alle großen Hohlräume (Zimmer, Dachboden)
    lab,n=nd.label(~fest); weit=nd.distance_transform_edt(~fest)*h>=raum; gut=np.zeros(n+1,bool); gut[np.unique(lab[weit])]=True; gut[lab[0,0,0]]=True; gut[0]=False; luft=gut[lab]; print('Luft',luft.mean().round(3))
    luft=nd.binary_dilation(luft); keep=np.zeros(len(T),bool); r,q=punkte(T,h)
    for d in (1.5,3.,5.):
        p=q+N[r]*d; k=np.clip(((p-lo)/h).astype(int),0,g-1); ok=luft[k[:,0],k[:,1],k[:,2]]; keep[np.unique(r[ok])]=True
    keep[l<1e-6]=False
    return keep
from pxr import Usd,UsdGeom,UsdShade,Sdf,Gf,Vt,UsdUtils
FARB[0]=(27,28,30,255) # Schwarz ohne Blaustich
T,C,I=alles(); k=sichtbar(T,C); T,C,I=T[k],C[k],I[k]; print(len(T),'Dreiecke')
def netz(T,I,grad=38.):
    """Ecken zusammenfassen, Normalen nur über flache Kanten glätten (je Stein)"""
    n=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]); a=np.linalg.norm(n,axis=1); u=n/np.maximum(a,1e-12)[:,None]
    q=np.round(T.reshape(-1,3)*20).astype(np.int64); F=np.repeat(np.arange(len(T)),3); K=np.c_[np.repeat(I,3),q]; _,g=np.unique(K,axis=0,return_inverse=True); g=g.ravel(); o=np.argsort(g,kind='stable'); gs=g[o]; st=np.r_[0,np.flatnonzero(np.diff(gs))+1]; cnt=np.diff(np.r_[st,len(gs)]); out=np.zeros((len(F),3)); c=np.cos(np.radians(grad)); W=a.clip(1e-6)
    for m in np.unique(cnt):
        s=st[cnt==m]; idx=o[s[:,None]+np.arange(m)]; f=F[idx]; U=u[f]; d=np.einsum('nic,njc->nij',U,U)>c; out[idx.ravel()]=np.einsum('nij,njc->nic',d*W[f][:,None,:],U).reshape(-1,3)
    l=np.linalg.norm(out,axis=1); bad=l<1e-9; out[bad]=u[F[bad]]; out/=np.maximum(np.linalg.norm(out,axis=1),1e-9)[:,None]
    V=T.reshape(-1,3); key=np.c_[np.round(V*20).astype(np.int64),np.round(out*60).astype(np.int64)]; _,i,inv=np.unique(key,axis=0,return_index=True,return_inverse=True); return V[i],out[i],inv.ravel().astype(np.int32)
lin=lambda v:((v/255)/12.92 if v/255<=.04045 else ((v/255+.055)/1.055)**2.4)
aus=os.path.join(TMP,'haus.usdc'); os.path.exists(aus) and os.remove(aus); st=Usd.Stage.CreateNew(aus); UsdGeom.SetStageUpAxis(st,UsdGeom.Tokens.y); UsdGeom.SetStageMetersPerUnit(st,1.0); root=UsdGeom.Xform.Define(st,'/Haus'); st.SetDefaultPrim(root.GetPrim()); UsdGeom.Scope.Define(st,'/Haus/Mat'); nv=0
for c in np.unique(C):
    m=C==c; V,N,ix=netz(T[m],I[m]); nv+=len(V); s=np.array([1,-1,-1]); r,g,b,al=FARB[c]; nm=f'm_{c}'
    M=UsdGeom.Mesh.Define(st,'/Haus/'+nm); P=np.round((V*s*.0004+D),6).astype(np.float32); M.CreatePointsAttr(Vt.Vec3fArray.FromNumpy(P)); M.CreateFaceVertexCountsAttr(Vt.IntArray.FromNumpy(np.full(len(ix)//3,3,np.int32))); M.CreateFaceVertexIndicesAttr(Vt.IntArray.FromNumpy(ix)); M.CreateNormalsAttr(Vt.Vec3fArray.FromNumpy(np.round(N*s,3).astype(np.float32))); M.SetNormalsInterpolation('vertex'); M.CreateSubdivisionSchemeAttr('none'); M.CreateDoubleSidedAttr(bool(al<255)); M.CreateExtentAttr(Vt.Vec3fArray([Gf.Vec3f(*map(float,P.min(0))),Gf.Vec3f(*map(float,P.max(0)))]))
    mt=UsdShade.Material.Define(st,'/Haus/Mat/'+nm); sh=UsdShade.Shader.Define(st,f'/Haus/Mat/{nm}/pbr'); sh.CreateIdAttr('UsdPreviewSurface'); sh.CreateInput('diffuseColor',Sdf.ValueTypeNames.Color3f).Set(Gf.Vec3f(lin(r),lin(g),lin(b))); sh.CreateInput('roughness',Sdf.ValueTypeNames.Float).Set(.38); sh.CreateInput('metallic',Sdf.ValueTypeNames.Float).Set(.0)
    if al<255: sh.CreateInput('opacity',Sdf.ValueTypeNames.Float).Set(round(al/255,3))
    mt.CreateSurfaceOutput().ConnectToSource(sh.ConnectableAPI(),'surface'); UsdShade.MaterialBindingAPI.Apply(M.GetPrim()).Bind(mt)
st.GetRootLayer().Save(); z=ZIEL
if os.path.exists(z): os.remove(z)
print(UsdUtils.CreateNewARKitUsdzPackage(Sdf.AssetPath(aus),z),nv,'Ecken',round(os.path.getsize(z)/1e6,1),'MB')
