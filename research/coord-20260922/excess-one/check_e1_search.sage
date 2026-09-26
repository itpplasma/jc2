# E=1 rho search on irreducible W (mu=4, m=2): transposition meridians, node meridians distinct+commuting,
# (2,e) cusp meridians distinct satisfying the T(2,e) relation, transitive image.  Local meridians from
# braid monodromy b = c*s^e*c^-1: a1 = x1*c^-1, a2 = x2*c^-1 (Sage right action).
import sys, itertools, time
from sage.schemes.curves.zariski_vankampen import braid_monodromy
R.<t> = QQ[]
S.<x,y> = QQ[]
def implicit(X,Y):
    T.<xx,yy,tt> = QQ[]
    I = T.ideal([xx-X(tt), yy-Y(tt)])
    g = I.elimination_ideal([tt]).gens()[0]
    return S(g.subs(xx=x,yy=y))
def local_pairs(bl, D):
    B = BraidGroup(D); F = FreeGroup(D); out=[]
    for b in bl:
        b = B(b); e = sum(sign(k) for k in b.Tietze())
        if e not in (1,2,3,5,7,9,11,13,15): return None
        tgt = B.gens()[0]**e
        c = b.conjugating_braid(tgt)
        if c is None: return None
        a1 = F([1])*c**-1; a2 = F([2])*c**-1
        out.append((e, a1.Tietze(), a2.Tietze()))
    return out
def ev(w, gens):
    p = Permutation(list(range(1,len(gens[0])+1)))
    P = SymmetricGroup(len(gens[0])); r = P.one()
    for k in w:
        g = P(gens[abs(k)-1]); r = r*(g if k>0 else g**-1)
    return r
def search(X,Y,mu=4):
    f = implicit(X,Y)
    bl = braid_monodromy(f)[0]
    D = f.degree(y)
    lp = local_pairs(bl, D)
    if lp is None: return f, None, 'bad-braid'
    types = [e for e,_,_ in lp]
    P = SymmetricGroup(mu); T = [g for g in P if g.cycle_type()==[2]+[1]*(mu-2)]
    sols=[]
    for asg in itertools.product(T, repeat=D):
        ok=True
        for e,w1,w2 in lp:
            a=P.one(); b=P.one()
            for k in w1: a=a*(asg[abs(k)-1] if k>0 else asg[abs(k)-1]**-1)
            for k in w2: b=b*(asg[abs(k)-1] if k>0 else asg[abs(k)-1]**-1)
            if e==1 and a!=b: ok=False;break
            if e==2 and (a*b!=b*a or a==b): ok=False;break
            if e>=3 and e%2==1 and ((a*b)**((e-1)//2)*a!=(b*a)**((e-1)//2)*b or a==b): ok=False;break
        if ok and P.subgroup(list(asg)).is_transitive(): sols.append(asg)
    return f, types, sols
import random, time
T0=time.time()
def run(X,Y,mu=4):
    f,types,sols=search(X,Y,mu); return types,(len(sols) if isinstance(sols,list) else sols)
# 1 validation: B_4 curve (node + 2 cusps) must carry the 24 conjugates of B_4 -> S_4
ty,ns=run(t**3-3*t,t**4-2*t**2); print('validate B4 curve',ty,ns); assert ns==24
# 2 one-cusp (3,4) curve
print('(3,4) one cusp',run(t**3-3*t,t**4-4*t))
# 3 unique (3,7) curve with an A_8 = (2,9) cusp (Puiseux: c3=c2, c5=2c4, c6=c4+1/3, tau^9 coeff 11/3)
ty,ns=run(t**3+t**2,t**7+t**6/3); print('(3,7) A_8 curve',ty,ns)
f=implicit(t**3+t**2,t**7+t**6/3); print('  pi1 abelian:',Curve(f).fundamental_group().gap().IsAbelian())
# 4 seeded random one-cusp batches
def batch(seed,N,xdeg,ydeg):
    random.seed(int(seed)); tally={}; k=0
    while k<N:
        if xdeg==3: X=t**3-3*t
        else:
            p,q=random.randint(-3,3),random.randint(-3,3); X=(4*(t-1)*(t**2+p*t+q)).integral()
            if gcd(X.derivative(),X.derivative().derivative())!=1: continue
        c=[random.randint(-3,3) for _ in range(ydeg)]
        Y=t**ydeg+sum(c[j]*t**j for j in range(2,ydeg)); Y=Y-(Y.derivative()(1))*t
        if gcd(X.derivative(),Y.derivative()).degree()!=1: continue
        try: ty,ns=run(X,Y)
        except Exception: continue
        k+=1; key=(str(sorted(ty)) if ty else 'nongeneric',ns); tally[key]=tally.get(key,0)+1
    return tally
print('(3,7) batch',batch(1,40,3,7))
print('(4,5) batch',batch(2,40,4,5))
print('time %.0f s'%(time.time()-T0)); print('ALL OK')
