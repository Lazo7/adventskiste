"""Browser-Test der 3D-Ansicht ab 3.22 (Playwright, Chrome). Aufruf: python3 tools/test/drei_d.py [--kurz]
Prueft an einer Kopie der App: Kachel und Schloss vor und nach Tag 24 (auch Folgejahr, verschobener Tag, Schalter in der Werkstatt), Haus drehen, zoomen, Stockwerke,
Schneemann mit Aufbau, Ton aus/an, AR-Verweise (Apple nachgestellt, Android), Ladefehler, Wechsel und Schliessen (nichts laeuft weiter), Scannen danach, Melden, alle Themes und Formate.
Bilder liegen im Temp-Ordner „ak-test-bilder“. Nicht pruefbar: Apple AR Quick Look, Scene Viewer, Safari, Tempo auf echten Geraeten."""
import os,sys
_q=os.path.join(os.path.dirname(os.path.abspath(__file__)),'galerie.py'); _s0=open(_q,encoding='utf-8').read(); exec(_s0[:_s0.index('\nasync def main():')].replace('__file__','_q').replace('ak-test-galerie','ak-test-3d'))
KURZ='--kurz' in sys.argv; GLA=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--use-fake-device-for-media-stream','--use-fake-ui-for-media-stream']
APPLE="const _s=DOMTokenList.prototype.supports;DOMTokenList.prototype.supports=function(t){return t==='ar'?true:_s.call(this,t)};HTMLAnchorElement.prototype.click=function(){window.__ar={rel:this.rel,href:this.href,bild:!!this.querySelector('img')}};"
BER="()=>__t.get('D3.bereit')"; ST="()=>__t.get('D3.haus').stand()"
async def warte(pg,js,n=600):
    for _ in range(n):
        if await pg.evaluate(js): return True
        await pg.wait_for_timeout(60); await pg.clock.run_for(60)
    return False
async def auf(b,wann,apple=True,vp=(430,873),k='std',m='dunkel',lead='t1',ua=None,zeig=True,vorher=None,**kw):
    c,pg=await geraet(b,None,'t1','XV',wann,k=k,m=m,vp=vp,**({'user_agent':ua} if ua else {}),**kw)
    if apple: await pg.evaluate("()=>{"+APPLE+"}")
    if vorher: await pg.evaluate(vorher)
    await pg.click('#progBtn'); await vor(pg,700)
    if zeig: await pg.click('#ghD3'); await vor(pg,200)
    return c,pg
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=GLA); E31=D(2026,12,31,14,0)
    # --- Schloss
    for name,wann,vorher,frei in (('12.12.',D(2026,12,12,17,0),None,False),('24.12. vor dem Bauen',D(2026,12,24,9,0),None,False),('25.12.',D(2026,12,25,12,0),None,True),('März 2027',D(2027,3,3,12,0),None,True),('05.12.2027, Galerie 2027',D(2027,12,5,17,0),"()=>localStorage.setItem('ak-ar','1')",False),('12.12. mit Schalter',D(2026,12,12,17,0),"()=>{const c=document.getElementById('arChk');c.checked=true;c.onchange()}",True),('05.12.2027 mit Schalter',D(2027,12,5,17,0),"()=>{const c=document.getElementById('arChk');c.checked=true;c.onchange()}",True)):
        c,pg=await auf(b,wann,zeig=False,vorher=vorher); t=await txt(pg,'ghD3'); ok('Kachel '+name,('Haus und' in t)==frei,t); ok('Kachelbild da '+name,await pg.evaluate("()=>document.querySelector('#ghD3 img').decode().then(()=>true,()=>false)"))
        if name in('12.12.','05.12.2027, Galerie 2027'):
            await pg.click('#ghD3'); ok('öffnet mit Schneemann '+name,await warte(pg,BER) and await pg.evaluate("()=>__t.get('D3.w')")=='schnee'); await pg.click('#d3H'); await vor(pg,300); ok('Haus gesperrt '+name,await pg.is_visible('#d3Zu') and not await pg.is_visible('#d3Et') and not await pg.is_visible('#d3Ar') and not await pg.evaluate("()=>SM3D.laeuft")); await pg.screenshot(path=O+'3d-schloss.png')
        ok('keine Fehler '+name,not pg.er,pg.er); await c.close()
    c,pg=await geraet(b,None,'t1','XV',D(2026,12,24,20,0)); await pg.evaluate("()=>localStorage.setItem('ak-built',__t.run('dayKey()'))"); await pg.evaluate("()=>{const s=document.getElementById('sel')}"); ok('24.12. nach dem Bauen frei',await pg.evaluate("()=>__t.run('hausFrei()')")); await c.close()
    c,pg=await geraet(b,None,'t1','XV',D(2026,12,25,12,0)); await pg.evaluate("()=>localStorage.setItem('ak-late',JSON.stringify({24:{due:'2026-12-25'}}))"); ok('verschobener Tag 24 hält das Schloss',not await pg.evaluate("()=>__t.run('hausFrei()')")); await c.close()
    # --- Haus
    c,pg=await auf(b,E31); ok('Haus geladen',await warte(pg,BER)); await vor(pg,600); await pg.wait_for_timeout(900); s=await pg.evaluate(ST); ok('Haus gezeichnet',s['dreiecke']>300000,s); await pg.screenshot(path=O+'3d-haus.png')
    v=await pg.evaluate("()=>({...__t.get('D3.jetzt')})"); await pg.mouse.move(120,420); await pg.mouse.down(); await pg.mouse.move(260,440,steps=6); await pg.mouse.up(); await vor(pg,900); w=await pg.evaluate("()=>({...__t.get('D3.jetzt')})"); ok('Drehen',w['yaw']<v['yaw']-.3 and w['pitch']>v['pitch'],(v,w)); ok('Hinweis weg',await txt(pg,'d3Tip')=='')
    cdp=await c.new_cdp_session(pg); tp=lambda *q:[{'x':x,'y':y,'id':i} for i,(x,y) in enumerate(q)]
    await cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':tp((180,430),(240,430))}); await cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':tp((130,430),(290,430))}); await cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]}); await vor(pg,200); z=await pg.evaluate("()=>__t.get('D3.jetzt.zoom')"); ok('Zwei Finger zoomen',2.4<z<2.9,z); ok('Melden startet dabei nicht',await pg.evaluate("()=>document.getElementById('reqSheet').hidden"))
    for i in range(2): await pg.mouse.click(200,430)
    await vor(pg,700); z=await pg.evaluate("()=>__t.get('D3.jetzt.zoom')"); ok('Doppeltippen zurück',abs(z-1)<.02,z)
    r=await pg.evaluate("()=>{const r=document.getElementById('d3Et').getBoundingClientRect();return [r.left+24,r.top+22,r.height-44]}")
    await pg.mouse.move(r[0],r[1]); await pg.mouse.down(); await pg.mouse.move(r[0],r[1]+r[2]*.62,steps=5); await pg.mouse.up(); await warte(pg,"()=>{const s=__t.get('D3.haus').stand();return s.ist===2}"); s=await pg.evaluate(ST); ok('Regler rastet ein',s['soll']==2 and s['ist']==2 and await txt(pg,'d3Wo')=='Obergeschoss',(s,await txt(pg,'d3Wo')))
    await pg.focus('#d3Et'); await pg.keyboard.press('ArrowDown'); await pg.keyboard.press('ArrowDown'); await warte(pg,"()=>__t.get('D3.haus').stand().ist===4"); await vor(pg,400); await pg.wait_for_timeout(700); s2=await pg.evaluate(ST); ok('Keller',await txt(pg,'d3Wo')=='Keller' and s2['dreiecke']<s['dreiecke'] and await pg.get_attribute('#d3Et','aria-valuetext')=='Keller',s2); await pg.screenshot(path=O+'3d-keller.png')
    await pg.click('#d3Ar'); a=await pg.evaluate('()=>window.__ar'); ok('Apple AR Haus',a['rel']=='ar' and a['bild'] and a['href'].endswith('modelle/haus/haus.usdz?v=2.1'),a)
    # Wechsel, Aufbau
    await pg.click('#d3S'); ok('Schneemann bereit',await warte(pg,BER)); ok('Haus angehalten',await pg.evaluate("()=>__t.get('D3.haus').pause===true&&__t.get('D3.cv').style.display==='none'")); ok('ohne Aufbau, still',await pg.evaluate("()=>SM3D.aufbau===1&&SM3D.getStats().speechText===''")); await vor(pg,500); await pg.screenshot(path=O+'3d-schneemann.png')
    await pg.click('#d3Bau'); await vor(pg,900); await pg.wait_for_timeout(300); q=await pg.evaluate("()=>SM3D.aufbau"); ok('Aufbau läuft',q<.9 and 'überspringt' in await txt(pg,'d3Tip') and await pg.get_attribute('#d3Bau','aria-pressed')=='true',q); await pg.screenshot(path=O+'3d-aufbau.png')
    await pg.mouse.click(200,300); await vor(pg,300); ok('Antippen überspringt',await pg.evaluate("()=>SM3D.aufbau===1&&SM3D.getStats().speechText.length>5") and await txt(pg,'d3Tip')=='',await pg.evaluate("()=>SM3D.getStats().speechText")); await pg.screenshot(path=O+'3d-fertig.png')
    await pg.click('#d3Ar'); a=await pg.evaluate('()=>window.__ar'); ok('Apple AR Schneemann',a['href'].endswith('modelle/schneemann/schneemann.usdz?v=2.1'),a); ok('Stimme endet bei AR',await pg.evaluate("()=>SM3D.getStats().speechText===''"))
    await pg.click('#d3Bau'); await vor(pg,900); ok('Aufbau aus',await pg.evaluate("()=>SM3D.laeuft&&SM3D.aufbau===1") and await pg.get_attribute('#d3Bau','aria-pressed')=='false')
    await pg.click('#d3H'); ok('zurück zum Haus ohne Laden',await warte(pg,BER,5) and await pg.evaluate("()=>!__t.get('D3.haus').pause&&!SM3D.laeuft"))
    # Melden hält das Bild fest
    await pg.evaluate("()=>__t.run('rqCapture().then(c=>{window.__c=c;window.__ce=RM.capErr})')"); await warte(pg,"()=>window.__c!==undefined",200); f=await pg.evaluate("()=>{const c=window.__c;if(!c)return [0,window.__ce];const d=c.getContext('2d').getImageData(c.width*.3|0,c.height*.35|0,c.width*.3|0,c.height*.2|0).data,s=new Set();for(let i=0;i<d.length;i+=40)s.add((d[i]>>4)*256+(d[i+1]>>4)*16+(d[i+2]>>4));return [s.size]}"); ok('Melden zeigt das Haus',f[0]>40,f)
    # Schließen
    await pg.click('#d3Back'); await vor(pg,500); ok('Schließen räumt auf',await pg.evaluate("()=>!__t.get('D3.haus')&&!Haus3D.offen&&!SM3D.laeuft&&!document.querySelector('#d3Cv canvas')&&!document.getElementById('d3Cv').contains(document.getElementById('ar3d'))&&getComputedStyle(document.getElementById('ghome')).display==='flex'")); 
    await pg.click('#ghD3'); ok('nochmal öffnen',await warte(pg,BER)); await pg.click('#d3S'); await warte(pg,BER); await pg.click('#d3Back'); await vor(pg,300); await pg.click('#ghmBack'); await vor(pg,300)
    await pg.evaluate("()=>__t.run(\"mode='box'\")"); ok('Kein Fehler',not pg.er,pg.er); await c.close()
    # --- Scannen nach der 3D-Ansicht: Schneemann wieder auf dem Deckel
    c,pg=await auf(b,D(2026,12,12,17,0),zeig=False,vorher="()=>{const g=document.getElementById('ar3d');window.__p=g.parentNode;window.__z=getComputedStyle(g).zIndex}"); await pg.click('#ghD3'); await warte(pg,BER); await pg.click('#d3Back'); await vor(pg,300); await pg.click('#ghmBack'); await vor(pg,300); r=await pg.evaluate("async()=>{await SM3D.start('full',{day:12,reduce:true});const g=document.getElementById('ar3d');const s=getComputedStyle(g);return [g.parentNode===window.__p,g.nextElementSibling&&g.nextElementSibling.id,s.zIndex===window.__z,g.style.opacity,SM3D.laeuft]}"); ok('Scan-Ebene wie vorher',r==[True,'ar3dHud',True,'1',True],r); await pg.evaluate('()=>SM3D.stop()'); await c.close()
    # --- Ladefehler, Android, Rechner ohne AR, Bewegung reduzieren
    c,pg=await geraet(b,None,'t1','XV',E31); await c.route('**/haus3d.bin*',lambda r:r.abort()); await pg.click('#progBtn'); await vor(pg,700); await pg.click('#ghD3'); ok('Fehler sichtbar',await warte(pg,"()=>!document.getElementById('d3Neu').hidden") and 'Internet' in await txt(pg,'d3MsgT')); ok('ohne AR kein Knopf',not await pg.is_visible('#d3Ar')); await pg.screenshot(path=O+'3d-fehler.png'); await c.unroute('**/haus3d.bin*'); await pg.click('#d3Neu'); ok('Nochmal klappt',await warte(pg,BER)); await c.close()
    c,pg=await auf(b,E31,apple=False,ua='Mozilla/5.0 (Linux; Android 15; Pixel 9) AppleWebKit/537.36 Chrome/143.0 Mobile Safari/537.36'); await warte(pg,BER); z=[]; pg.on('request',lambda r:z.append(r.url)); ok('Android: AR-Knopf',await pg.is_visible('#d3Ar')); q=await pg.evaluate("()=>document.getElementById('d3Ar').onclick.toString().includes('scene-viewer')"); ok('Android: Scene Viewer',q); await c.close()
    c,pg=await auf(b,E31,motion='reduce'); await warte(pg,BER); await pg.focus('#d3Et'); await pg.keyboard.press('ArrowDown'); await vor(pg,150); await pg.wait_for_timeout(700); await vor(pg,100); s=await pg.evaluate(ST); ok('Bewegung reduzieren: springt',s['ist']==1,s); await c.close()
    # --- Themes und Formate
    TH=[t['key'] for t in json.load(open(os.path.join(W,'themes/themes.json'),encoding='utf-8'))['themes']]
    FO=[('std','dunkel',vp) for vp in ((375,667),(320,568),(844,390),(667,375),(820,1180),(1180,820),(1366,1024),(1133,744),(1440,900))]+[(t,m,(430,873)) for t in TH for m in ('dunkel','hell')]
    if KURZ: FO=FO[:6:2]
    LAGE="""()=>{const v=[...document.querySelectorAll('#d3 button,#d3Et,.d3Wort b,.d3Wort span,.d3Name')].filter(e=>e.offsetParent!==null&&e.getBoundingClientRect().width&&!e.closest('#d3Et')||e.id==='d3Et'&&!e.hidden).filter(e=>(e.textContent.trim()||e.id==='d3Et')&&getComputedStyle(e).visibility!=='hidden').map(e=>[e.id||e.className||e.textContent,e.getBoundingClientRect(),e]);const f=[];
      for(const [n,r,e] of v){ if(r.left<0||r.top<0||r.right>innerWidth+.5||r.bottom>innerHeight+.5) f.push('Rand '+n); if(e.scrollWidth>e.clientWidth+1&&e.clientWidth&&document.documentElement.dataset.theme!=='battleplan') f.push('Text '+n); for(const [m,q,g] of v) if(n<m&&!e.contains(g)&&!g.contains(e)&&r.left<q.right-1&&q.left<r.right-1&&r.top<q.bottom-1&&q.top<r.bottom-1) f.push(n+' × '+m); } return f}"""
    for k,m,vp in FO:
        c,pg=await auf(b,E31,k=k,m=m,vp=vp); await warte(pg,BER); n=f'{k}-{m}-{vp[0]}x{vp[1]}'; await pg.evaluate("()=>{__t.run('D3.zeigWo=true;D3.tip=false;d3Stufe(3,true)')}"); await vor(pg,400); await pg.wait_for_timeout(900); f=await pg.evaluate(LAGE); ok('Haus passt '+n,not f,f); await pg.screenshot(path=O+f'3d-{n}-h.png')
        await pg.click('#d3S'); await warte(pg,BER); await pg.click('#d3Bau'); await vor(pg,1500); await pg.wait_for_timeout(500); f=await pg.evaluate(LAGE); ok('Schneemann passt '+n,not f,f); await pg.screenshot(path=O+f'3d-{n}-s.png'); ok('keine Fehler '+n,not pg.er,pg.er); await c.close()
    await b.close()
  print('FEHLER:',bad or 'keine')
try: asyncio.run(main())
finally: srv.terminate()
