// Adventskiste – kleiner GIF-Leser (eigener Code, ohne Bibliothek). Zerlegt ein GIF in volle Einzelbilder,
// damit ältere Aufnahmen aus „Im Haus“ und GIFs vom Gerät als Szene im Editor landen (App 3.21).
// gifZeiten(u8) → [Dauer je Bild in ms], ohne die Bilder zu entpacken
// gifBilder(u8) → nacheinander {w, h, px (RGBA, wird weiterverwendet: vor dem nächsten Bild kopieren), d}
const u16 = (u, p) => u[p] | u[p + 1] << 8;
const zeit = v => v < 20 ? 100 : v; // wie im Browser: 0 und 10 ms bedeuten „normal“
function kopf(u) {
  if (u.length < 14 || u[0] !== 71 || u[1] !== 73 || u[2] !== 70) throw new Error('kein GIF');
  const f = u[10], n = f & 128 ? 3 * (2 << (f & 7)) : 0;
  return { w: u16(u, 6), h: u16(u, 8), tafel: n ? u.subarray(13, 13 + n) : null, p: 13 + n };
}
function* teile(u, k) { // Blöcke der Datei: je Bild Lage, Tafel, Zeit und wo die Daten beginnen
  let p = k.p, g = { d: 100, t: -1, x: 0 };
  const weiter = () => { while (p < u.length && u[p]) p += u[p] + 1; p++; };
  while (p < u.length) {
    const b = u[p++];
    if (b === 0x3B) return;
    if (b === 0x21) { if (u[p++] === 0xF9) { const f = u[p + 1]; g = { x: f >> 2 & 7, t: f & 1 ? u[p + 4] : -1, d: zeit(u16(u, p + 2) * 10) }; } weiter(); continue; }
    if (b !== 0x2C) return;
    const t = { X: u16(u, p), Y: u16(u, p + 2), W: u16(u, p + 4), H: u16(u, p + 6), ...g }, f = u[p + 8]; p += 9;
    t.tafel = k.tafel; t.quer = !!(f & 64);
    if (f & 128) { const n = 3 * (2 << (f & 7)); t.tafel = u.subarray(p, p + n); p += n; }
    t.min = u[p++]; t.p = p; weiter(); yield t; g = { d: 100, t: -1, x: 0 };
  }
}
function lzw(u, p, min, n) {
  const out = new Uint8Array(n), pre = new Uint16Array(4096), suf = new Uint8Array(4096), st = new Uint8Array(4097), clear = 1 << min, end = clear + 1;
  for (let i = 0; i < clear; i++) suf[i] = i;
  let bits = 0, acc = 0, size = min + 1, next = end + 1, old = -1, first = 0, o = 0, left = u[p++];
  while (o < n) {
    while (bits < size) { if (!left) { left = u[p++]; if (!left) return out; } acc |= u[p++] << bits; bits += 8; left--; if (p > u.length) return out; }
    let c = acc & (1 << size) - 1; acc >>>= size; bits -= size;
    if (c === clear) { size = min + 1; next = end + 1; old = -1; continue; }
    if (c === end) break;
    if (old < 0) { out[o++] = first = suf[c]; old = c; continue; }
    const neu = c; let s = 0;
    if (c >= next) { st[s++] = first; c = old; }
    while (c > end) { st[s++] = suf[c]; c = pre[c]; }
    st[s++] = first = suf[c];
    if (next < 4096) { pre[next] = old; suf[next++] = first; if (next === 1 << size && size < 12) size++; }
    old = neu; while (s && o < n) out[o++] = st[--s];
  }
  return out;
}
export const gifZeiten = u => [...teile(u, kopf(u))].map(t => t.d);
export function* gifBilder(u) {
  const k = kopf(u), { w, h } = k, px = new Uint8ClampedArray(w * h * 4);
  for (const t of teile(u, k)) {
    const ix = lzw(u, t.p, t.min, t.W * t.H), T = t.tafel || new Uint8Array(768), vor = t.x === 3 ? px.slice() : null, z = [];
    if (t.quer) for (const [a, s] of [[0, 8], [4, 8], [2, 4], [1, 2]]) for (let y = a; y < t.H; y += s) z.push(y);
    for (let r = 0; r < t.H; r++) { const y = t.Y + (t.quer ? z[r] : r); if (y >= h) continue;
      for (let x = 0; x < t.W; x++) { const c = ix[r * t.W + x]; if (c === t.t || t.X + x >= w) continue; const o = (y * w + t.X + x) * 4, q = c * 3; px[o] = T[q]; px[o + 1] = T[q + 1]; px[o + 2] = T[q + 2]; px[o + 3] = 255; } }
    yield { w, h, px, d: t.d };
    if (vor) px.set(vor); else if (t.x === 2) for (let y = t.Y; y < Math.min(h, t.Y + t.H); y++) px.fill(0, (y * w + t.X) * 4, (y * w + Math.min(w, t.X + t.W)) * 4);
  }
}
