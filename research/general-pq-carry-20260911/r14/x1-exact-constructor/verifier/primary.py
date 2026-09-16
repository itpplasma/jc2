"""Independent SymPy route for exact number-field/native witness checking."""
import json
import sys
from fractions import Fraction
import sympy as s
x,y,T = s.symbols('x y T')

def rational(q):
    f=Fraction(q)
    return s.Rational(f.numerator,f.denominator)

def verify(record):
    f=sum(rational(a)*T**i for i,a in enumerate(record['field']['minimal_polynomial_ascending']))
    defining=s.Poly(f,T,domain=s.QQ)
    if defining.degree()<1 or defining.LC()!=1 or not defining.is_irreducible:
        raise ValueError('Defining polynomial is not monic irreducible over Q')
    def nf(v):
        return s.rem(sum(rational(a)*T**i for i,a in enumerate(v)), f,T)
    def table(rows):
        if any(type(i)is not int or type(j)is not int or min(i,j)<0 for i,j,c in rows):
            raise ValueError('Native negative exponent')
        return s.expand(sum(nf(c)*x**i*y**j for i,j,c in rows))
    def zero(expr):
        return all(s.rem(coefficient,f,T)==0 for coefficient in s.Poly(s.expand(expr),x,y).coeffs())
    P,Q=table(record['P']),table(record['Q'])
    result={'jacobian_one':zero(s.diff(P,x)*s.diff(Q,y)-s.diff(P,y)*s.diff(Q,x)-1)}
    def compose(F,G,H):
        return F.subs({x:G,y:H},simultaneous=True)
    if 'inverse' in record:
        g,h=map(table,record['inverse'])
        result['four_inverse_identities']=[zero(compose(g,P,Q)-x),zero(compose(h,P,Q)-y),
                                          zero(compose(P,g,h)-x),zero(compose(Q,g,h)-y)]
    if 'collision' in record:
        C=record['collision']; a,b=[list(map(nf,C[key])) for key in ('a','b')]
        result['collision_values']=[zero(compose(F,*a)-compose(F,*b)) for F in (P,Q)]
        result['non_diagonal_unit']=zero(nf(C['u'])*(a[0]-b[0])+nf(C['v'])*(a[1]-b[1])-1)
    result['counterexample_verified']=(result['jacobian_one'] and all(result.get('collision_values',[False]))
                                      and result.get('non_diagonal_unit',False))
    return result

if __name__=='__main__':
    with open(sys.argv[1],encoding='utf8') as handle:
        print(json.dumps(verify(json.load(handle)),indent=2))
