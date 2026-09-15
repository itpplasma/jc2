#!/usr/bin/env python3
"""R8 fifth-band certificate and ten-generator support controls.

PREDICTIONS: the exact residual combination equals a unit*q_r**5 for
5*r>3*d, 3*r<=2*d, d>=10, at both leading roots. At 3*r=2*d it first
contains q_r**2*c**2; eliminate this with R_(2d), not by setting c=0.
The seven border rows alone admit q_(d-4)=s, other q,c=0 for d>=13.

Core adapted from connector-read check_r8_ten_generator_fitting.py,
blob ac69d1b44191094fd5f5fe1a60922d7555f4c9a2; upstream attribution retained.
New symbolic identities and controls: GPT-6 Astra Pro, continuation.
No network, repository imports, Q-Groebner basis, or low-parameter inversion.
Default tier <60 s; --extended adds finite-degree regression cases only.
"""
from itertools import product
import sympy as s
from sympy.polys.rings import ring
from sympy.polys.domains import QQ, GF
BASIS=((0,0,0),(1,0,0),(0,1,0),(0,0,1),(2,0,0),(1,1,0),(0,2,0),(1,0,1),(0,1,1),(2,0,1))
LEADS=((0,0,2),(3,0,0),(2,1,0),(1,2,0),(0,3,0),(1,1,1),(0,2,1))

def build(d,root=0,low=(),fixed=None,prime=0,oracle=True):
    if d<10: raise ValueError('Ten-generator theorem requires d>=10')
    fixed={} if fixed is None else fixed
    low=tuple(low)
    assert set(low).isdisjoint(fixed) and all(1<=i<=d-4 for i in low)
    if prime:
        D=GF(prime); roots=s.sqrt_mod(3*d,prime,all_roots=True)
        if len(roots)!=2: raise ValueError('Choose a split good prime')
        w=D(roots[root])
    elif s.sqrt(3*d).is_Integer:
        D=QQ; w=D((-1)**root*int(s.sqrt(3*d)))
    else:
        D=QQ.algebraic_field(s.sqrt(3*d)); w=D.from_sympy((-1)**root*s.sqrt(3*d))
    lam=(D(3)+2*w)/D(12-16*d)
    R,*X=ring(','.join(['q'+str(i) for i in low]+['u','v','c']),D)
    u,v,c=X[-3:]; z=R.zero
    Q=[R.one]+[z]*d
    for i,x in zip(low,X): Q[i]=x
    for i,x in fixed.items(): Q[i]=R(x)
    Q[d-3]=u; Q[d-2]=v; Q[d]=c
    def conv(a,b):
        ans=[z for _ in range(len(a)+len(b)-1)]
        for i,x in enumerate(a):
            if x:
                for j,y in enumerate(b):
                    if y: ans[i+j]+=x*y
        return ans
    def coef(a,j): return a[j] if 0<=j<len(a) else z
    def pc(a,b,j): return sum((a[i]*b[j-i] for i in range(max(0,j-len(b)+1),min(j+1,len(a)))),z)
    Q2=conv(Q,Q); Q3=conv(Q2,Q); Q4=conv(Q2,Q2)
    L=[R(lam)]; k=6-8*d; pivots=[]
    for r in range(1,2*d):
        H=(k+2*r)*pc(L,L,r)-3*pc(L,Q2,r)+3*c*pc(L,Q,r-d)+D(3)*Q4[r]/8-3*c*coef(Q3,r-d)/4
        pivot=D(2*k+4*r)*lam-3 if r<2*d-1 else D(k)*lam-D(3)/2
        assert pivot; pivots.append(pivot); L.append(-H/pivot)
    b=L[-1]; L.append(-c*c/4); mu1=-c*L[-3]/3; mu0=b*L[-3]/3
    LL=conv(L,L); LQ2=conv(L,Q2); LQ=conv(L,Q)
    E=[]
    for r in range(4*d+1):
        E.append((k+2*r)*coef(LL,r)-3*coef(LQ2,r)+3*c*coef(LQ,r-d)-2*b*coef(L,r-2*d+1)+D(3)*coef(Q4,r)/8-3*c*coef(Q3,r-d)/4+D(3)*b*coef(Q2,r-2*d+1)/2-3*mu1*coef(Q,r-3*d+2)+6*mu0*(r==4*d-3))
    assert all(not E[r] for r in list(range(2*d))+list(range(4*d-3,4*d+1)))
    if oracle:
        q=list(reversed(Q)); a=list(reversed(L))
        h=[x*c/4 for x in q]; h[1]-=b/6
        q2=conv(q,q)
        inner=[coef(a,j)-coef(q2,j)/4+coef(h,j) for j in range(2*d+1)]
        ii=conv(inner,inner); hh=conv(h,h); ad=conv(a,[z]+[i*a[i] for i in range(1,len(a))])
        direct=[6*coef(ii,j)-4*coef(ad,j)-6*coef(hh,j)+b*coef(q2,j-1)-3*mu1*coef(q,j-2)+6*mu0*(j==3) for j in range(4*d+1)]
        assert direct==list(reversed(E))
    return R,X,E,b,pivots

class Presentation:
    def __init__(self,d,root=0,low=(),fixed=None,prime=0):
        self.d=d; self.low=tuple(low); self.nl=len(low)
        self.R,self.X,self.E,self.b,self.pivots=build(d,root,low,fixed,prime)
        self.D=self.R.domain; self.z=self.R.zero; self.hw=(d-3,d-2,d)
        self.weights=tuple(sum(i*j for i,j in zip(a,self.hw)) for a in BASIS)
        self.pos={m:i for i,m in enumerate(BASIS)}; self.rules=[]
        self.ruleweights=(2*d,3*d-9,3*d-8,3*d-7,3*d-6,3*d-5,3*d-4)
        zeros=(0,)*self.nl
        for e,lm in zip(self.ruleweights,LEADS):
            g=self.E[e]
            if self.rules: g=self.normal(g,partial=True)
            coeff=g.get(zeros+lm,self.D.zero)
            assert coeff
            g=g/coeff
            tail=g-self.R.from_dict({zeros+lm:self.D.one})
            assert all(self.highkey(m[-3:])<self.highkey(lm) for m in tail)
            self.rules.append((lm,-tail))
        self.M=[]
        for j in range(3):
            self.M.append([self.vector(self.normal(self.monomial(m)*self.X[-3+j])) for m in BASIS])
        self.seeds=[]
        for i in range(3):
            for j in range(i+1,3):
                for col in range(10):
                    v=self.sub(self.mv(self.M[i],self.M[j][col]),self.mv(self.M[j],self.M[i][col]))
                    if any(v):self.seeds.append((f'C{i}{j}:{col}',self.hw[i]+self.hw[j]+self.weights[col],v))
        for e in range(2*d,4*d-3):
            v=self.vector(self.normal(self.E[e]))
            if any(v):self.seeds.append((f'R{e}',e,v))
    def highkey(self,m):return (sum(a*b for a,b in zip(m,self.hw)),m[1],m[0],m[2])
    def monomial(self,m):return self.R.from_dict({(0,)*self.nl+tuple(m):self.D.one})
    def normal(self,f,partial=False):
        f=f.copy(); out=self.z
        while f:
            mon=max(f,key=lambda m:(self.highkey(m[-3:]),m[:self.nl]))
            coeff=f.pop(mon); hm=mon[-3:]
            for lm,rhs in self.rules:
                if all(a>=b for a,b in zip(hm,lm)):
                    mult=mon[:self.nl]+tuple(a-b for a,b in zip(hm,lm))
                    f+=self.R.from_dict({mult:coeff})*rhs
                    break
            else:out+=self.R.from_dict({mon:coeff})
        if not partial:assert all(m[-3:] in self.pos for m in out)
        return out
    def vector(self,f):
        v=[self.z for _ in BASIS]
        for mon,coeff in f.items():v[self.pos[mon[-3:]]]+=self.R.from_dict({mon[:self.nl]+(0,0,0):coeff})
        return v
    def mv(self,M,v):return [sum((M[j][i]*v[j] for j in range(10)),self.z) for i in range(10)]
    def sub(self,a,b):return [x-y for x,y in zip(a,b)]
    def presentation_columns(self):
        for name,wt,v in self.seeds:
            wc=v
            for c in range(10):
                wv=wc
                for b in range(10):
                    wu=wv
                    for a in range(10):
                        if any(wu):yield (name,(a,b,c),wt+a*self.hw[0]+b*self.hw[1]+c*self.hw[2],wu)
                        wu=self.mv(self.M[0],wu)
                    wv=self.mv(self.M[1],wv)
                wc=self.mv(self.M[2],wc)

# Universal quartic-response cofactor: h(n,i)=alpha*i+beta+gamma/(P-i).
def multipliers(D,w,d,n):
    P=D(4*d)-2*w
    den=(D(-3*n)+8*w*w-12*w)*(D(3*n)+16*w*w-48*w+36)
    al=3*(D(-15*n)+16*w*w-36)/den
    be=3*(D(3*n*n-45*n-108)-56*n*w*w+D(114*n+216)*w+64*w**4-160*w**3)/den
    ga=-2*w*(2*w-3)*(D(18*n*n-27*n-324)+D(-144*n-864)*w*w+D(234*n+1080)*w+64*w**4+96*w**3)/(3*den)
    return lambda i:al*i+be+ga/(P-D(i))

def Hnormal(w,r):
    return (1404*r**3*w-1539*r**3-2232*r**2*w**2+5832*r**2*w-3726*r**2
      +1344*r*w**5-8256*r*w**4+21264*r*w**3-29052*r*w**2+21060*r*w-6399*r
      -256*w**7+1408*w**6-1984*w**5-3168*w**4+13824*w**3-18576*w**2+11664*w-2916)

def Hb(w):
    return (7056*w**9-75908*w**8+373710*w**7-1131954*w**6+2355777*w**5
      -3475980*w**4+3566025*w**3-2395710*w**2+937089*w-160056)

def Hboundary(w):
    return (2352*w**10-32424*w**9+216040*w**8-980592*w**7+3281346*w**6
      -7854732*w**5+12834531*w**4-13686246*w**3+8916399*w**2-3070548*w+354294)

def gamma_normal(w,r):
    return 6561*r**5*(2*w-3)*Hnormal(w,r)/(8*(3*r-4*w**2+6*w)**5
      *(3*r-2*w**2+3*w)**2*(15*r-8*w**2+12*w)*(15*r+16*w**2-48*w+36))

def gamma_b(w):
    return 9*(2*w**2-3)**5*Hb(w)/(2*w*(4*w**2-9*w+3)**2
      *(10*w**2-18*w+3)**5*(14*w**2-36*w+15)*(58*w**2-144*w+93))

def gamma_boundary(w):
    return 81*w**2*(w-1)*(2*w-3)*Hboundary(w)/(16*(w-3)*(4*w-9)**2
      *(5*w-9)**5*(7*w-18)*(29*w**2-72*w+54)*(3*w**3-8*w**2+9))

def symbolic_checks():
    w,n,r,i,j=s.symbols('w n r i j')
    U,V,T,W,eps=s.symbols('U V T W eps')
    d=w*w/3; K=6-8*d; P=4*d-2*w; lam=s.Rational(3,4)/(3-2*w)
    a=-s.Rational(3,2)*(w-1); beta=w*(2*w-3)**2/3
    delta=lambda t:(2*K+4*t)*lam-3
    ell=lambda t:-w/(P-t)
    M=-((K+2*(i+j))*ell(i)*ell(j)-3*lam-3*(ell(i)+ell(j))+s.Rational(9,4))/delta(i+j)
    assert s.cancel(M-a/(P-i-j)-beta/((P-i)*(P-j)))==0
    print('PASS symbolic quadratic-response resolvent factorization',flush=True)
    A1=-w*V; A2=a*T+beta*V**2
    D=lambda f:s.diff(f,U)*W+s.diff(f,V)*(P*V-U)+s.diff(f,T)*(P*T-U**2)
    Az=lam+eps*A1+eps**2*A2; Q=1+eps*U
    original=s.Poly(s.expand(K*Az**2+2*D(Az**2)-3*Az*Q**2+s.Rational(3,8)*Q**4),eps)
    E3=s.Poly(original.nth(3),U,V,T); E4=s.Poly(original.nth(4),U,V,T)
    def reduce(f):
        return s.Poly(s.expand(s.expand(f).subs({T**2:2*T*U**2/(2*P-n),
          T*V**2:(U**2*V**2+2*U*V*T)/(3*P-n),V**4:4*U*V**3/(4*P-n)},simultaneous=True)),U,V,T)
    WE3=0
    for (p,q,h),coef in E3.terms():
        WE3+=coef/(p+1)*(n-(q+h)*P)*U**(p+1)*V**q*T**h
        if q:WE3+=coef*q/(p+1)*U**(p+2)*V**(q-1)*T**h
        if h:WE3+=coef*h/(p+1)*U**(p+3)*V**q*T**(h-1)
    class Sym:
        def __call__(self,x):return s.sympify(x)
    hn=multipliers(Sym(),w,d,n)
    den=(-3*n+8*w*w-12*w)*(3*n+16*w*w-48*w+36)
    al=3*(-15*n+16*w*w-36)/den
    ga=-2*w*(2*w-3)*(18*n*n-144*n*w*w+234*n*w-27*n+64*w**4+96*w**3-864*w*w+1080*w-324)/(3*den)
    be=s.cancel(hn(0)-ga/P)
    target=reduce(E4.as_expr())
    cs=[reduce(WE3),reduce(U*E3.as_expr()),reduce(V*E3.as_expr())]
    mon=set(target.monoms()).union(*(set(f.monoms()) for f in cs))
    assert all(s.cancel(target.coeff_monomial(m)-sum(c*f.coeff_monomial(m) for c,f in zip((al,be,ga),cs)))==0 for m in mon)
    print('PASS symbolic all-index quartic/cubic cofactor identity',flush=True)
    l1=ell(r);l2=s.factor(M.subs({i:r,j:r}));C3=s.factor(2*(K+6*r)*l1*l2-3*l1-6*l2+s.Rational(3,2))
    l3=-C3/delta(3*r);h=hn(r).subs(n,5*r)
    R4=(K+8*r)*(2*l1*l3+l2*l2)-3*l2-6*l3+s.Rational(3,8)
    R5=l3*(2*(K+10*r)*l2-3)
    assert s.cancel(R5-h*R4-gamma_normal(w,r))==0
    l3=-C3/(K*lam-s.Rational(3,2))
    R4=(K+8*r)*(2*l1*l3+l2*l2)-3*l2-6*l3+s.Rational(3,8)+l3*(-2*l1+3)
    R5=l3*(2*(K+10*r)*l2-3)+l3*(-2*l2+s.Rational(3,2))
    assert s.cancel((R5-h*R4).subs(r,(2*d-1)/3)-gamma_b(w))==0
    print('PASS symbolic ordinary and b-resonant fifth scalar identities',flush=True)
    u,c,z=s.symbols('u c z');r0=2*d/3;q=z**3+u*z+c;A=lam*z**6
    def error(A):
        return s.Poly(s.expand(6*(A-q*q/4+c*q/4)**2-4*A*(d/3)*z*s.diff(A,z)-6*(c*q/4)**2),z,u,c)
    for degree,mm,wt in [(4,u,r0),(3,c,d),(2,u*u,2*r0),(1,u*c,r0+d)]:
        key=(6+degree,int(s.degree(mm,u)),int(s.degree(mm,c)))
        val=s.factor(-error(A).coeff_monomial(key)/delta(wt));A+=val*mm*z**degree
    A-=c*c/4;err=error(A)
    def ez(k):return sum(co*u**aa*c**bb for (kk,aa,bb),co in err.terms() if kk==k)
    h0=multipliers(Sym(),w,d,5*r0)
    F=s.Poly(s.expand(ez(2)-h0(r0)*u*ez(4)-h0(d)*c*ez(5)/2),u,c)
    E0=s.Poly(ez(6),u,c);eta=E0.coeff_monomial(c*c)
    kap=F.coeff_monomial(u*u*c*c)
    effective=F.coeff_monomial(u**5)-kap*E0.coeff_monomial(u**3)/eta
    assert s.cancel(effective-gamma_boundary(w))==0
    print('PASS symbolic 3r=2d boundary, retaining and eliminating c^2',flush=True)
    x,t=s.symbols('x t');ratio=(s.Rational(1,5)+s.Rational(2,9)*t)/(1+t)
    H=s.cancel(Hnormal(w,w*w*ratio)*(1+t)**3)
    for sign in (1,-1):
        co=s.Poly(H.subs(w,sign*(5+x)),x,t).coeffs()
        assert all(sign*cc>0 for cc in co)
        assert all(sign*cc>0 for cc in s.Poly(Hb(sign*(5+x)),x).coeffs())
        assert all(cc>0 for cc in s.Poly(Hboundary(sign*(5+x)),x).coeffs())
    print('PASS all-degree sign certificates at both real embeddings',flush=True)

def fifth_test(d,r,root):
    assert d>=10 and 5*r>3*d and 3*r<=2*d
    R,X,E,b,_=build(d,root,tuple(range(r,d-3)))
    D=R.domain; w=D.from_sympy((-1)**root*s.sqrt(3*d));weights=tuple(range(r,d-1))+(d,)
    h=multipliers(D,w,d,5*r);F=E[5*r]
    for ii,x in zip(weights,X):F-=h(ii)*x*E[5*r-ii]*(D.one/2 if ii==d else D.one)
    correction=D.zero
    if 3*r==2*d:
        ckey=(0,)*(len(X)-1)+(2,);key=(2,)+(0,)*(len(X)-2)+(2,)
        eta=E[2*d][ckey];correction=F.get(key,D.zero)/eta
        assert correction
        F-=correction*X[0]**2*E[2*d]
        predicted=gamma_boundary(w)
    elif 3*r==2*d-1:predicted=gamma_b(w)
    else:predicted=gamma_normal(w,r)
    assert F==predicted*X[0]**5 and predicted
    return dict(d=d,r=r,root=root,gamma=str(D.to_sympy(predicted)),
      boundary_row_correction=str(D.to_sympy(correction)),all_later_coordinates_retained=True)

def controls():
    for d in (10,11,12,13):
        for root in (0,1):
            A=Presentation(d,root)
            assert not A.seeds and len(A.weights)==10
    print('PASS d10..13 exact relative presentations on the high fiber, both roots',flush=True)
    for d in (13,14,17,22):
        for root in (0,1):
            A=Presentation(d,root,fixed={d-4:1});zeros=[(x,0) for x in A.X]
            assert all(not A.E[e].subs(zeros) for e in A.ruleweights)
            assert all(not M[j][0] for M in A.M for j in range(10))
            assert A.E[3*(d-4)].is_ground and A.E[3*(d-4)]
    print('PASS selected-seven-row positive-axis control; missing full row is a unit',flush=True)
    y,c=s.symbols('y c');q=y**3+c;A=-q*q/4
    assert s.expand(6*(A-q*q/4+c*q/4)**2-4*y*A*s.diff(A,y)-6*(c*q/4)**2)==0
    assert 338%66!=0
    x,z=s.symbols('x z');M=x*s.eye(10)
    assert M.det()==x**10 and s.expand(M.charpoly(z).as_expr()-(z-x)**10)==0
    print('PASS d3 exceptional axis, nonflat 66-to-338 control, scalar-norm control',flush=True)

def counterexample_scout():
    """Exact gcd exclusion of one ansatz; finite-field scout of a larger one."""
    from functools import reduce
    result=[]
    for root in (0,1):
        R,X,E,b,_=build(12,root,low=(6,));q6,u,v,c=X
        rows=[f.subs([(u,0),(v,0),(c,1)]).as_expr() for f in E[24:45]]
        polys=[s.Poly(f,s.Symbol('q6'),domain=s.QQ) for f in rows if f]
        assert reduce(s.gcd,polys).as_expr()==1
        result.append(dict(status='EXACT COMPUTATION',d=12,root=root,
          ansatz='q=y^12+a*y^6+1',univariate_gcd=1))
        R,X,E,b,_=build(12,root,low=(3,6),prime=30071);q3,q6,u,v,c=X
        rows=[f.subs([(v,0),(c,1)]).as_expr() for f in E[24:45]]
        G=s.groebner([f for f in rows if f],s.Symbol('q3'),s.Symbol('q6'),s.Symbol('u'),
          modulus=30071,order='grevlex')
        assert len(G.polys)==1 and G.polys[0].as_expr()==1
        result.append(dict(status='COMPUTATIONAL EVIDENCE ONLY',d=12,root=root,prime=30071,
          ansatz='q=y^12+a*y^9+b*y^6+e*y^3+1',modular_unit_ideal=True,
          characteristic_zero_conclusion=False))
    print('PASS source-stratum ansatz controls (modular result NOT lifted)',flush=True)
    return result

def main():
    import argparse,json,time
    parser=argparse.ArgumentParser();parser.add_argument('--extended',action='store_true');parser.add_argument('--out');parser.add_argument('--counterexample-scout',action='store_true')
    args=parser.parse_args();start=time.monotonic()
    symbolic_checks();controls()
    scouts=counterexample_scout() if args.counterexample_scout else []
    cases=[(11,7),(12,8),(13,8),(14,9),(18,11),(18,12)]
    if args.extended:cases += [(16,10),(17,11),(20,13),(24,15),(27,17),(30,19),(36,22)]
    data=[]
    for d,r in cases:
        for root in (0,1):
            data.append(fifth_test(d,r,root));print('PASS full-higher-coordinate fifth identity',d,r,root,flush=True)
    result=dict(status='AUTHOR PROOF: symbolic identities; EXACT COMPUTATION: listed regressions',
      uniform_origin_support='NOT PROVED',canonical_b_radical='NOT PROVED',
      seconds=time.monotonic()-start,cases=data,counterexample_scout=scouts)
    if args.out:
        with open(args.out,'w') as f:json.dump(result,f,indent=2);f.write('\n')
    print('PASS all checks; seconds',round(result['seconds'],3),flush=True)
if __name__=='__main__':main()
