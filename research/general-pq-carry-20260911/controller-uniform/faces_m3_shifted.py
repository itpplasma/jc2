import sympy as S, json, itertools, time
r,w,v=S.symbols('r w v')
a,b,d,e,f,g,h=S.symbols('a b d e f g h')
w0,w1,y0,y1,y2,u0,u1,u2,u3,z0,z1,z2,z3,x0,x1,x2,x3,v0,v1,v2,v3,v4,v5,lam2,eta=S.symbols('w0 w1 y0 y1 y2 u0 u1 u2 u3 z0 z1 z2 z3 x0 x1 x2 x3 v0 v1 v2 v3 v4 v5 lambda2 eta')
A2=a*r-1; A1=b*r**2+d*r+a; A0=e*r**3+f*r**2+g*r+h   # shifted coordinates w_old=w+r (the lanes' reduction frame)
A=-r*w**3+A2*w**2+A1*w+A0
W=w0+w1*r; Y=y0+y1*r+y2*r**2; U=u0+u1*r+u2*r**2+u3*r**3
Z=z0+z1*r+z2*r**2+z3*r**3; X=x0+x1*r+x2*r**2+x3*r**3; V=sum(S.Symbol(f'v{i}')*r**i for i in range(6))
K=r*Y-A2*W; L=r*X-A2*Z
B=r*W*w**2+K*w+U; C=r*Z*w**2+L*w+V
F=S.expand(A**3+A*B+C)
# --- descent check: weight -h slice phi_h(t) divisible by (1+t)^ceil(h/2) for h=1..9
Fp=S.Poly(F,r,w); t=S.Symbol('t'); ok_descent=True
for hh in range(1,10):
    phi=sum(cf*t**i for (i,j),cf in Fp.terms() if j-i==hh)
    q,rem=S.div(S.Poly(S.expand(phi),t),S.Poly((1+t)**((hh+1)//2),t))
    if not rem.is_zero: ok_descent=False; print('descent fails at weight',-hh, S.factor(rem.as_expr()))
print('(descent not re-imposed in shifted coordinates)')
# --- faces are cubes at many weights (Lemma S): collect coefficient equations
def face(P,aw,bw):
    parts={}
    for (i,j),cf in P.terms():
        k=aw*i+bw*j; parts.setdefault(k,[]).append(cf*r**i*w**j)
    top=max(parts); return top, S.expand(sum(parts[top]))
def cube_defect(fp):
    """fp: polynomial in v with leading term -v^9 (or similar); return equations for fp = (cube root)^3"""
    fp=S.Poly(S.expand(fp),v); n=fp.degree()
    if n%3!=0: return None
    lc=fp.LC(); root_lc=S.root(lc,3) if lc.is_number else None
    if root_lc is None: return None
    m=n//3; cs=S.symbols(f'c0:{m}')
    R=root_lc*v**m+sum(c*v**k for c,k in zip(cs,range(m-1,-1,-1)))
    diff=S.Poly(S.expand(fp.as_expr()-R**3),v)
    # solve top-down for cs from the top coefficients, then remaining coefficients are the defect equations
    sol={}
    for k in range(n-1,n-1-m,-1):
        eq=diff.coeff_monomial(v**k).subs(sol)
        c=cs[n-1-k]
        s_=S.solve(eq,c); sol[c]=s_[0]
    rest=[S.expand(diff.coeff_monomial(v**k).subs(sol)) for k in range(0,n-m)]
    return [x for x in rest if x!=0]
allEq=[]; report=[]
for aw,bw in [(1,1),(1,2),(2,1),(1,3),(3,1),(2,3),(3,2),(1,4),(4,1),(3,4),(4,3),(2,5),(5,2),(3,5),(5,3),(4,5),(5,4),(1,5),(5,1)]:
    D,top=face(Fp,aw,bw)
    if (3+4)*D-aw-bw<=max(aw,bw): continue   # Lemma S: top Jacobian weight above wt(kappa (r+w))
    fp=S.expand(top.subs({r:S.Symbol('s')**aw, w:S.Symbol('s')**bw*v})).subs(S.Symbol('s'),1)
    eqs=cube_defect(fp)
    vars_=sorted(set().union(*[x.free_symbols for x in eqs]) if eqs else set(), key=str)
    report.append((aw,bw,D,S.degree(fp,v),len(eqs) if eqs is not None else None, [str(x) for x in vars_]))
    if eqs: allEq+=eqs
for rep in report: print('  weight',rep[:2],'D',rep[2],'deg f',rep[3],'#cube-equations',rep[4],'vars',rep[5])
print('total face equations:', len(allEq))
# solve the face equations (they are typically triangular)
allEq=[S.factor(x) for x in allEq]
print('face equations (factored):')
for x in allEq: print('   ', x)
