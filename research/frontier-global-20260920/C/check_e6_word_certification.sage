from sage.all import *
import sage.schemes.curves.zariski_vankampen as zvk
from sage.schemes.curves.zariski_vankampen import braid_in_segment

Br=BraidGroup(5); s0,s1,s2,s3=Br.gens()
I=QQbar(sqrt(-1)); eps=QQbar(100)/10**14+QQbar(37)*I/10**14
t0=QQbar(2)-QQbar(2)*I; rho=QQbar(1)/200
S=PolynomialRing(QQbar,names=('x','z')); x,z=S.gens()

# Independently audit the only generic-position condition used when the
# certified rational PL tubes are converted to Artin crossings: every
# real-axis order reversal has a nonzero imaginary separation at crossing.
_original_bfp=zvk.braid_from_piecewise
crossing_count=0
def audited_bfp(L):
    global crossing_count
    times=sorted(set(QQ(v[0]) for strand in L for v in strand))
    for ta,tb in zip(times[:-1],times[1:]):
        vals=[]
        for strand in L:
            j=next(j for j in range(1,len(strand)) if QQ(strand[j][0])>=ta)
            # At a common breakpoint ta, choose the segment immediately right.
            while j < len(strand)-1 and QQ(strand[j][0])==ta: j+=1
            a,b=strand[j-1],strand[j]
            def val(t,k): return QQ(a[k])+(QQ(b[k])-QQ(a[k]))*(t-QQ(a[0]))/(QQ(b[0])-QQ(a[0]))
            vals.append((val(ta,1),val(tb,1),val(ta,2),val(tb,2)))
        for i in range(len(vals)):
          for j in range(i):
            da=vals[i][0]-vals[j][0]; db=vals[i][1]-vals[j][1]
            if da*db < 0:
                u=da/(da-db)
                imag=(vals[i][2]-vals[j][2])*(1-u)+(vals[i][3]-vals[j][3])*u
                assert imag != 0
                crossing_count+=1
    return _original_bfp(L)
zvk.braid_from_piecewise=audited_bfp

def f(Z): return Z**5-QQbar(5)/3*Z**4
def fp(T): return 5*T**4-QQbar(20)/3*T**3
def poly(T,shift=eps):
    return f(z)-fp(T)*z+T*fp(T)-f(T)+shift

def segment(ta,tb):
    T=QQbar(ta)+(QQbar(tb)-QQbar(ta))*x
    g=poly(T)
    # Force the MP certified path tracker from the first attempt.
    return Br(braid_in_segment((g,),0,1,precision={g:424}))

def path(points):
    w=Br.one()
    for a,b in zip(points[:-1],points[1:]): w*=segment(a,b)
    return w

def loop(c):
    c=QQbar(c); bot=c-I*rho
    return path([t0,bot,c+rho,c+I*rho,c-rho,bot,t0])

K=PolynomialRing(QQbar,'T'); T=K.gen()
P=81*T**4-162*T**3+36*T**2+30*T+25
roots=P.roots(QQbar,multiplicities=False)

# Only paths consumed by the centralizer-generation packet.
cusp=loop(1)
node_first=loop(roots[0])
node_last=loop(roots[-1])

def normal_segment(ra,rb):
    r=QQbar(ra)+(QQbar(rb)-QQbar(ra))*x
    g=poly(t0,r)
    return Br(braid_in_segment((g,),0,1,precision={g:424}))
normal=Br.one()
rs=[eps,I*eps,-eps,-I*eps,eps]
for a,b in zip(rs[:-1],rs[1:]): normal*=normal_segment(a,b)

expected=[
 s3*s2*s0*s3**-1*s2*s3*s0**-1,
 s1**-1*s2**-1*s1*s3*s1**-1*s2*s1,
 s0*s3*s2*s1*s0*s1*s0**-1*s1**-1*s2**-1*s3**-1*s0**-1,
 s2]
actual=[cusp,node_first,node_last,normal]
assert actual==expected
for name,w in zip(['cusp','node_first','node_last','normal'],actual):
    print(name+':',w)
print('forced precision bits: 424')
print('nondegenerate rational PL crossings audited:',crossing_count)
print('four certified words: exact B5 comparison passed')
