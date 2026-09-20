import sympy as sp
t,T = sp.symbols('t T')   # blow-up of (s,xi)=(0,0) at xi=X+1 :  s=t, xi=t*T
x_,y_ = sp.symbols('x y')
print("sympy", sp.__version__)
print(" m | e=v_E(P) | v_E(J) | v_E(dx^dy) | e-1 | v_E(J)+v_E(dx^dy) | v_E(Q)")
for mm in [2,3,4,5,6,9]:
    s_, X_ = t, t*T-1                     # X = xi-1, xi = t*T
    P = X_*s_**(mm-1)
    Q = sp.simplify((X_+1)/s_)
    J = mm*X_+1
    om = s_**(mm-3)*t                     # (dx^dy)=s^(m-3) ds^dX ; ds^dX = t dt^dT
    ordt = lambda f: sp.Poly(sp.simplify(sp.together(f)).as_numer_denom()[0],t).monoms()[-1][0] - \
                     sp.Poly(sp.simplify(sp.together(f)).as_numer_denom()[1],t).monoms()[-1][0]
    e = ordt(P); vJ = ordt(J); vom = ordt(om); vQ = ordt(Q)
    print(" %d |    %d     |   %d    |     %d      |  %d  |        %d          |   %d"%(mm,e,vJ,vom,e-1,vJ+vom,vQ))
