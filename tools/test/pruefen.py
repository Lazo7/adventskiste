"""Browser-Test der Adventskiste (Playwright, Chrome). Aufruf: python3 tools/test/pruefen.py
Prueft an einer Kopie der App: PIN-Karte, Vorbereiten, Verschieben, Zuruecknehmen, Ablauf der Werkstatt, Einfuehrung,
alle Themes hell und dunkel, sechs Formate, Skriptfehler. Bilder liegen danach im Temp-Ordner "ak-test-bilder".
Das Hauptskript ist gekapselt: Die Kopie bekommt window.__t mit get(Ausdruck) und run(Code). GitHub und Schriften sind gesperrt,
die Uhr steht auf dem 16.12.2026. Nicht pruefbar: echte Kamera, Safari, AR, zwei echte Geraete.
Neue Funktion: hier einen Abschnitt mit ok('Name', Bedingung) ergaenzen. Voraussetzung: pip install playwright, playwright install chromium"""
import asyncio, subprocess, time, shutil, os, datetime, sys, tempfile
from playwright.async_api import async_playwright
R=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..')); W=os.path.join(tempfile.gettempdir(),'ak-test'); O=os.path.join(tempfile.gettempdir(),'ak-test-bilder')+'/'; os.makedirs(O,exist_ok=True)
shutil.rmtree(W,ignore_errors=True); shutil.copytree(R,W,ignore=shutil.ignore_patterns('.git','*.pdf','*.usdz'))
s=open(W+'/index.html',encoding='utf-8').read().replace("if(location.hash==='#adventskiste')","window.__t={get:k=>eval(k),run:c=>eval(c)};\nif(location.hash==='#adventskiste')",1); open(W+'/_t.html','w',encoding='utf-8').write(s)
PORT=8960+os.getpid()%30; srv=subprocess.Popen(['python3','-m','http.server',str(PORT),'-d',W],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
import hashlib; H=lambda v:hashlib.sha256(('adventskiste:'+v).encode()).hexdigest()
NOW=datetime.datetime(2026,12,16,20,10); bad=[]
def ok(n,c,x=''): print('OK  ' if c else 'FEHL',n,x); (None if c else bad.append(n))
async def seite(b,k='std',m='dunkel',vp=(430,873),pin='1224',extra='',motion='no-preference',**kw):
    c=await b.new_context(viewport={'width':vp[0],'height':vp[1]},device_scale_factor=2,reduced_motion=motion,has_touch=True,**kw)
    await c.route('**/settings.json',lambda r:r.fulfill(status=404,body='')); await c.route('**/api.github.com/**',lambda r:r.fulfill(status=404,body='{}')); await c.route('**/fonts.googleapis.com/**',lambda r:r.abort())
    pg=await c.new_page(); pg.er=[]; pg.on('pageerror',lambda e:pg.er.append(str(e))); await pg.goto(f'http://localhost:{PORT}/_t.html')
    P=f"localStorage.setItem('ak-pin','{H(pin)}');" if pin else ''
    await pg.evaluate("()=>{"+f"localStorage.setItem('ak-theme','{k}');localStorage.setItem('ak-mode','{m}');localStorage.setItem('ak-intro','1');{P}localStorage.setItem('ak-refill',JSON.stringify({{mode:'manual',time:'06:00'}}));localStorage.setItem('ak-opened','2026-12-16|16');{extra}"+"}")
    await pg.clock.install(time=NOW); await pg.reload(); await pg.wait_for_timeout(1300); return c,pg
async def tipp(pg,z):
    for x in z: await pg.click(f'#pinKeys [data-z="{x}"]')
G="i=>document.getElementById(i)"
async def zu(pg): return await pg.evaluate("()=>document.getElementById('pinDlg').hidden")
async def txt(pg,i): return await pg.evaluate("i=>document.getElementById(i).textContent",i)
async def vor(pg,ms): await pg.wait_for_timeout(60); await pg.clock.run_for(ms); await pg.wait_for_timeout(60)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    # Werkstatt, PIN mit unbekannter Länge (von 3.17 übernommen)
    c,pg=await seite(b); await pg.click('#setBtn'); await vor(pg,300); await pg.click('#dayBtn'); await vor(pg,600); ok('Karte offen',not await zu(pg))
    await pg.screenshot(path=O+'auf.png'); await tipp(pg,'12'); ok('2 Punkte',await pg.evaluate("()=>document.querySelectorAll('#pinDots .on').length")==2)
    await pg.click('#pinDel'); ok('Löschen',await pg.evaluate("()=>document.querySelectorAll('#pinDots .on').length")==1); await tipp(pg,'999'); await vor(pg,300); ok('unbekannte Länge wartet',await txt(pg,'pinSub')=='Öffnet die Werkstatt.')
    await vor(pg,1300); ok('falsch nach Pause',await txt(pg,'pinSub')=='Falsche PIN'); await pg.screenshot(path=O+'falsch.png'); await vor(pg,1500); ok('wieder leer',await pg.evaluate("()=>document.querySelectorAll('#pinDots .on').length")==0)
    await tipp(pg,'1224'); await vor(pg,300); ok('offen',await zu(pg) and await pg.evaluate("()=>__t.get('dayUnlocked')")); ok('Länge gemerkt',(await pg.evaluate("()=>localStorage.getItem('ak-pin-len')")).startswith('4:'))
    # Vorbereiten ohne zweite PIN
    await pg.click('#prepBtn'); await vor(pg,400); await pg.click('#prepConfirm'); await vor(pg,300); ok('Vorbereiten ohne PIN',await zu(pg) and 17 in await pg.evaluate("()=>__t.run('preparedDays()')"))
    await pg.evaluate("()=>{const r=document.getElementById('psRange');r.value=0;r.dispatchEvent(new Event('input'))}"); await vor(pg,200); ok('Rückfrage',not await pg.evaluate("()=>document.getElementById('ask').hidden")); await pg.click('#askYes'); await vor(pg,300); ok('Zurücknehmen ohne PIN',await zu(pg) and 17 not in await pg.evaluate("()=>__t.run('preparedDays()')"))
    await pg.evaluate("()=>document.getElementById('lateBtn').scrollIntoView()"); await pg.click('#lateBtn'); await vor(pg,300); ok('Verschieben ohne PIN',(await pg.evaluate("()=>__t.run('postponedTonight()')"))==[16])
    await pg.evaluate("()=>{const r=document.getElementById('lsRange');r.value=0;r.dispatchEvent(new Event('input'))}"); await vor(pg,200)
    # Werkstatt läuft ab, Rückfrage ist offen
    await pg.clock.run_for(620000); await pg.wait_for_timeout(200); ok('Vorbereiten schließt mit',await pg.evaluate("()=>document.getElementById('settings').style.display==='flex'&&document.getElementById('bagv').style.display==='none'&&document.getElementById('ask').hidden&&!__t.get('dayUnlocked')")); ok('Verschieben unverändert',(await pg.evaluate("()=>__t.run('postponedTonight()')"))==[16])
    # bekannte Länge: sofort falsch, Abbrechen, Hintergrund, Esc, Tastatur
    await pg.click('#dayBtn'); await vor(pg,300); await tipp(pg,'0000'); await vor(pg,250); ok('bekannte Länge sofort falsch',await txt(pg,'pinSub')=='Falsche PIN'); await tipp(pg,'1'); ok('Tippen löscht Fehler',await txt(pg,'pinSub')=='Öffnet die Werkstatt.'); await pg.click('#pinNo'); ok('Abbrechen',await zu(pg) and not await pg.evaluate("()=>__t.get('dayUnlocked')"))
    await pg.click('#dayBtn'); await vor(pg,300); await pg.mouse.click(200,40); ok('Hintergrund schließt',await zu(pg)); await pg.click('#dayBtn'); await vor(pg,300); await pg.keyboard.press('Escape'); ok('Esc',await zu(pg))
    await pg.click('#dayBtn'); await vor(pg,300); await pg.keyboard.press('Tab'); ok('Tab bleibt in Karte',await pg.evaluate("()=>document.activeElement.dataset.z==='1'")); await pg.keyboard.press('Shift+Tab'); ok('Tab zurück',await pg.evaluate("()=>document.activeElement.id==='pinDel'")); await pg.keyboard.type('129'); await pg.keyboard.press('Backspace'); await pg.keyboard.type('24'); await vor(pg,300); ok('Tastatur',await pg.evaluate("()=>__t.get('dayUnlocked')"))
    # PIN ändern
    await pg.click('#pinChgBtn'); await vor(pg,300); ok('PIN ändern: Karte',await txt(pg,'pinTitle')=='Neue PIN'); await tipp(pg,'5678'); await vor(pg,300); ok('2. Eingabe',await txt(pg,'pinTitle')=='Nochmal eingeben'); await tipp(pg,'5679'); await vor(pg,300); ok('nicht gleich',await txt(pg,'pinSub')=='Nicht gleich, bitte von vorn.' and await txt(pg,'pinTitle')=='Neue PIN'); await vor(pg,1500)
    await tipp(pg,'5678'); await vor(pg,300); await tipp(pg,'5678'); await vor(pg,100); ok('gespeichert',await txt(pg,'pinSub')=='PIN gespeichert'); await pg.screenshot(path=O+'gespeichert.png'); await vor(pg,1000); ok('zu + Wert',await zu(pg) and await pg.evaluate("()=>localStorage.getItem('ak-pin')")==H('5678'))
    await pg.click('#lockBtn'); await vor(pg,200); await pg.click('#dayBtn'); await vor(pg,300); await tipp(pg,'5678'); await vor(pg,300); ok('neue PIN öffnet',await pg.evaluate("()=>__t.get('dayUnlocked')")); ok('keine Skriptfehler 1',not pg.er,pg.er); await c.close()
    # 6-stellige alte PIN
    c,pg=await seite(b,pin='482913'); await pg.click('#setBtn'); await vor(pg,300); await pg.click('#dayBtn'); await vor(pg,300); await tipp(pg,'4829'); await vor(pg,900); await tipp(pg,'13'); await vor(pg,300); ok('6-stellige PIN',await pg.evaluate("()=>__t.get('dayUnlocked')")); await pg.click('#lockBtn'); await vor(pg,100); await pg.click('#dayBtn'); await vor(pg,300); ok('danach 6 Punkte',await pg.evaluate("()=>document.getElementById('pinDots').children.length")==6); await tipp(pg,'482913'); await vor(pg,300); ok('6-stellig nochmal',await pg.evaluate("()=>__t.get('dayUnlocked')")); ok('keine Skriptfehler 2',not pg.er,pg.er); await c.close()
    # Einführung ohne eigene PIN
    c,pg=await seite(b,pin=None,extra="localStorage.removeItem('ak-intro');"); await vor(pg,400); await pg.click('#introSkip'); await vor(pg,300); ok('Einführung: Knopf',await pg.is_visible('#introPinBtn')); await pg.screenshot(path=O+'intro.png'); await pg.click('#introPinBtn'); await vor(pg,600); await tipp(pg,'1357'); await vor(pg,300); await tipp(pg,'1357'); await vor(pg,1100); ok('Einführung: gespeichert',await pg.evaluate("()=>localStorage.getItem('ak-pin')")==H('1357') and not await pg.is_visible('#introPinBtn') and await txt(pg,'introNext')=='Los geht’s'); await pg.screenshot(path=O+'intro2.png'); ok('keine Skriptfehler 3',not pg.er,pg.er); await c.close()
    # Themes und Formate
    for k in 'std,bp,nero,paris,polka,noir,maccaroni,badezimmer'.split(','):
      for m in ('hell','dunkel'):
        c,pg=await seite(b,k,m,motion='reduce'); await pg.click('#setBtn'); await vor(pg,300); await pg.click('#dayBtn'); await tipp(pg,'12'); await vor(pg,900); await pg.wait_for_timeout(300); await pg.screenshot(path=O+f'th-{k}-{m}.png')
        ko=await pg.evaluate("()=>{const r=document.getElementById('pinSheet').getBoundingClientRect();return r.top>=0&&r.bottom<=innerHeight&&[...document.querySelectorAll('#pinKeys button')].every(e=>{const q=e.getBoundingClientRect();return q.left>=r.left&&q.right<=r.right&&q.bottom<=r.bottom&&(e.scrollWidth<=e.clientWidth+1||document.documentElement.dataset.theme==='battleplan')})}"); ok(f'Theme {k} {m}',ko and not pg.er,pg.er); await c.close()
    for n,vp in dict(se=(320,568),mini=(375,647),quer=(932,430),querklein=(667,375),ipadq=(1180,820),ipadh=(820,1180)).items():
      for k in ('std','bp'):
        c,pg=await seite(b,k,'dunkel',vp,motion='reduce'); await pg.click('#setBtn'); await vor(pg,300); await pg.evaluate("()=>document.getElementById('dayBtn').click()"); await vor(pg,700); await pg.wait_for_timeout(200); await pg.screenshot(path=O+f'f-{n}-{k}.png')
        r=await pg.evaluate("()=>{const r=document.getElementById('pinSheet').getBoundingClientRect();return [r.left,r.top,r.right,r.bottom,innerWidth,innerHeight].map(Math.round)}"); ok(f'Format {n} {k}',r[0]>=0 and r[1]>=0 and r[2]<=r[4] and r[3]<=r[5] and not pg.er,r); await c.close()
    await b.close(); print('FEHLER:',bad or 'keine')
try: asyncio.run(main())
finally: srv.terminate()
