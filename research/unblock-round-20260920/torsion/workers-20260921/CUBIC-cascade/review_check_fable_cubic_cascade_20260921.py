"""Independent reviewer checker for CUBIC-cascade 02-result.md (Fable review, 21 Sep 2026).
Does NOT import the packet's cascade.py. For an explicit pair (A,B) in Q[Z,u] it replays every
step of Theorem 1/2 with its own code and adds the step the packet's verifier omits: the derived
monic equation P(u)|_{X=A,Y=B} = 0 actually vanishes in Q[Z,u]. It also sweeps the LINEAR space
{B : J(A,B) in C[u]} for fixed A (J is linear in B) to produce members the packet did not choose.
Usage: python3 review_check_fable_cubic_cascade_20260921.py [quick]"""
import sys, random, time
from sympy import symbols, Poly, expand, resultant, diff, S, Rational, Matrix, sqrt, groebner, factor
from sympy import QQ

Z, u, X, Y = symbols('Z u X Y')
random.seed(20260921)
QUICK = 'quick' in sys.argv


def jac(A, B):
    return expand(diff(A, Z) * diff(B, u) - diff(A, u) * diff(B, Z))


def zdeg(P):
    return Poly(P, Z).degree() if P != 0 else -1


def udeg(P):
    return Poly(P, u).degree() if P != 0 else -1


def adapted_W(A, d):
    """w = max_i deg a_i/(d-i), returns integer weights (wtZ, wtu) = (W, m) with W/m = w."""
    PA = Poly(A, Z)
    coeffs = {k: c for k, c in zip(range(PA.degree(), -1, -1), PA.all_coeffs())}
    from fractions import Fraction
    w = max(Fraction(udeg(coeffs[i]), d - i) for i in range(d) if coeffs.get(i, 0) != 0 and udeg(coeffs[i]) >= 0)
    assert w > 0
    return int(w.numerator), int(w.denominator)


def top(P, W, m):
    PP = Poly(P, Z, u)
    wmax = max(W * i + m * j for (i, j), c in PP.terms())
    return sum(c * Z**i * u**j for (i, j), c in PP.terms() if W * i + m * j == wmax)


def theorem_steps(name, A, B, d, N, oracle=False):
    """Replays: Fact 0, J in C[u]\\0, degree bound, top faces, Lemma A conclusion, monomial J(A0,B0),
    Res(A0,B0) monomial of u-degree dNw, Res(A-X,B-Y) u-leading coeff constant, and P(u)|_{A,B} = 0."""
    J = jac(A, B)
    assert J != 0 and zdeg(J) == 0, f"{name}: J not in C[u]\\0: {J}"
    PB = Poly(B, Z); bN = PB.LC()
    assert bN.free_symbols == set(), f"{name}: Fact 0 violated"
    W, m = adapted_W(A, d)
    w = Rational(W, m)
    bk = {k: c for (k,), c in Poly(B, Z).terms()}
    assert all(udeg(bk[k]) <= (N - k) * w for k in bk), f"{name}: degree bound 2.1 violated"
    A0, B0 = top(A, W, m), top(B, W, m)
    assert Poly(A0, Z).degree() == d and Poly(B0, Z).degree() == N
    assert Poly(A0, Z).all_coeffs()[1] == 0 and expand(A0 - Z**d) != 0, f"{name}: A0 not depressed/is Z^d"
    J0 = jac(A0, B0)
    assert J0 != 0 and zdeg(J0) == 0 and Poly(J0, u).length() == 1, f"{name}: J(A0,B0) not a nonzero monomial"
    assert expand(J0 - top(J, W, m)) == 0, f"{name}: J(A0,B0) is not the top component of J"
    R0 = expand(resultant(A0, B0, Z))
    assert R0 != 0 and Poly(R0, u).length() == 1 and udeg(R0) == d * N * w, f"{name}: Res(A0,B0)"
    Rf = Poly(expand(resultant(A - X, B - Y, Z)), u)
    lc = Rf.LC()
    assert Rf.degree() == d * N * w and lc.free_symbols == set() and lc == Poly(R0, u).LC(), f"{name}: lc"
    van = expand(Rf.as_expr().subs({X: A, Y: B}))
    assert van == 0, f"{name}: P(u)|_(X=A,Y=B) != 0"
    msg = f"[{name}] d={d} N={N} W/m={W}/{m} J={factor(J)} | J(A0,B0)={J0} | deg_u Res={Rf.degree()}={d*N*w} lc={lc} | P(u)|A,B=0 OK"
    if oracle:  # independent path: elimination ideal of (A-X, B-Y) in Q[Z,u,X,Y], Z eliminated
        Gb = groebner([A - X, B - Y], Z, u, X, Y, order='lex', domain=QQ)
        elim = [g for g in Gb.exprs if not g.has(Z)]
        gen = Poly(elim[0], u)
        q, r = Poly(Rf.as_expr(), u, X, Y, domain=QQ).div(Poly(elim[0], u, X, Y, domain=QQ))
        msg += f" | Groebner elim gen: deg_u={gen.degree()} lc={gen.LC()} divides Res={r.is_zero}"
        assert gen.LC().free_symbols == set() and r.is_zero
    print(msg)
    return True


def linear_members(A, d, N, D, want=3):
    """All B = Z^N + sum_{k<N} b_k(u) Z^k with deg b_k <= D and J(A,B) in C[u]; returns a few random points
    of the affine solution space with J != 0 (J is linear in B; c_0 must not be forced to zero)."""
    beta = []
    B = Z**N
    for k in range(N):
        for j in range(D + 1):
            s = symbols(f'b_{k}_{j}'); beta.append(s); B += s * u**j * Z**k
    J = jac(A, B)
    eqs = [c for (i, j), c in Poly(J, Z, u).terms() if i >= 1]
    M, rhs = Matrix([[S(e).coeff(s) for s in beta] for e in eqs]), Matrix([-S(e).subs({s: 0 for s in beta}) for e in eqs])
    try:
        x, params = M.gauss_jordan_solve(rhs)
    except ValueError:
        return [], -1
    out = []
    for _ in range(want):
        vals = {p: Rational(random.randint(-3, 3)) for p in params}
        Bv = expand(B.subs(dict(zip(beta, x.subs(vals)))))
        Jv = jac(A, Bv)
        if Jv != 0:
            out.append(Bv)
    return out, len(params)


def depress(A, B, d):
    """Jacobian-one chart automorphism Z -> Z - a_{d-1}/(d a_d), applied to both; returns (A', B')."""
    PA = Poly(A, Z); ad, ad1 = PA.LC(), PA.all_coeffs()[1]
    sh = -ad1 / (d * ad)
    return expand(A.subs(Z, Z + sh)), expand(B.subs(Z, Z + sh))


def main():
    t0 = time.time(); ok = True
    # --- R0: packet members re-derived by hand (no cascade.py): Thm34(b) N=4; N=5 nodal; exotic N=8 (t=u)
    s = u**2 + u; kap, nu, g0 = S(1), S(2), S(5)
    A = Z**3 + s*Z + g0; B = Z**4 + (4*s + kap)/3*Z**2 + Rational(2, 9)*s**2 + 2*kap/9*s + nu
    ok &= theorem_steps("R0 N=4 Thm34(b) s=u^2+u", A, B, 3, 4, oracle=True)
    # exotic N=8 member, t = u, c7=1, e=3, delta=2 (coefficients from 02-result.md 5.2, B rebuilt by linear solve)
    ev, f0 = S(3), S(1); aN, aN1 = Rational(40, 81), Rational(7, 81)
    f = aN*u + f0; g = (ev - aN1*f0)/aN - aN1*u
    A8 = Z**3 + f*Z + g
    mem, npar = linear_members(A8, 3, 8, 6, want=4)
    print(f"[R0 exotic N=8 A={A8}] linear space of B (deg b_k<=6) with J in C[u]: {npar} parameters, {len(mem)} random points with J!=0")
    for i, Bm in enumerate(mem):
        ok &= theorem_steps(f"R0 exotic N=8 point {i}", A8, Bm, 3, 8)  # Groebner oracle only at N=4 (sympy lex GB too slow at N=8)
    # --- R1: linear sweep over small (f,g), N in {4,5,7,8}: every J!=0 member must pass all steps
    fam = [(u**2 + u, S(5)), (u**2, u**3), (u**2 + 1, u**3 + 2*u), (S(2), u**3 + u), (u**3 + u, S(0)), (u, u**2), (2*u + 1, u**2 - u)]
    Ns = [4, 5, 7] if QUICK else [4, 5, 7, 8]
    for (f, g) in fam:
        A = Z**3 + f*Z + g
        for N in Ns:
            D = int(N * max(Rational(udeg(f), 2) if f != 0 else 0, Rational(udeg(g), 3) if g != 0 else 0)) + 1
            mem, npar = linear_members(A, 3, N, D, want=2)
            print(f"[R1 f={f} g={g} N={N} D={D}] params={npar} points={len(mem)}")
            for i, Bm in enumerate(mem):
                ok &= theorem_steps(f"R1 f={f} g={g} N={N} pt{i}", A, Bm, 3, N)
    # --- R2: parity vacuity: A = Z^3 + uZ, N=5: NW/2 = 15/2 not integral -> no member with J != 0 may exist
    mem, npar = linear_members(Z**3 + u*Z, 3, 5, 6, want=3)
    print(f"[R2 vacuity A=Z^3+uZ N=5] params={npar} points with J!=0: {len(mem)} (expected 0)")
    ok &= (len(mem) == 0)
    # --- R3: non-depressed cubic: shear Z -> Z + u^2 of the Thm34 member: J unchanged, depression recovers the steps
    A = Z**3 + s*Z + g0; B = Z**4 + (4*s + kap)/3*Z**2 + Rational(2, 9)*s**2 + 2*kap/9*s + nu
    An, Bn = expand(A.subs(Z, Z + u**2)), expand(B.subs(Z, Z + u**2))
    print(f"[R3 non-depressed] a_2 = {Poly(An, Z).all_coeffs()[1]}; J unchanged: {expand(jac(An, Bn) - jac(A, B)) == 0}")
    Ad, Bd = depress(An, Bn, 3)
    ok &= expand(Ad - A) == 0 and expand(Bd - B) == 0 and theorem_steps("R3 depressed back", Ad, Bd, 3, 4)
    # --- R4: 3 | N without descent: (A, A^2 + Z + 7): J(A0,B0) = 0 (Lemma A hypothesis fails), yet the
    # resultant is invariant under the target shear, so integrality survives; descent gives N=1.
    A6 = Z**3 + 2*Z + u**3 + u; B6 = expand(A6**2 + Z + 7)
    W, m = adapted_W(A6, 3); J06 = jac(top(A6, W, m), top(B6, W, m))
    R6 = Poly(expand(resultant(A6 - X, B6 - Y, Z)), u)
    print(f"[R4 3|N no descent] J={jac(A6,B6)} J(A0,B0)={J06} (0 expected) | Res(A-X,B-Y) deg_u={R6.degree()} lc={R6.LC()} | shear-invariance: {expand(R6.as_expr() - resultant(A6 - X, Z + 7 - (Y - X**2), Z)) == 0}")
    ok &= J06 == 0 and R6.LC().free_symbols == set()
    # --- R5: Lemma A random test (weights (W,6)): random depressed WH A0 != Z^3 and monic WH B0, 3 !| N
    fails = 0
    for _ in range(60 if QUICK else 200):
        N = random.choice([4, 5, 7, 8, 10, 11]); W = random.choice([6, 12, 9])
        A0 = Z**3 + (random.randint(-3, 3) * u**(W // 3) * Z if W % 3 == 0 else 0) + (random.randint(-3, 3) * u**(W // 2) if W % 2 == 0 else 0)
        if expand(A0 - Z**3) == 0:
            continue
        B0 = Z**N + sum(random.randint(-3, 3) * u**((N - k) * W // 6) * Z**k for k in range(N) if ((N - k) * W) % 6 == 0)
        if jac(A0, B0) == 0:
            fails += 1; print("   Lemma A random FAIL:", A0, B0)
    print(f"[R5 Lemma A random] failures={fails} (0 expected); structured J=0 cases: (H^2,H^3) {jac(expand((Z**2+u**2)**2), expand((Z**2+u**2)**3))}, ((Z+u)^3,(Z+u)^5) {jac(expand((Z+u)**3), expand((Z+u)**5))}")
    ok &= fails == 0
    # --- R6: Theorem 2 (4,5) member from the packet's parametrization, re-derived by linear solve
    A45 = Z**4 + 3*u**2*Z**2 + Rational(9, 8)*u**4  # beta=0, gamma=alpha^2/8, alpha=3, s=u  (check_d4.py family)
    mem, npar = linear_members(A45, 4, 5, 5, want=2)
    print(f"[R6 Theorem 2 (4,5) A={A45}] params={npar} points={len(mem)}")
    for i, Bm in enumerate(mem):
        ok &= theorem_steps(f"R6 (4,5) pt{i}", A45, Bm, 4, 5)
    # --- R7: residual probe (4,6): A = (Z^2+u)^2 + Z (depressed, gcd 2): does any B of Z-degree 6 have J in C[u]\0?
    A46 = expand((Z**2 + u)**2 + Z)
    mem, npar = linear_members(A46, 4, 6, 6, want=3)
    print(f"[R7 residual (4,6) A={A46}] params={npar} points with J!=0: {len(mem)} (theorem makes no claim here)")
    for i, Bm in enumerate(mem[:1]):
        W, m = adapted_W(A46, 4); J0 = jac(top(A46, W, m), top(Bm, W, m))
        R = Poly(expand(resultant(A46 - X, Bm - Y, Z)), u)
        print(f"   J={factor(jac(A46,Bm))} J(A0,B0)={J0} Res lc={R.LC()} deg_u={R.degree()}")
    print(f"REVIEW CHECKS {'OK' if ok else 'FAILED'} wall={time.time()-t0:.1f}s")
    return ok


if __name__ == '__main__':
    sys.exit(0 if main() else 1)
