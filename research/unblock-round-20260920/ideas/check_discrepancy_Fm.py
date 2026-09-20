import sympy as sp
s,X,m = sp.symbols('s X m', positive=True)
x_,y_ = sp.symbols('x y')
print("sympy", sp.__version__)
for mm in [2,3,4,5]:
    P = x_; Q = x_*y_**mm + y_
    J = sp.simplify(sp.diff(P,x_)*sp.diff(Q,y_)-sp.diff(P,y_)*sp.diff(Q,x_))
    # chart of the monomial valuation v(x)=mm-1, v(1/y)=1 :  x=s^(mm-1)*X , y=1/s
    sub = {x_: s**(mm-1)*X, y_: 1/s}
    Ps = sp.simplify(P.subs(sub)); Qs = sp.simplify(sp.together(Q.subs(sub)))
    Js = sp.simplify(J.subs(sub))
    # jacobian of (x,y) wrt (s,X)  ->  dx^dy = Jac * ds^dX
    Jac = sp.simplify(sp.Matrix([[sp.diff(s**(mm-1)*X,s), sp.diff(s**(mm-1)*X,X)],
                                 [sp.diff(1/s,s), sp.diff(1/s,X)]]).det())
    print("m=%d  J=%s  P(s,X)=%s  Q(s,X)=%s  J(s,X)=%s  dx^dy=(%s) ds^dX"%(mm,J,Ps,sp.simplify(Qs),Js,Jac))
