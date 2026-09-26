"""Reviewer oracle (fresh, different code path): valuations via ARCS over GF(p),
not via the closed forms 4i-19j, i-5j. Model (NQ s.1-2): f=x', u=(y''-bt(x'))/(c x'^5),
bt(0)=0.  v_N = generic arc x'=a t^4, y''=g t ;  v_E3 = generic arc x'=t, y''=g (unit).
A. enumerate twig data over (z,z') directly (not over m), with TD(ii) 3p_D=2q_D at E2,E3,N.
B. for each datum: does ANY polynomial P (resp. Q) have (v_E3,v_N)=(-p3,-pN)?  exact box scan
   of monomials with arc-valuations; a monomial of weight -pN with v_E3>=-p3 must exist.
C. random polynomials supported on {v_E3>=-4}: max -v_N seen (claim: 15, never 16).
D. control: allow f^-1 (source f invertible, not A^2): bound becomes 4*p3, 16 reachable."""
import random
PR = 1000003
random.seed(20260923)
def pmul(A, B):
    C = [0]*(len(A)+len(B)-1)
    for i, x in enumerate(A):
        if x:
            for j, y in enumerate(B):
                C[i+j] = (C[i+j] + x*y) % PR
    return C
def ppow(A, e):
    R = [1]
    for _ in range(e): R = pmul(R, A)
    return R
BT = {2: 5, 3: 7}          # bt(x') = 5x'^2 + 7x'^3, beta~(0)=0
CC = 3                     # c
def arc_ord(poly, which, a, g):
    """poly: dict (i,j)->coef.  returns ord_t of P(f(t),u(t)) (None if zero)."""
    if which == 'N':
        fx, ex = [0]*4 + [a], 4          # x' = a t^4
        num = [0, g] + [0]*12            # y'' - bt(x'): g t - 5 a^2 t^8 - 7 a^3 t^12
        num[8] = (-BT[2]*a*a) % PR; num[12] = (-BT[3]*pow(a, 3, PR)) % PR
        den_shift, den_c = 20, CC*pow(a, 5, PR) % PR
    else:
        fx, ex = [0, 1], 1               # x' = t
        num = [g, 0, (-BT[2]) % PR, (-BT[3]) % PR]
        den_shift, den_c = 5, CC
    inv = pow(den_c, PR-2, PR)
    U = [x*inv % PR for x in num]        # u = t^-den_shift * U(t)
    mj = max(j for (_, j) in poly)
    tot = {}
    for (i, j), cf in poly.items():
        T = pmul(ppow(fx, i) if i >= 0 else [1], ppow(U, j))
        sh = (0 if i >= 0 else i*ex) - den_shift*j
        for k, x in enumerate(T):
            if x: tot[k+sh] = (tot.get(k+sh, 0) + cf*x) % PR
    nz = [k for k, x in tot.items() if x]
    return min(nz) if nz else None
def vals(poly):
    a, g, a2, g2 = (random.randrange(2, PR) for _ in range(4))
    return (min(arc_ord(poly, 'E3', 1, g), arc_ord(poly, 'E3', 1, g2)),
            min(arc_ord(poly, 'N', a, g), arc_ord(poly, 'N', a2, g2)))
MON = {}
def mono_vals(i, j):
    if (i, j) not in MON: MON[(i, j)] = vals({(i, j): 1})
    return MON[(i, j)]
def feasible(p3, pN, imin=0, box_i=90, box_j=20):
    """some monomial with v_N=-pN and v_E3>=-p3, AND some with v_E3=-p3, v_N>=-pN"""
    A = B = False
    for i in range(imin, box_i):
        for j in range(0, box_j):
            e3, n = mono_vals(i, j)
            A |= (n == -pN and e3 >= -p3); B |= (e3 == -p3 and n >= -pN)
    return A and B
if __name__ == "__main__":
    # sanity of the arc path vs NQ(i) on a few monomials
    print("arc check f^3u:", mono_vals(3, 1), " f^17u^4:", mono_vals(17, 4), " f^15u^4:", mono_vals(15, 4))
    for h in (7, 8, 9):
        data = []
        for z1 in range(0, 2*h):
            for z2 in range(0, 2*h):
                z3 = 2*h - 6 - 7*z1 - 4*z2
                if z3 < 0: continue
                for w1 in range(0, 3*h):
                    for w2 in range(0, 3*h):
                        w3 = 3*h - 9 - 7*w1 - 4*w2
                        if w3 < 0: continue
                        p2, q2 = 2+z1, 3+w1
                        p3, q3 = 2*p2-2+z2, 2*q2-3+w2
                        if 3*p2 == 2*q2 and 3*p3 == 2*q3:
                            data.append(((z1, z2, z3), (w1, w2, w3), p3, q3))
        print(f"h={h}: data={[(d[0], d[1]) for d in data]}")
        for z, w, p3, q3 in data:
            q1 = (p3 >= 5) or (q3 >= 5)          # (Q2): nonconstant on L0 needs p3>=5 or q3>=5
            fP, fQ = feasible(p3, 2*h), feasible(q3, 3*h)
            print(f"   z={z} z'={w} (p3,q3)=({p3},{q3}) Q1-ok={q1} P-feasible={fP} Q-feasible={fQ}")
    mx = 0
    sup = [(i, j) for i in range(0, 40) for j in range(0, 8) if mono_vals(i, j)[0] >= -4]
    for _ in range(300):
        S = random.sample(sup, 4)
        P = {m: random.randrange(1, PR) for m in S}
        e3, n = vals(P)
        mx = max(mx, -n)
    print("C: random P with v_E3>=-4, 300 trials: max p_N =", mx)
    print("C': exact max p_N over monomials, p3=1..12:",
          [max(-mono_vals(i, j)[1] for i in range(90) for j in range(20) if mono_vals(i, j)[0] >= -p3)
           for p3 in range(1, 13)], " formula 4p3-ceil(p3/5):", [4*p-(-(-p//5)) for p in range(1, 13)])
    print("D control (f invertible, i>=-6): (p3,pN)=(4,16) feasible:", feasible(4, 16, imin=-6),
          " (4,18):", feasible(4, 18, imin=-6))
