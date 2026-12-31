"""Browser-Test der Galerie ab 3.19 (Playwright, Chrome). Aufruf: python3 tools/test/galerie.py
Prueft an einer Kopie der App: Uebersicht, Rundherum (simulierte Drehung und von Hand), Im Haus (Foto, GIF, Umbenennen, Loeschen), Story,
Jahreswechsel (Dezember 2026, Januar, November und Dezember 2027), Foto-Ablage mit nachgebildeter GitHub-Schnittstelle und drei Geraeten,
Sicherung und Import, alle Themes und Formate. Bilder liegen im Temp-Ordner "ak-test-bilder". Hilfsmittel kommen aus pruefen.py.
Nicht pruefbar: echte Kamera, echter Lagesensor, Safari, Teilen, zwei echte Geraete."""
import os, base64, json
_p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'pruefen.py'); _s=open(_p,encoding='utf-8').read(); exec(_s[:_s.index('async def main():')].replace('__file__','_p').replace("'ak-test')","'ak-test-galerie')"))
DEV=lambda i,n,lead='t1':f"localStorage.setItem('ak-dev',JSON.stringify({{id:'{i}',name:'{n}',named:1}}));localStorage.setItem('ak-lead','{lead}');"
E="i=>document.getElementById(i)"
SEED="""async o=>{const m=async(h,t)=>{const c=document.createElement('canvas');c.width=c.height=300;const x=c.getContext('2d');x.fillStyle=`hsl(${h},60%,50%)`;x.fillRect(0,0,300,300);x.fillStyle='#fff';x.font='80px sans-serif';x.fillText(t,60,180);return await new Promise(r=>c.toBlob(r,'image/jpeg'))};
 window.__d=[]; for(let d=o.a;d<=o.b;d++) for(const k of ['vorne','hinten']) __d.push([d,k,0,await m(d*15+(o.y||0),k[0]+d)]); if(o.rund) for(let i=1;i<=o.rund;i++) __d.push([24,'rund',i,await m(i*10,'r'+i)]);
 await __t.run(`(async()=>{const y=${o.y||0}||seasonY();for(const [d,k,nr,b] of window.__d) await phPut({key:phKey(d,k,nr),day:d,kind:k,nr,ts:Date.now()-1e7+d*10000+nr,by:myDev().id,blob:b},y);await notePhotos(await phAll(y),y);})()`)}"""
class Hub: # nachgebildete GitHub-Schnittstelle (Contents API)
    def __init__(s): s.f={}; s.n=0; s.log=[]
    async def h(s,r):
        q=r.request; H={'access-control-allow-origin':'*','access-control-allow-headers':'*','access-control-allow-methods':'*'}; u=q.url.split('?')[0]
        if q.method=='OPTIONS': return await r.fulfill(status=204,headers=H)
        if '/contents/' not in u: return await r.fulfill(status=200,headers=H,body='{}')
        k=u.split('/repos/')[1]; k=k.replace('/contents/','|')
        if q.method=='GET':
            if k not in s.f: return await r.fulfill(status=404,headers=H,body='{}')
            sha,b=s.f[k]
            if 'raw' in q.headers.get('accept',''): return await r.fulfill(status=200,headers=H,body=b)
            return await r.fulfill(status=200,headers=H,body=json.dumps({'sha':sha,'content':base64.b64encode(b).decode()}))
        d=json.loads(q.post_data or '{}'); s.log.append(q.method+' '+k)
        if k in s.f and d.get('sha')!=s.f[k][0]: return await r.fulfill(status=409,headers=H,body='{}')
        if q.method=='DELETE': s.f.pop(k,None); return await r.fulfill(status=200,headers=H,body='{}')
        s.n+=1; s.f[k]=(f's{s.n}',base64.b64decode(d['content'])); return await r.fulfill(status=200,headers=H,body=json.dumps({'content':{'sha':f's{s.n}'}}))
async def geraet(b,hub,i,n,wann,lead='t1',**kw):
    global NOW; NOW=wann; c,pg=await seite(b,extra=DEV(i,n,lead)+("localStorage.setItem('ak-gh-token','github_pat_"+'x'*30+"');localStorage.setItem('ak-fs-init','1');" if hub else ''),**kw)
    if hub: await c.route('**/api.github.com/**',hub.h); await pg.evaluate("()=>__t.run('syncSettings()')"); await ruhe(pg)
    return c,pg
async def ruhe(pg): # Abgleich zu Ende laufen lassen
    for _ in range(3):
        await vor(pg,3500)
        for _ in range(200):
            if not await pg.evaluate("()=>__t.get('FS.busy||SS.busy')"): break
            await pg.wait_for_timeout(50); await pg.clock.run_for(50)
dreh="""a=>{const e=new Event('deviceorientation');Object.assign(e,{alpha:((a%360)+360)%360,beta:80,gamma:3});dispatchEvent(e)}"""
async def bis(pg,js,n=200):
    for _ in range(n):
        if await pg.evaluate(js): return True
        await pg.wait_for_timeout(40); await pg.clock.run_for(40)
    return False
sicht=lambda i:f"()=>{{const e=document.getElementById('{i}');return !!e&&e.offsetParent!==null||getComputedStyle(e).display!=='none'&&e.getBoundingClientRect().width>0}}"
D=datetime.datetime
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-fake-device-for-media-stream','--use-fake-ui-for-media-stream'])
    # --- Aufnahmen auf einem Gerät
    c,pg=await geraet(b,None,'t1','XV',D(2026,12,31,10,0)); await c.grant_permissions(['camera']); await pg.evaluate(SEED,{'a':1,'b':24})
    await pg.evaluate("()=>{DeviceOrientationEvent.requestPermission=async()=>'granted'}"); await pg.click('#progBtn'); await vor(pg,500); ok('Übersicht 2026',await txt(pg,'ghTitle')=='Galerie 2026' and not await pg.is_visible('#ghYears')); ok('48 Fotos','48 Fotos' in await txt(pg,'ghDays')); ok('Rundherum fehlt','Noch aufnehmen' in await txt(pg,'ghRund'))
    ok('Tag 24 geschafft ohne Rundherum',await pg.evaluate("()=>__t.run('plComplete(24)')"))
    await pg.click('#ghRund'); await vor(pg,300); await pg.click('#grGo'); ok('Kamera offen',await bis(pg,"()=>document.getElementById('cam').videoWidth>0&&__t.get('mode')==='photo'")); await vor(pg,300); ok('Ring sichtbar',await pg.evaluate("()=>document.getElementById('capRing').getBoundingClientRect().width>200")); await pg.screenshot(path=O+'rund-start.png')
    await pg.evaluate(dreh,40); await pg.click('#capShut'); await bis(pg,"()=>__t.get('rk.n')===1&&!__t.get('rk.busy')")
    for a in range(43,400,3): # gegen den Uhrzeigersinn, 3-Grad-Schritte, etwa 15 Grad je Sekunde
        await pg.evaluate(dreh,a); await bis(pg,"()=>!__t.get('rk.busy')"); await pg.clock.run_for(200)
        if a==199: await pg.screenshot(path=O+'rund-lauf.png'); z=await pg.evaluate("()=>__t.get('rk.n')"); ok('Ring läuft mit',12<=z<=18,z)
        if await pg.evaluate("()=>!!__t.get('rk.saving')"): break
    if not await pg.evaluate("()=>!!__t.get('rk.saving')"):
        for a in range(400,760,2):
            await pg.evaluate(dreh,a); await bis(pg,"()=>!__t.get('rk.busy')"); await pg.clock.run_for(150)
            if await pg.evaluate("()=>!!__t.get('rk.saving')"): break
    ok('Rundherum gespeichert',await bis(pg,"()=>document.getElementById('grund').style.display==='flex'&&!document.getElementById('grBox').hidden&&__t.get('GR.c.length')===36")); ok('Kamera zu',await pg.evaluate("()=>document.getElementById('capUI').style.display==='none'&&__t.get('mode')==='idle'"))
    r=await pg.evaluate("async()=>{const a=(await __t.run('phAll()')).filter(r=>r.kind==='rund');const bm=await createImageBitmap(a[0].blob);return [a.length,a[0].key,bm.width,bm.height]}"); ok('36 Bilder 1080',r==[36,'tag-24-rund-01',1080,1080],r)
    await vor(pg,4500); i0=await pg.evaluate("()=>__t.get('GR.i')"); bx=await pg.locator('#grCv').bounding_box(); await pg.mouse.move(bx['x']+300,bx['y']+100); await pg.mouse.down(); await pg.mouse.move(bx['x']+100,bx['y']+100,steps=5); await pg.mouse.up(); i1=await pg.evaluate("()=>__t.get('GR.i')"); ok('Ziehen dreht',15<abs(i1-i0)<21,(i0,i1))
    await pg.click('#grGif'); ok('Rundherum-GIF',await bis(pg,"()=>document.getElementById('grGif').textContent==='Jetzt teilen'"),await pg.evaluate("()=>__t.get('GR.gif&&GR.gif.size')"))
    await pg.click('#grNeu'); await vor(pg,200); await pg.click('#askYes'); await bis(pg,"()=>__t.get('mode')==='photo'"); await vor(pg,300); await pg.click('#capShut'); await vor(pg,200) # kein Sensor gemeldet
    ok('ohne Drehsensor von Hand','von Hand' in await txt(pg,'capHint') and not await pg.is_visible('#capL'))
    for k in range(7): await pg.click('#capShut'); await bis(pg,f"()=>__t.get('rk.n')==={k+1}&&!__t.get('rk.busy')"); await vor(pg,350)
    await pg.screenshot(path=O+'rund-hand.png'); await pg.click('#capX'); await vor(pg,200); await pg.click('#askYes'); await vor(pg,600); ok('Abbrechen lässt die alte',len(await pg.evaluate("async()=>(await __t.run('phAll()')).filter(r=>r.kind==='rund').map(r=>r.key)"))==36)
    await pg.click('#grNeu'); await vor(pg,200); await pg.click('#askYes'); await bis(pg,"()=>__t.get('mode')==='photo'"); await vor(pg,300); await pg.click('#capL'); await vor(pg,200)
    for k in range(7): await pg.click('#capShut'); await bis(pg,f"()=>__t.get('rk.n')==={k+1}&&!__t.get('rk.busy')"); await vor(pg,350)
    await pg.click('#capDone'); await bis(pg,"()=>document.getElementById('grund').style.display==='flex'&&__t.get('GR.c.length')===7"); r=await pg.evaluate("async()=>[(await __t.run('phAll()')).filter(r=>r.kind==='rund').length,(await __t.run('altAll()')).filter(r=>r.kind==='rund').length]"); ok('von Hand: 7 neu, 36 Vorversion',r==[7,36],r)
    # --- Im Haus
    await pg.click('#grBack'); await vor(pg,300); await pg.click('#ghHaus'); await vor(pg,300); ok('nur Plus',await pg.evaluate("()=>document.getElementById('haGrid').children.length")==1)
    await pg.click('#haPlus'); await vor(pg,300); await pg.click('#haddFree'); await bis(pg,"()=>__t.get('mode')==='photo'"); await vor(pg,300); await pg.screenshot(path=O+'haus-kamera.png'); await pg.click('#capShut'); ok('Benennen',await bis(pg,"()=>document.getElementById('hedit').style.display==='flex'")); await pg.fill('#heName','Hintertür'); await pg.screenshot(path=O+'haus-name.png'); await pg.click('#heSave'); await bis(pg,"()=>document.getElementById('ghaus').style.display==='flex'")
    r=await pg.evaluate("()=>[...document.getElementById('haGrid').children].map(e=>e.textContent)"); ok('Plus wandert',r==['Hintertür','Neue Aufnahme'],r)
    await pg.click('#haPlus'); await vor(pg,300); await pg.click('#haddF .gxChips button:nth-child(1)'); await bis(pg,"()=>__t.get('mode')==='photo'"); await vor(pg,300); ok('Vorschlag → Bewegung',await txt(pg,'capTitle')=='Seilrutsche' and await pg.get_attribute('#capModes [data-m=gif]','aria-pressed')=='true')
    await pg.click('#capShut')
    for _ in range(26): await pg.wait_for_timeout(30); await pg.clock.run_for(100)
    await pg.screenshot(path=O+'haus-film.png'); await pg.click('#capShut'); await bis(pg,"()=>document.getElementById('hedit').style.display==='flex'"); await vor(pg,300); n=await pg.evaluate("()=>__t.get('HK.S[0].J.length')"); ok('Einzelbilder',20<=n<=45,n)
    bx=await pg.locator('#heStrip').bounding_box(); await pg.mouse.move(bx['x']+bx['width']-4,bx['y']+20); await pg.mouse.down(); await pg.mouse.move(bx['x']+bx['width']*.6,bx['y']+20,steps=4); await pg.mouse.up(); await pg.check('#hePing'); await vor(pg,300); r=await pg.evaluate("()=>[__t.get('HK.S[0].a'),__t.get('HK.S[0].e'),document.getElementById('heDur').textContent]"); ok('Ausschnitt',r[0]==0 and abs(r[1]-n*.6)<3,r); await pg.screenshot(path=O+'haus-gif.png')
    await pg.click('#heSave'); ok('GIF gespeichert',await bis(pg,"()=>document.getElementById('ghaus').style.display==='flex'",600)); r=await pg.evaluate("async()=>{const h=(await __t.run('hausList(2026)'))[1];const u=new Uint8Array(await h.blob.arrayBuffer());return [h.n,h.k,String.fromCharCode(...u.slice(0,6)),h.blob.size]}"); ok('GIF-Datei',r[:3]==['Seilrutsche','gif','GIF89a'],r)
    await pg.click('#haPlus'); await vor(pg,300); r=await pg.evaluate("()=>document.querySelector('#haddF .gxChips').textContent"); ok('Vorschlag verbraucht','Seilrutsche' not in r); await pg.click('#haddNo')
    await pg.click('#haGrid button:nth-child(1)'); await vor(pg,300); await pg.click('#hvRen'); await bis(pg,"()=>document.getElementById('hedit').style.display==='flex'"); await pg.fill('#heName','Garten'); await pg.click('#heSave'); await bis(pg,"()=>document.getElementById('ghaus').style.display==='flex'"); ok('Umbenannt',await pg.evaluate("()=>document.getElementById('haGrid').children[0].textContent")=='Garten')
    await pg.click('#haGrid button:nth-child(1)'); await vor(pg,300); await pg.click('#hvDel'); await vor(pg,200); await pg.click('#askYes'); await bis(pg,"()=>document.getElementById('hview').style.display==='none'"); await vor(pg,300); ok('Gelöscht',await pg.evaluate("()=>document.getElementById('haGrid').children.length")==2)
    # --- Story
    await pg.click('#haBack'); await vor(pg,300); await pg.click('#ghStory'); await vor(pg,500); T=await pg.evaluate("()=>document.querySelector('#stTx b').textContent"); await vor(pg,4400); ok('Story läuft',[T,await pg.evaluate("()=>document.querySelector('#stTx b').textContent")]==['Tag 1','Tag 2'])
    await pg.mouse.click(300,400); await vor(pg,100); await pg.mouse.click(300,400); await vor(pg,100); await pg.mouse.click(40,400); await vor(pg,100); ok('Tippen vor und zurück',await pg.evaluate("()=>document.querySelector('#stTx b').textContent")=='Tag 3')
    await pg.mouse.move(300,400); await pg.mouse.down(); await vor(pg,9000); ok('Halten pausiert',await pg.evaluate("()=>document.querySelector('#stTx b').textContent")=='Tag 3'); await pg.mouse.up(); await pg.keyboard.press('Escape'); await pg.wait_for_timeout(500); ok('Story zu',await pg.evaluate("()=>document.getElementById('story').style.display")=='none'); ok('keine Skriptfehler A',not pg.er,pg.er); await c.close()
    # --- Jahreswechsel auf demselben Gerät (gleiche Datenbanken im selben Kontext)
    c,pg=await geraet(b,None,'t1','XV',D(2026,12,31,10,0)); await pg.evaluate(SEED,{'a':1,'b':24,'rund':12}); await pg.evaluate("()=>{localStorage.setItem('ak-prepared',JSON.stringify([5,6,7,24]));localStorage.setItem('ak-late','{\"16\":{\"due\":\"2026-12-17\",\"prev\":null}}');localStorage.setItem('ak-opened','2026-12-24|24')}")
    alt=await pg.evaluate("()=>localStorage.getItem('ak-plist')")
    for wann,soll in ((D(2027,1,1,0,30),2026),(D(2027,1,2,12,0),2026),(D(2027,10,31,12,0),2026),(D(2027,11,1,12,0),2027),(D(2027,12,1,9,0),2027)):
        q=await c.new_page(); q.er=[]; q.on('pageerror',lambda e:q.er.append(str(e))); await q.clock.install(time=wann); await q.goto(f'http://localhost:{PORT}/_t.html'); await q.wait_for_timeout(900); r=await q.evaluate("async()=>[__t.run('seasonY()'),(await __t.run('phAll()')).length,__t.run('preparedDays()').length,__t.run('dueDays()'),__t.run('photoTarget()')]")
        ok(f'Saison {wann:%d.%m.%Y}',r[0]==soll and r[1]==(60 if soll==2026 else 0) and r[2]==(4 if soll==2026 else 0) and not q.er,(r,q.er))
        await q.click('#progBtn'); await vor(q,500); t=await txt(q,'ghTitle'); y=await q.evaluate("()=>[...document.getElementById('ghYears').children].map(e=>e.textContent+(e.getAttribute('aria-pressed')==='true'?'*':''))"); ok('  Galerie',(t=='Galerie 2026') if wann<D(2027,12,1) else (t=='Galerie' and y==['2026','2027*']),(t,y)); await q.screenshot(path=O+f'jahr-{wann:%Y%m%d}.png')
        if wann<D(2027,12,1): ok('  Rundherum nachholbar/da','Finger' in await txt(q,'ghRund'))
        else:
            ok('  2027 leer','Noch keine Fotos' in await txt(q,'ghDays') and 'Ab Tag 24' in await txt(q,'ghRund') and await q.is_disabled('#ghRund')); await q.evaluate(SEED,{'a':1,'b':1}); await q.click('#ghYears button:nth-child(1)'); await vor(q,400); ok('  2026 umschaltbar','48 Fotos' in await txt(q,'ghDays')); await q.screenshot(path=O+'jahr-2026-in-2027.png'); await q.click('#ghYears button:nth-child(2)'); await vor(q,400); ok('  2027: 2 Fotos','2 Fotos' in await txt(q,'ghDays'))
            r=await q.evaluate("async()=>[(await __t.run('phAll(2026)')).length,(await __t.run('phAll(2027)')).length,localStorage.getItem('ak-plist-2027')!=null]"); ok('  getrennt gespeichert',r==[60,2,True],r); ok('  Liste 2026 unverändert',await q.evaluate("()=>localStorage.getItem('ak-plist')")==alt); zip1=await q.evaluate("""async()=>{await __t.run("bkRun($('bkLb'),$('phStatus'),'x')");const f=__t.get('bkFile');const u=new Uint8Array(await f.arrayBuffer());let s='';for(let i=0;i<u.length;i+=8192)s+=String.fromCharCode(...u.subarray(i,i+8192));return btoa(s)}""")
        ok('  keine Skriptfehler',not q.er,q.er); await q.close()
    await c.close()
    # Import auf einem leeren Gerät im Dezember 2027
    c,pg=await geraet(b,None,'t9','Leer',D(2027,12,2,9,0),lead='t9'); await pg.evaluate("""async z=>{const s=atob(z),u=new Uint8Array(s.length);for(let i=0;i<s.length;i++)u[i]=s.charCodeAt(i);window.__f=[new File([u],'x.zip')];const p=__t.run("importFiles(window.__f,$('phStatus'))");await new Promise(r=>setTimeout(r,0));window.__p=p}""",zip1); await vor(pg,500); await pg.click('#askYes'); await pg.evaluate("()=>window.__p"); r=await pg.evaluate("async()=>[(await __t.run('phAll(2026)')).length,(await __t.run('phAll(2027)')).length]"); ok('Sicherung mit zwei Jahrgängen',r==[60,2],r); ok('keine Skriptfehler B',not pg.er,pg.er); await c.close()
    # --- Abgleich: führendes Gerät, iPad, später 2027
    hub=Hub(); w=D(2026,12,31,12,0); c1,a=await geraet(b,hub,'t1','XV',w); await a.evaluate(SEED,{'a':23,'b':24,'rund':9}); await a.evaluate("()=>{window.__b=new Blob([new Uint8Array([71,73,70,56,57,97,1,0,1,0])],{type:'image/gif'});return __t.run(\"hausPut({id:'x1',y:2026,n:'Rutsche',k:'gif',c:1,u:Date.now(),f:5,by:'t1',blob:window.__b})\")}"); await a.evaluate("()=>__t.run('fsSync()')"); await ruhe(a)
    ks=sorted(k.split('|')[1] for k in hub.f if 'fotos' in k); ok('Ablage 2026 wie bisher',{'index.json','tag-24/vorne.jpg','tag-24/rund-09.jpg','haus/index.json','haus/x1-5.gif'}<=set(ks) and not any(k.startswith('2027') for k in ks),ks)
    c2,i=await geraet(b,hub,'t2','iPad',w); await i.evaluate("()=>__t.run('fsSync()')"); await ruhe(i); r=await i.evaluate("async()=>[(await __t.run('phAll()')).length,(await __t.run('hausList(2026)')).map(h=>h.n+h.blob.type)]"); ok('iPad holt alles',r==[13,['Rutscheimage/gif']],r)
    await i.evaluate("()=>{window.__b=new Blob([new Uint8Array(50)],{type:'image/jpeg'});return __t.run(\"(async()=>{const h=(await hausAll())[0];await hausPut({...h,n:'Seilrutsche',u:Date.now()+5});await hausPut({id:'x2',y:2026,n:'Keller',k:'foto',c:2,u:Date.now(),f:7,by:'t2',blob:window.__b});await fsSync()})()\")}"); await ruhe(i)
    await a.evaluate("()=>__t.run('fsSync()')"); await ruhe(a); r=await a.evaluate("async()=>(await __t.run('hausList(2026)')).map(h=>h.n)"); ok('vom iPad zum XV',r==['Seilrutsche','Keller'],r)
    await a.evaluate("()=>__t.run(\"(async()=>{const h=(await hausAll()).find(x=>x.id==='x2');const {blob,...x}=h;await hausPut({...x,d:1,u:Date.now()+9});const r=(await phAll()).filter(x=>x.kind==='rund'&&x.nr>6).map(x=>x.key);await phDel(r);await fsSync()})()\")"); await ruhe(a); await i.evaluate("()=>__t.run('fsSync()')"); await ruhe(i)
    r=await i.evaluate("async()=>[(await __t.run('hausList(2026)')).map(h=>h.n),(await __t.run('phAll()')).filter(x=>x.kind==='rund').length]"); ok('Löschen und kürzeres Rundherum kommen an',r==[['Seilrutsche'],6],r); ok('Datei gelöscht',not any('x2' in k for k in hub.f)); ok('keine Skriptfehler C',not a.er and not i.er,(a.er,i.er)); vorher={k:v for k,v in hub.f.items() if 'fotos|tag' in k or k.endswith('fotos|index.json')}
    for z in (a,i): await z.close()
    q=await c1.new_page(); q.er=[]; q.on('pageerror',lambda e:q.er.append(str(e))); await q.clock.install(time=D(2027,12,1,18,0)); await q.goto(f'http://localhost:{PORT}/_t.html'); await q.wait_for_timeout(900); await q.evaluate(SEED,{'a':1,'b':1}); await q.evaluate("()=>{__t.run('setPrepared(2,true)');return __t.run('fsSync()')}"); await ruhe(q); await q.evaluate("()=>__t.run('syncSettings()')"); await ruhe(q)
    ok('2027 im eigenen Ordner',{'2027/index.json','2027/tag-01/vorne.jpg'}<=set(k.split('|')[1] for k in hub.f)); ok('2026 in der Ablage unberührt',all(hub.f.get(k)==v for k,v in vorher.items())); s=json.loads([v[1] for k,v in hub.f.items() if k.endswith('settings.json')][0])['s']; ok('Einstellungen getrennt',s['prepared2027']['v']=='[2]' and '"24"' in s['plist']['v'] and '"1"' in s['plist2027']['v'] and '"1"' not in s['plist']['v'],{k:s[k]['v'][:60] for k in s if 'p' in k})
    j=await c2.new_page(); await j.clock.install(time=D(2027,12,1,18,5)); await j.goto(f'http://localhost:{PORT}/_t.html'); await j.wait_for_timeout(900); await j.evaluate("()=>__t.run('syncSettings()')"); await ruhe(j); await j.evaluate("()=>__t.run('fsSync()')"); await ruhe(j); r=await j.evaluate("async()=>[(await __t.run('phAll(2026)')).length,(await __t.run('phAll(2027)')).length,__t.run('preparedDays()')]"); ok('iPad hat beide Jahrgänge',r==[10,2,[2]],r); ok('keine Skriptfehler D',not q.er,q.er); await c1.close(); await c2.close()
    # --- Themes und Formate
    async def rundgang(k,m,vp,nm):
        c,pg=await geraet(b,None,'t1','XV',D(2026,12,31,10,0),k=k,m=m,vp=vp,motion='reduce'); await pg.evaluate(SEED,{'a':20,'b':24}); await pg.evaluate("()=>{arS=1;__t.run('arSupported=()=>true');localStorage.setItem('ak-ar','1');window.__b=__d[0][3];return __t.run(\"(async()=>{for(let i=1;i<8;i++)await hausPut({id:'a'+i,y:2026,n:VR[i],k:'foto',c:i,u:i,f:i,by:'t1',blob:window.__b})})()\")}")
        await pg.evaluate("()=>{__t.run('openHome()')}"); schlecht=[]
        async def pr(id,js=None):
            if js: await pg.evaluate(js)
            await vor(pg,400); await pg.wait_for_timeout(200); await pg.screenshot(path=O+f'g-{nm}-{id}.png')
            r=await pg.evaluate("id=>{const e=document.getElementById(id),w=innerWidth;return [e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).overflowX!=='hidden',[...e.querySelectorAll('button,h2,.gxNote,input')].filter(x=>x.offsetParent&&!x.closest('.heStrip')&&!x.matches('.stNav')).filter(x=>{const q=x.getBoundingClientRect();return q.left<-1||q.right>w+1}).map(x=>x.id||x.textContent.slice(0,20)),[...e.querySelectorAll('button')].filter(x=>x.offsetParent&&x.scrollWidth>x.clientWidth+2&&document.documentElement.dataset.theme!=='battleplan').map(x=>x.id||x.textContent.slice(0,20))]}",id)
            if r[0] or r[1] or r[2]: schlecht.append((id,r))
        await pr('ghome'); await pr('gallery',"()=>{__t.run('openGallery()')}"); await pr('grund',"()=>{__t.run('openRund()')}"); await pr('ghaus',"()=>{__t.run('openHaus()')}"); await pr('haddDlg',"()=>{__t.run('hausAdd()')}"); await pg.click('#haddNo'); await pr('hview',"()=>{__t.run('openHv(HL[0])')}"); await pr('hedit',"()=>{document.getElementById('hvRen').click()}"); await pr('story',"()=>{__t.run('gal.y=2026;openHome().then(openStory)')}")
        ok('Galerie '+nm,not schlecht and not pg.er,(schlecht,pg.er)); await c.close()
    if '--kurz' not in sys.argv:
        for k in 'std,bp,nero,paris,polka,noir,maccaroni,badezimmer'.split(','):
            for m in ('hell','dunkel'): await rundgang(k,m,(430,873),f'{k}-{m}')
        for n,vp in dict(se=(320,568),mini=(375,647),quer=(932,430),querklein=(667,375),ipadq=(1180,820),ipadh=(820,1180)).items(): await rundgang('std','dunkel',vp,n)
    await b.close(); print('FEHLER:',bad or 'keine')
try: asyncio.run(main())
finally: srv.terminate()
