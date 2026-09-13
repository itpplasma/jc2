#!/usr/bin/env python3
"""Checks for one-problem-newton-polygon-statement.md (controller).

Part 1: the residual rows of the d=4 chart at m=2 are equivalent to
prescribed values of the first five tail coefficients tau_1..tau_5 of the
self-tail T={sum c_k F^(k/2)}_- (the forced tail), verified symbolically
for arbitrary rows F_6..F_2 and arbitrary tail coefficients: the row
operators are m(-lambda)^(3m) r^(m-1)(3 r d/dr + h) plus lower-tail terms.
Part 2: Lemma S in general form (every weighted face of F above the
Jacobian weight is an m-th power) on the explicit (2,3) parametrization for
two weights, checked by direct expansion.
Part 3: the forced tail values at m=2 (tau_1=tau_2=0, tau_3=ell/r,
tau_4=3ell+(a ell-kappa/2)/r-ell/r^2 for the normalized rows, and the
row-0 value tau_5) recomputed independently.
"""
import sympy as s
r, w = s.symbols('r w')
# ---------- Part 1: rows <-> tail, symbolic ----------
F6, F5, F4, F3, F2 = [s.Function(f'F{i}')(r) for i in (6,5,4,3,2)]
taus = [s.Function(f'tau{h}')(r) for h in range(1,6)]
F = F6*w**6 + F5*w**5 + F4*w**4 + F3*w**3 + F2*w**2      # rows below w^2 cannot reach rows 0..4 of J(F,T)
T = sum(taus[h-1]*w**(-h) for h in range(1,6))
J = s.expand(s.diff(F, r)*s.diff(T, w) - s.diff(F, w)*s.diff(T, r))
rows = {j: s.simplify(J.coeff(w, j)) for j in range(0,5)}
checks = 0
def ok(c, label):
    global checks
    assert c, label; checks += 1
# formula (3): [w^j]J(F,T) = sum_{i=j+2}^{6} ((i-j-1) F_i' tau_{i-j-1} + i F_i tau_{i-j-1}')  with sign convention of J(F,T)
Fi = {6:F6,5:F5,4:F4,3:F3,2:F2}
for j in range(0,5):
    formula = sum(-((i-j-1)*s.diff(Fi[i], r)*taus[i-j-2] + i*Fi[i]*s.diff(taus[i-j-2], r)) for i in range(j+2, 7))
    ok(s.simplify(rows[j] - formula) == 0, f'row {j} formula')
print(f'PASS Part 1: rows 0..4 of J(F,T) depend only on tau_1..tau_5 through the displayed operators ({checks} checks)')
# ---------- Part 3: forced tail at m=2 with the normalized top rows ----------
a, b, d, ell, kappa = s.symbols('a b d ell kappa')
f3c = s.symbols('f3_0:8'); f2c = s.symbols('f2_0:8')
sub = {F6: r**2, F5: -6*r**3 - 2*a*r**2 + 2*r,                      # normalized (c=lambda0=1, shifted) top rows of the (2,n) proof
       F4: (a*r-1)**2 - 2*r*(b*r**2+d*r+a),                          # [w^4](A^2+B) with B of w-degree <= 2
       F3: sum(c*r**k for k,c in enumerate(f3c)), F2: sum(c*r**k for k,c in enumerate(f2c))}
eqs = {j: s.expand(rows[j].subs(sub).doit()) for j in range(0,5)}
def solve_tau(h, eq_expr, known, order=(-4, 6)):
    coeffs = s.symbols(f'c_{h}_0:{order[1]-order[0]+1}')
    ansatz = sum(c*r**k for c, k in zip(coeffs, range(order[0], order[1]+1)))
    e = s.expand((eq_expr.subs(known).doit()).subs(taus[h-1], ansatz).doit()*r**8)
    sol = s.solve(s.Poly(e, r).coeffs(), coeffs, dict=True)
    assert len(sol)==1, (h, sol)
    val = s.expand(ansatz.subs(sol[0]))
    free = sorted(val.free_symbols & set(coeffs), key=str)
    return val, free
known = {}
t1, fr = solve_tau(1, eqs[4], known); ok(t1==0 and not fr, 'row 4 forces tau_1=0'); known[taus[0]] = 0
t2, fr = solve_tau(2, eqs[3], known); ok(t2==0 and not fr, 'row 3 forces tau_2=0'); known[taus[1]] = 0
t3, fr = solve_tau(3, eqs[2], known); ok(len(fr)==1 and s.simplify(t3 - fr[0]/r)==0, 'row 2 leaves tau_3 = ell/r (resonance r^-1)'); t3 = t3.subs(fr[0], ell); known[taus[2]] = t3
t4, fr = solve_tau(4, eqs[1] - kappa, known); ok(not fr and s.simplify(t4 - (3*ell + (a*ell - kappa/2)/r - ell/r**2))==0, 'tau_4 forced value matches the external note (6)'); known[taus[3]] = t4
t5, fr = solve_tau(5, eqs[0], known); ok(not fr, 'row 0 forces tau_5 with no new constant'); known[taus[4]] = t5
print('PASS Part 3: forced tail at m=2:  tau_1=tau_2=0, tau_3=ell/r, tau_4=', s.factor(t4), ', tau_5=', s.factor(t5))
# ---------- Part 2: Lemma S (weighted faces are squares) on the audited (2,3) endgame ----------
# The (2,3) certificate's endgame (rows 4..1 imposed): v=w-L, A=-r v^3 - v^2 + T v, B=z(r v^2 + v - T/2), T quadratic in r.
z, t0, t1, t2, L0 = s.symbols('z t0 t1 t2 L0')
v = s.Symbol('v'); Tq = t2*r**2 + t1*r + t0
Aend = -r*v**3 - v**2 + Tq*v; Bend = z*(r*v**2 + v - Tq/2)
Fend = s.expand((Aend**2 + Bend).subs(v, w))            # v is the shifted w; weights on (r,v) are weights on (r,w)
def weighted_top(P, aw, bw):
    parts={}
    for t in s.Add.make_args(s.expand(P)):
        pd=t.as_powers_dict(); wt=aw*pd.get(r,0)+bw*pd.get(w,0); parts[wt]=parts.get(wt,0)+t
    top=max(parts); return top, s.expand(parts[top])
def is_square_face(top, aw, bw):
    sv=s.Symbol('sv'); vv=s.Symbol('vv')
    poly=s.expand(top.subs({r: sv**aw, w: sv**bw*vv})).subs(sv,1)      # dehomogenized face polynomial in vv
    fac=s.factor_list(s.Poly(poly, vv))
    return all(e % 2 == 0 for _, e in fac[1])
for (aw,bw) in ((1,0),(1,1),(2,1),(1,2),(3,1),(0,1)):
    wt, top = weighted_top(Fend, aw, bw)
    sq = is_square_face(top, aw, bw)
    print(f'  endgame F, weight ({aw},{bw}): top weight {wt}, face is a square: {sq}')
    ok(sq, f'Lemma S at weight ({aw},{bw}) on the (2,3) endgame')
# Lemma S mechanism: the top weighted part of J(F,G) is the Jacobian of the top parts (checked symbolically on generic bivariate data)
Fg = sum(s.Symbol(f'p{i}{k}')*r**i*w**k for i in range(3) for k in range(3)); Gg = sum(s.Symbol(f'q{i}{k}')*r**i*w**k for i in range(3) for k in range(3))
for (aw,bw) in ((1,1),(2,1)):
    _,Ft = weighted_top(Fg,aw,bw); _,Gt = weighted_top(Gg,aw,bw)
    Jfull = s.expand(s.diff(Fg,r)*s.diff(Gg,w)-s.diff(Fg,w)*s.diff(Gg,r)); Jt = s.expand(s.diff(Ft,r)*s.diff(Gt,w)-s.diff(Ft,w)*s.diff(Gt,r))
    wtJ, Jtop = weighted_top(Jfull, aw, bw) if Jfull != 0 else (None, 0)
    wtF,_ = weighted_top(Fg,aw,bw); wtG,_ = weighted_top(Gg,aw,bw)
    ok(Jt == 0 or (wtJ == wtF + wtG - aw - bw and s.expand(Jtop - Jt) == 0), f'top weighted part of J is J of the top parts at ({aw},{bw})')
print('PASS Part 2: all weighted faces of the (2,3) endgame are squares; the top-weight Jacobian is the Jacobian of the tops')
print(f'PASS: {checks} checks; statement note only, no emptiness claim; JC2 remains OPEN.')
