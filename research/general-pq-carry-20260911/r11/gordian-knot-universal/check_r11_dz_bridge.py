"""Independent oracle for R11-04 (Davenport-Zannier characterisation, bridge).

Predictions stated BEFORE running (see 04-h9-h10-bridge-davenport-zannier.md):
 P1 Identity (3): -k^{m-1} W = C' h - n C h', where W = n h'k - m h k' and
    C = k^m - c_infty h^n, for ARBITRARY coprime h,k of degrees mE,nE.
 P2 (forward) W in C^*  =>  deg C = E*K+1 and C squarefree,  K = mn-m-n.
 P3 (converse) deg C <= E*K+1 and C != 0  =>  W is a nonzero constant.
 P4 Mason-Stothers equality (2): max(deg A,deg B,deg C) = deg rad(ABC) - 1.
 P5 Bridge (5): n h'k - m h k' = -(m h k' - n h' k), i.e. the H9 contact
    Wronskian equals minus the R9-05 note 22 equality-order Wronskian
    W_22(z)=m f g'-n f' g at f=h, g=k.  So deg W_22 = 0 exactly at a contact.
 P6 Degeneration: at the parameter where W = 0, ALL of squarefreeness of h,
    squarefreeness of k, coprimality and deg C = E*K+1 fail simultaneously.
 P7 A generic (non-DZ) coprime pair has deg W > 0 and deg C > E*K+1, i.e. the
    characterisation is not vacuous.
No Groebner basis over Q; all solves are linear or univariate.
"""
import sympy as sp

z, a = sp.symbols('z a')
fails = 0
def report(ok, name):
    global fails
    print(('PASS ' if ok else 'FAIL ') + name)
    if not ok:
        fails += 1

def data(h, k, m, n, E):
    h, k = sp.expand(h), sp.expand(k)
    W = sp.expand(n*sp.diff(h, z)*k - m*h*sp.diff(k, z))
    c = sp.simplify(sp.LC(sp.Poly(k, z))**m/sp.LC(sp.Poly(h, z))**n)
    C = sp.expand(k**m - c*h**n)
    return h, k, W, c, C

# --- witnesses -------------------------------------------------------------
r3 = sp.Rational(1, 3)
W351h = z**3 + 3**sp.Rational(2, 3)*z + 1
W351k = (z**5 + 5*3**sp.Rational(2, 3)*z**3/3 + 5*z**2/3
         + 5*3**sp.Rational(1, 3)*z/3 + 10*3**sp.Rational(2, 3)/9)
CASES = [
    ('(2,3,1) family', z**2 + a, z**3 + sp.Rational(3, 2)*a*z, 2, 3, 1, {a: 7}),
    ('(2,3,1) a=-1', z**2 - 1, z**3 - sp.Rational(3, 2)*z, 2, 3, 1, {}),
    ('(3,5,1) algebraic', W351h, W351k, 3, 5, 1, {}),
]

ok1 = ok2 = ok4 = ok5 = True
for lab, h0, k0, m, n, E in [(c[0], c[1], c[2], c[3], c[4], c[5]) for c in CASES]:
    sub = dict(CASES[[c[0] for c in CASES].index(lab)][6])
    h, k, W, c, C = data(sp.expand(h0.subs(sub)), sp.expand(k0.subs(sub)), m, n, E)
    K = m*n - m - n
    # P1 identity (3)
    lhs = sp.expand(-k**(m - 1)*W)
    rhs = sp.expand(sp.diff(C, z)*h - n*C*sp.diff(h, z))
    ok1 = ok1 and sp.simplify(sp.expand(lhs - rhs)) == 0
    # P2
    Wc = sp.simplify(sp.radsimp(W))
    isconst = sp.simplify(sp.diff(Wc, z)) == 0 and sp.simplify(Wc) != 0
    Cp = sp.Poly(sp.expand(sp.radsimp(C)), z)
    ok2 = ok2 and isconst and Cp.degree() == E*K + 1 \
        and sp.simplify(sp.radsimp(sp.discriminant(Cp))) != 0
    # P4 Mason-Stothers equality
    degA = sp.degree(sp.expand(k**m), z)
    rad = sp.degree(h, z) + sp.degree(k, z) + Cp.degree()
    ok4 = ok4 and max(degA, Cp.degree()) == rad - 1 == m*n*E
    # P5 bridge
    W22 = sp.expand(m*h*sp.diff(k, z) - n*sp.diff(h, z)*k)
    ok5 = ok5 and sp.simplify(sp.expand(W + W22)) == 0 \
        and sp.degree(sp.Poly(sp.expand(sp.radsimp(W22)), z), z) == 0
report(ok1, 'P1 identity -k^{m-1}W = C h - n C h  holds on every witness')
report(ok2, 'P2 W in C^* => deg C = E*K+1 and C squarefree')
report(ok4, 'P4 Mason-Stothers equality max deg = deg rad(ABC) - 1 = mnE')
report(ok5, 'P5 bridge: contact Wronskian = -(R9-05/22 Wronskian), degree 0')

# --- P1 on ARBITRARY coprime pairs (identity must be unconditional) ---------
ok1b = True
for (m, n, E, h0, k0) in [(2, 3, 1, z**2 + z + 3, z**3 - 2*z + 5),
                          (3, 4, 1, z**3 + 1, z**4 + z + 2),
                          (2, 5, 2, z**4 - z + 1, z**10 + 3*z**2 - 1)]:
    h, k, W, c, C = data(h0, k0, m, n, E)
    lhs = sp.expand(-k**(m - 1)*W)
    rhs = sp.expand(sp.diff(C, z)*h - n*C*sp.diff(h, z))
    ok1b = ok1b and sp.simplify(lhs - rhs) == 0
report(ok1b, 'P1b identity (3) holds for arbitrary (non-DZ) coprime pairs')

# --- P3 converse -----------------------------------------------------------
ok3 = True
for (m, n, E, h0, k0) in [(2, 3, 1, z**2 - 1, z**3 - sp.Rational(3, 2)*z),
                          (3, 5, 1, W351h, W351k)]:
    h, k, W, c, C = data(h0, k0, m, n, E)
    K = m*n - m - n
    if sp.degree(sp.Poly(sp.expand(sp.radsimp(C)), z), z) <= E*K + 1 and sp.simplify(C) != 0:
        Wc = sp.simplify(sp.radsimp(W))
        ok3 = ok3 and sp.simplify(sp.diff(Wc, z)) == 0 and sp.simplify(Wc) != 0
report(ok3, 'P3 converse: deg C <= E*K+1 and C != 0 => W is a nonzero constant')

# --- P6 degeneration at a=0 ------------------------------------------------
h, k, W, c, C = data((z**2 + a).subs(a, 0), (z**3 + sp.Rational(3, 2)*a*z).subs(a, 0), 2, 3, 1)
ok6 = (sp.simplify(W) == 0 and sp.simplify(C) == 0
       and sp.discriminant(sp.Poly(h, z)) == 0
       and sp.discriminant(sp.Poly(k, z)) == 0
       and sp.resultant(h, k, z) == 0)
report(ok6, 'P6 at W=0 squarefreeness, coprimality and deg C all fail together')

# --- P7 non-vacuity --------------------------------------------------------
h, k, W, c, C = data(z**2 + z + 3, z**3 - 2*z + 5, 2, 3, 1)
K = 6 - 2 - 3
ok7 = sp.degree(sp.Poly(W, z), z) > 0 and sp.degree(sp.Poly(C, z), z) > K + 1
report(ok7, 'P7 a generic coprime pair has deg W>0 and deg C>E*K+1')

print('TOTAL FAILS', fails)
print('SCOPE: exact regressions for R11-04; no H9/H10/JC2 claim.')
