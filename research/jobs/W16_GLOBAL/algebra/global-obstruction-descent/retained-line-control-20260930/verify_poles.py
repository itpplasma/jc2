"""Independent expansions of the finite-basis leading residues."""
import json
import sympy as S
x,y=S.symbols('x y');c=x/y-y**-3
P=S.expand(y+c**2);Q=S.expand(y*c+S.Rational(2,3)*c**3)
h=S.expand(9*Q**2-4*P**3);g=S.expand(h**3+27*P**2)
checks=[]
def leading(f):
    f=S.expand(f);terms={}
    for term in S.Add.make_args(f):
        exponent=int(term.as_powers_dict().get(y,0))
        terms[exponent]=terms.get(exponent,0)+term/y**exponent
    terms={e:S.expand(a) for e,a in terms.items() if S.expand(a)!=0}
    e=min(terms);return -e,terms[e]
def check(n,b):
    assert b,n
    checks.append(n)
for name,f,d,a in [('P',P,6,1),('Q',Q,9,-S.Rational(2,3)),('h',h,4,-3),('g',g,10,54*x)]:
    check(name+' actual leading pole and residue',leading(f)==(d,a))
check('wrong cancellation coefficient rejected',leading(h**3+26*P**2)[0]==12)
# Equal pole orders have independent residue monomials, not equal constants.
f=S.expand(P**3+g*h**2)
check('mixed degree18 leading residue survives',leading(f)==(18,1+486*x))
f=S.expand(P**5+g**3)
check('mixed degree30 leading residue survives',leading(f)==(30,1+54**3*x**3))
print(json.dumps({'scope':'bounded original-source Laurent expansions; the all-target assertion uses the written proof','passed':len(checks),'checks':checks},indent=2))
