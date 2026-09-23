"""Independent reviewer oracle (different code path from check_danielewski.py).

1. Corner algebra: for P=u^-r(A0(u)+u^k w^e), Q=u^-s compute dP^dQ and its
   (u,w) orders; then solve adjunction K.Mbar=b-2=(e-1)(-b)+A for k.
2. Danielewski Y={xz=y(y-1)} over F_p: brute-force point counts
   |Y|=p^2+p, |L1|=p, phi:F_p^2 -> Y\\L1 bijective, gradient never zero on Y.
3. SP4' divisibility: o | mu, e, Delta_y and mu-1=e+sum Delta_y force o=1
   (enumerated over small admissible data).
"""
import itertools, random
import sympy as sp

u, w, b = sp.symbols('u w b')
ok = True
random.seed(3)
for _ in range(20):
    r = random.randint(2, 6); s = random.randint(r + 1, 11)
    if sp.gcd(r, s) != 1:
        continue
    e = random.randint(2, 6); k = random.randint(0, 15)
    A0 = 1 + 3*u + 5*u**2
    P = u**(-r)*(A0 + u**k*w**e); Q = u**(-s)
    jac = sp.simplify(sp.diff(P, u)*sp.diff(Q, w) - sp.diff(P, w)*sp.diff(Q, u))
    # expected: s*e*u^(k-r-s-1) w^(e-1)
    ok &= sp.simplify(jac - s*e*u**(k-r-s-1)*w**(e-1)) == 0
    # adjunction: A = k-r-s-1 must equal e*b-2  <=>  k = e*b+r+s-1
    A = k - r - s - 1
    kb = sp.solve(sp.Eq(b - 2, (e - 1)*(-b) + A), b)
    if kb and kb[0].is_integer:
        ok &= (k == e*kb[0] + r + s - 1)
print('corner Jacobian order and adjunction k=eb+r+s-1:', ok)

def dan(p):
    Y = [(x, y, z) for x in range(p) for y in range(p) for z in range(p)
         if (x*z - y*(y-1)) % p == 0]
    L1 = [(x, y, z) for (x, y, z) in Y if x == 0 and y == 1]
    img = {(a % p, a*t % p, t*(a*t-1) % p) for a in range(p) for t in range(p)}
    YmL1 = set(Y) - set(L1)
    sing = [(x, y, z) for (x, y, z) in Y if z % p == 0 and (2*y-1) % p == 0 and x % p == 0]
    return len(Y) == p*p+p, len(L1) == p, img == YmL1 and len(img) == p*p, sing == []
for p in (5, 7, 11, 13):
    print('F_%d |Y|=p^2+p, |L1|=p, phi bijective onto Y\\L1, smooth:' % p, dan(p))

bad = 0
for mu in range(3, 25):
    for e in range(2, mu):
        for n in range(0, 4):
            for Ds in itertools.combinations_with_replacement(range(0, mu), n):
                if mu - 1 != e + sum(Ds):
                    continue
                for o in range(2, mu + 1):
                    if mu % o == 0 and e % o == 0 and all(D % o == 0 for D in Ds):
                        bad += 1
print('SP4\' counterexamples to o=1 (expect 0):', bad)
