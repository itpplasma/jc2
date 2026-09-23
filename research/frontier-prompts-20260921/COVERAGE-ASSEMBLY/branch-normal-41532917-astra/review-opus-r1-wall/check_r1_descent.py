"""Opus review check for r1-wall-closure.md (sympy, <10 s).
Oracle 1: descent on parametrizations; birationality via the resultant
  Res_t(p-U,q-V) being a squarefree power-one irreducible factor.
Oracle 2: nonproper set by Jelonek's criterion (leading coefficients of the
  minimal polynomials of x and y over C[U,V], Groebner elimination), computed
  independently for G and Theta o G, compared with Theta(A_G)."""
from sympy import (symbols, groebner, Poly, factor_list, expand, factor,
                   resultant, degree, LC)
x, y, U, V, T, t = symbols('x y U V T t')

def nonproper(F):
    out = set()
    for v in (x, y):
        G = groebner([F[0]-U, F[1]-V, T-v], x, y, T, U, V, order='lex')
        g = min([e for e in G.exprs if not e.has(x, y) and e.has(T)],
                key=lambda e: Poly(e, T).degree())
        out |= {expand(f) for f, _ in factor_list(Poly(g, T).LC())[1]
                if f.has(U) or f.has(V)}
    return out

def descend(p, q):
    steps = []
    while True:
        m, n = degree(p, t), degree(q, t)
        if m > n: p, q, m, n = q, p, n, m
        if m <= 0 or n % m: return steps, (m, n)
        k = n//m; c = LC(q, t)/LC(p, t)**k; q = expand(q - c*p**k)
        mult = [e for _, e in factor_list(resultant(p-U, q-V, t))[1]]
        steps.append((k, c, degree(p, t), degree(q, t), mult))

cases = {'C146 control': (t**2, t**4+t**3),
         'Astra (4,12)': (t**4+t, expand((t**4+t)**3+t**6+1)),
         'two shears': (t**2+t, expand((t**2+t)**3+5*(t**2+t)**2+t**3)),
         'to a line': (t**2+t, expand((t**2+t)**3+5*(t**2+t)**2+t))}
for name, (p, q) in cases.items():
    st, end = descend(p, q)
    print(name, (degree(p, t), degree(q, t)), '->',
          [(k, str(c), a, b, m) for k, c, a, b, m in st], 'terminal', end)
G = ((x*y)**2, x+(x*y)**4+(x*y)**3)   # H o (x,xy), H finite; A = image (t^2,t^4+t^3)
AG = nonproper(G); AT = nonproper((G[0], expand(G[1]-G[0]**2)))
print('A_G', AG, '| A_ThetaG', AT, '| Theta(A_G)',
      [factor(f.subs(V, V+U**2)) for f in AG])
