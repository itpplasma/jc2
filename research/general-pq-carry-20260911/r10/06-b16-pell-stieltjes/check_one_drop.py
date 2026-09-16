#!/usr/bin/env python3
"""Exact oracle for source-moment and one-drop proofs; NOT full B16 emptiness.

The all-index argument is in 04-source-moment-positivity.md.  Finite moment
checks below are regressions, never the justification for its universal scope.
"""
import sympy as S

COUNT = 0

def check(label, condition):
    global COUNT
    if not bool(condition):
        raise AssertionError(label)
    COUNT += 1

def zero(label, value):
    check(label, S.cancel(value) == 0)

def main():
    th, x, s, n = S.symbols("theta x s n")
    d = 3*th**2
    lam = 1/(4*(2*th+1))
    K = [lam]
    for j in range(1, 6):
        a = 2*j+6-8*d
        pivot = 2*lam*a-3
        rhs = 6*K[j-1] + (3*K[j-2] if j >= 2 else 0)
        rhs -= a*sum(K[i]*K[j-i] for i in range(1, j))
        rhs -= S.Rational(3, 8)*(S.binomial(4,j) if j <= 4 else 0)
        K.append(S.factor(rhs/pivot))
    zero("high pivot", 2*lam*(2*n+6-8*d)-3-(n-4*d-6*th)/(2*th+1))
    zero("last source pivot", (6-8*d)*lam-S.Rational(3,2)+3*th)
    F = sum(K[j]*x**j for j in range(6))
    denom = S.lcm([S.denom(S.cancel(k)) for k in K])
    Fnum = S.Poly(S.cancel(F*denom), x)
    fnum = Fnum.as_expr()
    direct = S.Poly(
        4*x*fnum*S.diff(fnum,x)+(6-8*d)*fnum**2
        -3*(1+x)**2*fnum*denom
        +S.Rational(3,8)*(1+x)**4*denom**2, x
    )
    for j in range(6):
        zero("independent high row "+str(j), direct.nth(j))
    H = (2985984*th**14+13436928*th**13+23887872*th**12
         +19533312*th**11+3913920*th**10-5668704*th**9
         -4778784*th**8-1342008*th**7+39096*th**6+105642*th**5
         +11139*th**4-8784*th**3-2702*th**2+198*th+123)
    den = (16*(4*th**2+2*th-1)**2*(6*th**2+3*th-2)**2
           *(6*th**2+3*th-1)**4*(12*th**2+6*th-5)
           *(12*th**2+6*th-1)**8)
    zero("exact rational Hankel gap",
         K[4]**2-K[3]*K[5]-9*(2*th+1)**2*H/den)
    posplus = [52113232,659277056,3782482216,13088979096,
               30594170229,51191448354,63324053424,58896877896,
               41428058688,21948477984,8627311296,2441166336,
               470292480,55240704,2985984]
    posminus = [64,4736,108016,1250880,8774817,40681854,
                130866624,300185784,497449728,596344032,
                511655616,305938944,120932352,28366848,2985984]
    for sign, cert in [(1,posplus),(-1,posminus)]:
        zero("positive numerator identity "+str(sign),
             H.subs(th, sign*(1+s))-sum(v*s**j for j,v in enumerate(cert)))
        check("strict numerator positivity "+str(sign), all(v>0 for v in cert))
        for fac in [4*th**2+2*th-1,6*th**2+3*th-2,
                    6*th**2+3*th-1,12*th**2+6*th-5,
                    12*th**2+6*th-1]:
            check("positive denominator shift "+str((sign,fac)),
                  all(v>0 for v in S.Poly(fac.subs(th,sign*(1+s)),s).all_coeffs()))
    f = [S.Integer(0),S.Integer(1)]
    upto = 24
    for j in range(2,upto+1):
        f.append(S.Rational(j-1,2*j-1)*sum(f[i]*f[j-i] for i in range(1,j)))
    inv = [S.Integer(1)]
    oracle = [S.Integer(0)]
    for j in range(1,upto+1):
        oracle.append(inv[j-1]/(2*j-1))
        inv.append(sum(oracle[i]*inv[j-i] for i in range(1,j+1)))
        zero("independent source coefficient "+str(j),f[j]-oracle[j])
    for j in range(2,upto):
        check("quantitative moment regression "+str(j),
              (2*j-1)**2*f[j]**2 <=
              (2*j-3)*(2*j+1)*f[j-1]*f[j+1])
        check("strict source Hankel regression "+str(j),
              f[j-1]*f[j+1] > f[j]**2)
    t,a,b,v1,v2 = S.symbols("t a b v1 v2")
    T = S.diag(a*a,b*b)
    v = S.Matrix([v1,v2])
    w = S.diag(a,b)*v
    block = S.Matrix([[v1*v1+v2*v2,w[0],w[1]],
                      [w[0],a*a,0],[w[1],0,b*b]])
    m = (v.T*(S.eye(2)-t*T).inv()*v)[0]
    zero("two-atom Schur identity",
         (S.eye(3)-t*block).inv()[0,0]-1/(1-t*m))
    y,A,Ap,b0,R = S.symbols("y A Ap b0 R")
    E = 6*(A-R/4-b0*y/6)**2-4*y*A*Ap-b0**2*y*y/6+b0*y*R-6*b0**2*y**3
    zero("first q-dependent term",S.expand(E-E.subs(R,0))-((-3*A+3*b0*y/2)*R+3*R*R/8))
    z1,z2,z3,alpha = S.symbols("z1 z2 z3 alpha", nonzero=True)
    zero("complex parameter cancels",((z1*alpha**3)*(z3*alpha**5))/(z2*alpha**4)**2-z1*z3/z2**2)
    print(f"PASS: {COUNT} exact checks. Uniform scope comes from the symbolic proofs.")
    print("Full multisupport m0=0 B16 emptiness is NOT proved by this checker.")

if __name__ == "__main__":
    main()
