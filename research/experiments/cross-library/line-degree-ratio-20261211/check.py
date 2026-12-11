import random, sympy as sp
u,v,t=sp.symbols('u v t'); random.seed(1)
def tri(P,Q,var):  # elementary shear
    k=random.randint(2,3); c=random.randint(1,3)
    return (P+c*Q**k, Q) if var==0 else (P, Q+c*P**k)
def lin(P,Q):
    a,b,c,d=[random.randint(-2,2) for _ in range(4)]
    while a*d-b*c==0: a,b,c,d=[random.randint(-2,2) for _ in range(4)]
    return a*P+b*Q+random.randint(-2,2), c*P+d*Q+random.randint(-2,2)
bad=0; tested=0; drops=[]
for trial in range(12):
    P,Q=u,v
    for i in range(2): P,Q=lin(*tri(P,Q,i%2))
    P,Q=sp.expand(P),sp.expand(Q)
    dP,dQ=sp.Poly(P,u,v).total_degree(),sp.Poly(Q,u,v).total_degree()
    # leading linear directions: factor top form of Q, use its kernel direction and random others
    top=sum(cf*u**m[0]*v**m[1] for m,cf in sp.Poly(Q,u,v).terms() if sum(m)==dQ)
    dirs=[(1,0),(0,1),(1,1),(1,2)]
    for f,_ in sp.factor_list(top)[1]:
        a,b=sp.Poly(f,u,v).coeff_monomial(u),sp.Poly(f,u,v).coeff_monomial(v)
        if sp.Poly(f,u,v).total_degree()==1: dirs.append((b,-a))  # f vanishes along this direction
    for (d1,d2) in dirs:
        for p in [(0,0),(1,-1),(2,3)]:
            pl=sp.expand(P.subs({u:p[0]+d1*t,v:p[1]+d2*t},simultaneous=True))
            ql=sp.expand(Q.subs({u:p[0]+d1*t,v:p[1]+d2*t},simultaneous=True))
            a_,b_=sp.degree(pl,t),sp.degree(ql,t)
            if a_+b_<2 or a_<1 or b_<1: continue
            tested+=1; drops.append((dP,dQ,a_,b_)) if b_<dQ else None
            if a_*dQ!=b_*dP: bad+=1; print('VIOLATION',dP,dQ,a_,b_)
print("tested",tested,"violations",bad,"drops",len(drops),sorted(set(drops))[:8])
