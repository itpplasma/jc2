"""Independent rational-fibre counting calibrations, no source existence claim."""
import sympy as s
import json
x,y,c,lam,z,w=s.symbols('x y c lam z w')
def width(expr):
    terms=s.Add.make_args(s.expand(expr-lam))
    es=[int(a.as_powers_dict().get(x,0)) for a in terms if a!=0]
    return max(es)-min(es)
P=x+y
assert width(P.subs(y,c/x))==2
# Entire fibre P=3 is an affine line, xy=x(3-x), degree two.
T=x*(3-x)
assert s.degree(T,x)==2
assert s.gcd(T-1,s.diff(T-1,x))==1
# P=x^2y-x is a polynomial submersion, not claimed to have any mate.
H=x*x*y-x
assert s.expand(H.subs(y,(1+x)/(x*x)))==1
R=(1+x)/x
assert width(H.subs(y,c/x))==1
assert width(H.subs(y,1/x))==0
# At level 1, R-1=1/x=z at x=infinity: one boundary zero.
assert s.simplify((R-1).subs(x,1/z))==z
# At level 2, the only zero is x=1, affine and simple.
assert s.simplify(R.subs(x,1)-2)==0
assert s.diff(R,x).subs(x,1)!=0
# Independent direct x,y Jacobians for the two original-field valuation charts.
def jac(X,Y):
    return s.simplify(s.diff(X,z)*s.diff(Y,w)-s.diff(X,w)*s.diff(Y,z))
assert jac(z**-3/w,z**5*w**2)==-z
assert jac(z**2*(1+z**4*w),z**-3/(1+z**4*w))==z**2/(1+z**4*w)
# Positive and negative signed integer ledger.
pos=(2+2+2*2,3+3+2*3); neg=(2,3); polar=(9,12); axes=(3,3)
assert pos==(8,12)
assert tuple(neg[i]+polar[i] for i in range(2))==(11,15)
assert tuple(pos[i]-neg[i] for i in range(2))==tuple(polar[i]-axes[i] for i in range(2))
print(json.dumps({'automorphism':{'W':2,'W_c_nonzero':2,'boundary_zeros':0},'non_Keller_submersion':{'W':1,'W_at_1':0,'boundary_zeros_at_1':1,'W_at_2':1,'affine_zeros_at_2':1},'valuation_chart_orders':{'U':1,'V':2},'numerical_ledger':{'positive':pos,'negative':neg,'polar':polar,'axes':axes}},indent=2))
