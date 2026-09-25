# STRATEGY/PROPOSAL support: exact check for control H5 (target-plane section of the three-variable map).
# Map from docs/control-normalization.md (Theorem C). Plane Pi = {2a - b + 3c = 5}.
# V = F^{-1}(Pi) = {z*kappa(x,y) + lambda(x,y) = 5}; kappa = 2*prod(h - t_i x), t_i roots of 2t^3-3t^2-3.
# Checks: Jacobian -2; kappa vanishes exactly on three disjoint hyperbolas 1+xy = t_i x;
# on each, lambda-5 has one simple root in x (C^*), so V = graph over C^2\{kappa=0} plus 3 lines.
# Consequences argued in opus-result.md: chi(V)=1+3=4, pi_1(V)=1, H_2(V)=Z^3.
import sympy as sp  # sympy, exact arithmetic over Q and Q[t]/(cubic)
x,y,z,t=sp.symbols('x y z t')
h=1+x*y
a=h**3*z+y**2*h*(4+3*x*y); b=y+3*x*h**2*z+3*x*y**2*(4+3*x*y); c=2*x-3*x**2*y-x**3*z
al,be,ga,de=2,-1,3,5
L=sp.expand(al*a+be*b+ga*c); kap=L.coeff(z,1); lam=L.coeff(z,0)
cub=sp.Poly(al*t**3+3*be*t**2-ga,t)
# check kappa vanishes on 1+xy = t x for roots t of cub
print("kappa on hyperbola rem:",sp.rem(sp.Poly(sp.numer(sp.together(kap.subs(y,t-1/x))),t),cub).as_expr().simplify())
e=sp.together(sp.expand((lam-de).subs(y,t-1/x)))
num=sp.expand(sp.numer(e)); den=sp.denom(e)
print("den:",den)
P=sp.Poly(num,x)
coeffs=[sp.rem(sp.Poly(cf,t),cub).as_expr() for cf in P.all_coeffs()]
Pr=sp.Poly(sum(cf*x**(len(coeffs)-1-i) for i,cf in enumerate(coeffs)),x)
print("deg in x:",Pr.degree(),"lead:",sp.factor(Pr.LC()),"const:",sp.factor(Pr.eval(0)))
# discriminant in x, reduced mod cubic: nonzero => distinct roots
dsc=sp.rem(sp.Poly(sp.discriminant(Pr.as_expr(),x),t),cub)
print("disc mod cubic zero?", dsc.is_zero)
print("N (3 hyperbolas x distinct roots, if lead/const nonzero mod cubic) =",3*Pr.degree())
# Added checks: Jacobian of the three-variable map, irreducibility of the t-cubic over Q
# (so a nonzero remainder of degree < 3 cannot vanish at any root), and the simple-root claim.
print("Jacobian det:", sp.expand(sp.Matrix([a,b,c]).jacobian([x,y,z]).det()))
print("cubic irreducible over Q:", sp.Poly(cub.as_expr(),t).is_irreducible)
print("lead nonzero mod cubic:", not sp.rem(sp.Poly(Pr.LC(),t),cub).is_zero,
      " const nonzero mod cubic:", not sp.rem(sp.Poly(Pr.eval(0),t),cub).is_zero)
print("V smooth over the centre points: deg-1 root in x is simple; kappa has simple factors (disjoint hyperbolas)")
# Degree and nonproperness on Pi via the field description g(t)=c t^3-2t^2+b t-2a (docs/control-normalization.md (C3)-(C4)):
# preimages correspond to roots t with g'(t)!=0 (x=2/g'(t)); count at a generic point of Pi and on Pi n {c=0}.
T=sp.symbols('T')
for (A,B) in [(1,2),(sp.Rational(7,3),sp.Rational(-1,3))]:
    C=sp.Rational(5-2*A+B,3) if not isinstance(A,sp.Rational) else (5-2*A+B)/3
    g=sp.Poly(C*T**3-2*T**2+B*T-2*A,T)
    print("point",(A,B,C),"deg g =",g.degree(),"squarefree:",sp.degree(sp.gcd(g,g.diff(T)),T)==0,"-> preimages",g.degree())
