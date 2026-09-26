"""Independent reviewer oracle (different code path from check_hm_models.py).

(1) Global compactification test of k=e*b+r+s-1 with an honest projective corner:
    source (x,y) -> (p,q)=(x,y^e) (ramified with index e along M={y=0}),
    then a target automorphism (P,Q)=(q+p^3, p+(q+p^3)^2) (Jac=-1), so r=3, s=6.
    Source P2 corner at [1:0:0]: u=1/x, w=y/x; Mbar={w=0}, Mbar^2=+1 (b=-1).
    Also after n boundary-only blowups at the corner (w0=u^n w_n, y=w0/u), b=n-1; n=0 is P2 itself.
    Compute D = P - Q^(r/s) A0(Q^(-1/s)) (A0 read off on w=0) as a series; its
    lowest term must be c*w^e*u^(k-r) with k=e*b+r+s-1. No adjunction is assumed.
(2) Danielewski-type Y={xz=prod_{i=0}^{hM}(y-i)} at hM=4 over F_13, pure ints:
    |Y(F_p)|=p^2+hM*p (chi(Y)=1+hM analogue), missing lines pairwise disjoint.
"""
import sympy as sp
u, w, v = sp.symbols('u w v', positive=True)

def corner(e, n, order=19):
    r, s = 3, 6
    x = 1/u; y = w*u**(n-1)  # after n corner blowups: w0 = u^n w, y = w0/u; b = n-1
    p, q = x, y**e
    P = q + p**3; Q = p + (q + p**3)**2
    # Q^(-1/s) = u' ; A0 from w=0: P|_{w=0} * u'^r as a function of u'
    Qn = sp.expand(Q*u**s)            # unit in u,w
    uprime = u*Qn**sp.Rational(-1, s)
    # A0(u') on Mbar: P|_{w=0} = u'^-r A0(u'); u'|_{w=0} = u*(Qn|_{w=0})^(-1/s)
    Qn0 = Qn.subs(w, 0)
    # invert u' = u*Qn0(u)^(-1/6) as a series u = U(v)
    ser = sp.series(u*Qn0**sp.Rational(-1, s), u, 0, order).removeO()
    U = v
    for _ in range(order):
        U = sp.expand(v - (ser.subs(u, U) - U))
        U = sp.series(U, v, 0, order).removeO()
    A0 = sp.series((P.subs(w, 0)*uprime.subs(w, 0)**r).subs(u, U), v, 0, order).removeO()
    D = P*uprime**r - A0.subs(v, uprime)     # = u'^k w^e * unit if the claim holds
    Ds = sp.expand(sp.series(sp.expand(D), u, 0, order).removeO())
    Ds = sp.expand(sp.series(Ds, w, 0, e + 3).removeO())  # unit in w may be non-polynomial
    terms = sp.Poly(Ds, u, w).terms()
    kmin = min(m[0] for m, c in terms)
    low = sum(c*w**m[1] for m, c in terms if m[0] == kmin)   # coefficient of u^kmin
    lw = sp.Poly(low, w)
    wmin = min(m[0] for m, c in lw.terms())
    b = n - 1
    kpred = e*b + r + s - 1
    ok = kmin == kpred and wmin == e      # D = u^k w^e * unit
    return e, n, kmin, kpred, sp.factor(low), ok

def dan(hM, p=13):
    Y = [(X, Yv, Z) for X in range(p) for Yv in range(p) for Z in range(p)
         if (X*Z - __import__('math').prod(Yv - i for i in range(hM + 1))) % p == 0]
    lines = [[P for P in Y if P[0] == 0 and P[1] == i] for i in range(1, hM + 1)]
    disjoint = all(not set(a) & set(b) for a in lines for b in lines if a is not b)
    return len(Y) == p*p + hM*p and all(len(L) == p for L in lines) and disjoint

if __name__ == '__main__':
    allok = True
    for e in (1, 2, 3):
        for n in (0, 1, 2, 3):
            res = corner(e, n)
            allok &= res[-1]
            print('e=%d blowups=%d kmin=%d kpred=%d low=%s ok=%s' % res)
    d = dan(4); allok &= d
    print('Danielewski hM=4 over F_13:', d)
    print('ALL', 'PASS' if allok else 'FAIL')
