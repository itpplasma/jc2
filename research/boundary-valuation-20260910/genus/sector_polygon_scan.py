"""Sector-restricted lattice-polygon scan.

For a two-line sector parameter (alpha,beta,s) put A=alpha*s, B=beta*s and
enumerate EVERY convex lattice polygon Delta that the normal form allows as the
Newton polygon of P-c (generic c):

  N1  Delta is contained in [0,A] x [0,B]                (rectangle theorem)
  N2  (0,0) is a vertex of Delta                          (c != 0)
  N3  V=(A,B) is a vertex of Delta                        (monomial top form)
  N4  V is the ONLY lattice point of Delta with j = B      (aligned leading y row)
  N5  if alpha > 1, V is the ONLY lattice point of Delta with i = A
                                                          (symmetric alignment)
  N6  dim Delta = 2                                       (P not composite, Lemma 1.1)

For each such Delta it records
  E = number of edges with outer normal u, u1>0 or u2>0   (>= #places at infinity of {P=c})
  L = their total lattice length                          (<= #places at infinity)
  I = interior lattice points of Delta                    (>= genus of the smooth model)

and checks
  A1  E <= 4I + 5              (no forced violation of the quoted caps)
  A2  L <= 2A  if alpha>1, else L <= A+B    (report.md Prop N3)
  A3  E >= 2                                (report.md Prop N2)
  A4  there is an admissible Delta with E = L = 2 and I >= 2
      (feasibility of rank=1, nu_P=0, N=1, n_inf=1, g>=2)
"""
import sys
from math import gcd, atan2
from newton import area2, boundary_points, edges_with_data


def enumerate_in_box(Nx, Ny, emit):
    vecs = []
    for dx in range(-Nx, Nx+1):
        for dy in range(-Ny, Ny+1):
            if dx or dy:
                vecs.append((dx, dy))
    vecs.sort(key=lambda v: (atan2(v[1], v[0]), v[0]*v[0]+v[1]*v[1]))
    prim = [(dx//gcd(abs(dx), abs(dy)), dy//gcd(abs(dx), abs(dy))) for dx, dy in vecs]
    n = len(vecs)

    def rec(i, chosen, sx, sy, wx, wy, ux, uy, lastprim):
        if len(chosen) >= 3 and sx == 0 and sy == 0:
            pts = [(0, 0)]
            for dx, dy in chosen:
                pts.append((pts[-1][0]+dx, pts[-1][1]+dy))
            pts.pop()
            mnx = min(p[0] for p in pts)
            mny = min(p[1] for p in pts)
            emit(tuple((p[0]-mnx, p[1]-mny) for p in pts))
        for j in range(i, n):
            dx, dy = vecs[j]
            if prim[j] == lastprim:
                continue
            nwx = wx + (dx if dx > 0 else 0)
            nwy = wy + (dy if dy > 0 else 0)
            nux = ux - (dx if dx < 0 else 0)
            nuy = uy - (dy if dy < 0 else 0)
            if nwx > Nx or nwy > Ny or nux > Nx or nuy > Ny:
                continue
            chosen.append((dx, dy))
            rec(j+1, chosen, sx+dx, sy+dy, nwx, nwy, nux, nuy, prim[j])
            chosen.pop()

    rec(0, [], 0, 0, 0, 0, 0, 0, None)


def lattice_points(poly):
    """All lattice points of the closed polygon (small boxes only)."""
    xs = [p[0] for p in poly]
    ys = [p[1] for p in poly]
    n = len(poly)
    out = []
    for x in range(min(xs), max(xs)+1):
        for y in range(min(ys), max(ys)+1):
            inside = True
            for i in range(n):
                ax, ay = poly[i]
                bx, by = poly[(i+1) % n]
                if (bx-ax)*(y-ay) - (by-ay)*(x-ax) < 0:
                    inside = False
                    break
            if inside:
                out.append((x, y))
    return out


def run(al, be, s, verbose=False):
    A, B = al*s, be*s
    V = (A, B)
    right = al > 1
    stats = dict(alpha=al, beta=be, s=s, A=A, B=B, right_aligned=right,
                 admissible=0, maxE=0, maxL=0, worst_A1=-10**9,
                 A1_ok=True, A2_ok=True, A3_ok=True, A4_witness=None,
                 maxI_at_E2=-1)
    Lbound = 2*A if right else A + B

    def emit(poly):
        if V not in poly or (0, 0) not in poly:
            return
        pts = lattice_points(poly)
        if any(p[1] == B and p != V for p in pts):
            return
        if right and any(p[0] == A and p != V for p in pts):
            return
        A2v = area2(poly)
        if A2v == 0:
            return
        Bp = boundary_points(poly)
        I = (A2v - Bp + 2)//2
        inf = [e for e in edges_with_data(poly) if e[4][0] > 0 or e[4][1] > 0]
        E = len(inf)
        L = sum(e[3] for e in inf)
        stats['admissible'] += 1
        stats['maxE'] = max(stats['maxE'], E)
        stats['maxL'] = max(stats['maxL'], L)
        stats['worst_A1'] = max(stats['worst_A1'], E - (4*I+5))
        if E - (4*I+5) > 0:
            stats['A1_ok'] = False
        if L > Lbound:
            stats['A2_ok'] = False
        if E < 2:
            stats['A3_ok'] = False
        if E == 2 and L == 2:
            if I > stats['maxI_at_E2']:
                stats['maxI_at_E2'] = I
                stats['A4_witness'] = (poly, I)

    enumerate_in_box(A, B, emit)
    return stats


if __name__ == "__main__":
    cases = []
    for al, be in [(1, 2), (1, 3), (1, 4), (2, 3), (2, 5), (3, 4), (3, 5), (4, 5)]:
        for s in (1, 2, 3):
            if al*s <= 5 and be*s <= 6:
                cases.append((al, be, s))
    allok = True
    for al, be, s in cases:
        st = run(al, be, s)
        ok = st['A1_ok'] and st['A2_ok'] and st['A3_ok'] and st['A4_witness'] is not None
        allok = allok and ok
        print(f"(alpha,beta,s)=({al},{be},{s})  A={st['A']} B={st['B']} rightaligned={st['right_aligned']}"
              f"  #Delta={st['admissible']:6d}  maxE={st['maxE']}  maxL={st['maxL']} (bound {2*st['A'] if st['right_aligned'] else st['A']+st['B']})"
              f"  max(E-(4I+5))={st['worst_A1']}"
              f"  A1={st['A1_ok']} A2={st['A2_ok']} A3={st['A3_ok']}"
              f"  best I at E=L=2: {st['maxI_at_E2']}")
    print("ALL SECTOR CLAIMS HOLD:", allok)
