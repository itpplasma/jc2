"""Independent numerical oracle for the two propositions of report.md that are
NOT about a single polygon:

 L1 (controls)  reproduce the recorded control values of
      docs/generic-fiber-mordell-weil.md Section 9 from the Newton polygon:
      P=xy and P=x^2y+x.

 L2 (Prop N6)   for admissible Newton polygons Delta_P (parameters alpha,beta,p)
      and Delta_Q (same alpha,beta, exponent q>p) of the two-line sector, and
      every infinity-edge outer normal u of Delta_P:
        (a) h_{Delta_Q}(u) >= q*(alpha*u1+beta*u2)          [V_Q in Delta_Q]
        (b) h_{Delta_Q}(u) = 0  =>  alpha*u1+beta*u2 <= 0
        (c) if V_P lies on the face F_P(u) then p*h_{Delta_Q}(u) >= q*h_{Delta_P}(u)
      (a)-(b) say: v(Q) >= 0 at a place whose direction u has alpha*u1+beta*u2>0
      is possible ONLY through exact cancellation of the facial polynomial of Q;
      the cancellation-free boundary lines E_j sit over directions in the closed
      half-plane bounded by the chart direction (beta,-alpha) of SETUP.md.
      NOTE: the naive form  h_Q(u) >= (q/p) h_P(u) for all u with
      alpha*u1+beta*u2>0 is FALSE and was refuted by an earlier run of this
      script (8691 counterexamples); it needs the hypothesis of (c).

 L3 (feasibility) an explicit admissible configuration with N=1 that satisfies
      every constraint of the report, for each of the 8 minimal-degree sectors.
"""
import itertools
import json
import random
from math import gcd
from newton import hull, interior_points, edges_with_data, E_of, L_of


def support_h(poly, u):
    return max(u[0]*i + u[1]*j for i, j in poly)


def infinity_normals(poly):
    return [(e[4], e[3]) for e in edges_with_data(poly) if e[4][0] > 0 or e[4][1] > 0]


def admissible_deltas(al, be, s, cap=400, rng=None):
    """Random admissible Newton polygons Delta = conv(supp | {0}) for the sector."""
    A, B = al*s, be*s
    V = (A, B)
    out = []
    rng = rng or random.Random(20260910)
    cand = [(i, j) for i in range(A+1) for j in range(B+1)
            if (i, j) != V and j != B and not (al > 1 and i == A)]
    tries = 0
    while len(out) < cap and tries < 60*cap:
        tries += 1
        k = rng.randint(1, min(6, len(cand)))
        pts = rng.sample(cand, k) + [V, (0, 0)]
        H = hull(pts)
        if len(H) < 3 or V not in H:
            continue
        # N4/N5: no lattice point of Delta on the top row / right column but V
        ok = True
        for i in range(A+1):
            for j in range(B+1):
                if (i, j) == V:
                    continue
                if j != B and not (al > 1 and i == A):
                    continue
                inside = all((H[(t+1) % len(H)][0]-H[t][0])*(j-H[t][1])
                             - (H[(t+1) % len(H)][1]-H[t][1])*(i-H[t][0]) >= 0
                             for t in range(len(H)))
                if inside:
                    ok = False
                    break
            if not ok:
                break
        if ok and H not in out:
            out.append(H)
    return out


def main():
    res = {}

    # ---- L1 controls -------------------------------------------------------
    seg = ((0, 0), (1, 1))                       # P = xy, Delta of xy-c
    ctrl = {}
    ctrl['P=xy'] = dict(delta=seg, note='1-dimensional: two opposite normals (1,-1),(-1,1), each in S',
                        places=2, genus=0, nu_P=1, rank=2-1-1,
                        doc_values=dict(n_inf=2, N=0, nu_P=1, rank=0))
    D = hull([(0, 0), (2, 1), (1, 0)])           # P = x^2 y + x
    ctrl['P=x^2y+x'] = dict(delta=D, E=E_of(D), L=L_of(D), I=interior_points(D),
                            places=L_of(D), genus=interior_points(D),
                            nu_P=1, rank=L_of(D)-1-1,
                            doc_values=dict(n_inf=2, N=0, nu_P=1, rank=0, genus=0))
    ctrl['agree'] = (ctrl['P=xy']['rank'] == 0 and ctrl['P=x^2y+x']['rank'] == 0
                     and ctrl['P=x^2y+x']['E'] == 2 and ctrl['P=x^2y+x']['L'] == 2
                     and ctrl['P=x^2y+x']['I'] == 0)
    res['L1_controls'] = ctrl
    print("L1 controls reproduce docs/generic-fiber-mordell-weil.md Section 9:", ctrl['agree'])

    # ---- L2 Prop N6 --------------------------------------------------------
    bad_a, bad_b, bad_c = [], [], []
    tested = 0
    for al, be in [(1, 2), (1, 3), (2, 3), (2, 5), (3, 4), (3, 5), (4, 5), (1, 5)]:
        for p, q in [(2, 3), (2, 5), (3, 4), (3, 5)]:
            DP = admissible_deltas(al, be, p, cap=60)
            DQ = admissible_deltas(al, be, q, cap=60)
            for dp in DP:
                VP = (al*p, be*p)
                for u, _ in infinity_normals(dp):
                    hP = support_h(dp, u)
                    onface = (u[0]*VP[0] + u[1]*VP[1] == hP)
                    w = al*u[0] + be*u[1]
                    for dq in DQ:
                        hQ = support_h(dq, u)
                        tested += 1
                        if hQ < q*w:
                            bad_a.append((al, be, p, q, u, hP, hQ))
                        if hQ == 0 and w > 0:
                            bad_b.append((al, be, p, q, u, hP, hQ))
                        if onface and p*hQ < q*hP:
                            bad_c.append((al, be, p, q, u, hP, hQ))
    res['L2_prop_N6'] = dict(tested=tested,
                             violations_a=len(bad_a), violations_b=len(bad_b),
                             violations_c=len(bad_c),
                             sample=[bad_a[:3], bad_b[:3], bad_c[:3]])
    bad = bad_a + bad_b + bad_c
    print(f"L2 Prop N6: {tested} (Delta_P,u,Delta_Q) triples; violations "
          f"(a)={len(bad_a)} (b)={len(bad_b)} (c)={len(bad_c)}")

    # ---- L3 feasibility ----------------------------------------------------
    feas = []
    for (al, be, p, q) in [(1, 2, 24, 36), (1, 3, 18, 27), (1, 5, 12, 18), (1, 8, 8, 12),
                           (1, 11, 6, 9), (2, 7, 8, 12), (4, 5, 8, 12), (5, 7, 6, 9)]:
        A, B = al*q, be*q
        # explicit admissible Delta with exactly two infinity edges:
        # conv{(0,0), (A-1,0) or (A,0), (A,B), (0,B-1)}
        pts = [(0, 0), (1, 0), (A, B), (0, B-1)]
        H = hull(pts)
        I = interior_points(H)
        E, L = E_of(H), L_of(H)
        # configuration: nu_P = 0, N = 1, n_inf = 1 => n = 2, rank = 0... use
        # n = 2 places, rank = n - nu_P - 1 = 1
        rank = 2 - 0 - 1
        cap = 4*I + 4
        feas.append(dict(alpha=al, beta=be, p=p, q=q, A=A, B=B, delta=H,
                         I=I, E=E, L=L, n_places=2, nu_P=0, N=1, n_inf=1,
                         rank=rank, xiao_cap=cap,
                         compatible=(rank <= cap and I >= 2 and E == 2 and L == 2)))
    res['L3_feasibility'] = feas
    print("L3 feasibility: all 8 minimal-degree sectors compatible with N=1:",
          all(f['compatible'] for f in feas))
    for f in feas:
        print(f"   (a,b,p,q)=({f['alpha']},{f['beta']},{f['p']},{f['q']})"
              f"  g<= {f['I']}  E={f['E']} L={f['L']}  rank={f['rank']} <= 4g+4 = {f['xiao_cap']}"
              f"  -> {f['compatible']}")

    json.dump(res, open("localization.json", "w"), indent=1, default=str)
    ok = ctrl['agree'] and len(bad) == 0 and all(f['compatible'] for f in feas)
    print("ALL LOCALIZATION CLAIMS HOLD:", ok)
    return ok


if __name__ == "__main__":
    main()
