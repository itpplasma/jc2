# bl1: cusp type of W_b at t=+-1: A_2 unless the odd-order Puiseux term s^3 vanishes.
import sympy as sp
s,b,u=sp.symbols('s b u')
for t0 in (1,-1):
    x=sp.expand((t0+s)**3-3*(t0+s)); y=sp.expand((t0+s)**5+b*(t0+s)**4-2*b*(t0+s)**2-5*(t0+s))
    X=sp.expand(x-x.subs(s,0)); Y=sp.expand(y-y.subs(s,0))
    lam=sp.Poly(Y,s).coeff_monomial(s**2)/sp.Poly(X,s).coeff_monomial(s**2)
    Z=sp.expand(Y-lam*X)      # kill s^2 using the transverse coordinate x
    # reparametrize s so that X = c*s^2 exactly is unnecessary for the lowest odd term:
    # X = c s^2 (1 + O(s)) so the first term of Z of order 3 decides A_2.
    print("t0=",t0," y-lam*x lowest terms:", sp.factor(sp.Poly(Z,s).coeff_monomial(s**3)), "* s^3 + ...")
