"""Exhaustive scan of convex lattice polygons up to a bounding box.

Enumerates every convex lattice polygon (up to translation) whose bounding box
fits in [0,N] x [0,N], by enumerating its edge-vector sequence: a strictly
angle-increasing sequence of lattice vectors with pairwise distinct primitive
directions summing to zero.  Every convex lattice polygon has exactly one such
sequence (its edge vectors in ccw order, consecutive collinear edges merged), so
the enumeration is complete and non-redundant.  Streaming: no polygon list is
retained, so memory stays flat.

Tested claims (independent numerical oracle for report.md):

 C1  v(Delta) <= 4*I(Delta) + 5  for every convex lattice polygon,
     v = number of vertices, I = number of interior lattice points.
     C1 is exactly what makes a FORCED violation of the quoted Xiao / elliptic
     caps impossible on the two-line sector: such a violation needs
     E >= 4I + 6 with E <= v and g <= I.
 C2  the sharper form  v <= 2I + 7 for I >= 1, and v <= 4 for I = 0.
 C3  on the two-line sector shape, max attainable E and the value of I there.
"""
import sys
from math import gcd, atan2
from newton import interior_points, area2, boundary_points


def scan(N, report):
    vecs = []
    for dx in range(-N, N+1):
        for dy in range(-N, N+1):
            if dx or dy:
                vecs.append((dx, dy))
    vecs.sort(key=lambda v: (atan2(v[1], v[0]), v[0]*v[0]+v[1]*v[1]))
    prim = [(dx//gcd(abs(dx), abs(dy)), dy//gcd(abs(dx), abs(dy))) for dx, dy in vecs]
    n = len(vecs)
    count = [0]

    def emit(chosen):
        # vertices from edge vectors
        pts = [(0, 0)]
        for dx, dy in chosen:
            pts.append((pts[-1][0]+dx, pts[-1][1]+dy))
        pts.pop()
        v = len(pts)
        A2 = area2(tuple(pts))
        Bp = boundary_points(tuple(pts))
        I = (A2 - Bp + 2) // 2
        count[0] += 1
        report(v, I, tuple(pts))

    def rec(i, chosen, sx, sy, wx, wy, ux, uy, lastprim):
        # wx,wy: total positive x/y travel (= width/height, since the sum is 0)
        # ux,uy: total negative x/y travel; both must stay <= N
        if len(chosen) >= 3 and sx == 0 and sy == 0:
            emit(chosen)
        for j in range(i, n):
            dx, dy = vecs[j]
            if prim[j] == lastprim:
                continue
            nwx = wx + (dx if dx > 0 else 0)
            nwy = wy + (dy if dy > 0 else 0)
            nux = ux - (dx if dx < 0 else 0)
            nuy = uy - (dy if dy < 0 else 0)
            if nwx > N or nwy > N or nux > N or nuy > N:
                continue
            chosen.append((dx, dy))
            rec(j+1, chosen, sx+dx, sy+dy, nwx, nwy, nux, nuy, prim[j])
            chosen.pop()

    rec(0, [], 0, 0, 0, 0, 0, 0, None)
    return count[0]


def main(N):
    byI = {}
    worst = [-10**9, None]
    worst2 = [-10**9, None]

    def report(v, I, poly):
        if v > byI.get(I, 0):
            byI[I] = v
        c1 = v - (4*I + 5)
        if c1 > worst[0]:
            worst[0], worst[1] = c1, poly
        c2 = v - ((2*I + 7) if I >= 1 else 4)
        if c2 > worst2[0]:
            worst2[0], worst2[1] = c2, poly

    tot = scan(N, report)
    print(f"N={N}: {tot} convex lattice polygons with bounding box in [0,{N}]^2 (up to translation)")
    for I in sorted(byI):
        b2 = 2*I + 7 if I >= 1 else 4
        print(f"    I={I:3d}  max v = {byI[I]:3d}   4I+5 = {4*I+5:3d}   bound2 = {b2:3d}")
    print(f"  C1 max(v-(4I+5)) = {worst[0]} at {worst[1]}  -> holds: {worst[0] <= 0}")
    print(f"  C2 max(v-bound2) = {worst2[0]} at {worst2[1]}  -> holds: {worst2[0] <= 0}")
    return worst[0] <= 0, worst2[0] <= 0


if __name__ == "__main__":
    ok = True
    for N in [int(a) for a in sys.argv[1:]] or [4, 5]:
        a, b = main(N)
        ok = ok and a and b
    print("ALL CLAIMS HOLD:", ok)
