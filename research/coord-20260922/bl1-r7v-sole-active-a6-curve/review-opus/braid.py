# Opus reviewer oracle: numerical braid monodromy of W_b=(t^3-3t, t^5+b t^4-2b t^2-5t) by
# tracking the three fibre points t_j(x) (roots of t^3-3t-x) and y_j=q(t_j); no Sage, no sirocco,
# no presentation. Then count Hurwitz-fixed tuples (ZvK: rho fixed by every loop braid).
import sys, itertools, numpy as np
from fractions import Fraction
from grp import C3, orbits, s, m, iv, ctype, ID
def special(b):
    # x-values where two fibre points share y (nodes/tacnodes) or t collide (x=+-2)
    q=lambda u: u**5+b*u**4-2*b*u**2-5*u
    pts=[2.0,-2.0]
    for e1 in np.roots([1.0,b,1.0]):          # double-point quadratic e1^2+b e1+1 (author's d5nodes)
        for z in np.roots([1.0,-e1,e1**2-3]):
            pts.append(z**3-3*z)
    # independent check: minimize |q(ti)-q(tj)| is 0 there; also add discriminant scan
    out=[]
    for p in pts:
        if all(abs(p-o)>1e-7 for o in out): out.append(complex(p))
    return out
def fibre(x): return np.roots([1.0,0.0,-3.0,-x])
def track(path, b, th):
    q=lambda u: u**5+b*u**4-2*b*u**2-5*u
    rot=np.exp(1j*th)
    t=fibre(path[0]); ys=q(t)*rot; order=list(np.argsort(ys.real)); t=t[order]
    word=[]
    x_prev=path[0]
    for x in path[1:]:
        # subdivide adaptively
        n=1
        while True:
            ok=True; tt=t.copy(); seq=[]
            for k in range(1,n+1):
                xk=x_prev+(x-x_prev)*k/n; nt=fibre(xk)
                sep=min(abs(nt[i]-nt[j]) for i in range(3) for j in range(i+1,3))
                perm=[int(np.argmin(abs(nt-tt[i]))) for i in range(3)]
                if len(set(perm))<3 or max(abs(nt[perm[i]]-tt[i]) for i in range(3))>sep/4: ok=False; break
                tt=nt[perm]; seq.append(tt)
            if ok: break
            n*=2
            if n>2**16: raise RuntimeError("tracking failed")
        for tt in seq:
            yp=q(t)*rot; yn=q(tt)*rot
            # strands currently labelled by position; detect adjacent swaps in real order
            ordn=list(np.argsort(yn.real))
            if ordn!=[0,1,2]:
                # require a single adjacent transposition per micro-step
                if ordn in ([1,0,2],[0,2,1]):
                    i=0 if ordn==[1,0,2] else 1
                    ym=(yp+yn)/2
                    # sign: strand i moving right passes below (smaller imag) -> +1
                    e=1 if ym[i].imag<ym[i+1].imag else -1
                    word.append((i,e)); tt=tt[ordn]
                else: raise RuntimeError("double swap; refine")
            t=tt
        x_prev=x
    return word, t
def loop(x0,a,rho,npts=400):
    d=(a-x0)/abs(a-x0); start=a-rho*d
    seg=[x0+(start-x0)*k/npts for k in range(npts+1)]
    circ=[a-rho*d*np.exp(2j*np.pi*k/npts) for k in range(npts+1)]
    return seg+circ[1:]+seg[::-1][1:]
def braids(b, x0=0.137-3.71j, th=0.4):
    A=special(b)
    mind=min(abs(p-q) for p,q in itertools.combinations(A,2))
    rho=mind/5; ws=[]
    for a in A:
        for o in A:   # segment clearance
            if o is a: continue
            u=(a-x0); tpar=((o-x0)*np.conj(u)).real/abs(u)**2
            dist=abs(o-x0-tpar*u) if 0<tpar<1 else min(abs(o-x0),abs(o-a))
            assert dist>2*rho, (a,o,dist)
        w,tend=track(loop(x0,a,rho),b,th); ws.append((a,w))
    return A,ws
def act(T,w):
    for i,e in w: T=s(T,i,e)
    return T
if __name__=="__main__":
    for bs in sys.argv[1:]:
        b=float(Fraction(bs))
        rng=np.random.default_rng(11); ws=None
        for x0 in [0.137-3.71j]+[complex(*rng.uniform(-9,9,2)) for _ in range(200)]:
            try: A,ws=braids(b,x0=x0); break
            except AssertionError: continue
        wd=[''.join(('s%d'%(i+1) if e>0 else 'S%d'%(i+1)) for i,e in w) for a,w in ws]
        print("b=",bs,"special x:",[complex(round(a.real,4),round(a.imag,4)) for a in A])
        print("  loop braids:",wd, " exp-sum total:",sum(e for a,w in ws for i,e in w))
        reps=[T for T in itertools.product(C3,repeat=3) if orbits(T)==1 and all(act(T,w)==T for a,w in ws)]
        prods={ctype(m(m(T[0],T[1]),T[2])) for T in reps}
        print("  transitive 3-cycle reps:",len(reps),"product types",prods)
