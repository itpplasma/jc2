import sympy as sp, mpmath as mp
from itertools import combinations
mp.mp.dps=60
x=sp.symbols('x'); R=sp.Rational
rows={
 'tacnode35':(x**3-3*x,[('tac',(2,-1))],R(-7,2),x**4-x**3-3*x**2+x-1,x**5+x**4-5*x**2-11*x+1),
 'triple45':((x**2-1)*(x**2-4),[('tri',(1,-1,2))],R(-8,3),R(-4,5)*x**4+3*x**3-2*x**2-3*x,x**5+R(2,5)*x**4-x**3-10*x**2-3),
 'E6_45':(x**4/4-x**3/3,[('E6',(0,))],3,2*x**4-2*x**3-3,x**5-3*x**4+x**3+2),
 'A4_35':(2*x**3+x**2,[('A4',(0,))],R(-5,2),-2*x**4-6*x**3-3*x**2,x**5+3*x**4+2*x**3+x**2-3),
 'A4_47':(2*x**4+x**2,[('A4',(0,))],-2,-3*x**6-2*x**5+3*x**4-3*x**2-3,x**7+3*x**6-3*x**5-x**4-x**2-3),
 'E6_57':(x**5/5-x**4/4-x**3/3+x**2/2,[('E6',(0,))],R(8,3),3*x**6+3*x**4-2*x**3+3,x**7-2*x**6-x**4+3*x**3+2),
}
for name,(p,spec,u0,m,q0) in rows.items():
    dp=sp.diff(p,x); msg=[]
    for kind,pts in spec:
        if kind=='tac': msg.append(f"p(xi)={[p.subs(x,t) for t in pts]} p'(xi)={[dp.subs(x,t) for t in pts]}")
        if kind=='tri': msg.append(f"p(xi)={[p.subs(x,t) for t in pts]} p'={[dp.subs(x,t) for t in pts]}")
        if kind in('E6','A4'): t=pts[0]; msg.append(f"p'={dp.subs(x,t)} p''={sp.diff(p,x,2).subs(x,t)} p'''={sp.diff(p,x,3).subs(x,t)}; factor p'={sp.factor(dp)}")
    # membership of m in L_0 and q0 in L (actual linear conditions as coded)
    def cond(f):
        out=[]
        for kind,pts in spec:
            d=lambda k,t: sp.diff(f,x,k).subs(x,t)
            if kind=='tac': out+= [d(0,pts[0])-d(0,pts[1]), d(1,pts[0])*dp.subs(x,pts[1])-d(1,pts[1])*dp.subs(x,pts[0])]
            if kind=='tri': out+=[d(0,pts[0])-d(0,pts[1]),d(0,pts[0])-d(0,pts[2])]
            if kind=='A4': out+=[d(1,0), d(3,0)*sp.diff(p,x,2).subs(x,0)-d(2,0)*sp.diff(p,x,3).subs(x,0)]
            if kind=='E6': out+=[d(1,0),d(2,0)]
        return out
    # numeric general-position replay
    rts=sp.Poly(p-u0,x).nroots(n=50)
    B=[mp.mpc(complex(sp.N(m.subs(x,z),50))) for z in rts]; A=[mp.mpc(complex(sp.N(q0.subs(x,z),50))) for z in rts]
    minslope=min(abs(B[i]-B[j]) for i,j in combinations(range(len(B)),2))
    dets=[abs((B[j]-B[i])*(A[k]-A[i])-(B[k]-B[i])*(A[j]-A[i])) for i,j,k in combinations(range(len(B)),3)]
    print(name,"|",msg,"| m in L0:",cond(m),"q0 in L:",cond(q0),"| min slope gap %.3g min |det| %.3g"%(float(minslope),float(min(dets))))
