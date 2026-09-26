"""sympy engine: node-branch identities on L0 and the control (b) = cusp x square-root structure.
Run: timeout 120 python3 check.py   (prints PASS/FAIL lines only)."""
import sympy as sp
f, u, eta, k, t, c = sp.symbols('f u eta kappa t c')
N = 6
a1 = sp.symbols('a0:%d' % N); b1 = sp.symbols('b0:%d' % N)
a2 = sp.symbols('A0:%d' % N); b2 = sp.symbols('B0:%d' % N)
p1 = sum(a1[i]*u**i for i in range(N)); q1 = sum(b1[i]*u**i for i in range(N))
p2 = sum(a2[i]*u**i for i in range(N)); q2 = sum(b2[i]*u**i for i in range(N))
P = u**2 + f*p1 + f**2*p2
Q = u**3 + eta*u + f*q1 + f**2*q2
res = []
# A: G = Q^2 - P (P+eta)^2 vanishes on L0; (G/f)|_{f=0} = -(u^2+eta) * J|_{f=0}
G = sp.expand(Q**2 - P*(P+eta)**2)
res.append(('A0 G|L0=0', sp.expand(G.subs(f, 0)) == 0))
H0 = sp.expand(sp.diff(G, f).subs(f, 0))
J0 = sp.expand((sp.diff(P, f)*sp.diff(Q, u) - sp.diff(P, u)*sp.diff(Q, f)).subs(f, 0))
res.append(('A1 H(0,u)=-(u^2+eta)J(0,u)', sp.expand(H0 + (u**2+eta)*J0) == 0))
# B: tangent of the second branch at (0,u+): dF (a,b) = gamma'(u-), u+^2=-eta
Pf, Qf, up = sp.symbols('Pf Qf up')
etav = -up**2
Jv = Pf*(3*up**2+etav) - 2*up*Qf
a = 8*up*etav/Jv; b = -1 - 4*etav*Pf/Jv
e1 = sp.simplify(Pf*a + 2*up*b - (-2*up))
e2 = sp.simplify(Qf*a + (3*up**2+etav)*b - (3*up**2+etav))
res.append(('B tangent of B+', e1 == 0 and e2 == 0))
# C: control (b): c^2=4/9+4f/3, c(0)=-2/3; P=u^2+c, Q=u^3+(3/2)c u
K = 12
cs = sp.series(-sp.Rational(2, 3)*sp.sqrt(1+3*f), f, 0, K+2).removeO()
res.append(('C0 c^2 series', sp.expand(sp.series(cs**2 - sp.Rational(4, 9) - sp.Rational(4, 3)*f, f, 0, K+2).removeO()) == 0))
Pc = u**2 + cs; Qc = u**3 + sp.Rational(3, 2)*cs*u
Jc = sp.expand(sp.diff(Pc, f)*sp.diff(Qc, u) - sp.diff(Pc, u)*sp.diff(Qc, f))
res.append(('C1 J=1 mod f^(K+1)', sp.expand(sp.series(Jc - 1, f, 0, K+1).removeO()) == 0))
# C2: in (c,u) coordinates the pair is W o B with W=(z^3+wz,w), B(c,u)=(u,-3(c+u^2))
z, w = u, -3*(c+u**2)
W1, W2 = z**3 + w*z, w
Pcu = u**2 + c; Qcu = u**3 + sp.Rational(3, 2)*c*u
res.append(('C2 P=-W2/3, Q=-W1/2', sp.expand(Pcu + W2/3) == 0 and sp.expand(Qcu + W1/2) == 0))
Jcu = sp.expand(sp.diff(Pcu, c)*sp.diff(Qcu, u) - sp.diff(Pcu, u)*sp.diff(Qcu, c))
res.append(('C3 J_(c,u)=(3/2)c, dc/df=1/((3/2)c) so J_(f,u)=1', sp.expand(Jcu - sp.Rational(3, 2)*c) == 0
            and sp.diff(sp.Rational(3, 4)*c**2 - sp.Rational(1, 3), c) == sp.Rational(3, 2)*c))
# D: preimage of the line image in (c,u): G(c,u)=G(c0,t)
c0 = -sp.Rational(2, 3)
X = Pcu - (t**2 + c0); Y = Qcu - (t**3 + sp.Rational(3, 2)*c0*t)
Ysub = sp.factor(sp.expand(Y.subs(c, t**2 + c0 - u**2)))
res.append(('D0 Y|X=0 = -(1/2)(u-t)((u-t)(u+2t)+2)', sp.expand(Ysub + sp.Rational(1, 2)*(u-t)*((u-t)*(u+2*t)+2)) == 0))
# node preimages: t=+-1 on the second component
sols = set()
for tv in (1, -1):
    for uv in sp.solve(((u-t)*(u+2*t)+2).subs(t, tv), u):
        sols.add((sp.nsimplify(tv**2 + c0 - uv**2), uv, tv))
res.append(('D1 node preimages on C\'', sols == {(c0, -1, 1), (sp.Rational(1, 3), 0, 1), (c0, 1, -1), (sp.Rational(1, 3), 0, -1)}))
# ramification of t on C' happens exactly on the fold c=0: C' parametrised by (u,t); dt along C' degenerates where d/du of relation =0
rel = (u-t)*(u+2*t)+2
crit = sp.solve([rel, sp.diff(rel, u)], [u, t], dict=True)
res.append(('D2 C\'->t-line ramified only on fold c=0', len(crit) == 2 and all(sp.simplify((t**2 + c0 - u**2).subs(s)) == 0 for s in crit)))
# S: u-graded skeleton P=u^2+a(f), Q=u^3+b(f)u+e(f): J coefficients
af, bf, ef = [sp.Function(n)(f) for n in ('a', 'b', 'e')]
PS = u**2 + af; QS = u**3 + bf*u + ef
JS = sp.expand(sp.diff(PS, f)*sp.diff(QS, u) - sp.diff(PS, u)*sp.diff(QS, f))
cS = sp.Poly(JS, u).all_coeffs()
res.append(('S J=(3a\'-2b\')u^2-2e\'u+a\'b', [sp.simplify(x) for x in cS] ==
            [sp.simplify(3*sp.diff(af, f) - 2*sp.diff(bf, f)), sp.simplify(-2*sp.diff(ef, f)), sp.simplify(sp.diff(af, f)*bf)]))
for name, ok in res:
    print(('PASS ' if ok else 'FAIL ') + name)
