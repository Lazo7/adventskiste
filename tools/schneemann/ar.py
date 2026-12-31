"""Baut den Schneemann fuer AR aus dem Bauplan der App: modelle/schneemann/schneemann.usdz (Apple AR Quick Look) und schneemann.glb (Android, Scene Viewer).
Aufruf im Hauptordner des Repos: python3 tools/schneemann/ar.py    Voraussetzung: playwright mit Chromium, usd-core, numpy
Er steht fertig auf einer runden Schneeplatte (12 cm) und bewegt sich in einer Schleife von 10 Sekunden: schaut sich um, winkt, lueftet den Hut.
Verdeckte Steine und Noppen (Liste „innen“, „noppen“ im Bauplan) fehlen; der Oberkoerper biegt sich in AR nicht (starre Teile)."""
import sys,os,math,json,subprocess,time,tempfile,numpy as np
sys.path.insert(0,'tools'); from glb import glb,lin8
from playwright.sync_api import sync_playwright
ORT='modelle/schneemann/'; PORT='8806'; SEK=10; FPS=30
JS='''()=>{ const e=window.__sm, T=e('THREE'), B=e('brickRecords'), SE=e('studEntries'), SP=e('shapePools'), ST=e('studPools'), P={}, v=new T.Vector3(), nm=new T.Matrix3();
 const zu=(g,hex,geo,M)=>{ const k=g+'|'+hex, z=P[k]||(P[k]={p:[],n:[]}), pos=geo.attributes.position, nor=geo.attributes.normal, I=geo.index, N=I?I.count:pos.count; nm.getNormalMatrix(M); for(let i=0;i<N;i++){ const j=I?I.getX(i):i; v.fromBufferAttribute(pos,j).applyMatrix4(M); z.p.push(v.x,v.y,v.z); v.fromBufferAttribute(nor,j).applyMatrix3(nm).normalize(); z.n.push(v.x,v.y,v.z); } };
 SP.forEach(p=>p.list.forEach(r=>{ if(r.group>2&&!r.innen) zu(r.group,r.colorHex,p.mesh.geometry,r.baseMat); })); ST.forEach(p=>p.list.forEach(s=>{ const r=B[s.brickIdx]; if(r.group>2&&!s.verdeckt) zu(r.group,r.colorHex,p.mesh.geometry,s.baseMat); }));
 return {P,D:e('PIVOTS_LDU'),l:e('LDU')}; }'''
srv=subprocess.Popen([sys.executable,'-m','http.server',PORT,'-d','.'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
try:
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=b.new_page(); src=open(ORT+'snowman3d.js',encoding='utf-8').read().replace('  const cfg = {','  global.__sm = function (k) { return eval(k); };\n  const cfg = {',1)
        pg.route('**/snowman3d.js',lambda r:r.fulfill(status=200,body=src,headers={'Content-Type':'text/javascript; charset=utf-8'}))
        pg.route('**/_v.html',lambda r:r.fulfill(status=200,body='<!doctype html><body><script src="modelle/schneemann/schneemann_modell.js"></script><script src="modelle/schneemann/snowman3d.js"></script>',headers={'Content-Type':'text/html'}))
        pg.goto(f'http://localhost:{PORT}/_v.html'); pg.evaluate('()=>SM3D.ready.then(()=>1)'); R=pg.evaluate(JS); b.close()
finally: srv.terminate()
L=R['l']; PV={k:np.array([v[0],-v[1],-v[2]])*L for k,v in R['D'].items()}
TEILE={'3':'Koerper','4':'Hals','5':'Kopf','6':'Mund','7':'Hut','8':'ArmL','9':'ArmR'}; G={}
for k,z in R['P'].items():
    g,h=k.split('|'); G.setdefault(TEILE[g],{})[int(h)]=(np.array(z['p']).reshape(-1,3),np.array(z['n']).reshape(-1,3))
unten=min(v[0][:,1].min() for v in G['Koerper'].values()); print('Unterkante',round(unten*1000,2),'mm')
# ---------- Schneeplatte: rund, 12 cm, eine Platte hoch, Noppen nur ausserhalb des Schneemanns
def dreh(prof,seg):
    P=[];N=[]
    for (r0,y0),(r1,y1) in zip(prof,prof[1:]):
        n=np.array([y0-y1,r1-r0]); n=n/np.hypot(*n) # nach aussen
        for i in range(seg):
            a,b=2*math.pi*i/seg,2*math.pi*(i+1)/seg; q=lambda r,y,w:(r*math.sin(w),y,r*math.cos(w)); m=lambda w:(n[0]*math.sin(w),n[1],n[0]*math.cos(w))
            for t in (((r0,y0,a),(r0,y0,b),(r1,y1,b)),((r0,y0,a),(r1,y1,b),(r1,y1,a))):
                if len({(round(x[0]*math.sin(x[2]),7),round(x[1],7),round(x[0]*math.cos(x[2]),7)) for x in t})<3: continue
                P+=[q(*x) for x in t]; N+=[m(x[2]) for x in t]
    return np.array(P),np.array(N)
H=.0064; pl=[dreh([(0,unten-H),(.0594,unten-H),(.06,unten-H+.0006),(.06,unten-.0006),(.0594,unten),(0,unten)],96)]; f=np.concatenate([v[0] for v in G['Koerper'].values()]); f=f[f[:,1]<unten+.02]; fuss=np.hypot(f[:,0],f[:,2]).max(); no=dreh([(.0024,0),(.0024,.0015),(.0022,.0017),(0,.0017)],16)
for a in range(-8,8):
    for b in range(-8,8):
        x,z=(a+.5)*.008,(b+.5)*.008
        if fuss-.004<math.hypot(x,z)<.0555: pl.append((no[0]+[x,unten,z],no[1]))
G['Platte']={0xF4F6FA:tuple(np.concatenate(x) for x in zip(*pl))}; HOCH=-(unten-H)
# ---------- Bewegung (Drehpunkte wie in der App)
rot=lambda x,y,z:(lambda cx,sx,cy,sy,cz,sz:np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]])@np.array([[1,0,0],[0,cx,-sx],[0,sx,cx]])@np.array([[cz,-sz,0],[sz,cz,0],[0,0,1]]))(math.cos(x),math.sin(x),math.cos(y),math.sin(y),math.cos(z),math.sin(z))
def um(p,x=0,y=0,z=0,hoch=0): M=np.eye(4); M[:3,:3]=rot(x,y,z); M[:3,3]=p-M[:3,:3]@p+[0,hoch,0]; return M
sanft=lambda t:t*t*(3-2*t); fen=lambda t,a,b,c,d:sanft(min(1,max(0,(t-a)/(b-a))))*(1-sanft(min(1,max(0,(t-c)/(d-c)))))
def pose(t):
    g=math.pi/180; k=2*math.pi/SEK; w=fen(t,.6,1.2,4.0,4.7); hu=fen(t,5.7,6.6,7.5,8.4)
    yaw=um(PV['neck_yaw'],y=(15*math.sin(k*t)*(1-.6*hu)+9*w)*g); kopf=yaw@um(PV['head'],x=(-2+2.5*math.sin(2*k*t)+7*hu)*g); hut=kopf@um(PV['hat_tip'],x=-20*hu*g,hoch=.026*hu)
    return {'Platte':np.eye(4),'Koerper':np.eye(4),'Hals':yaw,'Kopf':kopf,'Mund':kopf@um(PV['mouth'],x=5*max(w,hu)*g),'Hut':hut,'ArmL':um(PV['arm_L'],y=11*w*math.sin(2*math.pi*1.45*(t-1.2))*g,z=(6+3*math.sin(2*k*t)+w*(30+14*math.sin(2*math.pi*1.45*(t-1.2))))*g),'ArmR':um(PV['arm_R'],z=-(6+3*math.sin(2*k*t+1)+30*hu)*g)}
def quat(M):
    w=math.sqrt(max(0,1+M[0,0]+M[1,1]+M[2,2]))/2; return np.array([w,(M[2,1]-M[1,2])/(4*w),(M[0,2]-M[2,0])/(4*w),(M[1,0]-M[0,1])/(4*w)])
BEW=['Hals','Kopf','Mund','Hut','ArmL','ArmR']
def spur(n,fps):
    q=[pose(i/fps%SEK)[n] for i in range(SEK*fps+1)]; return np.array([m[:3,3]+[0,HOCH,0] for m in q]),np.array([quat(m) for m in q])
def index(P,N):
    k=np.c_[np.round(P*1e5),np.round(N*60)].astype(np.int64); _,i,x=np.unique(k,axis=0,return_index=True,return_inverse=True); return P[i],N[i],x.ravel().astype(np.int32)
# Vorderseiten: Umlauf muss zur Normalen passen (Apple AR zeigt nur Vorderseiten)
for g in G.values():
    for h,(P,N) in g.items():
        T=P.reshape(-1,3,3); n=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]); fl=np.linalg.norm(n,axis=1); falsch=(n*N.reshape(-1,3,3).mean(1)).sum(1)<0; gut=fl>1e-13; T=T.copy(); M=N.reshape(-1,3,3).copy(); T[falsch]=T[falsch][:,::-1]; M[falsch]=M[falsch][:,::-1]; g[h]=(T[gut].reshape(-1,3),M[gut].reshape(-1,3)); falsch.any() and print('gedreht',falsch.sum())
print(sum(len(P) for g in G.values() for P,_ in g.values())//3,'Dreiecke')
rgb=lambda h:((h>>16)&255,(h>>8)&255,h&255)
# ---------- USDZ
from pxr import Usd,UsdGeom,UsdShade,Sdf,Gf,Vt,UsdUtils
aus=os.path.join(tempfile.mkdtemp(),'schneemann.usdc'); st=Usd.Stage.CreateNew(aus); UsdGeom.SetStageUpAxis(st,UsdGeom.Tokens.y); UsdGeom.SetStageMetersPerUnit(st,1.0); st.SetStartTimeCode(0); st.SetEndTimeCode(SEK*FPS); st.SetTimeCodesPerSecond(FPS); st.SetFramesPerSecond(FPS); w=UsdGeom.Xform.Define(st,'/Schneemann'); st.SetDefaultPrim(w.GetPrim()); UsdGeom.Scope.Define(st,'/Schneemann/Mat'); mats={}
for n,g in G.items():
    X=UsdGeom.Xform.Define(st,'/Schneemann/'+n); tr=X.AddTranslateOp(); 
    if n in BEW:
        o=X.AddOrientOp(UsdGeom.XformOp.PrecisionFloat); P,Q=spur(n,FPS)
        for i in range(1,len(Q)):
            if Q[i]@Q[i-1]<0: Q[i]*=-1
        for i in range(len(P)): tr.Set(Gf.Vec3d(*map(float,P[i])),i); o.Set(Gf.Quatf(*map(float,Q[i])),i)
    else: tr.Set(Gf.Vec3d(0,HOCH,0))
    for h,(P,N) in g.items():
        V,M_,ix=index(P,N); m=UsdGeom.Mesh.Define(st,f'/Schneemann/{n}/m_{h:06x}'); V=np.round(V,6).astype(np.float32); m.CreatePointsAttr(Vt.Vec3fArray.FromNumpy(V)); m.CreateFaceVertexCountsAttr(Vt.IntArray.FromNumpy(np.full(len(ix)//3,3,np.int32))); m.CreateFaceVertexIndicesAttr(Vt.IntArray.FromNumpy(ix)); m.CreateNormalsAttr(Vt.Vec3fArray.FromNumpy(np.round(M_,3).astype(np.float32))); m.SetNormalsInterpolation('vertex'); m.CreateSubdivisionSchemeAttr('none'); m.CreateDoubleSidedAttr(False); m.CreateExtentAttr(Vt.Vec3fArray([Gf.Vec3f(*map(float,V.min(0))),Gf.Vec3f(*map(float,V.max(0)))]))
        if h not in mats:
            mt=UsdShade.Material.Define(st,f'/Schneemann/Mat/m_{h:06x}'); s=UsdShade.Shader.Define(st,f'/Schneemann/Mat/m_{h:06x}/pbr'); s.CreateIdAttr('UsdPreviewSurface'); s.CreateInput('diffuseColor',Sdf.ValueTypeNames.Color3f).Set(Gf.Vec3f(*[x/65535 for x in lin8(rgb(h))])); s.CreateInput('roughness',Sdf.ValueTypeNames.Float).Set(.34); s.CreateInput('metallic',Sdf.ValueTypeNames.Float).Set(0.0); mt.CreateSurfaceOutput().ConnectToSource(s.ConnectableAPI(),'surface'); mats[h]=mt
        UsdShade.MaterialBindingAPI.Apply(m.GetPrim()).Bind(mats[h])
st.GetRootLayer().Save(); z=ORT+'schneemann.usdz'; os.path.exists(z) and os.remove(z); print(UsdUtils.CreateNewARKitUsdzPackage(Sdf.AssetPath(aus),z),round(os.path.getsize(z)/1e6,2),'MB')
# ---------- GLB
NE=[]; namen=list(G)
for n in namen:
    V=[];N=[];F=[];I=[];o=0
    for h,(P,M_) in G[n].items(): v,m,ix=index(P,M_); V.append(v);N.append(m);I.append(ix+o);o+=len(v);F.append(np.tile(lin8(rgb(h))+[65535],(len(v),1)))
    NE.append((n,*map(np.concatenate,(V,N,F,I)),False))
kn=[{'name':'Schneemann','children':list(range(1,len(namen)+1))}]+[{'name':n,'mesh':i,'translation':[0,HOCH,0]} for i,n in enumerate(namen)]
def anim(zu):
    f=15; t=zu((np.arange(SEK*f+1)/f).astype(np.float32),'SCALAR',5126,None,True); s=[];c=[]
    for n in BEW:
        P,Q=spur(n,f)
        for i in range(1,len(Q)):
            if Q[i]@Q[i-1]<0: Q[i]*=-1
        for pfad,a,typ in (('translation',P,'VEC3'),('rotation',Q[:,[1,2,3,0]],'VEC4')): s.append({'input':t,'output':zu(a.astype(np.float32),typ,5126),'interpolation':'LINEAR'}); c.append({'sampler':len(s)-1,'target':{'node':1+namen.index(n),'path':pfad}})
    return [{'name':'Schleife','samplers':s,'channels':c}]
glb(ORT+'schneemann.glb',NE,anim,kn); print('schneemann.glb',round(os.path.getsize(ORT+'schneemann.glb')/1e6,2),'MB')
