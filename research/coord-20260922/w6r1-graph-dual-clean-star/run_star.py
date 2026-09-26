# usage: python3 run_star.py r x0re x0im side [pert]   side=+1/-1 detour side around nodes met by an arm
import sys, numpy as np, cmath, math, sympy as sp
import star as S
r=int(sys.argv[1]); x0=complex(float(sys.argv[2]),float(sys.argv[3])); side=int(sys.argv[4])
pert=[complex(c) for c in sys.argv[5].split(',')] if len(sys.argv)>5 else []
pc=[0]*(r+1); pc[0]=1; pc[r-1]=-r
for k,c in enumerate(pert): pc[r-2-k]+=c          # add c0 t^(r-2) + c1 t^(r-3) + ...
p,P1=S.mk(pc); ROT=cmath.exp(0.37j)
P1r=np.poly1d(P1.coeffs)                          # y = xi x - P1(xi), rotated by ROT for the real-order convention
class PR:                                          # wrapper so star.track uses rotated y
    pass
def Pw(xi): return P1(xi)
w=p.deriv().roots; cusps=[p(z) for z in w]
# node x-values (numeric, via y-collisions): roots of Rt computed with sympy in nodes.py; recompute cheaply here
t,u=sp.symbols('t u'); ps=sum(sp.nsimplify(complex(c).real)+sp.I*sp.nsimplify(complex(c).imag) if False else 0 for c in [])
def node_x():
    ps=sp.Poly([sp.nsimplify(c.real)+sp.I*sp.nsimplify(c.imag) for c in np.array(pc,dtype=complex)],t).as_expr()
    P1s=sp.integrate(ps,t); qs=sp.expand(t*ps-P1s)
    Dp=sp.cancel((ps-ps.subs(t,u))/(t-u)); Dq=sp.cancel((qs-qs.subs(t,u))/(t-u))
    R=sp.Poly(sp.resultant(Dp,Dq,u),t); pp=sp.Poly(sp.diff(ps,t),t); Rt,rem=sp.div(R,pp**2)
    return [complex(ps.subs(t,z)) for z in sp.Poly(Rt,t).nroots(n=20,maxsteps=200)]
nodes=[]
for z in node_x():
    if all(abs(z-v)>1e-6 for v in nodes): nodes.append(z)
ETA=float(__import__('os').environ.get('ETA','0.25'))
def arm(c,delta=1e-3):
    eta=ETA
    a=x0; d=c-a; L=abs(d); e=d/L; pts=[a]
    hits=sorted([( ((n-a)/e).real, n) for n in nodes if 0<((n-a)/e).real<L and abs(((n-a)/e).imag)<eta],key=lambda h:h[0])
    for s,n in hits:
        pts.append(a+(s-eta)*e)
        for th in np.linspace(0,math.pi,40)[1:-1]:
            pts.append(n-eta*e*cmath.exp(-1j*side*th))
        pts.append(a+(s+eta)*e)
    pts.append(c-delta*e)
    import os
    W=int(os.environ.get('WRAP','0'))
    NW=os.environ.get('WRAPN')
    if NW is not None and abs(c-cusps[0])<1e-9:   # mutation: loop once around node value NW before arm 0
        c1=nodes[int(NW)]; d1=(c1-x0)/abs(c1-x0); rr=0.05
        q=[x0+(abs(c1-x0)-rr)*d1*s for s in np.linspace(0,1,30)]
        circ=[c1-rr*d1*cmath.exp(2j*math.pi*th) for th in np.linspace(0,1,200)]
        pts=q+circ+q[::-1]+pts[1:]
    if W and abs(c-cusps[0])<1e-9:      # mutation control: before going to cusp0, loop W times around cusp1
        c1=cusps[1]; d1=(c1-x0)/abs(c1-x0); q=[x0+(abs(c1-x0)-0.3)*d1*s for s in np.linspace(0,1,30)]
        circ=[c1-0.3*d1*cmath.exp(2j*math.pi*th) for th in np.linspace(0,W,60*abs(W))]
        pts=q+circ+q[::-1]+pts[1:]
    return pts,len(hits)
def sheets_rot(x):
    xi=(p-x).roots; return xi
class T:  # rotated tracker using star.track internals
    pass
P1rot=np.poly1d(P1.coeffs*ROT)                    # ROT*y = xi*(ROT x) - ROT*P1 : use x'=x, handled below
def track(path,xi0):
    # y' = ROT*(xi x - P1(xi)); star.track uses y = xi*x - P1(xi); feed P1 scaled and x scaled consistently
    class Q: pass
    return S.track(p,P1,path,xi0) if ROT==1 else track_rot(path,xi0)
def track_rot(path,xi0):
    orig=S.order
    S.order=lambda y: sorted(range(len(y)),key=lambda i:(ROT*y[i]).real)
    import star
    xi=np.array(xi0,dtype=complex); ev=[]
    # reuse S.track but with rotated imag test: patch via rotating y inside a local copy
    res=track_generic(path,xi)
    S.order=orig; return res
def track_generic(path,xi):
    x=path[0]; ev=[]
    for xn in path[1:]:
        todo=[(x,xn)]
        while todo:
            a,b=todo.pop(0)
            nx=S.match(xi,(p-b).roots); ya=ROT*(xi*a-P1(xi)); yb=ROT*(nx*b-P1(nx))
            d=min(abs(ya[i]-ya[j]) for i in range(len(ya)) for j in range(i))
            dxi=min(abs(xi[i]-xi[j]) for i in range(len(xi)) for j in range(i))
            if max(abs(yb-ya))>0.1*d or max(abs(nx-xi))>0.1*dxi:
                m=(a+b)/2; todo=[(a,m),(m,b)]+todo; continue
            oa=sorted(range(r),key=lambda i:ya[i].real); ob=sorted(range(r),key=lambda i:yb[i].real)
            if oa!=ob:
                sw=[k for k in range(r) if oa[k]!=ob[k]]
                if len(sw)!=2 or sw[1]!=sw[0]+1:
                    m=(a+b)/2; todo=[(a,m),(m,b)]+todo; continue
                i=sw[0]; L,R=oa[i],oa[i+1]
                tt=(ya[R].real-ya[L].real)/((yb[L]-ya[L]).real-(yb[R]-ya[R]).real)
                ev.append((i+1,(ya[L]+tt*(yb[L]-ya[L])).imag>(ya[R]+tt*(yb[R]-ya[R])).imag))
            xi=nx; x=b
    return xi,ev
xi_x0=(p-x0).roots; j0=int(np.argmin(abs(xi_x0)))    # carried sheet: xi near 0
yx0=ROT*(xi_x0*x0-P1(xi_x0)); posx0={s:k+1 for k,s in enumerate(sorted(range(r),key=lambda i:yx0[i].real))}
gens=[]; report=[]
for k,c in enumerate(cusps):
    pts,nh=arm(c)
    xf,_=track_generic(pts,xi_x0)                 # forward: labels = x0 sheets
    if abs(xf[j0]-w[k])>0.05: report.append(f"cusp{k}: j0-lift misses (dist {abs(xf[j0]-w[k]):.3g})"); continue
    ye=ROT*(xf*pts[-1]-P1(xf)); oe=sorted(range(r),key=lambda i:ye[i].real)
    pair=sorted(range(r),key=lambda i:abs(xf[i]-w[k]))[:2]
    ia,ib=sorted(oe.index(s)+1 for s in pair)
    if ib!=ia+1: report.append(f"cusp{k}: pair not adjacent"); continue
    xb,ev=track_generic(pts[::-1],xf)             # back to x0, labels = x0 sheets
    W=S.drag([[ia],[ia+1]],ev)
    # find conjugate of g_{pos(j0)} and base it
    tgt=posx0[j0]; Xc=None
    for wd in W:
        m=len(wd)//2
        if len(wd)%2==1 and wd[m]==tgt and S.red(wd[:m]+wd[m+1:])==[] : u=wd[:m]; Xc=[S.red(S.inv(u)+v+u) for v in W]
    if Xc is None: report.append(f"cusp{k}: no j0 meridian in X"); continue
    gens+=Xc; report.append(f"cusp{k}: detours={nh} |X gens|={[len(v) for v in Xc]}")
idx,rk=S.fold_index(gens+[[posx0[j0]]],r)
print(f"r={r} x0={x0} side={side} pert={pert} j0pos={posx0[j0]} nodes_on_arms_handled; index={idx} rank={rk}")
for s in report: print("  ",s)
