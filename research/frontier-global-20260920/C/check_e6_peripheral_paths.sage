from sage.all import *
from sage.schemes.curves.zariski_vankampen import braid_in_segment

Br = BraidGroup(5)
I = QQbar(sqrt(-1))
eps = QQbar(100)/10**14 + QQbar(37)*I/10**14
t0 = QQbar(2)-QQbar(2)*I

# Radial homotopy oracle.  If T ranges over a path segment and |r|<=E,
# reverse triangle proves K(T,r) nonzero from
# |k0(T)| > E|k1(T)|+E^2|k2(T)|+243E^3.
CIF = ComplexIntervalField(212)
RIF = RealIntervalField(212)
radial_cache = {}

def _kcoeff(T):
    # Factored form is algebraically identical and avoids catastrophic
    # interval dependency on the long based segments.
    P = 81*T**4-162*T**3+36*T**2+30*T+25
    k0 = 768*T**8*(T-1)**3*P
    k1 = (23328*T**10-77760*T**9+86400*T**8-31680*T**7
          -480*T**6-3072*T**5+3840*T**4)
    k2 = 3888*T**5-6480*T**4+2160*T**3-256
    return k0,k1,k2

def radial_segment(ta,tb,E=None,maxdepth=19):
    if E is None: E=CIF(eps).abs()
    else: E=CIF(E).abs()
    key=(str(ta),str(tb),str(E))
    if key in radial_cache: return radial_cache[key]
    for depth in range(maxdepth+1):
        ok=True
        for j in range(2**depth):
            u=CIF(RIF(QQ(j)/2**depth,QQ(j+1)/2**depth))
            T=CIF(ta)+(CIF(tb)-CIF(ta))*u
            k0,k1,k2=_kcoeff(T)
            lhs=k0.abs().lower()
            rhs=(E*k1.abs()+E**2*k2.abs()+243*E**3).upper()
            if not lhs>rhs:
                ok=False; break
        if ok:
            radial_cache[key]=depth
            return depth
    raise AssertionError('radial bound failed %s -> %s through depth %s' %
                         (ta,tb,maxdepth))

S = PolynomialRing(QQbar, names=('x','z'))
x,z = S.gens()

def f(Z): return Z**5-QQbar(5)/3*Z**4
def fp(T): return 5*T**4-QQbar(20)/3*T**3
def aa(T): return -fp(T)
def bb(T): return T*fp(T)-f(T)

def poly(T, shift=eps):
    return f(z)+aa(T)*z+bb(T)+shift

def segment(ta,tb):
    radial_segment(ta,tb)
    T=QQbar(ta)+(QQbar(tb)-QQbar(ta))*x
    return Br(braid_in_segment((poly(T),),0,1))

def path(points):
    w=Br.one()
    for u,v in zip(points[:-1],points[1:]): w *= segment(u,v)
    return w

rho=QQbar(1)/200
def small_loop(s):
    s=QQbar(s); bot=s-I*rho
    return path([t0,bot,s+rho,s+I*rho,s-rho,bot,t0])

K=PolynomialRing(QQbar,'T'); T=K.gen()
H=81*T**4-162*T**3+36*T**2+30*T+25
punctures=[QQbar(0),QQbar(1)]+H.roots(QQbar,multiplicities=False)
words=[small_loop(s) for s in punctures]

def normal_segment(sa,sb):
    sh=QQbar(sa)+(QQbar(sb)-QQbar(sa))*x
    return Br(braid_in_segment((poly(t0,sh),),0,1))

normal=Br.one()
normal_shifts=[eps,I*eps,-eps,-I*eps,eps]
# Same disk bound certifies the normal circle and its radial contraction.
radial_segment(t0,t0)
for u,v in zip(normal_shifts[:-1],normal_shifts[1:]): normal*=normal_segment(u,v)

# Meridians in the fixed a-fibre, used only to identify a standard root frame.
P=PolynomialRing(QQbar,'u'); u=P.gen()
crit=(5*u**4-QQbar(20)/3*u**3+aa(t0)).roots(QQbar,multiplicities=False)
bcrit=[-f(c)-aa(t0)*c for c in crit]
anchor=bb(t0)+eps
def bsegment(ba,bb_):
    B=QQbar(ba)+(QQbar(bb_)-QQbar(ba))*x
    return Br(braid_in_segment((f(z)+aa(t0)*z+B,),0,1))
def bmeridian(s):
    rr=QQbar(1)/10**7; bot=QQbar(s)-I*rr
    ps=[anchor,bot,s+rr,s+I*rr,s-rr,bot,anchor]
    w=Br.one()
    for v0,v1 in zip(ps[:-1],ps[1:]): w*=bsegment(v0,v1)
    return w
fiber=[] # optional: tiny normal shift makes Sirocco excessively slow here

print('punctures')
for s,w in zip(punctures,words): print(CC(s),':',w)
print('normal:',normal)
print('fiber critical values and meridians')
for s,w in zip(bcrit,fiber): print(CC(s),':',w)
print('all commute normal:',[w*normal==normal*w for w in words])
print('permutations:',[w.permutation() for w in words])
print('radial segments certified:',len(radial_cache),
      'max depth:',max(radial_cache.values()))

# Negative scale control on the frozen paths.  The same sufficient oracle
# must fail at eps of order 1e-6 near at least one singular puncture.
largeeps=QQbar(100)/10**8+QQbar(37)*I/10**8
try:
    radial_segment(QQbar(0)-I*rho,QQbar(0)+rho,E=largeeps,maxdepth=15)
    print('large-eps negative control: UNEXPECTED PASS')
except AssertionError:
    print('large-eps negative control: expected bound failure')
g0,g1,g2,g3=Br.gens(); delta=g0*g1*g2*g3
for k in range(-4,5):
    X=delta**k
    if X**(-1)*normal*X == g0:
        print('conjugator-power',k)
        print('conjugated:',[X**(-1)*w*X for w in words])
