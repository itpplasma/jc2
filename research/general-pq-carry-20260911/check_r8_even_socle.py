#!/usr/bin/env python3
"""AUTHOR PROOF: all-even central-section tail and nine-generator consumer.
Prediction before the symbolic calculation: R_(3d) kills the unique top
socle of the CI lane's length-ten section, leaving length nine, all even
d>=4, both roots. The s=2 origin-jet correction must be kept.
No full MR_d assertion; no Groebner search or repository imports.
SymPy only. Original squares produce every load-bearing scalar.
"""
from time import perf_counter
import signal
import sympy as S
from sympy.polys.rings import ring
from sympy.polys.domains import QQ

START = perf_counter()
COUNT = 0
TH = S.Symbol('theta')
P_COEFFS = [11508966,29044575,-658144842,2898610035,-6737586940,
            9834600178,-9552473444,6160641752,-2387743168,249749088,
            303360832,-209680848,70802240,-14239328,1637312,-83712]
D_COEFFS = [11475,-49287,83005,-67960,23689,2784,-5286,1704,-192]
A5 = [-2,-2,-2,2,-1,2,-1,1,-1,0,0,-1,-1]
B5 = [1,0,0,0,2,2,-2,-2,1,2,2,0,-2,-2]


def check(label, ok):
    global COUNT
    if not ok:
        raise AssertionError('FAIL: '+label)
    COUNT += 1
    print('PASS: '+label, flush=True)


def timeout(*_):
    raise TimeoutError('58-second limit; no completed result claimed')


def section(jet=False):
    K = QQ.frac_field(TH)
    theta = K.gens[0]
    UV,u,c = ring('u,c', K)
    Y,Z = ring('Z', UV.to_domain())
    scalar = lambda a: Y.ground_new(UV.ground_new(a))
    embed = Y.ground_new
    ss, lam = 3*theta**2/2, 1/(4*(1-2*theta))
    q = Z**2+embed(u)*Z+embed(c)
    A = scalar(lam)*Z**4-embed(c*c/4)
    def error(a):
        h = embed(c)*q/4
        return 6*(a-q*q/4+h)**2-4*scalar(ss)*Z*a*a.diff(Z)-6*h*h
    for j in (3,2,1):
        e = error(A).coeff(Z**(4+j))
        piv = error(A+Z**j).coeff(Z**(4+j))-e
        check(f'symbolic jet={jet}: high pivot {j} is scalar', piv.is_ground and bool(piv))
        A -= embed(e.quo_ground(piv[(0,0)]))*Z**j
    E = error(A)
    if jet:
        E += embed(c*A.coeff(Z))*Z*q
    check(f'symbolic jet={jet}: all high coefficients vanish',
          all(E.coeff(Z**j)==0 for j in range(5,9)))
    F,G,H = [E.coeff(Z**j) for j in (4,3,2)]
    f0,f1,f2 = [F.get(a,K.zero) for a in ((0,2),(2,1),(4,0))]
    g0,g1,g2 = [G.get(a,K.zero) for a in ((1,2),(3,1),(5,0))]
    rho = g0/f0
    delta, eps = g1-rho*f1, g2-rho*f2
    kap = eps/delta
    ell, beta = f1/f0-2*kap, kap**2-(f1/f0)*kap+f2/f0
    UZ,uu,z = ring('u,z',K)
    def translate(f):
        return sum((UZ.ground_new(v)*uu**a*(z-kap*uu**2)**b
                    for (a,b),v in f.items()), UZ.zero)
    phi = z*z+ell*uu*uu*z+beta*uu**4
    check(f'symbolic jet={jet}: exact translated first row', translate(F)==f0*phi)
    check(f'symbolic jet={jet}: exact translated second row',
          translate(G)==rho*uu*translate(F)+delta*uu**3*z)
    def nf(f, power):
        out = UZ.zero
        while f:
            a,b = max(f, key=lambda m:(m[1],m[0]))
            v = f[(a,b)]
            f -= UZ.from_dict({(a,b):v})
            if a>=power or (a>=3 and b>=1):
                continue
            if b>=2:
                f -= UZ.ground_new(v)*(ell*uu**(a+2)*z**(b-1)+beta*uu**(a+4)*z**(b-2))
            else:
                out += UZ.from_dict({(a,b):v})
        return out
    hbar = nf(translate(H),7)
    gamma = hbar.get((6,0),K.zero)
    check(f'symbolic jet={jet}: R6s is exactly gamma times u6 in CI',
          bool(gamma) and hbar==UZ.ground_new(gamma)*uu**6)
    check(f'symbolic jet={jet}: all remaining section rows killed after u6',
          all(nf(translate(E.coeff(Z**j)),6)==0 for j in range(5)))
    return K,UV,A,E,gamma,ell,beta


def low_degree_certificate(gamma):
    P = S.Poly.from_list(P_COEFFS,TH)
    D = S.Poly.from_list(D_COEFFS,TH).as_expr()
    expected = (3*TH**2*(2*TH-1)*P.as_expr()/
       (16*(5*TH-4)*(7*TH-4)**6*(9*TH**3-8*TH**2+1)*D))
    check('definition-derived gamma equals displayed rational identity',
          S.cancel(gamma.as_expr()-expected)==0)
    p = S.Poly(P.as_expr(),TH,modulus=5)
    r = S.rem(S.Poly(TH**25-TH,TH,modulus=5),p)
    a = S.Poly.from_list(A5,TH,modulus=5)
    b = S.Poly.from_list(B5,TH,modulus=5)
    check('degree preserved modulo 5',p.degree()==15)
    check('explicit Bezout certificate a*P+b*remainder = 1 mod 5',a*p+b*r==S.Poly(1,TH,modulus=5))
    check('independent gcd oracle excludes degree-one/two factors',
          S.gcd(p,S.Poly(TH**25-TH,TH,modulus=5)).degree()==0)
    # Exhaustive independent check of all monic possible factors of degree 1/2.
    check('independent enumeration of every linear and quadratic factor over F5',
          all(not S.rem(p,S.Poly(TH+i,TH,modulus=5)).is_zero for i in range(5))
          and all(not S.rem(p,S.Poly(TH**2+i*TH+j,TH,modulus=5)).is_zero
                  for i in range(5) for j in range(5)))


def qreduce(f,ss):
    mod = S.Poly(TH**2-S.Rational(2*ss,3),TH)
    n,d = S.fraction(S.cancel(f))
    return S.rem(S.Poly(n,TH)*S.invert(S.Poly(d,TH),mod),mod).as_expr()


def direct_y_oracle(ss, uv, cv, sign, model):
    root = sign*S.sqrt(S.Rational(2*ss,3))
    K = QQ if root.is_Rational else QQ.algebraic_field(root)
    Y,y = ring('y',K)
    lam = K.from_sympy(1/(4*(1-2*root)))
    d = 2*ss
    q = y**d+uv*y**ss+cv
    A = Y.ground_new(lam)*y**(2*d)-S.Rational(cv*cv,4)
    def error(a,b=K.zero):
        h=cv*q/4-Y.ground_new(b)*y/6
        a2=a.coeff(y**2)
        return (6*(a-q*q/4+h)**2-4*y*a*a.diff(y)-6*h*h
                +Y.ground_new(b)*y*q*q+Y.ground_new(cv*a2)*y*y*q
                +Y.ground_new(2*b*a2)*y**3)
    for j in range(2*d-1,1,-1):
        e=error(A).coeff(y**(2*d+j))
        piv=error(A+y**j).coeff(y**(2*d+j))-e
        A-=Y.ground_new(e/piv)*y**j
    e=error(A).coeff(y**(2*d+1))
    piv=error(A+y,K.one).coeff(y**(2*d+1))-e
    bb=-e/piv
    A+=Y.ground_new(bb)*y
    EE=error(A,bb)
    amodel=model[2]
    def ev(f):
        expr=f.as_expr().subs({S.Symbol('u'):uv,S.Symbol('c'):cv})
        return K.from_sympy(qreduce(expr,ss).subs(TH,root))
    expected=sum((Y.ground_new(ev(v))*y**(a[0]*ss) for a,v in amodel.items()),Y.zero)
    check(f'direct y oracle d={d}, sign={sign}, u,c={uv,cv}', A==expected and bb==K.zero)
    check(f'direct y oracle d={d}: every non-residual coefficient',
          all(v==0 for (j,),v in EE.items() if not 4<=j<=2*d))


def dual_and_resolution():
    u,z,ell,beta=S.symbols('u z ell beta')
    phi=z*z+ell*u*u*z+beta*u**4
    M=S.Matrix([[u**3,0],[-z-ell*u*u,-u**3],[-beta*u,z]])
    check('symbolic Hilbert-Burch minors equal the full section generators',
          [S.expand(M.extract(rr,[0,1]).det()) for rr in ([1,2],[0,2],[0,1])]
          ==[-phi,u**3*z,-u**6])
    F5={(5,0):1,(1,2):-beta}; F4={(2,1):1,(0,2):-ell}
    def act(f,F):
        out={}
        for a,k in S.Poly(f,u,z).terms():
            for b,v in F.items():
                if all(i<=j for i,j in zip(a,b)):
                    m=tuple(j-i for i,j in zip(a,b))
                    out[m]=S.expand(out.get(m,0)+k*v)
        return {m:v for m,v in out.items() if v!=0}
    check('symbolic divided-power inverse pair annihilated by every section generator',
          all(not act(f,F) for f in (phi,u**3*z,u**6) for F in (F5,F4)))
    t=S.Symbol('t'); hf=1+t+2*t*t+2*t**3+2*t**4+t**5
    check('length-nine Hilbert numerator and socle Betti shifts',
          S.expand(hf*(1-t)*(1-t*t))==1-t**4-t**5-t**6+t**7+t**8 and hf.subs(t,1)==9)


def main():
    if hasattr(signal,'SIGALRM'):
        signal.signal(signal.SIGALRM,timeout);signal.alarm(58)
    ordinary=section(False); corrected=section(True)
    low_degree_certificate(ordinary[4])
    gj=qreduce(corrected[4].as_expr(),2)
    norm=qreduce(gj*gj.subs(TH,-TH),2)
    check('s=2 corrected gamma norm at BOTH roots',norm==S.Rational(65303503175309941,10817744456355396019200))
    check('s=2 omitted-origin-source control is detected',
          qreduce(corrected[4].as_expr()-ordinary[4].as_expr(),2)!=0)
    for ss in (2,3,4,6):
        for sign in (-1,1):
            direct_y_oracle(ss,2,3,sign,corrected if ss==2 else ordinary)
    dual_and_resolution()
    elapsed=perf_counter()-START
    check('runtime below 58 seconds',elapsed<58)
    if hasattr(signal,'SIGALRM'):signal.alarm(0)
    print(f'SUCCESS: {COUNT} checks; {elapsed:.3f} seconds. Uniform section theorem only.')

if __name__=='__main__':main()
