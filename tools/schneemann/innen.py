# innen.py : ermittelt nie sichtbare Steine/Noppen (ID-Bilder je Baugruppe aus vielen Richtungen) und schreibt sie in den Bauplan
import asyncio, subprocess, time, sys, json, re
from playwright.async_api import async_playwright
M='modelle/schneemann/schneemann_modell.js'; PORT='8805'  # im Hauptordner des Repos starten
JS='''async()=>{ const e=k=>window.__sm(k), T=window.THREE3=e('THREE');
 const recs=e('brickRecords'), se=e('studEntries'), sp=e('shapePools'), st=e('studPools'), R=e('renderer'), root=e('rootGroup');
 const N=1536, rt=new T.WebGLRenderTarget(N,N,{colorSpace:T.NoColorSpace}), buf=new Uint8Array(N*N*4), mat=new T.MeshBasicMaterial({toneMapped:false});
 const A=recs.length, seenA=new Uint8Array(A+se.length+1), cnt=new Uint16Array(A+se.length+1), col=(i,c)=>{const v=i+1; c.setRGB((v&255)/255,((v>>8)&255)/255,(v>>16)/255)};
 const stIdx=new Map(se.map((s,k)=>[s,k])), z=new T.Matrix4().makeScale(0,0,0);
 const grp=[[0,1,2],[3,4],[5,6],[7],[8,9]];
 for(const G of grp){ const GR=G[0]===0?14:30, S=new T.Scene(), c=new T.Color(), box=new T.Box3(), v=new T.Vector3();
  const bau=(list,geo,id,mm,g)=>{const l=list.filter(x=>G.includes(g(x))); if(!l.length) return; const m=new T.InstancedMesh(geo,mat,l.length); m.frustumCulled=false; l.forEach((x,k)=>{m.setMatrixAt(k,mm(x)); col(id(x),c); m.setColorAt(k,c); box.expandByPoint(v.setFromMatrixPosition(mm(x)))}); S.add(m)};
  sp.forEach(p=>bau(p.list,p.mesh.geometry,r=>r.idx,r=>r.baseMat,r=>r.group)); st.forEach(p=>bau(p.list,p.mesh.geometry,s=>A+stIdx.get(s),s=>s.baseMat,s=>s.group));
  const ctr=box.getCenter(new T.Vector3()), rad=box.getSize(new T.Vector3()).length()/2+.03, cam=new T.OrthographicCamera(-rad,rad,rad,-rad,.01,4);
  const el=G[0]===0?[8,22,38,55,75,90]:[-12,2,15,30,50,75];
  for(const h of el) for(let a=0;a<360;a+=(h>85?360:20)){ const p=h*Math.PI/180,y=a*Math.PI/180; cam.position.set(ctr.x+Math.sin(y)*Math.cos(p)*1.5,ctr.y+Math.sin(p)*1.5,ctr.z+Math.cos(y)*Math.cos(p)*1.5); cam.lookAt(ctr);
   R.setRenderTarget(rt); R.setClearColor(0,1); R.clear(); R.render(S,cam); R.readRenderTargetPixels(rt,0,0,N,N,buf);
   cnt.fill(0); for(let i=0;i<buf.length;i+=4){const q=buf[i]|(buf[i+1]<<8)|(buf[i+2]<<16); if(q&&q<seenA.length&&cnt[q]<65000&&++cnt[q]>=(q>A?5:GR)) seenA[q]=1} }
 }
 R.setRenderTarget(null);
 return {innen:recs.map((r,i)=>i).filter(i=>!/^(2456|3001|3941|91405|92438)$/.test(recs[i].part)&&!seenA[i+1]&&!(se.some((s,k)=>s.brickIdx===i&&seenA[A+k+1]))), noppen:se.map((s,k)=>seenA[A+k+1]?'0':'1').join('')} }'''
s=open(M,encoding='utf-8').read(); s=re.sub(r'  innen: \[.*?\],\n  noppen: ".*?",\n','',s); open(M,'w',encoding='utf-8').write(s)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=await b.new_page(viewport={'width':300,'height':300})
    src=open('modelle/schneemann/snowman3d.js',encoding='utf-8').read().replace("  const cfg = {","  global.__sm = function (k) { return eval(k); };\n  const cfg = {",1)
    async def eng(r): await r.fulfill(status=200,body=src,headers={'Content-Type':'text/javascript; charset=utf-8'})
    async def mod(r): await r.fulfill(status=200,body=s,headers={'Content-Type':'text/javascript; charset=utf-8'})
    await pg.route('**/snowman3d.js',eng); await pg.route('**/schneemann_modell.js',mod)
    await pg.route('**/_v.html',lambda r:r.fulfill(status=200,body='<!doctype html><body><script src="modelle/schneemann/schneemann_modell.js"></script><script src="modelle/schneemann/snowman3d.js"></script>',headers={'Content-Type':'text/html'}))
    await pg.goto(f'http://localhost:{PORT}/_v.html'); await pg.evaluate("()=>SM3D.ready.then(()=>1)"); r=await pg.evaluate(JS); await b.close(); return r
srv=subprocess.Popen(['python3','-m','http.server',PORT,'-d','.'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
try: r=asyncio.run(main())
finally: srv.terminate()
s=s.replace("  drehpunkte:",'  innen: %s,\n  noppen: "%s",\n  drehpunkte:'%(json.dumps(r['innen'],separators=(',',':')),r['noppen']),1); open(M,'w',encoding='utf-8').write(s)
print(M,'innen',len(r['innen']),'Noppen',len(r['noppen']),'verdeckt',r['noppen'].count('1'))
