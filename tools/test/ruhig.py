"""Browser-Test der ruhigen Aufnahmen ab 3.20 (Playwright, Chrome). Aufruf: python3 tools/test/ruhig.py [--kurz]
Prueft an einer Kopie der App mit einem gestellten Kamerabild (Vorschaubild des Hauses, verschoben, gedreht, kleiner): Zielhilfe und Ausgleich beim Foto vom Tag,
fremdes Motiv, Geisterbild aus, Melde-Blatt (oeffnet sofort, Bild kommt nach), Lage der Knoepfe auf dem Handy quer und hoch in allen Themes.
Nicht pruefbar: echte Kamera und ihre Aufloesung, Tempo auf dem iPhone, Safari."""
import os, io, random
_p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'galerie.py'); _s=open(_p,encoding='utf-8').read(); exec(_s[:_s.index('\nasync def main():')].replace('__file__','_p').replace("'ak-test-galerie')","'ak-test-ruhig')"))
from PIL import Image, ImageDraw
def szene(dx=0,dy=0,g=1.0,r=0,fremd=False,B=1080,H=1920): # Haus auf unruhigem Grund; Rahmen = 80 % der Breite
    z=random.Random(9 if fremd else 4); W0=2600; b=Image.new('RGB',(W0,W0),(96,72,54)); d=ImageDraw.Draw(b)
    for _ in range(900): x,y=z.randrange(W0),z.randrange(W0); w=z.randrange(8,60); c=z.randrange(60,130); d.rectangle((x,y,x+w,y+w//2),fill=(c,c-18,c-34))
    if not fremd: h=Image.open(R+'/modelle/haus/haus.webp').convert('RGBA'); k=760/h.width; h=h.resize((760,round(h.height*k))); b.paste(h,((W0-760)//2,(W0-h.height)//2),h)
    b=b.rotate(-r,Image.BICUBIC); s=round(W0/g); q=(B/g,H/g); cx,cy=W0/2-dx*B/g,W0/2-dy*B/g; return b.crop((round(cx-q[0]/2),round(cy-q[1]/2),round(cx+q[0]/2),round(cy+q[1]/2))).resize((B,H),Image.BICUBIC)
def jpgb(i,q=92): o=io.BytesIO(); i.save(o,'JPEG',quality=q); return o.getvalue()
def film(i,n): p=os.path.join(tempfile.gettempdir(),f'ak-ruhig-{n}.mjpeg'); open(p,'wb').write(jpgb(i,90)*4); return p
RECHT="""()=>{const r=e=>{const q=document.getElementById(e).getBoundingClientRect();return q.width?[q.left,q.top,q.right,q.bottom]:null},f=r('shotFrame'),o=[];const ui=document.getElementById('shotUI').style.display==='flex'?['shotUI','ghostBtn','shutBtn','shotCancel','shotKeep','shotRetake']:['capUI','capL','capShut','capX','capDone','capModes'];
 const t=document.querySelector('#'+ui[0]+' .shotTop').getBoundingClientRect(),L=ui.slice(1).filter(i=>{const e=document.getElementById(i);return e.offsetParent&&getComputedStyle(e).visibility!=='hidden'}).map(i=>[i,...r(i)]); L.push(['Text',t.left,t.top,t.right,t.bottom]);
 for(const a of L){ if(a[1]<-1||a[2]<-1||a[3]>innerWidth+1||a[4]>innerHeight+1) o.push(a[0]+' ragt hinaus'); if(a[1]<f[2]-1&&a[3]>f[0]+1&&a[2]<f[3]-1&&a[4]>f[1]+1) o.push(a[0]+' über dem Bild'); for(const b of L) if(a[0]<b[0]&&!(a[0]==='Text'&&0)&&a[1]<b[3]-1&&a[3]>b[1]+1&&a[2]<b[4]-1&&a[4]>b[2]+1) o.push(a[0]+' / '+b[0]); }
 document.querySelectorAll('#'+ui[0]+' button,#'+ui[0]+' .shotTop>div').forEach(e=>{ const g=document.createRange();g.selectNodeContents(e);const q=g.getBoundingClientRect(),z=e.getBoundingClientRect(); if(e.offsetParent&&e.textContent&&(q.left<z.left-1||q.right>z.right+1)) o.push((e.id||e.textContent)+' abgeschnitten'); }); return o}"""
async def main():
  async with async_playwright() as p:
    arg=['--use-fake-device-for-media-stream','--use-fake-ui-for-media-stream']; vor_tag=base64.b64encode(jpgb(szene().crop((108,192,972,1728)))).decode()
    async def foto(name,bild,soll,vp=(430,873),aus=False):
        b=await p.chromium.launch(args=arg+[f'--use-file-for-fake-video-capture={film(bild,name)}']); c,pg=await geraet(b,None,'t1','XV',D(2026,12,24,18,0),vp=vp)
        await pg.evaluate("""async z=>{window.__b=await (await fetch('data:image/jpeg;base64,'+z)).blob();await __t.run("phPut({key:'tag-23-vorne',day:23,kind:'vorne',nr:0,ts:1,by:'t1',blob:window.__b})")}""",vor_tag)
        await pg.evaluate("()=>{__t.run(\"startShots(24,['vorne'])\")}"); await bis(pg,"()=>document.getElementById('cam').videoWidth>0&&!!__t.get('ziel.ref')")
        if aus: await pg.click('#ghostBtn')
        t0=await txt(pg,'shotTitle')
        for _ in range(14): await vor(pg,400)
        t=await txt(pg,'shotTitle'); await pg.screenshot(path=O+f'ziel-{name}.png'); ok('Zielhilfe '+name,(t==soll if soll else t==t0 and await pg.evaluate("()=>document.getElementById('shotDir').hidden")),t)
        await pg.click('#shutBtn'); await vor(pg,600); await pg.screenshot(path=O+f'ziel-{name}-pruef.png'); ok('  Überschrift wieder da',await txt(pg,'shotTitle')==t0); await pg.click('#shotKeep'); await vor(pg,900)
        r=await pg.evaluate("""async()=>{const r=(await __t.run('phAll()')).find(x=>x.key==='tag-24-vorne');if(!r)return null;const bm=await createImageBitmap(r.blob);window.__r=r;await __t.run("zielRef({blob:window.__b})");const a=bm.width,k=document.createElement('canvas');k.width=k.height=320;const x=k.getContext('2d');x.drawImage(bm,0,(bm.height-a)/2,a,a,32,32,256,256);window.__k=x.getImageData(0,0,320,320);const m=__t.run('zielMess(window.__k)');return [bm.width,bm.height,m&&[m.x*125,m.y*125,(m.s-1)*100,m.r*57.3].map(v=>+v.toFixed(2))]}""")
        ok('  gespeichert',r is not None and r[0]==864 and r[1]>=1152,r and r[:2]); m=r and r[2]
        if soll is not None or aus: ok('  sitzt wie am Vortag',m is not None and max(abs(v) for v in m)<.8,m)
        else: ok('  fremdes Motiv bleibt unangetastet',m is None,m)
        ok('  keine Skriptfehler',not pg.er,pg.er); await b.close()
    await foto('passt',szene(.008,-.006),'Passt'); await foto('rechts',szene(.075,.01),'Etwas nach rechts'); await foto('hoch',szene(-.01,-.07),'Etwas nach oben'); await foto('naeher',szene(.01,0,.9),'Etwas näher heran')
    await foto('gedreht',szene(0,.01,1,4.5),'Handy etwas nach rechts drehen'); await foto('fremd',szene(fremd=True),None); await foto('geist-aus',szene(.06,0),None,aus=True)
    # --- Melde-Blatt
    b=await p.chromium.launch(args=arg)
    for k,vp in (('bp',(430,873)),('std',(1180,820))):
        c,pg=await geraet(b,None,'t1','XV',D(2026,12,31,10,0),k=k,vp=vp); await pg.evaluate(SEED,{'a':1,'b':24}); await pg.evaluate("()=>{__t.run('openHome()')}"); await vor(pg,500); await pg.evaluate("()=>{__t.run('rqStart()')}"); r=await pg.evaluate("()=>[!document.getElementById('reqSheet').hidden,!!document.querySelector('.rqSlot.wart'),__t.get('RM.imgs.length')]"); ok(f'Melde-Blatt {k} sofort offen',r==[True,True,0],r)
        await pg.screenshot(path=O+f'melden-{k}-wartet.png'); await pg.fill('#rqText','Probe'); ok('  Bild kommt nach',await bis(pg,"()=>__t.get('RM.imgs.length')===1&&!document.querySelector('.rqSlot.wart')")); await vor(pg,100); await pg.screenshot(path=O+f'melden-{k}.png'); ok('  Text bleibt',await pg.input_value('#rqText')=='Probe')
        r=await pg.evaluate("()=>{const c=__t.get('RM.imgs[0].src'),x=c.getContext('2d'),s=new Set();for(let i=0;i<400;i++){const d=x.getImageData((i*37)%c.width,(i*91)%c.height,1,1).data;s.add(d[0]>>4<<8|d[1]>>4<<4|d[2]>>4)}return [c.width,c.height,s.size]}"); ok('  Bild hat Inhalt',r[2]>8,r)
        await pg.evaluate("()=>{document.querySelectorAll('#rqSlots [data-slot]')[1].click()}"); await pg.click('[data-ma=follow]'); await vor(pg,200); await pg.evaluate("()=>{__t.run('openGallery()')}"); await vor(pg,300); await pg.evaluate("()=>{__t.run('rqStart()')}"); r=await pg.evaluate("()=>[!document.getElementById('reqSheet').hidden,__t.get('RM.imgs.length')]"); ok('  Folgeansicht sofort zurück',r==[True,1],r); await bis(pg,"()=>__t.get('RM.imgs.length')===2"); ok('  zwei Bilder',await pg.evaluate("()=>[__t.get('RM.ci'),__t.get('RM.imgs[1].view')].join()")=='1,Galerie: Tag für Tag',await pg.evaluate("()=>__t.get('RM.imgs[1].view')"))
        await pg.click('#rqCancel'); await pg.evaluate("()=>{__t.run('rqStart()');__t.run('rqClose()')}"); await vor(pg,1500); await pg.wait_for_timeout(1500); ok('  Schließen während des Festhaltens',await pg.evaluate("()=>document.getElementById('reqSheet').hidden&&__t.get('RM.imgs.length')===0"))
        await pg.evaluate("()=>{__t.run('rqStart()')}"); await pg.fill('#rqText','Schnell gesendet'); await pg.click('#rqSend'); await bis(pg,"()=>document.getElementById('reqSheet').hidden",400); r=await pg.evaluate("()=>new Promise(ok=>{const q=indexedDB.open('ak-fotos');q.onsuccess=()=>{const g=q.result.transaction('misc').objectStore('misc').getAllKeys();g.onsuccess=()=>{const k=g.result.filter(x=>String(x).startsWith('rq-'));const h=q.result.transaction('misc').objectStore('misc').getAll();h.onsuccess=()=>{const m=h.result.map(v=>v&&(v.v||v.val||v)).find(v=>v&&v.meta);ok([k.length,m?m.meta.bilder.length:-1])}}}})"); ok('  Senden wartet auf das Bild',r[0]==1 and r[1]in(1,-1),r); ok('  keine Skriptfehler',not pg.er,pg.er); await c.close()
    # --- Lage der Knöpfe
    async def lage(k,m,vp):
        c,pg=await geraet(b,None,'t1','XV',D(2026,12,24,18,0),k=k,m=m,vp=vp); await pg.evaluate(SEED,{'a':23,'b':23}); await pg.evaluate("()=>{DeviceOrientationEvent.requestPermission=async()=>'granted'}"); n=f'{k}-{m}-{vp[0]}'; o={}
        async def z(id): await vor(pg,300); await pg.screenshot(path=O+f'aufn-{n}-{id}.png'); r=await pg.evaluate(RECHT); (o.update({id:r}) if r else None)
        await pg.evaluate("()=>{__t.run(\"startShots(24,['vorne','hinten'])\")}"); await bis(pg,"()=>document.getElementById('cam').videoWidth>0&&__t.get('mode')==='photo'"); await z('tag'); await pg.evaluate("()=>{__t.run(\"zielZeig('gegen')\")}"); await z('dreh'); await pg.evaluate("()=>{__t.run(\"zielZeig('ok')\")}"); await z('ok'); await pg.click('#shutBtn'); await z('pruef')
        await pg.evaluate("()=>{__t.run(\"endShots();gal.y=2026;startRund()\")}"); await bis(pg,"()=>document.getElementById('capUI').style.display==='flex'&&__t.get('mode')==='photo'"); await z('rund'); await pg.evaluate("()=>{__t.run(\"rk.auto=true;rk.go=true;for(let i=0;i<17;i++)rk.fr[i]=1;rk.n=17;rk.cur=17;rkText()\")}"); await z('rundlauf')
        for a in ('foto','gif'): await pg.evaluate("a=>{__t.run(`capClose();hausCap({n:'Hintertür mit Treppe',k:'${a}'})`)}",a); await bis(pg,"()=>document.getElementById('capUI').style.display==='flex'&&__t.get('mode')==='photo'"); await z(a)
        ok('Aufnahme '+n,not o and not pg.er,(o,pg.er)); await c.close()
    F=[('std','dunkel'),('bp','dunkel')] if '--kurz' in sys.argv else [(k,m) for k in 'std,bp,nero,paris,polka,noir,maccaroni,badezimmer'.split(',') for m in ('hell','dunkel')]
    for k,m in F:
        for vp in ((814,430),(430,873)): await lage(k,m,vp)
    for k in ('std','bp'):
        for vp in ((667,375),(734,343),(375,647),(320,568),(1180,820),(820,1180)): await lage(k,'dunkel',vp)
    await b.close(); print('FEHLER:',bad or 'keine')
try: asyncio.run(main())
finally: srv.terminate()
