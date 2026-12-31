/* Ruhige Aufnahmen (seit 3.20): vergleicht zwei Bilder und sagt, wie weit das Haus verschoben, gedreht und größer oder kleiner ist.
   Eigener Code, keine Bibliothek. Alle Bilder sind graue Quadrate mit W Bildpunkten Kantenlänge (W durch 4 teilbar).
   bild(imageData, W)            → {W, g: fein, k: grob (ein Viertel), w}
   punkte(bild, feld, n)         → markante Stellen im Feld [x0,y0,x1,y1] (0 … 1)
   vergleich(von, punkte, nach, {weit, tol, basis}) → {x, y, s, r, n, q}: Verschiebung der Bildmitte in Anteilen der Kante, Größe, Drehung (Bogenmaß), Treffer, Anteil
   weg(schritte, n, rund)        → je Bild die Abweichung vom ruhigen Weg {x, y, s, r} */
(function(){
  const P=4, PF=5; // halbe Kantenlänge der Vergleichsflächen: grob und fein
  function weich(a,W,H){ const o=new Float32Array(W*H), t=new Float32Array(W*H); // 1-2-1 waagrecht und senkrecht
    for(let y=0;y<H;y++) for(let x=0;x<W;x++){ const i=y*W+x; t[i]=(a[i-(x?1:0)]+2*a[i]+a[i+(x<W-1?1:0)])/4; }
    for(let y=0;y<H;y++) for(let x=0;x<W;x++){ const i=y*W+x; o[i]=(t[i-(y?W:0)]+2*t[i]+t[i+(y<H-1?W:0)])/4; } return o; }
  function bild(d,W){ const n=W*W, g=new Float32Array(n), p=d.data||d; if(p.length===n) for(let i=0;i<n;i++) g[i]=p[i]; else for(let i=0,j=0;i<n;i++,j+=4) g[i]=.3*p[j]+.59*p[j+1]+.11*p[j+2];
    const w=W/4, k=new Float32Array(w*w); for(let y=0;y<w;y++) for(let x=0;x<w;x++){ let s=0; for(let b=0;b<4;b++) for(let a=0;a<4;a++) s+=g[(y*4+b)*W+x*4+a]; k[y*w+x]=s/16; }
    return {W,w,g:weich(g,W,W),k}; }
  function punkte(b,feld,n){ const {W,g}=b, x0=Math.max(24,Math.round(feld[0]*W)), y0=Math.max(24,Math.round(feld[1]*W)), x1=Math.min(W-25,Math.round(feld[2]*W)), y1=Math.min(W-25,Math.round(feld[3]*W));
    const m=Math.max(3,Math.round(Math.sqrt(n/2))), L=[]; // Raster m × m, je Feld die zwei stärksten Ecken
    for(let j=0;j<m;j++) for(let i=0;i<m;i++){ const a0=Math.round(x0+(x1-x0)*i/m), a1=Math.round(x0+(x1-x0)*(i+1)/m), b0=Math.round(y0+(y1-y0)*j/m), b1=Math.round(y0+(y1-y0)*(j+1)/m); const K=[];
      for(let y=b0;y<b1;y+=2) for(let x=a0;x<a1;x+=2){ let xx=0,yy=0,xy=0; for(let v=-4;v<=4;v+=2) for(let u=-4;u<=4;u+=2){ const q=(y+v)*W+x+u, gx=g[q+1]-g[q-1], gy=g[q+W]-g[q-W]; xx+=gx*gx; yy+=gy*gy; xy+=gx*gy; }
        const e=(xx+yy)/2-Math.sqrt((xx-yy)*(xx-yy)/4+xy*xy); if(e>350) K.push([e,x,y]); }
      K.sort((p,q)=>q[0]-p[0]); const A=K[0]; if(!A) continue; L.push([A[1],A[2]]); const B=K.find(k=>Math.abs(k[1]-A[1])>9||Math.abs(k[2]-A[2])>9); if(B) L.push([B[1],B[2]]); }
    return L; }
  function flaeche(g,W,x,y,h){ const n=(2*h+1)*(2*h+1), t=new Float32Array(n); let s=0,k=0; for(let v=-h;v<=h;v++) for(let u=-h;u<=h;u++) s+=t[k++]=g[(y+v)*W+x+u]; s/=n; let q=0; for(k=0;k<n;k++){ t[k]-=s; q+=t[k]*t[k]; } return {t,q:Math.sqrt(q)}; }
  function gleich(g,W,x,y,h,T){ let s=0,ss=0,st=0,k=0; const t=T.t; for(let v=-h;v<=h;v++){ let q=(y+v)*W+x-h; for(let u=-h;u<=h;u++,q++,k++){ const a=g[q]; s+=a; ss+=a*a; st+=a*t[k]; } } const n=k, w=ss-s*s/n; return w<n*2?0:st/(Math.sqrt(w)*T.q); }
  function vergleich(A,pts,B,o){ o=o||{}; const W=A.W, w=A.w, R=Math.max(2,Math.round((o.weit||.16)*w)), tol=(o.tol||.009)*W, E=o.basis||{x:0,y:0,s:1,r:0}, c=W/2, co=Math.cos(E.r)*E.s, si=Math.sin(E.r)*E.s, X=[];
    for(let i=0;i<pts.length;i++){ const [x,y]=pts[i], kx=Math.round((x-1.5)/4), ky=Math.round((y-1.5)/4); if(kx<P||ky<P||kx>=w-P||ky>=w-P) continue; const T=flaeche(A.k,w,kx,ky,P); if(T.q<12) continue;
      const zx=c+E.x*W+co*(x-c)-si*(y-c), zy=c+E.y*W+si*(x-c)+co*(y-c), gx=Math.round((zx-1.5)/4), gy=Math.round((zy-1.5)/4), N=2*R+1, F=new Float32Array(N*N).fill(-1);
      for(let v=-R;v<=R;v++){ const yy=gy+v; if(yy<P||yy>=w-P) continue; for(let u=-R;u<=R;u++){ const xx=gx+u; if(xx<P||xx>=w-P) continue; F[(v+R)*N+u+R]=gleich(B.k,w,xx,yy,P,T); } }
      const G=[]; for(let z=0;z<3;z++){ let m=.55,p=-1; for(let q=0;q<F.length;q++) if(F[q]>m){ m=F[q]; p=q; } if(p<0) break; const px=p%N, py=(p/N)|0; G.push([gx+px-R,gy+py-R]); for(let v=-2;v<=2;v++) for(let u=-2;u<=2;u++){ const a=px+u,b=py+v; if(a>=0&&b>=0&&a<N&&b<N) F[b*N+a]=-1; } }
      if(!G.length) continue; const S=flaeche(A.g,W,x,y,PF);
      for(const q of G){ const sx=Math.round(q[0]*4+1.5+(x-(kx*4+1.5))), sy=Math.round(q[1]*4+1.5+(y-(ky*4+1.5))); let m=.6,bx=0,by=0; const f=(a,b)=>a<PF+1||b<PF+1||a>=W-PF-1||b>=W-PF-1?-1:gleich(B.g,W,a,b,PF,S);
        for(let v=-4;v<=4;v++) for(let u=-4;u<=4;u++){ const e=f(sx+u,sy+v); if(e>m){ m=e; bx=sx+u; by=sy+v; } } if(!bx) continue;
        const l=f(bx-1,by),r=f(bx+1,by),h=f(bx,by-1),t=f(bx,by+1), dx=l+r-2*m, dy=h+t-2*m; X.push([x-c,y-c,bx-c+(dx<-1e-6?Math.max(-.5,Math.min(.5,(l-r)/(2*dx))):0),by-c+(dy<-1e-6?Math.max(-.5,Math.min(.5,(h-t)/(2*dy))):0),i,m]); } }
    const nP=new Set(X.map(p=>p[4])).size; if(nP<6) return null;
    const L=2*(o.sMax||1.3), zaehl=(a,b,tx,ty)=>{ let n=0,z=-1; for(const p of X){ if(p[4]===z) continue; const ex=a*p[0]-b*p[1]+tx-p[2], ey=b*p[0]+a*p[1]+ty-p[3]; if(ex*ex+ey*ey<tol*tol){ n++; z=p[4]; } } return n; };
    let best=0,M=null,z=7; const zuf=()=>(z=(z*1103515245+12345)&0x7fffffff)/0x7fffffff, sMax=o.sMax||1.3, rMax=o.rMax||.18;
    for(let k=0;k<600;k++){ const p=X[(zuf()*X.length)|0], q=X[(zuf()*X.length)|0]; if(p[4]===q[4]) continue; const ux=q[0]-p[0], uy=q[1]-p[1], d=ux*ux+uy*uy; if(d<W*W*.008) continue; const vx=q[2]-p[2], vy=q[3]-p[3], a=(ux*vx+uy*vy)/d, b=(ux*vy-uy*vx)/d, s=Math.hypot(a,b); if(s>sMax||s<1/sMax||Math.abs(Math.atan2(b,a))>rMax) continue;
      const tx=p[2]-a*p[0]+b*p[1], ty=p[3]-b*p[0]-a*p[1], n=zaehl(a,b,tx,ty); if(n>best){ best=n; M=[a,b,tx,ty]; } }
    if(!M) return null;
    for(let k=0;k<4;k++){ const I=[]; let y=-1; for(const p of X){ if(p[4]===y) continue; const ex=M[0]*p[0]-M[1]*p[1]+M[2]-p[2], ey=M[1]*p[0]+M[0]*p[1]+M[3]-p[3]; if(ex*ex+ey*ey<tol*tol){ I.push(p); y=p[4]; } } if(I.length<4) break;
      let mx=0,my=0,nx=0,ny=0; for(const p of I){ mx+=p[0]; my+=p[1]; nx+=p[2]; ny+=p[3]; } const n=I.length; mx/=n; my/=n; nx/=n; ny/=n; let sa=0,sb=0,sd=0; for(const p of I){ const x=p[0]-mx,y2=p[1]-my,u=p[2]-nx,v=p[3]-ny; sa+=x*u+y2*v; sb+=x*v-y2*u; sd+=x*x+y2*y2; }
      const a=sa/sd,b=sb/sd; M=[a,b,nx-a*mx+b*my,ny-b*mx-a*my]; best=n; }
    const E1={x:M[2]/W,y:M[3]/W,s:Math.hypot(M[0],M[1]),r:Math.atan2(M[1],M[0]),n:best,q:best/nP}; if(o.paare){ E1.p=[]; const t=o.paare*W; let y=-1; for(const p of X){ if(p[4]===y) continue; const ex=M[0]*p[0]-M[1]*p[1]+M[2]-p[2], ey=M[1]*p[0]+M[0]*p[1]+M[3]-p[3]; if(ex*ex+ey*ey<t*t){ E1.p.push([p[4],p[2]/W,p[3]/W]); y=p[4]; } } } if(!o.dreht) return E1;
    // Das Haus dreht sich von Bild zu Bild mit: Breiten ändern sich dabei, Höhen und senkrechte Kanten nicht. Größe und Neigung deshalb nur daraus.
    let A6=[M[0],-M[1],M[2],M[1],M[0],M[3]], I=[]; for(let k=0;k<6;k++){ const t=tol*(k<2?1.5:1); I=[]; let y=-1; for(const p of X){ if(p[4]===y) continue; const ex=A6[0]*p[0]+A6[1]*p[1]+A6[2]-p[2], ey=A6[3]*p[0]+A6[4]*p[1]+A6[5]-p[3]; if(ex*ex+ey*ey<t*t){ I.push(p); y=p[4]; } } if(I.length<8) return E1;
      const N=[0,0,0,0,0,0], u=[0,0,0], v=[0,0,0]; for(const p of I){ const x=p[0],z=p[1]; N[0]+=x*x; N[1]+=x*z; N[2]+=x; N[3]+=z*z; N[4]+=z; N[5]++; u[0]+=x*p[2]; u[1]+=z*p[2]; u[2]+=p[2]; v[0]+=x*p[3]; v[1]+=z*p[3]; v[2]+=p[3]; }
      const [a,b,c,d,e,f]=N, q0=d*f-e*e, q1=c*e-b*f, q2=b*e-c*d, D=a*q0+b*q1+c*q2; if(Math.abs(D)<1e-3) return E1; const L3=w=>[(q0*w[0]+q1*w[1]+q2*w[2])/D,(q1*w[0]+(a*f-c*c)*w[1]+(b*c-a*e)*w[2])/D,(q2*w[0]+(b*c-a*e)*w[1]+(a*d-b*b)*w[2])/D]; A6=[...L3(u),...L3(v)]; }
    return {x:A6[2]/W,y:A6[5]/W,s:A6[4],r:-A6[1],n:I.length,q:I.length/nP,b:A6[0],k:A6[3]}; }
  function weg(D,n,rund){ // D[i] = Schritt von Bild i zu Bild i+1 (null = unbekannt); rund: D[n-1] führt zurück zu Bild 0
    const K=['x','y','l','r'], O=Array.from({length:n},()=>({x:0,y:0,s:1,r:0})), d=D.map(m=>m&&{x:m.x,y:m.y,l:Math.log(m.s),r:m.r}), alle=rund&&n>=12&&d.length>=n&&d.every(Boolean), T=[];
    if(alle) T.push([0,n]); else for(let a=0;a<n;){ let b=a; while(b<n-1&&d[b]) b++; T.push([a,b+1]); a=b+1; } // ohne lückenlose Runde: jedes zusammenhängende Stück für sich
    for(const [a,b] of T){ const m=b-a; if(m<4) continue; for(const k of K){ const p=[0]; for(let i=1;i<m;i++) p.push(p[i-1]+d[a+i-1][k]); if(alle){ const f=p[m-1]+d[n-1][k]; for(let i=0;i<m;i++) p[i]-=f*i/m; }
      for(let i=0;i<m;i++){ let e; if(alle){ let s=0,w=0; for(let j=-7;j<=7;j++){ const q=Math.exp(-j*j/12.5); s+=q*p[((i+j)%m+m)%m]; w+=q; } e=p[i]-s/w; }
        else { let w=0,sx=0,sy=0,xx=0,xy=0; for(let j=Math.max(0,i-7);j<=Math.min(m-1,i+7);j++){ const u=j-i,q=Math.exp(-u*u/12.5); w+=q; sx+=q*u; sy+=q*p[j]; xx+=q*u*u; xy+=q*u*p[j]; } e=p[i]-(sy*xx-sx*xy)/(w*xx-sx*sx); } // Gerade durch die Nachbarn, sonst zieht es die Enden schief
        if(k==='l') O[a+i].s=Math.exp(e); else O[a+i][k]=e; } } }
    return O; }
  // Rundherum: Aus den Treffern über mehrere Bilder entsteht ein einfaches Raummodell des Hauses (Punkte + je Bild Lage, Größe, Neigung).
  // Damit lässt sich trennen, was vom Herumgehen kommt und was Wackeln ist. winkel in Grad je Bild, Ergebnis wie weg().
  async function runde(B,winkel,o){ o=o||{}; const n=B.length, W=B[0].W, f=o.f||1.35, T=[], ruh=o.pause||(()=>null), tick=o.stand||(()=>{});
    for(let i=0;i<n;i++){ const pts=punkte(B[i],o.feld||[.12,.15,.88,.9],o.n||120), Z=pts.map(q=>[[i,q[0]/W-.5,q[1]/W-.5]]);
      for(const [d,wt] of [[1,.16],[-1,.16],[2,.2],[-2,.2]]){ const j=((i+d)%n+n)%n; if(j===i||n<5) continue; const dw=Math.abs(((winkel[j]-winkel[i])%360+540)%360-180); if(dw>34) continue; const m=vergleich(B[i],pts,B[j],{weit:wt,tol:.016,sMax:1.3,rMax:.42,paare:.03}); if(m&&m.n>=14) for(const q of m.p) Z[q[0]].push([j,q[1],q[2]]); }
      for(const z of Z) if(z.length>=3) T.push({o:z,w:z.map(()=>1),X:[z[0][1],-z[0][2],0],v:z.map(()=>1)}); tick((i+1)/n); await ruh(); }
    if(T.length<n*8) return null;
    // Erster Durchgang: abwechselnd Punkte und Bildlagen bestimmen, Winkel fest
    const erst=(richt,el,N)=>{ const C=Array.from({length:n},()=>[1,0,0,0]), ce=Math.cos(el), se=Math.sin(el), cw=winkel.map(a=>Math.cos(a*richt*Math.PI/180)), sw=winkel.map(a=>Math.sin(a*richt*Math.PI/180)); for(const t of T){ t.X=[0,0,0]; t.w.fill(1); t.v.fill(1); } let mitte=0;
      const lage=(t,i)=>{ const [X,Y,Z]=t.X, zr=-X*sw[i]+Z*cw[i], xr=X*cw[i]+Z*sw[i]; return [xr,-(Y*ce-zr*se),1/(1-Math.max(-.6,Math.min(.6,(zr*ce+Y*se)/f)))]; };
      for(let k=0;k<N;k++){
        for(const t of T){ let A0=1e-4,A1=0,A2=0,A3=1e-4,A4=0,A5=1e-4,b0=0,b1=0,b2=0; for(let z=0;z<t.o.length;z++){ const q=t.o[z], i=q[0], c=C[i], d=c[0]*c[0]+c[1]*c[1], ux=q[1]-c[2], uy=q[2]-c[3], u=(c[0]*ux+c[1]*uy)/d/t.v[z], v=(-c[1]*ux+c[0]*uy)/d/t.v[z], w=t.w[z]*d*t.v[z]*t.v[z]; // Fehler im Bild gemessen, sonst schrumpft das Modell
            const g0=cw[i], g2=sw[i], h0=-sw[i]*se, h1=-ce, h2=cw[i]*se; A0+=w*(g0*g0+h0*h0); A1+=w*h0*h1; A2+=w*(g0*g2+h0*h2); A3+=w*h1*h1; A4+=w*h1*h2; A5+=w*(g2*g2+h2*h2); b0+=w*(g0*u+h0*v); b1+=w*h1*v; b2+=w*(g2*u+h2*v); }
          const q0=A3*A5-A4*A4, q1=A2*A4-A1*A5, q2=A1*A4-A2*A3, D=A0*q0+A1*q1+A2*q2; if(Math.abs(D)<1e-12) continue;
          t.X=[(q0*b0+q1*b1+q2*b2)/D,(q1*b0+(A0*A5-A2*A2)*b1+(A1*A2-A0*A4)*b2)/D,(q2*b0+(A1*A2-A0*A4)*b1+(A0*A3-A1*A1)*b2)/D]; }
        const S=Array.from({length:n},()=>[0,0,0,0,0,0,0,0]), P2=T.map(t=>t.o.map((q,z)=>{ const l=lage(t,q[0]); t.v[z]=l[2]; return [l[0]*l[2],l[1]*l[2]]; }));
        T.forEach((t,j)=>t.o.forEach((q,z)=>{ const w=t.w[z], s=S[q[0]], [u,v]=P2[j][z]; s[0]+=w; s[1]+=w*u; s[2]+=w*v; s[3]+=w*q[1]; s[4]+=w*q[2]; s[5]+=w*(u*u+v*v); s[6]+=w*(u*q[1]+v*q[2]); s[7]+=w*(u*q[2]-v*q[1]); }));
        S.forEach((s,i)=>{ if(s[0]<4) return; const mu=s[1]/s[0], mv=s[2]/s[0], mx=s[3]/s[0], my=s[4]/s[0], d=s[5]-s[0]*(mu*mu+mv*mv); if(d<1e-6) return; const a=(s[6]-s[0]*(mu*mx+mv*my))/d, b=(s[7]-s[0]*(mu*my-mv*mx))/d; C[i]=[a,b,mx-a*mu+b*mv,my-b*mu-a*mv]; });
        let g=0; for(const c of C) g+=Math.log(Math.hypot(c[0],c[1]))/n; g=Math.exp(-g); for(const c of C){ c[0]*=g; c[1]*=g; } for(const t of T) for(let r=0;r<3;r++) t.X[r]/=g;
        const E=[]; T.forEach((t,j)=>t.o.forEach((q,z)=>{ const c=C[q[0]], [u,v]=P2[j][z]; E.push(Math.hypot((c[0]*u-c[1]*v)/g+c[2]-q[1],(c[1]*u+c[0]*v)/g+c[3]-q[2])); })); mitte=E.slice().sort((x,y)=>x-y)[E.length>>1]; if(k>3){ const h=Math.max(.0025,3*mitte); let e=0; for(const t of T) for(let z=0;z<t.w.length;z++){ const r=E[e++]/h; t.w[z]=r<1?(1-r*r)*(1-r*r)+.01:.01; } } }
      return {C,mitte}; };
    const K=6, D6=n*K, fein=(richt,el,N,Cs)=>{ // je Bild: Größe·cos, Größe·sin, x, y, Winkel ums Haus, Blick von oben. Ausgleichsrechnung nach Gauß-Newton, die Punkte werden vorweg eliminiert.
      let C=winkel.map((a,i)=>[...Cs[i],a*richt*Math.PI/180,el]), mitte=1, mu=1e-4, gut=1e9, merk=null, fehl=0; const C0=winkel.map(a=>a*richt*Math.PI/180);
      const E=new Float64Array(T.reduce((s,t)=>s+t.o.length,0));
      const lage=(X,c)=>{ const cw=Math.cos(c[4]), sw=Math.sin(c[4]), ce=Math.cos(c[5]), se=Math.sin(c[5]), zr=-X[0]*sw+X[2]*cw, xr=X[0]*cw+X[2]*sw, z=1/(1-Math.max(-.6,Math.min(.6,(zr*ce+X[1]*se)/f))); return [xr*z,-(X[1]*ce-zr*se)*z,z,cw,sw,ce,se,xr,zr]; };
      for(let k=0;k<N;k++){ const H=new Float64Array(D6*D6), G=new Float64Array(D6), V=[]; let ie=0;
        for(const t of T){ const m=t.o.length, A=[0,0,0,0,0,0], b=[0,0,0], Wb=[];
          for(let z=0;z<m;z++){ const q=t.o[z], i=q[0], c=C[i], l=lage(t.X,c), u=l[0], v=l[1], vz=l[2], cw=l[3], sw=l[4], ce=l[5], se=l[6], a0=c[0], a1=c[1], e0=q[1]-(a0*u-a1*v+c[2]), e1=q[2]-(a1*u+a0*v+c[3]); E[ie]=Math.hypot(e0,e1); const w=t.w[z]; ie++;
            const pz=vz/f, pu=[cw*vz-u*pz*sw*ce,u*pz*se,sw*vz+u*pz*cw*ce], pv=[-sw*se*vz-v*pz*sw*ce,-ce*vz+v*pz*se,cw*se*vz+v*pz*cw*ce], J0=[a0*pu[0]-a1*pv[0],a0*pu[1]-a1*pv[1],a0*pu[2]-a1*pv[2]], J1=[a1*pu[0]+a0*pv[0],a1*pu[1]+a0*pv[1],a1*pu[2]+a0*pv[2]];
            const pd=-pz*ce*l[7], pe=pz*(t.X[1]*ce-l[8]*se), du=l[8]*vz+u*pd, dv=-l[7]*se*vz+v*pd, eu=u*pe, ev=(t.X[1]*se+l[8]*ce)*vz+v*pe, c0=[u,-v,1,0,a0*du-a1*dv,a0*eu-a1*ev], c1=[v,u,0,1,a1*du+a0*dv,a1*eu+a0*ev];
            A[0]+=w*(J0[0]*J0[0]+J1[0]*J1[0]); A[1]+=w*(J0[0]*J0[1]+J1[0]*J1[1]); A[2]+=w*(J0[0]*J0[2]+J1[0]*J1[2]); A[3]+=w*(J0[1]*J0[1]+J1[1]*J1[1]); A[4]+=w*(J0[1]*J0[2]+J1[1]*J1[2]); A[5]+=w*(J0[2]*J0[2]+J1[2]*J1[2]); for(let x=0;x<3;x++) b[x]+=w*(J0[x]*e0+J1[x]*e1);
            const B3=new Float64Array(K*3), o6=i*K; for(let x=0;x<K;x++){ G[o6+x]+=w*(c0[x]*e0+c1[x]*e1); for(let y=0;y<K;y++) H[(o6+x)*D6+o6+y]+=w*(c0[x]*c0[y]+c1[x]*c1[y]); for(let y=0;y<3;y++) B3[x*3+y]=w*(c0[x]*J0[y]+c1[x]*J1[y]); } Wb.push(B3); }
          const g=(A[0]+A[3]+A[5])*mu+1e-6, a=A[0]+g, d=A[3]+g, h=A[5]+g, bb=A[1], cc=A[2], ee=A[4], q0=d*h-ee*ee, q1=cc*ee-bb*h, q2=bb*ee-cc*d, D=a*q0+bb*q1+cc*q2, I=[q0/D,q1/D,q2/D,q1/D,(a*h-cc*cc)/D,(bb*cc-a*ee)/D,q2/D,(bb*cc-a*ee)/D,(a*d-bb*bb)/D]; V.push([I,b,Wb]);
          const Y=Wb.map(B3=>{ const y=new Float64Array(K*3); for(let x=0;x<K;x++) for(let r=0;r<3;r++) y[x*3+r]=B3[x*3]*I[r]+B3[x*3+1]*I[3+r]+B3[x*3+2]*I[6+r]; return y; });
          for(let z=0;z<m;z++){ const oz=t.o[z][0]*K, y=Y[z]; for(let x=0;x<K;x++) G[oz+x]-=y[x*3]*b[0]+y[x*3+1]*b[1]+y[x*3+2]*b[2]; for(let z2=0;z2<m;z2++){ const o2=t.o[z2][0]*K, B2=Wb[z2]; for(let x=0;x<K;x++) for(let r=0;r<K;r++) H[(oz+x)*D6+o2+r]-=y[x*3]*B2[r*3]+y[x*3+1]*B2[r*3+1]+y[x*3+2]*B2[r*3+2]; } } }
        const pw=T.length/n*2.2e-3; for(let i=0;i<n;i++){ const o=i*K; for(const [x,z] of [[4,C0[i]],[5,el]]){ H[(o+x)*D6+o+x]+=pw; G[o+x]+=pw*(z-C[i][x]); } for(let x=0;x<K;x++) H[(o+x)*D6+o+x]+=1e-4+mu*(x<4?1:.05); }
        let kost=0; { let e=0; const h=.004; for(const t of T) for(let z=0;z<t.w.length;z++){ const r=E[e++]/h; kost+=r*r/(1+r*r); } for(let i=0;i<n;i++) kost+=T.length/n*2.2e-3/(h*h)*((C[i][4]-C0[i])**2+(C[i][5]-el)**2); } if(kost>gut*1.0005){ C=merk[0]; T.forEach((t,j)=>{ t.X=merk[1][j]; }); mu=Math.min(10,mu*12); gut=1e9; if(++fehl>6) break; continue; } gut=kost; merk=[C.map(c=>c.slice()),T.map(t=>t.X.slice())]; mitte=Float64Array.from(E).sort()[E.length>>1];
        const x=loese(H,G,D6); if(!x) break; for(let i=0;i<n;i++) for(let r=0;r<K;r++) C[i][r]+=x[i*K+r];
        T.forEach((t,j)=>{ const [I,b,Wb]=V[j], r=[b[0],b[1],b[2]]; Wb.forEach((B3,z)=>{ const o=t.o[z][0]*K; for(let u=0;u<K;u++) for(let v=0;v<3;v++) r[v]-=B3[u*3+v]*x[o+u]; }); for(let v=0;v<3;v++) t.X[v]+=I[v*3]*r[0]+I[v*3+1]*r[1]+I[v*3+2]*r[2]; });
        mitte=Float64Array.from(E).sort()[E.length>>1]; if(k>0){ const h=Math.max(.0025,3*mitte); let e=0; for(const t of T) for(let z=0;z<t.w.length;z++){ const r=E[e++]/h; t.w[z]=r<1?(1-r*r)*(1-r*r)+.01:.01; } } mu=Math.max(1e-7,mu*.3); }
      return {C:merk?merk[0]:C,mitte}; };
    let best=null; for(const richt of [1,-1]) for(const el of [15,25,35,48]){ const r=erst(richt,el*Math.PI/180,12); if(!best||r.mitte<best.mitte) best={mitte:r.mitte,richt,el}; await ruh(); }
    const a=erst(best.richt,best.el*Math.PI/180,60); await ruh(); const {C,mitte}=fein(best.richt,best.el*Math.PI/180,o.runden==null?14:o.runden,a.C); const md=k=>{ const L=T.map(t=>t.X[k]).sort((x,y)=>x-y), q=z=>L[Math.floor(z*(L.length-1))]; return (q(.08)+q(.92))/2; }, m=[md(0),md(1),md(2)]; // Mitte des Hauses
    const lage=C.map(c=>{ const cw=Math.cos(c[4]), sw=Math.sin(c[4]), ce=Math.cos(c[5]), se=Math.sin(c[5]), zr=-m[0]*sw+m[2]*cw, xr=m[0]*cw+m[2]*sw, z=1/(1-(zr*ce+m[1]*se)/f), u=xr*z, v=-(m[1]*ce-zr*se)*z; return {x:c[0]*u-c[1]*v+c[2],y:c[1]*u+c[0]*v+c[3],s:Math.hypot(c[0],c[1])*z,r:Math.atan2(c[1],c[0])}; });
    return {lage,mitte,spuren:T.length,C}; }
  // Ausschnitt je Bild, F = Anteil des Bilds, den der Rahmen zeigt. Ziel: Haus fest an einer Stelle, gerade, gleich groß. Reicht die Reserve nicht, folgt der Ausschnitt den langsamen Bewegungen und gleicht nur das Wackeln aus.
  function ausschnitt(lage,winkel,F){ const n=lage.length, K=['x','y','l','r'], L=lage.map(o=>({x:o.x,y:o.y,l:Math.log(o.s),r:o.r})), fest={}, weg2=(a,b)=>Math.abs(((a-b)%360+540)%360-180);
    for(const k of K){ const v=L.map(o=>o[k]).sort((a,b)=>a-b); fest[k]=k==='r'?0:(v[Math.floor(n*.1)]+v[Math.ceil((n-1)*.9)])/2; }
    const sanft=L.map((_,i)=>{ const o={}; for(const k of K){ let w=0,sx=0,sy=0,xx=0,xy=0; L.forEach((p,j)=>{ let d=((winkel[j]-winkel[i])%360+540)%360-180; if(weg2(winkel[j],winkel[i])>75) return; d/=10; const q=Math.exp(-d*d/12.5); w+=q; sx+=q*d; sy+=q*p[k]; xx+=q*d*d; xy+=q*d*p[k]; }); const D=w*xx-sx*sx; o[k]=D>1e-6?(sy*xx-sx*xy)/D:L[i][k]; } return o; });
    const plan=(i,a,q)=>{ const o=L[i], z={}; for(const k of K) z[k]=o[k]+q*(sanft[i][k]+a*(fest[k]-sanft[i][k])-o[k]); const s=Math.exp(o.l-z.l), r=o.r-z.r; return {a:s*Math.cos(r),b:s*Math.sin(r),x:o.x-s*(Math.cos(r)*z.x-Math.sin(r)*z.y),y:o.y-s*(Math.sin(r)*z.x+Math.cos(r)*z.y)}; };
    const drin=t=>[[-1,-1],[1,-1],[1,1],[-1,1]].every(([u,v])=>{ u*=F/2; v*=F/2; return Math.abs(t.a*u-t.b*v+t.x)<=.5&&Math.abs(t.b*u+t.a*v+t.y)<=.5; });
    let a=1; while(a>0&&!L.every((_,i)=>drin(plan(i,a,1)))) a=Math.max(0,a-.05); return {fest:a,t:L.map((_,i)=>{ let q=1; while(q>0&&!drin(plan(i,a,q))) q=Math.max(0,q-.05); return q>0?plan(i,a,q):{a:1,b:0,x:0,y:0}; })}; }
  function loese(H,G,m){ // Cholesky
    for(let i=0;i<m;i++){ for(let j=0;j<=i;j++){ let s=H[i*m+j]; for(let k=0;k<j;k++) s-=H[i*m+k]*H[j*m+k]; if(i===j){ if(!(s>0)) return null; H[i*m+i]=Math.sqrt(s); } else H[i*m+j]=s/H[j*m+j]; } }
    const y=new Float64Array(m); for(let i=0;i<m;i++){ let s=G[i]; for(let k=0;k<i;k++) s-=H[i*m+k]*y[k]; y[i]=s/H[i*m+i]; } for(let i=m-1;i>=0;i--){ let s=y[i]; for(let k=i+1;k<m;k++) s-=H[k*m+i]*y[k]; y[i]=s/H[i*m+i]; } return y; }
  const api={runde,ausschnitt,bild,punkte,vergleich,weg}; if(typeof module!=='undefined'&&module.exports) module.exports=api; else window.AKRuhig=api;
})();
