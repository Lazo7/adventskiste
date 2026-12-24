#!/usr/bin/env python3
"""Bauplan-Generator Schneemann 2.0 (Entwurf). Rechnet Kugeln aus echten Platten, Fliesen und Dachsteinen,
seitlich in alle sechs Richtungen gebaut (SNOT). Koordinaten LDraw: x rechts, -y oben, -z vorn. 1 Noppe = 20, 1 Platte = 8 LDU."""
import json, math, sys
import numpy as np
W,LIME,LILA,ROSA,ORANGE,ROT,GRUEN,DGRUEN,SCHWARZ,BRAUN,HGRAU,DGRAU,BGRUEN=15,27,85,29,25,4,2,288,0,70,71,72,10
EIS,LICHT,GOLD,DROT=323,1014,14,320
BACKEN=sys.argv[2] if len(sys.argv)>2 else 'gruppe'; NUR=len(sys.argv)>3
SCHNEE,BAUM,BAUCH,OBER,HALS,KOPF,MUND,HUT,ARML,ARMR=range(10)
teile=[]
V=lambda *a:np.array(a,float)
ORT={'p':None}
def add(part,col,pos,M,grp,ordn=None):
    pos=[float(a) for a in pos]; q=ORT['p'] if grp==1 else (pos[0],pos[2])
    teile.append([part,col,pos,np.array(M,float),grp,math.hypot(*q)])
def basis(n,a):
    """Matrix: lokales oben -> n, lokales +x -> a (a senkrecht n)"""
    c1=np.array(a,float); c2=-np.array(n,float); c3=np.cross(c1,c2); return np.column_stack([c1,c2,c3])
UP=V(0,-1,0); I3=np.eye(3)
def up(part,col,x,h,z,grp,rot=0,ordn=None):
    """Teil aufrecht, h = Oberkante ueber dem Deckel"""
    c,s=math.cos(math.radians(rot)),math.sin(math.radians(rot)); add(part,col,(x,-h,z),[[c,0,s],[0,1,0],[-s,0,c]],grp,ordn)
PL={(1,1):'3024',(2,1):'3023',(3,1):'3623',(4,1):'3710',(6,1):'3666',(2,2):'3022',(3,2):'3021',(4,2):'3020',(6,2):'3795',(4,4):'3031',(6,4):'3032'}
TI={(1,1):'3070b',(2,1):'3069b',(3,1):'63864',(4,1):'2431',(2,2):'3068b',(3,2):'26603',(4,2):'87079'}
PLG={**PL,(6,6):'3958',(8,4):'3035',(8,6):'3036',(8,8):'41539',(16,8):'92438',(16,16):'91405'}
TIG={**TI,(6,2):'69729',(4,4):'1751',(6,6):'10202'}
BR={(1,1):'3005',(2,1):'3004',(3,1):'3622',(4,1):'3010',(6,1):'3009'}
def rects(cells,sizes,flip=0):
    cells=set(cells); out=[]
    sz=sorted(sizes,key=lambda s:-s[0]*s[1])
    while cells:
        best=None
        c0=min(cells,key=lambda c:(c[1],c[0]) if flip else c)
        for (a,b) in sz:
            for (w,d) in ([(a,b),(b,a)] if not flip else [(b,a),(a,b)]):
                if all((c0[0]+i,c0[1]+j) in cells for i in range(w) for j in range(d)): best=(w,d); break
            if best: break
        w,d=best; out.append((c0[0],c0[1],w,d)); cells-={(c0[0]+i,c0[1]+j) for i in range(w) for j in range(d)}
    return out
def platte(tab,w,d,col,pos,n,u,v,grp,ordn=None):
    if w>=d: add(tab[(w,d)],col,pos,basis(n,u),grp,ordn)
    else: add(tab[(d,w)],col,pos,basis(n,v),grp,ordn)
AX=[V(1,0,0),V(0,1,0),V(0,0,1)]
def flaeche(C,n,u,v,c,H,grp,col=W,noppen=lambda i,j:False,glatt=True,colf=None):
    """Spalten H[(i,j)]=Lagen ueber dem Kern; oben Dachsteine, Viertelkreise oder Fliesen"""
    out=lambda i:1 if i>=0 else -1
    g=lambda i,j:H.get((i,j),0)
    lagen={}; fl={}
    for (i,j),h in H.items():
        if h<=0: continue
        k=colf(i,j) if colf else col
        du,dv=h-g(i+out(i),j),h-g(i,j+out(j)); p=C+n*(c+8*h)+u*(20*i+10)+v*(20*j+10); top=h
        if glatt and not noppen(i,j):
            if h>=2 and max(du,dv)>=2 and not(du>=2 and dv>=2):
                d=u*out(i) if du>=dv else v*out(j)
                c3=-d; c2=-n; add('54200',k,p,np.column_stack([np.cross(c2,c3),c2,c3]),grp); top=h-2
            elif du>=1 and dv>=1:
                a,b=u*out(i),v*out(j); M=basis(n,a)
                if np.dot(M[:,2],b)<0: M=basis(n,b)
                add('25269',k,p,M,grp); top=h-1
            else: fl.setdefault((h,k),set()).add((i,j)); top=h-1
        for l in range(top): lagen.setdefault((l,k),set()).add((i,j))
    for tab,src,off in((PL,lagen,1),(TI,fl,0)):
        for (l,k),cs in src.items():
            for (i,j,w,d) in rects(cs,tab.keys(),l%2):
                platte(tab,w,d,k,C+n*(c+8*(l+off))+u*(20*i+10*w)+v*(20*j+10*d),n,u,v,grp)
def kugel(C,R,c,grp,weg=lambda p:False,ohne=(),anpassen=None,noppen=None,tol=0):
    """Kugel um Kern-Wuerfel mit halber Kante c. Jede Wuerfelkante gehoert einer Flaeche (Windrad), die dort eine Noppe uebersteht."""
    m=c//20
    for ax in range(3):
        for s in(1,-1):
            n=AX[ax]*s
            name={(1,-1):'oben',(1,1):'unten',(2,-1):'vorn',(2,1):'hinten',(0,1):'rechts',(0,-1):'links'}[(ax,s)]
            if name in ohne: continue
            ua,va=((ax+1)%3,(ax+2)%3); u,v=AX[ua],AX[va]
            if name in('vorn','hinten'): u,v=AX[0],AX[1]*-1
            if name in('links','rechts'): u,v=AX[2],AX[1]*-1
            if name in('oben','unten'): u,v=AX[0],AX[2]
            H={}
            for i in range(-m-1,m+1):
                for j in range(-m-1,m+1):
                    ri,rj=(i<-m or i>=m),(j<-m or j>=m)
                    if ri and rj: continue
                    # Kanten: vorn/hinten besitzen links/rechts, links/rechts besitzen oben/unten, oben/unten besitzen vorn/hinten
                    if name in('vorn','hinten') and rj: continue
                    if name in('links','rechts') and ri: continue
                    if name in('oben','unten') and ri: continue
                    h=0
                    while True:
                        q=n*(c+8*h+4)+u*(20*i+10)+v*(20*j+10)
                        if np.linalg.norm(q)>R+tol or weg(C+q): break
                        h+=1
                    if h: H[(i,j)]=h
            if anpassen: anpassen(name,H)
            flaeche(C,n,u,v,c,H,grp,noppen=(lambda i,j,nm=name:noppen(nm,i,j)) if noppen else (lambda i,j:False),glatt=name!='unten')
hoehe=lambda p:-p[1]
rad=lambda p:math.hypot(p[0],p[2])

# ---------- Landschaft ueber den ganzen Deckel: 36 x 47 Noppen (28,8 x 37,6 cm) ----------
import random; rnd=random.Random(24)
X0,X1,Z0,Z1=-18,18,-25,22      # Noppen; -z = vorn (Aufkleberseite)
b=lambda x,z,cx,cz,r,h:h*math.exp(-((x-cx)**2+(z-cz)**2)/(r*r))
HAUS=(-220,250); TEICH=(-215,-300,118,84)
def bez(P,n):
    o=[]
    for k in range(n+1):
        t=k/n; q=[np.array(p,float) for p in P]
        while len(q)>1: q=[a*(1-t)+c*t for a,c in zip(q,q[1:])]
        o.append(q[0])
    return o
WEG=bez([(60,-480),(130,-340),(-30,-280),(10,-165)],7)+bez([(-140,-40),(-190,10),(-250,60),(-220,160)],4)
teich=lambda x,z:((x-TEICH[0])/TEICH[2])**2+((z-TEICH[1])/TEICH[3])**2
def boden(i,j):
    x,z=20*i+10,20*j+10
    h=1.3+b(x,z,270,330,150,8)+b(x,z,-20,430,130,5)+b(x,z,350,20,90,4.5)+b(x,z,-360,-20,90,5)+b(x,z,330,-440,130,5.5)+b(x,z,-350,-480,100,4)+.5*math.sin(x/47+1)*math.cos(z/61)
    r=math.hypot(x,z)
    if r<150: h=min(h,2) if r>118 else 1
    if abs(x-HAUS[0])<130 and abs(z-HAUS[1])<110: h=1
    d=min(math.hypot(x-p[0],z-p[1]) for p in WEG)
    if d<34: h=1
    t=teich(x,z)
    if t<1: return 1
    if t<1.45: h=max(2,min(h,3))
    return max(1,int(round(h)))
HF={(i,j):boden(i,j) for i in range(X0,X1) for j in range(Z0,Z1)}
def gelaende():
    lag={}; fl={}
    n4=((1,0),(-1,0),(0,1),(0,-1))
    for (i,j),h in HF.items():
        x,z=20*i+10,20*j+10; eis=teich(x,z)<1; k=EIS if eis else W; p=V(x,-8*(h+1),z); top=h
        fall={d:h-HF.get((i+d[0],j+d[1]),h) for d in n4}; st=max(fall.values()); tief=[d for d in n4 if fall[d]>=1]
        if st>=2 and h>=2:
            d=max(n4,key=lambda q:fall[q]); c3=-V(d[0],0,d[1]); c2=V(0,1,0); add('54200',k,p,np.column_stack([np.cross(c2,c3),c2,c3]),SCHNEE); top=h-2
        elif len(tief)==2 and tief[0][0]*tief[1][0]+tief[0][1]*tief[1][1]==0:
            a_,b_=V(tief[0][0],0,tief[0][1]),V(tief[1][0],0,tief[1][1]); M=basis(UP,a_)
            if np.dot(M[:,2],b_)<0: M=basis(UP,b_)
            add('25269',k,p,M,SCHNEE); top=h-1
        elif not eis and rnd.random()<.05: pass
        else: fl.setdefault((h,k),set()).add((i,j)); top=h-1
        for l in range(1,top+1): lag.setdefault((l,W),set()).add((i,j))
    for (i,j,w,d) in rects(HF.keys(),PLG.keys()): platte(PLG,w,d,W,V(20*i+10*w,-8,20*j+10*d),UP,V(1,0,0),V(0,0,1),SCHNEE)
    for tab,src in((PLG,lag),(TIG,fl)):
        for (l,k),cs in src.items():
            for (i,j,w,d) in rects(cs,tab.keys(),l%2): platte(tab,w,d,k,V(20*i+10*w,-8*(l+1),20*j+10*d),UP,V(1,0,0),V(0,0,1),SCHNEE)
bh=lambda x,z:8*(HF.get((math.floor(x/20),math.floor(z/20)),1)+1)
def objekt(x,z):
    ORT['p']=(x,z)
def tanne(x,z,ring,dreh=0):
    objekt(x,z); h=bh(x,z); up('4032',BRAUN,x,h+8,z,BAUM); up('3062b',BRAUN,x,h+24,z,BAUM); h+=18
    T_={60:('44375',16,22),40:('3960',14,20),30:('43898',12,18),20:('4740',10,14)}
    for n,R in enumerate(ring):
        part,sy,hh=T_[R]; top=h+hh
        up('3062b',DGRUEN,x,top-2,z,BAUM); up(part,DGRUEN,x,top,z,BAUM)
        if R>=30:
            for q in range(4 if R>30 else 3):
                a=(1.57 if R>30 else 2.1)*q+n*.8+dreh; up('4073' if q%2 else '98138',W,x+R*.76*math.cos(a),top-sy*.6+5,z+R*.76*math.sin(a),BAUM)
        h=top-2
    up('4589b',DGRUEN,x,h+22,z,BAUM); up('4073',W,x,h+4,z,BAUM)
GR,MI,KL=(60,60,40,40,30,20),(60,40,40,30,20),(40,30,20)
def haus(cx,cz):
    objekt(cx,cz); g=16
    wand={(i,j) for i in range(-5,5) for j in range(-3,3) if i in(-5,4) or j in(-3,2)}
    for l in range(4):
        for (i,j,w,d) in rects(wand,BR.keys(),l%2): platte(BR,w,d,DROT if l else DGRAU,V(cx+20*i+10*w,-(g+24*(l+1)),cz+20*j+10*d),UP,V(1,0,0),V(0,0,1),BAUM)
    h=g+96
    for l in range(3):                      # Satteldach, First laeuft quer; Schnee liegt drauf
        zc=80-20*l-20
        for s in(-1,1):
            for x in(-80,0,80): up('3037',W,cx+x,h+24*(l+1),cz+s*(zc-0),BAUM,0 if s<0 else 180)
        breit=zc-20
        if breit>0:
            for x in(-90,90):
                for zz in range(-breit+10,breit,20): up('3005',DROT,cx+x,h+24*(l+1),cz+zz,BAUM)
    for x in(-80,0,80): up('2431',W,cx+x,h+80,cz-10,BAUM); up('2431',W,cx+x,h+80,cz+10,BAUM)
    for k in range(4): up('3003',DGRAU,cx+60,h+36+24*k,cz+20,BAUM)
    up('3068b',W,cx+60,h+116,cz+20,BAUM)
    zf=cz-60; F=V(0,0,-1); R_=V(1,0,0)
    for x in(-60,60):                       # leuchtende Fenster
        for a in(-10,10):
            for c in(-10,10): add('3070b',LICHT,(cx+x+a,-(g+52+c),zf-8),basis(F,R_),BAUM)
        for c in(-30,30): add('63864',W,(cx+x,-(g+52+c),zf-8),basis(F,R_),BAUM)
    for c in(0,1,2): add('3069b',GRUEN,(cx,-(g+10+20*c),zf-8),basis(F,R_),BAUM)
    add('98138',GOLD,(cx+10,-(g+26),zf-13),basis(F,R_),BAUM); add('14769',BGRUEN,(cx,-(g+48),zf-14),basis(F,R_),BAUM); add('beere',ROT,(cx,-(g+36),zf-22),basis(F,R_),BAUM)
    add('3023',W,(cx,-(g+72),zf-8),basis(F,R_),BAUM); up('3020',HGRAU,cx,g+8,zf-20,BAUM)
    for s in(-1,1):
        for zz in(-20,20): add('3070b',LICHT,(cx+s*108,-(g+52),cz+zz),basis(V(s,0,0),V(0,0,1)),BAUM)
def laterne(x,z):
    objekt(x,z); h=bh(x,z); up('4032',SCHWARZ,x,h+8,z,BAUM); up('3062b',SCHWARZ,x,h+28,z,BAUM); up('30374',SCHWARZ,x,h+104,z,BAUM)
    up('4073',SCHWARZ,x,h+110,z,BAUM); up('3062b',LICHT,x,h+134,z,BAUM); up('4740',SCHWARZ,x,h+142,z,BAUM); up('98138',W,x,h+147,z,BAUM)
def geschenk(x,z,f,b_,gr=1):
    objekt(x,z); h=bh(x,z)
    if gr>1: up('3001',f,x,h+24,z,BAUM); up('87079',f,x,h+32,z,BAUM); up('3069b',b_,x,h+40,z,BAUM,90); up('2431',b_,x,h+40,z,BAUM)
    else: up('3003',f,x,h+24,z,BAUM); up('3068b',f,x,h+32,z,BAUM); up('3069b',b_,x,h+40,z,BAUM); up('3069b',b_,x,h+40,z,BAUM,90)
    up('beere',b_,x-6,h+50,z,BAUM); up('beere',b_,x+6,h+50,z,BAUM)
def zaun(x,z,n):
    objekt(x,z)
    for k in range(n+1):
        px=x+80*k; h=bh(px,z); up('3062b',BRAUN,px,h+24,z,BAUM); up('3062b',BRAUN,px,h+44,z,BAUM); up('98138',W,px,h+50,z,BAUM)
        if k<n:
            for c in(16,34): add('2431',BRAUN,(px+40,-(h+c),z-6),basis(V(0,0,-1),V(1,0,0)),BAUM)
def schlitten(x,z,rot):
    objekt(x,z); h=bh(x,z); c,s=math.cos(math.radians(rot)),math.sin(math.radians(rot)); L_=lambda a,d:(x+a*c+d*s,z-a*s+d*c)
    for d in(-14,14):
        q=L_(0,d); up('2431',BRAUN,q[0],h+8,q[1],BAUM,rot)
        for a in(-22,22): q=L_(a,d); up('4073',BRAUN,q[0],h+16,q[1],BAUM)
    up('87079',ROT,x,h+24,z,BAUM,rot); q=L_(36,0); up('3069b',BRAUN,q[0],h+32,q[1],BAUM,rot+90)
def fels(x,z):
    objekt(x,z); h=bh(x,z); up('3003',DGRAU,x,h+16,z,BAUM,20); up('15068',W,x,h+26,z,BAUM,20); up('3005',HGRAU,x+28,h+12,z-8,BAUM,35)
if not NUR:
    gelaende()
    objekt(0,-300)
    for n,p in enumerate(WEG): ORT['p']=tuple(p); up('14769',HGRAU,p[0]+(9 if n%2 else -9),bh(*p)+8,p[1],BAUM)
    haus(*HAUS); laterne(150,-215); laterne(-90,140)
    for x,z,g_ in((255,330,GR),(150,390,MI),(330,240,MI),(20,400,GR),(-70,370,KL),(330,40,MI),(285,-60,KL),(-325,-40,MI),(-335,-150,KL),(300,-400,GR),(225,-450,KL),(335,-280,KL),(-330,-460,MI),(120,60,KL),(240,170,KL),(-325,400,KL)): R_=g_[0]+8; tanne(max(-368+R_,min(368-R_,x)),max(-508+R_,min(444-R_,z)),g_,x*.01)
    geschenk(130,-95,ROT,GOLD); geschenk(172,-60,LILA,LIME,2); schlitten(-70,-385,25); zaun(-345,115,1); zaun(-160,115,0); fels(210,-160+20); fels(-90,-215); zaun(180,-330,1)

# ---------- Koerper: Kugel R 104 (8,3 cm) ----------
BM=92; CB=V(0,-BM,0); RB=104
for k in range(5):
    for t in(-40,0,40): up('2456',W,0 if k%2 else t,BM-60+24*(k+1),t if k%2 else 0,OBER,0 if k%2 else 90)
KNOPF=(1,-1,-3)
VH={}
def koerper(name,H):
    if name=='vorn':
        for j0 in KNOPF:                # ebener Sitz fuer die drei Knoepfe
            zs=[(i,j) for i in(-1,0) for j in(j0,j0+1)]; mh=min(H.get(z,0) for z in zs)
            for z in zs: H[z]=mh
        VH.update(H)
kugel(CB,RB,60,OBER,weg=lambda p:hoehe(p)<16 or hoehe(p)>160,anpassen=koerper)
FR=V(0,0,-1); RE=V(1,0,0)
for j0 in KNOPF: add('14769',DGRAU,(0,-(BM+20*j0+28),-(60+8*VH[(0,j0)]+8)),basis(FR,RE),OBER)

# ---------- Schal ----------
for q in range(4):
    up('27507',LILA,0,168,0,OBER,90*q); up('48092',LILA,0,192,0,OBER,90*q+45); up('27507',LILA,0,200,0,OBER,90*q)
def schalende(cols,js,plus,rund=True):
    # liegt auf den Koerperlagen auf; Stufen >= 2 Platten bekommen einen Dachstein
    zz={}
    for j in js: zz[j]=max(VH.get((i,j),0) for i in cols)+plus
    lj=list(js)
    for a,b in zip(lj,lj[1:]): zz[b]=max(zz[b],zz[a]-1)      # Stoff faellt weich, keine Loecher
    for a,b in zip(lj[::-1],lj[::-1][1:]): zz[b]=max(zz[b],zz[a]-1)
    w=len(cols); x=20*cols[0]+10*w
    for n,j in enumerate(js):
        hm=BM+20*j+10; z0=min(VH.get((i,j),0) for i in cols)
        for l in range(z0,zz[j]-1): platte(PL,w,1,LILA,V(x,-hm,-(60+8*(l+1))),FR,RE,V(0,1,0),OBER)
        z=-(60+8*zz[j])
        if n==len(js)-1:
            add('25269',LILA,(20*cols[0]+10,-hm,z),basis(FR,V(0,1,0)) if np.dot(basis(FR,V(0,1,0))[:,2],V(-1,0,0))>0 else basis(FR,V(-1,0,0)),OBER)
            add('25269',LILA,(20*cols[-1]+10,-hm,z),basis(FR,V(1,0,0)) if np.dot(basis(FR,V(1,0,0))[:,2],V(0,1,0))>0 else basis(FR,V(0,1,0)),OBER)
        elif zz[j]-zz[js[n+1]]>=2:
            d=V(0,1,0); c2=-FR; c3=-d
            for i in cols: add('54200',LILA,(20*i+10,-hm,z),np.column_stack([np.cross(c2,c3),c2,c3]),OBER)
        else: platte(TI,w,1,LILA,V(x,-hm,z),FR,RE,V(0,1,0),OBER)
schalende((2,3),(3,2,1,0,-1,-2,-3),1); schalende((1,2),(3,2,1,0,-1),3)
add('15068',LILA,(42,-180,-95),basis(FR,RE),OBER)

# ---------- Hals und Kopf: Kugel R 68 (5,4 cm) ----------
KM=256; CK=V(0,-KM,0); RK=68
up('3941',W,0,184,0,HALS); up('3941',W,0,208,0,HALS); up('4032',W,0,216,0,HALS)
for k in range(3):
    for t in(-20,20): up('3001',W,0 if k%2==0 else t,KM-40+24*(k+1),t if k%2==0 else 0,KOPF,0 if k%2==0 else 90)
up('3031',W,0,KM+40,0,KOPF)
def kopf(name,H):
    if name=='vorn':
        for i in(-2,-1,0,1):
            for j in(-2,-1): H[(i,j)]=1            # Nische fuer den Mund
            for j in(-3,): H[(i,j)]=min(H.get((i,j),0),1)
            H[(i,0)]=3
kugel(CK,RK,40,KOPF,weg=lambda p:hoehe(p)>KM+56 or (hoehe(p)<200) or (p[2]<-38 and hoehe(p)<KM-40),anpassen=kopf,tol=2,noppen=lambda nm,i,j:nm=='oben' and math.hypot(i+.5,j+.5)<1.7)
F0=64  # Vorderkante Gesicht
for s in(-1,1):
    add('98138',SCHWARZ,(s*20,-(KM+31),-(F0+4)),basis(FR,RE),KOPF); add('glanz',W,(s*20+3,-(KM+35),-(F0+4.6)),basis(FR,RE),KOPF)
    a=math.radians(38)*s; n=V(math.sin(a),0,-math.cos(a)); t=V(math.cos(a),0,math.sin(a)); m=V(s*47,-(KM+9),-58)
    if BACKEN=='gross': add('14769',ROSA,m,basis(n,t),KOPF)
    elif BACKEN=='klein': add('3062b',W,m-n*6,basis(n,t),KOPF); add('98138',ROSA,m+n*1,basis(n,t),KOPF)
    else:
        add('4032',W,m-n*7,basis(n,t),KOPF)
        for q in(-10,10):
            for w_ in(-10,10): add('98138',ROSA,m+n*1+t*q+V(0,1,0)*w_,basis(n,t),KOPF)
# Karotte
add('3062b',ORANGE,(0,-(KM+14),-(F0+16)),basis(FR,RE),KOPF); add('4589b',ORANGE,(0,-(KM+14),-(F0+40)),basis(FR,RE),KOPF)
# Mund: weisse Oberlippe steht fest, dahinter rutscht das schwarze Halbrund mit der Laechel-Linie nach unten (Visier um die Kopfmitte)
add('1746',W,(0,-KM,-F0),basis(FR,RE),KOPF)
add('1746',SCHWARZ,(0,-KM,-(F0-8)),basis(FR,RE),MUND); add('1748',ROT,(0,-(KM-19),-(F0-7.4)),basis(FR,RE),MUND)
add('schlauch',SCHWARZ,(0,-KM,-(F0-3)),basis(FR,RE),MUND)

# ---------- Hut ----------
hut0=len(teile); HB=KM+56
up('74611',LIME,0,HB+8,0,HUT); up('87081',LILA,0,HB+32,0,HUT)
for k in range(3): up('87081',LIME,0,HB+56+24*k,0,HUT)
up('60474',LIME,0,HB+112,0,HUT); up('3960i',LIME,0,HB+120,0,HUT)
# Stechpalme vorn rechts am Hutband
for w,(dx,dy,ro) in enumerate(((-20,5,158),(20,9,28))):
    a=math.radians(28); n=V(math.sin(a),0,-math.cos(a)); t=V(math.cos(a),0,math.sin(a)); up_=V(0,-1,0); r=math.radians(ro)
    tt=t*math.cos(r)+up_*math.sin(r); p=V(math.sin(a)*42,-(HB+22),-math.cos(a)*42)+t*dx+up_*dy+n*2
    add('blatt',BGRUEN,p,basis(V(*(n*math.cos(.5*(1 if w else -1))+t*math.sin(.5*(1 if w else -1)))),(tt-n*0) if False else (lambda nn:(tt-nn*np.dot(tt,nn))/np.linalg.norm(tt-nn*np.dot(tt,nn)))(n*math.cos(.5)+t*math.sin(.5)*(1 if w else -1))),HUT)
for dx,dy in((-6,1),(8,-1)):
    p=V(math.sin(a)*42,-(HB+20),-math.cos(a)*42)+t*dx+up_*dy+n*12; add('beere',ROT,p,basis(n,t),HUT)
ax,az=math.radians(5),math.radians(-6)
Rx=np.array([[1,0,0],[0,math.cos(ax),-math.sin(ax)],[0,math.sin(ax),math.cos(ax)]]); Rz=np.array([[math.cos(az),-math.sin(az),0],[math.sin(az),math.cos(az),0],[0,0,1]])
T=Rz@Rx; P0=V(0,-HB,0)
for r in teile[hut0:]: r[2]=list(P0+V(0,-4,0)+T@(np.array(r[2])-P0)); r[3]=T@r[3]

# ---------- Arme (Aeste) ----------
SH=128
for s,g in((1,ARML),(-1,ARMR)):
    def stab(part,x,h,z,wi,drz=0):   # Stab in Richtung wi (Grad ueber waagerecht), Anfang bei x,h
        a=math.radians(wi); d=V(s*math.cos(a),-math.sin(a),-math.sin(math.radians(drz))); d/=np.linalg.norm(d)
        q=np.cross(d,V(0,0,1)); q/=np.linalg.norm(q); L={'30374':80,'87994':60,'48729b':28,'3062b':24}[part]
        add(part,BRAUN,V(s*x,-h,z)+d*L,basis(d,q),g); return V(x,h,z)+V(d[0]*s,-d[1],d[2])*L
    e=stab('3062b',84,SH,0,28); e=stab('30374',90,SH+3,0,28,6)
    f=stab('87994',*e[:2],e[2],48,10); m=V(84,SH+2,0)*.35+e*.65
    stab('48729b',*(m[:2]),m[2],78,20); stab('48729b',*(e*.45+f*.55)[:2],(e*.45+f*.55)[2],8,25); stab('48729b',*(e*.3+f*.7)[:2],(e*.3+f*.7)[2],88,-20)

# ---------- Reihenfolge und Ausgabe ----------
folge={SCHNEE:0,BAUM:1,OBER:2,BAUCH:2,HALS:3,KOPF:4,MUND:5,ARML:6,ARMR:6,HUT:7}
for r in teile: r.append(-r[2][1])
teile.sort(key=lambda r:(folge[r[4]],r[5] if r[4]==1 else (r[5]+r[6]*4 if r[4]==0 else round(r[6]/12)),r[6] if r[4]==1 else math.atan2(r[2][2],r[2][0])))
raus=[]; ng={}
for r in teile: ng.setdefault(folge[r[4]],[]).append(r)
stufe={0:(1,2),1:(3,3),2:(4,8),3:(9,9),4:(9,10),5:(11,11),6:(11,11),7:(12,13)}
for g,l in sorted(ng.items()):
    a,b=stufe[g]
    for k,r in enumerate(l):
        f=lambda q:int(q) if abs(q-round(q))<1e-6 else round(q,3)
        raus.append([r[0],r[1]]+[f(q) for q in r[2]]+[[f(q) for q in r[3].flatten()],r[4],a+int((b-a+1)*k/len(l)*.999)])
hoechst=max(-t[3] for t in raus)
dreh={'torso':[0,-60,0],'neck_yaw':[0,-190,0],'head':[0,-216,0],'mouth':[0,-(KM-4),0],'hat_flip':[0,-(HB+40),0],'hat_tip':[0,-HB,60],'arm_L':[84,-SH,0],'arm_R':[-84,-SH,0]}
out=sys.argv[1]
open(out,'w',encoding='utf-8').write('/* Bauplan des 3D-Schneemanns 2.0 (Entwurf), erzeugt von bau.py: %d Teile, %.1f mm hoch */\nwindow.SM3D_MODELL = {\n  version: "2.0-entwurf",\n  biegung: {von:-50, bis:-190, schulter:-%d},\n  blase: [84,-353,0],\n  drehpunkte: %s,\n  teile: %s\n};\n'%(len(raus),hoechst*.4,SH,json.dumps(dreh),json.dumps(raus,separators=(',',':'))))
from collections import Counter
print(len(raus),'Teile',round(hoechst*.4),'mm',Counter(t[6] for t in raus)); print(Counter(t[0] for t in raus))
