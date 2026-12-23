#!/usr/bin/env python3
"""3.15 Farb-Rollen: einmaliger Umbau des Stils in index.html.

Ersetzt feste Farben (Hex) durch Rollen-Variablen (--c-…), damit ein Theme nur noch
Variablen setzt (themes/<ordner>/theme.css). Die Zuordnung ist dieselbe wie im früheren
Battleplan-Generator (build_theme.py): Weiß als Schrift → --c-ink, als Fläche → --c-surf bzw.
durchsichtig --c-veil, als Linie → --c-line; Nachtblau als Schrift → --c-on, als Fläche → --c-bg …
Ausgenommen wie dort: Kamera, Fotos, Vollbild-Foto (SKIP); bei kräftigen Flächen bleibt die
Schriftfarbe fest (KEEP). Standard dunkel sieht danach genau gleich aus.
Wurde für 3.15 einmal ausgeführt; neue Stile schreiben die Rollen direkt.
"""
import re,sys
P=sys.argv[1] if len(sys.argv)>1 else 'index.html'
src=open(P,encoding='utf-8').read()
a=src.index('<style>')+7; b=src.index('</style>'); css=src[a:b]
KEEP=re.compile(r'\.go\b|\.danger\b|#vClose|\.phSlide(?!\.ghost)|\.prepSlide|\.psDone|\.psUndo|\.phsEnd|\.phsTx|#lsDone|\.gCap|\.gPlay|#shutBtn|\.chip\.st-umgesetzt|\.prepDone button\.done|\.lrow input\.sw')
SKIP=re.compile(r'video|#camOff|#gBig\b(?! \.pvPanel)|#shotFrame|#ghost|#shotPrev|\.gSeq img|#ar\b|#ar |#arCv|#fx|\.gPlay|#shutBtn')
PROPS=('color','background','background-color','border','border-color','border-top','border-bottom','box-shadow','outline','accent-color','caret-color','fill','stroke')
HEX=re.compile(r'#[0-9a-fA-F]{8}\b|#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b')
def hx(t):
  h=t[1:]; return (''.join(c*2 for c in h) if len(h)==3 else h).lower()
def pc(al): return ('%.1f'%(al*100)).rstrip('0').rstrip('.')+'%'
def mix(var,al,mod=None):
  p=pc(al)
  if mod=='veil': p=f'calc({p} * var(--c-veil-k))'
  elif mod=='bgmin': p=f'max({p}, var(--c-bg-amin))'
  elif mod=='shade': p=f'min({p}, var(--c-shade-max))'
  return f'color-mix(in srgb, var({var}) {p}, transparent)'
def role(prop,tok):
  h=hx(tok); rgb=h[:6]; al=int(h[6:8],16)/255 if len(h)==8 else 1; bg=prop.startswith('background')
  def R(var,mod=None): return f'var({var})' if al==1 else mix(var,al,mod)
  if rgb=='ffffff':
    if prop=='color': return R('--c-ink')
    if bg: return 'var(--c-surf)' if al==1 else mix('--c-veil',al,'veil')
    return R('--c-line')
  if rgb=='0b1c36':
    if prop=='color': return R('--c-on')
    if bg: return 'var(--c-bg)' if al==1 else mix('--c-bg',al,'bgmin')
    return R('--c-bgline')
  if rgb=='1c3f6b': return R('--c-bg2') if bg else R('--c-bg2line')
  if rgb=='13284a': return R('--c-sheet')
  if rgb=='1d2a3d': return R('--c-sheet2')
  if rgb=='f6c343':
    if prop=='color': return R('--c-head')
    if bg: return R('--c-gold')
    return R('--c-goldline')
  if rgb=='05070c': return tok if al==1 else mix('--c-shade',al,'shade')
  if rgb=='e6e8ec': return R('--c-surf2')
  if rgb=='e9eef5': return R('--c-surf3')
  if rgb=='3b4a63': return R('--c-mute')
  if rgb=='ff9a9a': return R('--c-warn')
  if rgb=='ffb3bc': return R('--c-warn2')
  return tok
def conv(prop,val,keep):
  if prop=='color-scheme': return 'var(--c-scheme)'
  if prop not in PROPS: return val
  if keep and prop=='color': return val
  if prop.startswith('background') and val.strip().startswith('linear-gradient(#0B1C36,#1C3F6B)'): return val.replace('linear-gradient(#0B1C36,#1C3F6B)','var(--c-page)')
  nv=HEX.sub(lambda m:role(prop,m.group(0)),val)
  if prop=='color' and nv.strip()=='var(--ink)': nv='var(--c-ink)'
  if prop.startswith('background') and 'var(--gold)' in nv: nv=nv.replace('var(--gold)','var(--c-gold)')
  if prop=='color' and nv.strip()=='var(--gold)': nv='var(--c-head)'
  return nv
def split_top(s,ch):
  out,d,cur,i=[],0,'',0
  while i<len(s):
    c=s[i]
    if s.startswith('/*',i):
      j=s.find('*/',i+2); j=len(s) if j<0 else j+2; cur+=s[i:j]; i=j; continue
    if c in '([': d+=1
    elif c in ')]': d-=1
    if c==ch and d==0: out.append(cur); cur=''
    else: cur+=c
    i+=1
  out.append(cur); return out
def body(bd,mode):
  if mode=='skip': return bd
  parts=split_top(bd,';'); res=[]
  for p in parts:
    m=re.match(r'(\s*(?:/\*.*?\*/\s*)*)([a-zA-Z-]+)(\s*:)(.*)$',p,re.S)
    if not m or m.group(2).startswith('--'): res.append(p); continue
    pre,prop,colon,val=m.groups()
    imp=''
    mm=re.search(r'\s*!important\s*$',val)
    if mm: imp=val[mm.start():]; val=val[:mm.start()]
    res.append(pre+prop+colon+conv(prop.strip(),val,mode=='keep')+imp)
  return ';'.join(res)
def block(t):
  out,i,n=[],0,len(t)
  while i<n:
    # Kommentare und Leerraum übernehmen
    if t.startswith('/*',i):
      j=t.find('*/',i+2)+2; out.append(t[i:j]); i=j; continue
    j=i
    while j<n and t[j]!='{':
      if t.startswith('/*',j): j=t.find('*/',j+2)+2; continue
      j+=1
    if j>=n: out.append(t[i:]); break
    sel=t[i:j]; d,k=1,j+1
    while k<n and d:
      if t.startswith('/*',k): k=t.find('*/',k+2)+2; continue
      if t[k]=='{': d+=1
      elif t[k]=='}': d-=1
      k+=1
    bd=t[j+1:k-1]; st=sel.strip()
    if st.startswith('@media') or st.startswith('@supports'): out.append(sel+'{'+block(bd)+'}')
    elif st.startswith('@'): out.append(sel+'{'+bd+'}')
    else:
      sels=[x for x in split_top(sel,',')]
      groups={'norm':[],'keep':[],'skip':[]}
      for x in sels:
        xs=re.sub(r'/\*.*?\*/','',x).strip()
        g='skip' if SKIP.search(xs) else 'keep' if KEEP.search(xs) else 'norm'
        groups[g].append(x)
      used=[g for g in ('norm','keep','skip') if groups[g]]
      if len(used)==1: out.append(sel+'{'+body(bd,used[0])+'}')
      else:
        lead=re.match(r'\s*',sel).group(0)
        for g in used: out.append(lead+','.join(s.strip() for s in groups[g])+'{'+body(bd,g)+'}')
    i=k
  return ''.join(out)
new=block(css)
ROOT=('/* 3.15 Farb-Rollen: Standard · dunkel. Ein Theme setzt nur diese Variablen (themes/<ordner>/theme.css), siehe themes/LIESMICH.md */\n'
 ':root{--c-scheme:dark;--c-page:linear-gradient(#0B1C36,#1C3F6B);--c-ink:#FFFFFF;--c-surf:#FFFFFF;--c-veil:#FFFFFF;--c-veil-k:1;--c-line:#FFFFFF;'
 '--c-on:#0B1C36;--c-bg:#0B1C36;--c-bg-amin:0%;--c-bgline:#0B1C36;--c-bg2:#1C3F6B;--c-bg2line:#1C3F6B;--c-sheet:#13284A;--c-sheet2:#1D2A3D;'
 '--c-head:#F6C343;--c-gold:#F6C343;--c-goldline:#F6C343;--c-shade:#05070C;--c-shade-max:100%;--c-surf2:#E6E8EC;--c-surf3:#E9EEF5;--c-mute:#3B4A63;'
 '--c-warn:#FF9A9A;--c-warn2:#FFB3BC;--c-snow:#FFFFFF;--c-bar:#0B1C36}\n')
src=src[:a]+'\n'+ROOT+new+src[b:]
open(P,'w',encoding='utf-8').write(src)
print('Rollen:',len(re.findall(r'var\(--c-',new)),'übrige Hex:',len(HEX.findall(new)))
