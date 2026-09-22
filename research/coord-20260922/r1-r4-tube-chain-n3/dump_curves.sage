load('census.sage')
import json
def integ(A):
    Q = K['z']; z = Q.gen()
    a = sum(K(c)*z^i for i,c in enumerate(A))
    qq = ((z^2-1)*a).integral()
    return qq
out = {}
for nm,A in [('C7',[2+I, -1, 3-2*I, 1, 1+I]), ('C8',[1, 2*I, -3, 1-I, 2, 1])]:
    qq = integ(A)
    q = sum(c*t^i for i,c in enumerate(qq.list()))
    f = (t^3-3*t - x).resultant(y - q, t)
    D = f.discriminant(y).univariate_polynomial()
    xx = D.parent().gen()
    other = D // ((xx+2)^D.valuation(xx+2)*(xx-2)^D.valuation(xx-2))
    sq = other.squarefree_decomposition()
    rts = []
    for g,e in sq:
        rts += [complex(r) for r,_ in g.change_ring(CC).roots() ]  # numeric evidence only
    coeffs = [complex(CC(c)) for c in reversed(qq.list())]
    out[nm] = {'q_highfirst': [[c.real,c.imag] for c in coeffs], 'nodes_x': [[r.real,r.imag] for r in rts]}
    print(nm, 'node x-values', ['%.3f%+.3fi'%(r.real,r.imag) for r in rts])
json.dump(out, open('curves.json','w'))
