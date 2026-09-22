import sympy as sp, numpy as np
from tube import *
t=sp.symbols('t')
curves={'B4':(lambda t:t**3-3*t, lambda t:t**4-2*t**2),
        'L5':(lambda t:t**3-3*t, lambda t:t**5-sp.Rational(5,2)*t**4+5*t**2-5*t)}
x,y=sp.symbols('x y')
for name,(xt,yt) in curves.items():
    f,co=implicit(xt,yt)
    fe=f.as_expr()
    disc=sp.Poly(sp.discriminant(fe,y),x)
    print(name,'f=',sp.factor(fe) if name=='B4' else '(deg %d)'%sp.Poly(fe,x,y).total_degree())
    print(' disc factors',sp.factor_list(disc.as_expr()))
    # singular points via parametrization
    tp=sp.Poly(sp.diff(xt(t),t),t); print(' x-critical t:',sp.solve(sp.diff(xt(t),t),t))
