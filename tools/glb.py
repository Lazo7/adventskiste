"""Schreibt eine GLB fuer Scene Viewer (AR auf Android): ohne Erweiterungen, hoechstens zwei Materialien (Stein, Glas), Farben je Ecke, auf Wunsch mit Bewegung.
Vorgaben von Google (Stand Dezember 2026): hoechstens 15 MB, empfohlen 10 MB und 100.000 Dreiecke; Draco steht nicht in der Liste."""
import json,struct,numpy as np
def lin8(c): return [round((v/255/12.92 if v/255<=.04045 else ((v/255+.055)/1.055)**2.4)*65535) for v in c]
def glb(ziel,netze,anim=None,knoten=None):
    """netze: [(Name, Ecken, Normalen, Farben u16 RGBA, Index, durchsichtig)]"""
    B=[];o=0;bv=[];ac=[];me=[]
    def zu(a,typ,ct,ziel_=None,mm=False):
        nonlocal o; b=a.tobytes(); b+=b'\0'*(-len(b)%4); B.append(b); v={'buffer':0,'byteOffset':o,'byteLength':len(b)}; ziel_ and v.update(target=ziel_); bv.append(v); o+=len(b); d={'bufferView':len(bv)-1,'componentType':ct,'count':len(a),'type':typ}
        if ct==5123 and typ=='VEC4': d['normalized']=True
        if mm: d.update(min=a.min(0).tolist(),max=a.max(0).tolist()) if a.ndim>1 else d.update(min=[float(a.min())],max=[float(a.max())])
        ac.append(d); return len(ac)-1
    for nm,V,N,F,X,al in netze:
        me.append({'name':nm,'primitives':[{'attributes':{'POSITION':zu(V.astype(np.float32),'VEC3',5126,34962,True),'NORMAL':zu(N.astype(np.float32),'VEC3',5126,34962),'COLOR_0':zu(F.astype(np.uint16),'VEC4',5123,34962)},'indices':zu(X.astype(np.uint32),'SCALAR',5125,34963),'material':1 if al else 0}]})
    j={'asset':{'version':'2.0','generator':'Adventskiste'},'scene':0,'scenes':[{'nodes':[0]}],'nodes':knoten or ([{'name':'Modell','children':list(range(1,len(me)+1))}]+[{'mesh':i,'name':m['name']} for i,m in enumerate(me)]),'meshes':me,
       'materials':[{'name':'Stein','pbrMetallicRoughness':{'baseColorFactor':[1,1,1,1],'metallicFactor':0,'roughnessFactor':.4}},{'name':'Glas','alphaMode':'BLEND','pbrMetallicRoughness':{'baseColorFactor':[1,1,1,1],'metallicFactor':0,'roughnessFactor':.2}}],'accessors':ac,'bufferViews':bv}
    if anim: j['animations']=anim(zu)
    if not any(x[5] for x in netze): j['materials'].pop()
    j['buffers']=[{'byteLength':o}]; s=json.dumps(j,separators=(',',':')).encode(); s+=b' '*(-len(s)%4); b=b''.join(B); open(ziel,'wb').write(b'glTF'+struct.pack('<II',2,28+len(s)+len(b))+struct.pack('<I',len(s))+b'JSON'+s+struct.pack('<I',len(b))+b'BIN\0'+b)
