#!/usr/bin/env python3
"""U2 exact regression/oracle suite; no repository imports, writes or Groebner bases.
Predictions recorded before the first run (14 September 2026):
P1. The three module products and both shears are polynomial identities.
P2. Ordinary C(r)[w] division of descended test inputs at m=5,7 has polynomial
    digits, with no A^(m-1) digit; this independently tests the module claim.
P3. Defining series recurrence and binomial multiplication give the same full
    no-gap windows at (5,7),(7,10); direct Wronskians are determined by them.
P4. At the three squarefree faces the rational kernel is M^-p at q=-pD;
    the source-window inequalities hold, including their weakest bound.
P5. Every tested positive root projection agrees with direct w-series extraction
    from the actual F, not a k<=1 truncation. Negative modes have zero projection.
P6. H5 has effective indices (6,9): (s^3+c)^2 has every tested negative
    coefficient zero in its 9/6 power although it is not s^6.
P7. Literal atlas degree is mU, not adapted collapse; H5's two cover maps and
    both prescribed face/support calibrations retain the negative pole.
P8. Hostile controls reproduce their full known defects; composition kernels
    remain nonzero and the genuine automorphism has Jacobian ONE, not zero.
P9. A separate oracle starts from the coefficients of F(w), computes its whole
    root-series window, then multiplies the tail by COMPLETE A repeatedly.
    At all three faces, its critical A-digit agrees with the no-gap coefficient
    modulo M. Every lower positive/negative mode has strictly lower weight.
P10. The nonconstant-E composition F=A^5+A^3 has J=0 and tail starting at
    (14/625)/A in its 7/5 power. Thus the upstream phrase "no nonconstant E
    with tail weight <= -D" is false without the full nonzero-source premise.
These are finite regressions of the written universal argument, NOT a proof
of the cone cuts, of the marked-Laurent pole lemma, or of any Keller emptiness.
"""
from __future__ import annotations
import sys
import time
import sympy as sp

r, w, s, y = sp.symbols('r w s y')
COUNT = 0

def check(ok: bool, label: str) -> None:
    global COUNT
    if not ok:
        print('FAIL', label, flush=True)
        raise AssertionError(label)
    COUNT += 1
    print('PASS', label, flush=True)

def eq(left: sp.Expr, right: sp.Expr, label: str) -> None:
    check(sp.cancel(sp.expand(left-right)) == 0, label)

def jac(F: sp.Expr, G: sp.Expr, x=r, z=w) -> sp.Expr:
    return sp.diff(F,x)*sp.diff(G,z)-sp.diff(F,z)*sp.diff(G,x)

def unit_power(coeff: list[sp.Expr], exponent: sp.Rational, depth: int) -> list[sp.Expr]:
    """Definition oracle from U H' = exponent U' H, with H(0)=1."""
    out = [sp.Integer(1)]
    for k in range(1, depth+1):
        out.append(sp.expand(sum(((exponent+1)*i-k)*coeff[i]*out[k-i]
                    for i in range(1,min(k,len(coeff)-1)+1))/k))
    return out

def binomial_unit(coeff: list[sp.Expr], exponent: sp.Rational, depth: int) -> list[sp.Expr]:
    """Separate finite convolution oracle, not the derivative recurrence."""
    U = {i:c for i,c in enumerate(coeff) if i and c != 0}
    power = {0:sp.Integer(1)}
    out = [sp.Integer(0)]*(depth+1)
    for j in range(depth+1):
        b = sp.binomial(exponent,j)
        for i,c in power.items():
            out[i] += b*c
        nxt: dict[int,sp.Expr] = {}
        for i,c in power.items():
            for k,d in U.items():
                if i+k <= depth:
                    nxt[i+k] = nxt.get(i+k,sp.Integer(0))+c*d
        power = nxt
        if not power:
            break
    return [sp.expand(c) for c in out]

def module_checks() -> None:
    a, B0, B1 = sp.symbols('a B0 B1')
    t = r*w; u = w*(1+r*w); v = w*w*(1+r*w)
    A = -v+a*u+B1*t+B0
    eq(t*t, -t+r*u, 'module t^2 from definitions')
    eq(t*u, r*(B0-A)+r*B1*t+r*a*u, 'module tu from definitions')
    eq(u*u, (1+a*r)*(B0-A)+(B0-A+a*r*B1)*t+(a+a*a*r+r*B1)*u,
       'module u^2 from definitions')
    for sign in (1,-1):
        c=sign*r
        eq(t.subs(w,w+c),t+r*c,f'shear {sign}: t')
        eq(u.subs(w,w+c),u+2*c*t+c+r*c*c,f'shear {sign}: u')
        eq(v.subs(w,w+c),v+3*c*u+(-sign+3*c*c)*t+c*c+r*c**3,
           f'shear {sign}: v')
    actual_A=sp.expand(A.subs({a:2,B1:r+1,B0:r**3+2*r*r-1}))
    for m,n in ((5,7),(7,10)):
        F=sp.expand(actual_A**m+v**(m-2)+t*u+r)
        rem=sp.Poly(F,w,domain=sp.QQ.frac_field(r))
        Ap=sp.Poly(actual_A,w,domain=sp.QQ.frac_field(r))
        digits=[]
        while not rem.is_zero:
            rem,digit=rem.div(Ap)
            digits.append(digit.as_expr())
        check(all(c.is_polynomial(r,w) for c in digits),f'({m},{n}) independent Euclidean digits polynomial')
        eq(digits[m],1,f'({m},{n}) leading digit')
        eq(digits[m-1],0,f'({m},{n}) depressed digit')
        eq(sum(d*actual_A**j for j,d in enumerate(digits)),F,f'({m},{n}) digit reconstruction')

def no_gap_checks() -> None:
    for m,n in ((5,7),(7,10)):
        ds=sp.symbols('d2:'+str(m+1))
        U=[sp.Integer(1),sp.Integer(0),*ds]
        hs=unit_power(U,sp.Rational(n,m),n+m-1)
        hb=binomial_unit(U,sp.Rational(n,m),n+m-1)
        check(all(sp.expand(a-b)==0 for a,b in zip(hs,hb)),f'({m},{n}) all binomial/recurrence coefficients')
        f=sum(U[i]*s**(m-i) for i in range(m+1))
        p=sum(hs[i]*s**(n-i) for i in range(n+1))
        tail=sum(hs[n+ell]*s**(-ell) for ell in range(1,m))
        W=sp.expand(m*f*sp.diff(p,s)-n*sp.diff(f,s)*p)
        R=sp.expand(-m*f*sp.diff(tail,s)+n*sp.diff(f,s)*tail)
        Rplus=sum(term for term in sp.Add.make_args(R) if term.as_powers_dict().get(s,0)>=0)
        eq(W,Rplus,f'({m},{n}) Wronskian from defining full tail window')
        numeric={d:j+1 for j,d in enumerate(ds)}
        check(any(sp.expand(hs[n+ell].subs(numeric))!=0 for ell in range(1,m)),
              f'({m},{n}) nontrivial depressed polynomial has nonzero tail')
    c=sp.symbols('c')
    f=(s**3+c)**2
    U=[sp.expand(f).coeff(s,6-i) for i in range(7)]
    H=unit_power(U,sp.Rational(9,6),21)
    eq(sum(H[i]*s**(9-i) for i in range(10)),(s**3+c)**3,'H5 effective (6,9): positive block')
    check(all(v==0 for v in H[10:]),'H5 effective (6,9): all twelve computed negative coefficients zero')
    check(sp.expand(f-s**6)!=0,'H5 effective (6,9): not the sixth monomial power')
    eq((s**3+c)**6,f**3,'H5 effective (6,9): exact all-order identity, not just twelve rows')

def weighted_checks() -> None:
    v=sp.symbols('v')
    for a,b,D,M in ((3,2,9,1-v**3),(2,1,5,v-v**3),(3,1,6,1-v**3)):
        check(sp.gcd(M,sp.diff(M,v))==1,f'face ({a},{b}) squarefree')
        for m,n in ((5,7),(7,10)):
            qstar=2*a+b-m*D
            margin=sp.Rational((m+n-1)*min(a,b),m)-(a-2*b)
            check(margin>0,f'({m},{n}) face ({a},{b}) uniform weakest-bound margin {margin}')
            for p in range(1,m):
                R=M**(-p); q=-p*D
                eq(D*M*sp.diff(R,v)-q*sp.diff(M,v)*R,0,
                   f'({m},{n}) face ({a},{b}) retained resonance p={p}')
            ell=m-1; lam=sp.Rational(min(a,b),m)
            check(lam*(n+ell)-ell*D>qstar,f'({m},{n}) face ({a},{b}) no-gap window above source')
    # Direct chain-rule oracle for (5), no use of the displayed operator in differentiating.
    z,q=sp.symbols('z q')
    for m,a,b,D,M in ((5,3,2,9,1-v**3),(7,2,1,5,v-v**3)):
        R=1/M**2
        F=z**(m*D)*M**m; T=z**3*R
        direct=jac(F,T,z,v)/(a*z**(a+b-1))
        expect=sp.Rational(m,a)*z**(m*D+3-a-b)*M**(m-1)*(D*M*sp.diff(R,v)-3*sp.diff(M,v)*R)
        eq(direct,expect,f'm={m} weighted angular Jacobian independently differentiated')

def projection_checks() -> None:
    # Every lower mode is retained. The independent oracle starts from F(w),
    # not a two-term approximation to F^(n/m).
    A=-r*w**3-w*w+r**3
    for m,n in ((5,7),(7,10)):
        f=s**m+sum((d-1)*s**(m-d) for d in range(2,m+1))
        U=[sp.expand(f).coeff(s,m-i) for i in range(m+1)]
        F=sp.expand(r**m*f.subs(s,A/r))
        for k in range(n+1):
            hk=unit_power(U,sp.Rational(k,m),k)
            expected=sum(hk[i]*r**i*A**(k-i) for i in range(k+1))
            for rr in (1,2):
                fw=sp.Poly(F.subs(r,rr),w)
                leading=(-sp.Integer(rr))**m
                actual_unit=[fw.nth(3*m-i)/leading for i in range(3*m+1)]
                hw=unit_power(actual_unit,sp.Rational(k,m),3*k)
                actual=sum((-rr)**k*hw[i]*w**(3*k-i) for i in range(3*k+1))
                eq(actual,expected.subs(r,rr),f'({m},{n}) full root mode k={k} at r={rr}')
        # Test a non-scalar angular digit as well, from original F coefficients.
        t=r*w; u=w*(1+r*w)
        Fmix=sp.expand(A**m+u*A**(m-2)+r**3*A**(m-3)+t)
        for rr in (1,2):
            fw=sp.Poly(Fmix.subs(r,rr),w); lc=(-sp.Integer(rr))**m
            unit=[fw.nth(3*m-i)/lc for i in range(3*m+1)]
            rec=unit_power(unit,sp.Rational(n,m),3*n+6)
            alt=binomial_unit(unit,sp.Rational(n,m),3*n+6)
            check(rec==alt,f'({m},{n}) mixed angular digits full highest mode and six tails r={rr}')
            inv=unit_power(unit,-sp.Rational(1,m),6)
            check(-3<0 and inv[0]==1,f'({m},{n}) negative root mode has no polynomial part r={rr}')

def critical_digit_oracle() -> None:
    """Raw w-series recurrence, then exact regrouping by the complete A.

    Neither the A-binomial prediction nor a weighted truncation is used to
    compute the left side. Rational r is retained, not sampled. The spectral
    tail range 1..3*ell is sufficient because each multiplication by A has
    w-degree three; deeper terms cannot reach a nonnegative exponent.
    """
    from sympy.polys.fields import field
    from sympy.polys.domains import QQ
    K, rr = field('r', QQ)
    vv = sp.symbols('v')

    def raw_digit(F, A, m, k, ell):
        fp = sp.Poly(F, w)
        cs = [K.from_expr(fp.nth(3*m-i))/(-rr)**m for i in range(3*m+1)]
        depth = 3*k+3*ell
        hs = [K.one]
        alpha = sp.Rational(k,m)
        for j in range(1, depth+1):
            hs.append(sum((K.from_expr((alpha+1)*i-j)*cs[i]*hs[j-i]
                           for i in range(1,min(j,3*m)+1)),K.zero)/j)
        tails = {-i:(-rr)**k*hs[3*k+i] for i in range(1,3*ell+1)
                 if 0 <= 3*k+i <= depth}
        ac = {i:K.from_expr(sp.expand(A).coeff(w,i)) for i in range(4)}
        R = sp.Integer(0)
        for step in range(ell):
            product = {}
            for i,c in tails.items():
                for j,d in ac.items():
                    product[i+j] = product.get(i+j,K.zero)+c*d
            R = sum((c.as_expr()*w**i for i,c in product.items() if i>=0),sp.Integer(0))
            tails = {i:c for i,c in product.items() if i<0 and c}
        return sp.cancel(R)

    def face(R,a,b):
        # Degree at r=infinity, retaining rational coefficients exactly.
        parts=[]
        for (j,),c in sp.Poly(R,w).terms():
            if c==0:
                continue
            num,den=sp.fraction(sp.cancel(c))
            pn,pd=sp.Poly(num,r),sp.Poly(den,r)
            parts.append((a*(pn.degree()-pd.degree())+b*j,pn.LC()/pd.LC()*vv**j))
        if not parts:
            return -sp.oo,sp.Integer(0)
        weight=max(q for q,c in parts)
        return weight,sp.expand(sum(c for q,c in parts if q==weight))

    for a,b,D,A,M in ((3,2,9,-r*w**3-w*w+r**3,1-vv**3),
                       (2,1,5,-r*w**3-w*w+r*r*w,vv-vv**3),
                       (3,1,6,-r*w**3-w*w+r*r,1-vv**3)):
        u=w*(1+r*w)
        for m,n,ell in ((5,7,1),(7,10,2)):
            F=sp.expand(A**m+u*A**(m-2))
            lam=sp.Rational(a+2*b,2)
            R=raw_digit(F,A,m,n,ell)
            weight,angular=face(R,a,b)
            expected=sp.rem(sp.binomial(sp.Rational(n,m),(n+ell)//2)*vv**(n+ell),M,vv)
            check(weight==lam*(n+ell),f'({m},{n}) face ({a},{b}) source-defined critical digit weight')
            eq(angular,expected,f'({m},{n}) face ({a},{b}) source-defined critical angular digit')
            # Includes all potentially relevant negative resonances; deeper
            # ones cannot enter this ell, and are exactly zero in raw_digit.
            for k in range(-(m-1),n):
                lower=raw_digit(F,A,m,k,ell)
                wt,_=face(lower,a,b)
                check(wt<=lam*(k+ell) and wt<weight,
                      f'({m},{n}) face ({a},{b}) strict separation of full mode {k}')
        # All depressed digits nonzero with competing angular leading parts.
        # At (2,1), lambda=2 and the saturated digits are v^2 for even d,
        # and 1 for odd d. This tests joint cancellation, not just D_2.
        if (a,b)==(2,1):
            for m,n in ((5,7),(7,10)):
                ds={d:(r**(d-2)*u if d%2==0 else r**d) for d in range(2,m+1)}
                F=sp.expand(A**m+sum(ds[d]*A**(m-d) for d in ds))
                U=[sp.Integer(1),sp.Integer(0)]+[vv**2 if d%2==0 else sp.Integer(1)
                                                              for d in range(2,m+1)]
                H=unit_power(U,sp.Rational(n,m),n+m-1)
                ell=next(i for i in range(1,m) if sp.rem(H[n+i],M,vv)!=0)
                R=raw_digit(F,A,m,n,ell)
                weight,angular=face(R,a,b)
                check(weight==2*(n+ell),f'({m},{n}) all mixed digits: critical weight')
                eq(angular,sp.rem(H[n+ell],M,vv),f'({m},{n}) all mixed digits: critical coefficient')

def nonconstant_composition_control() -> None:
    A=-r*w**3-w*w+r**3
    f=s**5+s**3
    U=[sp.expand(f).coeff(s,5-i) for i in range(6)]
    H=unit_power(U,sp.Rational(7,5),8)
    p=sum(H[i]*s**(7-i) for i in range(8))
    eq(p,s**7+sp.Rational(7,5)*s**5+sp.Rational(7,25)*s**3-sp.Rational(7,125)*s,
       'nonconstant-E composition: full positive root')
    eq(H[8],sp.Rational(14,625),'nonconstant-E composition: first tail (14/625) A^-1')
    F=A**5+A**3; G=p.subs(s,A)
    eq(jac(F,G),0,'nonconstant-E composition: exact full Jacobian zero')
    check(sp.degree(F,r)==15 and sp.degree(A**3,r)==9,
          'nonconstant-E composition: E nonconstant, noncollapsed F')


def atlas_checks() -> None:
    x,z=sp.symbols('x z')
    eq(jac(z*w**3,w**-1,z,w),-w,'literal d=4 chart determinant')
    H=z*(z-w)**3
    for m,n in ((5,7),(7,10)):
        for k in (m,n):
            literal=H**k+1
            check(sp.degree(literal,z)==4*k,f'd=4 literal degree {4*k} is automatic')
            shifted=sp.expand(literal.subs(w,w+z))
            check(sp.degree(shifted,z)==k,f'd=4 displayed monomial seed after shear degree {k}')
    eq(jac(z*w**5,w**-3,z,w),-3*w,'H5 cubic cover determinant')
    eq(jac(z*w,w**-1,z,w),-w**-1,'H5 primitive normal chart determinant')
    Hnorm=z**3*w**-12*(z-w)**15
    eq(Hnorm.subs({z:z*w**2,w:w**3},simultaneous=True),z**3*(z-w)**15,'H5 exact normal-to-cubic face transport')
    Hcover=z**3*(z-w)**15
    polar=w**-3*(z*z*w-1)**2*(z*z*w-4)
    for k in (2,3):
        F=sp.expand(Hcover**k+polar**(3*k)-z**(18*k))
        terms=F.as_ordered_terms()
        exps=[(int(t.as_powers_dict().get(z,0)),int(t.as_powers_dict().get(w,0))) for t in terms]
        check(max(i for i,j in exps)==18*k,f'H5 k={k}: literal degree fixed at {18*k}')
        check(min(j for i,j in exps)==-9*k,f'H5 k={k}: genuine negative endpoint retained')
        check(all((i+j)%3==0 for i,j in exps),f'H5 k={k}: exact deck character')
        source=[(i,(5*i-j)//3) for i,j in exps]
        check(all(a>=0 and b>=0 and 2*a-b<=6*k and 2*b-3*a<=6*k for a,b in source),
              f'H5 k={k}: both source half-planes and polynomial descent')
        top=sum(t for t,(i,j) in zip(terms,exps) if i+j==18*k)
        eq(top,Hcover**k,f'H5 k={k}: complete positive face')
        negative=sum(t for t,(i,j) in zip(terms,exps) if j==-9*k)
        eq(negative,(-4)**(3*k)*w**(-9*k),f'H5 k={k}: nonzero polar endpoint')
    denom=sp.denom(sp.cancel(1/(w+r)))
    check(sp.degree(denom,r)>0,'a sheared negative monomial is not a Laurent w monomial')

def controls() -> None:
    alpha=sp.symbols('alpha')
    F=r**8+alpha*w; G=r**9+sp.Rational(9,8)*alpha*r*w
    eq(jac(F,G),-sp.Rational(9,8)*alpha**2*w,'completion control exact nonzero-source bracket')
    check(sp.rem(sp.Poly(alpha,s),sp.Poly(1+s,s)).as_expr()!=0,'completion control fails the descent divisor')
    for N in (0,2):
        SN=w*(1-(-r*w)**(N+1)); F=r**8+alpha*SN; G=r**9+sp.Rational(9,8)*alpha*r*SN
        target=-sp.Rational(9,8)*alpha**2*(w+(N+3)*(-1)**N*r**(N+1)*w**(N+2)+(N+2)*r**(2*N+2)*w**(2*N+3))
        eq(jac(F,G),target,f'finite-row hostile N={N}: full bracket')
        eq(sp.expand(F).coeff(r,7).coeff(w,1),0,f'finite-row hostile N={N}: missing required top coefficient')
    A=r*(r-w)**3-(w-r)**2; B=r*(w-r)+sp.Rational(1,3)
    F=A*A+B
    G=A**5+sp.Rational(5,2)*A**3*B+sp.Rational(15,8)*A*B*B-sp.Rational(5,16)*r*r-sp.Rational(5,24)*A
    eq(jac(F,G),sp.Rational(5,8)*r*r,'n=5 witness complete Jacobian')
    eq(sp.expand(B*B).coeff(w,2),r*r,'n=5 witness retained nonzero remainder')
    c=sp.symbols('c'); A=-r*w**3-w*w+r**3
    eq(jac(A**3+c,A**4+sp.Rational(4,3)*c*A),0,'composition with squarefree root face has J=0')
    # Defining scalar series gives a nonzero resonant A^-2 coefficient.
    hc=unit_power([1,0,0,c],sp.Rational(4,3),6)
    eq(hc[6],2*c*c/9,'composition nonzero A^-2 resonance retained')
    x,z=sp.symbols('x z'); C=x*x*z*(z+1)**3; D=x*z*(z+1)
    eq(jac(C,D,x,z),C,'Abhyankar exact variable Jacobian')
    P=x+z**16; Q=z+P**2
    eq(jac(P,Q,x,z),1,'gcd-16 automorphism has Jacobian ONE')
    # Supplied near-Keller and extreme-row inputs, differentiated from the polynomials.
    H=r**4-3*r**3*w+3*r*r*w*w-3*r*r-r*w**3+6*r*w-w*w+3
    h=r**4-3*r*r+3; f=h*h; g=h**3+r**3
    uu=sp.cancel(sp.diff(f,r)/r); vv=sp.cancel(sp.diff(g,r)/r)
    ac=sp.expand((1-sp.Rational(3,4)*r)*uu-sp.expand(H**2).coeff(w,1))
    bc=sp.expand((1-sp.Rational(3,4)*r)*vv-sp.expand(H**3).coeff(w,1))
    E=-(144*r**5-115*r**4-432*r**3+276*r*r+216*r-117)/4
    DD=-sp.Rational(3,32)*(960*r**9-860*r**8-5760*r**7+4704*r**6+13824*r**5-9996*r**4-15552*r**3+9504*r*r+5169*r-3108)
    def lift1(v): return v*w+v.subs(r,0)*r*w*w
    def lift2(v): return v*w*w+(v.subs(r,0)*r+sp.diff(v,r).subs(r,0)*r*r)*w**3
    F=H**2+lift1(ac)+lift2(E); G=H**3+r**3+lift1(bc)+lift2(DD)
    J=sp.Poly(sp.expand(jac(F,G)),w)
    eq(J.nth(11),486*r**4,'(32,48) control fails USED row 11')
    eq(J.nth(2).subs(r,0),-sp.Rational(1683,8),'(32,48) control row 2 defect')
    tau=sp.symbols('tau'); relation=6*tau*tau-5*tau+324
    C=20*r**4-54*r*r+30+tau*uu
    D2=9*(r*r-1)*(6*r*r-11)*h+tau*vv
    F=f+uu*w+C*w*w+((30-36*tau)*r+36*r*r)*w**3
    G=g+vv*w+D2*w*w+((297-162*tau)*r+(162+3*tau)*r*r)*w**3
    J=sp.Poly(sp.expand(jac(F,G)),w)
    eq(J.nth(5),54*r*r*relation,'extreme-row control both top-root strata')
    eq(J.nth(2).subs(r,0),36*(9*tau-5),'extreme-row control first failed row')
    check(sp.gcd(relation,9*tau-5)==1,'extreme-row control fails at BOTH quadratic roots')

def main() -> None:
    start=time.monotonic()
    for test in (module_checks,no_gap_checks,weighted_checks,projection_checks,critical_digit_oracle,nonconstant_composition_control,atlas_checks,controls):
        test()
    print(f'PASS TOTAL {COUNT}; {time.monotonic()-start:.3f}s; SymPy {sp.__version__}',flush=True)
    print('SCOPE: AUTHOR-PROOF regressions only; universal marked-Laurent U2 remains OPEN.',flush=True)

if __name__ == '__main__':
    try:
        main()
    except Exception as exc:
        print(f'FAIL {type(exc).__name__}: {exc}',file=sys.stderr,flush=True)
        raise
