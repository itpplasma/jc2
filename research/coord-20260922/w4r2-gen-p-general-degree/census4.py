# Exact census for n=4 polynomial curves (p(t),q(t)): Disc_y Res_t(p-x, y-q) root multiplicity pattern.
# Criterion used (proof.md sec 3): multiplicity 1 at a critical value = smooth vertical tangency alone in its
# critical fibre; 3 with q'(t_c)=0 = A2 alone; every other root multiplicity 2 = one ordinary node (non-vertical).
import sympy as sp, sys, json
t,x,y=sp.symbols('t x y')
p=3*t**4-4*t**3-12*t**2
CURVES={
 'A': sp.integrate(5*t*(t+1)*(t**2-3*t+1),t),          # A2 at t=-1,0 ; smooth VT at t=2
 'B': sp.integrate(5*t*(t+1)*(t-2)*(t-3),t),           # A2 at t=-1,0,2
 'Bc':sp.integrate(5*t*(t+1)*(t-2)*(t-sp.Rational(1,2)),t),
 'M' : t,                                             # smooth graph-type model
}
def census(name):
    q=sp.expand(CURVES[name]); s=sp.degree(q,t)
    f=sp.resultant(p-x,y-q,t); D=sp.Poly(sp.discriminant(f,y),x)
    crit=sp.solve(sp.diff(p,t),t); cv={sp.nsimplify(p.subs(t,c)):c for c in crit}
    sq=sp.sqf_list(D)
    pat=[]
    for fac,mult in sq[1]:
        for r in sp.Poly(fac,x).all_roots() if sp.Poly(fac,x).degree()<=0 else sp.Poly(fac,x).nroots(n=30):
            pat.append((complex(r),mult))
    out={'q':str(q),'s':int(s),'Ddeg':D.degree(),'nodes_x':[],'crit':[]}
    ncusp=0
    for c,tc in cv.items():
        m=[mm for (r,mm) in pat if abs(r-complex(c))<1e-12]
        k=1 if sp.diff(q,t).subs(t,tc)==0 else 0
        ncusp+=k; out['crit'].append((str(c),str(tc),m,'A2' if k else 'VT'))
    for (r,mm) in pat:
        if min(abs(r-complex(c)) for c in cv)>1e-12:
            out['nodes_x'].append([r.real,r.imag,mm])
    ok_crit=all((m==[1] and k=='VT') or (m==[3] and k=='A2') for (_,_,m,k) in out['crit'])
    ok_nodes=all(mm==2 for *_,mm in out['nodes_x'])
    N=len(out['nodes_x']); delta=(4-1)*(s-1)//2
    out['check']=dict(sqf_mults=[mm for _,mm in sq[1]],ok_crit=ok_crit,ok_nodes=ok_nodes,
        N=N,delta_aff=delta,N_expected=delta-ncusp,gcd_ok=sp.gcd(4,s)==1,Ddeg_expected=3*s)
    return out
res={}
for nm in (sys.argv[1:] or CURVES):
    o=census(nm); res[nm]=o
    print(nm,o['q'],'s=',o['s'],'crit',o['crit'],'check',o['check'])
json.dump(res,open('census4.json','w'),indent=1,default=str)
