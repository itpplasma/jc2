# Exact checks of the surface Y_e (q = x), its second chart and the graded form of
# the Jacobian, for e = 2, 3, 4.  Output: structure.log.
#
#   A_e = {f in K[x,y] : f(1/t, t^e + w t^(e+1)) in K[t,w]},  w = x^(e+1) y - x, z = x^e y.
#   (1) basis of A_e: x^i y^k (0 <= i <= e k) and w^n z^k (n >= 1), checked by linear algebra
#       up to total degree DEG over QQ and over GF(2), GF(3);
#   (2) D = w^e d/dz is a locally nilpotent derivation of A_e;
#   (3) gamma = exp(-D); a = gamma^* x, b = gamma^* y; inverse x = a/h, y = (b + (Z-1)^e) h^e,
#       h = 1 + a^e (Z-1)^(e-1), Z = a^e b; dx^dy = c_e h^(e-1) da^db;
#   (4) J(a^m F(Z), a^n G(Z)) = a^(m+n+e-1) (m F G' - n F' G).
import itertools

def basis_check(e, DEG, K):
    R = PolynomialRing(K, 'x,y'); x, y = R.gens()
    S = PolynomialRing(K, 't,w'); t, w = S.gens()
    L = FractionField(S)
    mons = [x**i*y**k for i in range(DEG+1) for k in range(DEG+1-i)]
    # columns: Laurent coefficients of f(1/t, t^e + w t^(e+1)) at negative t-powers
    subs = [L(m(1/t, t**e + w*t**(e+1))) for m in mons]
    keys = set(); data = []
    for f in subs:
        num = f.numerator(); den = f.denominator()   # den = t^d
        d = den.degree(t); assert den == t**d
        coeffs = {}
        for (a_, b_), c in num.dict().items():
            if a_ - d < 0:
                coeffs[(a_-d, b_)] = c; keys.add((a_-d, b_))
        data.append(coeffs)
    keys = sorted(keys)
    Mt = matrix(K, len(mons), len(keys), lambda i, j: data[i].get(keys[j], 0))
    dimA = len(mons) - Mt.rank()
    # predicted: monomials x^i y^k with i <= e k, plus w^n z^k (n >= 1) of degree <= DEG
    pred = sum(1 for i in range(DEG+1) for k in range(DEG+1-i) if i <= e*k)
    pred += sum(1 for n in range(1, DEG+1) for k in range(DEG+1) if n*(e+2) + k*(e+1) <= DEG)
    # and these elements really lie in A and are independent
    wxy = x**(e+1)*y - x; zxy = x**e*y
    els = [x**i*y**k for i in range(DEG+1) for k in range(DEG+1-i) if i <= e*k]
    els += [wxy**n*zxy**k for n in range(1, DEG+1) for k in range(DEG+1) if n*(e+2)+k*(e+1) <= DEG]
    inA = all(L(f(1/t, t**e + w*t**(e+1))).denominator() == 1 for f in els)
    V = matrix(K, [[f.monomial_coefficient(m) for m in mons] for f in els])
    return dimA, pred, inA, V.rank() == len(els)

def lnd_check(e):
    R = PolynomialRing(QQ, 'x,y'); x, y = R.gens()
    w = x**(e+1)*y - x; z = x**e*y
    Dx = -x**2*w**(e-1); Dy = (z-1)**(e-1)*((e+1)*z - 1)
    D = lambda f: Dx*f.derivative(x) + Dy*f.derivative(y)
    gens = [x**k*y for k in range(e+1)] + [w]
    S = PolynomialRing(QQ, 't,u'); t, u = S.gens(); L = FractionField(S)
    inA = lambda f: L(f(1/t, t**e + u*t**(e+1))).denominator() == 1
    ok_w = (D(w) == 0) and (D(z) == w**e)
    ok_in = all(inA(D(g)) for g in gens)
    nil = []
    for g in gens:
        f = g; k = 0
        while f != 0 and k < 4*e+4:
            f = D(f); k += 1
        nil.append(k)
    return ok_w, ok_in, nil

def chart_check(e, K=QQ):
    R = PolynomialRing(K, 'x,y'); x, y = R.gens(); F = FractionField(R)
    w = F(x**(e+1)*y - x); z = F(x**e*y)
    a = w/(z - w**e - 1)                       # gamma^* x
    b = (z - w**e)*(z - w**e - 1)**e/w**e      # gamma^* y
    T = PolynomialRing(K, 'a,b'); A_, B_ = T.gens()
    Z = A_**e*B_; h = 1 + A_**e*(Z-1)**(e-1)
    xab = A_/h; yab = (B_ + (Z-1)**e)*h**e
    inv1 = F(xab.numerator()(a, b))/F(xab.denominator()(a, b)) == F(x)
    inv2 = F(yab(a, b)) == F(y)
    FT = FractionField(T)
    xab = FT(xab); yab = FT(yab)
    Jab = xab.derivative(A_)*yab.derivative(B_) - xab.derivative(B_)*yab.derivative(A_)
    c = Jab/h**(e-1)
    # A in the (a,b) chart: the generators y, xy, ..., x^e y, w written in (a,b) satisfy the
    # membership test of A_e in the variables (a,b), and gamma^* of the generators,
    # b, ab, ..., a^e b, a^(e+1) b - a, written in (x,y), satisfy it in (x,y).
    S = PolynomialRing(K, 't,u'); t, u = S.gens(); L = FractionField(S)
    def inA(f, v1, v2):
        f = FractionField(f.parent())(f)
        if f.denominator() != 1: return False
        g = f.numerator()
        return L(g(1/t, t**e + u*t**(e+1))).denominator() == 1
    gens_ab = [xab**k*yab for k in range(e+1)] + [xab**(e+1)*yab - xab]
    gens_xy = [a**k*b for k in range(e+1)] + [a**(e+1)*b - a]
    same = all(inA(g, A_, B_) for g in gens_ab) and all(inA(g, x, y) for g in gens_xy)
    # b = gamma^* y lies in A (polynomial in x,y)
    bpoly = b.denominator() == 1
    return inv1, inv2, c, same, bpoly, h

def weight_check(e):
    T = PolynomialRing(QQ, 'a,b'); a, b = T.gens()
    U = PolynomialRing(QQ, 'Z'); Zv = U.gen()
    ok = True
    for m, n in [(3, -2), (1, 0), (-4, 2), (2, 2), (0, -5)]:
        F = U.random_element(3); G = U.random_element(3)
        FF = F(a**e*b); GG = G(a**e*b)
        P = a**m*FF if m >= 0 else None
        # use Laurent: multiply by a^big and compare
        sh = 10
        P = a**(m+sh)*FF; Q = a**(n+sh)*GG
        J = P.derivative(a)*Q.derivative(b) - P.derivative(b)*Q.derivative(a)
        # J(a^(m+sh)F, a^(n+sh)G) = a^(m+n+2sh+e-1)((m+sh) F G' - (n+sh) F' G)
        rhs = a**(m+n+2*sh+e-1)*(((m+sh)*F*G.derivative() - (n+sh)*F.derivative()*G)(a**e*b))
        ok = ok and (J == rhs)
    return ok

for e in [2, 3, 4]:
    print('==== e =', e)
    for K in [QQ, GF(2), GF(3)]:
        DEG = {2: 9, 3: 10, 4: 11}[e]
        dimA, pred, inA, indep = basis_check(e, DEG, K)
        print('  basis of A_e up to degree', DEG, 'over', K, ': dim', dimA, 'predicted', pred,
              'elements in A:', inA, 'independent:', indep)
    ok_w, ok_in, nil = lnd_check(e)
    print('  D = w^e d/dz: D(w)=0 and D(z)=w^e:', ok_w, ' D(generators) in A:', ok_in,
          ' D-nilpotency orders on y, xy, ..., x^e y, w:', nil)
    for K in [QQ, GF(2), GF(3), GF(5)]:
        inv1, inv2, c, same, bpoly, h = chart_check(e, K)
        print('  over', K, ': inverse x = a/h:', inv1, ' y = (b+(Z-1)^e) h^e:', inv2)
        print('    h =', h)
        print('    dx^dy / (h^(e-1) da^db) =', c)
        print('    A = K[b, ab, ..., a^e b, a^(e+1) b - a] in the (a,b) chart (both inclusions):', same)
        print('    b = gamma^* y is a polynomial in x, y:', bpoly)
    print('  weight formula J(a^m F, a^n G) = a^(m+n+e-1)(m F G\' - n F\' G):', weight_check(e))
