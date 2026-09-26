"""Generate the Keller system for P=u^2+f*A, Q=u^3+eta*u+f*B, deg P<=dp, deg Q<=dq,
eta=kappa=1 (normalization by u->t u, f->s f, target scaling), J=P_f Q_u - P_u Q_f = 1.
Writes Singular and msolve inputs. Usage: python3 gen.py dp dq [prime]"""
import sys, sympy as sp
dp, dq = int(sys.argv[1]), int(sys.argv[2])
prime = int(sys.argv[3]) if len(sys.argv) > 3 else 0
f, u = sp.symbols('f u')
def generic(deg, name):
    cs, poly = [], 0
    for i in range(deg + 1):
        for j in range(deg + 1 - i):
            c = sp.Symbol(f'{name}{i}_{j}'); cs.append(c); poly += c * f**i * u**j
    return cs, poly
ca, A = generic(dp - 1, 'a'); cb, B = generic(dq - 1, 'b')
P = u**2 + f * A; Q = u**3 + u + f * B
J = sp.expand(sp.diff(P, f) * sp.diff(Q, u) - sp.diff(P, u) * sp.diff(Q, f) - 1)
eqs = [e for e in sp.Poly(J, f, u).coeffs()]
vs = ca + cb
tag = f'd{dp}_{dq}' + (f'_p{prime}' if prime else '')
with open(f'sys_{tag}.sing', 'w') as fh:
    ch = prime if prime else 0
    fh.write(f'ring R=({ch}),({",".join(map(str, vs))}),dp;\noption(redSB);\n')
    fh.write('ideal I=' + ',\n'.join(str(e).replace('**', '^') for e in eqs) + ';\n')
    fh.write('ideal G=std(I); print(size(G)); print(G[1]); print(dim(G));\nquit;\n')
with open(f'sys_{tag}.ms', 'w') as fh:
    fh.write(','.join(map(str, vs)) + '\n' + str(prime) + '\n')
    fh.write(',\n'.join(str(e).replace('**', '^') for e in eqs) + '\n')
print(tag, 'vars', len(vs), 'eqs', len(eqs))
