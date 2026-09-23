# Independent tracker (no sirocco, no R1 code): y-punctures of the graph dual h={(p(xi), xi p(xi)-P1(xi))}
# along x-arms, crossings -> dragging maps on F_r (left-to-right path words, ccw loops from base at -i*inf),
# cusp disk groups transported to x0, star chain based at sheet j0, Stallings folding for the index.
import numpy as np, sys, cmath, math
def mk(pc):                      # pc: coefficients of p, highest first
    p=np.poly1d(pc); P1=p.integ(); return p,P1
def sheets(p,P1,x):
    xi=(p-x).roots; return xi, xi*x-P1(xi)
def match(prev,new):
    out=[None]*len(prev); used=set()
    for i,a in enumerate(prev):
        j=min((j for j in range(len(new)) if j not in used),key=lambda j:abs(new[j]-a)); used.add(j); out[i]=new[j]
    return np.array(out)
def order(y): return sorted(range(len(y)),key=lambda i:y[i].real)
def red(w):
    o=[]
    for a in w:
        if o and o[-1]==-a: o.pop()
        else: o.append(a)
    return o
def inv(w): return [-a for a in reversed(w)]
def track(p,P1,path,xi0):
    """path: list of x points; returns final xi (labelled like xi0) and list of crossing events
       (pos i (1-based), above: bool) in the order they happen."""
    xi=np.array(xi0,dtype=complex); x=path[0]; ev=[]
    for xn in path[1:]:
        todo=[(x,xn)]
        while todo:
            a,b=todo.pop(0)
            nx=match(xi,(p-b).roots); ya=xi*a-P1(xi); yb=nx*b-P1(nx)
            d=min(abs(ya[i]-ya[j]) for i in range(len(ya)) for j in range(i)) if len(ya)>1 else 1
            dxi=min(abs(xi[i]-xi[j]) for i in range(len(xi)) for j in range(i))
            if max(abs(yb-ya))>0.1*d or max(abs(nx-xi))>0.1*dxi:
                m=(a+b)/2; todo=[(a,m),(m,b)]+todo; continue
            oa=order(ya); ob=order(yb)
            if oa!=ob:
                sw=[k for k in range(len(oa)) if oa[k]!=ob[k]]
                if len(sw)!=2 or sw[1]!=sw[0]+1 or len(todo)>10**6:
                    if abs(b-a)<1e-13: raise RuntimeError("degenerate crossing")
                    m=(a+b)/2; todo=[(a,m),(m,b)]+todo; continue
                i=sw[0]; L,R=oa[i],oa[i+1]      # L moves right past R
                t=(ya[R].real-ya[L].real)/((yb[L]-ya[L]).real-(yb[R]-ya[R]).real)
                yl=ya[L]+t*(yb[L]-ya[L]); yr=ya[R]+t*(yb[R]-ya[R])
                ev.append((i+1, yl.imag>yr.imag))
            xi=nx; x=b
    return xi,ev
def drag(words,ev):
    """words: expressed in generators of the start fibre; returns words in generators of the end fibre."""
    for (i,above) in ev:
        if above: img={i:[-i,i+1,i], i+1:[i]}
        else:     img={i:[i+1], i+1:[i+1,i,-(i+1)]}
        def sub(a):
            s=abs(a); w=img.get(s,[s]); return w if a>0 else inv(w)
        words=[red([b for a in w for b in sub(a)]) for w in words]
    return words
def fold_index(gens,n):
    # Stallings folding; returns (index or None, rank)
    V=1; E=[]
    for w in gens:
        cur=0
        for k,a in enumerate(w):
            nxt=0 if k==len(w)-1 else V
            if k<len(w)-1: V+=1
            E.append((cur,abs(a),nxt) if a>0 else (nxt,abs(a),cur)); cur=nxt
    par=list(range(V))
    def f(v):
        while par[v]!=v: par[v]=par[par[v]]; v=par[v]
        return v
    changed=True
    while changed:
        changed=False; out={}; inn={}; E=list({(f(a),l,f(b)) for a,l,b in E})
        for a,l,b in E:
            if (a,l) in out and f(out[(a,l)])!=f(b): par[f(b)]=f(out[(a,l)]); changed=True; break
            out[(a,l)]=b
            if (b,l) in inn and f(inn[(b,l)])!=f(a): par[f(a)]=f(inn[(b,l)]); changed=True; break
            inn[(b,l)]=a
    verts={f(v) for v in range(V)}; E=list({(f(a),l,f(b)) for a,l,b in E})
    rank=len(E)-len(verts)+1
    full=all(sum(1 for a,l,b in E if a==v and l==g)==1 for v in verts for g in range(1,n+1))
    return (len(verts) if full else None), rank
