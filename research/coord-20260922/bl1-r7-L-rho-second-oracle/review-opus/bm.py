# Own numeric braid monodromy (vertical projection), independent of Sage/sirocco.
import numpy as np, sys, sympy as sp
X,Y=sp.symbols('x y')
def setup(expr):
    P=sp.Poly(sp.expand(expr),Y); assert P.LC()==1, "not monic in y"
    coeffs=[sp.lambdify(X,c,'numpy') for c in P.all_coeffs()]
    disc=sp.Poly(sp.discriminant(P.as_expr(),Y),X)
    dpts=sorted(set(complex(r) for r in sp.Poly(sp.sqf_part(disc.as_expr()),X).nroots(n=30)),key=lambda z:(z.real,z.imag))
    return coeffs,dpts
TH=np.exp(0.37j)
def roots(coeffs,x): return np.roots([complex(c(x)) if callable(c) else complex(c) for c in coeffs])
def track(coeffs,path,start):
    cur=np.array(start); word=[]
    for k in range(1,len(path)):
        new=roots(coeffs,path[k])
        # greedy matching
        perm=[];used=set()
        for z in cur:
            j=min((j for j in range(len(new)) if j not in used),key=lambda j:abs(new[j]-z)); used.add(j); perm.append(new[j])
        perm=np.array(perm)
        d=np.min([abs(a-b) for i,a in enumerate(perm) for b in perm[i+1:]])
        assert np.max(abs(perm-cur))<0.3*d+1e-12, ("step too big",k)
        # detect crossings via bubble sort on rotated real part, interpolating
        o_old=sorted(range(len(cur)),key=lambda i:(TH*cur[i]).real)
        pos=list(o_old)
        # bubble to new order
        key=lambda i:(TH*perm[i]).real
        changed=True
        while changed:
            changed=False
            for s in range(len(pos)-1):
                i,j=pos[s],pos[s+1]
                if key(i)>key(j):
                    # strand i (left) and j (right) cross; sign by rotated imag at midpoint
                    mi=(TH*(cur[i]+perm[i])/2).imag; mj=(TH*(cur[j]+perm[j])/2).imag
                    word.append((s+1) if mi<mj else -(s+1))
                    pos[s],pos[s+1]=j,i; changed=True
        cur=perm
    return cur,word
def seg(a,b,n): return [a+(b-a)*t for t in np.linspace(0,1,n)]
def loop(xb,xj,r,n=4000):
    u=(xj-xb)/abs(xj-xb); p=xj-r*u
    a0=np.angle(p-xj)
    circ=[xj+r*np.exp(1j*(a0+t)) for t in np.linspace(0,2*np.pi,n)]
    return seg(xb,p,n)+circ[1:]+seg(p,xb,n)[1:]
def artin(words,s):
    i=abs(s)-1
    def img(g):  # right action substitution image of generator g (1-based)
        if s>0:
            if g==i+1: return [i+1,i+2,-(i+1)]
            if g==i+2: return [i+1]
        else:
            if g==i+1: return [i+2]
            if g==i+2: return [-(i+2),i+1,i+2]
        return [g]
    out=[]
    for w in words:
        nw=[]
        for l in w:
            im=img(abs(l)); nw+= im if l>0 else [-t for t in reversed(im)]
        # free reduce
        red=[]
        for t in nw:
            if red and red[-1]==-t: red.pop()
            else: red.append(t)
        out.append(red)
    return out
def run(expr,xb,r,name):
    coeffs,dpts=setup(expr)
    print("disc pts",[complex(round(z.real,6),round(z.imag,6)) for z in dpts],file=sys.stderr)
    base=roots(coeffs,xb); base=np.array(sorted(base,key=lambda z:(TH*z).real))
    n=len(base); rels=[]; braids=[]
    for xj in dpts:
        rr=min([r]+[abs(xj-z)/3 for z in dpts if z!=xj])
        end,w=track(coeffs,loop(xb,xj,rr),base)
        assert all(min(abs(end-z))<1e-6 for z in base), "not closed"
        braids.append(w)
        C=[[g] for g in range(1,n+1)]
        for s in w: C=artin(C,s)
        for g in range(1,n+1): rels.append(C[g-1]+[-g])
    return base,braids,rels
