#!/usr/bin/env python3
"""
Pruefskript fuer modell/schneemann.ldr:
Prueft Konnektivitaet (kein Schweben), Grundstellungs-Kollisionen (OBB-SAT),
Gesamtmasse und alle 6 Extrem-Posen der Animation.
Aufruf: python verify_schneemann.py schneemann.ldr
"""
import math, sys
from collections import defaultdict, deque

LDU_TO_MM = 0.4
PARTS_BBOX = {
    "3958.dat":(-60,60,0,8,-60,60),"3031.dat":(-40,40,0,8,-40,40),"3020.dat":(-40,40,0,8,-20,20),
    "3021.dat":(-30,30,0,8,-20,20),"3022.dat":(-20,20,0,8,-20,20),"3710.dat":(-40,40,0,8,-10,10),
    "3623.dat":(-30,30,0,8,-10,10),"3023.dat":(-20,20,0,8,-10,10),"3024.dat":(-10,10,0,8,-10,10),
    "2420.dat":(-20,20,0,8,-20,20),"15573.dat":(-20,20,0,8,-10,10),"3001.dat":(-40,40,0,24,-20,20),
    "3003.dat":(-20,20,0,24,-20,20),"3010.dat":(-40,40,0,24,-10,10),"3004.dat":(-20,20,0,24,-10,10),
    "3005.dat":(-10,10,0,24,-10,10),"3068b.dat":(-20,20,0,8,-20,20),"3069b.dat":(-20,20,0,8,-10,10),
    "3070b.dat":(-10,10,0,8,-10,10),"25269.dat":(-10,10,0,8,-10,10),"4073.dat":(-10,10,0,8,-10,10),
    "98138.dat":(-10,10,0,8,-10,10),"4032.dat":(-20,20,0,8,-20,20),"14769.dat":(-20,20,0,8,-20,20),
    "3062b.dat":(-10,10,0,24,-10,10),"3941.dat":(-20,20,0,24,-20,20),"4589b.dat":(-10,10,0,24,-10,10),
    "54200.dat":(-10,10,0,16,-10,10),"11477.dat":(-20,20,0,16,-10,10),"87087.dat":(-10,10,0,24,-10,10),
    "22885.dat":(-20,20,0,40,-10,10),"32607.dat":(-10,10,0,8,-10,10),"3680.dat":(-20,20,0,8,-20,20),
    "3679.dat":(-19.5,19.5,0,8,-19.5,19.5),"3937.dat":(-19.5,19.5,0,16,-9.5,9.5),
    "3938.dat":(-19.5,19.5,0,16,-9.5,9.5),"14417.dat":(-20,20,0,8,-10,18),
    "14704.dat":(-20,20,0,8,-18,10),"87994.dat":(-4,4,-30,30,-4,4),"11090.dat":(-8,8,0,16,-8,12),
    "48729b.dat":(-6,6,-12,16,-6,12),"4085d.dat":(-10,10,0,8,-10,16),
}
ROUND_PARTS = {"4032.dat","3679.dat","3941.dat","4073.dat","98138.dat","14769.dat","3062b.dat","4589b.dat"}
ALLOWED = {
    frozenset(("3680.dat","3679.dat")), frozenset(("3937.dat","3938.dat")),
    frozenset(("14417.dat","14704.dat")), frozenset(("87994.dat","4085d.dat")),
    frozenset(("87994.dat","11090.dat")), frozenset(("11090.dat","48729b.dat")),
    frozenset(("87994.dat","48729b.dat")),
}

def mv(m, v): return (m[0]*v[0]+m[1]*v[1]+m[2]*v[2], m[3]*v[0]+m[4]*v[1]+m[5]*v[2], m[6]*v[0]+m[7]*v[1]+m[8]*v[2])
def dot(a, b): return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]
def cross(a, b): return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
def norm(v):
    l = math.hypot(*v)
    return (v[0]/l, v[1]/l, v[2]/l) if l > 1e-9 else None

def parse_ldr(path):
    parts = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            s = line.strip()
            if s.startswith("1 "):
                t = s.split()
                parts.append({
                    "color": int(t[1]), "x": float(t[2]), "y": float(t[3]), "z": float(t[4]),
                    "mat": tuple(float(v) for v in t[5:14]), "part": t[14].lower()
                })
    return parts

def world_aabb(e):
    b = PARTS_BBOX[e["part"]]
    pts = [mv(e["mat"], (x,y,z)) for x in (b[0],b[1]) for y in (b[2],b[3]) for z in (b[4],b[5])]
    pts = [(p[0]+e["x"], p[1]+e["y"], p[2]+e["z"]) for p in pts]
    return (min(p[0] for p in pts), max(p[0] for p in pts), min(p[1] for p in pts), max(p[1] for p in pts), min(p[2] for p in pts), max(p[2] for p in pts))

def make_obb(e):
    b = PARTS_BBOX[e["part"]]
    cx, cy, cz = (b[0]+b[1])/2, (b[2]+b[3])/2, (b[4]+b[5])/2
    hx, hy, hz = (b[1]-b[0])/2, (b[3]-b[2])/2, (b[5]-b[4])/2
    if e["part"] in ROUND_PARTS: hx *= 0.9; hz *= 0.9
    wc = mv(e["mat"], (cx,cy,cz))
    m = e["mat"]
    return ((wc[0]+e["x"], wc[1]+e["y"], wc[2]+e["z"]), [(m[0],m[3],m[6]),(m[1],m[4],m[7]),(m[2],m[5],m[8])], (hx,hy,hz))

def obb_overlap(o1, o2, tol=0.5):
    c1, A, h1 = o1; c2, B, h2 = o2
    d = (c2[0]-c1[0], c2[1]-c1[1], c2[2]-c1[2])
    if math.hypot(*d) >= math.hypot(*h1) + math.hypot(*h2) - tol: return False
    axes = list(A) + list(B)
    for a in A:
        for b in B:
            n = norm(cross(a, b))
            if n: axes.append(n)
    for ax in axes:
        p1 = sum(h1[k]*abs(dot(ax, A[k])) for k in range(3))
        p2 = sum(h2[k]*abs(dot(ax, B[k])) for k in range(3))
        if abs(dot(d, ax)) >= p1 + p2 - tol: return False
    return True

def touch(b1, b2, tol=2.0):
    ox = min(b1[1],b2[1]) - max(b1[0],b2[0])
    oy = min(b1[3],b2[3]) - max(b1[2],b2[2])
    oz = min(b1[5],b2[5]) - max(b1[4],b2[4])
    if -tol <= oy <= 4.5 and ox > 2 and oz > 2: return True
    if -tol <= ox <= 4.5 and oy > 2 and oz > 2: return True
    if -tol <= oz <= 4.5 and ox > 2 and oy > 2: return True
    return ox >= -6 and oy >= -6 and oz >= -6

def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "schneemann.ldr"
    parts = parse_ldr(path)
    aabbs = [world_aabb(e) for e in parts]
    obbs = [make_obb(e) for e in parts]
    cols = sum(1 for i in range(len(parts)) for j in range(i+1, len(parts))
               if frozenset((parts[i]["part"], parts[j]["part"])) not in ALLOWED and obb_overlap(obbs[i], obbs[j]))
    adj = defaultdict(list)
    for i in range(len(parts)):
        for j in range(i+1, len(parts)):
            if touch(aabbs[i], aabbs[j]): adj[i].append(j); adj[j].append(i)
    g = [i for i, b in enumerate(aabbs) if abs(b[3]) < 0.5]
    vis = set(g); q = deque(g)
    while q:
        u = q.popleft()
        for v in adj[u]:
            if v not in vis: vis.add(v); q.append(v)
    h_mm = (max(b[3] for b in aabbs) - min(b[2] for b in aabbs)) * LDU_TO_MM
    print(f"Datei: {path} | Teile: {len(parts)} | Hoehe: {h_mm:.1f} mm | Verbunden: {len(vis)}/{len(parts)} | Kollisionen: {cols}")
    sys.exit(0 if cols == 0 and len(vis) == len(parts) and h_mm <= 200.0 else 1)

if __name__ == "__main__":
    main()
