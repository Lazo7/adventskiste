/* Adventskiste 3.22: 3D-Ansicht zum Drehen und Zoomen.
   Blick3D  Gesten auf einer Fläche (ein Finger dreht, zwei Finger zoomen, Doppeltippen rein und raus) → {yaw,pitch,zoom}
   Haus3D   zeichnet modelle/haus/haus3d.bin (erzeugt von tools/haus/haus_app.py): jede Teilesorte einmal im Speicher, Stockwerke einzeln abnehmbar.
            Gezeichnet wird nur, wenn sich etwas bewegt; beim Schließen wird der Grafikspeicher freigegeben. */
(function (G) {
'use strict';
const klemm = (v, a, b) => Math.max(a, Math.min(b, v)), glatt = t => t * t * (3 - 2 * t);

/* ---------- Gesten ---------- */
G.Blick3D = function (el, o) { /* o: {yaw,pitch,zoom,min,max,tief,hoch,ruhig}, onBlick(b), onTipp() */
  const s = { yaw: o.yaw, pitch: o.pitch, zoom: 1 }, start = { yaw: o.yaw, pitch: o.pitch }, F = new Map(); let v = 0, vp = 0, raf = 0, last = 0, d0 = 0, z0 = 1, weg = 0, tippT = 0, tippX = 0, tippY = 0, warte = 0, zwei = false;
  const min = o.min || .7, max = o.max || 3.5, tief = o.tief === undefined ? .06 : o.tief, hoch = o.hoch || 1.45;
  const zeig = () => o.onBlick(s), stop = () => { cancelAnimationFrame(raf); raf = 0; };
  const auslauf = () => { stop(); if (o.ruhig || Math.abs(v) + Math.abs(vp) < .0004) return; let t = performance.now(); const f = n => { const dt = Math.min(40, n - t); t = n; s.yaw += v * dt; s.pitch = klemm(s.pitch + vp * dt, tief, hoch); const k = Math.pow(.994, dt); v *= k; vp *= k; zeig(); if (Math.abs(v) + Math.abs(vp) > .00006) raf = requestAnimationFrame(f); }; raf = requestAnimationFrame(f); };
  const hin = (ziel, ms) => { stop(); const a = { ...s }, t0 = performance.now(); if (o.ruhig) { Object.assign(s, ziel); zeig(); return; } const f = n => { const t = klemm((n - t0) / ms, 0, 1), e = glatt(t); for (const k in ziel) s[k] = a[k] + (ziel[k] - a[k]) * e; zeig(); if (t < 1) raf = requestAnimationFrame(f); }; raf = requestAnimationFrame(f); };
  const abst = () => { const [a, b] = [...F.values()]; return Math.hypot(a.x - b.x, a.y - b.y) || 1; };
  const an = e => { if (e.button) return; try { el.setPointerCapture(e.pointerId); } catch (x) {} stop(); F.set(e.pointerId, { x: e.clientX, y: e.clientY }); if (F.size === 1) { weg = 0; zwei = false; v = vp = 0; last = performance.now(); } if (F.size === 2) { d0 = abst(); z0 = s.zoom; zwei = true; } };
  const zieh = e => { const p = F.get(e.pointerId); if (!p) return; const dx = e.clientX - p.x, dy = e.clientY - p.y; p.x = e.clientX; p.y = e.clientY; weg += Math.abs(dx) + Math.abs(dy);
    if (F.size === 2) { s.zoom = klemm(z0 * abst() / d0, min, max); zeig(); return; } if (F.size !== 1 || zwei) return;
    const n = performance.now(), dt = Math.max(4, n - last), k = 2.6 / Math.min(el.clientWidth || 400, 700) / Math.sqrt(s.zoom); last = n; s.yaw -= dx * k; s.pitch = klemm(s.pitch + dy * k * .8, tief, hoch); v = v * .6 - dx * k / dt * .4; vp = vp * .6 + dy * k * .8 / dt * .4; zeig(); };
  const ab = e => { if (!F.delete(e.pointerId) || F.size) return; if (weg < 8 && !zwei && e.type === 'pointerup') { const n = performance.now(); clearTimeout(warte);
      if (n - tippT < 320 && Math.hypot(e.clientX - tippX, e.clientY - tippY) < 40) { tippT = 0; hin(s.zoom > 1.15 ? { zoom: 1 } : { zoom: 2 }, 260); } else { tippT = n; tippX = e.clientX; tippY = e.clientY; if (o.onTipp) { if (o.sofort && o.sofort()) { tippT = 0; o.onTipp(); } else warte = setTimeout(o.onTipp, 330); } } return; }
    if (performance.now() - last > 80) v = vp = 0; if (!zwei) auslauf(); };
  const rad = e => { e.preventDefault(); stop(); s.zoom = klemm(s.zoom * Math.exp(-e.deltaY * .0015), min, max); zeig(); };
  const taste = e => { const k = { ArrowLeft: ['yaw', .16], ArrowRight: ['yaw', -.16], ArrowUp: ['pitch', .1], ArrowDown: ['pitch', -.1] }[e.key]; if (k) { e.preventDefault(); stop(); s[k[0]] += k[1]; s.pitch = klemm(s.pitch, tief, hoch); zeig(); } else if (e.key === '+' || e.key === '-') { s.zoom = klemm(s.zoom * (e.key === '+' ? 1.2 : 1 / 1.2), min, max); zeig(); } };
  const L = [['pointerdown', an], ['pointermove', zieh], ['pointerup', ab], ['pointercancel', ab], ['wheel', rad], ['keydown', taste]]; L.forEach(([n, f]) => el.addEventListener(n, f, { passive: false })); zeig();
  return { s, zurueck() { hin({ yaw: start.yaw + Math.round((s.yaw - start.yaw) / (2 * Math.PI)) * 2 * Math.PI, pitch: start.pitch, zoom: 1 }, 420); }, setz(b) { Object.assign(start, b); Object.assign(s, b, { zoom: 1 }); stop(); zeig(); }, ende() { stop(); clearTimeout(warte); L.forEach(([n, f]) => el.removeEventListener(n, f)); } };
};

/* ---------- Haus ---------- */
const N = 4; /* Stufen: 0 ganzes Haus, 1 Dachboden, 2 Obergeschoss, 3 Erdgeschoss, 4 Keller */
G.Haus3D = { offen: null, async oeffnen(cv, url, o) { /* o: {three, ruhig, onZeit} */
  if (this.offen) this.zu(); const ich = this.offen = { zu: false };
  const [T, buf] = await Promise.all([import(o.three), fetch(url).then(r => { if (!r.ok) throw new Error('Datei ' + r.status); return r.arrayBuffer(); })]); if (ich.zu) return null;
  const dv = new DataView(buf); if (dv.getUint32(0) !== 0x48415553) throw new Error('Format'); const hl = dv.getUint32(4, true), H = JSON.parse(new TextDecoder().decode(new Uint8Array(buf, 8, hl))), B = 8 + hl;
  const gl = cv.getContext('webgl2', { alpha: true, antialias: true, powerPreference: 'high-performance' }); if (!gl) throw new Error('WebGL 2');
  const R = new T.WebGLRenderer({ canvas: cv, context: gl, alpha: true, antialias: true }); R.setClearColor(0, 0); R.outputColorSpace = T.SRGBColorSpace; R.toneMapping = T.NeutralToneMapping; R.shadowMap.enabled = true; R.shadowMap.type = T.PCFSoftShadowMap; R.shadowMap.autoUpdate = false; R.shadowMap.needsUpdate = true;
  const S = new T.Scene(), cam = new T.PerspectiveCamera(24, 1, 100, 30000);
  /* Licht: Himmel als Spiegelung, eine Sonne mit Schatten (steht zum Haus fest), ein Aufheller an der Kamera */
  { const st = new T.Scene(), ku = new T.SphereGeometry(5, 24, 12), fa = []; for (let i = 0; i < ku.attributes.position.count; i++) { const h = klemm(ku.attributes.position.getY(i) / 10 + .5, 0, 1); fa.push(.5 + .42 * h, .52 + .44 * h, .5 + .55 * h); } ku.setAttribute('color', new T.Float32BufferAttribute(fa, 3)); st.add(new T.Mesh(ku, new T.MeshBasicMaterial({ vertexColors: true, side: T.BackSide }))); const pm = new T.PMREMGenerator(R); S.environment = pm.fromScene(st, .02).texture; S.environmentIntensity = .75; pm.dispose(); }
  S.add(new T.HemisphereLight(0xffffff, 0x9aa3b0, .55)); const sonne = new T.DirectionalLight(0xfff4e6, 1.75), kopf = new T.DirectionalLight(0xffffff, .55); sonne.castShadow = true; sonne.shadow.mapSize.set(2048, 2048); Object.assign(sonne.shadow.camera, { left: -1000, right: 1000, top: 1000, bottom: -1000, near: 10, far: 6000 }); sonne.shadow.bias = -.0012; sonne.shadow.normalBias = 1.6; sonne.shadow.radius = 3;
  sonne.target.position.set(780, 200, 800); sonne.position.set(960, 2200, 2630); S.add(sonne, sonne.target, kopf, kopf.target);
  const boden = new T.Mesh(new T.PlaneGeometry(6000, 6000).rotateX(-Math.PI / 2), new T.ShadowMaterial({ opacity: .32 })); boden.position.set(760, -1, 700); boden.receiveShadow = true; S.add(boden);
  const W = new T.Group(); W.rotation.x = Math.PI; S.add(W); /* LDraw: y nach unten, z nach hinten */
  const mat = (glas, fest) => { const m = new T.MeshStandardMaterial({ roughness: glas ? .2 : .42, transparent: glas, opacity: glas ? .42 : 1, depthWrite: !glas });
    m.onBeforeCompile = s => { s.vertexShader = 'attribute float weg; varying float vWeg;' + (fest ? 'attribute vec4 farbe;' : '') + '\n' + s.vertexShader.replace('#include <color_vertex>', 'vWeg = weg; vColor = instanceColor;' + (fest ? ' vColor = mix(vColor, mix(farbe.rgb / 12.92, pow((farbe.rgb + .055) / 1.055, vec3(2.4)), step(.04045, farbe.rgb)), farbe.a);' : ''));
      s.fragmentShader = 'varying float vWeg;\n' + s.fragmentShader.replace('void main() {', 'void main() { if (vWeg > .35 && (vWeg - .35) / .65 > fract(52.9829189 * fract(dot(floor(gl_FragCoord.xy), vec2(.06711056, .00583715))))) discard;'); }; m.customProgramCacheKey = () => 'h' + glas + fest; return m; };
  const M = [[mat(false, false), mat(false, true)], [mat(true, false), mat(true, true)]], F = H.farben.map(c => new T.Color().setRGB(c[0] / 255, c[1] / 255, c[2] / 255, T.SRGBColorSpace)), rnd = i => { const s = Math.sin(i * 12.9898) * 43758.5453; return s - Math.floor(s); }, netze = [];
  for (const t of H.typen) { const g = new T.BufferGeometry(), st = (A, off, n, k, norm) => new T.InterleavedBufferAttribute(new T.InterleavedBuffer(new A(buf, B + off, n * 4), 4), k, 0, norm);
    g.setAttribute('position', st(Int16Array, t.p, t.v, 3, false)); g.setAttribute('normal', st(Int8Array, t.n, t.v, 3, true)); if (t.f >= 0) g.setAttribute('farbe', new T.BufferAttribute(new Uint8Array(buf, B + t.f, t.v * 4), 4, true));
    g.setIndex(new T.BufferAttribute(t.v > 65535 ? new Uint32Array(buf, B + t.x, t.i) : new Uint16Array(buf, B + t.x, t.i), 1));
    const m = new Float32Array(buf, B + t.m, t.z * 12), s = new Uint8Array(buf, B + t.s, t.z * 4);
    [[0, t.d], [t.d, t.z]].forEach(([a, e], glas) => { const n = e - a; if (!n) return; const q = glas && a ? g.clone() : g, I = new T.InstancedMesh(q, M[glas][t.f >= 0 ? 1 : 0], n), A = I.instanceMatrix.array, w = new Float32Array(n), gr = [], z = [], y = []; I.instanceColor = new T.InstancedBufferAttribute(new Float32Array(n * 3), 3);
      for (let i = 0; i < n; i++) { const k = (a + i) * 12, o4 = i * 16; for (let c = 0; c < 3; c++) for (let r = 0; r < 3; r++) A[o4 + c * 4 + r] = m[k + c * 3 + r] / H.k; A[o4 + 12] = m[k + 9]; A[o4 + 13] = m[k + 10]; A[o4 + 14] = m[k + 11]; A[o4 + 15] = 1; const j = (a + i) * 4, nr = s[j + 2] + s[j + 3] * 256; F[s[j]].toArray(I.instanceColor.array, i * 3); gr.push(s[j + 1]); z.push(rnd(nr)); y.push(m[k + 9], m[k + 10], m[k + 11]); }
      q.setAttribute('weg', new T.InstancedBufferAttribute(w, 1)); I.frustumCulled = false; I.castShadow = !glas; I.receiveShadow = !glas; I.instanceMatrix.setUsage(T.DynamicDrawUsage); W.add(I); netze.push({ I, w, gr, z, y, n, max: Math.max(...gr) }); }); }
  /* Stufe s (0 bis 4, auch dazwischen): Steine der Gruppe g gehen zwischen 4-g und 5-g, jeder etwas versetzt */
  let ist = -1, soll = 0, dirty = true, raf = 0, fertig = false, blick = { yaw: .49, pitch: .7, zoom: 1 }, rahmen = null, w = 0, h = 0, stufeQ = 0, traege = 0, zuletzt = 0, bewegt = 0, scharf = false, schattenN = 0;
  const setz = s => { for (const x of netze) { if (!x.max) continue; const unten = N - x.max; if (ist >= 0 && s <= unten && ist <= unten) continue; const A = x.I.instanceMatrix.array; let c = 0;
      for (let i = 0; i < x.n; i++) { const g = x.gr[i]; let t = g ? klemm((s - (N - g)) * 1.6 - x.z[i] * .6, 0, 1) : 0; if (o.ruhig) t = t > .5 ? 1 : 0; const e = glatt(t); A[i * 16 + 12] = x.y[i * 3] + e * (x.z[i] - .5) * 90; A[i * 16 + 13] = x.y[i * 3 + 1] - e * (260 + 120 * x.z[i]); A[i * 16 + 14] = x.y[i * 3 + 2] + e * (x.z[i] - .5) * 60; x.w[i] = t; if (t < 1) c = i + 1; }
      x.I.count = c; x.I.visible = c > 0; x.I.instanceMatrix.needsUpdate = true; x.I.geometry.attributes.weg.needsUpdate = true; } ist = s; };
  const stellen = () => { const r = rahmen || { x: 0, y: 0, w, h }, fv = 24 * Math.PI / 360, rad = 640; /* so passt Haus samt Garten in den freien Raum */ const d = Math.max(rad / (Math.tan(fv) * r.w / h), rad * .84 / (Math.tan(fv) * r.h / h)) / blick.zoom, z = new T.Vector3(780, 215 - 40 * ist, 880), cp = Math.cos(blick.pitch);
    cam.position.set(z.x + d * Math.sin(blick.yaw) * cp, z.y + d * Math.sin(blick.pitch), z.z + d * Math.cos(blick.yaw) * cp); cam.lookAt(z); cam.near = Math.max(20, d - 2500); cam.far = d + 3500; cam.aspect = w / h; cam.setViewOffset(w, h, w / 2 - (r.x + r.w / 2), h / 2 - (r.y + r.h / 2), w, h); kopf.position.copy(cam.position); kopf.target.position.copy(z); kopf.target.updateMatrixWorld(); };
  const DPR = [Math.min(G.devicePixelRatio || 1, 2), 1.4, 1], groesse = () => { w = cv.clientWidth; h = cv.clientHeight; if (w && h) { R.setPixelRatio(scharf ? DPR[0] : Math.min(DPR[0], DPR[stufeQ])); R.setSize(w, h, false); } };
  const bild = t => { raf = 0; if (ich.zu) return; const dt = klemm(t - zuletzt, 1, 60), lief = t - zuletzt < 100; zuletzt = t;
    if (Math.abs(soll - ist) > .0005) { const v = o.ruhig ? 1 : klemm(dt / 1000 * 1.9, 0, 1); setz(Math.abs(soll - ist) <= v ? soll : ist + Math.sign(soll - ist) * v); dirty = true; if (!(schattenN++ % 3) || ist === soll) R.shadowMap.needsUpdate = true; }
    if (dirty) { dirty = false; bewegt = t; if (lief) { traege = traege * .85 + dt * .15; if (traege > 30 && stufeQ < 2) { stufeQ++; traege = 16; if (!scharf) groesse(); } } if (scharf && stufeQ) { scharf = false; groesse(); } stellen(); R.render(S, cam); if (!fertig) { fertig = true; } }
    else if (!scharf && stufeQ && t - bewegt > 160) { scharf = true; groesse(); stellen(); R.render(S, cam); }
    if (dirty || ist !== soll || t - bewegt < 220) los(); };
  const los = () => { if (!raf && !ich.zu && !ich.pause) raf = requestAnimationFrame(bild); };
  setz(0); groesse(); const ro = new ResizeObserver(() => { groesse(); dirty = true; los(); }); ro.observe(cv);
  Object.assign(ich, { blick(b) { blick = b; dirty = true; los(); }, stufe(s, sofort) { soll = klemm(s, 0, N); if (sofort) { setz(soll); R.shadowMap.needsUpdate = true; dirty = true; } los(); }, rahmen(r) { rahmen = r; dirty = true; los(); }, halt(p) { ich.pause = p; if (p) { cancelAnimationFrame(raf); raf = 0; } else { dirty = true; los(); } },
    foto() { stellen(); R.render(S, cam); return cv; },
    stand() { return { ist, soll, stufeQ, dreiecke: R.info.render.triangles, aufrufe: R.info.render.calls }; },
    raeum() { ich.zu = true; cancelAnimationFrame(raf); ro.disconnect(); netze.forEach(x => { x.I.geometry.dispose(); x.I.dispose(); }); M.flat().forEach(m => m.dispose()); boden.geometry.dispose(); S.environment.dispose(); R.dispose(); try { R.forceContextLoss(); } catch (e) {} } }); los(); return ich; },
  zu() { const i = this.offen; this.offen = null; if (!i) return; if (i.raeum) i.raeum(); else i.zu = true; } };
})(window);
