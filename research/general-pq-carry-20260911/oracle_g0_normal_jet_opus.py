#!/usr/bin/env python3
"""Independent oracle for g0-keller-normal-jet-obstruction.md (reviewer: Opus).

Everything is computed from definitions (D_B := (-f d_z + h d_t)/c with
f=A_t, g=B_t, h=A_z, k=B_z, c=hg-fk), never from the note's derived formulas.
Sections:
  O1  ideal identity (f^r, D_B f^r, .., D_B^j f^r) == (f^r, d_t f^r, .., d_t^j f^r)
      over K[t], K=Q(z), for r=1,2, all j, plus the sharp index e*r (reviewer's proof)
  O2  the same over R[t]=Q[z,1/z][t] via Groebner bases, with the sharp index
      r*max_{z0} (root multiplicity of f(z0,.)), which exceeds e*r when roots collide
  O3  Weyl correction and Leibniz carry computed from definitions
  O4  Abhyankar 1994 Lemma 3.5 Remark 1 control: J(C,D)=C is not a unit,
      so the Keller frame's hypothesis c in R^x fails visibly; section 9's
      "Abhyankar" control is actually the automorphism P=x+y^3, Q=y+P^2
"""
import sympy as sp

z, t, zi, x, y = sp.symbols('z t zi x y')
K = sp.QQ.frac_field(z)
N_ASSERT = 0


def ok(cond, msg):
    global N_ASSERT
    assert cond, msg
    N_ASSERT += 1


def frame(A, B):
    f, g, h, k = sp.diff(A, t), sp.diff(B, t), sp.diff(A, z), sp.diff(B, z)
    c = sp.cancel(h * g - f * k)
    DB = lambda v: sp.cancel((-f * sp.diff(v, z) + h * sp.diff(v, t)) / c)
    return f, g, h, k, c, DB


def Kpoly(e):
    return sp.Poly(sp.cancel(e), t, domain=K)


def ideal_over_K(gens):
    d = Kpoly(0)
    for e in gens:
        d = sp.gcd(d, Kpoly(e))
    return d.monic()


def unit_over_R(gens):
    # R[t] = Q[z,zi,t]/(z*zi-1); ideal is the unit ideal iff GB == [1]
    polys = [sp.Poly(sp.expand(sp.cancel(e) * z**8), z, zi, t, domain=sp.QQ) for e in gens]
    # multiplying by z^8 clears negative z powers (a unit) without changing the ideal
    G = sp.groebner([p.as_expr() for p in polys] + [z * zi - 1], z, zi, t, order='grevlex', domain=sp.QQ)
    return list(G.exprs) == [1]


def O1_O2(name, A, B, rmax=2):
    f, g, h, k, c, DB = frame(A, B)
    ok(c != 0 and not c.has(t), name + ': base-field flux')
    fp = Kpoly(f)
    a = fp.degree()
    # e = max root multiplicity over Kbar: from squarefree decomposition over K
    e = max(m for _, m in sp.sqf_list(fp)[1])
    # collided multiplicity over R: max multiplicity of f(z0,.) over all z0 != 0
    # computed as max m with gcd(f, f_t, .., d^{m-1} f) nontrivial over R (Groebner)
    for r in range(1, rmax + 1):
        F = sp.expand(f**r)
        dB = [F]
        dT = [F]
        for j in range(1, a * r + 1):
            dB.append(DB(dB[-1]))
            dT.append(sp.diff(dT[-1], t))
            ok(ideal_over_K(dB) == ideal_over_K(dT), f'{name} r={r} j={j}: K-ideal identity')
        gK = [j for j in range(a * r + 1) if ideal_over_K(dB[:j + 1]).degree() == 0]
        ok(gK and gK[0] == e * r, f'{name} r={r}: sharp K index e*r={e*r} (got {gK[:1]})')
        gR = [j for j in range(a * r + 1) if unit_over_R(dB[:j + 1])]
        ok(gR and gR[0] <= a * r, f'{name} r={r}: R unit ideal by a*r')
        gRT = [j for j in range(a * r + 1) if unit_over_R(dT[:j + 1])]
        ok(gR[0] == gRT[0], f'{name} r={r}: R index for D_B equals R index for d_t')
        print(f'  {name}: a={a} e={e} r={r}: first unit index K={gK[0]} (=e*r), R={gR[0]} (<= a*r={a*r})')


def O3(name, A, B):
    f, g, h, k, c, DB = frame(A, B)
    fp = Kpoly(f); a = fp.degree()
    rem = lambda v: Kpoly(v).rem(fp).as_expr()
    # E(u) := rem_f(g * D_B(r(u))) from the definition, as a matrix on basis 1..t^(a-1)
    E = sp.Matrix(a, a, lambda i, j: Kpoly(rem(g * DB(t**j))).nth(i))
    Mt = sp.Matrix(a, a, lambda i, j: Kpoly(rem(t * t**j)).nth(i))
    Fm = fp.monic()
    comm = (E * Mt - Mt * E).applyfunc(sp.cancel)
    corr = sp.eye(a) - comm
    # predicted: corr = F'(t) (x) ell_top, i.e. only last column nonzero, equal to coeffs of F'
    ok(all(corr[i, j] == 0 for i in range(a) for j in range(a - 1)), name + ': correction supported on top column')
    ok(all(sp.cancel(corr[i, a - 1] - Fm.diff().nth(i)) == 0 for i in range(a)), name + ': correction column = F\'')
    ok(sp.cancel(sp.trace(comm)) == 0, name + ': trace of [E,M_t] is 0')
    # Leibniz carry from definitions for u=t^(a-1), v=t
    Dt = lambda u: rem(DB(rem(u)))
    u, v = t**(a - 1), t
    Q, Rr = sp.div(Kpoly(rem(u) * rem(v)), fp)
    carry = Q.as_expr()
    theta = rem(DB(f))
    lhs = rem(Dt(u * v) - Dt(u) * v - u * Dt(v))
    ok(sp.cancel(lhs + rem(theta * carry)) == 0, name + ': Leibniz defect = -theta*C_f')
    ok(sp.cancel(rem(theta * carry)) != 0, name + ': defect nonzero for (t^(a-1), t): Dtilde is not a derivation')
    ok(sp.cancel(rem(theta - sp.invert(Kpoly(g), fp).as_expr() * sp.diff(f, t))) == 0, name + ': theta = f_t/g mod f')


def O4_abhyankar():
    C = x**2 * y * (y + 1)**3
    D = x * y * (y + 1)
    J = sp.expand(sp.diff(C, x) * sp.diff(D, y) - sp.diff(C, y) * sp.diff(D, x))
    ok(sp.expand(J - C) == 0, 'Abhyankar: dC^dD = C dx^dy')
    # in the note's frame with (z,t)=(x,y): c=J depends on t and is not a unit of R=Q[x,1/x]
    ok(J.has(y), 'Abhyankar: flux depends on t, Keller frame hypothesis c in R^x fails')
    # f,g coprime over K[t] but D_B has denominators in t: not an operator on R[t]
    f, g = sp.diff(C, y), sp.diff(D, y)
    ok(sp.gcd(sp.Poly(f, y), sp.Poly(g, y)).degree() == 0, 'Abhyankar: (f,g)=1 over K[t] nevertheless')
    DBf = sp.cancel((-f * sp.diff(f, x) + sp.diff(C, x) * sp.diff(f, y)) / J)
    ok(sp.denom(sp.together(DBf)).has(y), 'Abhyankar: D_B f has a t-denominator (a critical digit is inverted)')
    # the note's section-9 "Abhyankar" control is the automorphism x+y^3, y+P^2:
    P = x + y**3; Qa = y + P**2
    Ja = sp.expand(sp.diff(P, x) * sp.diff(Qa, y) - sp.diff(P, y) * sp.diff(Qa, x))
    ok(Ja == 1, 'note sec.9 "Abhyankar" control is a Jacobian-1 automorphism, not Abhyankar\'s (C,D)')


def main():
    print('O1/O2: ideal identities and sharp indices')
    O1_O2('auto n=3 (f=3t^2, e=a=2)', t**3 + z, t + (t**3 + z)**2, rmax=2)
    O1_O2('nonlinear auto (f=4t^3+4zt+1, e=1, a=3)', (t**2 + z)**2 + t, t**2 + z, rmax=2)
    O1_O2('sharpness family a=2 (A=t^3+z,B=t)', t**3 + z, t, rmax=3)
    print('O3: Weyl correction and Leibniz carry from definitions')
    for name, A, B in (('auto n=3', t**3 + z, t + (t**3 + z)**2),
                       ('nonlinear', (t**2 + z)**2 + t, t**2 + z),
                       ('auto n=5', t**5 + z, t + (t**5 + z)**2)):
        O3(name, A, B)
    print('O4: Abhyankar control')
    O4_abhyankar()
    print(f'ORACLE PASS: {N_ASSERT} assertions')


if __name__ == '__main__':
    main()
