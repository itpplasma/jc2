# Exact (sympy) check of the local model W_n=(z^n+w z, w) and numeric monodromy oracle for Lemma W.
import sympy as sp, numpy as np, random
z,w,x,t=sp.symbols('z w x t')
ok=0; tot=0
def rep(name,c):
    global ok,tot; tot+=1; ok+=bool(c); print(('PASS ' if c else 'FAIL ')+name)
for n in range(3,9):
    f=z**n+w*z-x
    Dl=sp.factor(sp.resultant(f,sp.diff(f,z),z))        # discriminant of the fibre polynomial
    # (C.D)_0 for C={w=0}: order in x of Dl(x,0)
    D0=sp.Poly(sp.expand(Dl.subs(w,0)),x); ordx=min(m[0] for m in D0.monoms())
    rep(f"n={n} (C.D)_0 for C={{w=0}} equals n-1",ordx==n-1)
    # D parametrised by z0: ((1-n)z0^n, -n z0^(n-1)); check Dl vanishes identically on it
    rep(f"n={n} D=param",sp.simplify(Dl.subs({x:(1-n)*t**n,w:-n*t**(n-1)}))==0)
    z0=sp.Rational(2,3); x0=(1-n)*z0**n; w0=-n*z0**(n-1)
    g=sp.Poly(f.subs({x:x0,w:w0}),z); q,r=sp.div(g,sp.Poly((z-z0)**2,z))
    sq=sp.discriminant(q)!=0 and q.eval(z0)!=0
    rep(f"n={n} general point of D: one double root + n-2 simple (m=2, delta_x=1)",r.is_zero and sq)
    rep(f"n={n} C={{w=0}} preimage z^n=x irreducible (beta=1, e=n)",sp.Poly(z**n-t,z).is_irreducible)
print(f"exact: {ok}/{tot}")
# numeric monodromy oracle: smooth germs C=(p(t),q(t)); weight = n - #cycles of loop t=eps e^{i th}
def perm_along(n,p,q,eps,steps=4000):
    th=np.linspace(0,2*np.pi,steps+1)
    def roots(tt): 
        X=p(tt); W=q(tt); c=np.zeros(n+1,complex); c[0]=1; c[n-1]=W; c[n]=-X; return np.roots(c)
    r0=roots(eps); cur=r0.copy()
    for a in th[1:]:
        nr=roots(eps*np.exp(1j*a)); used=set(); new=np.empty(n,complex)
        for i,v in enumerate(cur):
            j=min((k for k in range(n) if k not in used),key=lambda k:abs(nr[k]-v)); used.add(j); new[i]=nr[j]
        cur=new
    return [int(np.argmin(abs(r0-v))) for v in cur]
def cycles(pm):
    seen=set(); c=0
    for i in range(len(pm)):
        if i not in seen:
            c+=1; j=i
            while j not in seen: seen.add(j); j=pm[j]
    return c
random.seed(7); nok=0; ntot=0
for n in (3,4,5,6):
    Dl=sp.resultant(z**n+w*z-x,n*z**(n-1)+w,z)
    for (P,Q) in [(0*t,t),(t,t),(t,t**2),(t**2,t),(t,t**3+t),(t**3+2*t**2,t),(t**2+t**3,t+t**2)]:
        if sp.Poly(sp.diff(P,t).subs(t,0)+sp.I*sp.diff(Q,t).subs(t,0)).is_zero if False else False: pass
        k=min(m[0] for m in sp.Poly(sp.expand(Dl.subs({x:P,w:Q})),t).monoms())   # (C.D)_0
        pf=sp.lambdify(t,P,'numpy'); qf=sp.lambdify(t,Q,'numpy')
        pm=perm_along(n,lambda s:pf(s)+0*s,lambda s:qf(s)+0*s,1e-2 if n<6 else 3e-2)
        wgt=n-cycles(pm); ntot+=1; good=wgt<=1*1*k; nok+=good
        print(f"n={n} C=({P},{Q}) (C.D)={k} weight={wgt} bound(m-1)delta(C.D)={k} {'PASS' if good else 'FAIL'}")
print(f"numeric Lemma W: {nok}/{ntot}")
