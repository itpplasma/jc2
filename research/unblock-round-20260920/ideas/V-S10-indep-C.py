"""V-S10 independent check C: NUMERICAL determination of the root valuations
u_alpha = -v_{U=0}(alpha) and of delta_ab = -v(a-b), by fitting
log|root| / log(eps) at two small eps -- completely independent of the Newton
polygon used in the packet's run 2.  Then test
   T2 :  ord_{U=0}(R_0)   == sum_a u_a
   T3b:  ord_{U=0}(disc)  == 2*sum_{a<b}(u_a+u_b-delta_ab)
   naive: 2*sum_{a<b} min(u_a,u_b)   (the form the packet REFUTES)
"""
import sympy as sp, mpmath as mp, itertools
mp.mp.dps = 120
x, y, U, V = sp.symbols('x y U V')
def sig(P,Q,M):
    a,b,c,d=M; s={x:a*x+b*y,y:c*x+d*y}
    return sp.expand(P.subs(s,simultaneous=True)), sp.expand(Q.subs(s,simultaneous=True))
def ordU(e):
    e = sp.expand(e)
    if e == 0: return None
    return sp.Poly(e, U).monoms()[-1][0] if e.has(U) else 0

def rat(v, maxden=20):
    r = sp.nsimplify(sp.Rational(round(v*720),720), rational=True)
    return sp.Rational(r).limit_denominator(maxden)

CASES=[("F_2",x,x*y**2+y),("F_3",x,x*y**3+y),("F_4",x,x*y**4+y),("F_5",x,x*y**5+y),
       ("(x,x^2y^3+y)",x,x**2*y**3+y),("(x,x^3y^2+y)",x,x**3*y**2+y),
       ("(x,x^2y^3+y^2)",x,x**2*y**3+y**2),("(x,y+x^4y^6)",x,y+x**4*y**6),
       ("(x,x^3y^5+y)",x,x**3*y**5+y),("BOUNDARY (x,x^2y^3+2xy^2+y)",x,x**2*y**3+2*x*y**2+y)]
SIG=(1,2,3,7); V0 = mp.mpf('0.3717')
print("case | u_alpha (numeric fit) | ordR0 pred/act | ordDisc T3b pred/act | naive-min")
for nm,P,Q in CASES:
    Ps,Qs=sig(P,Q,SIG)
    R=sp.expand(sp.resultant(sp.Poly(Ps-U,y),sp.Poly(Qs-V,y),y))
    Rp=sp.Poly(R,x); N=Rp.degree(); R0=sp.expand(Rp.nth(N))
    D=sp.expand(sp.discriminant(Rp,x))
    cs=[sp.lambdify((U,V), Rp.nth(N-i), 'mpmath') for i in range(N+1)]
    def roots(eps):
        co=[c(mp.mpf(eps),V0) for c in cs]
        return mp.polyroots([mp.mpc(z) for z in co], maxsteps=200, extraprec=200)
    e1,e2=mp.mpf('1e-14'), mp.mpf('1e-22')
    r1=sorted(roots(e1), key=lambda z: -abs(z)); r2=sorted(roots(e2), key=lambda z: -abs(z))
    us=[rat(float((mp.log(abs(a))-mp.log(abs(b)))/(mp.log(e2)-mp.log(e1)))) for a,b in zip(r1,r2)]
    us=[u if u>0 else sp.Integer(0) for u in us]
    dl={}
    for i,j in itertools.combinations(range(N),2):
        d1=abs(r1[i]-r1[j]); d2=abs(r2[i]-r2[j])
        dl[(i,j)]=rat(float((mp.log(d1)-mp.log(d2))/(mp.log(e2)-mp.log(e1))))
    t3b=2*sum(us[i]+us[j]-dl[(i,j)] for i,j in itertools.combinations(range(N),2))
    naive=2*sum(min(us[i],us[j]) for i,j in itertools.combinations(range(N),2))
    print(f"{nm:28s} u={sorted(us)}  R0 {sum(us)}/{ordU(R0)}  "
          f"disc {t3b}/{ordU(D)}  naive {naive}")
