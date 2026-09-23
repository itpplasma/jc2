# n-strand generalisation of r1-r4-tube-chain-n3/oracle_gen.py (same isotopy/word/Stallings conventions).
# Numerical path tracking = EVIDENCE; Stallings folding of the resulting words in F_n is exact.
import numpy as np, sys, json, itertools, sympy as sp
t=sp.symbols('t')
P=3*t**4-4*t**3-12*t**2
CRIT=[(-5.0,-1.0),(0.0,0.0),(-32.0,2.0)]          # (critical value, critical point)
C=json.load(open('census4.json'))
name=sys.argv[1]; X0=complex(sys.argv[2]); EPS=float(sys.argv[3]) if len(sys.argv)>3 else 1e-3
Xc=np.array([complex(c) for c in sp.Poly(P,t).all_coeffs()]); n=len(Xc)-1
Yc=np.array([complex(c) for c in sp.Poly(sp.sympify(C[name]['q']),t).all_coeffs()])
NODES=[complex(a,b) for a,b,m in C[name]['nodes_x']]; DISC=[c for c,_ in CRIT]+NODES
def troots(x,prev=None):
    c=Xc.copy(); c[-1]-=x; r=np.roots(c)
    if prev is None: return r
    out=[];rr=list(r)
    for p in prev:
        k=int(np.argmin([abs(p-q) for q in rr])); out.append(rr.pop(k))
    return np.array(out)
Y=lambda T: np.polyval(Yc,T)
def transport(xa,xb,T,pts):
    pts=np.array(pts,dtype=complex); s=0.0; h=1.0; R=range(n)
    while s<1-1e-15:
        h=min(2*h,1-s)
        while True:
            x1=xa+(xb-xa)*(s+h); T1=troots(x1,T)
            tsep=min(abs(T[i]-T[j]) for i in R for j in range(i))
            r0=Y(T); r1=Y(T1); dr=r1-r0
            rel=max(abs(dr[i]-dr[j])/abs(r0[i]-r0[j]) for i in R for j in range(i))
            ok=max(abs(T1-T))<0.05*tsep and rel<0.1
            if ok and len(pts):
                D=np.abs(pts[:,None]-r0[None,:]); W=D**-6; W/=W.sum(1,keepdims=True)
                mv=(W*dr[None,:]).sum(1); near=D.argmin(1); dmin=D.min(1)
                ok=bool(np.all(np.abs(mv-dr[near])<0.2*dmin))
            if ok: break
            h/=2
            if h<1e-13: raise RuntimeError('step underflow')
        if len(pts):
            newp=pts+mv; ref=[newp[0]]
            for a,b in zip(newp[:-1],newp[1:]):
                L=abs(b-a); dm=min(np.abs(a-r1).min(),np.abs(b-r1).min())
                k=int(np.ceil(L/(0.4*dm))) if L>0.4*dm else 1
                ref.extend(a+(b-a)*np.arange(1,k+1)/k)
            pts=np.array(ref)
        T=T1; s+=h
    return T,list(pts)
def word(pts,roots):
    w=[]
    for a,b in zip(pts[:-1],pts[1:]):
        ev=[]
        for k,r in enumerate(roots):
            fa,fb=(a-r).real,(b-r).real
            if fa*fb<0:
                lam=fa/(fa-fb); z=a+(b-a)*lam
                if z.imag<r.imag: ev.append((lam,(k+1)*(1 if fa<0 else -1)))
        w+=[e for _,e in sorted(ev)]
    return w
def free_reduce(w):
    out=[]
    for a in w:
        if out and out[-1]==-a: out.pop()
        else: out.append(a)
    return out
def stallings(gens):
    E=set(); nv=1
    for g in gens:
        cur=0
        for i,a in enumerate(g):
            nxt=0 if i==len(g)-1 else nv
            if nxt: nv+=1
            E.add((cur,a,nxt)) if a>0 else E.add((nxt,-a,cur)); cur=nxt
    changed=True
    while changed:
        changed=False; out={}
        for (u,a,v) in E:
            for key,oth in (((u,a,1),v),((v,a,-1),u)):
                if key in out and out[key]!=oth:
                    p,q=sorted((out[key],oth)); E={(p if x==q else x,b,p if y==q else y) for (x,b,y) in E}
                    changed=True; break
                out[key]=oth
            if changed: break
    verts={x for e in E for x in (e[0],e[2])}|{0}
    return len(verts)==1 and {b for (_,b,_) in E}==set(range(1,n+1)), len(verts)
def circ(c,R,a0,a1,k=96): return [c+R*np.exp(1j*(a0+(a1-a0)*i/k)) for i in range(k+1)]
def lasso(cv,R,sgn):
    u=(X0-cv)/abs(X0-cv); a=np.angle(u); return [cv+R*u]+circ(cv,R,a,a+sgn*2*np.pi)[1:]+[X0]
def xpath_transport(xp,T,pts):
    for xa,xb in zip(xp[:-1],xp[1:]): T,pts=transport(xa,xb,T,pts)
    return T,pts
def check_path(xp,xc):
    for xa,xb in zip(xp[:-1],xp[1:]):
        for dd in DISC:
            if dd==xc: continue
            lam=np.clip(((dd-xa)*np.conj(xb-xa)).real/abs(xb-xa)**2,0,1)
            if abs(xa+lam*(xb-xa)-dd)<0.05: raise RuntimeError('path near disc %s'%dd)
DELTA=1e-3
def disk_word(j0,xc,tc,pre,T0):
    u=(X0-xc)/abs(X0-xc); xp=[X0]+pre+[xc+EPS*u]; check_path(xp,xc)
    T1,_=xpath_transport(xp,T0,[]); r1=Y(T1); loc=np.argsort(abs(T1-tc))[:2]
    if j0 not in loc: return None
    k=[i for i in loc if i!=j0][0]; rj,rk=r1[j0],r1[k]; v=(rk-rj)/abs(rk-rj); ec=min(DELTA,0.2*abs(rk-rj)); b1=rj+ec*v
    loop=[b1+(rk-ec*v-b1)*s for s in np.linspace(0,1,20)]+circ(rk,ec,np.angle(-v),np.angle(-v)+2*np.pi)[1:]+[rk-ec*v+(b1-rk+ec*v)*s for s in np.linspace(0,1,20)][1:]
    Tb,lp=xpath_transport(xp[::-1],T1,loop); assert max(abs(Tb-T0))<1e-8
    rb=Y(Tb); ang=np.angle(lp[0]-rb[j0]); rad=abs(lp[0]-rb[j0]); conn=circ(rb[j0],rad,0.0,ang)
    conn=[rb[j0]+DELTA]+[rb[j0]+DELTA+(conn[0]-rb[j0]-DELTA)*s for s in (0.5,1)]+conn[1:]
    full=conn+lp[1:]+conn[::-1][1:]
    return k,free_reduce(word(full,rb))
if __name__=='__main__':
    R=float(sys.argv[4]) if len(sys.argv)>4 else 1.0
    T0=troots(X0); T0=T0[np.argsort(Y(T0).real)]
    print(name,'x0',X0,'t-roots (labels 1..n by Re y):',np.round(T0,3))
    PRE={'direct':[]}
    for cv,_ in CRIT:
        for sg in (1,-1): PRE['lasso(%g,%+d)'%(cv,sg)]=lasso(cv,R if cv!=-32 else 3.0,sg)
    if len(sys.argv)>5:   # extra connector classes: lasso^{+-1} around the real node in (-5,0)
        nd=[z for z in NODES if abs(z.imag)<1e-9 and -5<z.real<0][0]
        for sg in (1,-1): PRE['nodelasso(%+d)'%sg]=lasso(nd,0.4,sg)
    for j0 in range(n):
        opts=[]
        for xc,tc in CRIT:
            o=[]
            for pn,pre in PRE.items():
                if pn.startswith('lasso(%g,'%xc): continue
                try: r=disk_word(j0,xc,tc,pre,T0)
                except RuntimeError as e: continue
                if r: o.append((pn,r[0]+1,r[1]))
            opts.append(o)
        tot=good=exh=exhgood=0; ex=None; bad=None
        for combo in itertools.product(*opts):
            tot+=1; ok,nv=stallings([[j0+1]]+[w for _,_,w in combo])
            parts=sorted(k for _,k,_ in combo)
            full_p=(parts==sorted(set(range(1,n+1))-{j0+1}))
            exh+=full_p; exhgood+=(ok and full_p)
            if ok: good+=1; ex=ex or combo
            elif bad is None and full_p: bad=(combo,nv)
        print('j0=%d  choices per crit %s  combos %d  H=F4 in %d  partner-exhausting %d, of which H=F4 %d'%(j0+1,[len(o) for o in opts],tot,good,exh,exhgood))
        for o in opts: print('   ',[(pn,k,len(w)) for pn,k,w in o])
        if ex: print('  CLEAN example:',[(pn,k,w) for pn,k,w in ex])
        if bad: print('  dirty EXHAUSTING example (folded vertices %d):'%bad[1],[(pn,k,w) for pn,k,w in bad[0]])
