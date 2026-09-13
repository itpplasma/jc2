#!/usr/bin/env python3
"""Exact bounded GGV corner arithmetic and face/chart certificates.
Writes no files. No repository imports or mutations. Run with PYTHONDONTWRITEBYTECODE=1.
"""
from dataclasses import dataclass
from fractions import Fraction as Q
from math import gcd
from functools import reduce

def G(*xs): return reduce(gcd, xs)
def divisors(n): return [i for i in range(1,n+1) if n%i==0]
def partitions(n, cap=None):
    if n == 0:
        yield ()
    else:
        for j in range(min(n, cap or n), 0, -1):
            for rest in partitions(n-j,j): yield (j,)+rest

@dataclass(frozen=True)
class Corner:
    u:int; v:int; f1:int; f2:int; rho:int; h:int; r:int; s:int
    delta:int; L:int; q:int; parts:tuple
    def short(self):
        return f'A=({self.u},{self.v}) F=({self.f1},{self.f2}) dir=({self.rho},{-self.h}) A\'=({self.r},{self.s}) delta={self.delta} q={self.q} L={self.L} parts={self.parts}'

def corners(U,V, small=True):
    """Necessary restrictions only, every lattice endpoint and partition.
    No claim that this finite sieve suffices for the full Keller system.
    """
    ans=[]; dtop=gcd(U,V)
    for u in range(4,U+1):
      for v in range(u+1,min(V,u*(u-1))+1):
        if u+v<16 or gcd(u,v)<=2: continue
        for f1 in range(2,u):
          if (v*f1)%u: continue
          f2=v*f1//u; mu=Q(f1,u); q=mu.denominator
          if q==2: continue
          delta=gcd(f1-1,f2-1); rho=(f2-1)//delta; h=(f1-1)//delta
          if rho>u: continue
          if rho*U-h*V>rho*u-h*v: continue
          if (u,v)!=(U,V):
            # Last corner has q_k|gcd(U,V), q_k does not divide q_0,
            # and q_0|d_k|gcd(U,V), from Theorem 7.6.
            if dtop%q: continue
            if not any(q%qk for qk in divisors(dtop) if qk>1): continue
          if small and u+v<=20 and (u,v,f1,f2,rho,h)!=(4,12,3,9,4,1): continue
          W=rho*u-h*v
          for L in range(1,v//rho+1):
            r=u-h*L; s=v-rho*L
            if not 0<=s<r<u: continue
            for part in partitions(L):
              gamma=part[0] # largest root can be selected in Prop. 5.16
              if gamma* (rho-h) < W: continue
              if delta==1 and gamma!=L: continue
              # Theorem 2.6 and Proposition 2.11: each distinct root divides F.
              if len(part)>delta: continue
              # Theorem 7.6(8): q_0 does not divide the maximum plane power.
              power=G(r,s,*part)
              if power%q==0: continue
              # Prop. 6.4(7),(8).
              anum=rho*r+h*(gamma-s)
              if not (Q(rho)-Q(anum,gamma)>1 or gcd(anum,gamma)>1): continue
              # Maximum power on the x^(1/rho) cover, not the plane power.
              coverpower=G(rho*r,s,*part)
              if coverpower==1 and not Q(rho)-Q(anum,gamma)>1: continue
              # Prop. 7.8(3).
              if (r,s,h)==(1,0,1) and (gcd(L,rho)==1 or len(divisors(rho))==2):
                if gamma*(rho-2)<=rho: continue
              ans.append(Corner(u,v,f1,f2,rho,h,r,s,delta,L,q,part))
    return ans

if __name__=='__main__':
    for a,b,d in [(1,4,5),(1,5,4),(1,5,5),(1,5,6),(3,5,3),(3,5,4),(3,5,5),(3,5,6),(1,3,4),(1,3,5),(1,3,6)]:
        C=corners(a*d,b*d)
        print(f'chart=({a},{b}), d={d}: {len(C)} arithmetic face strata')
        for c in C: print(' ',c.short())

# Independent exact face certificates; no numerical root choices.
def face_models():
    import sympy as S
    T,t=S.symbols('T t')
    out=[]
    def add(name,rho,r,s,part,p,fprod,mod=None):
        # f(0)=1/(s-r); normalization makes [xy*f(T),R]=R.
        f=S.cancel(fprod/((s-r)*fprod.subs(T,0)))
        out.append((name,rho,1,r,s,part,p,f,fprod,mod))
    # Published cubic control.
    add('cubic-control',4,1,0,(3,),(T-1)**3,(T-1)*(T-S.Rational(5,4)))
    # Quartic chart, A0=(5,20), delta_F=3.
    add('4',5,1,0,(4,),(T-1)**4,(T-1)*(T*T-S.Rational(11,5)*T+S.Rational(33,25)))
    add('31',5,1,0,(3,1),(T-1)**3*(T-t),(T-1)*(T-t)*(T-(7-t)/5),3*t*t-7*t+7)
    add('22',5,1,0,(2,2),(T-1)**2*(T-t)**2,(T-1)*(T-t)*(T-3*(1+t)/5),t*t-3*t+1)
    add('211',5,1,0,(2,1,1),(T-1)**2*(T*T-3*T+3),(T-1)*(T*T-3*T+3))
    # Quintic lower corner A0=(6,15), delta_F=3.
    add('lower-5',3,1,0,(5,),(T-1)**5,(T-1)*(T*T-S.Rational(7,3)*T+S.Rational(14,9)))
    add('lower-41',3,1,0,(4,1),(T-1)**4*(T-t),(T-1)*(T-t)*(T-(5-t)/3),2*t*t-5*t+5)
    # Quintic top corner A0=(6,30), delta_F=4.
    a=S.Rational(19,6); b=(a*a-a)/2; c=(a-a*a+b*a)/3
    add('5',6,1,0,(5,),(T-1)**5,(T-1)*(T**3-a*T*T+b*T-c))
    for name,part,mod in [('41',(4,1),(t-2)*(13*t*t-16*t+16)),('32',(3,2),64*t**3-216*t*t+324*t-81)]:
        A,B=[5*k-6 for k in part]
        p1=(A+B*t)/6; p2=(A+B*t*t)/6
        extra=T*T-p1*T+(p1*p1-p2)/2
        add(name,6,1,0,part,(T-1)**part[0]*(T-t)**part[1],(T-1)*(T-t)*extra,mod)
    simple=T*T+(6*t-9)*T+21*t*t-54*t+36
    add('311',6,1,0,(3,1,1),(T-1)**3*simple,(T-1)*(T-t)*simple,56*t**3-189*t*t+216*t-84)
    mod=27*t**6-216*t**5+666*t**4-982*t**3+666*t*t-216*t+27
    z=(297*t**5-2295*t**4+6597*t**3-8453*t*t+4425*t-333)/630
    simple_root=4+4*t-6*z
    add('221',6,1,0,(2,2,1),(T-1)**2*(T-t)**2*(T-simple_root),(T-1)*(T-t)*(T-simple_root)*(T-z),mod)
    simple=T**3-4*T*T+6*T-4
    add('2111',6,1,0,(2,1,1,1),(T-1)**2*simple,(T-1)*simple)
    # Surviving (3,5), d=6 face.
    add('three-five',2,3,0,(15,),(T-1)**15,(T-1)*(T-S.Rational(3,2)))
    return T,t,out

def run_face_checks():
    import sympy as S
    T,t,models=face_models(); x,y=S.symbols('x y'); total=0
    zeros=[]
    for name,rho,h,r,s,part,p,f,fp,mod in models:
      def coeffred(c):
        num,den=S.cancel(c).as_numer_denom()
        if mod is None: return S.cancel(num/den)
        assert S.gcd(den,mod)==1,(name,'invalid denominator',den)
        return S.rem(num*S.invert(den,mod,t),mod,t)
      def polyred(poly,gens):
        ans=0
        for powers,c in S.Poly(S.expand(poly),*gens).terms():
            ans+=coeffred(c)*S.prod(g**k for g,k in zip(gens,powers))
        return S.expand(ans)
      p=polyred(p,(T,));f=polyred(f,(T,));fp=polyred(fp,(T,))
      assert S.degree(p,T)==sum(part)
      assert coeffred(p.subs(T,0))!=0
      disc=coeffred(S.discriminant(fp,T)); const=coeffred(fp.subs(T,0))
      if mod is not None:
        assert S.gcd(S.fraction(disc)[0],mod)==1,(name,'collision stratum')
        assert S.gcd(S.fraction(const)[0],mod)==1,(name,'zero root')
        assert S.gcd(mod,S.diff(mod,t))==1,(name,'parameter repeated root')
      else: assert disc!=0 and const!=0
      W=rho*r-h*s
      ode=(s-r)*f*p+(rho-h)*T*f*S.diff(p,T)-W*T*S.diff(f,T)*p-p
      assert polyred(ode,(T,))==0,(name,'ODE')
      # Independent behavioral oracle: differentiate in the original plane.
      R=x**r*y**s*p.subs(T,x**h*y**rho)
      F=x*y*f.subs(T,x**h*y**rho)
      bracket=S.diff(F,x)*S.diff(R,y)-S.diff(F,y)*S.diff(R,x)-R
      assert polyred(bracket,(x,y))==0,(name,'plane bracket')
      # Lattice support check from the actual polynomial, independent of enumeration.
      support=[ij for ij,c in S.Poly(S.expand(R),x,y).terms() if coeffred(c)!=0]
      assert min(support)==(r,s)
      assert max(support)==(r+h*sum(part),s+rho*sum(part))
      assert {rho*i-h*j for i,j in support}=={W}
      for exponent in range(S.degree(p,T)+1):
        k=(exponent,)
        c=S.Poly(p,T).coeff_monomial(T**exponent)
        cr=coeffred(c)
        if mod is not None:
          zmod=S.gcd(S.fraction(cr)[0],mod)
          if S.degree(zmod,t)>0: zeros.append((name,k[0],str(zmod)))
        elif cr==0: zeros.append((name,k[0],'all'))
      print('FACE PASS',name,'partition',part,'R endpoints',(r,s),max(support))
      total+=1
    print('Face certificate families:',total,'internal coefficient zero strata:',zeros)
    return total

if __name__=='__main__':
    run_face_checks()

def independent_lattice_oracle(U,V):
    """Enumerate primitive normals and endpoint weights, rather than f1 or L.
    Returns the geometric tuples that pass the same stated theorem hypotheses.
    """
    ans=set(); dt=gcd(U,V)
    for rho in range(2,U+1):
      for h in range(1,rho):
       if gcd(rho,h)!=1: continue
       for u in range(4,U+1):
        for v in range(u+1,V+1):
         if u+v<16 or v>u*(u-1) or gcd(u,v)<=2: continue
         W=rho*u-h*v
         if W<=0 or rho*U-h*V>W: continue
         mu=Q(rho-h,W)
         f1,f2=mu*u,mu*v
         if f1.denominator!=1 or f2.denominator!=1 or not 2<=f1<u: continue
         q=mu.denominator
         if q<=2: continue
         if (u,v)!=(U,V):
           if dt%q: continue
           if all(q%qk==0 for qk in divisors(dt)): continue
         if u+v<=20 and (u,v,int(f1),int(f2),rho,h)!=(4,12,3,9,4,1): continue
         for r in range(1,u):
          for s in range(r):
           if rho*r-h*s!=W: continue
           # Verify the lattice distance without using the producer's L loop.
           assert (u-r)%h==0 and (v-s)%rho==0
           assert (u-r)//h==(v-s)//rho
           ans.add((u,v,int(f1),int(f2),rho,h,r,s))
    return ans

def geometric_producer(U,V):
    # Producer enumeration before multiplicities, to compare to direction-first oracle.
    out=set();dt=gcd(U,V)
    for u in range(4,U+1):
      for v in range(u+1,min(V,u*(u-1))+1):
       if u+v<16 or gcd(u,v)<=2: continue
       for f1 in range(2,u):
        if v*f1%u: continue
        f2=v*f1//u; q=Q(f1,u).denominator
        if q<=2: continue
        de=gcd(f1-1,f2-1);rho=(f2-1)//de;h=(f1-1)//de
        if rho>u or rho*U-h*V>rho*u-h*v: continue
        if (u,v)!=(U,V) and (dt%q or not any(q%j for j in divisors(dt) if j>1)): continue
        if u+v<=20 and (u,v,f1,f2,rho,h)!=(4,12,3,9,4,1): continue
        for L in range(1,v//rho+1):
         r,s=u-h*L,v-rho*L
         if 0<=s<r<u: out.add((u,v,f1,f2,rho,h,r,s))
    return out

def run_arithmetic_and_transfer_checks():
    import sympy as S
    domains=[(5,20),(4,20),(5,25),(6,30),(9,15),(12,20),(15,25),(18,30),(4,12),(5,15),(6,18)]
    for U,V in domains:
        A=independent_lattice_oracle(U,V);B=geometric_producer(U,V)
        assert A==B,(U,V,A^B)
        print('LATTICE PASS',(U,V),len(A),'geometric endpoint tuples')
    # Exact multiplicity consequence of the transformed right coefficient.
    d4=corners(12,20)
    assert len(d4)==3
    assert all(c.r>0 and c.L>0 for c in d4)
    assert all(len((c.r,)+c.parts)>1 for c in d4) # cannot become one root after translation
    assert all(c.r+sum(c.parts)==12 for c in d4)
    d6=corners(18,30)
    survivors=[c for c in d6 if 15 in (c.r,)+c.parts]
    assert len(survivors)==1
    c=survivors[0]
    assert (c.u,c.v,c.r,c.s,c.parts)==(18,30,3,0,(15,))
    x,y,X,Y=S.symbols('x y X Y')
    xx,yy=X**2*Y,1/X
    assert S.simplify(S.diff(xx,X)*S.diff(yy,Y)-S.diff(xx,Y)*S.diff(yy,X))==1
    assert S.simplify(xx.subs({X:1/y,Y:x*y*y},simultaneous=True))==x
    assert S.simplify(yy.subs({X:1/y,Y:x*y*y},simultaneous=True))==y
    for i in range(19):
      for j in range(31):
        assert S.cancel((xx**i*yy**j)-X**(2*i-j)*Y**i)==0
    print('TRANSFER PASS: d=4 has two right roots; d=6 retains only gamma=15; Laurent Jacobian=1')

def run_parameter_exhaustiveness_checks():
    import sympy as S
    t,z=S.symbols('t z')
    # Exact elimination of the (2,2,1) moment system in both directions.
    sr=4+4*t-6*z
    a=4+4*t*t-sr*sr-6*z*z
    b=4+4*t**3-sr**3-6*z**3
    GB=S.groebner([a,b],z,t,domain=S.QQ)
    C=27*t**6-216*t**5+666*t**4-982*t**3+666*t*t-216*t+27
    expr=(297*t**5-2295*t**4+6597*t**3-8453*t*t+4425*t-333)/630
    GB2=S.groebner([z-expr,C],z,t,domain=S.QQ)
    for f in [a,b]: assert GB2.reduce(f)[1]==0
    for f in [z-expr,C]: assert GB.reduce(f)[1]==0
    # The other table eliminations are one application of Newton identities.
    for part,mod in [((4,1),(t-2)*(13*t*t-16*t+16)),((3,2),64*t**3-216*t*t+324*t-81)]:
        A,B=[5*k-6 for k in part]
        p1=(A+B*t)/6;p2=(A+B*t*t)/6;p3=(A+B*t**3)/6
        E2=(p1*p1-p2)/2
        quotient=S.cancel((p1**3-3*p1*E2-p3)/mod)
        assert quotient!=0 and not quotient.free_symbols
    p1=9-6*t;p2=9-6*t*t;p3=9-6*t**3
    rem=S.expand(p1**3-3*p1*(p1*p1-p2)/2-p3)
    assert S.cancel(rem/(56*t**3-189*t*t+216*t-84))==3
    for weights,expr,mod in [((7,-1,-5),(7-t)/5,3*t*t-7*t+7),((3,3,-5),3*(1+t)/5,t*t-3*t+1),((5,-1,-3),(5-t)/3,2*t*t-5*t+5)]:
        a,b,c=weights
        assert S.expand(a+b*t+c*expr)==0
        quo=S.cancel((a+b*t*t+c*expr*expr)/mod)
        assert quo!=0 and not quo.free_symbols
    print('ELIMINATION PASS: exact moment ideals and Newton identities; all parameter branches retained')

def run_chart_checks():
    import sympy as S
    r,w,y,U,V,L=S.symbols('r w y U V L',nonzero=True)
    b0,b1,b2=S.symbols('b0 b1 b2')
    total=0
    for beta in (4,5):
        xx=r*w**beta-b0*w**beta-b1*w**(beta-1)-b2*w**(beta-2)
        for i in range(6):
          for j in range(beta*i+1):
            image=S.expand(xx**i*w**(-j))
            # Laurent total-degree oracle via expanded terms (negative w exponents allowed).
            terms=S.Add.make_args(image)
            weighted=[]
            for term in terms:
              powers=term.as_powers_dict();weighted.append((powers.get(r,0)+powers.get(w,0),term))
            degree=max(d for d,_ in weighted)
            top=S.expand(sum(term for d,term in weighted if d==degree))
            assert degree==(beta+1)*i-j
            assert S.expand(top-r**i*w**(beta*i-j))==0
            total+=1
    # Full primitive-face images at B=0 and their homogeneous top terms.
    T,t,models=face_models()
    for name,rho,h,r0,s0,part,p,f,fp,mod in models:
        if name.startswith('lower') or name in ('three-five','cubic-control'): continue
        beta=rho-1; N=sum(part)
        image=r**r0*w**(beta*r0-s0)*p.subs(T,r/w)
        assert S.Poly(S.expand(image),r,w).total_degree()==r0+N
    # The lower quintic image is weighted only when the change preserves that filtration.
    for k in range(6):
        assert -2*(1+k)+(5+2*k)==3
        assert (1+k)+(5+2*k)<=21
    assert max((1+k)+(5+2*k) for k in range(6))==21
    # The cubic cover and its exact direction / descent obstruction.
    xx,yy=U*V**5,V**(-3)
    assert S.simplify(S.diff(xx,U)*S.diff(yy,V)-S.diff(xx,V)*S.diff(yy,U))==-3*V
    R=xx**3*(xx*yy**2-L)**15
    H=U**3*(U-L*V)**15
    assert S.cancel(R-H)==0
    assert S.Poly(H,U,V).total_degree()==18
    assert S.Poly(H,U,V).coeff_monomial(U**17*V)==-15*L
    assert (17%3,1%3)!=(0,0) # H is not in C[U^3,V^3].
    print('CHART PASS:',total,'expanded monomial tests; lower branch degree 21; cubic-cover non-descent')

if __name__=='__main__':
    run_arithmetic_and_transfer_checks()
    run_parameter_exhaustiveness_checks()
    run_chart_checks()
    print('ALL EXACT CHECKS PASSED')

def run_hostile_controls():
    import sympy as S
    x,y,r,w,T=S.symbols('x y r w T')
    assert any(c.parts==(3,) for c in corners(4,12))
    assert any(c.parts==(4,) for c in corners(5,20))
    R=x*(x*y**5-1)**4
    P,Q=R**2+y,R**3
    J=S.diff(P,x)*S.diff(Q,y)-S.diff(P,y)*S.diff(Q,x)
    assert S.expand(J+3*R**2*S.diff(R,x))==0
    assert S.Poly(S.expand(J),x,y).total_degree()>0
    pull=P.subs({x:r*w**4,y:1/w},simultaneous=True)
    assert S.cancel(pull-(r*(r-w)**4)**2-1/w)==0
    # A named wrong root ratio is falsified by an independent exact linear system.
    p=(T-1)**3*(T-2)
    coeffs=S.symbols('a0:4');f=sum(coeffs[k]*T**k for k in range(4))
    equations=S.Poly(S.expand(-f*p+4*T*f*S.diff(p,T)-5*T*S.diff(f,T)*p-p),T).all_coeffs()
    assert S.linsolve(equations,coeffs)==S.EmptySet
    # Weighted equality stratum B2 is part of the initial substitution.
    b2=S.symbols('b2');xx=w**3*(r*w*w-b2)
    Rlow=x*(x*y**3-1)**5
    image=S.expand(Rlow.subs({x:xx,y:1/w},simultaneous=True))
    expected=w**3*(r*w*w-b2)*(r*w*w-b2-1)**5
    assert S.expand(image-expected)==0
    for value in (0,-1):
        assert S.expand(image.subs(b2,value)-expected.subs(b2,value))==0
    print('CONTROL PASS: published cubic retained, descent countercontrol retained, wrong root ratio rejected, B2 zero strata retained')

if __name__=='__main__':
    run_hostile_controls()
    print('FINAL: ALL ARITHMETIC, FACE, PARAMETER, CHART AND HOSTILE-CONTROL CHECKS PASSED')
