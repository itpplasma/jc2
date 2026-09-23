# RA (real-arm lemma) check: on x in (1-r,0), real nodes (x*,y*) of h and whether y* lies in [v0(x*),v1(x*)].
# Nodes from exact resultant R~ (sympy), roots to 40 digits; v_i = x tau_i - P1(tau_i) at real tau_0 in (0,1), tau_1 in (1,rho).
import sympy as sp, sys
t,u=sp.symbols('t u')
for r in range(3,int(sys.argv[1])+1):
    p=t**r-r*t; P1=sp.integrate(p,t); q=sp.expand(t*p-P1)
    Dp=sp.cancel((p-p.subs(t,u))/(t-u)); Dq=sp.cancel((q-q.subs(t,u))/(t-u))
    R=sp.Poly(sp.resultant(Dp,Dq,u),t); Rt,rem=sp.div(R,sp.Poly(sp.diff(p,t),t)**2)
    rts=sp.Poly(Rt,t).nroots(n=40,maxsteps=400)
    worst=None; nreal=0; bad=[]
    for z in rts:
        x=complex(sp.N(p.subs(t,z),40)); y=complex(sp.N(q.subs(t,z),40))
        if abs(x.imag)>1e-20 or not (1-r< x.real < -1e-10): continue
        nreal+=1; X=sp.Float(x.real,40)
        tr=[s for s in sp.Poly(p-X,t).nroots(n=40) if abs(sp.im(s))<1e-25 and sp.re(s)>0]
        tr=sorted(sp.re(s) for s in tr); v=[X*s-P1.subs(t,s) for s in tr]
        lo,hi=min(v),max(v); inside = (lo-1e-20<=y.real<=hi+1e-20) and abs(y.imag)<1e-15
        margin=min(abs(y.real-lo),abs(y.real-hi)) if abs(y.imag)<1e-15 else abs(y.imag)
        if inside: bad.append((x.real,y))
        worst=margin if worst is None else min(worst,margin)
    print(f"r={r}: real-arm node preimages={nreal} (2 per node) inside-segment={len(bad)} min margin={float(worst) if worst is not None else None}",flush=True)
