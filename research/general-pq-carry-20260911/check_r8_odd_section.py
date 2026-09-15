#!/usr/bin/env python3
"""AUTHOR PROOF: canonical odd half-index section and eight B-generators.
Frozen prediction: d=2s+1, s>=3, section ideal (c^2,u^5,cu^3), length 8.
The actual b source and a=[y^2]A are retained. d=5 is tested separately.
No full MR/B16 claim, Groebner search, repository import, network or float.
"""
from time import perf_counter
import signal
import sympy as S
from sympy.polys.rings import ring
from sympy.polys.domains import QQ
TH=S.Symbol('theta'); COUNT=0; START=perf_counter()
P9=[57834,-211977,368334,-390564,276630,-135678,45962,-10292,1368,-81]
P7=[11475,-27135,28467,-17439,6765,-1649,237,-17]
P3=[159,-195,77,-9]
CERTS=[(P9,23,[11,-8,6,9,-2,11,10,-6],[10,-2,-10,10,-4,1,-11,9,-7]),
       (P7,31,[-10,-13,-12,-9,2,-2],[6,13,-4,-15,4,13,-13]),
       (P3,17,[1,5],[6,0,-1])]


def check(label,ok):
    global COUNT
    if not ok: raise AssertionError('FAIL: '+label)
    COUNT+=1; print('PASS: '+label,flush=True)


def deadline(*_): raise TimeoutError('58-second hard cap')


def build():
    K=QQ.frac_field(TH); theta=K.gens[0]
    R,U,C=ring('U,C',K); sc=R.ground_new
    ss=(3*theta**2-1)/2; d=3*theta**2; lam=1/(4*(1-2*theta))
    Q=1+U+C; L=sc(lam)-C*C/4
    def square(a):
        B=sc(a.get((2,1),K.zero))*U**2*C
        jet=sc(a.get((4,0),K.zero))*U**4
        dt=sc(ss)*U*a.diff(U)+sc(d)*C*a.diff(C)
        h=C*Q/4-B/6
        return 6*(a-Q*Q/4+h)**2-4*a*(sc(2*d)*a-dt)-6*h*h+B*Q*Q+C*jet*Q+2*B*jet
    for mon in ((1,0),(2,0),(0,1),(3,0),(1,1),(4,0),(2,1)):
        e=square(L).get(mon,K.zero)
        piv=square(L+R.from_dict({mon:K.one})).get(mon,K.zero)-e
        check(f'symbolic original-square high pivot {mon}',bool(piv))
        L-=R.from_dict({mon:e/piv})
    E=square(L)
    B=sc(L.get((2,1),K.zero))*U**2*C
    jet=sc(L.get((4,0),K.zero))*U**4
    dt=sc(ss)*U*L.diff(U)+sc(d)*C*L.diff(C)
    expanded=((6-8*d)*L*L+4*L*dt-3*L*Q*Q+3*C*L*Q-2*B*L
              +S.Rational(3,8)*Q**4-S.Rational(3,4)*C*Q**3
              +S.Rational(3,2)*B*Q*Q+C*jet*Q+2*B*jet)
    check('reciprocal original square equals independently expanded oracle',E==expanded)
    check('EVERY coefficient lies in the asserted monomial ideal',
          all(b>=2 or a>=5 or (a>=3 and b>=1) for a,b in E))
    eta,alpha,beta=[E.get(a,K.zero) for a in ((0,2),(5,0),(3,1))]
    zeta=L.get((2,1),K.zero)
    poly=lambda v:S.Poly.from_list(v,TH).as_expr()
    aa=9*(2*TH-1)*(3*TH**2-1)**3*poly(P9)/(8*(3*TH-1)**2*(3*TH**2-3*TH+1)*(5*TH**2-4*TH+1)*(21*TH**2-12*TH+1)**5)
    bb=-3*(3*TH**2-1)**2*poly(P7)/(4*(3*TH-2)*(5*TH**2-4*TH+1)*(15*TH**2-12*TH+1)*(21*TH**2-12*TH+1)**3)
    zz=-3*(3*TH**2-1)**2*poly(P3)/(4*(3*TH-2)*(3*TH-1)*(15*TH**2-12*TH+1)*(21*TH**2-12*TH+1)**2)
    for name,actual,expected in [('alpha',alpha,aa),('beta',beta,bb),('zeta',zeta,zz)]:
        check('definition-derived all-theta '+name+' identity',S.cancel(actual.as_expr()-expected)==0)
    return K,R,L,E,eta,alpha,beta,zeta


def certificates():
    for coeff,p,ac,bc in CERTS:
        f=S.Poly.from_list(coeff,TH,modulus=p)
        r=S.rem(S.Poly(TH**(p*p)-TH,TH,modulus=p),f)
        a=S.Poly.from_list(ac,TH,modulus=p);b=S.Poly.from_list(bc,TH,modulus=p)
        check(f'degree {len(coeff)-1}, mod {p}: leading degree retained',f.degree()==len(coeff)-1)
        check(f'degree {len(coeff)-1}, mod {p}: explicit Bezout identity',a*f+b*r==S.Poly(1,TH,modulus=p))
        check(f'degree {len(coeff)-1}, mod {p}: independent gcd oracle',
              S.gcd(f,S.Poly(TH**(p*p)-TH,TH,modulus=p)).degree()==0)


def reduce_quadratic(expr,d):
    mod=S.Poly(TH*TH-S.Rational(d,3),TH)
    n,de=S.fraction(S.cancel(expr))
    return S.rem(S.Poly(n,TH)*S.invert(S.Poly(de,TH),mod),mod).as_expr()


def d5(model):
    K,R,L,E,eta,alpha,beta,zeta=model
    U,C=R.gens
    delta=E.get((6,0),K.zero)-E.get((1,2),K.zero)*alpha/eta
    dd=reduce_quadratic(delta.as_expr(),5)
    norm=reduce_quadratic(dd*dd.subs(TH,-TH),5)
    check('d5 exceptional elimination scalar exact nonzero norm',norm==-S.Rational(16891181355025,14693706803844440064))
    # Explicit proven triangular reduction, not a Groebner search.
    kap=alpha/eta
    def nf(f):
        out=R.zero
        while f:
            a,b=max(f,key=lambda m:(m[1],m[0]));v=f[(a,b)]
            f-=R.from_dict({(a,b):v})
            if a>=6 or (a>=3 and b>=1):continue
            if b>=2:f-=R.ground_new(v*kap)*U**(a+5)*C**(b-2)
            else:out+=R.from_dict({(a,b):v})
        return out
    check('d5: all rows reduce by (c2+kappa*u5,cu3,u6)',nf(E)==0)
    weights=lambda m:2*m[0]+5*m[1]
    rows={e:R.from_dict({m:v for m,v in E.items() if weights(m)==e}) for e in range(10,17)}
    check('d5: first two rows exactly the advertised generators',rows[10]==eta*C*C+alpha*U**5 and rows[11]==beta*C*U**3)
    check('d5: third row eliminates u6 with the exact scalar',
          rows[12]-E.get((1,2),K.zero)/eta*U*rows[10]==delta*U**6)
    check('d5: full section basis has nine monomials',
          len([(a,b) for a in range(6) for b in range(2) if not(a>=3 and b>=1)])==9)


def original_y(d,uv,cv,sign,model):
    ss=(d-1)//2
    root=sign*S.sqrt(S.Rational(d,3));K=QQ if root.is_Rational else QQ.algebraic_field(root)
    Y,y=ring('y',K);sc=Y.ground_new; lam=K.from_sympy(1/(4*(1-2*root)))
    q=y**d+uv*y**(ss+1)+cv;A=sc(lam)*y**(2*d)-S.Rational(cv*cv,4)
    def error(a,b=K.zero):
        h=cv*q/4-sc(b)*y/6; a2=a.coeff(y*y)
        return 6*(a-q*q/4+h)**2-4*y*a*a.diff(y)-6*h*h+sc(b)*y*q*q+sc(cv*a2)*y*y*q+sc(2*b*a2)*y**3
    for j in range(2*d-1,1,-1):
        e=error(A).coeff(y**(2*d+j));piv=error(A+y**j).coeff(y**(2*d+j))-e
        A-=sc(e/piv)*y**j
    e=error(A).coeff(y**(2*d+1));piv=error(A+y,K.one).coeff(y**(2*d+1))-e
    b=-e/piv;A+=sc(b)*y
    L=model[2]
    def ev(v):return K.from_sympy(reduce_quadratic(v.as_expr(),d).subs(TH,root))
    expected=sum((sc(ev(v)*uv**a*cv**bb)*y**(2*d-a*ss-bb*d) for (a,bb),v in L.items()),Y.zero)
    E=error(A,b)
    check(f'original y d={d},sign={sign},u,c={uv,cv}: every A coefficient and b',
          A==expected and b==ev(model[-1])*uv**2*cv)
    check(f'original y d={d}: every coefficient outside the complete residual',
          all(not v for (e,),v in E.items() if not 4<=e<=2*d))
    # Independent original-y reconstruction of each actual residual coefficient.
    Ee=model[3];target={}
    for (a,bb),v in Ee.items():
        power=4*d-a*ss-bb*d
        val=ev(v)*uv**a*cv**bb
        target[power]=target.get(power,K.zero)+val
    check(f'original y d={d}: complete reciprocal residual dictionary',
          all(E.coeff(y**e)==target.get(e,K.zero) for e in range(4*d+1)))


def monomial_oracle():
    u,c=S.symbols('u c'); gens=[c*c,u**5,c*u**3]
    basis=[(a,b) for a in range(5) for b in range(2) if not(a>=3 and b>=1)]
    check('all-odd section standard-monomial count eight',len(basis)==8)
    soc=[(a,b) for a,b in basis if (a+1,b) not in basis and (a,b+1) not in basis]
    check('all-odd socle monomials u4 and cu2',set(soc)=={(4,0),(2,1)})
    def mulmon(a,b):return tuple(i+j for i,j in zip(a,b))
    check('all-odd target b is nonzero and its square vanishes',
          (2,1) in basis and mulmon((2,1),(2,1)) not in basis)
    M=S.Matrix([[u**3,0],[0,c],[-c,-u**2]])
    check('all-odd exact Hilbert-Burch syzygies',S.Matrix([gens])*M==S.zeros(1,2))


def main():
    if hasattr(signal,'SIGALRM'):
        signal.signal(signal.SIGALRM,deadline);signal.alarm(58)
    model=build();certificates();d5(model);monomial_oracle()
    for d in (5,7,9,13,27):
        for sign in (-1,1):original_y(d,2,3,sign,model)
    for uv,cv in ((0,0),(0,1),(1,0)):
        original_y(7,uv,cv,1,model)
    elapsed=perf_counter()-START;check('runtime below 58 seconds',elapsed<58)
    if hasattr(signal,'SIGALRM'):signal.alarm(0)
    print(f'SUCCESS: {COUNT} checks; {elapsed:.3f}s. Section and finite-base module theorem only.')

if __name__=='__main__':main()
