"""Exact support calibration; not a test of the universal prime dictionary."""
import json
import sympy as s
x,y,t,B,u=s.symbols('x y t B u')
def summary(P):
    P=s.Poly(s.expand(P),x,y)
    ns=[i-j for (i,j),_ in P.terms()]+[0]
    def degree(p,v):
        return 0 if not p or not p.has(v) else int(s.degree(p,v))
    a=degree(P.as_expr().subs(y,0),x)
    b=degree(P.as_expr().subs(x,0),y)
    return dict(n_plus=max(ns),n_minus=min(ns),W=max(ns)-min(ns),axis_x=a,axis_y=b,C=max(ns)-min(ns)-a-b)
K=s.Rational(29,729); L=s.Rational(15883,839808); M=-s.Rational(69853933,2754990144)
la=s.Rational(2087716639,66119763456); mu=s.Rational(9826767545,352638738432); nu=s.Rational(55873793751037,1301435304104448)
P=t**-6*B**6*(B-1)**4-t**-5*B**3*(B-1)**3*(B+3)/2+t**-4*B**2*(B-1)**2+K*t**-3*B**2*(B-1)**2-L*t**-2*B*(B-1)**2+M*t**-1*B**2*(B-1)+la*B*(B-1)+t*(mu+nu*B**2)-t**3/B
P=s.cancel(P.subs({t:x*y,B:x**3*y**2}))
results={'GI10_repaired_finite_P':summary(P)}
S=x*(1-x**3*y**2)+(x**2*y)**3*(x**3*y**2-1)**2
results['support_controls']={str(N):summary(S**2-y+y**N) for N in (2,20,41)}
# Independent behavioural calibration: explicit inverse parametrization gives
# the complete generic fibre, and xy has only its displayed affine zeros.
A=y+(x+y**2)**3
xp=u-(1-u**3)**2; yp=1-u**3
assert s.expand(A.subs({x:xp,y:yp}, simultaneous=True))==1
T=s.expand(xp*yp)
assert s.degree(T,u)==9
assert s.gcd(T,s.diff(T,u))==1
assert s.degree(xp,u)==6 and s.degree(yp,u)==3
results['automorphism_calibration']={'support':summary(A),'fibre_t_degree':int(s.degree(T,u)),'affine_simple_zeros':9,'boundary_zeros':0}
assert results['GI10_repaired_finite_P']==dict(n_plus=10,n_minus=-1,W=11,axis_x=2,axis_y=1,C=8)
assert all(v['C']==8 for v in results['support_controls'].values())
# Mutation: dropping the y-axis contribution would fail this exact fibre.
assert summary(A)['W']-summary(A)['axis_x']!=0
print(json.dumps(results,indent=2))
