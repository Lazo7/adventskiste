/* ==========================================================================
 * Adventskiste 3D-Schneemann (modelle/schneemann/snowman3d.js)
 * Eigenstaendiges WebGL2 / three.js Modul fuer window.SM3D
 * Lizenz Code: Projekt-Lizenz | three.js: MIT | LDraw Teile-Specs: CC BY 4.0
 * Keine externen Server/CDNs zur Laufzeit (100% offline-faehig).
 * ========================================================================== */
(function (global) {
  'use strict';

  /* --- Konstanten: LDraw -> mm -> Meter (Three.js Welt in Metern, 1 LDU = 0.0004 m) --- */
  const LDU = 0.0004;
  const LID_W_MM = 295.0;   /* Echtes Aussenmass Deckel Breite: 29,5 cm */
  const LID_H_MM = 385.0;   /* Echtes Aussenmass Deckel Hoehe:  38,5 cm */
  const TEX_W = 900.0;
  const TEX_H = 1210.0;
  const SX_MM = LID_W_MM / TEX_W; /* ~0.32778 mm/px quer */
  const SY_MM = LID_H_MM / TEX_H; /* ~0.31818 mm/px hoch */

  /* LDConfig Farben (abgeglichen mit Deckelfotos) */
  const COLOR_HEX = {
    15:  0xEDF1F8, /* Weiss */
    27:  0x8DBB2A, /* Hellgruen (Lime) */
    85:  0x4B2391, /* Dunkellila */
    29:  0xF77FA8, /* Rosa (Bright Pink) */
    25:  0xE96A14, /* Orange */
    4:   0xC4161C, /* Rot */
    2:   0x00852B, /* Gruen */
    288: 0x184632, /* Dunkelgruen */
    0:   0x1E262E, /* Schwarz (leicht aufgehellt fuer Kunststoff-Glanz) */
    70:  0x5F3109, /* Rotbraun */
    10:  0x4FB548, /* Leuchtendes Gruen */
    323: 0xA8D8EC, /* Eis */
    14:  0xF6C343,
    320: 0x8E2A24,
    1014: 0xFFD070, /* Licht */
    71:  0x9BA2A8, /* Hellblaugrau */
    72:  0x646464  /* Dunkelblaugrau */
  };

  /* Teile-Metadaten: [sx, sy, sz, shapeType, studCoords] (Masse in LDU, lokaler Ursprung = Oberkante Mitte, +Y abwaerts)
   * shapeType: 0=box, 1=cyl, 2=cone, 3=slope30, 4=curved2x1, 5=quarterTile, 6=corner2x2, 7=bar, 8=leaf, 9=ballPlate, 10=socketPlate, 11=clipPlate, 12=hinge, 13=turntableTop */
  const PART_SPEC = {
    /* Platten, Steine, Fliesen: [Breite, Hoehe, Tiefe, Form, Noppen] */
    '3024':[20,8,20,'box','grid:1x1'],'3023':[40,8,20,'box','grid:2x1'],'3623':[60,8,20,'box','grid:3x1'],'3710':[80,8,20,'box','grid:4x1'],'3666':[120,8,20,'box','grid:6x1'],
    '3022':[40,8,40,'box','grid:2x2'],'3021':[60,8,40,'box','grid:3x2'],'3020':[80,8,40,'box','grid:4x2'],'3795':[120,8,40,'box','grid:6x2'],'3031':[80,8,80,'box','grid:4x4'],'3032':[120,8,80,'box','grid:6x4'],
    '3001':[80,24,40,'box','grid:4x2'],'2456':[120,24,40,'box','grid:6x2'],'3003':[40,24,40,'box','grid:2x2'],
    '3070b':[20,8,20,'box','none'],'3069b':[40,8,20,'box','none'],'63864':[60,8,20,'box','none'],'2431':[80,8,20,'box','none'],'3068b':[40,8,40,'box','none'],'26603':[60,8,40,'box','none'],'87079':[80,8,40,'box','none'],
    '54200':[20,16,20,'keil','none'],'15068':[40,16,40,'woelbung','none'],'25269':[20,8,20,'viertel','none'],
    '3958':[120,8,120,'box','grid:6x6'],'3035':[160,8,80,'box','grid:8x4'],'3036':[160,8,120,'box','grid:8x6'],'41539':[160,8,160,'box','grid:8x8'],'92438':[320,8,160,'box','grid:16x8'],'91405':[320,8,320,'box','grid:16x16'],
    '69729':[120,8,40,'box','none'],'1751':[80,8,80,'box','none'],'10202':[120,8,120,'box','none'],
    '3005':[20,24,20,'box','grid:1x1'],'3004':[40,24,20,'box','grid:2x1'],'3622':[60,24,20,'box','grid:3x1'],'3010':[80,24,20,'box','grid:4x1'],'3009':[120,24,20,'box','grid:6x1'],
    '3037':[80,24,40,'dach','none'],
    /* rund */
    '4073':[20,8,20,'zyl','center1'],'98138':[20,8,20,'zyl','none'],'14769':[40,8,40,'zyl','none'],'4032':[40,8,40,'zyl','grid:2x2'],'60474':[80,8,80,'zyl','none'],'74611':[160,8,160,'hohl','ring'],
    '3062b':[20,24,20,'zyl','none'],'3941':[40,24,40,'zyl','grid:2x2'],'87081':[80,24,80,'zyl','none'],'4589b':[20,24,20,'kegel','none'],
    '30374':[8,80,8,'zyl','none'],'87994':[8,60,8,'zyl','none'],'48729b':[7,28,7,'zyl','none'],
    '48092':[160,24,160,'bogen','none'],'27507':[160,8,160,'bogen','none'],
    '1746':[80,8,40,'halb','none'],'1748':[40,8,20,'halb','none'],'schlauch':[80,6,40,'schlauch','none'],
    '44375':[120,16,120,'schirm','none'],'3960':[80,14,80,'schirm','none'],'43898':[60,12,60,'schirm','none'],'4740':[40,10,40,'schirm','none'],'3960i':[80,8,80,'schale','none'],
    'blatt':[44,4,28,'blatt','none'],'beere':[15,15,15,'kugel','none'],'glanz':[5,1,5,'zyl','none']
  };

  /* Eingebettetes, verifiziertes 348-Steine-Modell (exakt identisch zu schneemann.ldr)
   * Format: [part, color, x, y, z, [m0..m8], groupId, step]
   * Gruppen: 0=base, 1=tree, 2=belly, 3=torso, 4=neck_yaw, 5=head, 6=mouth, 7=hat, 8=arm_L, 9=arm_R */
  /* Bauplan kommt aus modelle/schneemann/schneemann_modell.js (window.SM3D_MODELL), damit das Modell ohne Codeaenderung getauscht werden kann */
  const MODELL = global.SM3D_MODELL || {};
  const MODEL_DATA = MODELL.teile || [];

  /* Fallback-Texte falls modelle/schneemann/ton/ton.json nicht erreichbar */
  const DEFAULT_TON = {
    full: [
      { datei: 'voll_1.m4a', text: 'Heute ist was drin! Schau in die Kiste!' },
      { datei: 'voll_2.m4a', text: 'Juhu! Heute wartet ein neuer Beutel auf euch!' }
    ],
    empty: [
      { datei: 'leer_1.m4a', text: 'Heute ist die Kiste leer … Morgen wieder!' },
      { datei: 'leer_2.m4a', text: 'Hier war heute schon jemand … Ich mache ein Nickerchen bis morgen.' }
    ],
    unpacked: [
      { datei: 'ungepackt_1.m4a', text: 'Die Kiste ist noch nicht gepackt. Gleich geht\'s los!' },
      { datei: 'ungepackt_2.m4a', text: 'Psst, die Wichtel packen noch. Schaut gleich noch mal vorbei!' }
    ],
    tag24: [
      { nr: 1, datei: 'tag24_1.m4a', text: 'Frohe Weihnachten, du widerliches Stinktier!' },
      { nr: 2, datei: 'tag24_2.m4a', text: 'Das ist mein Haus und ich werde es verteidigen!' },
      { nr: 3, datei: 'tag24_3.m4a', text: 'Frohe Weihnachten! Und zur Belohnung gibt es Mikrowellen-Makkaroni!' },
      { nr: 4, datei: 'tag24_4.m4a', text: 'Frohe Weihnachten! Heute baut ihr das Finale!' }
    ],
    klick: ''
  };

  /* Drehpunkte in LDraw-Koordinaten (exakt aus verify_schneemann.py) */
  const PIVOTS_LDU = MODELL.drehpunkte || {};
  const BIEG = MODELL.biegung || { von: -120, bis: -216, schulter: -172 };
  const BLASE = MODELL.blase || [42, -370, 0];

  /* Hilfsfunktionen */
  function clamp(v, lo, hi) { return v < lo ? lo : (v > hi ? hi : v); }
  function lerp(a, b, t) { return a + (b - a) * t; }
  function easeOutBack(t) {
    const c1 = 1.65, c3 = c1 + 1;
    return 1 + c3 * Math.pow(t - 1, 3) + c1 * Math.pow(t - 1, 2);
  }
  function easeInOut(t) { return t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2; }

  /* WebGL 2 Pruefung */
  function hasWebGL2() {
    try {
      const c = document.createElement('canvas');
      return !!(global.WebGL2RenderingContext && c.getContext('webgl2'));
    } catch (e) { return false; }
  }

  /* LDraw (x, -y_up, -z_front) -> Three.js (x_right, +y_up, +z_front_towards_viewer)
   * LDraw: +X rechts, -Y oben, -Z vorne (Richtung Kinder/untere Deckelkante)
   * Three: +X rechts, +Y oben, +Z vorne (Richtung Kinder/untere Deckelkante)
   * Transformation: x' = +x*LDU, y' = -y*LDU, z' = -z*LDU (Determinante = +1, echte Rotation!) */
  function lduToThreePt(x, y, z) { return [x * LDU, -y * LDU, -z * LDU]; }

  /* Konvertiert eine LDraw 3x3-Rotationsmatrix M in Three.js Koordinaten (C * M * C^-1 mit C = diag(1,-1,-1)) */
  function lduMatToThree(m) {
    return [
       m[0], -m[1], -m[2],
      -m[3],  m[4],  m[5],
      -m[6],  m[7],  m[8]
    ];
  }

  /* --------------------------------------------------------------------------
   * Modul-Zustand
   * -------------------------------------------------------------------------- */
  let THREE = null;
  let renderer = null, scene = null, camera = null;
  let glCanvas = null, hudCanvas = null, hudCtx = null;
  let hemiLight = null, dirLight = null, fillLight = null, shadowPlane = null;
  let rootGroup = null, pivotVisGroup = null;
  let dustSystem = null;

  /* Konfigurierbare Optionen */
  const cfg = {
    tonBase: 'modelle/schneemann/ton/',
    threeUrl: 'lib/three.module.min.js',
    lidAnchorTex: [450, 560], /* Mitte oberhalb des QR-Aufklebers in 900x1210 TEX */
    mountEl: null,
    useOrbitFallback: false
  };

  /* InstancedMesh-Pools (ca. 14 Draw-Calls insgesamt!) */
  let shapePools = [];       /* [{ mesh, entries: [...] }] */
  let studPools = [], ruhe = false;       /* Ein einziges InstancedMesh fuer alle glatten Noppen! */
  let studEntries = [];      /* [{ brickIdx, localMat }] */
  let brickRecords = [];     /* 348 Steine mit Basis-Matrix, Gruppe, Step, Fallzeit */
  let activeMaterials = [];  /* Fuer X-Ray-Modus */

  /* Animations- und Audio-Status */
  const state = {
    available: false,
    initialized: false,
    running: false,
    rafId: 0,
    lastFrameMs: 0,
    phase: 'idle',    /* idle | build | anim */
    mood: 'full',     /* full | empty | unpacked */
    day: 1,
    eveLine: 1,
    reduce: false,
    fast: false,
    buildT: 0,
    buildDur: 17.0,
    animT: 0,
    onDuck: null,
    onDone: null,
    speechText: '',
    speechActive: false,
    speechStartT: 0,
    speechFallbackDur: 3.0,
    mouthAngle: 0,
    lastHopIdx: -1,
    lastTipIdx: -1,
    sparks: [],
    dustPuffs: [],
    /* Pose & Smoothing */
    hasArPose: false,
    targetPos: null,
    targetQuat: null,
    targetFov: 48,
    smoothPos: null,
    smoothQuat: null,
    orbitYaw: 0,
    orbitPitch: 0.58, /* ~33 Grad schraeg von vorn */
    orbitDist: 0.42,
    blick: null,      /* 2.1: freier Blick der 3D-Ansicht {yaw,pitch,dist,ty,rahmen} */
    stumm: false,
    kisteSoll: 0, kisteIst: 0,
    /* Licht */
    lightRGB: [1, 1, 1],
    /* Leistung & Qualitaetsstufen */
    qualityMode: 'auto', /* 'auto' | 2 | 1 | 0 */
    tier: 2,
    fpsSamples: [],
    fpsAvg: 60,
    tierEvalTimer: 0,
    /* Debug */
    showPivots: false,
    xray: false
  };

  /* Audio-Subsystem */
  const audio = {
    ctx: null,
    tonData: DEFAULT_TON,
    buffers: Object.create(null),
    lastPick: Object.create(null),
    analyser: null,
    analyserData: null,
    currentSrc: null,
    ducked: false,
    klickBuffer: null,
    lastClickMs: 0
  };

  /* --------------------------------------------------------------------------
   * Audio-Engine (Web Audio API, iOS-Unlock, RMS-Klappmaul, Klick-Synthese)
   * -------------------------------------------------------------------------- */
  function ensureAudioCtx() {
    if (!audio.ctx) {
      const AC = global.AudioContext || global.webkitAudioContext;
      if (!AC) return null;
      audio.ctx = new AC();
      audio.analyser = audio.ctx.createAnalyser();
      audio.analyser.fftSize = 256;
      audio.analyserData = new Uint8Array(audio.analyser.fftSize);
    }
    if (audio.ctx.state === 'suspended') {
      audio.ctx.resume().catch(function () {});
    }
    return audio.ctx;
  }

  function loadTonJson() {
    return fetch(cfg.tonBase + 'ton.json')
      .then(function (r) { return r.ok ? r.json() : DEFAULT_TON; })
      .then(function (j) { if (j && j.full) audio.tonData = j; })
      .catch(function () { audio.tonData = DEFAULT_TON; });
  }

  function fetchAudioBuffer(file) {
    if (!file) return Promise.resolve(null);
    if (audio.buffers[file]) return Promise.resolve(audio.buffers[file]);
    const ctx = ensureAudioCtx();
    if (!ctx) return Promise.resolve(null);
    return fetch(cfg.tonBase + file)
      .then(function (r) { if (!r.ok) throw new Error('missing'); return r.arrayBuffer(); })
      .then(function (ab) { return ctx.decodeAudioData(ab); })
      .then(function (buf) { audio.buffers[file] = buf; return buf; })
      .catch(function () { return null; });
  }

  function playSynthClick(pitchJitter) {
    const ctx = audio.ctx;
    if (!ctx || ctx.state !== 'running') return;
    const now = ctx.currentTime;
    const osc = ctx.createOscillator();
    const g = ctx.createGain();
    osc.type = 'triangle';
    const f0 = (1650 + (pitchJitter || 0) * 320);
    osc.frequency.setValueAtTime(f0, now);
    osc.frequency.exponentialRampToValueAtTime(520, now + 0.032);
    g.gain.setValueAtTime(0.0001, now);
    g.gain.linearRampToValueAtTime(0.09, now + 0.002);
    g.gain.exponentialRampToValueAtTime(0.0001, now + 0.042);
    osc.connect(g);
    g.connect(ctx.destination);
    osc.start(now);
    osc.stop(now + 0.048);
  }

  function playBrickClick(idx) {
    const nowMs = performance.now();
    if (nowMs - audio.lastClickMs < 38) return; /* Rate-Limiting fuer weichen Klang */
    audio.lastClickMs = nowMs;
    const ctx = audio.ctx;
    if (!ctx || ctx.state !== 'running') return;
    if (audio.klickBuffer) {
      try {
        const src = ctx.createBufferSource();
        src.buffer = audio.klickBuffer;
        src.playbackRate.value = 0.92 + ((idx * 37) % 17) * 0.01;
        const g = ctx.createGain();
        g.gain.value = 0.35;
        src.connect(g);
        g.connect(ctx.destination);
        src.start();
        return;
      } catch (e) {}
    }
    playSynthClick(((idx * 19) % 11) / 11 - 0.5);
  }

  function stopSpeech() {
    if (audio.currentSrc) {
      try { audio.currentSrc.onended = null; audio.currentSrc.stop(); } catch (e) {}
      audio.currentSrc = null;
    }
    state.speechActive = false;
    if (audio.ducked) {
      audio.ducked = false;
      if (typeof state.onDuck === 'function') state.onDuck(1.0);
    }
  }

  function pickLine(mood, day, eveLine) {
    const td = audio.tonData || DEFAULT_TON;
    if (day === 24 && mood === 'full' && Array.isArray(td.tag24) && td.tag24.length) {
      const nr = Number(eveLine) || 1;
      const found = td.tag24.find(function (e) { return Number(e.nr) === nr; });
      return found || td.tag24[0];
    }
    const arr = td[mood] || td.full || DEFAULT_TON.full;
    if (arr.length <= 1) return arr[0];
    const prev = audio.lastPick[mood];
    let idx = Math.floor(Math.random() * arr.length);
    if (idx === prev) idx = (idx + 1) % arr.length;
    audio.lastPick[mood] = idx;
    return arr[idx];
  }

  function startSpeechForCurrent() {
    stopSpeech();
    if (state.stumm) { state.speechText = ''; return; }
    const item = pickLine(state.mood, state.day, state.eveLine);
    state.speechText = item ? item.text : '';
    state.speechStartT = state.animT;
    state.speechFallbackDur = clamp((state.speechText.length || 30) * 0.072, 1.8, 4.0);
    state.speechActive = true;

    if (!item || !item.datei) return;
    if (typeof state.onDuck === 'function') {
      audio.ducked = true;
      state.onDuck(0.4); /* Melodie um 60% absenken */
    }
    fetchAudioBuffer(item.datei).then(function (buf) {
      if (!state.running || state.phase !== 'anim') return;
      if (!buf || !audio.ctx) return; /* Fehlt Datei -> nur Sprechblase + Fallback-Mundbewegung, kein Fehler! */
      try {
        const src = audio.ctx.createBufferSource();
        src.buffer = buf;
        src.connect(audio.analyser);
        audio.analyser.connect(audio.ctx.destination);
        audio.currentSrc = src;
        src.onended = function () {
          if (audio.currentSrc === src) audio.currentSrc = null;
          state.speechActive = false;
          if (audio.ducked) {
            audio.ducked = false;
            if (typeof state.onDuck === 'function') state.onDuck(1.0);
          }
        };
        src.start();
      } catch (e) {}
    });
  }

  function computeMouthOpenFactor() {
    if (!state.speechActive) return 0;
    if (audio.currentSrc && audio.analyser && audio.analyserData) {
      audio.analyser.getByteTimeDomainData(audio.analyserData);
      let sumSq = 0;
      for (let i = 0; i < audio.analyserData.length; i++) {
        const v = (audio.analyserData[i] - 128) / 128;
        sumSq += v * v;
      }
      const rms = Math.sqrt(sumSq / audio.analyserData.length);
      return clamp((rms - 0.015) * 7.5, 0, 1);
    }
    /* Fallback-Silbenrhythmus wenn Datei fehlt oder AudioContext stumm */
    const dt = state.animT - state.speechStartT;
    if (dt < 0 || dt > state.speechFallbackDur) {
      state.speechActive = false;
      if (audio.ducked) {
        audio.ducked = false;
        if (typeof state.onDuck === 'function') state.onDuck(1.0);
      }
      return 0;
    }
    const env = Math.sin(dt * 15.5) * 0.5 + 0.5;
    const mod = Math.sin(dt * 6.3 + 0.8) * 0.4 + 0.6;
    return clamp(env * mod, 0, 1);
  }

  /* --------------------------------------------------------------------------
   * Prozedurale LDraw-Geometrie (leichte Fasen, glatte Noppen ohne Logo)
   * -------------------------------------------------------------------------- */
  /* Quader mit Fase in echten Massen: 24 Ecken, 44 Dreiecke; Normalen laufen ueber die Fase weich um */
  function geoBox(sx, sy, sz) {
    const b = 0.9, hx = sx / 2 - 0.15, hz = sz / 2 - 0.15, y1 = -0.1, y0 = -sy + 0.1;
    const hy = (y1 - y0) / 2, cy = (y1 + y0) / 2, pos = [], nor = [], idx = [];
    const id = function (x, y, z, a) { return ((x + 1) / 2 * 4 + (y + 1) / 2 * 2 + (z + 1) / 2) * 3 + a; };
    for (let x = -1; x <= 1; x += 2) for (let y = -1; y <= 1; y += 2) for (let z = -1; z <= 1; z += 2) for (let a = 0; a < 3; a++) {
      pos.push(x * (hx - (a === 0 ? 0 : b)), cy + y * (hy - (a === 1 ? 0 : b)), z * (hz - (a === 2 ? 0 : b)));
      nor.push(a === 0 ? x : 0, a === 1 ? y : 0, a === 2 ? z : 0);
    }
    const P = function (i) { return [pos[i * 3], pos[i * 3 + 1] - cy, pos[i * 3 + 2]]; };
    const tri = function (i, j, k) {
      const A = P(i), B = P(j), C = P(k), u = [B[0]-A[0],B[1]-A[1],B[2]-A[2]], v = [C[0]-A[0],C[1]-A[1],C[2]-A[2]];
      const n = [u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0]];
      if (n[0]*(A[0]+B[0]+C[0]) + n[1]*(A[1]+B[1]+C[1]) + n[2]*(A[2]+B[2]+C[2]) < 0) idx.push(i, k, j); else idx.push(i, j, k);
    };
    const quad = function (a, b2, c, d) { tri(a, b2, c); tri(a, c, d); };
    for (let s = -1; s <= 1; s += 2) {
      quad(id(s,-1,-1,0), id(s,1,-1,0), id(s,1,1,0), id(s,-1,1,0));
      quad(id(-1,s,-1,1), id(1,s,-1,1), id(1,s,1,1), id(-1,s,1,1));
      quad(id(-1,-1,s,2), id(1,-1,s,2), id(1,1,s,2), id(-1,1,s,2));
      for (let t = -1; t <= 1; t += 2) {
        quad(id(s,t,-1,0), id(s,t,1,0), id(s,t,1,1), id(s,t,-1,1));
        quad(id(s,-1,t,0), id(s,1,t,0), id(s,1,t,2), id(s,-1,t,2));
        quad(id(-1,s,t,1), id(1,s,t,1), id(1,s,t,2), id(-1,s,t,2));
        for (let r = -1; r <= 1; r += 2) tri(id(s,t,r,0), id(s,t,r,1), id(s,t,r,2));
      }
    }
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
    g.setAttribute('normal', new THREE.Float32BufferAttribute(nor, 3)); g.setIndex(idx); return g;
  }
  /* Drehkoerper aus Profil [r, y]; jede Kante bekommt eine kleine Fase */
  function geoDreh(prof, seg) {
    const pts = [];
    for (let i = 0; i < prof.length; i++) {
      const p = prof[i], a = prof[i - 1], c = prof[i + 1];
      if (!a || !c) { pts.push(new THREE.Vector2(p[0], p[1])); continue; }
      const f = function (q) { const dx = q[0]-p[0], dy = q[1]-p[1], l = Math.hypot(dx, dy) || 1, k = Math.min(0.8, l / 3) / l; return new THREE.Vector2(p[0]+dx*k, p[1]+dy*k); };
      pts.push(f(a), f(c));
    }
    /* harte Normalen je Abschnitt, weich ueber die Fase */
    const g = new THREE.LatheGeometry(pts, seg); return g;
  }
  function geoZyl(d, h, seg) { const r = d / 2 - 0.1; return geoDreh([[0, -h + 0.1], [r, -h + 0.1], [r, -0.1], [0, -0.1]], seg); }
  function geoPrisma(shape, h, curve) {  /* Umriss in x/z (vorn = +y im Umriss), Dicke nach unten */
    const g = new THREE.ExtrudeGeometry(shape, { depth: h - 1.4, bevelEnabled: true, bevelThickness: 0.6, bevelSize: 0.6, bevelOffset: -0.6, bevelSegments: 1, curveSegments: curve || 10 });
    g.rotateX(-Math.PI / 2); g.translate(0, -h + 0.7, 0); return g;
  }
  function verbinde(l) { /* mehrere Formen zu einer */
    const pos = [], nor = [], idx = []; let o = 0;
    l.forEach(function (g) {
      const P = g.attributes.position, N = g.attributes.normal, I = g.index;
      for (let i = 0; i < P.count; i++) { pos.push(P.getX(i), P.getY(i), P.getZ(i)); nor.push(N.getX(i), N.getY(i), N.getZ(i)); }
      for (let i = 0; i < I.count; i++) idx.push(I.getX(i) + o);
      o += P.count; g.dispose();
    });
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(nor, 3)); g.setIndex(idx); return g;
  }
  function geoFor(spec) {
    const sx = spec[0], sy = spec[1], sz = spec[2], f = spec[3]; let sh, g;
    if (f === 'zyl') return geoZyl(sx, sy, sx > 60 ? 48 : (sx > 25 ? 32 : (sx > 12 ? 20 : 10)));
    if (f === 'hohl') { /* runde Platte von unten offen: Rand, Decke und Roehren zwischen den Noppen (Hutkrempe, beim Salto zu sehen) */
      const R = sx / 2 - 0.1, D = -2.8, U = -sy + 0.1, teile = [geoDreh([[0, D], [R - 3, D], [R - 3, U], [R, U], [R, -0.1], [0, -0.1]], 64)];
      for (let a = -60; a <= 60; a += 20) for (let b = -60; b <= 60; b += 20) {
        if (Math.hypot(a, b) > 64) continue;
        const t = geoDreh([[6, D], [6, U], [8.1, U], [8.1, D]], 18); t.translate(a, 0, b); teile.push(t);
      }
      return verbinde(teile);
    }
    if (f === 'kegel') return geoDreh([[0, -sy], [sx / 2 - 0.1, -sy], [sx / 2 - 0.4, -sy + 3], [3.4, -1.5], [2, 0], [0, 0]], 20);
    if (f === 'kugel') { g = new THREE.SphereGeometry(sx / 2, 20, 14); g.translate(0, -sy / 2, 0); return g; }
    if (f === 'schirm') { const r = sx / 2; return geoDreh([[0, -sy + 1.5], [r - 2, -sy], [r, -sy + 1.5], [r * 0.72, -sy * 0.55], [r * 0.4, -sy * 0.22], [8, 0], [0, 0]], 40); }
    if (f === 'schale') { const r = sx / 2; return geoDreh([[0, -sy], [r * 0.9, -sy], [r + 2.5, 0], [r - 2, 0], [r * 0.7, -sy * 0.46], [0, -sy * 0.8]], 48); }
    if (f === 'keil') { /* hoch hinten, faellt nach vorn (+z) */
      sh = new THREE.Shape(); sh.moveTo(-9.9, -15.9); sh.lineTo(9.9, -15.9); sh.lineTo(9.9, -12.4); sh.lineTo(-7.6, -0.2); sh.lineTo(-9.9, -0.2); sh.closePath();
      g = new THREE.ExtrudeGeometry(sh, { depth: 18.6, bevelEnabled: true, bevelThickness: 0.6, bevelSize: 0.5, bevelOffset: -0.5, bevelSegments: 1 });
      g.translate(0, 0, -9.3); g.rotateY(-Math.PI / 2); return g; }
    if (f === 'dach') { /* Dachstein 45 Grad: hinten Absatz, vorn schraeg */
      sh = new THREE.Shape(); sh.moveTo(-19.9, -23.9); sh.lineTo(19.9, -23.9); sh.lineTo(19.9, -20); sh.lineTo(0, -0.2); sh.lineTo(-19.9, -0.2); sh.closePath();
      g = new THREE.ExtrudeGeometry(sh, { depth: sx - 1.4, bevelEnabled: true, bevelThickness: 0.6, bevelSize: 0.5, bevelOffset: -0.5, bevelSegments: 1 });
      g.translate(0, 0, -sx / 2 + 0.7); g.rotateY(-Math.PI / 2); return g; }
    if (f === 'woelbung') {
      sh = new THREE.Shape(); sh.moveTo(-sx / 2, -sy); sh.lineTo(sx / 2, -sy); sh.lineTo(sx / 2, -sy + 5); sh.quadraticCurveTo(sx * 0.3, 0, 0, 0); sh.quadraticCurveTo(-sx * 0.3, 0, -sx / 2, -sy + 5); sh.closePath();
      g = new THREE.ExtrudeGeometry(sh, { depth: sz - 1.4, bevelEnabled: true, bevelThickness: 0.6, bevelSize: 0.6, bevelOffset: -0.6, bevelSegments: 1, curveSegments: 10 }); g.translate(0, 0, -sz / 2 + 0.7); return g; }
    if (f === 'viertel') { /* Bogen zeigt nach +x / +z(LDraw) = -z(Three) */
      sh = new THREE.Shape(); sh.moveTo(-9.9, -9.9); sh.lineTo(9.9, -9.9); sh.absarc(-9.9, -9.9, 19.8, 0, Math.PI / 2, false); sh.closePath(); return geoPrisma(sh, sy, 10); }
    if (f === 'bogen') { sh = new THREE.Shape(); const R = 79.8, r = 40.2, e = 0.003; sh.absarc(0, 0, R, e, Math.PI / 2 - e, false); sh.absarc(0, 0, r, Math.PI / 2 - e, e, true); sh.closePath(); return geoPrisma(sh, sy, 18); }
    if (f === 'halb') { /* gerade Kante oben, Bogen nach unten: Umriss-y zeigt auf dem Gesicht nach oben */
      sh = new THREE.Shape(); sh.moveTo(sx / 2, 0); sh.lineTo(-sx / 2, 0); sh.absarc(0, 0, sx / 2 - 0.1, Math.PI, Math.PI * 2, false); sh.closePath(); return geoPrisma(sh, sy, 20); }
    if (f === 'schlauch') {
      const pts = []; for (let i = 0; i <= 24; i++) { const a = Math.PI * (1.03 + 0.94 * i / 24); pts.push(new THREE.Vector3(Math.cos(a) * 41.5, 0, -Math.sin(a) * 41.5)); }
      return new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 40, 3, 8, false); }
    if (f === 'blatt') { /* Stechpalme: drei Zacken je Seite */
      sh = new THREE.Shape(); const L = sx / 2, B = sz / 2, z = [[-1,0],[-.72,.78],[-.45,.5],[-.12,1],[.15,.55],[.5,.8],[.62,.35],[1,0],[.62,-.35],[.5,-.8],[.15,-.55],[-.12,-1],[-.45,-.5],[-.72,-.78]];
      sh.moveTo(z[0][0] * L, 0); for (let i = 1; i <= z.length; i++) { const q = z[i % z.length], v = z[i - 1]; sh.quadraticCurveTo((q[0]+v[0])/2*L*.94, (q[1]+v[1])/2*B*.72, q[0]*L, q[1]*B); }
      return geoPrisma(sh, sy, 4); }
    return geoBox(sx, sy, sz);
  }

  function studPositionsForSpec(sx, sz, tag) {
    if (!tag || tag === 'none') return [];
    if (tag === 'center1') return [[0, 0]];
    if (tag === 'ring') { const o = []; for (let x = -70; x <= 70; x += 20) for (let z = -70; z <= 70; z += 20) { const r = Math.hypot(x, z); if (r < 72 && r > 44) o.push([x, z]); } return o; }
    if (tag.indexOf('grid:') === 0) {
      const p = tag.slice(5).split('x');
      const nx = parseInt(p[0], 10), nz = parseInt(p[1], 10);
      const out = [];
      for (let ix = 0; ix < nx; ix++) {
        for (let iz = 0; iz < nz; iz++) {
          out.push([(ix - (nx - 1) / 2) * 20, (iz - (nz - 1) / 2) * 20]);
        }
      }
      return out;
    }
    return [];
  }

  /* --------------------------------------------------------------------------
   * Szenen-Aufbau (Instancing per Shape-Typ + per-instance Color -> ~14 Draw-Calls!)
   * -------------------------------------------------------------------------- */
  function buildScene() {
    scene = new THREE.Scene();
    camera = new THREE.PerspectiveCamera(45, 1, 0.02, 5.0);

    /* Beleuchtung: Himmelslicht + gerichtetes Licht + leichtes Aufhelllicht */
    hemiLight = new THREE.HemisphereLight(0xFFFFFF, 0x9FB2DA, 0.45);
    scene.add(hemiLight);

    dirLight = new THREE.DirectionalLight(0xFFF6EA, 1.9);
    dirLight.position.set(0.28, 0.65, 0.42);
    dirLight.castShadow = true;
    dirLight.shadow.mapSize.set(2048, 2048);
    dirLight.shadow.camera.near = 0.1;
    dirLight.shadow.camera.far = 1.6;
    const d = 0.25;
    dirLight.shadow.camera.left = -d;
    dirLight.shadow.camera.right = d;
    dirLight.shadow.camera.top = d;
    dirLight.shadow.camera.bottom = -d;
    dirLight.shadow.bias = -0.0004;
    dirLight.shadow.normalBias = 0.0006;
    dirLight.shadow.radius = 3.0;
    scene.add(dirLight);

    fillLight = new THREE.DirectionalLight(0xBFD4FF, 0.55);
    fillLight.position.set(-0.35, 0.30, -0.25);
    scene.add(fillLight);

    /* Kleines Studio als Spiegelung: heller Himmel, zwei Lichtfelder – Kunststoff glaenzt statt grau zu wirken */
    const st = new THREE.Scene(), kugel = new THREE.SphereGeometry(5, 24, 12), farben = [];
    for (let i = 0; i < kugel.attributes.position.count; i++) { const y = kugel.attributes.position.getY(i) / 5, k = clamp(y * 0.5 + 0.5, 0, 1); farben.push(lerp(0.50, 0.92, k), lerp(0.52, 0.96, k), lerp(0.46, 1.05, k)); }
    kugel.setAttribute('color', new THREE.Float32BufferAttribute(farben, 3));
    st.add(new THREE.Mesh(kugel, new THREE.MeshBasicMaterial({ vertexColors: true, side: THREE.BackSide })));
    [[2.6, 3.2, 2.4, 2.4, 1.6, 7], [-3.4, 1.6, 1.6, 1.0, 2.4, 3]].forEach(function (f) { const m = new THREE.Mesh(new THREE.PlaneGeometry(f[3], f[4]), new THREE.MeshBasicMaterial({ color: new THREE.Color(f[5], f[5], f[5]), side: THREE.DoubleSide })); m.position.set(f[0], f[1], f[2]); m.lookAt(0, 0, 0); st.add(m); });
    const pm = new THREE.PMREMGenerator(renderer); scene.environment = pm.fromScene(st, 0.02).texture; scene.environmentIntensity = 0.46; pm.dispose();

    /* Wurzel-Gruppe (liegt auf dem Deckel bei Y=0) */
    rootGroup = new THREE.Group();
    scene.add(rootGroup);

    /* Transparente Schattenebene auf dem Deckel */
    const spGeo = new THREE.PlaneGeometry(LID_W_MM * 0.001, LID_H_MM * 0.001);
    spGeo.rotateX(-Math.PI / 2);
    const spMat = new THREE.ShadowMaterial({ opacity: 0.30 });
    shadowPlane = new THREE.Mesh(spGeo, spMat);
    shadowPlane.receiveShadow = true;
    rootGroup.add(shadowPlane);

    /* Modell-Steine parsen & nach Shape-Typ gruppieren */
    const byShape = Object.create(null);
    brickRecords = [];
    studEntries = [];
    activeMaterials = [];

    const tmpMat4 = new THREE.Matrix4();
    const rotMat4 = new THREE.Matrix4();
    const scaleMat4 = new THREE.Matrix4();
    const localOff = new THREE.Matrix4();

    for (let i = 0; i < MODEL_DATA.length; i++) {
      const row = MODEL_DATA[i];
      const part = row[0], colId = row[1], lx = row[2], ly = row[3], lz = row[4];
      const m = row[5], grp = row[6], step = row[7];
      const spec = PART_SPEC[part] || [20, 8, 20, 'box', 'grid:1x1'];
      const sx = spec[0], sy = spec[1], sz = spec[2], shapeType = part, studTag = spec[4];

      /* Basis-Transformationsmatrix in Three.js-Metern (Weltkoordinaten in Grundstellung) */
      const tm = lduMatToThree(m);
      rotMat4.set(
        tm[0], tm[1], tm[2], 0,
        tm[3], tm[4], tm[5], 0,
        tm[6], tm[7], tm[8], 0,
        0, 0, 0, 1
      );
      const p3 = lduToThreePt(lx, ly, lz);

      /* LDraw Ursprung ist Oberkante Mitte (y=0..+sy abwaerts -> Three.js 0..-sy*LDU) */
      const centerOffset = new THREE.Vector3(0, 0, 0); /* Formen haben ihren Ursprung wie LDraw: Oberkante Mitte */
      centerOffset.applyMatrix4(rotMat4);

      const baseWorldMat = new THREE.Matrix4().makeTranslation(
        p3[0] + centerOffset.x,
        p3[1] + centerOffset.y,
        p3[2] + centerOffset.z
      );
      baseWorldMat.multiply(rotMat4);
      scaleMat4.makeScale(LDU, LDU, LDU);
      baseWorldMat.multiply(scaleMat4);

      /* Unskalierte Teil-Matrix (fuer Noppen-Berechnung) */
      const partFrameMat = new THREE.Matrix4().makeTranslation(p3[0], p3[1], p3[2]).multiply(rotMat4);

      const rec = {
        idx: i,
        part: part,
        colorId: colId,
        colorHex: COLOR_HEX[colId] !== undefined ? COLOR_HEX[colId] : 0xFFFFFF,
        group: grp,
        step: step,
        lduY: ly,
        worldY: p3[1],
        baseMat: baseWorldMat,
        frameMat: partFrameMat,
        poolIdx: -1,
        instIdx: -1,
        landed: false,
        /* Vorgerechneter Startzeitpunkt fuer Erst-Scan (0..1 normiert) */
        tStartSlow: 0,
        tStartFast: 0
      };
      brickRecords.push(rec);

      const pk = shapeType + (grp <= 2 ? '|s' : '|d');
      if (!byShape[pk]) byShape[pk] = [];
      byShape[pk].push(rec);

      /* Glatte Noppen (ohne Logo!) einsammeln */
      const sp = studPositionsForSpec(sx, sz, studTag);
      for (let k = 0; k < sp.length; k++) {
        localOff.makeTranslation(sp[k][0] * LDU, 2 * LDU, -sp[k][1] * LDU);
        const studWorldMat = partFrameMat.clone().multiply(localOff);
        studEntries.push({ brickIdx: i, baseMat: studWorldMat, colorHex: rec.colorHex, group: grp, lduY: ly });
      }
    }

    /* Verdecktes steht im Bauplan (innen: Steine, noppen: je Noppe 0/1) und liegt in den Pools hinten */
    const INNEN = new Set(MODELL.innen || []), NZ = MODELL.noppen || '';
    brickRecords.forEach(function (r, i) { r.innen = INNEN.has(i); r.statisch = r.group <= 2; });
    studEntries.forEach(function (se, k) { se.verdeckt = NZ.charAt(k) === '1' || brickRecords[se.brickIdx].innen; });

    /* Zeitplan fuer Aufbau berechnen (Erst-Scan: fast jeder Stein einzeln; Schnell: 13 Schritt-Gruppen) */
    const nBricks = brickRecords.length, nL = brickRecords.filter(function (q) { return q.statisch; }).length;
    for (let i = 0; i < nBricks; i++) {
      const r = brickRecords[i];
      r.tStartSlow = r.statisch ? (i / nL) * 0.36 : 0.32 + ((i - nL) / (nBricks - nL)) * 0.61;
      r.tStartFast = ((r.step - 1) / 13) * 0.85;
    }

    /* InstancedMeshes je Shape-Typ anlegen */
    shapePools = [];
    const basePlasticMat = new THREE.MeshStandardMaterial({
      color: 0xFFFFFF,
      roughness: 0.24,
      metalness: 0.0
    });
    activeMaterials.push(basePlasticMat);

    const shapeKeys = Object.keys(byShape);
    const tmpCol = new THREE.Color();
    for (let s = 0; s < shapeKeys.length; s++) {
      const key = shapeKeys[s];
      const list = byShape[key].filter(function (r) { return !r.innen; }), nSicht = list.length;
      byShape[key].forEach(function (r) { if (r.innen) list.push(r); });
      const geo = geoFor(PART_SPEC[key.split('|')[0]] || [20, 8, 20, 'box']);
      const mesh = new THREE.InstancedMesh(geo, basePlasticMat, list.length);
      mesh.castShadow = true;
      mesh.receiveShadow = true;
      mesh.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
      mesh.frustumCulled = false;
      for (let j = 0; j < list.length; j++) {
        const rec = list[j];
        rec.poolIdx = shapePools.length;
        rec.instIdx = j;
        mesh.setMatrixAt(j, rec.baseMat);
        tmpCol.setHex(rec.colorHex); if (rec.colorId === 1014) tmpCol.multiplyScalar(2.4); /* leuchtet */
        mesh.setColorAt(j, tmpCol);
      }
      mesh.instanceMatrix.needsUpdate = true;
      if (mesh.instanceColor) mesh.instanceColor.needsUpdate = true;
      rootGroup.add(mesh);
      shapePools.push({ mesh: mesh, list: list, nSicht: nSicht, statisch: key.slice(-1) === 's' });
    }

    /* Ein einziges InstancedMesh fuer alle glatten zylindrischen Noppen (1 Draw-Call!) */
    const studGeo = new THREE.CylinderGeometry(6 * LDU, 6 * LDU, 4 * LDU, 14);
    studPools = [true, false].map(function (stat) {
      const l = studEntries.filter(function (s) { return brickRecords[s.brickIdx].statisch === stat; });
      l.sort(function (a, b) { return (a.verdeckt ? 1 : 0) - (b.verdeckt ? 1 : 0); });
      const m = new THREE.InstancedMesh(studGeo, basePlasticMat, Math.max(1, l.length));
      m.castShadow = false; m.receiveShadow = true; m.frustumCulled = false; m.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
      l.forEach(function (s, k) { m.setMatrixAt(k, s.baseMat); tmpCol.setHex(s.colorHex); m.setColorAt(k, tmpCol); });
      m.count = l.length; rootGroup.add(m);
      return { mesh: m, list: l, nSicht: l.filter(function (s) { return !s.verdeckt; }).length, statisch: stat };
    });

    /* Schneestaub-Partikelsystem (1 Draw-Call, InstancedMesh kleiner weisser Schneeflocken) */
    const dustGeo = new THREE.DodecahedronGeometry(0.0022, 0);
    const dustMat = new THREE.MeshBasicMaterial({ color: 0xFFFFFF, transparent: true, opacity: 0.85 });
    dustSystem = new THREE.InstancedMesh(dustGeo, dustMat, 96);
    dustSystem.frustumCulled = false;
    const zMat = new THREE.Matrix4().makeScale(0, 0, 0);
    for (let i = 0; i < 96; i++) dustSystem.setMatrixAt(i, zMat);
    dustSystem.instanceMatrix.needsUpdate = true;
    rootGroup.add(dustSystem);

    /* Debug-Drehpunkt-Visualisierung */
    buildPivotVisuals();
  }

  function buildPivotVisuals() {
    pivotVisGroup = new THREE.Group();
    pivotVisGroup.visible = false;
    const defs = [
      { pt: PIVOTS_LDU.torso,    col: 0xF6C343, axis: 'x' },
      { pt: PIVOTS_LDU.neck_yaw, col: 0x00E5FF, axis: 'y' },
      { pt: PIVOTS_LDU.head,     col: 0x2E9E5B, axis: 'x' },
      { pt: PIVOTS_LDU.mouth,    col: 0xFF5577, axis: 'x' },
      { pt: PIVOTS_LDU.hat_tip,  col: 0xA5CA18, axis: 'x' },
      { pt: PIVOTS_LDU.arm_L,    col: 0xFF9900, axis: 'z' },
      { pt: PIVOTS_LDU.arm_R,    col: 0xFF9900, axis: 'z' }
    ];
    const sphGeo = new THREE.SphereGeometry(0.0055, 12, 12);
    const rodGeo = new THREE.CylinderGeometry(0.0014, 0.0014, 0.055, 8);
    for (let i = 0; i < defs.length; i++) {
      const d = defs[i];
      const p3 = lduToThreePt(d.pt[0], d.pt[1], d.pt[2]);
      const mat = new THREE.MeshBasicMaterial({ color: d.col, depthTest: false });
      const sph = new THREE.Mesh(sphGeo, mat);
      sph.position.set(p3[0], p3[1], p3[2]);
      sph.renderOrder = 999;
      pivotVisGroup.add(sph);
      const rod = new THREE.Mesh(rodGeo, mat);
      rod.position.set(p3[0], p3[1], p3[2]);
      if (d.axis === 'x') rod.rotation.z = Math.PI / 2;
      if (d.axis === 'z') rod.rotation.x = Math.PI / 2;
      rod.renderOrder = 999;
      pivotVisGroup.add(rod);
    }
    rootGroup.add(pivotVisGroup);
  }

  /* --------------------------------------------------------------------------
   * 2.1: Gezeichnete Kiste (echte Deckelmasse), Striche leicht verwackelt, Punkte wie Schnee
   * -------------------------------------------------------------------------- */
  let kiste = null, kisteFarbe = '';
  const KISTE_H = 112;
  function strich(g, r, x0, y0, x1, y1, w, a) {
    for (let k = 0; k < 2; k++) {
      g.globalAlpha = (a || 1) * (k ? 0.45 : 0.95); g.lineWidth = w * (k ? 0.7 : 1); g.beginPath();
      for (let i = 0; i <= 9; i++) { const t = i / 9, j = k ? 1.7 : 0.7; g.lineTo(x0 + (x1 - x0) * t + (r() - 0.5) * j, y0 + (y1 - y0) * t + (r() - 0.5) * j); }
      g.stroke();
    }
    g.globalAlpha = 1;
  }
  function kistenBild(b, h, farbe, saat, deckel) {
    const c = document.createElement('canvas'), k = 4, g = c.getContext('2d'); let s = saat; const r = function () { s = (s * 16807) % 2147483647; return s / 2147483647; };
    c.width = b * k; c.height = h * k; g.scale(k, k); g.strokeStyle = farbe; g.lineCap = g.lineJoin = 'round';
    g.globalAlpha = 0.07; g.fillStyle = farbe; g.fillRect(0, 0, b, h); g.globalAlpha = 1;
    strich(g, r, 1.4, 1.4, b - 1.4, 1.4, 1.7); strich(g, r, 1.4, 1.4, 1.4, h, 1.6); strich(g, r, b - 1.4, 1.4, b - 1.4, h, 1.6);
    if (deckel) strich(g, r, 1.4, h - 1.4, b - 1.4, h - 1.4, 1.9); else { strich(g, r, 1.4, 42, b - 1.4, 42, 1.5); strich(g, r, 3, 45, b - 3, 45, 0.6, 0.6); }
    g.lineWidth = 0.8; const dy = deckel ? 19 : 13, dx = deckel ? 26 : 22;
    for (let y = deckel ? 14 : 10, z = 0; y < h - (deckel ? 8 : 0); y += dy, z++) for (let x = 12 + (z % 2) * dx / 2; x < b - 7; x += dx) {
      if (!deckel && Math.abs(y - 43) < 5) continue;
      g.globalAlpha = 0.52; g.beginPath(); g.arc(x + (r() - 0.5) * 6, y + (r() - 0.5) * 5, 1.75, 0, 7); g.stroke();
    }
    g.globalAlpha = 1;
    if (!deckel) { g.globalCompositeOperation = 'destination-in'; const v = g.createLinearGradient(0, 0, 0, h); [[0, 1], [0.34, 0.95], [0.7, 0.4], [1, 0]].forEach(function (q) { v.addColorStop(q[0], 'rgba(0,0,0,' + q[1] + ')'); }); g.fillStyle = v; g.fillRect(0, 0, b, h); }
    const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t;
  }
  function baueKiste(farbe) {
    if (!scene || (kiste && kisteFarbe === farbe)) return;
    if (kiste) { kiste.children.forEach(function (m) { m.material.map.dispose(); m.material.dispose(); m.geometry.dispose(); }); scene.remove(kiste); }
    kisteFarbe = farbe; kiste = new THREE.Group();
    const f = function (b, h, saat, deckel) { const m = new THREE.Mesh(new THREE.PlaneGeometry(b / 1000, h / 1000), new THREE.MeshBasicMaterial({ map: kistenBild(b, h, farbe, saat, deckel), transparent: true, depthWrite: false, toneMapped: false, opacity: 0 })); kiste.add(m); return m; };
    const W = LID_W_MM, L = LID_H_MM, H = KISTE_H, u = -H / 2000;
    f(W, H, 11).position.set(0, u, L / 2000);
    const li = f(L, H, 23); li.rotation.y = -Math.PI / 2; li.position.set(-W / 2000, u, 0);
    const re = f(L, H, 31); re.rotation.y = Math.PI / 2; re.position.set(W / 2000, u, 0);
    const hi = f(W, H, 47); hi.rotation.y = Math.PI; hi.position.set(0, u, -L / 2000);
    const o = f(W, L, 77, true); o.rotation.x = -Math.PI / 2; o.position.y = -0.0006;
    kiste.visible = false; scene.add(kiste);
  }
  function updateKiste(dt) {
    if (!kiste || (state.kisteIst === state.kisteSoll && !state.kisteIst)) { if (kiste) kiste.visible = false; return; }
    const v = state.reduce ? 1 : dt / 0.6;
    state.kisteIst = clamp(state.kisteIst + (state.kisteSoll > state.kisteIst ? v : -v), Math.min(state.kisteIst, state.kisteSoll), Math.max(state.kisteIst, state.kisteSoll));
    kiste.visible = state.kisteIst > 0;
    for (let i = 0; i < kiste.children.length; i++) kiste.children[i].material.opacity = easeInOut(state.kisteIst);
  }

  /* --------------------------------------------------------------------------
   * Kinematik & Elastische Oberkoerper-Biegung (<= 10 Grad, keine Luecken!)
   * -------------------------------------------------------------------------- */
  let _mTorso, _mYaw, _mHead, _mMouth, _mHat, _mArmL, _mArmR, _mWork, _mFall, _mTmp, _vTmp;
  function initKinematics() {
    _mTorso = new THREE.Matrix4(); _mYaw = new THREE.Matrix4(); _mHead = new THREE.Matrix4();
    _mMouth = new THREE.Matrix4(); _mHat = new THREE.Matrix4(); _mArmL = new THREE.Matrix4();
    _mArmR = new THREE.Matrix4(); _mWork = new THREE.Matrix4(); _mFall = new THREE.Matrix4();
    _mTmp = new THREE.Matrix4(); _vTmp = new THREE.Vector3();
  }

  function makePivotRot(pivotLdu, rx, ry, rz) {
    const p = lduToThreePt(pivotLdu[0], pivotLdu[1], pivotLdu[2]);
    const m = new THREE.Matrix4().makeTranslation(p[0], p[1], p[2]);
    const e = new THREE.Euler(rx, ry, rz, 'YXZ');
    m.multiply(_mTmp.makeRotationFromEuler(e));
    m.multiply(_mTmp.makeTranslation(-p[0], -p[1], -p[2]));
    return m;
  }

  /* Sanfte Biegung des Oberkoerpers ueber seine Hoehe (Y = -120..-216 LDU -> 0..1) */
  function makeTorsoBendMat(lduY, bendX, bendZ) {
    const frac = clamp((BIEG.von - lduY) / (BIEG.von - BIEG.bis), 0, 1);
    const p = lduToThreePt(0, BIEG.von, 0);
    const m = new THREE.Matrix4().makeTranslation(p[0], p[1], p[2]);
    const e = new THREE.Euler(bendX * frac, 0, bendZ * frac, 'XYZ');
    m.multiply(_mTmp.makeRotationFromEuler(e));
    m.multiply(_mTmp.makeTranslation(-p[0], -p[1], -p[2]));
    return m;
  }

  function computeRigAngles(t, mood, day, reduce) {
    const A = reduce ? 0.35 : 1.0;
    const sp = reduce ? 0.65 : 1.0;
    const deg = Math.PI / 180;
    const out = {
      torsoX: 0, torsoZ: 0,
      headYaw: 0, headPitch: 0,
      armLZ: 0, armLY: 0, armRZ: 0, armRY: 0,
      mouthX: 0,
      hatY: 0, hatFlipX: 0, hatTipX: 0,
      bubAlpha: 0, zzzAlpha: 0
    };

    const mouthOpen = computeMouthOpenFactor();
    const maxMouthDeg = reduce ? 10 : 20;
    out.mouthX = mouthOpen * maxMouthDeg * deg; /* positive X-Rot in Three.js klappt nach vorn-unten */
    const speakNod = mouthOpen * 3.5 * A * deg;

    if (mood === 'full') {
      const isEve = (day === 24);
      const intro = easeInOut(clamp(t / 0.5, 0, 1));
      out.bubAlpha = easeOutBack(clamp((t - 0.15) / 0.35, 0, 1));
      const wT = Math.max(0, t - 0.3) * sp;
      const amp = (t < 3.6 ? 1.0 : 0.45) * intro * A;
      out.torsoX = (3.5 * Math.sin(wT * Math.PI * 3.4) - (isEve ? 2 : 0)) * amp * deg;
      out.torsoZ = (6.0 * Math.sin(wT * Math.PI * 1.7)) * amp * deg;
      out.headYaw = (24 * Math.sin(wT * Math.PI * 1.1)) * amp * deg;
      out.headPitch = (-5 * intro * A * deg) + speakNod;
      out.armLZ = (36 + 12 * Math.sin(wT * Math.PI * 3.2)) * intro * A * deg;
      out.armRZ = -(36 + 12 * Math.sin(wT * Math.PI * 3.2 + 0.5)) * intro * A * deg;

      if (isEve) {
        /* Heiligabend: feierliches Hutlueften um hintere Krempenkante (kein Salto!) */
        const cyc = 4.0 / sp;
        const ph = ((t - 0.7) % cyc + cyc) % cyc;
        if (t > 0.7 && ph < 1.9 / sp) {
          const u = ph / (1.9 / sp);
          let tip = 0;
          if (u < 0.32) tip = easeInOut(u / 0.32);
          else if (u < 0.68) tip = 1.0;
          else tip = 1.0 - easeInOut((u - 0.68) / 0.32);
          out.hatTipX = -28 * tip * A * deg;
          const idx = Math.floor((t - 0.7) / cyc);
          if (u < 0.15 && state.lastTipIdx !== idx) {
            state.lastTipIdx = idx;
            spawnSparks();
          }
        }
      } else {
        /* Standard full: Hut fliegt mit Salto hoch & landet exakt */
        const cyc = 3.2 / sp;
        if (t > 0.85) {
          const ph = (t - 0.85) % cyc;
          const dur = 0.95 / sp;
          if (ph < dur) {
            const q = ph / dur;
            out.hatY = 0.064 * A * Math.sin(Math.PI * q);
            out.hatFlipX = reduce ? 0 : (Math.PI * 2 * easeInOut(q));
            const idx = Math.floor((t - 0.85) / cyc);
            if (q < 0.12 && state.lastHopIdx !== idx) {
              state.lastHopIdx = idx;
              spawnSparks();
            }
          }
        }
      }
    } else if (mood === 'empty') {
      const intro = easeInOut(clamp(t / 0.6, 0, 1));
      const sleep = easeInOut(clamp((t - 3.6) / 1.8, 0, 1));
      out.bubAlpha = easeOutBack(clamp((t - 0.2) / 0.35, 0, 1)) * (1 - clamp((t - 4.8) / 0.5, 0, 1));
      out.torsoX = lerp(4, 7, sleep) * intro * A * deg;
      if (t > 5.4) {
        out.torsoX += 1.2 * Math.sin((t - 5.4) * Math.PI * 0.56) * A * deg;
        out.zzzAlpha = clamp((t - 5.4) / 0.6, 0, 1);
      }
      const shakeEnv = clamp((t - 0.5) / 0.35, 0, 1) * (1 - clamp((t - 3.4) / 0.4, 0, 1));
      out.headYaw = 26 * Math.sin((t - 0.5) * Math.PI * 1.3 * sp) * shakeEnv * A * deg;
      out.headPitch = lerp(8, 17, sleep) * intro * A * deg + speakNod * (1 - sleep);
      out.armLZ = -lerp(24, 30, sleep) * intro * A * deg;
      out.armRZ =  lerp(24, 30, sleep) * intro * A * deg;
    } else {
      /* unpacked: winkt freundlich mit linkem Arm (+X), Kopf neigt sich */
      const intro = easeInOut(clamp(t / 0.5, 0, 1));
      out.bubAlpha = easeOutBack(clamp((t - 0.15) / 0.35, 0, 1));
      out.torsoZ = (5.5 + 1.5 * Math.sin(t * 2.1 * sp)) * intro * A * deg;
      out.torsoX = -1.5 * intro * A * deg;
      out.headYaw = (14 + 4 * Math.sin(t * 1.4 * sp)) * intro * A * deg;
      out.headPitch = -3.5 * intro * A * deg + speakNod;
      const wave = Math.sin(t * Math.PI * 3.1 * sp);
      const wavePause = (t < 3.8) ? 1 : (Math.sin(t * 1.1) > -0.2 ? 1 : 0.25);
      out.armLZ = (36 + 12 * wave * wavePause) * intro * A * deg;
      out.armLY = 10 * wave * wavePause * intro * A * deg;
      out.armRZ = 10 * intro * A * deg;
    }
    return out;
  }

  function updateSnowmanPose() {
    const isBuild = (state.phase === 'build');
    const prog = isBuild ? clamp(state.buildT / Math.max(0.1, state.buildDur), 0, 1) : 1.0;

    let rig = { torsoX:0, torsoZ:0, headYaw:0, headPitch:0, armLZ:0, armLY:0, armRZ:0, armRY:0, mouthX:0, hatY:0, hatFlipX:0, hatTipX:0, bubAlpha:0, zzzAlpha:0 };
    if (state.phase === 'anim') {
      rig = computeRigAngles(state.animT, state.mood, state.day, state.reduce);
    }

    /* Hierarchische Gelenkmatrizen berechnen */
    _mTorso.copy(makeTorsoBendMat(BIEG.bis, rig.torsoX, rig.torsoZ));
    _mYaw.copy(_mTorso).multiply(makePivotRot(PIVOTS_LDU.neck_yaw, 0, rig.headYaw, 0));
    _mHead.copy(_mYaw).multiply(makePivotRot(PIVOTS_LDU.head, rig.headPitch, 0, 0));
    _mMouth.copy(_mHead).multiply(makePivotRot(PIVOTS_LDU.mouth, rig.mouthX, 0, 0));

    _mHat.copy(_mHead);
    if (rig.hatTipX !== 0) {
      _mHat.multiply(makePivotRot(PIVOTS_LDU.hat_tip, rig.hatTipX, 0, 0));
    }
    if (rig.hatY !== 0 || rig.hatFlipX !== 0) {
      _mHat.multiply(_mTmp.makeTranslation(0, rig.hatY, 0));
      _mHat.multiply(makePivotRot(PIVOTS_LDU.hat_flip, rig.hatFlipX, 0, 0));
    }

    const torsoShoulder = makeTorsoBendMat(BIEG.schulter, rig.torsoX, rig.torsoZ);
    _mArmL.copy(torsoShoulder).multiply(makePivotRot(PIVOTS_LDU.arm_L, 0, rig.armLY, rig.armLZ));
    _mArmR.copy(torsoShoulder).multiply(makePivotRot(PIVOTS_LDU.arm_R, 0, rig.armRY, rig.armRZ));

    const zeroMat = new THREE.Matrix4().makeScale(0, 0, 0);
    const brickAnimMat = new Array(brickRecords.length);

    /* Nach dem Aufbau: Verdecktes gar nicht mehr zeichnen, die Landschaft steht still */
    const sparen = !isBuild && !state.allesZeichnen, fest = sparen && ruhe;
    shapePools.concat(studPools).forEach(function (p) { p.mesh.count = sparen ? p.nSicht : p.list.length; });

    /* 1) Steine aktualisieren */
    for (let i = 0; i < brickRecords.length; i++) {
      const r = brickRecords[i];
      if (sparen && (r.innen || (fest && r.statisch))) continue;
      let vis = 1.0, fallY = 0.0, scaleF = 1.0;

      if (isBuild) {
        const t0 = state.fast ? r.tStartFast : r.tStartSlow;
        const win = state.fast ? 0.14 : 0.055;
        const u = (prog - t0) / win;
        if (u <= 0) {
          vis = 0;
        } else if (u < 1) {
          if (state.reduce) {
            scaleF = 0.25 + 0.75 * easeInOut(u);
          } else {
            const drop = 1 - easeOutBack(u);
            fallY = drop * 48 * LDU; /* ca. 2 Steinhoehen Fallhoehe */
            scaleF = clamp(u * 4, 0.2, 1.0);
          }
        } else if (!r.landed) {
          r.landed = true;
          playBrickClick(i);
          if (state.tier > 0 && (state.fast ? (i % 5 === 0) : (i % 2 === 0))) {
            spawnDustAt(r.baseMat);
          }
        }
      }

      if (vis <= 0) {
        brickAnimMat[i] = null;
        shapePools[r.poolIdx].mesh.setMatrixAt(r.instIdx, zeroMat);
        continue;
      }

      /* Baugruppen-Matrix anwenden */
      if (r.group <= 2) {
        _mWork.identity();
      } else if (r.group === 3) {
        _mWork.copy(makeTorsoBendMat(r.lduY, rig.torsoX, rig.torsoZ));
      } else if (r.group === 4) {
        _mWork.copy(_mYaw);
      } else if (r.group === 5) {
        _mWork.copy(_mHead);
      } else if (r.group === 6) {
        _mWork.copy(_mMouth);
      } else if (r.group === 7) {
        _mWork.copy(_mHat);
      } else if (r.group === 8) {
        _mWork.copy(_mArmL);
      } else {
        _mWork.copy(_mArmR);
      }

      if (fallY !== 0 || scaleF !== 1.0) {
        _mFall.makeTranslation(0, fallY, 0);
        _mWork.premultiply(_mFall);
      }

      brickAnimMat[i] = _mWork.clone(); r.groesse = scaleF;
      _mTmp.copy(_mWork).multiply(r.baseMat);
      if (scaleF !== 1.0) {
        _mTmp.scale(_vTmp.set(scaleF, scaleF, scaleF));
      }
      shapePools[r.poolIdx].mesh.setMatrixAt(r.instIdx, _mTmp);
    }

    for (let s = 0; s < shapePools.length; s++) {
      if (!(fest && shapePools[s].statisch)) shapePools[s].mesh.instanceMatrix.needsUpdate = true;
    }

    /* 2) Noppen synchronisieren (bei Tier 0 nur obere/sichtbare Noppen) */
    const hideInnerStuds = (state.tier === 0);
    studPools.forEach(function (p) {
      if (fest && p.statisch) return;
      for (let k = 0; k < p.mesh.count; k++) {
        const se = p.list[k], bm = brickAnimMat[se.brickIdx];
        if (!bm || (hideInnerStuds && (k % 2 === 1))) p.mesh.setMatrixAt(k, zeroMat);
        else {
          const r = brickRecords[se.brickIdx], g = r.groesse;
          _mTmp.copy(bm);
          if (g !== 1) { /* Stein waechst beim Fallen: Noppe waechst um denselben Punkt mit, sonst schwebt sie daneben */
            const q = r.baseMat.elements;
            _mFall.makeScale(g, g, g).setPosition(q[12] * (1 - g), q[13] * (1 - g), q[14] * (1 - g)); _mTmp.multiply(_mFall);
          }
          _mTmp.multiply(se.baseMat); p.mesh.setMatrixAt(k, _mTmp);
        }
      }
      p.mesh.instanceMatrix.needsUpdate = true;
    });
    ruhe = sparen;

    return rig;
  }

  /* --------------------------------------------------------------------------
   * Partikel: Schneestaub (3D) & Funken / Sprechblase / ZZZ (2D HUD-Overlay)
   * -------------------------------------------------------------------------- */
  function spawnDustAt(mat4) {
    if (state.dustPuffs.length > 84) return;
    _vTmp.setFromMatrixPosition(mat4);
    const count = state.tier === 2 ? 3 : 1;
    for (let i = 0; i < count; i++) {
      const a = Math.random() * Math.PI * 2;
      const spd = 0.025 + Math.random() * 0.035;
      state.dustPuffs.push({
        x: _vTmp.x, y: _vTmp.y, z: _vTmp.z,
        vx: Math.cos(a) * spd, vy: 0.02 + Math.random() * 0.025, vz: Math.sin(a) * spd,
        life: 1.0
      });
    }
  }

  function updateDust(dt) {
    const zero = new THREE.Matrix4().makeScale(0, 0, 0);
    const m = new THREE.Matrix4();
    const keep = [];
    for (let i = 0; i < state.dustPuffs.length; i++) {
      const p = state.dustPuffs[i];
      p.life -= dt * 2.2;
      if (p.life <= 0) continue;
      p.x += p.vx * dt; p.y += p.vy * dt; p.z += p.vz * dt;
      p.vy -= 0.06 * dt;
      keep.push(p);
    }
    state.dustPuffs = keep;
    for (let i = 0; i < 96; i++) {
      if (i < keep.length) {
        const p = keep[i];
        const s = Math.sin(p.life * Math.PI) * 1.3;
        m.makeTranslation(p.x, p.y, p.z).scale(_vTmp.set(s, s, s));
        dustSystem.setMatrixAt(i, m);
      } else {
        dustSystem.setMatrixAt(i, zero);
      }
    }
    dustSystem.instanceMatrix.needsUpdate = true;
  }

  function project3DToScreen(x, y, z) {
    _vTmp.set(x, y, z).project(camera);
    const w = hudCanvas.width, h = hudCanvas.height;
    return [(_vTmp.x * 0.5 + 0.5) * w, (-_vTmp.y * 0.5 + 0.5) * h, _vTmp.z];
  }

  function spawnSparks() {
    if (!hudCanvas || state.stumm) return;
    const p3 = lduToThreePt(0, -400, 0);
    const s = project3DToScreen(p3[0], p3[1], p3[2]);
    const cols = ['#F6C343', '#D7263D', '#FFFFFF', '#A5CA18'];
    const n = state.reduce ? 10 : 24;
    for (let i = 0; i < n; i++) {
      const a = Math.random() * Math.PI * 2;
      const v = 90 + Math.random() * 210;
      state.sparks.push({
        x: s[0], y: s[1],
        vx: Math.cos(a) * v, vy: Math.sin(a) * v - 90,
        r: 3 + Math.random() * 4.5,
        c: cols[i % cols.length],
        life: 1.0
      });
    }
  }

  function drawHud(rig, dt) {
    if (!hudCtx || !hudCanvas) return;
    const w = hudCanvas.width, h = hudCanvas.height;
    hudCtx.clearRect(0, 0, w, h);

    /* Funken */
    const nextSparks = [];
    for (let i = 0; i < state.sparks.length; i++) {
      const p = state.sparks[i];
      p.life -= dt * 1.15;
      if (p.life <= 0) continue;
      p.x += p.vx * dt; p.y += p.vy * dt; p.vy += 320 * dt;
      hudCtx.save();
      hudCtx.globalAlpha = clamp(p.life, 0, 1);
      hudCtx.fillStyle = p.c;
      hudCtx.beginPath();
      hudCtx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
      hudCtx.fill();
      hudCtx.restore();
      nextSparks.push(p);
    }
    state.sparks = nextSparks;

    /* Sprechblase (exakter App-Stil: weiss, dunkelblauer Rahmen #0B1C36, Montserrat 800) */
    if (rig.bubAlpha > 0.02 && state.speechText) {
      const hp = lduToThreePt(BLASE[0], BLASE[1], BLASE[2]);
      const anchor = project3DToScreen(hp[0], hp[1], hp[2]);
      if (anchor[2] < 1.0) {
        const dpr = renderer.getPixelRatio();
        const maxW = Math.min(w * 0.72, 310 * dpr);
        const padX = 16 * dpr, padY = 12 * dpr;
        const fontSize = Math.round(clamp(15 * dpr, 13, 30));
        hudCtx.font = '800 ' + fontSize + 'px Montserrat, -apple-system, BlinkMacSystemFont, sans-serif';

        /* Wortumbruch */
        const words = state.speechText.split(' ');
        const lines = [];
        let cur = '';
        for (let i = 0; i < words.length; i++) {
          const test = cur ? (cur + ' ' + words[i]) : words[i];
          if (hudCtx.measureText(test).width > maxW - padX * 2 && cur) {
            lines.push(cur); cur = words[i];
          } else { cur = test; }
        }
        if (cur) lines.push(cur);

        let textW = 0;
        for (let i = 0; i < lines.length; i++) {
          textW = Math.max(textW, hudCtx.measureText(lines[i]).width);
        }
        const bw = textW + padX * 2;
        const lineH = fontSize * 1.28;
        const bh = lines.length * lineH + padY * 2;
        const bx = clamp(anchor[0] - bw * 0.25, 12 * dpr, w - bw - 12 * dpr);
        const by = clamp(anchor[1] - bh - 24 * dpr, 56 * dpr, h - bh - 90 * dpr);
        const rad = 18 * dpr;

        hudCtx.save();
        hudCtx.globalAlpha = clamp(rig.bubAlpha, 0, 1);
        hudCtx.translate(bx + bw * 0.25, by + bh);
        const sc = 0.5 + 0.5 * clamp(rig.bubAlpha, 0, 1.12);
        hudCtx.scale(sc, sc);
        hudCtx.translate(-(bx + bw * 0.25), -(by + bh));

        hudCtx.fillStyle = '#FFFFFF';
        hudCtx.strokeStyle = '#0B1C36';
        hudCtx.lineWidth = 3 * dpr;
        hudCtx.beginPath();
        if (hudCtx.roundRect) hudCtx.roundRect(bx, by, bw, bh, rad);
        else hudCtx.rect(bx, by, bw, bh);
        hudCtx.fill();
        hudCtx.stroke();

        /* Sprechblasen-Spitze Richtung Kopf */
        const tx = clamp(anchor[0], bx + 20 * dpr, bx + bw - 20 * dpr);
        hudCtx.beginPath();
        hudCtx.moveTo(tx - 9 * dpr, by + bh - 1);
        hudCtx.lineTo(tx - 4 * dpr, by + bh + 16 * dpr);
        hudCtx.lineTo(tx + 9 * dpr, by + bh - 1);
        hudCtx.closePath();
        hudCtx.fill();
        hudCtx.stroke();
        hudCtx.fillStyle = '#FFFFFF';
        hudCtx.fillRect(tx - 9 * dpr, by + bh - 4 * dpr, 18 * dpr, 6 * dpr);

        hudCtx.fillStyle = '#0B1C36';
        hudCtx.textBaseline = 'top';
        hudCtx.textAlign = 'left';
        for (let i = 0; i < lines.length; i++) {
          hudCtx.fillText(lines[i], bx + padX, by + padY + i * lineH);
        }
        hudCtx.restore();
      }
    }

    /* Z Z Z beim Einschlafen (empty) */
    if (rig.zzzAlpha > 0.02) {
      const zp = lduToThreePt(30, -350, 0);
      const a = project3DToScreen(zp[0], zp[1], zp[2]);
      const dpr = renderer.getPixelRatio();
      hudCtx.save();
      hudCtx.textAlign = 'center';
      hudCtx.fillStyle = '#FFFFFF';
      hudCtx.strokeStyle = '#0B1C36';
      hudCtx.lineWidth = 3.5 * dpr;
      for (let i = 0; i < 3; i++) {
        const q = ((state.animT * 0.45) + i / 3) % 1;
        const zx = a[0] + (16 + q * 58 + Math.sin(q * 6 + i) * 8) * dpr;
        const zy = a[1] - (10 + q * 95) * dpr;
        const sz = Math.round((16 + q * 20) * dpr);
        hudCtx.globalAlpha = rig.zzzAlpha * Math.sin(Math.PI * q);
        hudCtx.font = '900 ' + sz + 'px "Archivo Black", Montserrat, sans-serif';
        hudCtx.strokeText('Z', zx, zy);
        hudCtx.fillText('Z', zx, zy);
      }
      hudCtx.restore();
    }
  }

  /* --------------------------------------------------------------------------
   * Homographie arH (900x1210 TEX -> CSS-px) -> 3D-Kamerapose (echte Deckelmasse)
   * -------------------------------------------------------------------------- */
  function decomposePoseFromHomography(H, viewW, viewH) {
    if (!H || H.length !== 9 || !viewW || !viewH) return null;

    /* 1) Homographie von physischen Deckel-Metern (X rechts, Z Richtung untere Kante) -> CSS-px
     *    TEX-Ursprung des Schneemanns: (ax, ay) = cfg.lidAnchorTex
     *    u_tex = ax + X_m * (1000 / SX_MM)
     *    v_tex = ay + Z_m * (1000 / SY_MM) */
    const ax = cfg.lidAnchorTex[0], ay = cfg.lidAnchorTex[1];
    const kx = 1000.0 / SX_MM;
    const kz = 1000.0 / SY_MM;

    /* Spalten der Welt-Homographie Hw = H * [[kx,0,ax],[0,kz,ay],[0,0,1]] */
    const h1x = H[0] * kx, h1y = H[3] * kx, h1w = H[6] * kx;
    const h2x = H[1] * kz, h2y = H[4] * kz, h2w = H[7] * kz;
    const h3x = H[0] * ax + H[1] * ay + H[2];
    const h3y = H[3] * ax + H[4] * ay + H[5];
    const h3w = H[6] * ax + H[7] * ay + H[8];
    if (Math.abs(h3w) < 1e-8) return null;

    /* 2) Brennweite f aus Orthogonalitaet (h1^T K^-T K^-1 h2 = 0) schaetzen, sonst Standard */
    const cx = viewW * 0.5, cy = viewH * 0.5;
    const d1x = h1x - cx * h1w, d1y = h1y - cy * h1w;
    const d2x = h2x - cx * h2w, d2y = h2y - cy * h2w;
    const num = -(d1x * d2x + d1y * d2y);
    const den = h1w * h2w;
    let f = Math.max(viewW, viewH) * 1.05; /* Standard-Smartphone-Brennweite (~50 Grad FOV) */
    if (Math.abs(den) > 1e-7) {
      const f2 = num / den;
      const fMin = Math.max(viewW, viewH) * 0.62;
      const fMax = Math.max(viewW, viewH) * 1.95;
      if (f2 > fMin * fMin && f2 < fMax * fMax) {
        f = Math.sqrt(f2);
      }
    }

    /* 3) K^-1 * Hw (Kamera-Koordinaten: +X rechts, +Y unten, +Z vorwaerts) */
    const c1 = new THREE.Vector3(d1x / f, d1y / f, h1w);
    const c2 = new THREE.Vector3(d2x / f, d2y / f, h2w);
    const c3 = new THREE.Vector3((h3x - cx * h3w) / f, (h3y - cy * h3w) / f, h3w);

    const n1 = c1.length(), n2 = c2.length();
    if (n1 < 1e-6 || n2 < 1e-6) return null;
    const lam = 2.0 / (n1 + n2);

    const r1 = c1.clone().multiplyScalar(lam);
    const r2 = c2.clone().multiplyScalar(lam);
    const tCam = c3.clone().multiplyScalar(lam);

    /* Sicherstellen, dass Deckel vor der Kamera liegt (+Z in OpenCV-Kamera) */
    if (tCam.z < 0) { r1.negate(); r2.negate(); tCam.negate(); }

    /* Orthonormierung (r1 = Welt +X, r3 = Welt +Z, r2_up = Welt +Y = r3 x r1) */
    r1.normalize();
    r2.addScaledVector(r1, -r1.dot(r2)).normalize();
    const rUp = new THREE.Vector3().crossVectors(r2, r1).normalize(); /* zeigt aus dem Deckel nach oben! */

    /* Welt->OpenCV-Kamera Matrix R_ocv hat Spalten [r1, rUp, r2] (Welt X, Y, Z)
     * OpenCV (+Y unten, +Z vorn) -> Three.js Kamera (+Y oben, -Z vorn): diag(1, -1, -1) */
    const flip = new THREE.Matrix4().makeScale(1, -1, -1);
    const mW2C = new THREE.Matrix4().set(
      r1.x, rUp.x, r2.x, tCam.x,
      r1.y, rUp.y, r2.y, tCam.y,
      r1.z, rUp.z, r2.z, tCam.z,
      0,    0,     0,    1
    );
    mW2C.premultiply(flip);
    const mC2W = mW2C.clone().invert();

    const pos = new THREE.Vector3();
    const quat = new THREE.Quaternion();
    const sc = new THREE.Vector3();
    mC2W.decompose(pos, quat, sc);

    /* Plausibilitaet pruefen (Abstand 10 cm .. 3,5 m) */
    const dist = pos.length();
    if (!isFinite(dist) || dist < 0.08 || dist > 3.5) return null;

    const fovDeg = clamp(2 * Math.atan(viewH / (2 * f)) * 180 / Math.PI, 24, 78);
    return { pos: pos, quat: quat, fov: fovDeg };
  }

  /* 2.1: 3D-Ansicht der App – Blick kommt von aussen, das Modell sitzt mittig im freien Raum (rahmen in CSS-px) */
  function blickKamera(b) {
    const w = glCanvas.clientWidth || global.innerWidth, h = glCanvas.clientHeight || global.innerHeight, r = b.rahmen || { x: 0, y: 0, w: w, h: h };
    const tv = Math.tan(12 * Math.PI / 180), d = Math.max(0.235 / (tv * r.w / h), 0.222 / (tv * r.h / h)) / (b.zoom || 1), cp = Math.cos(b.pitch), ty = b.ty;
    camera.position.set(Math.sin(b.yaw) * cp * d, ty + Math.sin(b.pitch) * d, Math.cos(b.yaw) * cp * d);
    camera.lookAt(0, ty, 0);
    camera.fov = 24; camera.aspect = w / h;
    camera.setViewOffset(w, h, w / 2 - (r.x + r.w / 2), h / 2 - (r.y + r.h / 2), w, h);
  }

  function updateCamera(dt) {
    if (state.blick) { blickKamera(state.blick); return; }
    if (state.hasArPose && state.targetPos && state.targetQuat) {
      const alpha = 1 - Math.exp(-dt * 14.0); /* sanfte Glaettung wie heutige Ausrichtung */
      if (!state.smoothPos) {
        state.smoothPos = state.targetPos.clone();
        state.smoothQuat = state.targetQuat.clone();
      } else {
        state.smoothPos.lerp(state.targetPos, alpha);
        state.smoothQuat.slerp(state.targetQuat, alpha);
      }
      camera.position.copy(state.smoothPos);
      camera.quaternion.copy(state.smoothQuat);
      if (Math.abs(camera.fov - state.targetFov) > 0.1) {
        camera.fov = lerp(camera.fov, state.targetFov, alpha);
        camera.updateProjectionMatrix();
      }
    } else {
      /* Ohne Kamera: feste virtuelle Kamera ca. 35 Grad schraeg von vorn auf den Deckel */
      const targetY = 0.085;
      const dist = state.orbitDist;
      const pitch = clamp(state.orbitPitch, 0.08, 1.48);
      const yaw = state.orbitYaw;
      camera.position.set(
        Math.sin(yaw) * Math.cos(pitch) * dist,
        targetY + Math.sin(pitch) * dist,
        Math.cos(yaw) * Math.cos(pitch) * dist
      );
      camera.lookAt(0, targetY, 0);
      if (Math.abs(camera.fov - 42) > 0.2) {
        camera.fov = 42;
        camera.updateProjectionMatrix();
      }
    }
  }

  /* --------------------------------------------------------------------------
   * Adaptive Qualitaetsstufen (Ziel 60 fps, mind. 30 fps)
   * -------------------------------------------------------------------------- */
  function applyQualityTier(tier) {
    state.tier = clamp(tier, 0, 2);
    if (!renderer || !dirLight) return;
    const dprMax = state.tier === 2 ? 2.0 : (state.tier === 1 ? 1.5 : 1.0);
    const dpr = Math.min(global.devicePixelRatio || 1, dprMax);
    renderer.setPixelRatio(dpr);
    renderer.shadowMap.enabled = (state.tier === 2);
    dirLight.castShadow = (state.tier === 2);
    if (shadowPlane) shadowPlane.visible = (state.tier === 2);
    if (glCanvas) resize(glCanvas.clientWidth || global.innerWidth, glCanvas.clientHeight || global.innerHeight);
  }

  function monitorPerformance(dt) {
    if (state.qualityMode !== 'auto' || dt <= 0.001 || dt > 0.5) return;
    const fps = 1 / dt;
    state.fpsSamples.push(fps);
    if (state.fpsSamples.length > 45) state.fpsSamples.shift();
    let sum = 0;
    for (let i = 0; i < state.fpsSamples.length; i++) sum += state.fpsSamples[i];
    state.fpsAvg = sum / state.fpsSamples.length;

    state.tierEvalTimer += dt;
    if (state.tierEvalTimer >= 2.2 && state.fpsSamples.length >= 25) {
      state.tierEvalTimer = 0;
      if (state.tier === 2 && state.fpsAvg < 42) applyQualityTier(1);
      else if (state.tier === 1 && state.fpsAvg < 28) applyQualityTier(0);
    }
  }

  /* --------------------------------------------------------------------------
   * Render-Loop
   * -------------------------------------------------------------------------- */
  function frame(nowMs) {
    if (!state.running) return;
    state.rafId = requestAnimationFrame(frame);
    const dt = state.lastFrameMs ? clamp((nowMs - state.lastFrameMs) / 1000, 0.001, 0.1) : 0.016;
    state.lastFrameMs = nowMs;

    monitorPerformance(dt);

    if (state.phase === 'build') {
      state.buildT += dt;
      if (state.buildT >= state.buildDur) {
        state.phase = 'anim';
        state.animT = 0;
        startSpeechForCurrent();
        if (state.onDone) state.onDone();
      }
    } else if (state.phase === 'anim') {
      state.animT += dt;
    }

    updateCamera(dt);
    updateKiste(dt);
    const rig = updateSnowmanPose();
    updateDust(dt);
    renderer.render(scene, camera);
    drawHud(rig, dt);
  }

  function resize(w, h) {
    if (!renderer || !camera || !w || !h) return;
    const dprMax = state.tier === 2 ? 2.0 : (state.tier === 1 ? 1.5 : 1.0);
    const dpr = Math.min(global.devicePixelRatio || 1, dprMax);
    renderer.setPixelRatio(dpr);
    renderer.setSize(w, h, false);
    camera.aspect = w / h;
    camera.updateProjectionMatrix();
    if (hudCanvas) {
      hudCanvas.width = Math.round(w * dpr);
      hudCanvas.height = Math.round(h * dpr);
    }
  }

  /* --------------------------------------------------------------------------
   * Initialisierung & Three.js-Loader (lokal, ohne CDN!)
   * -------------------------------------------------------------------------- */
  function loadThreeLibrary() {
    if (global.THREE && global.THREE.WebGLRenderer) {
      return Promise.resolve(global.THREE);
    }
    return import(/* webpackIgnore: true */ new URL(cfg.threeUrl, global.location.href).href)
      .then(function (mod) { return mod.default || mod; });
  }

  function createCanvases() {
    const existing = document.getElementById('ar3d');
    if (existing && existing.tagName === 'CANVAS') {
      glCanvas = existing;
    } else {
      glCanvas = document.createElement('canvas');
      glCanvas.id = 'ar3d';
      glCanvas.style.cssText = 'position:fixed;inset:0;width:100%;height:100%;pointer-events:none;z-index:12;display:none;';
      (cfg.mountEl || document.body).appendChild(glCanvas);
    }
    hudCanvas = document.getElementById('ar3dHud');
    if (!hudCanvas) {
      hudCanvas = document.createElement('canvas');
      hudCanvas.id = 'ar3dHud';
      hudCanvas.style.cssText = 'position:fixed;inset:0;width:100%;height:100%;pointer-events:none;z-index:13;display:none;';
      glCanvas.parentNode.insertBefore(hudCanvas, glCanvas.nextSibling);
    }
    hudCtx = hudCanvas.getContext('2d');
  }

  function initInternal() {
    if (!hasWebGL2()) {
      return Promise.reject(new Error('WebGL 2 nicht verfuegbar'));
    }
    return Promise.all([loadThreeLibrary(), loadTonJson()]).then(function (res) {
      THREE = res[0];
      if (!THREE || !THREE.WebGLRenderer) throw new Error('three.js nicht geladen');
      initKinematics();
      createCanvases();

      const ctx = glCanvas.getContext('webgl2', { alpha: true, antialias: true, powerPreference: 'high-performance' });
      if (!ctx) throw new Error('WebGL 2 Kontext fehlgeschlagen');

      renderer = new THREE.WebGLRenderer({ canvas: glCanvas, context: ctx, alpha: true, antialias: true });
      renderer.outputColorSpace = THREE.SRGBColorSpace;
      renderer.toneMapping = THREE.NeutralToneMapping;
      renderer.toneMappingExposure = 1.0;
      renderer.shadowMap.enabled = true;
      renderer.shadowMap.type = THREE.PCFSoftShadowMap;
      renderer.setClearColor(0x000000, 0);

      buildScene();
      applyQualityTier(2);
      resize(glCanvas.clientWidth || global.innerWidth, glCanvas.clientHeight || global.innerHeight);

      global.addEventListener('resize', function () {
        if (glCanvas) resize(glCanvas.clientWidth || global.innerWidth, glCanvas.clientHeight || global.innerHeight);
      });

      state.available = true;
      state.initialized = true;
      return SM3D;
    });
  }

  /* --------------------------------------------------------------------------
   * Oeffentliche API: window.SM3D
   * -------------------------------------------------------------------------- */
  let readyPromise = null;

  const SM3D = {
    version: '2.1',
    get available() { return state.available; },
    get ready() {
      if (!readyPromise) readyPromise = initInternal();
      return readyPromise;
    },

    configure: function (opts) {
      if (!opts) return;
      if (opts.tonBase) cfg.tonBase = opts.tonBase;
      if (opts.threeUrl) cfg.threeUrl = opts.threeUrl;
      if (opts.lidAnchorTex) cfg.lidAnchorTex = opts.lidAnchorTex;
      if (opts.mountEl) cfg.mountEl = opts.mountEl;
    },

    unlockAudio: function () {
      const ctx = ensureAudioCtx();
      if (ctx && audio.tonData && audio.tonData.klick && !audio.klickBuffer) {
        fetchAudioBuffer(audio.tonData.klick).then(function (b) { if (b) audio.klickBuffer = b; });
      }
    },

    start: function (mood, opts) {
      opts = opts || {};
      return SM3D.ready.then(function () {
        SM3D.unlockAudio();
        stopSpeech();
        state.mood = (mood === 'empty' || mood === 'unpacked') ? mood : 'full';
        state.day = Number(opts.day) || 1;
        state.eveLine = Number(opts.eveLine) || 1;
        state.reduce = !!opts.reduce;
        state.stumm = !!opts.stumm;
        state.fast = !!opts.fast;
        state.onDuck = typeof opts.onDuck === 'function' ? opts.onDuck : null;
        state.onDone = typeof opts.onDone === 'function' ? opts.onDone : null;

        state.buildDur = state.reduce ? (state.fast ? 1.5 : 6.0) : (state.fast ? 3.0 : 17.0);
        state.buildT = 0;
        state.animT = 0;
        state.phase = 'build';
        state.lastHopIdx = -1;
        state.lastTipIdx = -1;
        state.sparks = [];
        state.dustPuffs = [];
        state.speechText = '';
        for (let i = 0; i < brickRecords.length; i++) brickRecords[i].landed = false;
        if (opts.fertig) { /* 2.1: ohne Aufbau, gleich in Bewegung */
          for (let i = 0; i < brickRecords.length; i++) brickRecords[i].landed = true;
          state.buildT = state.buildDur; state.phase = 'anim'; ruhe = false; startSpeechForCurrent();
        }

        if (glCanvas) glCanvas.style.display = 'block';
        if (hudCanvas) hudCanvas.style.display = 'block';
        resize(glCanvas.clientWidth || global.innerWidth, glCanvas.clientHeight || global.innerHeight);

        state.running = true;
        state.lastFrameMs = 0;
        cancelAnimationFrame(state.rafId);
        state.rafId = requestAnimationFrame(frame);
      });
    },

    stop: function () {
      state.running = false;
      state.kisteSoll = state.kisteIst = 0;
      if (kiste) kiste.visible = false;
      state.phase = 'idle';
      cancelAnimationFrame(state.rafId);
      stopSpeech();
      if (hudCtx && hudCanvas) hudCtx.clearRect(0, 0, hudCanvas.width, hudCanvas.height);
      if (renderer && scene && camera) renderer.clear();
      if (glCanvas) glCanvas.style.display = 'none';
      if (hudCanvas) hudCanvas.style.display = 'none';
    },

    skipBuild: function () {
      if (!state.running || state.phase !== 'build') return false;
      for (let i = 0; i < brickRecords.length; i++) brickRecords[i].landed = true;
      state.buildT = state.buildDur;
      state.phase = 'anim';
      state.animT = 0;
      startSpeechForCurrent();
      if (state.onDone) state.onDone();
      return true;
    },

    /* 2.1: Blick der 3D-Ansicht {yaw,pitch,zoom,ty,rahmen:{x,y,w,h}}; null = zurueck zur Kiste (Scan) */
    setBlick: function (b) {
      state.blick = b || null;
      if (!b && camera) { camera.clearViewOffset(); camera.fov = 42; camera.updateProjectionMatrix(); state.smoothPos = null; }
    },

    /* 2.1: gezeichnete Kiste unter dem Deckel ein- und ausblenden (nur das obere Drittel, nach unten auslaufend) */
    setKiste: function (an, farbe, sofort) {
      if (an) baueKiste(farbe || '#FFFFFF');
      state.kisteSoll = an ? 1 : 0;
      if (sofort) state.kisteIst = state.kisteSoll;
    },

    /* 2.1: Stimme und Sprechblase aus, die Bewegung laeuft weiter */
    stille: function () { stopSpeech(); state.stumm = true; state.speechText = ''; },
    /* 2.1: Standbild (Zeichenflaeche direkt nach dem Zeichnen) */
    foto: function () { if (!renderer || !state.running) return null; renderer.render(scene, camera); return glCanvas; },

    get aufbau() { return state.phase === 'build' ? clamp(state.buildT / state.buildDur, 0, 1) : 1; },
    get laeuft() { return state.running; },

    setPose: function (H, viewW, viewH) {
      if (!state.initialized) return;
      if (!H) {
        state.hasArPose = false;
        return;
      }
      const vw = viewW || (glCanvas ? glCanvas.clientWidth : global.innerWidth);
      const vh = viewH || (glCanvas ? glCanvas.clientHeight : global.innerHeight);
      const res = decomposePoseFromHomography(H, vw, vh);
      if (res) {
        state.hasArPose = true;
        state.targetPos = res.pos;
        state.targetQuat = res.quat;
        state.targetFov = res.fov;
      }
    },

    setLight: function (faktor) {
      let r = 1, g = 1, b = 1;
      if (typeof faktor === 'number' && isFinite(faktor)) {
        r = g = b = faktor;
      } else if (Array.isArray(faktor) && faktor.length >= 3) {
        r = faktor[0]; g = faktor[1]; b = faktor[2];
      } else if (faktor && typeof faktor === 'object') {
        r = faktor.r !== undefined ? faktor.r : (faktor.fR !== undefined ? faktor.fR : 1);
        g = faktor.g !== undefined ? faktor.g : (faktor.fG !== undefined ? faktor.fG : 1);
        b = faktor.b !== undefined ? faktor.b : (faktor.fB !== undefined ? faktor.fB : 1);
      }
      r = clamp(r, 0.35, 1.65);
      g = clamp(g, 0.35, 1.65);
      b = clamp(b, 0.35, 1.65);
      state.lightRGB = [r, g, b];
      if (!hemiLight || !dirLight) return;

      const lum = 0.299 * r + 0.587 * g + 0.114 * b;
      const cr = clamp(r / Math.max(0.2, lum), 0.75, 1.25);
      const cg = clamp(g / Math.max(0.2, lum), 0.75, 1.25);
      const cb = clamp(b / Math.max(0.2, lum), 0.75, 1.25);

      hemiLight.color.setRGB(clamp(0.97 * cr, 0, 1), clamp(0.98 * cg, 0, 1), clamp(1.0 * cb, 0, 1));
      hemiLight.intensity = 0.45 * lum;
      if (scene) scene.environmentIntensity = 0.46 * lum;
      dirLight.color.setRGB(clamp(1.0 * cr, 0, 1), clamp(0.99 * cg, 0, 1), clamp(0.96 * cb, 0, 1));
      dirLight.intensity = 1.9 * lum;
      if (fillLight) fillLight.intensity = 0.55 * lum;
    },

    previewTag24: function (nr) {
      SM3D.unlockAudio();
      stopSpeech();
      const td = audio.tonData || DEFAULT_TON;
      const arr = td.tag24 || DEFAULT_TON.tag24;
      const item = arr.find(function (e) { return Number(e.nr) === Number(nr); }) || arr[0];
      if (!item) return Promise.resolve(false);
      return fetchAudioBuffer(item.datei).then(function (buf) {
        if (!buf || !audio.ctx) return false;
        const src = audio.ctx.createBufferSource();
        src.buffer = buf;
        src.connect(audio.ctx.destination);
        audio.currentSrc = src;
        src.onended = function () { if (audio.currentSrc === src) audio.currentSrc = null; };
        src.start();
        return true;
      });
    },

    /* Hilfsmethoden fuer Testseite (test.html) */
    setOrbit: function (yaw, pitch, dist) {
      state.hasArPose = false;
      if (typeof yaw === 'number') state.orbitYaw = yaw;
      if (typeof pitch === 'number') state.orbitPitch = clamp(pitch, 0.08, 1.48);
      if (typeof dist === 'number') state.orbitDist = clamp(dist, 0.22, 0.85);
    },

    setQuality: function (mode) {
      if (mode === 'auto') {
        state.qualityMode = 'auto';
        state.fpsSamples = [];
        state.tierEvalTimer = 0;
        applyQualityTier(2);
      } else {
        state.qualityMode = 'manual';
        applyQualityTier(Number(mode));
      }
    },

    setDebug: function (opts) {
      if (!opts) return;
      if (opts.pivots !== undefined && pivotVisGroup) {
        state.showPivots = !!opts.pivots;
        pivotVisGroup.visible = state.showPivots;
      }
      if (opts.xray !== undefined) {
        state.xray = !!opts.xray;
        for (let i = 0; i < activeMaterials.length; i++) {
          activeMaterials[i].transparent = state.xray;
          activeMaterials[i].opacity = state.xray ? 0.42 : 1.0;
          activeMaterials[i].needsUpdate = true;
        }
      }
    },

    getStats: function () {
      const info = renderer ? renderer.info.render : { calls: 0, triangles: 0 };
      return {
        fps: Math.round(state.fpsAvg),
        drawCalls: info.calls,
        triangles: info.triangles,
        tier: state.tier,
        qualityMode: state.qualityMode,
        bricks: brickRecords.length,
        phase: state.phase,
        mood: state.mood,
        speechText: state.speechText
      };
    }
  };

  global.SM3D = SM3D;
})(typeof window !== 'undefined' ? window : this);
