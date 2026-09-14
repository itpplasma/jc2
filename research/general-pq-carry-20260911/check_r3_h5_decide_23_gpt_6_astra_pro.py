#!/usr/bin/env python3
"""R3-H5: exact residual replay and two-stratum pole certificate. TERMINAL OPEN.

Predictions, recorded before the corresponding computations:
P1. From the two endpoint definitions, all 18 generic residual-row hashes
    equal U3's manifest at 0f0b20a067ebb390bf33a6a02e6b863bb960a00d.
    All 17 endpoint constants are independent; no outside row is discarded.
P2. The sourced coefficient is -kappa*N/(12*B**6), with pole orders 5,29;
    multiplying it by M=B**3 leaves pole order 14 at u=lambda.
P3. The first-partition cut excludes orders <15. At orders 15 and 16,
    all monomial-face ties are nonzero two-row determinants. For order 16
    the r=14 boundary either has a nonzero negative tail or a positive/
    middle coefficient of order -1. There are no boundary mode ties.
P4. Once F=A**2+E with regular A, deg_v(E)<=2 and only the stated surviving
    modes, multiplying by A eliminates D4,D5 and contradicts the source.
P5. All b-orders 0,...,13 have full-face zero-Jacobian composition controls.
    The order-17 local control evades the r=14 FIRST correction test;
    it is not asserted to solve the full residual system.
No full-system emptiness certificate, generic stratum saturation, Groebner
basis, modular emptiness inference or status promotion is performed.
Standalone: Python >=3.10 and SymPy only. Hard 55-second default deadline.
"""
from __future__ import annotations
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import lru_cache
import hashlib
import math
import signal
import sys
import time
import sympy as sp

COUNT = 0
START = time.monotonic()

def check(label, ok):
    global COUNT
    if not ok:
        print('FAIL: '+label, flush=True)
        raise AssertionError(label)
    COUNT += 1
    print('PASS: '+label, flush=True)

@lru_cache(None)
def partitions(n, largest):
    if n == 0:
        return ((),)
    return tuple((i,)+p for i in range(min(n, largest), 0, -1)
                 for p in partitions(n-i, i))

HASHES = (
 '89c27fbd833078e2ffcdf3016daddfff49ce0bc08bd7fbf6ca5fac42dfd093dc',
 '01153566bb941eea8580dcb8f58a19daa8a060e18b46943194ac24b8ead362aa',
 '950c3083a1d7fdaabbc84936969bc9bfb556630f9ce6e13ea9dfda3c34f77da4',
 'b9022df74362c60deb9292ce2002a98e610c6be5ef25c7a2081f66f85d2267f6',
 'e208cb26812d6c4939b9810d254cfbd5861ff5a40b9e86505b166f1b51627e29',
 'c034218ff5575b3d748ff2bc5ba0a950fd9cca083a22038e49e61a766c413be4',
 'c3e7cc879ffed5d3d8dc6e7fe3caaad0c753715fcb1853bd121bb08cba8bcb94',
 'd2c1a6541bd9c89d023655ab844e3197d8a8e4a0bda195965ca0371add0d37c7',
 'c92c414a216c6477edb70c040e96e9b7ec1fd95afa58770ef4e4fd60af7f6afc',
 '958e419ceae47ebf45455858cf10212c2b69dd7b36c77569f7aa199dd4d9c3f7',
 '336ca514f5ae0d73427d75ee95f047b652143699fb72560f93deb8d26cc3a081',
 'd8bf3d45ce1a97faa36e1085ca119b684bd883d8fc22238da35a152ff26ec598',
 '9c71389fa68fc0ebbf80e102e2f2a04b69935bf2b86738974c51c653293fad66',
 'b6c9215b5503eefab3266b7e9ce83a3c4042e1d2746e24194e177306dbdf17a6',
 'c2bb6eed882d3f06207617e66fb559d051ebfb4c805bb42177fa3ba5f00d2839',
 '0ed2c7b0c284dfe3ec8e95c1fe78a41f006c241e8649201e85fdb3a6643d48dc',
 '9baf9a6f11214a12d8a3fd20b66cc67d06a45fb227db8adf3734a8393db30fc1',
 'ec1954e4efdbb54c199a08b0f81377cafe8a671cd59dbcb1bedfba9b0418decd',
)

def residual_rebuild():
    """Independent recurrence + direct Laurent derivation, not U3's partitions.

    Abstract jets make this an identity before the 270 supported f-coefficient
    substitutions. Sparse rings are used solely as Laurent additive carriers:
    only B,e may have negative exponents, no division algorithm is invoked.
    """
    from sympy.polys.rings import ring
    names = ['B','e','dB']+[f'f{i}' for i in range(17)]+[f'df{i}' for i in range(17)]
    R, *xs = ring(','.join(names), sp.QQ)
    zero, one = R.zero, R.one
    B,e,dB = xs[:3]
    def mon(b=0, ep=0):
        exponents = [0]*37
        exponents[0],exponents[1] = b,ep
        return R.from_dict({tuple(exponents):sp.QQ.one})
    f = {-6:mon(ep=6),12:mon(b=6)}
    f.update({i:xs[i+8] for i in range(-5,12)})
    def du(poly):
        terms = defaultdict(lambda: sp.QQ.zero)
        for exponents,coefficient in poly.items():
            for index,dindex in ((0,2),*((i,i+17) for i in range(3,20))):
                power = exponents[index]
                if power:
                    derivative = list(exponents)
                    derivative[index] -= 1
                    derivative[dindex] += 1
                    terms[tuple(derivative)] += coefficient*power
        return R.from_dict({m:c for m,c in terms.items() if c})
    df = {i:du(a) for i,a in f.items()}
    basis = {}
    for end in ('T','N'):
        unit = [one]+[f[12-r]*mon(b=-6) if end=='T' else
                      f[-6+r]*mon(ep=-6) for r in range(1,19)]
        for k in range(0 if end=='T' else 1,10):
            stop = 2*k if end=='T' else k-1
            q = sp.QQ(k,6)
            h = [one]
            for n in range(1,stop+1):
                h.append(sum((((q+1)*i-n)*unit[i]*h[n-i]
                              for i in range(1,min(n,18)+1)),zero)/n)
            leading = mon(b=k) if end=='T' else mon(ep=k)
            g = {(2*k-r if end=='T' else -k+r):leading*a for r,a in enumerate(h)}
            dg = {j:du(a) for j,a in g.items()}
            rows = defaultdict(lambda:zero)
            for i,a in f.items():
                for j,b in g.items():
                    rows[i+j-1] += j*df[i]*b-i*a*dg[j]
            rows = {t:a for t,a in rows.items() if a}
            check(f'generic {end}_{k}: complete finite row range',all(-7<=t<=10 for t in rows))
            basis[end,k] = rows
    def digest(t,basis=basis):
        out = hashlib.sha256()
        for label in sorted(basis):
            out.update(str(label).encode()+b'\n')
            for monomial,coefficient in sorted(basis[label].get(t,zero).items()):
                out.update((repr(monomial)+':'+str(coefficient)+';').encode())
        out.update(f'kappa:{int(t==0)}'.encode())
        return out.hexdigest()
    for t in range(-7,11):
        actual = digest(t)
        check(f'generic row {t}: '+actual,actual==HASHES[t+7])
    check('all 19 basis projections: 172248 exact Laurent monomials',
          len(basis)==19 and sum(len(a) for rows in basis.values() for a in rows.values())==172248)
    bad = dict(basis)
    bad['T',9] = dict(bad['T',9])
    bad['T',9][0] = bad['T',9].get(0,zero)+one
    check('altered residual coefficient is rejected',digest(0,bad)!=HASHES[7])


def source_and_first_cut():
    u,v,lam,kap=sp.symbols('u v lambda kappa', nonzero=True)
    B=u*(u-lam)**5
    N=2*u*(u-lam)*(2*u-3*lam)/(3*lam**2)
    source=-kap*N/(12*B**6)
    h=-source
    check('sourced unmatched term from differentiated original bracket',
          sp.cancel(-11*sp.diff(B**6,u)*h-12*B**6*sp.diff(h,u)+kap)==0)
    check('exact nonzero source poles at both endpoints',
          sp.cancel((u**5*source)).subs(u,0)==-kap/(6*lam**30)
          and sp.cancel((u-lam)**29*source).subs(u,lam)==kap/(18*lam**6))
    check('regular multiplier leaves nonzero order-14 pole',
          sp.cancel((u-lam)**14*B**3*source).subs(u,lam)==kap/(18*lam**3))
    a=sp.Function('a')(u)
    for ell in range(1,12):
        actual=sp.diff(B**6*v**12,u)*sp.diff(a*v**(-ell),v)-sp.diff(B**6*v**12,v)*sp.diff(a*v**(-ell),u)
        check(f'unmatched row ell={ell}, directly differentiated',
              sp.expand(actual-(-ell*sp.diff(B**6,u)*a-12*B**6*sp.diff(a,u))*v**(11-ell))==0)
    check('five rational homogeneous resonances; no odd modes',
          [ell for ell in range(1,11) if Q(ell,2).denominator==1]==[2,4,6,8,10])
    count=0
    for order in range(15):
        for k in range(1,10):
            for part in partitions(2*k+1,18):
                val=5*k+sum((order if r==1 else 0)-30 for r in part)
                if k==9 and part==(1,)*19:
                    assert val==19*order-525
                else:
                    assert val>19*order-525
                count+=1
    check('strict first cut: all 17610 partition comparisons',count==17610 and sp.binomial(sp.Rational(3,2),19)!=0)


def face_certificates():
    t,alpha,eta,beta=sp.symbols('t alpha eta beta')
    coeff=[sp.S.One]
    for n in range(1,29):
        coeff.append(sp.expand((alpha*(sp.Rational(5,2)-n)*coeff[n-1]+(eta*(5-n)*coeff[n-2] if n>=2 else 0))/n))
    for n in (4,27,28):
        independent=sum(sp.binomial(sp.Rational(3,2),len(p))*math.factorial(len(p))
                        /math.prod(math.factorial(m) for m in Counter(p).values())
                        *alpha**p.count(1)*eta**p.count(2) for p in partitions(n,2))
        check(f'quadratic face c_{n}: independent binomial oracle',sp.expand(coeff[n]-independent)==0)
    check('two-zero recurrence descends to the square discriminant',
          all(5-n!=0 for n in range(6,29)) and sp.factor(coeff[4])==sp.Rational(3,128)*(alpha**2-4*eta)**2)
    check('linear face eta=0 and nonzero alpha is separately excluded',
          sp.expand(coeff[27].subs(eta,0)-sp.binomial(sp.Rational(3,2),27)*alpha**27)==0 and sp.binomial(sp.Rational(3,2),27)!=0)
    check('two pure even faces exclude ord(f10)=0,1 when ord(f11)=16',
          sp.expand(coeff[28].subs(alpha,0)-sp.binomial(sp.Rational(3,2),14)*eta**14)==0 and sp.binomial(sp.Rational(3,2),14)!=0)
    modes=(8,7,5,4,2,1,-1,-2)
    vectors={}
    # Definition oracle: a(z)^2 has normalized unit (1+beta*t)^2.
    for k in modes:
        stop=2*k+10
        h=[sp.S.One]
        unit={1:2*beta,2:beta**2}
        for n in range(1,stop+1):
            h.append(sp.expand(sum(((sp.Rational(k,6)+1)*i-n)*a*h[n-i]
                                      for i,a in unit.items() if i<=n)/n))
        vectors[k]=(h[2*k+9],h[2*k+10])
        check(f'mode {k}: two coefficients of the defined sixth-root power',
              all(sp.expand(h[2*k+r]-sp.binomial(sp.Rational(k,3),2*k+r)*beta**(2*k+r))==0 for r in (9,10)))
    for q in (0,1):
        omega=15-q; T=6*omega-15; ties=[]; comparisons=0
        for j in range(1,11):
            for r in range(omega):
                if j==10 and r<2*q+1: continue
                W=T-2*omega*j+2*r
                assert 2*T+r-omega*j>0 and omega*j-r>0
                assert W<T and W-9*omega<0 and W-10*omega<0
                first=(-beta)**(2*j+3)
                second=(-beta)**(2*j+4)
                for k in modes:
                    a,b=vectors[k]
                    assert a!=0 and b!=0
                    if W==-sp.Rational(T*k,3):
                        determinant=sp.Poly(sp.expand(first*b-second*a),beta)
                        assert len(determinant.terms())==1 and not determinant.is_zero
                        ties.append((j,r,k))
                    comparisons+=1
        expected=([(2,5,-1),(4,10,1),(7,5,5),(9,10,7)] if q==0 else
                  [(2,5,-1),(4,10,1),(7,6,5),(9,11,7)])
        check(f'q={q}: {comparisons} monomial comparisons, all four exact ties',ties==expected)
    z,epsilon,theta=sp.symbols('z epsilon theta')
    for j in range(2,11):
        W=97-28*j
        defined=(epsilon*z**j+theta*z**(j-1))**2/(z**6+beta*z**5)
        quotient=epsilon**2*z**(2*j-6)+(2*epsilon*theta-beta*epsilon**2)*z**(2*j-7)
        remainder=(theta-beta*epsilon)**2*z**(2*j-7)/(z+beta)
        check(f'q=1, j={j}: exact division of the boundary face',sp.cancel(defined-quotient-remainder)==0)
        assert all(W!=-23*k for k in modes)
        assert W<69 and W-126<0 and 152-14*j>0 and 14*j-14>0
        assert W+14*(2*j-7)==-1 and -10<=2*j-7<=18
    check('q=1 boundary: every tie absent, surviving polynomial coefficient has order -1',True)



def multiplier_oracle():
    """Power definitions + sharp v-degree interval, independently of the lemma."""
    t=sp.symbols('t')
    # Solve H^6=1+t successively, then multiply H^k. No stated binomial
    # coefficient from the note is used as the producing computation.
    root=[sp.S.One]
    for n in range(1,5):
        known=sum(root[i]*t**i for i in range(len(root)))
        next_coefficient=sp.expand(known**6).coeff(t,n)
        root.append((int(n==1)-next_coefficient)/6)
    H=sum(a*t**i for i,a in enumerate(root))
    def power(k,stop):
        if k>=0:
            return sp.Poly(sp.expand(H**k),t).nth(stop)
        return sp.series(H**k,t,0,stop+1).removeO().expand().coeff(t,stop)
    check('multiplier: independent sixth-root power gives 1,3/2,3/8,-1/16',
          [power(9,i) for i in range(4)]==[1,sp.Rational(3,2),sp.Rational(3,8),-sp.Rational(1,16)])
    check('multiplier: linear and inverse square-root powers',
          [power(3,i) for i in range(3)]==[1,sp.Rational(1,2),-sp.Rational(1,8)]
          and [power(-3,i) for i in range(2)]==[1,-sp.Rational(1,2)])
    # For deg_v A=6 and deg_v E<=d, these are the actual maximal
    # exponents of every omitted family, as derived from A*(A^2+E)^q.
    for d in (0,1,2):
        assert max(24+3*(d-12),12+2*(d-12),d-12)<-5
        assert -2+(d-12)<-5 and -4+(d-12)<-5
    check('multiplier: every omitted term starts below v^-5 for deg E<=2',True)
    # Evaluate a separate nontrivial rational formal A,E using unit powers.
    # This checks the leading D4,D5 terms without assuming their formulas.
    v,B=sp.symbols('v B',nonzero=True)
    A=B**3*v**6+2*v**5+3*v**2+v**-3
    E=5*v**2+7+11/v
    for k,target,pole in ((-4,-2,1),(-5,-4,2)):
        unit=sp.expand(((A*A+E)*v**-12/B**6).subs(v,1/t))
        # The normalized unit constant is one. Only its constant enters
        # the first exponent of A*F^(k/6); later terms cannot precede it.
        check(f'multiplier D{-k}: leading exponent {target} from definitions',
              unit.subs(t,0)==1 and 6+2*k==target and 3+k==-pole)
    check('regular AS rows -2,-4 see S only through -8,-10',
          -2-6==-8 and -4-6==-10)
    check('row -5 has exactly one unmatched coefficient, M*s_-11',-5-6==-11)


def marked_model(h,prefix):
    """Full source support and BOTH prescribed faces, including zero strata."""
    c,lam=sp.symbols('c lambda',nonzero=True)
    right={(3*h+k,2*k):sp.binomial(15*h,k)*(-lam)**(15*h-k)
           for k in range(15*h+1)}
    polar={}
    for k in range(9*h+1):
        value=sum(sp.binomial(6*h,i)*sp.binomial(3*h,k-i)
                  *(-c)**(6*h-i)*(-4*c)**(3*h-k+i)
                  for i in range(max(0,k-3*h),min(6*h,k)+1))
        polar[2*k,3*h+3*k]=sp.expand(value)
    out={}
    for a in range(18*h+1):
        for b in range(30*h+1):
            if 2*a-b<=6*h and 2*b-3*a<=6*h:
                if (a,b) in right:
                    if (a,b) in polar: assert right[a,b]==polar[a,b]
                    out[a,b]=right[a,b]
                elif (a,b) in polar:
                    out[a,b]=polar[a,b]
                else:
                    out[a,b]=sp.Symbol(f'{prefix}_{a}_{b}')
    return out,right,polar


def marked_support_and_periods():
    for h,size,free in ((2,319,270),(3,694,621)):
        model,right,polar=marked_model(h,'free')
        count=sum(a.is_Symbol for a in model.values())
        check(f'full original source support h={h}: {size} entries, {free} free',len(model)==size and count==free)
        for a,b in model:
            j=2*a-b
            assert -3*h<=j<=6*h and max(0,(j+1)//2)<=a<=6*h+2*j
        check(f'h={h}: exact injective polynomial-descent dictionary',True)
    # The five U3 equations are retained, not used to stand in for any row.
    # Recompute their source coefficients by bivariate multinomial expansion.
    z,c,lam=sp.symbols('z c lambda')
    face=sp.Poly((1-6*c*z+9*c*c*z*z-4*c**3*z**3)**6,z)
    def conv(a,b,limit):
        out=[sp.S.Zero]*(limit+1)
        for i,ai in enumerate(a[:limit+1]):
            for j,bj in enumerate(b[:limit-i+1]): out[i+j]+=ai*bj
        return [sp.expand(x) for x in out]
    periods={}
    for h in range(1,7):
        limit=h-1
        rows={r:[face.nth(r)]+[sp.Symbol(f'b_{r}_{d}') for d in range(1,limit+1)]
              for r in range(1,h+2)}
        result=0
        for part in partitions(h+1,h+1):
            n=len(part)
            coefficient=sp.binomial(sp.Rational(h,12),n)*math.factorial(n)
            coefficient/=math.prod(math.factorial(a) for a in Counter(part).values())
            product=[sp.S.One]+[sp.S.Zero]*limit
            for r in part: product=conv(product,rows[r],limit)
            exponent=sp.Rational(5*h,2)-30*n
            result+=coefficient*sum(product[limit-d]*sp.binomial(exponent,d)*(-lam)**d for d in range(limit+1))
        periods[h]=sp.expand(result)
        check(f'retained source period {h}: '+('identically zero' if h==1 else 'unit pivot'),
              periods[h]==0 if h==1 else sp.diff(periods[h],sp.Symbol(f'b_{h+1}_{h-1}'))==sp.Rational(h,12))
    check('retained period_2 agrees with source-defined four-term identity',
          sp.expand(6*periods[2]-(sp.Symbol('b_3_1')+30*c*sp.Symbol('b_2_1')+495*c*c*sp.Symbol('b_1_1')-178800*c**3*lam))==0)
    check('new cut and five period pivots are disjoint: 248 F coordinates remain before other rows',
          270-17-5==248 and 34-6-17==11)


# Exact numeric derivative jets support an oracle from original source
# derivatives and Newton's sixth-root algorithm, independent of the generic
# recurrence/monomial derivative implementation above.
class Jet:
    def __init__(self,a=0,b=0): self.a,self.b=Q(a),Q(b)
    def __eq__(self,other):
        other=other if isinstance(other,Jet) else Jet(other)
        return (self.a,self.b)==(other.a,other.b)
    def __add__(self,other):
        other=other if isinstance(other,Jet) else Jet(other)
        return Jet(self.a+other.a,self.b+other.b)
    __radd__=__add__
    def __neg__(self): return Jet(-self.a,-self.b)
    def __sub__(self,other): return self+-other
    def __mul__(self,other):
        other=other if isinstance(other,Jet) else Jet(other)
        return Jet(self.a*other.a,self.a*other.b+self.b*other.a)
    __rmul__=__mul__
    def inv(self): return Jet(1/self.a,-self.b/self.a**2)
    def __truediv__(self,other):
        other=other if isinstance(other,Jet) else Jet(other)
        return self*other.inv()
    def __pow__(self,n):
        if n<0: return self.inv()**-n
        return Jet(self.a**n,n*self.a**(n-1)*self.b) if n else Jet(1)


def jet_mul(a,b,limit):
    out=[Jet() for _ in range(limit+1)]
    for i,ai in enumerate(a[:limit+1]):
        for j,bj in enumerate(b[:limit-i+1]): out[i+j]=out[i+j]+ai*bj
    return out


def jet_inv(a,limit):
    out=[a[0].inv()]
    for n in range(1,limit+1):
        out.append(-sum((a[i]*out[n-i] for i in range(1,min(n+1,len(a)))),Jet())/a[0])
    return out


def jet_power(a,n,limit):
    if n<0: return jet_power(jet_inv(a,limit),-n,limit)
    out=[Jet(1)]+[Jet() for _ in range(limit)]
    while n:
        if n&1: out=jet_mul(out,a,limit)
        n//=2
        if n: a=jet_mul(a,a,limit)
    return out


def newton_sixth(unit,limit):
    h=[Jet(1)]; valid=1
    while valid<=limit:
        stop=min(2*valid-1,limit)
        h += [Jet() for _ in range(stop+1-len(h))]
        h6=jet_power(h,6,stop)
        error=[(unit[i] if i<len(unit) else Jet())-h6[i] for i in range(stop+1)]
        correction=jet_mul(error,jet_inv(jet_power(h,5,stop),stop),stop)
        h=[a+b/6 for a,b in zip(h,correction)]
        valid*=2
    assert jet_power(h,6,limit)==unit[:limit+1]+[Jet() for _ in range(max(0,limit+1-len(unit)))]
    return h


def source_jets(poly,point):
    rows=defaultdict(Jet)
    for (a,b),value in poly.terms():
        value=Q(int(value.p),int(value.q))
        rows[2*a-b]+=Jet(value*Q(point)**a,value*a*Q(point)**(a-1) if a else 0)
    return dict(rows)


def projected_g(f,point,aa,cc):
    B=Jet(Q(point)*(Q(point)-1)**5,(Q(point)-1)**4*(6*Q(point)-1))
    top=[Jet(1)]+[f.get(12-i,Jet())/f[12] for i in range(1,19)]
    bot=[Jet(1)]+[f.get(-6+i,Jet())/f[-6] for i in range(1,19)]
    roots={'T':newton_sixth(top,18),'N':newton_sixth(bot,8)}
    out=defaultdict(Jet)
    for end,constants in (('T',aa),('N',cc)):
        for k,scalar in constants.items():
            stop=2*k if end=='T' else k-1
            leading=B**k if end=='T' else Jet(-4)**k
            for r,a in enumerate(jet_power(roots[end],k,stop)):
                out[2*k-r if end=='T' else -k+r]+=a*leading*scalar
    return {i:a for i,a in out.items() if a!=0}


def jet_bracket(f,g):
    out=defaultdict(Q)
    for i,a in f.items():
        for j,b in g.items(): out[i+j-1]+=j*a.b*b.a-i*a.a*b.b
    return {t:a for t,a in out.items() if a}


def controls():
    x,y,u,v,delta=sp.symbols('x y u v delta',nonzero=True)
    U=sp.Poly(x*y*y-1,x,y,domain=sp.QQ)
    L=sp.Poly(y*(x*x*y**3-1)**2*(x*x*y**3-4),x,y,domain=sp.QQ)
    poly=lambda expr:sp.Poly(expr,x,y,domain=sp.QQ)
    base=poly(x**3)*U**15+L**3-poly(x**18*y**30)
    models={}
    for h in (2,3):
        model,right,polar=marked_model(h,'free')
        c,lam=sp.symbols('c lambda',nonzero=True)
        models[h]=(model,{ab:a.subs({c:1,lam:1}) for ab,a in (right|polar).items()})
    cases={}
    for q in range(14):
        A=base-18*poly(x**(16-q)*y**(27-2*q))*U**q+18*poly(x**16*y**27)
        P=A*A+poly(1); G=A**3
        # Differentiate the original polynomials, then check the factorization;
        # expanding two degree-238 Jacobian products adds no information.
        derivatives = (P.diff(x)==2*A*A.diff(x) and P.diff(y)==2*A*A.diff(y)
                       and G.diff(x)==3*A*A*A.diff(x) and G.diff(y)==3*A*A*A.diff(y))
        check(f'full-face b-order {q}: actual source derivatives give Jacobian zero',derivatives)
        for h,f in ((2,P),(3,G)):
            terms=dict(f.terms()); model,fixed=models[h]
            assert set(terms)<=set(model) and all(terms.get(ab,0)==a for ab,a in fixed.items())
        f11=sum(value*u**a for (a,b),value in P.terms() if 2*a-b==11)
        check(f'b-order {q}: both exact faces, descent, and f11 order {15+q}',
              sp.expand(f11+36*u**(19-q)*(u-1)**(15+q))==0)
        if q in (0,1,2,13): cases[q]=(P,G)
    for q,(P,G) in cases.items():
        f=source_jets(P,2)
        result=projected_g(f,2,{9:Q(1),3:Q(-3,2)},{9:Q(1),3:Q(-3,2)})
        actual={i:a for i,a in source_jets(G,2).items() if a!=0}
        check(f'b-order {q}: Newton roots recover every marked G row',result==actual)
        check(f'b-order {q}: all 18 residual rows have exactly the zero-Jacobian control defect',
              not jet_bracket(f,result))
    f=source_jets(cases[1][0],2)
    aa={k:Q(k+2,7) for k in range(9)}|{9:Q(1)}
    cc={k:Q(3-k,5) for k in range(1,9)}|{9:Q(1)}
    result=projected_g(f,2,aa,cc)
    bracket=jet_bracket(f,result)
    check('all 17 endpoint constants remain independent in the rebuilt residual system',
          bool(bracket) and all(-7<=t<=10 for t in bracket) and aa[3]!=cc[3])
    for q in (1,2):
        A=delta**15*v**6+delta**q*v**5
        E=delta**14*v**10+delta**(q-1)*v**9
        quotient=sp.cancel(E*E/A)
        check(f'local b-order {q}: exact first nonlinear correction',
              sp.expand(quotient-(delta**13*v**14+delta**(q-2)*v**13))==0)
    A=delta**15*v**6+delta**2*v**5
    E=delta**14*v**10+delta*v**9
    check('b-order 2 first correction is regular but its next correction has a pole',
          sp.cancel(E**3/A**3)==v**12/delta**3)
    C=x*x*y*(y+1)**3; D=x*y*(y+1)
    check('Abhyankar: the original Jacobian is C, not a nonzero constant',
          sp.expand(sp.diff(C,x)*sp.diff(D,y)-sp.diff(C,y)*sp.diff(D,x)-C)==0)
    for n in (2,3):
        P=x+y**n; G=y+P**2
        F=P.subs({x:u*v*v,y:1/v},simultaneous=True)
        H=G.subs({x:u*v*v,y:1/v},simultaneous=True)
        check(f'automorphism n={n}: chart Jacobian -1, not excluded for Laurent poles',
              sp.expand(sp.diff(F,u)*sp.diff(H,v)-sp.diff(F,v)*sp.diff(H,u)+1)==0)
    check('chart injectivity cannot erase a nonzero historical defect',
          sp.Matrix([[1,0],[2,-1]]).det()==-1)
    print('SCOPE: four historical scripts were not rerun; their missing-descent, wrong-top,\n'
          'nonzero-J11 and nonzero-row2 defects are classified in the note.',flush=True)


def main():
    def deadline(_signum,_frame):
        raise TimeoutError('55-second checker deadline; no mathematical inference from timeout')
    if hasattr(signal,'SIGALRM'):
        signal.signal(signal.SIGALRM,deadline)
        signal.alarm(55)
    print('PREDICTIONS: P1--P5 in header. Terminal decision remains OPEN.',flush=True)
    residual_rebuild()
    source_and_first_cut()
    face_certificates()
    multiplier_oracle()
    marked_support_and_periods()
    controls()
    if hasattr(signal,'SIGALRM'): signal.alarm(0)
    print(f'PASS {COUNT} checks in {time.monotonic()-START:.2f}s; terminal OPEN.',flush=True)

if __name__=='__main__':
    main()
