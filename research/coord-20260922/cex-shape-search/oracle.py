"""Independent behavioural oracle for the S-lemma engine.

(1) Explicit Keller pairs (automorphisms, M = x): plug P numerically, solve the
    (linear) c_t system with the engine, compare the engine's J with the
    Jacobian [P,Q] computed directly by sympy from the known partner Q.
(2) J = 0 squares at the target's own M = x y^3: P = F^2 with random F
    (top x^11 y^33, chart envelope for F) satisfies every constraint of
    layers 0..Lchk of cell88 with c_t = 0, and J = 0 there by construction.
(3) Random non-square P in the cell violates a constraint by layer 2.
"""
import random, sympy as sp
from lcascade import Cascade
from solver2 import State, solve_layer
import controls, target

X, Y = sp.symbols('x y')
p = controls.P_MOD

def plug(C, polyP, extra_zero=()):
    """numeric substitution of P's coefficients (sympy poly in X,Y)."""
    d = {}
    coeffs = sp.Poly(polyP, X, Y).as_dict()
    for (a, b), i in C.pv.items():
        c = sp.Rational(coeffs.get((a, b), 0))
        d[C.names[i]] = C.ctx.from_dict({(0,) * len(C.names):
                                         int(c.p) * pow(int(c.q), p - 2, p) % p})
    C.set_subs(d)

def check_pair(name, Pe, Qe, cQ):
    al, be, r, s, rho, fz = controls.SHAPES[name]
    top = (r * al, r * be)
    C = Cascade(al, be, r, s, controls.full_supp(r * (al + be), top), rho, p=p)
    plug(C, Pe)
    S = State(C)
    J = None
    for L in range(C.last_layer() + 1):
        eqs, jc = S.C.constraints(L)
        kids = solve_layer(S, eqs)
        assert len(kids) == 1, (name, L, len(kids))
        S = kids[0]
        if jc is not None:
            J = S.C.apply_subs(jc)
    direct = sp.expand(sp.diff(Pe, X) * sp.diff(Qe, Y) - sp.diff(Pe, Y) * sp.diff(Qe, X))
    # engine normalises Q's top coefficient to 1: [P, Q/cQ] = direct/cQ
    dv = sp.Rational(direct) / cQ
    dm = int(dv.p) * pow(int(dv.q), p - 2, p) % p
    ok = J is not None and J.is_constant() and int(J.leading_coefficient()) % p == dm
    print("%s: resid=%d J_engine=%s J_direct=%s (mod p %d) %s" % (
        name, len(S.resid), J, direct, dm, "PASS" if ok else "FAIL"))

def check_square(Lchk=12, seed=1):
    random.seed(seed)
    F = X**11 * Y**33
    for a in range(12):
        for b in range(0, 22 + a):         # F envelope b <= 22+a, face (a,22+a) dropped
            if random.random() < 0.5:
                F += random.randint(-5, 5) * X**a * Y**b
    Pe = sp.expand(F**2)
    # normalise [x^22 y^65]P = 0 by y -> y - c/66
    c65 = sp.Poly(Pe, X, Y).as_dict().get((22, 65), 0)
    Fs = sp.expand(F.subs(Y, Y - sp.Rational(c65, 66)))
    Pe = sp.expand(Fs**2)
    C = target.mk88(Lstop=Lchk)()
    plug(C, Pe)
    for t, i in C.cv.items():
        C.subs[C.names[i]] = C.ctx.from_dict({})
    C.refresh()
    bad = 0
    for L in range(Lchk + 1):
        eqs, jc = C.constraints(L)
        bad += sum(1 for f in eqs if not f.is_zero())
    print("square P=F^2 (cell88, layers 0..%d): violated constraints = %d %s"
          % (Lchk, bad, "PASS" if bad == 0 else "FAIL"))
    # (3) perturb one line-1 coefficient far from the square: must violate
    Pe2 = Pe + 7 * X**3 * Y**46
    C = target.mk88(Lstop=Lchk)()
    plug(C, Pe2)
    for t, i in C.cv.items():
        C.subs[C.names[i]] = C.ctx.from_dict({})
    C.refresh()
    first = None
    for L in range(Lchk + 1):
        eqs, jc = C.constraints(L)
        if any(not f.is_zero() for f in eqs):
            first = L; break
    print("perturbed P (+7 x^3 y^46): first violated layer = %s %s"
          % (first, "PASS" if first is not None else "FAIL"))

if __name__ == "__main__":
    check_pair("posA_x4_x2", X + (Y + X**2)**2, Y + X**2, 1)
    check_pair("posD_x6_x3", X + (Y + X**3)**2, Y + X**3, 1)
    check_pair("posE_x8_x4", 3 * X + 2 + (Y + X**4 + 5 * X)**2, Y + X**4 + 5 * X, 1)
    check_pair("posB_x3_x1", Y + X**3 + 4 * X**2, X, 1)
    check_square()
