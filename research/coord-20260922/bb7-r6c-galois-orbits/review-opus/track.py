# Reviewer oracle step 2 (own code, no sirocco / no Sage ZvK): star loops from a base point,
# numpy y-roots of the monic quartic F(a*,x,.) (coefficients from exact K[x], at embedding a*),
# adaptive nearest-neighbour tracking, own braid-word extraction by real-part crossings.
import numpy as np, sys, pickle
pts, cof = pickle.load(open(sys.argv[1],'rb'))   # [(c,mult)], coeffs of y^k as lists in x (low->high)
C = np.array([c for c,e in pts]); mult=[e for c,e in pts]
P = [np.array(c[::-1]) for c in cof]             # numpy high->low per y^k
def yroots(x):
    co = [np.polyval(P[k], x) for k in range(5)]  # y^k coefficient
    return np.roots(co[::-1])
def clearance(xb):
    m=1e9
    for k,c in enumerate(C):
        for j,o in enumerate(C):
            if j==k: continue
            v=c-xb; t=np.clip(np.real((o-xb)*np.conj(v))/abs(v)**2,0,1)
            m=min(m,abs(o-(xb+t*v)))
    return m
best=None
rng=np.random.default_rng(int(sys.argv[2]) if len(sys.argv)>2 else 1)
for _ in range(400):
    xb=complex(rng.uniform(-8,8),rng.uniform(-8,8))
    if min(abs(C-xb))<1: continue
    cl=clearance(xb)
    if best is None or cl>best[0]: best=(cl,xb)
cl,xb=best
def loop(k):
    c=C[k]; dmin=min(abs(C[j]-c) for j in range(len(C)) if j!=k)
    r=min(0.3*dmin,0.5*cl); u=(c-xb)/abs(c-xb); s=c-r*u
    th0=np.angle(-u)
    seg=[('L',xb,s),('A',c,r,th0),('L',s,xb)]
    return seg
def pos(piece,t):
    if piece[0]=='L': return piece[1]+t*(piece[2]-piece[1])
    _,c,r,th0=piece; return c+r*np.exp(1j*(th0+2*np.pi*t))
def track(k):
    y=yroots(xb); order0=None; traj=[y.copy()]; minsep=1e9
    for piece in loop(k):
        t=0.0; h=1e-3
        while t<1-1e-15:
            h=min(h,1-t)
            while True:
                yn=yroots(pos(piece,t+h))
                sep=min(abs(yn[i]-yn[j]) for i in range(4) for j in range(i+1,4))
                D=np.abs(y[:,None]-yn[None,:]); perm=D.argmin(axis=1)
                mv=D[np.arange(4),perm].max()
                if len(set(perm))==4 and mv<sep/4: break
                h/=2
                if h<1e-12: raise RuntimeError("step underflow")
            y=yn[perm]; t+=h; traj.append(y.copy()); minsep=min(minsep,sep); h*=1.5
    assert max(abs(np.sort_complex(traj[0])-np.sort_complex(traj[-1])))<1e-6
    return traj,minsep
def braid(traj):
    # strands labelled by index; crossings of real-part order between consecutive samples
    word=[]
    for a,b in zip(traj[:-1],traj[1:]):
        oa=list(np.argsort(a.real)); ob=list(np.argsort(b.real))
        if oa==ob: continue
        cur=oa[:]
        # bubble-sort cur into ob, recording adjacent swaps; sign from interpolated imag at crossing
        tgt={s:i for i,s in enumerate(ob)}
        changed=True
        while changed:
            changed=False
            for i in range(3):
                l,r=cur[i],cur[i+1]
                if tgt[l]>tgt[r]:
                    # crossing time where real parts equal (linear interp)
                    dl=b[l].real-a[l].real; dr=b[r].real-a[r].real
                    s=(a[r].real-a[l].real)/((dl-dr) if dl!=dr else 1e-300)
                    s=min(max(s,0),1)
                    il=a[l].imag+s*(b[l].imag-a[l].imag); ir=a[r].imag+s*(b[r].imag-a[r].imag)
                    assert abs(il-ir)>1e-9, "ambiguous crossing"
                    word.append((i+1) if il<ir else -(i+1))  # left strand passes below: positive
                    cur[i],cur[i+1]=r,l; changed=True
    return word
out=[]
print("base",xb,"clearance",cl)
for k in range(len(C)):
    tr,ms=track(k); w=braid(tr); out.append(w)
    print("pt %2d mult %d steps %6d minsep %.2e expsum %3d len %d"%(k,mult[k],len(tr),ms,sum(np.sign(w)),len(w)))
pickle.dump((xb,out,mult),open(sys.argv[3],'wb'))
