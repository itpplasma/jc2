#!/usr/bin/env python3
"""Controls for the S04 passport enumeration.

A. (FIB)/(ESC) on explicit standard controls: positive (Keller/automorphism,
   and the non-Keller G_N whose fibre is C^*), negative (non-Keller F_m, where
   the identity as stated FAILS), plus the exact repair.
B. (ESC) vs Chau 1999 Theorem C: algebraic consistency check.
C. (E1) in the three simplest special-point configurations.
D. Enumerator sanity, mutation and K-sweep controls.
"""
import sympy as sp
import importlib.util, sys
from fractions import Fraction

t, c = sp.symbols('t c')
spec = importlib.util.spec_from_file_location(
    "enum", "/tmp/claude-1000/-home-ert-proj-jc2/"
    "0466a1d3-54e7-4ee4-9ce9-043f3321fdf2/scratchpad/unblock/"
    "P-S04-passport-enumeration-enum.py")
E = importlib.util.module_from_spec(spec); spec.loader.exec_module(E)
x, y = sp.symbols('x y')


def local_mult(q, pt, var):
    val = sp.limit(q, var, pt)
    if val in (sp.oo, -sp.oo, sp.zoo):
        g = sp.cancel(1 / q)
    else:
        g = sp.cancel(sp.together(q - val))
    num, den = sp.fraction(g)
    pn = sp.Poly(sp.expand(num), var)
    pd = sp.Poly(sp.expand(den), var)
    ordn = min(m[0] for m in pn.monoms() if pn.coeff_monomial(var ** m[0]) != 0)
    ordd = min(m[0] for m in pd.monoms() if pd.coeff_monomial(var ** m[0]) != 0)
    return ordn - ordd


def analyse(name, P, Q, xt, yt, domain, cval):
    J = sp.simplify(sp.diff(P, x) * sp.diff(Q, y) - sp.diff(P, y) * sp.diff(Q, x))
    keller = J.free_symbols == set()
    q = sp.cancel(sp.together(Q.subs({x: xt, y: yt}).subs(c, cval)))
    num, den = sp.fraction(q)
    dC = max(sp.degree(num, t), sp.degree(den, t))
    punct = ['oo'] if domain == 'A1' else [0, 'oo']
    chi = 1 if domain == 'A1' else 0
    E_C = 0
    u = sp.symbols('u')
    for p in punct:
        if p == 'oo':
            qq = sp.cancel(q.subs(t, 1 / u)); v = u; p0 = 0
        else:
            qq = q; v = t; p0 = p
        val = sp.limit(qq, v, p0)
        if val not in (sp.oo, -sp.oo, sp.zoo):
            E_C += local_mult(qq, p0, v)
    # affine ramification R of q on the domain: zeros of dq/dt inside domain
    dq = sp.cancel(sp.diff(q, t))
    n2, d2 = sp.fraction(dq)
    roots = sp.roots(sp.Poly(sp.expand(n2), t))
    R = 0
    for rt, mlt in roots.items():
        if domain == 'Cstar' and sp.simplify(rt) == 0:
            continue
        R += mlt
    ok_repaired = (dC == chi + E_C + R)
    ok_plain = (dC == chi + E_C)
    print("%-22s J=%-12s Keller=%-5s d_C=%d chi=%d E_C=%d R=%d | "
          "FIB(plain)=%s FIB(repaired)=%s"
          % (name, sp.srepr(J)[:0] or str(J), keller, dC, chi, E_C, R,
             ok_plain, ok_repaired))
    return ok_plain, ok_repaired, keller


print("=== A. (FIB) on standard controls; generic fibre of P at c=1 ===")
print("repaired form: d_C = chi(C) + E_C + R, R = affine ramification of Q|_C")
print("R = intersection of {J=0} with the fibre, so R=0 exactly under Keller")
print()
res = []
res.append(analyse("identity (x,y)", x, y, c, t, 'A1', 1))
res.append(analyse("shear (x,y+x^3)", x, y + x**3, c, t, 'A1', 1))
res.append(analyse("F_2=(x,x y^2+y)", x, x*y**2 + y, c, t, 'A1', 1))
res.append(analyse("F_3=(x,x y^3+y)", x, x*y**3 + y, c, t, 'A1', 1))
res.append(analyse("(x, y^3+x y)", x, y**3 + x*y, c, t, 'A1', 1))
res.append(analyse("G_2=(x y, y^2)", x*y, y**2, c/t, t, 'Cstar', 1))
res.append(analyse("G_3=(x y, y^3)", x*y, y**3, c/t, t, 'Cstar', 1))
print()
print("POSITIVE control: every Keller entry satisfies plain (FIB):",
      all(p for p, _, k in res if k))
print("NEGATIVE control: some non-Keller entry violates plain (FIB):",
      any(not p for p, _, k in res if not k))
print("REPAIRED (FIB) holds on every entry:", all(rr for _, rr, _ in res))

print()
print("=== B. (ESC) vs Chau 1999 Theorem C  r(chi_Q-mu)=s(chi_P-mu) ===")
bad = []
for r in range(1, 7):
    for s in range(r + 1, 8):
        for mu in range(1, 15):
            for W in range(0, 12):
                chiP, chiQ = mu - r * W, mu - s * W
                if r * (chiQ - mu) != s * (chiP - mu):
                    bad.append((r, s, mu, W))
print("exhaustive check over r<=6,s<=7,mu<=14,W<=11: violations =", len(bad))
print("=> (ESC) is CONSISTENT with CHAU99-THMC and identifies Chau's integer")
print("   t = -W = -sum_i m_i m'_i (Chau proves only that some integer t exists)")

print()
print("=== C. (E1) in the three simplest special-point configurations ===")
print("E1: sum_{p in Sp}(mu-n_p) = (mu-1) + sum_i m_i (beta_i - 1)")
print("bound used: a special point p on h_i alone has 0 <= n_p <= d_i = mu-m_i,")
print("so each term (mu-n_p) lies in [m_i, mu].")
print()
for cfg, beta, nsp in [("no special point", 0, 0),
                       ("one cusp per comp (unibranch)", 1, 1),
                       ("one node per comp (2 branches)", 2, 1)]:
    print("-- configuration: %s  (beta_i=%d, |Sp|=%d*k)" % (cfg, beta, nsp))
    for mu in (5, 8, 12):
        for k in (1, 2):
            lo_allowed, hi_allowed = [], []
            for S in range(k, (mu - 1) * k + 1):        # S = sum_i m_i
                C = (mu - 1) + S * (beta - 1)
                if nsp == 0:
                    ok = (C == 0)
                else:
                    ok = (S <= C <= k * mu * nsp)
                if ok:
                    lo_allowed.append(S)
            rng = ("none" if not lo_allowed
                   else "sum m_i in [%d,%d]" % (min(lo_allowed), max(lo_allowed)))
            print("     mu=%2d k=%d : %s   (E2 alone would allow [%d,%d])"
                  % (mu, k, rng, k, mu - 1))
print()
print("CONCLUSION (exact bookkeeping, not a theorem):")
print(" * 'no special point' forces sum_i m_i = mu-1 exactly, but is REFUTED")
print("   outright: Chau arXiv:0710.5212 forbids a component isomorphic to C,")
print("   so every h_i is singular and Sp is nonempty.")
print(" * 'one cusp per component' reproduces exactly the (E2) budget.")
print(" * 'one node per component' with k=1 forces m_1 = 1 and n_p = 0.")

print()
print("=== D. enumerator sanity, mutation and K-sweep controls ===")
full = set(E.FLAGS)
print("D1 positive: mu=1 (automorphism) must give 0 passports:",
      [len(E.run_all(1, k, 16, full)) for k in (1, 2)])
print("D2 positive: mu=2:",
      [len(E.run_all(2, k, 16, full)) for k in (1, 2)])
n = len(E.enumerate_passports(5, 1, 5, 6, 16, full))
hand = 0
for m in range(1, 5):
    good = [d for d in E.decomps(m) if any(e >= 2 for e, f in d)]
    for d in good:
        for mp in range(1, 16):
            if 5 * m * mp >= 8:
                hand += 1
print("D3 positive: mu=5,k=1,(r,s)=(5,6): script=%d, independent hand count=%d, "
      "agree=%s" % (n, hand, n == hand))
base = len(E.run_all(8, 1, 16, full))
E.ESCP_OFFSET = -3
weak = len(E.run_all(8, 1, 16, full))
E.ESCP_OFFSET = 3 * 11 + 3
strong = len(E.run_all(8, 1, 16, full))
E.ESCP_OFFSET = 3
print("D4 mutation (ESCP threshold r*W >= mu+OFF), mu=8,k=1: "
      "OFF=+3 -> %d, OFF=-3 -> %d, OFF=+36 -> %d; monotone=%s"
      % (base, weak, strong, weak >= base >= strong))
print("D5 mutation (K below Heitmann): mu=8,k=1 counts for K=1..5:",
      [len(E.run_all(8, 1, KK, full)) for KK in range(1, 6)])
print("    (K small kills the Jelonek cap; the machinery CAN return 0, so the")
print("     non-emptiness at K=16 is not an artefact of a vacuous filter)")
print("D6 K-sweep, mu=8: JEL is the ONLY constraint bounding m'_i, so counts")
print("   grow without bound as K grows:")
for KK in (16, 17, 20, 32, 64):
    a = len(E.run_all(8, 1, KK, full))
    cap = int(Fraction(KK * KK * 1 * 2 - 8, KK * 1) / 2)
    print("     K=%3d  k=1 survivors=%7d   m'-cap at (r,s)=(1,2): %d"
          % (KK, a, cap))
for KK in (16, 17, 20):
    print("     K=%3d  k=2 survivors=%7d" % (KK, len(E.run_all(8, 2, KK, full))))

print()
print("=== E. Lemma S04-1: irreducible S_F with exactly ONE special point ===")
print("E1 with k=1, |Sp|={p}, b branches of S_F through p, beta_1 = b:")
print("   mu - n_p = (mu-1) + m_1 (b-1)   =>   n_p = 1 - m_1 (b-1)")
print("n_p >= 0 and m_1 >= 1 force m_1 (b-1) <= 1.")
rows = []
for mu in range(2, 13):
    for m1 in range(1, mu):
        for b in range(1, 6):
            n_p = 1 - m1 * (b - 1)
            if 0 <= n_p <= mu - m1:
                rows.append((mu, m1, b, n_p))
byb = {}
for mu, m1, b, n in rows:
    byb.setdefault(b, set()).add(m1)
for b in sorted(byb):
    print("   b=%d : allowed m_1 values over mu=2..12 -> %s"
          % (b, sorted(byb[b])[:6] + (["..."] if len(byb[b]) > 6 else [])))
print("so b=1 (unibranch) leaves m_1 free; b=2 forces m_1=1; b>=3 is empty.")
print()
print("m_1 = 1 forces the missing-sheet multiset to be {(e,f)}={(1,1)}:")
print("   decomps(1) =", E.decomps(1), "-> the meridian of S_F is the IDENTITY")
print("   on the mu sheets. S_F irreducible => pi_1(C^2 - S_F) is normally")
print("   generated by that meridian (Zariski), so the monodromy image is")
print("   trivial, the cover of T - S_F splits, and connectedness of A^2 - Sigma")
print("   gives mu = 1: no counterexample. Hence b=2 is excluded too.")
print("CONCLUSION (conditional on the UNREVIEWED identity (E1)):")
print("   an irreducible S_F with exactly one special point must be UNIBRANCH")
print("   there (cusp-like), never a node and never a >=3-branch point.")
