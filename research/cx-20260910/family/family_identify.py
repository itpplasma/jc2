#!/usr/bin/env python3
"""CX / family lane.  Part 1 (identities) and Part 2 (explicit identification).

Every assertion below is an exact symbolic identity in SymPy 1.14; nothing is
numerical.  Output is a list of PASS lines; a failure raises AssertionError.
"""
import json
import sympy as sp

OUT = []


def check(name, cond):
    assert cond, "FAILED: " + name
    OUT.append("PASS  " + name)


# ---------------------------------------------------------------- Part 1 ----
# Binary forms of degree d in (X, Y); coefficient vector (u_0,...,u_d) with
# form = sum u_i X^(d-i) Y^i.

X, Y, lam = sp.symbols('X Y lam')


def form(sym, d):
    cs = sp.symbols('%s0:%d' % (sym, d + 1))
    return cs, sum(cs[i] * X ** (d - i) * Y ** i for i in range(d + 1))


def res_binary(P, Q, a, b):
    """Resultant of binary forms of degrees a, b via the Sylvester matrix of
    the dehomogenisations in u = X/Y, treated as degree-a and degree-b
    polynomials (i.e. the classical resultant of binary forms)."""
    u = sp.symbols('u')
    p = sp.Poly(P.subs({X: u, Y: 1}), u)
    q = sp.Poly(Q.subs({X: u, Y: 1}), u)
    # pad to formal degrees a and b
    pc = [p.as_expr().coeff(u, a - i) for i in range(a + 1)]
    qc = [q.as_expr().coeff(u, b - i) for i in range(b + 1)]
    n = a + b
    M = sp.zeros(n, n)
    for r in range(b):
        for i in range(a + 1):
            M[r, r + i] = pc[i]
    for r in range(a):
        for i in range(b + 1):
            M[b + r, r + i] = qc[i]
    return sp.expand(M.det())


# scaling / bihomogeneity of the resultant, checked for several (a,b)
for (a, b) in [(1, 1), (1, 2), (2, 1), (1, 3), (2, 3), (2, 2), (3, 1)]:
    Lc, L = form('l', a)
    Qc, Q = form('q', b)
    R = res_binary(L, Q, a, b)
    Rs = res_binary(sp.expand(lam * L), sp.expand(Q / lam), a, b)
    check("Res(lam*L, lam^-1*Q) = lam^(b-a) Res(L,Q) for (a,b)=(%d,%d)" % (a, b),
          sp.simplify(sp.expand(Rs - lam ** (b - a) * R)) == 0)
    # separate bihomogeneity
    m1, m2 = sp.symbols('m1 m2')
    R2 = res_binary(sp.expand(m1 * L), sp.expand(m2 * Q), a, b)
    check("Res is bihomogeneous of bidegree (b,a) for (a,b)=(%d,%d)" % (a, b),
          sp.simplify(sp.expand(R2 - m1 ** b * m2 ** a * R)) == 0)
    # Euler relation used for smoothness of {Res=1}
    eul = sp.expand(sum(Lc[i] * sp.diff(R, Lc[i]) for i in range(a + 1)) - b * R)
    check("Euler relation in L-variables for (a,b)=(%d,%d)" % (a, b), eul == 0)

# The Sylvester differential: ker of (l,q) -> l*Q + L*q is C*(L,-Q) when
# Res(L,Q) != 0, and dRes(L,-Q) = (b-a) Res.  Checked for (1,2),(1,3),(2,3).
for (a, b) in [(1, 2), (1, 3), (2, 3), (2, 2)]:
    Lc, L = form('l', a)
    Qc, Q = form('q', b)
    R = res_binary(L, Q, a, b)
    dR = (sum(Lc[i] * sp.diff(R, Lc[i]) for i in range(a + 1))
          - sum(Qc[j] * sp.diff(R, Qc[j]) for j in range(b + 1)))
    check("dRes along the orbit direction (L,-Q) equals (b-a)Res, (a,b)=(%d,%d)"
          % (a, b), sp.expand(dR - (b - a) * R) == 0)

# ---------------------------------------------------------------- Part 2 ----
# (a,b) = (1,2).  L = A*X + B*Y, Q = C*X^2 + D*X*Y + E*Y^2.
A, B, C, D, E = sp.symbols('A B C D E')
y, z = sp.symbols('y z')

Lf = A * X + B * Y
Qf = C * X ** 2 + D * X * Y + E * Y ** 2
cub = sp.expand(Lf * Qf)
coef = [sp.expand(cub.coeff(X, 3 - i).coeff(Y, i)) for i in range(4)]
check("LQ coefficients are (AC, AD+BC, AE+BD, BE)",
      coef == [A * C, sp.expand(A * D + B * C), sp.expand(A * E + B * D), B * E])

Res12 = res_binary(Lf, Qf, 1, 2)
check("Res(L,Q) = A^2 E - A B D + B^2 C", sp.expand(Res12 - (A**2*E - A*B*D + B**2*C)) == 0)

# The slice S = {Res = 1} \cap {coefficient of X^2 Y = 1} inside C^5.
f1 = A**2 * E - A * B * D + B**2 * C - 1
f2 = A * D + B * C - 1

# Explicit polynomial chart phi : C^3 -> S, coordinates (A, y, z).
Bp = 1 + A * y
Cp = 1 - sp.Rational(3, 2) * A * y + A**2 * z
Dp = sp.Rational(1, 2) * y - A * z + sp.Rational(3, 2) * A * y**2 - A**2 * y * z
Ep = -2 * z + 4 * y**2 - 4 * A * y * z + 3 * A * y**3 - 2 * A**2 * y**2 * z
sub = {B: Bp, C: Cp, D: Dp, E: Ep}

check("phi lands in {Res = 1}", sp.expand(f1.subs(sub)) == 0)
check("phi lands in {AD+BC = 1}", sp.expand(f2.subs(sub)) == 0)

# Explicit polynomial inverse on S.
y_inv = 2 * B * D - A * E
check("y = 2BD - AE on the image of phi", sp.expand(y_inv.subs(sub) - y) == 0)
Zq = C + sp.Rational(3, 2) * B - sp.Rational(5, 2)
s_inv = y_inv * (sp.Rational(3, 2) - C) - D
z_inv = sp.expand((4 * y_inv**2 - 4 * y_inv * s_inv + 3 * y_inv**2 * (B - 1)
                   - 2 * y_inv**2 * Zq - E) / 2)
check("z = explicit polynomial in (A,B,C,D,E) on the image of phi",
      sp.expand(z_inv.subs(sub) - z) == 0)
OUT.append("INFO  z = " + sp.srepr(sp.Poly(z_inv, A, B, C, D, E).as_expr())[:0] +
           str(sp.expand(z_inv)))

# ... and the inverse really is a two-sided inverse: phi(A, y_inv, z_inv) = id
# on S, modulo the ideal (f1, f2).
G_ideal = sp.groebner([f1, f2], A, B, C, D, E, order='lex')
for nm, expr in [('B', Bp), ('C', Cp), ('D', Dp), ('E', Ep)]:
    r = sp.expand(expr.subs({y: y_inv, z: z_inv}) - sp.Symbol(nm))
    check("phi(A, y(P), z(P)) recovers %s modulo I(S)" % nm,
          G_ideal.reduce(r)[1] == 0)

# Smoothness of S: rank of the 2x5 Jacobian is 2 at every point of S.
J = sp.Matrix([[sp.diff(f1, v) for v in (A, B, C, D, E)],
               [sp.diff(f2, v) for v in (A, B, C, D, E)]])
check("df1 has E-entry A^2 and df2 has E-entry 0", J[0, 4] == A**2 and J[1, 4] == 0)
# A = 0 forces B = C = 1 on S
gb0 = sp.groebner([f1, f2, A], A, B, C, D, E, order='lex')
check("A=0 on S forces B=1", gb0.reduce(B - 1)[1] == 0)
check("A=0 on S forces C=1", gb0.reduce(C - 1)[1] == 0)
minor = sp.expand((J[0, 1] * J[1, 2] - J[0, 2] * J[1, 1]).subs({A: 0, B: 1, C: 1}))
check("on {A=0} subset S the (B,C) minor equals 1", minor == 1)

# The three components of the sliced multiplication map, in coordinates (A,y,z).
G1 = sp.expand(coef[0].subs(sub))
G2 = sp.expand(coef[2].subs(sub))
G3 = sp.expand(coef[3].subs(sub))
check("slice really is the hyperplane {second coefficient = 1}",
      sp.expand(coef[1].subs(sub)) == 1)

G1_t = A - sp.Rational(3, 2) * A**2 * y + A**3 * z
G2_t = (sp.Rational(1, 2) * y - 3 * A * z + 6 * A * y**2 - 6 * A**2 * y * z
        + sp.Rational(9, 2) * A**2 * y**3 - 3 * A**3 * y**2 * z)
G3_t = (-2 * z + 4 * y**2 - 6 * A * y * z + 7 * A * y**3 - 6 * A**2 * y**2 * z
        + 3 * A**2 * y**4 - 2 * A**3 * y**3 * z)
check("G1 equals the printed reduced form", sp.expand(G1 - G1_t) == 0)
check("G2 equals the printed reduced form", sp.expand(G2 - G2_t) == 0)
check("G3 equals the printed reduced form", sp.expand(G3 - G3_t) == 0)

JG = sp.Matrix([[sp.diff(g, v) for v in (A, y, z)] for g in (G1, G2, G3)])
detG = sp.expand(JG.det())
check("det J(G1,G2,G3) = -1", detG == -1)

# ---- identification with the printed F=(a,b,c) of docs/control-normalization
x, zf = sp.symbols('x zf')
h = 1 + x * y
F1 = sp.expand(h**3 * zf + y**2 * h * (4 + 3 * x * y))
F2 = sp.expand(y + 3 * x * h**2 * zf + 3 * x * y**2 * (4 + 3 * x * y))
F3 = sp.expand(2 * x - 3 * x**2 * y - x**3 * zf)
JF = sp.Matrix([[sp.diff(f, v) for v in (x, y, zf)] for f in (F1, F2, F3)])
check("det JF = -2", sp.expand(JF.det()) == -2)

cov = {A: x, z: -zf / 2}
check("G1 = F3/2 under (A,y,z) = (x, y, -zf/2)", sp.expand(G1.subs(cov) - F3 / 2) == 0)
check("G2 = F2/2 under (A,y,z) = (x, y, -zf/2)", sp.expand(G2.subs(cov) - F2 / 2) == 0)
check("G3 = F1  under (A,y,z) = (x, y, -zf/2)", sp.expand(G3.subs(cov) - F1) == 0)

# ---- the field certificate t = y + 1/x is minus the root of L
t = sp.symbols('t')
u = sp.symbols('u')
Cu = G1 * u**3 + 1 * u**2 + G2 * u + G3          # dehomogenised cubic LQ, u = X/Y
root_L = -Bp / A                                  # root of L = A u + B
check("root of L equals -(y + 1/x) after A -> x",
      sp.simplify(root_L.subs({A: x}) + (y + 1 / x)) == 0)
check("the cubic vanishes at the root of L", sp.simplify(Cu.subs(u, root_L)) == 0)

af, bf, cf = sp.symbols('af bf cf')                # target coordinates of F
g_t = cf * t**3 - 2 * t**2 + bf * t - 2 * af
g_sub = {af: F1, bf: F2, cf: F3}
# t = y + 1/x, and (G1,G2,G3) = (F3/2, F2/2, F1)
g_here = sp.expand(g_t.subs(g_sub).subs({zf: -2 * z, x: A}))
gg = sp.expand(-2 * Cu.subs(u, -t))
check("g(t) = c t^3 - 2 t^2 + b t - 2a equals -2 * (LQ)(-t)",
      sp.expand(g_here - gg) == 0)
check("g(t) vanishes at t = y + 1/x",
      sp.simplify(g_t.subs(g_sub).subs(t, y + 1 / x)) == 0)
gp = sp.diff(g_t, t).subs(g_sub).subs(t, y + 1 / x)
check("g'(t) = 2/x at t = y + 1/x", sp.simplify(gp - 2 / x) == 0)
# Res = 1 <=> Q(root of L) = 1/A^2 <=> C'(root of L) = 1/A
Cp_u = sp.diff(Cu, u)
check("C'(root of L) = 1/A on the slice",
      sp.simplify(Cp_u.subs(u, root_L) - 1 / A) == 0)

# ---- the escaping/finite dichotomy in the target coordinates of F
# triple root of g: t0 = 2/(3c), b = 4/(3c), a = 4/(27 c^2)
cs = sp.symbols('cs', nonzero=True)
t0 = 2 / (3 * cs)
check("triple-root locus of g is (a,b,c) = (4/27c^2, 4/3c, c)",
      sp.simplify(sp.expand(cs * (t - t0)**3
                            - (cs * t**3 - 2 * t**2 + (4 / (3 * cs)) * t
                               - 2 * (4 / (27 * cs**2))))) == 0)

print("\n".join(OUT))
print("TOTAL CHECKS:", sum(1 for o in OUT if o.startswith("PASS")))
with open("family_identify_out.txt", "w") as fh:
    fh.write("\n".join(OUT) + "\nTOTAL CHECKS: %d\n"
             % sum(1 for o in OUT if o.startswith("PASS")))
