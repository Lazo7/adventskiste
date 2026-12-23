/* 3.11 Battleplan-Theme: zeichnet Knöpfe, Karten und Regler live wie mit Wachsmalstift (Rough.js, MIT).
   Jede Form wird einmal je Rolle und Größe gezeichnet und zwischengespeichert; ändert sich die Größe, neu.
   Fester Zufallswert je Rolle und Größe: gleiche Funktion sieht überall gleich aus (Regel der Gleichheit). */
(function(){
  'use strict';
  /* 3.15: Farben je Modus – hell Bleistift auf Papier, dunkel („Taschenlampe“) Kreide auf Tafel */
  const LIGHT={g:'#33343F',red:'#D7263D',redD:'#A81B2E',y:'#F2B705',yL:'#F7D774',yD:'#E0A400',o:'#E8772E',b:'#2F5DA8',gr:'#2E9E5B',grL:'#D6F0DF',grey:'#A4A8B0',greyD:'#8A8F98',sheet:'#FCF9F1',w:'#FFFFFF',pa:'#F4EEDE',h1:'#CFD1D6',h2:'#BCC0C6'};
  const DARK={g:'#ECE9E1',red:'#E8475B',redD:'#B5273A',y:'#F2B705',yL:'#F7D774',yD:'#E0A400',o:'#FF9B4F',b:'#8FB3FF',gr:'#46B873',grL:'#2E4A3A',grey:'#6E747D',greyD:'#8A8F98',sheet:'#22272D',w:'#2B3138',pa:'#2B3138',h1:'#4A515A',h2:'#555D66'};
  let C=LIGHT, MODE='hell'; const setMode=()=>{ MODE=document.documentElement.getAttribute('data-mode')==='dunkel'?'dunkel':'hell'; C=MODE==='dunkel'?DARK:LIGHT; };
  // Reihenfolge zählt: die erste passende Rolle gewinnt
  const ROLES=[
    ['.bpUline','uline'],['.bvSym','bag'],['.bpDeco.d1,.bpDeco.d2','star'],['.bpDeco.d3','flake'],
    ['button.go','go'],
    ['button.danger','danger'],
    ['button.gold,a.btn.gold','gold'],
    ['button.rb,.phsKnob,.psKnob,#lsKnob','round'],
    ['.phSlide,.prepSlide','track'],
    ['.arCard','ghost'],
    ['.arCard img','roundImg'],
    ['.gSeg,.dvSeg','outline'],
    ['.gSeg button,.dvSeg button,.seg button','segOn'],
    ['.gDay,.gSeq','frame'],
    ['.gLbl','sheet'],
    ['button.ghost,a.btn.ghost,#progBtn,#setBtn,.navBack,.iconbtn,.bvStepBtn,.pdfGrid button,#scanX,.reqbox .syncrow button','ghost'],
    ['.todayCard','sheet2'],
    ['.wsCard,.bvCard,.lateCard,.dvMerge','sheetO'],
    ['.lcard,.bvGrid,.bvSheet,.bvNone,.clog,.reqitems,.scanCard,#card,.introCard,.missBar,.pvPanel,.shotTop,#calUI,#hint,#vBar,.gSrcTip','sheet']
  ];
  const SEL=ROLES.map(r=>r[0]).join(',');
  const cache=new Map(); let seen=new WeakMap();
  let gen=null, ro=null, mo=null, on=false;
  const hash=s=>{ let h=2166136261; for(let i=0;i<s.length;i++){ h^=s.charCodeAt(i); h=Math.imul(h,16777619); } return (h>>>0)%100000+1; };
  function rr(x,y,w,h,r){ r=Math.max(0,Math.min(r,h/2,w/2)); return `M${x+r},${y} H${x+w-r} A${r},${r} 0 0 1 ${x+w},${y+r} V${y+h-r} A${r},${r} 0 0 1 ${x+w-r},${y+h} H${x+r} A${r},${r} 0 0 1 ${x},${y+h-r} V${y+r} A${r},${r} 0 0 1 ${x+r},${y} Z`; }
  // 3.11.1: Füllung und Schraffur liegen innerhalb der Kontur (clipPath), nichts ragt über die Form hinaus
  function svg(W,H,fills,lines,clip){ const pp=ds=>{ let p=''; ds.forEach(d=>{ gen.toPaths(d).forEach(q=>{ p+=`<path d="${q.d}" fill="${q.fill||'none'}" stroke="${q.stroke||'none'}" stroke-width="${q.strokeWidth||0}" stroke-linecap="round" stroke-linejoin="round"/>`; }); }); return p; };
    const f=fills.length?(clip?`<clipPath id="c"><path d="${clip}"/></clipPath><g clip-path="url(#c)">${pp(fills)}</g>`:pp(fills)):'';
    return 'url("data:image/svg+xml,'+encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}">${f}${pp(lines)}</svg>`)+'")'; }
  // Eine Form zeichnen. M = Rand außerhalb des Elements (für das „Leuchten“ der Hauptaktion)
  function draw(role,w,h,r,big,M){
    const base=[role,w,h,r,big,M].join('|'), key=base+'|'+MODE; if(cache.has(key)) return cache.get(key);
    let sd=hash(base); /* 3.15: gleicher Zufallswert in beiden Modi */ const W=w+2*M, H=h+2*M, ds=[], fs=[], P=rr(M+1.5,M+1.5,w-3,h-3,r), PF=rr(M+4,M+4,w-8,h-8,Math.max(0,r-2.5));
    const solid=(c)=>fs.push(gen.path(PF,{seed:sd++,stroke:'none',fill:c,fillStyle:'solid',roughness:.4}));
    const hach=(c,gap,wt)=>fs.push(gen.path(P,{seed:sd++,stroke:'none',fill:c,fillStyle:'hachure',hachureGap:gap,fillWeight:wt,hachureAngle:-41,roughness:1.4}));
    const line=(c,wt,n)=>{ for(let i=0;i<n;i++) ds.push(gen.path(P,{seed:sd++,stroke:c,strokeWidth:wt,roughness:1.25,bowing:1.2,fill:'none',disableMultiStroke:i>0})); };
    const out=()=>line(C.g,big?2.6:2.1,big?2:1);
    switch(role){
      case 'go': solid(C.red); hach(C.redD,4.2,1.7); out();
        ds.push(gen.path(rr(M-6,M-6,w+12,h+12,r+6),{seed:sd++,stroke:C.y,strokeWidth:3.2,roughness:1.8,bowing:2,fill:'none'})); break;
      case 'danger': solid(C.red); hach(C.redD,4.2,1.7); out(); break;
      case 'gold': solid(C.yL); hach(C.yD,4.2,1.6); out(); break;
      case 'ghost': solid(C.pa); if(h<50) hach(C.h1,14,1); else hach(C.h2,11,1); out(); break; /* 3.11.1: heller, weiter, Papier darunter */
      case 'outline': solid(C.pa); line(C.g,2.1,1); break;
      case 'segOn': solid(C.yL); hach(C.yD,4.2,1.6); line(C.g,2,1); break;
      case 'frame': line(C.g,2.6,1); break;
      case 'round': solid(C.w); out(); break;
      case 'track': hach('rgba(0,0,0,.22)',5,1.3); out(); break;
      case 'sheet2': solid(C.sheet); line(C.g,2.6,2); break;
      case 'sheetO': solid(C.sheet); line(C.o,2.4,1); break;
      case 'sheet': solid(C.sheet); line(C.g,2.1,1); break;
      case 'stepT': line(C.greyD,2.2,1); break;
      case 'stepN': solid(C.yL); hach(C.yD,3.6,1.6); line(C.g,2.4,1); break;
      case 'stepD': solid(C.grL); hach(C.gr,4.5,1.5); line(C.g,2.2,1); break;
      case 'bag': { /* 3.11.3: Beutel wie auf dem Battleplan – Umriss wie assets/3d/beutel.svg (200er Raster) */
        const k=w/200, q=(x,y)=>`${(x*k).toFixed(1)},${(y*k).toFixed(1)}`, body=`M${q(22,36)} Q${q(14,100)} ${q(22,164)} L${q(178,164)} Q${q(186,100)} ${q(178,36)} Z`;
        const zz=(y0,y1,dir)=>{ let d=`M${q(20,y1)} L${q(20,y0)}`; for(let x=20;x<180;x+=8) d+=` L${q(x+4,y0+dir*4)} L${q(x+8,y0)}`; return d+` L${q(180,y1)} Z`; };
        const top=zz(22,38,-1), bot=zz(178,162,1), ops=(o)=>Object.assign({seed:sd++,roughness:1.3,bowing:1},o);
        ds.push(gen.path(body,ops({stroke:'none',fill:C.sheet,fillStyle:'solid',roughness:.4})));
        ds.push(gen.path(body,ops({stroke:'none',fill:'#C4C7CD',fillStyle:'hachure',hachureGap:10,fillWeight:1.1,hachureAngle:-41})));
        [[34,52,30,14,-18],[124,48,34,16,12],[40,120,22,22,10],[136,122,28,14,-22]].forEach(([x,y,bw,bh,a])=>{ const c=Math.cos(a*Math.PI/180), sn=Math.sin(a*Math.PI/180), cx=x+bw/2, cy=y+bh/2, pt=(dx,dy)=>[(cx+dx*c-dy*sn)*k,(cy+dx*sn+dy*c)*k];
          ds.push(gen.polygon([pt(-bw/2,-bh/2),pt(bw/2,-bh/2),pt(bw/2,bh/2),pt(-bw/2,bh/2)],ops({stroke:'#9EA3AB',strokeWidth:1.4,fill:'#DADCE0',fillStyle:'solid'}))); });
        [top,bot].forEach(d=>{ ds.push(gen.path(d,ops({stroke:'none',fill:'#D3D6DA',fillStyle:'solid',roughness:.5}))); ds.push(gen.path(d,ops({stroke:C.g,strokeWidth:1.6,fill:'#A4A8B0',fillStyle:'hachure',hachureGap:4,fillWeight:1}))); });
        ds.push(gen.path(body,ops({stroke:C.g,strokeWidth:2.2,fill:'none'}))); break; }
      case 'uline': ds.push(gen.curve([[M,M+10],[M+w*.23,M+4],[M+w*.5,M+9],[M+w*.77,M+3],[M+w,M+8]],{seed:sd++,stroke:C.red,strokeWidth:4,roughness:1.3}));
        ds.push(gen.curve([[M+14,M+13],[M+w*.35,M+8],[M+w*.65,M+12],[M+w-10,M+6]],{seed:sd++,stroke:C.red,strokeWidth:3,roughness:1.5})); break;
      case 'star': { const cx=M+w/2, cy=M+h/2, R=w/2, ri=R*.45, pts=[]; for(let i=0;i<10;i++){ const a=-Math.PI/2+i*Math.PI/5, q=i%2?ri:R; pts.push([cx+q*Math.cos(a),cy+q*Math.sin(a)]); }
        ds.push(gen.polygon(pts,{seed:sd++,stroke:'#C99400',strokeWidth:2,fill:C.y,fillStyle:'hachure',hachureGap:3,fillWeight:1.6,roughness:1.2})); break; }
      case 'flake': { const cx=M+w/2, cy=M+h/2, R=w/2; for(let i=0;i<3;i++){ const a=i*Math.PI/3; ds.push(gen.line(cx-R*Math.cos(a),cy-R*Math.sin(a),cx+R*Math.cos(a),cy+R*Math.sin(a),{seed:sd++,stroke:C.b,strokeWidth:2.4,roughness:1.2})); } break; }
    }
    const v=svg(W,H,fs,ds,PF); cache.set(key,v); if(cache.size>400) cache.delete(cache.keys().next().value); return v;
  }
  function roleOf(el){ for(const [s,r] of ROLES) if(el.matches(s)) return r; return null; }
  function radius(el,h){ const cs=getComputedStyle(el), r=parseFloat(cs.borderTopLeftRadius)||0; return Math.min(r,h/2); }
  function paint(el){
    const role=roleOf(el); if(!role) return;
    const w=Math.round(el.offsetWidth), h=Math.round(el.offsetHeight); if(w<8||h<8) return;
    const last=seen.get(el); if(last&&last.w===w&&last.h===h&&last.role===role) return;
    const r=Math.round(radius(el,h)), big=h>=60&&!el.matches('.onph,.gNav button,#gPrev,#gNext');
    if(['uline','star','flake','bag'].includes(role)){ el.style.background=draw(role,w,h,0,0,0)+' center/100% 100% no-repeat'; seen.set(el,{w,h,role}); return; }
    if(role==='roundImg'){ if(!el.dataset.bpSrc){ el.dataset.bpSrc=el.getAttribute('src'); el.setAttribute('src','themes/battleplan/ar-symbol.svg'); }
      el.style.background=draw('round',w,h,Math.round(w/2),0,0)+' center/100% 100% no-repeat'; el.style.boxShadow='none'; seen.set(el,{w,h,role}); return; }
    if(role==='frame'){ el.style.setProperty('--bpf',draw('frame',w,h,r,0,0)); el.classList.add('bpF'); seen.set(el,{w,h,role}); return; }
    if(role==='segOn'){ el.style.setProperty('--bps',draw('segOn',w,h,r,0,0)); el.style.setProperty('--bpm','0px'); el.classList.add('bpSeg'); seen.set(el,{w,h,role}); return; }
    const M=role==='go'?12:(role==='track'?0:(['sheet','sheet2','sheetO'].includes(role)?3:6));
    el.style.setProperty('--bps',draw(role,w,h,r,big,M)); el.style.setProperty('--bpm',M+'px');
    el.classList.add(role==='track'?'bpO':'bpS'); if(['sheet','sheet2','sheetO'].includes(role)) el.classList.add('bpSoft');
    if(getComputedStyle(el).position==='static') el.classList.add('bpRel');
    seen.set(el,{w,h,role});
  }
  function steps(){ const T=draw('stepT',46,46,23,0,6), N=draw('stepN',46,46,23,0,6), D=draw('stepD',46,46,23,0,6);
    document.querySelectorAll('.step i').forEach(i=>{ i.style.setProperty('--bpsT',T); i.style.setProperty('--bpsN',N); i.style.setProperty('--bpsD',D); }); }
  function scan(root){ const list=root.querySelectorAll?root.querySelectorAll(SEL):[]; list.forEach(el=>{ paint(el); ro.observe(el); }); if(root.matches&&root.matches(SEL)){ paint(root); ro.observe(root); } }
  let raf=0; const pend=new Set();
  function later(el){ pend.add(el); if(!raf) raf=requestAnimationFrame(()=>{ raf=0; const a=[...pend]; pend.clear(); a.forEach(paint); }); }
  function start(){
    if(on||!window.rough) return; on=true; gen=gen||rough.generator(); setMode();
    ro=new ResizeObserver(es=>es.forEach(e=>later(e.target)));
    mo=new MutationObserver(ms=>ms.forEach(m=>m.addedNodes.forEach(n=>{ if(n.nodeType===1) scan(n); })));
    scan(document.body); steps(); mo.observe(document.body,{childList:true,subtree:true});
    const k=new Image(); k.onload=()=>document.documentElement.classList.add('bpk'); k.src='themes/battleplan/korn.png';
  }
  function stop(){ document.querySelectorAll('img[data-bp-src]').forEach(i=>{ i.setAttribute('src',i.dataset.bpSrc); delete i.dataset.bpSrc; i.style.background=''; i.style.boxShadow=''; });
    document.querySelectorAll('.arCard img').forEach(i=>seen.delete(i));
    document.querySelectorAll('.bvSym').forEach(e=>{ e.style.background=''; seen.delete(e); }); /* 3.11.3 */
    if(!on) return; on=false; ro&&ro.disconnect(); mo&&mo.disconnect(); document.documentElement.classList.remove('bpk'); }
  /* 3.15: Modus gewechselt → alle Formen neu zeichnen */
  function refresh(){ if(!on) return; const m=MODE; setMode(); if(m===MODE) return; seen=new WeakMap(); scan(document.body); steps(); }
  window.BP={start,stop,refresh,get on(){return on;}};
})();
