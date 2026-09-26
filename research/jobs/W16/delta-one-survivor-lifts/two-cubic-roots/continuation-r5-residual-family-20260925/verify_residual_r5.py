"""Exact sample checks for the all-n residual two-cubic construction."""
import sympy as sp


def check(n=2, a=-1, b=2):
    s = sp.symbols("s")
    p, q, w = 4*n, 10*n, 6*n+2
    N, ell = (9*n+3)//4, 12*n-2-2*((9*n+3)//4)
    S, Delta, m = a+b, b-a, sp.Rational(a+b, 2)
    R = (s-a)**3*(s-b)**3
    A0, B0, G0 = R**(2*n), R**(5*n), R**(3*n+1)
    A1 = p*(s-a)**N*(s-b)**N*(s-m)**ell
    c1 = sp.Poly(A1, s).coeff_monomial(s**(12*n-3))
    A2 = (sp.Rational(p*(p-1),2)*s**(12*n-4)
          + ((p-1)*c1+3*n*p*(p-1)*S)*s**(12*n-5))
    B1 = sp.Rational(5,2)*R**(3*n)*A1
    B2 = sp.Rational(5,2)*R**(3*n)*A2+sp.Rational(15,8)*R**n*A1**2

    # Exact H_(p-2), H_(q-2) caps.
    KP = sp.expand(s**4*A2-(p-1)*s**2*A1+sp.Rational(p*(p-1),2)*A0)
    KQ = sp.expand(s**4*B2-(q-1)*s**2*B1+sp.Rational(q*(q-1),2)*B0)
    assert sp.degree(KP,s) <= 3*p-2 and sp.degree(KQ,s) <= 3*q-2

    # Exact same-array J1/J2 rows; eta=1, kappa=-2n.
    kappa = -2*n
    Z = -4*(s-m)/(Delta**2*(s-a)**2*(s-b)**2)
    G1 = sp.cancel(G0*Z+sp.Rational(w,p)*(G0/A0)*A1)
    G2 = sp.cancel(R**(3*n)*(sp.Rational(6*n+1,4*n)*A1*Z/R**(2*n-1)
          +sp.Rational(w,p)*sp.Rational(n+1,4*n)*A1**2/R**(4*n-1))
          +sp.Rational(w,4*n)*R**(n+1)*A2)
    J1 = ((w-1)*sp.diff(A0,s)*G1-p*A0*sp.diff(G1,s)
          +w*sp.diff(A1,s)*G0-(p-1)*A1*sp.diff(G0,s)-2*kappa*B0)
    J2 = ((w-2)*sp.diff(A0,s)*G2-p*A0*sp.diff(G2,s)
          +(w-1)*sp.diff(A1,s)*G1-(p-1)*A1*sp.diff(G1,s)
          +w*sp.diff(A2,s)*G0-(p-2)*A2*sp.diff(G0,s)-2*kappa*B1)
    assert sp.cancel(J1)==0 and sp.cancel(J2)==0
    assert sp.denom(G1)==1 and sp.denom(G2)==1

    # Independent exact power-row coefficient oracles. Set A3=A4=A5=0.
    # First oracle: raw coefficient convolution in A^5 and B^2.
    rhs = [A0**5,
           5*A0**4*A1,
           5*A0**4*A2+10*A0**3*A1**2,
           20*A0**3*A1*A2+10*A0**2*A1**3,
           10*A0**3*A2**2+30*A0**2*A1**2*A2+5*A0*A1**4,
           30*A0**2*A1*A2**2+20*A0*A1**3*A2+A1**5]
    B = [B0]
    for k in range(1,6):
        inner = sum(B[i]*B[k-i] for i in range(1,k))
        B.append(sp.cancel((rhs[k]-inner)/(2*B0)))

    # Second oracle: truncated binomial coefficient of (1+Xz+Yz^2)^(5/2).
    X, Y = A1/A0, A2/A0
    c = [sp.S.One, sp.Rational(5,2)*X,
         sp.Rational(5,2)*Y+sp.Rational(15,8)*X**2,
         sp.Rational(15,4)*X*Y+sp.Rational(5,16)*X**3,
         sp.Rational(15,8)*Y**2+sp.Rational(15,16)*X**2*Y-sp.Rational(5,128)*X**4,
         sp.Rational(15,16)*X*Y**2-sp.Rational(5,32)*X**3*Y+sp.Rational(3,256)*X**5]
    for k in range(1,6):
        assert sp.cancel(B[k]-B0*c[k])==0, f"binomial oracle mismatch k={k}"
    assert sp.cancel(B[1]-B1)==0 and sp.cancel(B[2]-B2)==0
    for k in range(1,5):
        assert sp.denom(B[k])==1

    pole = 15*n-5*N
    assert pole>0 and sp.binomial(sp.Rational(5,2),5)==sp.Rational(3,256)
    for r in (a,b):
        assert sp.limit((s-r)**pole*B[5],s,r)!=0
        assert sp.limit((s-r)**(pole+1)*B[5],s,r)==0
    return N, ell, -pole


if __name__ == "__main__":
    print("PASS exact n=2 sample:", check())
    print("LIMIT: the all-n valuation proof gives R1--R4 polynomial and an unavoidable R5 pole")
