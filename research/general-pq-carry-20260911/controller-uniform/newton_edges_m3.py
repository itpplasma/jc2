import sympy as S, itertools, math
exec(open('faces_m3_shifted.py').read().split("# --- descent check")[0])   # reuse A,B,C,F (shifted), symbols
v=S.Symbol('v')
Fp=S.Poly(F,r,w)
support=sorted(set((i,j) for (i,j),cf in Fp.terms()))
def hull(pts):
    pts=sorted(set(pts))
    def cross(o,a,b): return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
    lower=[]; 
    for p in pts:
        while len(lower)>=2 and cross(lower[-2],lower[-1],p)<=0: lower.pop()
        lower.append(p)
    upper=[]
    for p in reversed(pts):
        while len(upper)>=2 and cross(upper[-2],upper[-1],p)<=0: upper.pop()
        upper.append(p)
    return lower[:-1]+upper[:-1]
H=hull(support)
print('support size',len(support),'hull vertices',H)
edges=[]
for p,q in zip(H,H[1:]+H[:1]):
    dx,dy=q[0]-p[0],q[1]-p[1]; nrm=(dy,-dx); g=math.gcd(abs(nrm[0]),abs(nrm[1])); nrm=(nrm[0]//g,nrm[1]//g)
    # outward normal for counterclockwise hull is (dy,-dx)
    edges.append((p,q,nrm))
def face(aw,bw):
    parts={}
    for (i,j),cf in Fp.terms():
        k=aw*i+bw*j; parts.setdefault(k,[]).append(cf*r**i*w**j)
    top=max(parts); return top, S.expand(sum(parts[top]))
def cube_defect(fp):
    fp=S.Poly(S.expand(fp),v); n=fp.degree()
    if n%3!=0: return ['degree not divisible by 3']
    lc=fp.LC()
    if not lc.is_number: return None
    m=n//3; cs=S.symbols(f'c0:{m}'); R=S.root(lc,3)*v**m+sum(c*v**k for c,k in zip(cs,range(m-1,-1,-1)))
    diff=S.Poly(S.expand(fp.as_expr()-R**3),v); sol={}
    for k in range(n-1,n-1-m,-1):
        c=cs[n-1-k]; eq=diff.coeff_monomial(v**k).subs(sol); sol[c]=S.solve(eq,c)[0]
    return [S.factor(S.expand(diff.coeff_monomial(v**k).subs(sol))) for k in range(0,n-m) if S.expand(diff.coeff_monomial(v**k).subs(sol))!=0]
for p,q,(aw,bw) in edges:
    D,top=face(aw,bw)
    # Lemma S applicability: top-weight Jacobian (m+n)D-aw-bw must exceed the weight of kappa*(r+w) = max(aw,bw)
    applies = 7*D-aw-bw > max(aw,bw)
    fp=S.expand(top.subs({r:S.Symbol('s')**aw, w:S.Symbol('s')**bw*v})).subs(S.Symbol('s'),1) if bw>=0 and aw>=0 else None
    print(f'edge {p}->{q} normal {(aw,bw)} D={D} applies={applies}')
    if fp is None:
        # negative weights: use Laurent substitution
        fp=S.expand(top.subs({r:S.Symbol('s')**aw, w:S.Symbol('s')**bw*v})).subs(S.Symbol('s'),1)
    print('   face:', S.factor(fp))
    if applies:
        print('   cube defect equations:', cube_defect(fp))
