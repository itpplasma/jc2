# Independent exact singularity check: nodes = pairs s!=t with c(s)=c(t); cusps = c'(t)=0.
import sympy as sp
s,t=sp.symbols('s t')
curves={'B4':(t**3-3*t, t**4-2*t**2),'L5':(t**3-3*t, t**5-sp.Rational(5,2)*t**4+5*t**2-5*t)}
for name,(X,Y) in curves.items():
    Xs,Ys=X.subs(t,s),Y.subs(t,s)
    A=sp.cancel((X-Xs)/(t-s)); B=sp.cancel((Y-Ys)/(t-s))
    R=sp.factor(sp.resultant(A,B,s))
    print(name,'resultant in t (pairs incl. diagonal):',R)
    sols=sp.solve([A,B],[s,t],dict=True)
    pairs=[(d[s],d[t]) for d in sols if sp.simplify(d[s]-d[t])!=0]
    print(' off-diagonal pairs:',pairs)
    for a,b in pairs:
        v1=sp.Matrix([sp.diff(X,t),sp.diff(Y,t)]).subs(t,a); v2=sp.Matrix([sp.diff(X,t),sp.diff(Y,t)]).subs(t,b)
        print('  point',(sp.simplify(X.subs(t,a)),sp.simplify(Y.subs(t,a))),'tangent det',sp.simplify(v1[0]*v2[1]-v1[1]*v2[0]))
    crit=sorted(set(sp.solve(sp.diff(X,t),t))&set(sp.solve(sp.diff(Y,t),t)))
    print(' c\'(t)=0 at',crit,' points',[(X.subs(t,c),Y.subs(t,c)) for c in crit])
    # injectivity generic: degree of implicit eq in y equals deg X
    x,y=sp.symbols('x y'); f=sp.resultant(X-x,Y-y,t)
    print(' implicit degrees (x,y):',sp.degree(f,x),sp.degree(f,y),' irreducible:',len(sp.factor_list(f)[1])==1 and sp.factor_list(f)[1][0][1]==1)
    # local analytic type at each cusp: semigroup via Puiseux of (X-X0, Y-Y0 - c*(X-X0)) orders
    for c in crit:
        u=sp.symbols('u'); Xl=sp.expand(X.subs(t,c+u)-X.subs(t,c)); Yl=sp.expand(Y.subs(t,c+u)-Y.subs(t,c))
        print('  at t=',c,' X-X0=',Xl,' Y-Y0=',Yl)
