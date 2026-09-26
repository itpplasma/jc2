# Exact checks for cr1 (sympy). Weight v_N(f^i u^j)=4i-19j (monomial, NQ s.2(i)).
from sympy import symbols, expand, Poly, Rational, diff, simplify, gcd, igcd
from functools import reduce
f,u,c,lam=symbols('f u c lam')
def vN(expr):
    e=expand(expr*u**40)  # clear u-denominators, then subtract
    p=Poly(e,f,u); return min(4*i-19*(j-40) for (i,j) in p.monoms())
# (1) graded C x C* control: P=u^2, Q=u^3+lam f/u has constant Jacobian
P0=u**2; Q0=u**3+lam*f/u
print("J(f,u) graded control:", simplify(diff(P0,f)*diff(Q0,u)-diff(P0,u)*diff(Q0,f)))
print("vN(P0),vN(Q0),vN(Q0^2-P0^3):", vN(P0), vN(Q0), vN(Q0**2-P0**3))
# (2) polynomial AM-stuck instance (not Keller; tests only the value-group step)
for cc in [Rational(3),Rational(-7,2)]:
    P=u**2+2*f; Q=u**3+3*f*u+cc*u
    Nr=expand(Q**2-P*(P+cc)**2)   # norm of R=Q-Phi(sqrt P), Phi(s)=s^3+cc*s
    vals=[vN(P),vN(Q),vN(Nr)]
    print("c=",cc," vN(P),vN(Q),vN(norm R):",vals," gcd:",reduce(igcd,vals),
          " predicted norm value 23-57=-34")
# (3) thinness of the monomial node: a=v(f)+v(u) for omega=df^du
print("A_src(nu_N)=", 4-19)
# (4) twig thinness a=1+ord(df^du), two independent routes.
# Route A (charts): a_src = a_(x',y') - 5*v(f), since dx'^dy' = c f^5 df^du;
#   E1: (x',y') weights (-1,-2); E2: (0,-1); E3: (1,0) [v(f)=1]; N: (4,1) [v(f)=4].
routeA={'E1':(-1-2)-5*(-1),'E2':(0-1)-5*0,'E3':(1+0)-5*1,'N':(4+1)-5*4}
print("route A (charts):",routeA, " N via (f,u) weights (4,-19):",4-19)
# Route B (adjunction on the chain Mbar(-1)-E1(-1)-E2(-2)-E3(-4)-N, all rational):
#   sum_{nbrs} a_j - #nbrs = k_i a_i - 2   for E_i^2=-k_i, K=sum (a_i-1)E_i.
from sympy import solve
aM,a1,a2,a3,aN=symbols('aM a1 a2 a3 aN')
eqs=[(aM+a2)-2-(1*a1-2), (a1+a3)-2-(2*a2-2), (a2+aN)-2-(4*a3-2)]
print("route B from a_N=-15 and E1..E3 relations plus a1=2 check:",
      solve([eqs[0],eqs[1],eqs[2],aN+15,a2+1],[aM,a1,a2,a3,aN],dict=True))
print("Mbar(-1) relation (nbr E1 only) with aM=3,a1=2:", (2-1)==(1*3-2))
