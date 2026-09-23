#!/usr/bin/env python3
"""Explicit member check: the reviewed exact (6,9) four-node curve of
RED-mu6-profile 02-result.md section 5.
(1) d from blow-ups at infinity (nn_d.py): d = 3n-1-sum m_P.
(2) Independent: node count N from the double-point system in sympy
    (Groebner basis, zero-dimensional count), Cbar^2 = n^2 - sum m_P^2,
    and NN Lemma 5.4 form d-1 = Cbar^2 - 2N.  Agreement of (1),(2) is the
    genus formula (n-1)(n-2)/2 = N + sum m(m-1)/2, which uses N from (2).
"""
import sympy as sp
from nn_d import d_invariant

t, s = sp.symbols('t s')
p = t**6 - 2*t**2
q = 2*t**9 + t**6 - 6*t**5 - 2*t**2 + 3*t

pc = {int(m[0]): int(c) for m, c in sp.Poly(p, t).terms()}
qc = {int(m[0]): int(c) for m, c in sp.Poly(q, t).terms()}
d, n, ms = d_invariant(pc, qc)
C2 = n**2 - sum(m*m for m in ms)
print("n =", n, "mults =", ms, "sum m =", sum(ms), "d =", d, "Cbar^2 =", C2)

# double points: t != s with p(t)=p(s), q(t)=q(s)
f1 = sp.cancel((p - p.subs(t, s)) / (t - s))
f2 = sp.cancel((q - q.subs(t, s)) / (t - s))
G = sp.groebner([f1, f2], t, s, order='lex')
last = sp.Poly(G.exprs[-1], s)
print("lex basis size", len(G.exprs), "; eliminant deg in s:", last.degree())
# count solutions: use the shape-lemma check (last poly squarefree, basis in shape form)
sf = sp.sqf_list(last)
print("eliminant squarefree factorization degrees:", [(sp.Poly(f, s).degree(), e) for f, e in sf[1]])
# diagonal solutions t=s would need p'=q'=0 (immersion check)
print("gcd(p',q') =", sp.gcd(sp.diff(p, t), sp.diff(q, t)))
nsol = sum(sp.Poly(f, s).degree() for f, e in sf[1])
shape = len(G.exprs) == 2 and sp.Poly(G.exprs[0], t).degree() == 1
print("shape position:", shape, "; number of ordered solutions:", nsol)
N = nsol // 2
print("N (nodes, unordered pairs) =", N)
print("genus check (n-1)(n-2)/2 =", (n-1)*(n-2)//2, " N + sum m(m-1)/2 =", N + sum(m*(m-1)//2 for m in ms))
print("NN Lemma 5.4: d-1 =", d - 1, " Cbar^2 - 2N =", C2 - 2*N)
