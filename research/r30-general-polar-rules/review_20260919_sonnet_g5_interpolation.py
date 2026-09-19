"""Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

Independent re-derivation for R30 node 24/25 (q=3 [2,2,1,1] g5 interpolation).

Different tool (plain sympy, not Sage) and different code from the checker.
(A) symbolic re-derivation of det(M)=b*(1-S)/(2*P*R) and the S=1 augmented
minors (7)/(8); (B) on random concrete rational (a,S,P,b) with the packet
solved from J2=J3=0 by an independent linear solve, cross-check the exact
g5(root) value from the note's 2-jet truncated method against a FULL
(untruncated, higher-order) series-reversion solve of Psi_u=0 -- this tests
the note's nontrivial claim that a 2-jet approximate critical point already
gives the exact order-5 coefficient of Psi along the true critical graph.
"""
import random
import sympy as sp

u, s, a, S, P, b = sp.symbols("u s a S P b")

# --- (A) symbolic determinant and S=1 minors, independent implementation ---
t = u - a
A0sym = sp.expand(t**2*(t-1)**2*(t**2 - S*t + P))
B0sym = sp.expand(b*t*(t-1))
Apoly = sp.Poly(A0sym, u)
acoef = [Apoly.coeff_monomial(u**j) for j in range(7)]
a2s, a3s, a4s, a5s = acoef[2], acoef[3], acoef[4], acoef[5]
tail_C = -2*a4s*u**3 - 2*a5s*u**4 - 2*u**5

rows, rhs = [], []
for root in (a, a+1):
    w2 = sp.diff(A0sym, u, 2).subs(u, root)/2
    alpha3 = sp.diff(A0sym, u, 3).subs(u, root)/6
    q = sp.diff(B0sym, u).subs(u, root)
    j2c = tail_C.subs(u, root) - q**2/(4*w2)
    j3c = (-b*root - q*sp.diff(tail_C, u).subs(u, root)/(2*w2)
           + b*q**2/(4*w2**2) - alpha3*q**3/(8*w2**3))
    rows.append([1, root, root**2, 0]); rhs.append(-j2c)
    rows.append([0, -q/(2*w2), -q*root/w2, 1]); rhs.append(-j3c)

M = sp.Matrix(rows)
Rsep = 1 - S + P
detM = sp.factor(M.det())
assert sp.simplify(detM - b*(1-S)/(2*P*Rsep)) == 0
print("[A] PASS: det(M) =", detM, "== b*(1-S)/(2*P*(1-S+P)) (own linear-algebra code)")

# S=1 augmented minors, independent of Sage's matrix_from_columns
M1 = M.subs(S, 1)
rhs1 = sp.Matrix([sp.together(r.subs(S, 1)) for r in rhs])
aug1 = M1.row_join(rhs1)
expected = [a**2*b*(a+1)**2/P, a*b*(a+1)*(2*a+1)/P, a*b*(a+1)/P,
            -a*b**2*(a+1)/(2*P**2), 0]
for omit in range(5):
    cols = [j for j in range(5) if j != omit]
    sub = aug1[:, cols]
    got = sp.simplify(sub.det() - expected[omit])
    assert got == 0, (omit, sub.det(), expected[omit])
print("[A] PASS: all 5 augmented S=1 minors match note eq.(7) (own sympy code)")
print("[A] PASS: on b*P!=0 the 4th minor -a*b^2*(a+1)/(2*P^2)=0 forces a*(a+1)=0")


print()
# --- (B) concrete random instances: reconstruct the packet by an
# independent linear solve, then cross-check g5 by TWO independent methods:
# the note's 2-jet truncated shortcut vs a full (order-5) series-reversion
# solve of the true critical branch u(s).  This tests the nontrivial claim
# that a 2-jet approximate critical point already fixes the exact s^5
# coefficient of Psi along the branch (the resonance/stationarity argument).
random.seed(20260919)


def rand_q(lo=-5, hi=5, den=3):
    while True:
        v = sp.Rational(random.randint(lo, hi), random.randint(1, den))
        if v != 0:
            return v


def g5_two_ways(av, Sv, Pv, bv, root_is_a):
    t_ = u - av
    A0n = sp.expand(t_**2*(t_-1)**2*(t_**2 - Sv*t_ + Pv))
    B0n = sp.expand(bv*t_*(t_-1))
    Apoly = sp.Poly(A0n, u)
    acoef = [Apoly.coeff_monomial(u**j) for j in range(7)]
    a2n, a3n, a4n, a5n = acoef[2], acoef[3], acoef[4], acoef[5]
    tail_Cn = -2*a4n*u**3 - 2*a5n*u**4 - 2*u**5

    rowsn, rhsn = [], []
    for root in (av, av+1):
        w2 = sp.diff(A0n, u, 2).subs(u, root)/2
        alpha3 = sp.diff(A0n, u, 3).subs(u, root)/6
        q = sp.diff(B0n, u).subs(u, root)
        j2c = tail_Cn.subs(u, root) - q**2/(4*w2)
        j3c = (-bv*root - sp.diff(tail_Cn, u).subs(u, root)*q/(2*w2)
               + bv*q**2/(4*w2**2) - alpha3*q**3/(8*w2**3))
        rowsn.append([1, root, root**2, sp.S(0)]); rhsn.append(-j2c)
        rowsn.append([sp.S(0), -q/(2*w2), -q*root/w2, sp.S(1)]); rhsn.append(-j3c)
    Mn = sp.Matrix(rowsn)
    rhsn = sp.Matrix(rhsn)
    C0v, C1v, C2v, d0v = Mn.solve(rhsn)

    Cn = C0v + C1v*u + C2v*u**2 + tail_Cn
    Dn = d0v - bv*u
    En = u**4 + a5n*u**3 + a4n*u**2 - (C2v+a3n)*u - (C1v+a2n)
    Psin = A0n + s*B0n + s**2*Cn + s**3*Dn + s**4*En

    rho = av if root_is_a else av+1

    # (i) note's 2-jet truncated method, own implementation
    w2r = sp.diff(A0n, u, 2).subs(u, rho)/2
    a3r = sp.diff(A0n, u, 3).subs(u, rho)/6
    qr = sp.diff(B0n, u).subs(u, rho)
    C1loc = sp.diff(Cn, u).subs(u, rho)
    t1 = -qr/(2*w2r)
    t2 = -(3*a3r*t1**2 + 2*bv*t1 + C1loc)/(2*w2r)
    branch_trunc = rho + t1*s + t2*s**2
    ser_trunc = sp.series(Psin.subs(u, branch_trunc), s, 0, 6).removeO()
    g5_trunc = -sp.Poly(sp.expand(ser_trunc), s).coeff_monomial(s**5)

    # (ii) full order-5 series reversion of Psi_u(s,rho+t(s))=0, own code,
    # independent of (i) and of the checker's algorithm.
    Psi_u = sp.diff(Psin, u)
    tsy = sp.symbols("tt1 tt2 tt3 tt4 tt5")
    tser = sum(tsy[i]*s**(i+1) for i in range(5))
    F = sp.expand(Psi_u.subs(u, rho + tser))
    Fs = sp.series(F, s, 0, 6).removeO()
    Fpoly = sp.Poly(sp.expand(Fs), s)
    sol = {}
    for order in range(1, 6):
        eq = sp.expand(Fpoly.coeff_monomial(s**order).subs(sol))
        val = sp.solve(sp.Eq(eq, 0), tsy[order-1])[0]
        sol[tsy[order-1]] = val
    branch_full = rho + tser.subs(sol)
    ser_full = sp.series(Psin.subs(u, branch_full), s, 0, 6).removeO()
    g5_full = -sp.Poly(sp.expand(ser_full), s).coeff_monomial(s**5)

    return sp.nsimplify(g5_trunc), sp.nsimplify(g5_full)


trials = 0
for root_is_a in (True, False):
    for _ in range(3):
        while True:
            av, Sv, Pv, bv = rand_q(), rand_q(), rand_q(), rand_q()
            Rv = 1 - Sv + Pv
            if Sv != 1 and Pv != 0 and Rv != 0 and (Sv**2-4*Pv) != 0:
                break
        g5t, g5f = g5_two_ways(av, Sv, Pv, bv, root_is_a)
        match = sp.simplify(g5t - g5f) == 0
        trials += 1
        print(f"[B] root_is_a={root_is_a} trial (a,S,P,b)=({av},{Sv},{Pv},{bv}):",
              "2-jet==full-branch:", match)
        assert match

print(f"[B] PASS: {trials}/{trials} random trials -- the 2-jet truncated")
print("    critical-point shortcut and the full order-5 series-reversion of")
print("    the true branch give an IDENTICAL exact s^5 coefficient of Psi.")
print("    This independently confirms the resonance/stationarity argument")
print("    (Psi_u=O(s^3) => critical-value error O(s^6)) used to justify (9)-(10).")
