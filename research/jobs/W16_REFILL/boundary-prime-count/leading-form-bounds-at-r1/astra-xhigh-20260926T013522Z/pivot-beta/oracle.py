"""Independent bounded all-negative-Laurent-coefficient oracle, over QQ.

The kernel is constructed before consulting any claimed normal form.
Source variables x,y are never localized. u is only a cover variable.
Bounds x-degree <=4 (<=8 for b=t=0), y-degree <=9 are falsification aids.
"""
import json
import sympy as s

x, y, h, u, c = s.symbols('x y h u c')

def terms(poly):
    out = {}
    for term in s.Add.make_args(s.expand(poly)):
        p = term.as_powers_dict()
        i, j = int(p.get(u, 0)), int(p.get(c, 0))
        out[i, j] = out.get((i, j), 0) + term/u**i/c**j
    return {ij: s.cancel(v) for ij, v in out.items() if v != 0}

def jac(f, g):
    return s.expand(s.diff(f,x)*s.diff(g,y)-s.diff(f,y)*s.diff(g,x))

reports = []
for aa, bb, tt in [(1,0,1),(0,1,1),(1,1,1),(2,-3,2),
                  (0,1,0),(1,1,0),(2,-3,0),(1,0,0),(2,0,0)]:
    yy = u**4*c-aa*u**2-bb*u-tt/u
    def pull(f):
        return terms(f.subs({x:u**-3,y:yy}, simultaneous=True))
    nx = 9 if bb == tt == 0 else 5
    mons = [x**i*y**j for j in range(10) for i in range(nx)]
    images = [pull(m) for m in mons]
    rows = sorted({ij for im in images for ij in im if ij[0] < 0})
    mat = s.Matrix([[im.get(ij,0) for im in images] for ij in rows])
    kernel = mat.nullspace()
    if tt:
        H = y**3+tt**3*x-3*tt*bb*y+3*tt**2*aa
        def normal(f):
            return s.Poly(s.expand(f.subs(x,(h-y**3+3*tt*bb*y-3*tt**2*aa)/tt**3)),y,h)
        def valid(f):
            return all(i <= 2*j for (i,j),v in normal(f).terms() if v)
        generators = [H,y*H,y**2*H]
        assert jac(y,H) == -tt**3
        assert min(i for i,j in pull(H)) == 2
        assert pull(H)[2,1] == 3*tt**2
        assert all(s.rem(jac(f,g),H,x) == 0 for f in generators for g in generators)
        assert not valid(y)
        case = 'tail-contraction'
    else:
        if bb:
            H = x*y**3+bb**3-3*aa*bb*y
            basis = s.groebner([x*y**3-h+bb**3-3*aa*bb*y],x,y,h)
            weight = lambda i,j,k: -3*i+j+3*k
            generators = [y,H,x*H]
            # Refutes blindly extending the tail contraction to this stratum.
            assert jac(y,x*H).subs(y,0) == -bb**3
            case = 'nonzero-b3'
        else:
            H = x**2*y**3+aa**3
            basis = s.groebner([x**2*y**3-h+aa**3],x,y,h)
            weight = lambda i,j,k: -3*i+2*j+2*k
            generators = [y,H,x*y**2,x*y*H,x*H**2,
                          x**2*y**2*H,x**2*y*H**2,x**2*H**3]
            assert jac(y,x*H**2).subs(y,0) == -aa**6
            # Mutated pure-beta normal form falsely admits xH.
            assert min(i for i,j in pull(x*H)) < 0
            case = 'zero-b3'
        def valid(f):
            nf = s.Poly(basis.reduce(f)[1],x,y,h)
            return all(weight(*ijk)>=0 for ijk,v in nf.terms() if v)
    for v in kernel:
        f = s.Add(*(coeff*mon for coeff,mon in zip(v,mons)))
        assert valid(f), (aa,bb,tt,f)
    # Test the converse on the spanning monomials selected by the normal form.
    if tt:
        candidates = [y**i*H**j for i in range(7) for j in range(4) if i<=2*j]
    else:
        candidates = [x**i*y**j*H**k for i in range(5) for j in range(7)
                      for k in range(4) if weight(i,j,k)>=0]
    for f in generators+candidates:
        assert all(i>=0 for i,j in pull(f)), (aa,bb,tt,f)
    if not tt:
        for D in range(1,10):
            m, r = divmod(D,3)
            bound = 2*m if bb else (8*m+2*r)//3
            # Each entire degree filtration, not merely a selected kernel basis.
            for v in mat[:,:nx*(D+1)].nullspace():
                assert all(v[nx*D+i] == 0 for i in range(bound+1,nx))
            sharp = y**r*(x*H)**m if bb else x**(bound-2*m)*y**r*H**m
            poly = s.Poly(sharp,y)
            assert poly.degree() == D and s.degree(poly.LC(),x) == bound
            assert all(i>=0 for i,j in pull(sharp))
    assert min(i for i,j in pull(x)) < 0
    reports.append(dict(a=aa,b=bb,t=tt,case=case,kernel_dimension=len(kernel),
                        x_degree=nx-1,reverse_monomials=len(candidates),controls='PASS'))

# Universal symbolic coordinate/key identities, separate from sampled kernels.
a,b,t = s.symbols('a b t')
tail = y**3+t**3*x-3*t*b*y+3*t**2*a
pulled = terms(tail.subs({x:u**-3,y:u**4*c-a*u**2-b*u-t/u},simultaneous=True))
assert min(i for i,j in pulled) == 2
assert s.expand(pulled[2,0]+3*a*b*t) == 0
assert pulled[2,1] == 3*t**2
assert jac(y,tail) == -t**3
print(json.dumps(dict(status='PASS',field='QQ',y_degree=9,profiles=reports),indent=2))
