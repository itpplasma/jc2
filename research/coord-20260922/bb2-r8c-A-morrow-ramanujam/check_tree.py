"""(N)-leaf source tree: two independent paths.
Path 1 (combinatorial): build the SNC boundary tree of X=A^2_(f,u) by blow-ups/down from
  P^2 (line L), intersection matrix -> det, signature, K = sum kappa_E E by adjunction solve.
Path 2 (analytic): kappa_E = ord_E(df^du) and ord_E(Q) computed by substituting an explicit
  birational chart (z1,z2), E={z1=0}, into f=x', u=y'/x'^5 (no tree data used).
"""
from fractions import Fraction as Fr
import sympy as sp

# ---------- Path 1 ----------
W = {}; adj = {}
def add(n, w): W[n] = w; adj[n] = set()
def edge(a, b): adj[a].add(b); adj[b].add(a)
def free(E, n):            # blow up a non-corner point of E
    W[E] -= 1; add(n, -1); edge(E, n)
def corner(A, B, n):       # blow up the corner A cap B
    assert B in adj[A]; W[A] -= 1; W[B] -= 1; adj[A].remove(B); adj[B].remove(A)
    add(n, -1); edge(A, n); edge(B, n)
def contract(E):           # blow down a (-1)-curve of valence <= 2
    assert W[E] == -1 and len(adj[E]) <= 2; nb = list(adj[E])
    for a in nb: W[a] += 1; adj[a].remove(E)
    if len(nb) == 2: edge(nb[0], nb[1])
    del W[E]; del adj[E]
# P^2 with L (boundary) and Gamma={x'=0} (NOT boundary yet; tracked as a curve).
add('L', 1); add('Gam', 1); edge('L', 'Gam')
# blow-ups at p=(0,0): Gamma branch and the beta=0 branch y'=0 (five steps, last = E5 in X)
free('Gam', 'Ea')                       # (1,1)
corner('Gam', 'Ea', 'Eb'); corner('Gam', 'Eb', 'Ec'); corner('Gam', 'Ec', 'Ed')   # (2,1),(3,1),(4,1)
free('Ea', 'B2'); free('B2', 'B3'); free('B3', 'B4'); free('B4', 'E5')           # (1,2)..(1,5)
free('Ed', 'G')                         # make Ed a node
corner('L', 'Gam', 'E2'); corner('L', 'E2', 'E1'); contract('L'); free('E1', 'Mbar')
bd = [n for n in W if n != 'E5']        # boundary of X; E5 minus a point lies in X
M = sp.Matrix([[W[a] if a == b else (1 if b in adj[a] else 0) for b in bd] for a in bd])
print('boundary', bd); print('weights', {n: W[n] for n in bd})
print('tree:', all(len(adj[n] & set(bd)) >= 1 for n in bd), 'edges', sum(len(adj[n]&set(bd)) for n in bd)//2, 'verts', len(bd))
print('det', M.det(), 'eigen signs', sorted(sp.sign(sp.N(e)) for e in M.eigenvals(multiple=True)))
rhs = sp.Matrix([-2 - W[n] for n in bd]); kap1 = dict(zip(bd, M.solve(rhs)))
print('kappa path1', kap1)
# twig Mbar - E1 - E2 - Gam(=E3) - Ed(=N): continuants from the Mbar end
def K(seq):
    d0, d1 = 1, 0
    for a in seq: d0, d1 = a*d0 - d1, d0
    return d0
b = -W['Mbar']; a = [-W['E1'], -W['E2'], -W['Gam']]
print('twig b,a =', b, a, 'nbrs Ed', adj['Ed'] & set(bd))
print('o=K(a1..an)=', K(a), ' k/g=K(a2..an)=', K(a[1:]), ' c=K(a2..)-b*K(a1..)=', K(a[1:]) - b*K(a))

# ---------- Path 2 ----------
z1, z2, l0, l1 = sp.symbols('z1 z2 l0 l1')
def xy_from_at(a_, t_): return a_/t_, 1/t_        # chart at L cap Gamma: a=x'/y', t=1/y'
charts = {
 'Gam': (z1, z2), 'Ea': (z1*z2, z1), 'Eb': (z1**2*z2, z1), 'Ec': (z1**3*z2, z1), 'Ed': (z1**4*z2, z1),
 'B2': (z1, z1**2*z2), 'B3': (z1, z1**3*z2), 'B4': (z1, z1**4*z2), 'E5': (z1, z1**5*z2),
 'G': (z1**4*(l1 + z1*z2), z1),
 'E2': xy_from_at(z1, z1*z2), 'E1': xy_from_at(z1, z1**2*z2),
 'Mbar': xy_from_at(z1, z1**2*(l0 + z1*z2)),
}
def ordz1(expr):
    expr = sp.together(sp.simplify(expr)); n, d = sp.fraction(expr)
    def o(p):
        p = sp.Poly(sp.expand(p), z1); return min(m[0] for m in p.monoms())
    return o(n) - o(d)
kap2 = {}; Qo = {}
for E, (xp, yp) in charts.items():
    f = xp; u = yp/xp**5
    J = sp.Matrix([[sp.diff(f, z1), sp.diff(f, z2)], [sp.diff(u, z1), sp.diff(u, z2)]]).det()
    kap2[E] = ordz1(J)
    Q = f**3*(f**3*u - l0)**3; P = f**2*(f**3*u - l0)**2
    Qo[E] = (ordz1(P), ordz1(Q))
print('kappa path2', kap2)
print('ord (P,Q) path2', Qo)
agree = all(kap1[E] == kap2[E] for E in kap2 if E in kap1)
print('kappa paths agree on boundary:', agree, '| kappa(E5)=', kap2['E5'], '(0 expected: E5 meets X)')
