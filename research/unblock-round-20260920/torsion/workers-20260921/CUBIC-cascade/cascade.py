"""Cubic cascade: A = Z^3 + F Z + G, B = Z^N + sum_{k<N} b_k Z^k, b_k in Q[F,G,consts].
J = A_Z B_u - A_u B_Z with u-derivative  d/du = fp*d/dF + gp*d/dG  (fp = f', gp = g').
Coefficient of Z^m in J:  c_m = 3 b_{m-2}' + F b_m' - m fp b_m - (m+1) gp b_{m+1}.
Top-down: c_m = 0 (m = N+1 .. 2) determines b_{m-2} by integration of a 1-form
   omega_m = P dF + Q dG,  P = -(F dF b_m - m b_m)/3,  Q = -(F dG b_m - (m+1) b_{m+1})/3,
which is exact iff dG b_m = dF b_{m+1} (checked at every step).  c_1 = (d/du) R_N(F,G).
Usage: python3 cascade.py N [N ...]   (prints b_k, R_N, top face, J-form c_0)."""
import sys
from sympy import symbols, Rational, diff, integrate, expand, Poly, factor, S, Symbol

F, G, fp, gp, Z = symbols('F G fp gp Z')


def cascade(N, verbose=True):
    consts = {}
    b = {N: S(1)}
    for k in range(N + 1, N + 3):
        b[k] = S(0)
    closed_all = True
    # constants: c_{k} attached to b_k (k = N-1 .. 0), then delta
    for m in range(N + 1, 1, -1):
        bm, bm1 = b[m], b[m + 1]
        P = -(F * diff(bm, F) - m * bm) / 3
        Q = -(F * diff(bm, G) - (m + 1) * bm1) / 3
        closed = expand(diff(P, G) - diff(Q, F)) == 0
        closed_all = closed_all and closed
        if not closed:
            print(f"N={N}: NOT CLOSED at m={m}: dG b_m - dF b_{{m+1}} =",
                  expand(diff(bm, G) - diff(bm1, F)))
            return None
        # potential: Phi(F,G) = int_0^F P(t,0) dt + int_0^G Q(F,t) dt
        t = Symbol('t')
        Phi = integrate(P.subs(G, 0).subs(F, t), (t, 0, F)) + integrate(Q.subs(G, t), (t, 0, G))
        Phi = expand(Phi)
        assert expand(diff(Phi, F) - P) == 0 and expand(diff(Phi, G) - Q) == 0
        c = Symbol(f'c{m-2}')
        consts[m - 2] = c
        b[m - 2] = Phi + c
    # m = 1: R_N
    m = 1
    bm, bm1 = b[1], b[2]
    P = -(F * diff(bm, F) - m * bm) / 3
    Q = -(F * diff(bm, G) - (m + 1) * bm1) / 3
    closed = expand(diff(P, G) - diff(Q, F)) == 0
    if not closed:
        print(f"N={N}: NOT CLOSED at m=1")
        return None
    t = Symbol('t')
    R = integrate(P.subs(G, 0).subs(F, t), (t, 0, F)) + integrate(Q.subs(G, t), (t, 0, G))
    R = expand(-3 * R)  # c_1 = 3 (d/du)(potential) => condition potential = const; scale by -3 (unit)
    # c_0 = J: (F dF b0) fp + (F dG b0 - b1) gp
    J = expand(F * diff(b[0], F) * fp + (F * diff(b[0], G) - b[1]) * gp)
    if verbose:
        print(f"===== N = {N} =====")
        for k in range(N - 1, -1, -1):
            print(f"b_{k} =", b[k])
        print("R_N (scaled by -3; condition R_N(f,g) = delta):")
        print("  ", R)
        # top weighted face: wt F=2, wt G=3, consts -> 0
        R0 = R.subs({c: 0 for c in consts.values()})
        print("R_N top face (consts=0):", factor(R0))
        print("J = c_0 =", J)
    return b, R, consts, J


if __name__ == '__main__':
    for N in [int(a) for a in sys.argv[1:]]:
        cascade(N)
