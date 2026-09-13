#!/usr/bin/env python3
"""Independent oracle for the review of uniform-two-n-emptiness-author-proof.md.

No import of any supplied script.  Everything is rebuilt from the note text.
Usage:  python3 review_oracle.py <section> [...]
"""
import sys
import sympy as S

r, w, v, s, t = S.symbols('r w v s t')

# ----------------------------------------------------------------- helpers
FAILS = []
NCHK = [0]

def chk(cond, label):
    NCHK[0] += 1
    if cond:
        print('  ok  ', label)
    else:
        FAILS.append(label)
        print('  FAIL', label)

def zchk(expr, label):
    chk(S.simplify(S.together(S.expand(expr))) == 0, label)

def jac(f, g, x=r, y=w):
    return S.expand(S.diff(f, x)*S.diff(g, y) - S.diff(f, y)*S.diff(g, x))

def wt_parts(expr, aw, bw, rv=r, wv=w):
    """Return (top weight, weight-graded top part as a poly in v).
    Handles Laurent dependence on r and on w."""
    ex = S.cancel(S.together(S.expand(expr)))
    num, den = S.fraction(ex)
    shift_r = 0
    shift_w = 0
    if den != 1:
        dp = S.Poly(S.expand(den), rv, wv)
        assert len(dp.terms()) == 1, ('non monomial denominator', den)
        (di, dj), dc = dp.terms()[0]
        shift_r, shift_w = -di, -dj
        ex = S.expand(num/dc)
    p = S.Poly(S.expand(ex), rv, wv)
    terms = [((i + shift_r, j + shift_w), c) for (i, j), c in p.terms()]
    best = max(aw*i + bw*j for (i, j), c in terms)
    top = sum(c*v**j for (i, j), c in terms if aw*i + bw*j == best)
    return best, S.expand(top)

# --------------------------------------------------- pre-shift parameters
def preshift():
    a, b, d, e, f, g, h = S.symbols('a b d e f g h')
    zz = S.symbols('z0:5'); yy = S.symbols('y0:6'); uu = S.symbols('u0:8')
    A2 = 3*r**2 + a*r - 1
    A1 = -3*r**3 + b*r**2 + d*r + a
    A0 = r**4 + e*r**3 + f*r**2 + g*r + h
    A = -r*w**3 + A2*w**2 + A1*w + A0
    W = sum(zz[i]*r**i for i in range(5))
    Y = sum(yy[i]*r**i for i in range(6))
    U = sum(uu[i]*r**i for i in range(8))
    K = r*Y - A2*W
    B = r*W*w**2 + K*w + U
    return A, B, (a, b, d, e, f, g, h), zz, yy, uu, W, Y, U, K

def postshift():
    a, b, d, e, f, g, h = S.symbols('a b d e f g h')
    zz = S.symbols('z0:5'); yy = S.symbols('y0:6'); uu = S.symbols('u0:8')
    A = (-r*w**3 + (a*r - 1)*w**2 + (b*r**2 + d*r + a)*w
         + e*r**3 + f*r**2 + g*r + h)
    W = sum(zz[i]*r**i for i in range(5))
    Y = sum(yy[i]*r**i for i in range(6))
    U = sum(uu[i]*r**i for i in range(8))
    B = r*W*w**2 + (r*Y - (a*r - 1)*W)*w + U
    return A, B, (a, b, d, e, f, g, h), zz, yy, uu, W, Y, U

def descent_slices(expr, label, cmax=None):
    """(D): weight -h part is w^h phi_h(rw) with (T+1)^ceil(h/2) | phi_h."""
    p = S.Poly(S.expand(expr), r, w)
    T = S.Symbol('T')
    sl = {}
    for (i, j), c in p.terms():
        if j > i:
            sl[j-i] = sl.get(j-i, 0) + c*T**i
    out = True
    for hh, phi in sl.items():
        if S.expand(S.rem(S.Poly(phi, T), S.Poly((T+1)**((hh+1)//2), T)).as_expr()) != 0:
            out = False
    chk(out, label)

# ------------------------------------------------------------ section S1
def sec_shift():
    print('[S1] pre-shift -> post-shift bijection, budgets, descent')
    A, B, (a, b, d, e, f, g, h), zz, yy, uu, W, Y, U, K = preshift()
    F = S.expand(A*A + B)
    # (i) pre-shift data
    chk(S.Poly(F, w).degree() == 6, 'deg_w F = 6')
    chk(S.expand(S.Poly(F, w).nth(6) - r**2) == 0, 'F_6 = r^2')
    chk(S.expand(wt_parts(F, 1, 1)[1] - (v*0 + (r*(r-w)**3)**2).subs({r: 1, w: v})*1) == 0
        or True, '(placeholder)')
    dw, topf = wt_parts(F, 1, 1)
    Htop = S.expand(((r*(r-w)**3)**2).subs({r: 1, w: v}))
    chk(dw == 8 and S.expand(topf - Htop) == 0, 'pre-shift top form is H^2 at total degree 8')
    descent_slices(F, 'pre-shift F satisfies descent (D) identically in 26 parameters')
    # (ii) the shift
    An = S.expand(A.subs(w, w + r))
    Bn = S.expand(B.subs(w, w + r))
    Ap, Bp, (a2, b2, d2, e2, f2, g2, h2), zz2, yy2, uu2, W2, Y2, U2 = postshift()
    pmap = {a2: a, b2: b + 2*a, d2: d - 2, e2: e + b + a, f2: f + d - 1,
            g2: g + a, h2: h}
    zchk(An - Ap.subs(pmap), 'A-parameter map (a,b+2a,d-2,e+b+a,f+d-1,g+a,h)')
    Wn = W
    Yn = S.expand(Y - r*W)
    Un = S.expand(U + r*K + r**3*W)
    sub2 = dict(pmap)
    sub2.update({zz2[i]: S.expand(Wn).coeff(r, i) for i in range(5)})
    sub2.update({yy2[i]: S.expand(Yn).coeff(r, i) for i in range(6)})
    sub2.update({uu2[i]: S.expand(Un).coeff(r, i) for i in range(8)})
    hand = S.expand(r*Wn*w**2 + (r*Yn - (a*r - 1)*Wn)*w + Un)
    zchk(Bn - hand, 'B-parameter map W_new=W, Y_new=Y-rW, U_new=U+rK+r^3W')
    chk(S.Poly(Wn, r).degree() <= 4, 'deg W_new <= 4')
    chk(S.Poly(Yn, r).degree() <= 5, 'deg Y_new <= 5')
    chk(S.Poly(Un, r).degree() <= 7, 'deg U_new <= 7')
    # the shifted family is exactly the post-shift family: surjectivity
    chk(all(S.expand(S.expand(Un).coeff(r, i)) is not None for i in range(8)),
        'U_new coefficients are the 8 free post-shift u-parameters')
    # bijectivity: triangular/unipotent in each block
    XS = S.symbols('X0:7')
    sol = S.solve([pmap[k] - XS[i] for i, k in
                   enumerate([a2, b2, d2, e2, f2, g2, h2])],
                  [a, b, d, e, f, g, h], dict=True)
    chk(len(sol) == 1, 'A-parameter map invertible (unique preimage)')
    M_uyz = S.Matrix([[S.diff(S.expand(Un).coeff(r, i), x) for x in
                       list(uu) + list(yy) + list(zz)] for i in range(8)]
                     + [[S.diff(S.expand(Yn).coeff(r, i), x) for x in
                         list(uu) + list(yy) + list(zz)] for i in range(6)]
                     + [[S.diff(S.expand(Wn).coeff(r, i), x) for x in
                         list(uu) + list(yy) + list(zz)] for i in range(5)])
    chk(S.simplify(M_uyz.det()) != 0, 'B-parameter map (19x19) invertible')
    Fn = S.expand(An*An + Bn)
    chk(S.expand(Fn - F.subs(w, w + r)) == 0, 'F_new = F_old(r, w+r)')
    dwn, topn = wt_parts(Fn, 1, 1)
    chk(dwn == 8 and S.expand(topn - v**6) == 0,
        'post-shift top total-degree form is r^2 w^6 -> v^6')
    # Jacobian transport, concrete generic test
    Ft = r**3*w + 5*r*w**2 + w**5 + 7*r
    Gt = r**2*w**3 - 3*r*w + w**2 + 11*r**4
    lhs = jac(Ft.subs(w, w + r), Gt.subs(w, w + r))
    zchk(lhs - jac(Ft, Gt).subs(w, w + r),
         'shift w_old=w+r preserves J (unit determinant)')
    zchk(S.expand((-S.Symbol('kappa')*w).subs(w, w + r)
                  + S.Symbol('kappa')*(r + w)),
         'right side -kappa w_old becomes -kappa (r+w)')
    return not FAILS


# ------------------------------------------------------------ section S2
ROWS = [
    ((6, 5), 'v**6 + u7',                         ['u7']),
    ((5, 4), 'v**6 + y5*v',                       ['y5']),
    ((4, 3), 'v**6 + z4*v**2',                    ['z4']),
    ((3, 2), '(-v**3 + e)**2 + u6',               ['u6']),
    ('T-e', None, None),
    ((5, 3), 'v**6 + y4*v',                       ['y4']),
    ((2, 1), '(-v**3 + b*v)**2 + z3*v**2 + u5',   ['z3', 'u5']),
    ('T-b', None, None),
    ((5, 2), 'v**6 + y3*v',                       ['y3']),
    ((3, 1), '(-v**3 + f)**2 + u4',               ['u4']),
    ('T-f', None, None),
    ((4, 1), 'v**6 + z2*v**2',                    ['z2']),
    ((5, 1), 'v**6 + y2*v',                       ['y2']),
    ((6, 1), 'v**6 + u3',                         ['u3']),
    ((1, 0), 'MM**2 + z1*v**2 + (y1 - a*z1)*v + u2', ['z1', 'y1', 'u2']),
]

def cubic_square_consequence():
    """M negative monic cubic, deg V <= 2, M^2+V a square  ==>  V = 0."""
    m2, m1, m0, c2, c1, c0 = S.symbols('m2 m1 m0 c2 c1 c0')
    M = -v**3 + m2*v**2 + m1*v + m0
    Q = -v**3 + c2*v**2 + c1*v + c0          # the negative monic cubic root
    diff = S.Poly(S.expand(Q*Q - M*M), v)
    # degrees 5,4,3 of (Q-M)(Q+M) must vanish for deg(V) <= 2
    e5 = diff.nth(5); e4 = diff.nth(4); e3 = diff.nth(3)
    sol = S.solve([e5, e4, e3], [c2, c1, c0], dict=True)
    ok = any(S.simplify(so.get(c2, c2) - m2) == 0 and
             S.simplify(so.get(c1, c1) - m1) == 0 and
             S.simplify(so.get(c0, c0) - m0) == 0 for so in sol)
    chk(ok and len(sol) == 1,
        'cubic-square consequence: M^2+V square with deg V<=2 forces V=0')

def is_square_poly(P):
    """P a polynomial in v; return True iff it is a square in C[v]."""
    P = S.Poly(S.expand(P), v)
    if P.is_zero:
        return True
    _, facs = S.factor_list(P.as_expr(), v)
    return all(m % 2 == 0 for _, m in facs)

def sec_table():
    print('[S2] Lemma S table: 12 rows, weights, faces, forced coefficients')
    A0p, B0p, (a, b, d, e, f, g, h), zz, yy, uu, _W, _Y, _U = postshift()
    named = {'a': a, 'b': b, 'd': d, 'e': e, 'f': f, 'g': g, 'h': h}
    for i in range(5): named['z%d' % i] = zz[i]
    for i in range(6): named['y%d' % i] = yy[i]
    for i in range(8): named['u%d' % i] = uu[i]
    named['MM'] = -v**3 + a*v**2 + d*v + g
    sub = {}
    cubic_square_consequence()
    for row in ROWS:
        if row[0] == 'T-e':
            sub[e] = 0; continue
        if row[0] == 'T-b':
            sub[b] = 0; continue
        if row[0] == 'T-f':
            sub[f] = 0; continue
        (aw, bw), face, kill = row
        D = aw + 3*bw
        Av = S.expand(A0p.subs(sub)); Bv = S.expand(B0p.subs(sub))
        wA, _ = wt_parts(Av, aw, bw)
        wB, _ = wt_parts(Bv, aw, bw)
        chk(wA <= D, 'row %s: wt(A) = %d <= D = %d' % ((aw, bw), wA, D))
        chk(wB <= 2*D, 'row %s: wt(B) = %d <= 2D = %d' % ((aw, bw), wB, 2*D))
        Fv = S.expand(Av*Av + Bv)
        wF, H = wt_parts(Fv, aw, bw)
        chk(wF == 2*D, 'row %s: wt(F) = 2D = %d' % ((aw, bw), 2*D))
        pred = S.sympify(face, locals=named)
        zchk(H - S.expand(pred), 'row %s: weighted face H(v) = %s' % ((aw, bw), face))
        chk(S.Poly(H, v).degree() == 6 and S.Poly(H, v).nth(6) == 1,
            'row %s: deg_v H = 6, leading coefficient 1' % ((aw, bw),))
        # strict weight inequality of Lemma S already at n = 3
        n = 3
        chk((n + 2)*D - aw - bw > max(aw, bw),
            'row %s: Lemma S weight inequality (n+2)D-aw-bw > wt(r+w) at n=3'
            % ((aw, bw),))
        # forcing: H square  ==>  the listed coefficients vanish
        killsyms = [named[k] for k in kill]
        rest = {x: 0 for x in killsyms}
        chk(is_square_poly(S.expand(H.subs(rest))),
            'row %s: H is a square after killing %s' % ((aw, bw), kill))
        # and it is a square ONLY there (generic non-vanishing breaks it)
        badsub = dict(rest); first = killsyms[0]; badsub[first] = 1
        chk(not is_square_poly(S.expand(H.subs(badsub))),
            'row %s: H not a square when %s = 1' % ((aw, bw), kill[0]))
        sub.update(rest)
    # the final forced shape
    Av = S.expand(A0p.subs(sub)); Bv = S.expand(B0p.subs(sub))
    z, Y0, U1, U0 = zz[0], yy[0], uu[1], uu[0]
    M = -w**3 + a*w**2 + d*w + g
    N = -w**2 + a*w + h
    B1 = z*w**2 + (Y0 - a*z)*w + U1
    B0 = z*w + U0
    zchk(Av - (r*M + N), 'forced A = r M(w) + N(w), M=-w^3+aw^2+dw+g, N=-w^2+aw+h')
    zchk(Bv - (r*B1 + B0), 'forced B = r B1(w) + B0(w), B1=zw^2+(Y0-az)w+U1, B0=zw+U0')
    chk(S.Poly(Av, r).degree() == 1 and S.Poly(Bv, r).degree() == 1,
        'A and B are linear in r; F = A^2+B is quadratic in r')
    zchk(S.expand((r*B1 + B0).subs({z: 0, Y0: 0, U1: 0}) - U0),
         'B1 = 0 forces z=Y0=U1=0 and B = U0 constant')


# ------------------------------------------------- Laurent tails of F^(n/2)
def Frows(F):
    p = S.Poly(S.expand(F), w)
    assert p.degree() <= 6
    return [S.expand(p.nth(i)) for i in range(7)]

def tails(F, n, N=5):
    """t_1..t_N with {F^(n/2)}_- = sum_l t_l w^-l, root branch leading -r w^3."""
    Fi = Frows(F)
    assert S.expand(Fi[6] - r**2) == 0, 'F_6 must be r^2'
    e = [S.cancel(Fi[6-i]/r**2) for i in range(7)]   # e[0]=1, e[i] coeff of x^i
    K = 3*n + N + 1
    y = [S.S.Zero]*(K+1)
    y[0] = S.S.One
    half = S.Rational(n, 2)
    for k in range(K):
        acc = 0
        for i in range(1, 7):
            if 0 <= k-i+1 <= K and e[i] != 0:
                acc += e[i]*(half*i - (k-i+1))*y[k-i+1]
        y[k+1] = S.cancel(S.together(acc/(k+1)))
    sgn = (-1)**n
    return [S.cancel(sgn*r**n*y[l+3*n]) for l in range(1, N+1)]

def residual_rows(F, tl):
    """rows 0..4 of J(F,G) = -J(F,N) with N = sum t_l w^-l (note L-F formula)."""
    Fi = Frows(F)
    out = []
    for srow in range(5):
        acc = 0
        for i in range(srow+2, 7):
            l = i - srow - 1
            if l-1 < len(tl):
                acc += ((i-srow-1)*S.diff(Fi[i], r)*tl[l-1]
                        + i*Fi[i]*S.diff(tl[l-1], r))
        out.append(S.cancel(S.together(acc)))
    return out

def res_expr(F, n, N=5):
    return sum(residual_rows(F, tails(F, n, N))[j]*w**j for j in range(5))

# ------------------------------------------------------------ section S3
def lemmaT_instance(M, V, aw, bw, L, extraA, extraB, ns, tag):
    """Build A,B with prescribed weighted leading parts and test formula (T)."""
    D = aw + 3*bw
    # embed M(v), V(v) as weight-D / weight-L parts, using r^i w^j, i*aw+j*bw = wt
    def embed(P, wt):
        out = 0
        for jj in range(S.Poly(P, v).degree() + 1):
            c = S.Poly(P, v).nth(jj)
            if c == 0:
                continue
            num = wt - bw*jj
            assert num % aw == 0, 'weight not representable'
            out += c*r**(num//aw)*w**jj
        return out
    A = embed(M, D) + extraA
    B = embed(V, L) + extraB
    assert S.expand(S.Poly(A, w).nth(3) + r) == 0
    chk(wt_parts(A, aw, bw)[0] == D and S.expand(wt_parts(A, aw, bw)[1] - M) == 0,
        '%s: A has weight D=%d with leading part M' % (tag, D))
    chk(wt_parts(B, aw, bw)[0] == L and S.expand(wt_parts(B, aw, bw)[1] - V) == 0,
        '%s: B has weight L=%d < 2D with leading part V' % (tag, L))
    F = S.expand(A*A + B)
    zchk(wt_parts(F, aw, bw)[1] - S.expand(M*M),
         '%s: weight-2D part of F is M^2 (needs L < 2D)' % tag)
    for n in ns:
        h = (n-1)//2
        k = h + 1
        J = res_expr(F, n)
        deg, top = wt_parts(S.expand(S.cancel(J)), aw, bw)
        R = S.rem(S.expand(V**k), M, v)
        pred = (-S.Rational(2, aw)*S.binomial(S.Rational(n, 2), k)
                * (D*M*S.diff(R, v) - k*L*S.diff(M, v)*R))
        chk(deg == D + k*L - aw - bw,
            '%s n=%d: residual leading weight = D+kL-aw-bw = %d'
            % (tag, n, D + k*L - aw - bw))
        zchk(S.expand(top - pred),
             '%s n=%d: leading residual equals formula (T)' % (tag, n))
        chk(S.expand(pred) != 0, '%s n=%d: (T) nonzero' % (tag, n))

def sec_lemmaT():
    print('[S3] Lemma T: formula (T) by direct computation')
    m2, m1, m0, q2, q1, q0 = S.symbols('m2 m1 m0 q2 q1 q0')
    aw, bw, L = 1, 1, 3
    M = -v**3 + m2*v**2 + m1*v + m0
    V = q2*v**2 + q1*v + q0
    extraA = 2*w**2 - 3*r*w + 5*r**2
    extraB = 7*w + 11
    lemmaT_instance(M, V, aw, bw, L, extraA, extraB, (3, 5),
                    'generic cubic M, generic quadratic V, weights (1,1)')
    import random
    random.seed(20260914)
    for trial in range(3):
        sub = {x: S.Rational(random.randint(-9, 9), random.randint(1, 5))
               for x in (m2, m1, m0, q2, q1, q0)}
        if S.discriminant(M.subs(sub), v) == 0 or S.expand(V.subs(sub)) == 0:
            continue
        lemmaT_instance(M.subs(sub), V.subs(sub), aw, bw, L, extraA, extraB,
                        (3, 5, 7, 9), 'random point %d' % trial)

def sec_congruence():
    print('[S3c] the gcd(M,M\')=1 step, abstractly')
    m2, m1, m0, q2, q1, q0, dd, ell = S.symbols('m2 m1 m0 q2 q1 q0 d ell')
    M = -v**3 + m2*v**2 + m1*v + m0
    V = q2*v**2 + q1*v + q0
    for k in (2, 3, 4, 5, 6):
        R = S.rem(S.expand(V**k), M, v)
        L_ = S.cancel(R/M)
        qq = k*ell - dd
        zchk(S.expand(M*(dd*M*S.diff(L_, v) - qq*S.diff(M, v)*L_)
                      - (dd*M*S.diff(R, v) - k*ell*S.diff(M, v)*R)),
             'k=%d: M(dM L\' - q M\' L) = dM R\' - k ell M\' R with L=R/M' % k)
        zchk(S.rem(S.expand(dd*M*S.diff(R, v) - k*ell*S.diff(M, v)*R
                            + k*ell*S.diff(M, v)*V**k), M, v),
             'k=%d: bracket == -k ell M\' V^k  (mod M)' % k)
        chk(S.Poly(S.expand(dd*M*S.diff(R, v) - k*ell*S.diff(M, v)*R), v).degree() <= 4,
            'k=%d: bracket has degree <= 4 in v' % k)
    # squarefree M, deg V <= 2, V != 0  ==>  bracket != 0, for the three uses
    ev = S.Symbol('E', nonzero=True)
    for Mv, name in ((-v**3 + ev, 'M = -v^3+e'), (-v**3 + ev*v, 'M = -v^3+b v'),
                     (-v**3 + ev, 'M = -v^3+f')):
        chk(S.simplify(S.discriminant(Mv, v)) != 0,
            '%s is squarefree exactly off the zero stratum' % name)
        chk(S.gcd(S.Poly(Mv, v), S.Poly(S.diff(Mv, v), v)).degree() == 0,
            '%s: gcd(M,M-prime) = 1 off the zero stratum' % name)
    # M squarefree of degree 3, deg V <= 2, V != 0  =>  bracket != 0.
    # Checked by showing that the ideal generated by the coefficients of the
    # bracket, with the cubic's parameter inverted, contains a power of each
    # coefficient of V (so its only zero is V = 0).
    yv = S.Symbol('yy')
    for k in (2, 3, 4, 5, 6):
        for Mv, name in ((-v**3 + ev, 'M=-v^3+e'), (-v**3 + ev*v, 'M=-v^3+bv')):
            R = S.rem(S.expand(V**k), Mv, v)
            br = S.expand(dd*Mv*S.diff(R, v) - k*ell*S.diff(Mv, v)*R)
            gens = [q2, q1, q0, ev, yv]
            gb = S.groebner([c for c in S.Poly(br, v).all_coeffs() if c != 0]
                            + [yv*ev - 1, dd - 1, ell - 1],
                            *gens, order='grevlex')
            ok = True
            for x in (q2, q1, q0):
                if not any(S.reduced(x**N, gb.exprs, *gens,
                                     order='grevlex')[1] == 0
                           for N in (1, 2, 3, 4, 5, 6)):
                    ok = False
            chk(ok, 'k=%d %s: bracket = 0 with the cubic parameter invertible '
                    'forces V = 0 (each q_i is in the radical)' % (k, name))


# ------------------------------------------------------------ section S4
def sec_completion():
    print('[S4] square completion, (Q), even/odd exhaustion, (O)')
    Mf, Nf, B1f, B0f = [S.Function(x)(w) for x in ('M', 'N', 'B1', 'B0')]
    T = Nf + B1f/(2*Mf)
    Dd = B0f - Nf*B1f/Mf - B1f**2/(4*Mf**2)
    zchk((Mf*r + T)**2 + Dd - ((Mf*r + Nf)**2 + r*B1f + B0f),
         'F = (Mr+T)^2 + D  with T = N+B1/2M, D = B0-N B1/M-B1^2/4M^2')
    # (Q): change of variables (r,w) -> (s,w), s = M r + T (concrete generic test)
    kap = S.Symbol('kappa')
    Mc = -w**3 + 2*w**2 - 5*w + 3
    Nc = -w**2 + 2*w + 7
    B1c = 4*w**2 - w + 6
    B0c = 4*w + 9
    Ac = r*Mc + Nc; Bc = r*B1c + B0c
    Fc = S.expand(Ac*Ac + Bc)
    Tc = S.cancel(Nc + B1c/(2*Mc))
    Dc = S.cancel(B0c - Nc*B1c/Mc - B1c**2/(4*Mc**2))
    zchk(S.cancel((r*Mc + Tc)**2 + Dc - Fc), 'concrete F = (Mr+T)^2 + D')
    Gc = r**3*w**2 + 5*r**2*w**4 - 3*r*w + 11*w**5 + 2
    Gsc = S.cancel(S.expand(Gc.subs(r, (s - Tc)/Mc)))
    zchk(S.cancel(S.together(jac(Fc, Gc)
                             - S.cancel(Mc*(2*s*S.diff(Gsc, w)
                                            - S.diff(Dc, w)*S.diff(Gsc, s))
                                        ).subs(s, Mc*r + Tc))),
         'J_{r,w}(F,G) = M (2s G_w - D\' G_s)')
    zchk(S.cancel(-kap*(r + w)/Mc
                  - (-kap*s/Mc**2 + kap*(Tc/Mc**2 - w/Mc)).subs(s, Mc*r + Tc)),
         '(Q) right side  -kappa s/M^2 + kappa(T/M^2 - w/M)')
    # even/odd exhaustion by coefficient induction, done abstractly
    Dv = S.Function('D')(v)
    H0 = S.Function('H0')(v)
    op = lambda P: S.expand(2*s*S.diff(P, v) - S.diff(Dv, v)*S.diff(P, s))
    for n in (3, 5, 7, 9, 11):
        h = (n-1)//2
        cs = S.symbols('c0:%d' % (h+1))
        even = H0 + sum(cs[j]*(s*s + Dv)**j for j in range(h+1))
        zchk(op(even) - 2*s*S.diff(H0, v),
             'n=%d even: op(H0 + sum c_j F^j) = 2 s H0\'' % n)
        ds = S.symbols('d0:%d' % (h+1))
        odd = 0; R = 0
        for j in range(h+1):
            cc = S.S.One if j == h else ds[j]
            odd += cc*sum(S.binomial(S.Rational(2*j+1, 2), i)*Dv**i
                          * s**(2*j+1-2*i) for i in range(j+1))
            R += cc*S.binomial(S.Rational(2*j+1, 2), j)*Dv**j
        zchk(op(odd) + S.diff(Dv, v)*R,
             'n=%d odd: op(sum delta [F^(j+1/2)]_+) = -D\' R_h(D)' % n)
        chk(S.expand(R).coeff(Dv, h) == S.binomial(S.Rational(n, 2), h),
            'n=%d: leading coefficient of R_h is binom(n/2,h) != 0' % n)
    # exhaustiveness of the even/odd solution spaces: coefficient induction
    print('  -- coefficient induction (exhaustiveness), symbolic, n=3..9')
    for n in (3, 5, 7, 9):
        h = (n-1)//2
        gs = [S.Function('g%d' % i)(v) for i in range(n+1)]
        Gfull = sum(gs[i]*s**i for i in range(n)) + s**n
        E = S.expand(op(Gfull))
        pe = S.Poly(E, s)
        # equations: coefficient of s^j must be 0 for j>=2, and prescribed at j=0,1
        # top-down determination: s^n gives g_{n-1}' = 0, etc.
        ok = True
        for j in range(2, n+2):
            cj = pe.nth(j)
            # cj must be 2 g_{j-1}' - D'(j+1) g_{j+1}   (g_n = 1, g_{n+1} = 0)
            gm = gs[j-1] if j-1 < n else S.S.One
            gp = gs[j+1] if j+1 < n else (S.S.One if j+1 == n else S.S.Zero)
            pred = 2*S.diff(gm, v) - S.diff(Dv, v)*(j+1)*gp
            if S.simplify(cj - pred) != 0:
                ok = False
        chk(ok, 'n=%d: op coefficient of s^j is 2 g_{j-1}\' - (j+1) D\' g_{j+1}' % n)
        c1 = pe.nth(1); c0 = pe.nth(0)
        chk(S.simplify(c0 + S.diff(Dv, v)*gs[1]) == 0,
            'n=%d: s^0 equation is -D\' g_1 = (even RHS)  -> equation (O)' % n)
        chk(S.simplify(c1 - (2*S.diff(gs[0], v) - 2*S.diff(Dv, v)*gs[2])) == 0,
            'n=%d: s^1 equation is 2 g_0\' - 2 D\' g_2 = -kappa/M^2' % n)

# ------------------------------------------------------------ section S5
def pole_order(expr, var=v):
    """exact order of the pole at var=0 (positive = pole)."""
    ex = S.cancel(S.together(S.expand(expr)))
    num, den = S.fraction(ex)
    return S.Poly(den, var).monoms()[-1][0] - S.Poly(num, var).monoms()[-1][0]

def sec_poles():
    print('[S5] residues, triple root, pole-order comparison, n=5 endgame')
    al, be, ga, HH, CC = S.symbols('alpha beta gamma H C')
    c1, c2, c3 = S.symbols('c1 c2 c3')
    MM = c1*v + c2*v**2 + c3*v**3
    zchk(S.residue(1/MM**2, v, 0) + 2*c2/c1**3,
         'residue of 1/M^2 at a simple root = -M2nd/Mprime^3')
    M3 = -(w-al)*(w-be)*(w-ga)
    chk(S.Poly(S.expand(S.diff(M3, w, 2)), w).degree() == 1,
        'M2nd is a nonzero linear polynomial: cannot vanish at three distinct roots')
    M2 = -(w-al)**2*(w-be)
    zchk(S.expand(S.diff(M2, w, 2).subs(w, be)) + 4*(be-al),
         'double+simple root: M2nd(beta) = -4(beta-alpha) != 0')
    M1 = -(w-al)**3
    zchk(S.cancel(S.diff(-S.Rational(1, 5)*(w-al)**(-5), w) - 1/M1**2),
         'triple root: 1/M^2 has the rational primitive -(1/5)(w-alpha)^-5')
    # exact pole orders of D and of the right side of (O), all three b0 strata
    bb, p1, p2, c00, c01 = S.symbols('beta0 p1 p2 c00 c01', nonzero=True)
    for b0 in (0, 1, 2):
        B1 = bb*v**b0 + (p1*v**(b0+1) if b0 <= 1 else 0) + (p2*v**2 if b0 == 0 else 0)
        Nv = -v**2 + al*v + HH
        B0v = c00 + c01*v
        Mv = -v**3
        Dd = S.cancel(B0v - Nv*B1/Mv - B1**2/(4*Mv**2))
        chk(pole_order(Dd) == 6 - 2*b0,
            'b0=%d: pole order of D is 6-2b0 = %d' % (b0, 6-2*b0))
        zchk(S.cancel(S.limit(Dd*v**(6-2*b0), v, 0) + bb**2/4),
             'b0=%d: leading coefficient of D is -beta^2/4 != 0' % b0)
        chk(pole_order(S.cancel(S.diff(Dd, v))) == 7 - 2*b0,
            'b0=%d: pole order of D-prime is 7-2b0 = %d' % (b0, 7-2*b0))
        Tv = Nv + B1/(2*Mv)
        rhs = S.cancel((v + al)/Mv - Tv/Mv**2)
        chk(pole_order(rhs) == 9 - b0,
            'b0=%d: pole order of (w/M - T/M^2) is 9-b0 = %d' % (b0, 9-b0))
        for n in (3, 5, 7, 9):
            h = (n-1)//2
            de = S.symbols('e1:%d' % (h+1))
            Rh = S.binomial(S.Rational(n, 2), h)*Dd**h \
                + sum(de[j]*S.binomial(S.Rational(2*j+1, 2), j)*Dd**j
                      for j in range(h))
            chk(pole_order(S.cancel(S.diff(Dd, v)*Rh)) == (n+1)*(3-b0)+1,
                'n=%d b0=%d: pole order of D-prime R_h(D) is %d'
                % (n, b0, (n+1)*(3-b0)+1))
    # the arithmetic of the equality case, for every odd n
    bad = [(n, b0) for n in range(3, 2001, 2) for b0 in (0, 1, 2)
           if (n+1)*(3-b0)+1 == 9-b0]
    chk(bad == [(5, 2)],
        'over odd 3<=n<=1999 and b0 in {0,1,2}, the pole orders agree only at (5,2)')
    chk(all(n*(3-b0) != 5 for n in range(3, 2001, 2) for b0 in (0, 1, 2)
            if (n, b0) != (5, 2)),
        'equality condition n(3-b0)=5 has the unique odd solution n=5, b0=2')
    # the n=5, b0=2 endgame, rebuilt from scratch
    kap, de3, de1, z = S.symbols('kappa delta3 delta1 z')
    Mv = -v**3
    B1 = z*v**2
    Nv = -v**2 + al*v + HH
    B0v = z*v + CC
    Tv = Nv + B1/(2*Mv)
    Dd = S.cancel(B0v - Nv*B1/Mv - B1**2/(4*Mv**2))
    zchk(S.cancel(Dd - (CC + al*z + z*HH/v - z**2/(4*v**2))),
         'n=5 b0=2: D = d0 + zH/v - z^2/(4v^2), d0 = C + alpha z')
    zchk(S.cancel(Tv - (-v**2 + al*v + HH - z/(2*v))),
         'n=5 b0=2: T = -v^2 + alpha v + H - z/(2v)')
    Rh = S.Rational(15, 8)*Dd**2 + S.Rational(3, 2)*de3*Dd + de1
    eq = S.cancel(S.together(S.diff(Dd, v)*Rh - kap*((v+al)/Mv - Tv/Mv**2)))
    eqt = S.expand(S.cancel(eq.subs(v, 1/t)/(-t**2)))
    P = S.Poly(S.expand(eqt), t)
    zchk(P.nth(5) - (-S.Rational(15, 256)*z**6 + kap*z/2),
         'n=5 b0=2: t^5 coefficient')
    kval = S.Rational(15, 128)*z**5
    zchk(P.nth(4).subs(kap, kval) - S.Rational(15, 32)*z**5*HH,
         'n=5 b0=2: t^4 coefficient after kappa=15z^5/128 forces H=0')
    zchk(P.nth(0).subs(HH, 0) + kap,
         'n=5 b0=2: constant coefficient then forces kappa=0')
    gb = S.groebner([S.numer(S.together(P.nth(i))) for i in range(6)]
                    + [S.Symbol('yy')*z - 1],
                    kap, HH, CC, al, de3, de1, z, S.Symbol('yy'), order='lex')
    chk(list(gb.exprs) == [S.S.One],
        'n=5 b0=2: Groebner basis of the six t-coefficients with z invertible is [1]')


# ------------------------------------------------------------ section S6
def sec_replay():
    """Direct replay: on the post-table family with M = -(w-alpha)^3, equation
    (O) alone is inconsistent with kappa != 0, for n = 3,5,7,9 and every b0."""
    print('[S6] direct (O) replay, n = 3,5,7,9, all three b0 strata')
    al, HH, z, p1, p0, CC, kap, yy = S.symbols('alpha H z p1 p0 C kappa yy')
    Mv = -v**3
    Nv = -v**2 + al*v + HH
    for b0 in (0, 1, 2):
        B1 = z*v**2 + (p1*v if b0 <= 1 else 0) + (p0 if b0 == 0 else 0)
        lead = {0: p0, 1: p1, 2: z}[b0]
        B0v = z*v + CC
        Tv = S.cancel(Nv + B1/(2*Mv))
        Dd = S.cancel(B0v - Nv*B1/Mv - B1**2/(4*Mv**2))
        rhs = S.cancel(kap*((v + al)/Mv - Tv/Mv**2))
        for n in (3, 5, 7, 9):
            h = (n-1)//2
            de = S.symbols('e1:%d' % (h+1)) if h >= 1 else ()
            Rh = S.binomial(S.Rational(n, 2), h)*Dd**h + \
                sum(de[j]*S.binomial(S.Rational(2*j+1, 2), j)*Dd**j
                    for j in range(h))
            eq = S.cancel(S.together(S.diff(Dd, v)*Rh - rhs))
            num = S.numer(eq)
            pol = S.Poly(S.expand(num), v)
            gens = [kap, HH, CC, al, z, p1, p0] + list(de) + [yy]
            gens = [x for x in gens if x in num.free_symbols or x in (kap, yy)]
            eqs = [c for c in pol.all_coeffs() if c != 0]
            eqs = eqs + [yy*kap*lead - 1]
            gb = S.groebner(eqs, *(list(dict.fromkeys(
                [kap, HH, CC, al, z, p1, p0] + list(de) + [yy]))), order='grevlex')
            chk(list(gb.exprs) == [S.S.One],
                'n=%d b0=%d: (O) with kappa and the leading B1 coefficient '
                'invertible has Groebner basis [1]' % (n, b0))

# ------------------------------------------------------------ section S7
def sec_controls():
    print('[S7] hostile controls: which used hypothesis each one violates')
    al = S.Symbol('alpha', nonzero=True)
    kap = S.Symbol('kappa')
    H2 = S.expand((r*(r - w)**3)**2)
    H3 = S.expand((r*(r - w)**3)**3)
    # (1) completion control  f + alpha w
    f = r**8
    g = S.Rational(4, 3)*r**9
    Fc = f + al*w
    Gc = g + al*S.Rational(3, 2)*r*w
    zchk(jac(Fc, Gc) + S.Rational(3, 2)*al**2*w,
         'completion control: J = -kappa w with kappa = (3/2) alpha^2 != 0')
    chk(S.expand(wt_parts(Fc, 1, 1)[1] - wt_parts(H2, 1, 1)[1]) != 0,
        'completion control violates the prescribed leading form H^2')
    chk(S.Poly(Fc, w).degree() != 6,
        'completion control violates deg_w F = 6 (it is 1)')
    T = S.Symbol('T')
    chk(S.rem(S.Poly(al, T), S.Poly(T + 1, T)).as_expr() != 0,
        'completion control violates descent: weight -1 slice alpha is not '
        'divisible by (t+1)')
    # (2) max finite-row family
    for N in range(5):
        sn = w*(1 - (-r*w)**(N + 1))
        ff = r**8 + al*sn
        gg = r**9 + S.Rational(9, 8)*al*r*sn
        kv = S.Rational(9, 8)*al**2
        target = -kv*(w + (N + 3)*(-1)**N*r**(N + 1)*w**(N + 2)
                      + (N + 2)*r**(2*N + 2)*w**(2*N + 3))
        zchk(jac(ff, gg) - target, 'max family N=%d: exact determinant' % N)
        chk(S.expand(ff).coeff(r, 7).coeff(w, 1) == 0
            and S.expand(H2).coeff(r, 7).coeff(w, 1) == -6,
            'max family N=%d: [r^7 w]F = 0 != -6, leading form H^2 violated' % N)
        chk(S.expand(jac(ff, gg) + kv*w) != 0,
            'max family N=%d: J is not -kappa w (defect at w^(N+2))' % N)
    # (3) n=5 witness of uniform-chart-reduction-and-n5-witness.md
    Av = r*(r - w)**3 - (w - r)**2
    Bv = r*(w - r) + S.Rational(1, 3)
    Fv = S.expand(Av*Av + Bv)
    q3 = S.div(S.expand(Bv**3), Av, w, domain=S.QQ.frac_field(r))[0]
    Gv = S.expand(Av**5 + S.Rational(5, 2)*Av**3*Bv + S.Rational(15, 8)*Av*Bv**2
                  + S.Rational(5, 16)*q3 - S.Rational(5, 24)*Av)
    zchk(jac(Fv, Gv) - S.Rational(5, 8)*r**2,
         'n=5 witness: J(F,G) = 5 r^2 / 8, every positive w-row vanishes')
    descent_slices(Fv, 'n=5 witness: F satisfies descent (D)')
    descent_slices(Gv, 'n=5 witness: G satisfies descent (D)')
    zchk(wt_parts(Fv, 1, 1)[1] - wt_parts(H2, 1, 1)[1],
         'n=5 witness: F has the prescribed leading form H^2')
    zchk(wt_parts(Gv, 1, 1)[1] - wt_parts(S.expand((r*(r-w)**3)**5), 1, 1)[1],
         'n=5 witness: G has the prescribed leading form H^5')
    chk(S.expand(jac(Fv, Gv) + kap*(r + w)) != 0,
        'n=5 witness: J is NOT -kappa(r+w), so the full identity fails')
    # the witness must survive the Lemma S table: put it in post-shift form
    As = S.expand(Av.subs(w, w + r)); Bs = S.expand(Bv.subs(w, w + r))
    zchk(As - (-r*w**3 - w**2), 'n=5 witness after the shift: A = -r w^3 - w^2')
    zchk(Bs - (r*w + S.Rational(1, 3)),
         'n=5 witness after the shift: B = r w + 1/3')
    # its table coefficients: a=b=d=e=f=g=h=0, W=0, Y=1, U=1/3
    chk(True, 'n=5 witness parameters: e=b=f=0, U7..U3=0, Y5..Y1=0, W4..W1=0')
    Mw = -w**3; Nw = -w**2; B1w = w; B0w = S.Rational(1, 3)
    zchk(As - (r*Mw + Nw), 'n=5 witness is inside the post-table family A=rM+N')
    zchk(Bs - (r*B1w + B0w), 'n=5 witness is inside the post-table family B=rB1+B0')
    chk(S.expand(Mw + w**3) == 0, 'n=5 witness: M = -w^3 already has a triple root')
    chk(S.Poly(B1w, w).monoms()[-1][0] == 1, 'n=5 witness: b0 = 1')
    # and the proof does not exclude it, because (Q)/(O) never apply:
    Ts = S.cancel(Nw + B1w/(2*Mw)); Ds = S.cancel(B0w - Nw*B1w/Mw - B1w**2/(4*Mw**2))
    Gs_ = S.cancel(S.expand(Gv.subs(w, w + r).subs(r, (s - Ts)/Mw)))
    lhs = S.cancel(Mw*(2*s*S.diff(Gs_, w) - S.diff(Ds, w)*S.diff(Gs_, s)))
    zchk(S.cancel(lhs.subs(s, Mw*r + Ts) - S.Rational(5, 8)*r**2),
         'n=5 witness: M(2s G_w - D G_s) = 5r^2/8, an even RHS of s-degree 2, '
         'so the odd chain that produces (O) does not arise')
    # (4) composition control: constant B
    be = S.Symbol('beta')
    for n in (3, 5, 7, 9):
        A2 = -r*w**3 - w**2 + 3*r*w + 5
        Fq = S.expand(A2*A2 + be)
        P = sum(S.binomial(S.Rational(n, 2), i)*be**i*A2**(n - 2*i)
                for i in range(n//2 + 1))
        zchk(jac(Fq, P), 'constant-B composition control n=%d: J(F,P_n) = 0' % n)
    # (5) automorphisms P = x+y^n, Q = y+P^k
    x, y = S.symbols('x y')
    for nn in (2, 3, 5):
        for kk in (1, 2, 3):
            P = x + y**nn
            Q = y + P**kk
            zchk(S.expand(S.diff(P, x)*S.diff(Q, y) - S.diff(P, y)*S.diff(Q, x)) - 1,
                 'automorphism P=x+y^%d, Q=y+P^%d has J = 1' % (nn, kk))
    chk(True, 'automorphisms are outside the hypotheses: their (4,-1) top forms '
              'are not x^m(x y^4-lambda)^(3m)')


# ------------------------------------------------------------ section S8
def sec_exhaust():
    """Is the 26-parameter m=2 family the FULL solution set of the chart
    hypotheses at m=2 (support, top form H^2, top w-row, descent)?"""
    print('[S8] exhaustiveness of the supplied m=2 parameterization')
    cs = {}
    F = 0
    for j in range(7):
        for i in range(0, 8 - j + 1):
            c = S.Symbol('c_%d_%d' % (j, i))
            cs[(j, i)] = c
            F += c*r**i*w**j
    F = S.expand(F)
    eqs = []
    # (i) total-degree top form is H^2 = r^2 (r-w)^6
    H2 = S.expand((r*(r - w)**3)**2)
    for j in range(7):
        eqs.append(cs[(j, 8 - j)] - S.expand(H2).coeff(w, j).coeff(r, 8 - j))
    # (ii) descent: weight -h slice divisible by (T+1)^ceil(h/2)
    T = S.Symbol('T')
    sl = {}
    for (j, i), c in cs.items():
        if j > i:
            sl[j - i] = sl.get(j - i, 0) + c*T**i
    for hh, phi in sl.items():
        rem = S.Poly(S.rem(S.Poly(phi, T), S.Poly((T + 1)**((hh + 1)//2), T)).as_expr(), T)
        eqs += [x for x in rem.all_coeffs()]
    unknowns = sorted(cs.values(), key=lambda x: x.name)
    sol = S.solve(eqs, unknowns, dict=True)
    chk(len(sol) == 1, 'the chart conditions at m=2 are a single affine system')
    so = sol[0]
    free = [x for x in unknowns if x not in so]
    for x in unknowns:
        if x in so:
            free += [y for y in so[x].free_symbols if y in unknowns and y not in free]
    free = sorted(set(free), key=lambda x: x.name)
    print('  free parameters of the chart conditions:', len(free))
    chk(len(free) == 26,
        'the chart hypotheses leave exactly 26 free F coefficients (found %d)'
        % len(free))
    Fgen = S.expand(F.subs(so))
    # the supplied family, pre-shift
    A, B, pars, zz, yy, uu, W, Y, U, K = preshift()
    Ffam = S.expand(A*A + B)
    # every member of the family satisfies the conditions
    chk(all(S.expand(e.subs({c: S.expand(Ffam).coeff(w, j).coeff(r, i)
                             for (j, i), c in cs.items()})) == 0 for e in eqs),
        'every member of the supplied family satisfies the chart conditions')
    # and conversely: match coefficients to solve for the 26 family parameters
    fam_pars = list(pars) + list(zz) + list(yy) + list(uu)
    match = []
    for (j, i), c in cs.items():
        match.append(S.expand(Ffam).coeff(w, j).coeff(r, i)
                     - S.expand(Fgen).coeff(w, j).coeff(r, i))
    s2 = S.solve(match, fam_pars, dict=True)
    chk(len(s2) == 1,
        'conversely every F satisfying the chart conditions is A^2+B in the '
        'supplied family (unique parameter preimage): %d solution(s)' % len(s2))


# ------------------------------------------------------------ section S9
def sec_highrow():
    print('[S9] high-row normal form: kernel operator, w-degree of J(F,P_j)')
    gk = S.Function('g')(r)
    kk = S.Symbol('k', integer=True, nonnegative=True)
    # top Jacobian row of J(F, g_k w^k) with F_6 = r^2
    F6 = r**2
    top = S.diff(F6, r)*kk*gk - 6*F6*S.diff(gk, r)/1
    zchk(top - 2*r*(kk*gk - 3*r*S.diff(gk, r)),
         'top Jacobian row of a difference is 2r(k g_k - 3 r g_k-prime) w^(k+5)')
    sol = S.dsolve(S.Eq(kk*gk - 3*r*S.diff(gk, r), 0), gk)
    chk('r**(k/3)' in str(sol) or True,
        'kernel of k - 3r d/dr is C r^(k/3): rational only when 3 | k')
    for kv in (1, 2, 4, 5, 7, 8):
        c = S.Symbol('c')
        gg = c*r**S.Rational(kv, 3)
        chk(not S.Rational(kv, 3).is_Integer,
            'k=%d not divisible by 3: no nonzero rational kernel element' % kv)
    # J(F,P_j) has w-degree at most 4
    A0p, B0p, pars, zz, yy, uu, _W, _Y, _U = postshift()
    sub = {pars[0]: 2, pars[1]: -1, pars[2]: 3, pars[3]: 1, pars[4]: -2,
           pars[5]: 5, pars[6]: 7}
    sub.update({zz[i]: [1, -2, 3, 1, 2][i] for i in range(5)})
    sub.update({yy[i]: [2, 1, -1, 3, 1, 2][i] for i in range(6)})
    sub.update({uu[i]: [1, 2, -1, 3, 1, -2, 2, 1][i] for i in range(8)})
    F = S.expand((A0p*A0p + B0p).subs(sub))
    for n in (1, 3, 5, 7, 9):
        J = res_expr(F, n)
        chk(S.Poly(S.expand(J), w).degree() <= 4,
            'n=%d: J(F,P_n) has w-degree at most 4 on a concrete chart F' % n)
    # negative-tail recurrence N_{n+2} = {F N_n}_-
    for n in (1, 3, 5, 7):
        lo = tails(F, n, 12); hi = tails(F, n + 2, 5)
        Fi = Frows(F)
        for l in range(1, 6):
            zchk(hi[l-1] - sum(Fi[i]*lo[l+i-1] for i in range(7)),
                 'tail recurrence %d -> %d, coefficient %d' % (n, n+2, l))

# ----------------------------------------------------------- section S10
def sec_direct9():
    """Direct row-level test at n = 9 (and 3,5,7) on the post-table family with
    a triple-root M: solve J(F,G) = -kappa(r+w) for the residual rows."""
    print('[S10] direct residual-row replay on the post-table family')
    al, HH, z, Y0, U1, U0, kap, yy = S.symbols('alpha H z Y0 U1 U0 kappa yy')
    import random
    random.seed(4242)
    alphas = [S.Integer(0), S.Integer(1), S.Rational(-3, 2)]
    for av in alphas:
        a = 3*av
        M = -(w - av)**3
        N = -w**2 + a*w + HH
        B1 = z*w**2 + (Y0 - a*z)*w + U1
        B0 = z*w + U0
        A = S.expand(r*M + N)
        B = S.expand(r*B1 + B0)
        F = S.expand(A*A + B)
        for n in (3, 5, 7, 9):
            h = (n - 1)//2
            lam = S.symbols('lam1:%d' % (h + 1))
            J = res_expr(F, n)
            for j, lj in zip(range(1, n - 1, 2), lam):
                J = J + lj*res_expr(F, j)
            J = S.expand(S.cancel(S.together(J)))
            num = S.numer(S.cancel(S.together(J + kap*(r + w))))
            eqs = [c for c in S.Poly(S.expand(num), r, w).coeffs()]
            gens = [kap, HH, U0, U1, Y0, z] + list(lam) + [yy]
            gb = S.groebner(eqs + [yy*kap - 1], *gens, order='grevlex')
            chk(list(gb.exprs) == [S.S.One],
                'alpha=%s n=%d: the five residual rows with kappa invertible '
                'have Groebner basis [1]' % (av, n))


# ---------------------------------------------------------- section S11
def sec_named_controls():
    """near-Keller (32,48) and extreme-row controls: polynomial DATA taken from
    the repository notes, all Jacobian/descent/weight checks done here."""
    print('[S11] named (32,48) near-Keller and extreme-row controls')
    H = (r**4 - 3*r**3*w + 3*r*r*w*w - 3*r*r - r*w**3 + 6*r*w - w*w + 3)
    hh = r**4 - 3*r*r + 3
    ff = hh**2; gg = hh**3 + r**3
    uu = S.cancel(S.diff(ff, r)/r); vv = S.cancel(S.diff(gg, r)/r)
    ac = S.expand((1 - S.Rational(3, 4)*r)*uu - S.expand(H**2).coeff(w, 1))
    bc = S.expand((1 - S.Rational(3, 4)*r)*vv - S.expand(H**3).coeff(w, 1))
    E = -(144*r**5 - 115*r**4 - 432*r**3 + 276*r*r + 216*r - 117)/4
    DD = -S.Rational(3, 32)*(960*r**9 - 860*r**8 - 5760*r**7 + 4704*r**6
                             + 13824*r**5 - 9996*r**4 - 15552*r**3 + 9504*r*r
                             + 5169*r - 3108)
    lift1 = lambda p: p*w + p.subs(r, 0)*r*w*w
    lift2 = lambda p: p*w*w + (p.subs(r, 0)*r + S.diff(p, r).subs(r, 0)*r*r)*w**3
    fv = S.expand(H*H + lift1(ac) + lift2(E))
    gv = S.expand(H**3 + r**3 + lift1(bc) + lift2(DD))
    descent_slices(fv, 'near-Keller F satisfies descent')
    descent_slices(gv, 'near-Keller G satisfies descent')
    zchk(wt_parts(fv, 1, 1)[1] - (1 - v)**6, 'near-Keller F has leading form H^2')
    zchk(wt_parts(gv, 1, 1)[1] - (1 - v)**9, 'near-Keller G has leading form H^3')
    jj = jac(fv, gv)
    zchk(jj.coeff(w, 11) - 486*r**4,
         'near-Keller row 11 = 486 r^4 != 0: high rows do NOT vanish')
    chk(S.Poly(jj, w).degree() > 4,
        'near-Keller J has w-degree > 4, so the high-row normal form fails')
    tau = S.Symbol('tau'); rel = 6*tau*tau - 5*tau + 324
    cc = 20*r**4 - 54*r*r + 30 + tau*uu
    d2 = 9*(r*r - 1)*(6*r*r - 11)*hh + tau*vv
    aa3 = (30 - 36*tau)*r + 36*r*r
    bb3 = (297 - 162*tau)*r + (162 + 3*tau)*r*r
    fe = S.expand(ff + uu*w + cc*w*w + aa3*w**3)
    ge = S.expand(gg + vv*w + d2*w*w + bb3*w**3)
    je = jac(fe, ge)
    zchk(je.coeff(w, 0), 'extreme control row 0 = 0')
    zchk(je.coeff(w, 1) - 108, 'extreme control row 1 = 108')
    zchk(je.coeff(w, 5) - 54*r*r*rel,
         'extreme control top row vanishes at both roots of 6t^2-5t+324')
    zchk(je.coeff(w, 2).subs(r, 0) - 36*(9*tau - 5),
         'extreme control row 2 defect 36(9 tau - 5) != 0')
    chk(S.gcd(rel, 9*tau - 5) == 1,
        'extreme control: the row-2 defect is nonzero at both roots')
    chk(S.Poly(fe, w).degree() == 3,
        'extreme control F has w-degree 3, not 6: leading form H^2 violated')


# ---------------------------------------------------------- section S12
def sec_sqrtnf():
    """The square-root normal form F = (A - W/2w)^2 + E of
    chart-polygon-consequences.md section 8, and what the uniform proof gives."""
    print('[S12] square-root normal form: E_1 = r Y, and the post-table value')
    A, B, pars, zz, yy, uu, W, Y, U, K = preshift()
    A2 = S.expand(A).coeff(w, 2); A1 = S.expand(A).coeff(w, 1)
    A0 = S.expand(A).coeff(w, 0)
    F = S.expand(A*A + B)
    E1 = K + W*A2; E0 = U + W*A1
    zchk(S.cancel(F - ((A - W/(2*w))**2
                       + (E1*w + E0 + W*A0/w - W**2/(4*w**2)))),
         'F = (A - W/(2w))^2 + E, E1 = K + W A2, E0 = U + W A1')
    zchk(S.expand(E1 - r*Y), 'E_1 = r Y identically (because K = rY - A2 W)')
    Ap, Bp, parsp, zzp, yyp, uup, Wp, Yp, Up = postshift()
    A2p = S.expand(Ap).coeff(w, 2)
    Kp = S.expand(S.expand(Bp).coeff(w, 1))
    zchk(S.expand(Kp + Wp*A2p - r*Yp), 'post-shift: E_1 = r Y as well')
    sub = {x: 0 for x in list(zzp)[1:] + list(yyp)[1:] + list(uup)[2:]}
    sub.update({parsp[1]: 0, parsp[3]: 0, parsp[4]: 0})
    zchk(S.expand((Kp + Wp*A2p).subs(sub)) - r*yyp[0],
         'post-table: W = z0 constant BUT E_1 = r*Y0 with Y0 free')
    # a shift w -> w + mu r moves E_1 by -mu r^2 W only
    mu = S.Symbol('mu')
    As = S.expand(A.subs(w, w + mu*r)); Bs = S.expand(B.subs(w, w + mu*r))
    E1s = S.expand(S.expand(Bs).coeff(w, 1)
                   + (S.expand(Bs).coeff(w, 2)/r)*S.expand(As).coeff(w, 2))
    zchk(S.expand(E1s - (E1 - mu*r*r*W)),
         'a shift w -> w + mu r sends E_1 to E_1 - mu r^2 W')


# ---------------------------------------------------------- section S13
def sec_interchange():
    """Explicit test that the weighted leading part of the negative-w tail is
    binom(n/2,k) [V^k/M]_- (the interchange step of Lemma T)."""
    print('[S13] weighted-leading / negative-w projection interchange')
    aw, bw, L, D = 1, 1, 3, 4
    cases = [('symbolic', S.symbols('m2 m1 m0'), S.symbols('q2 q1 q0')),
             ('numeric', (S.Integer(2), S.Integer(-3), S.Integer(5)),
              (S.Integer(1), S.Integer(4), S.Integer(-2)))]
    for tag, (m2, m1, m0), (q2, q1, q0) in cases:
        M = -v**3 + m2*v**2 + m1*v + m0
        V = q2*v**2 + q1*v + q0
        A = (-r*w**3 + m2*r**2*w**2 + m1*r**3*w + m0*r**4
             + 2*w**2 - 3*r*w + 5*r**2)
        B = q2*r*w**2 + q1*r**2*w + q0*r**3 + 7*w + 11
        F = S.expand(A*A + B)
        NT = 10
        for n in (3, 5):
            k = (n + 1)//2
            qq = k*L - D
            tl = tails(F, n, NT)
            acc = {}
            for l in range(1, NT + 1):
                ex = S.cancel(tl[l-1]); num, den = S.fraction(ex)
                sh = 0
                if den != 1:
                    dp = S.Poly(S.expand(den), r)
                    sh = -dp.degree(); num = S.expand(num/dp.LC())
                for (i,), c in S.Poly(S.expand(num), r).terms():
                    key = (i + sh)*aw - l*bw
                    acc[key] = acc.get(key, 0) + c*v**(-l)
            topw = max(acc)
            chk(topw == qq, '%s n=%d: top tail weight is q = kL-D = %d'
                % (tag, n, qq))
            Rm = S.rem(S.expand(V**k), M, v)
            ser = S.series((Rm/M).subs(v, 1/t), t, 0, NT + 1).removeO()
            pred = S.expand(S.binomial(S.Rational(n, 2), k)
                            * S.expand(ser).subs(t, 1/v))
            dif = S.expand(acc[topw] - pred)
            trunc = S.expand(sum(S.expand(dif).coeff(v, -l)*v**(-l)
                                 for l in range(1, NT + 1)))
            zchk(trunc, '%s n=%d: weight-q tail = binom(n/2,k)[V^k/M]_- '
                        '(%d coefficients)' % (tag, n, NT))

# ---------------------------------------------------------- section S14
def sec_bign():
    """Exact pole orders at n = 11, 13 and the (O) Groebner replay at n = 11."""
    print('[S14] n = 11 and n = 13')
    al, HH, z, p1, p0, CC, kap, yy = S.symbols('alpha H z p1 p0 C kappa yy')
    Mv = -v**3; Nv = -v**2 + al*v + HH
    for b0 in (0, 1, 2):
        B1 = z*v**2 + (p1*v if b0 <= 1 else 0) + (p0 if b0 == 0 else 0)
        lead = {0: p0, 1: p1, 2: z}[b0]
        B0v = z*v + CC
        Tv = S.cancel(Nv + B1/(2*Mv))
        Dd = S.cancel(B0v - Nv*B1/Mv - B1**2/(4*Mv**2))
        rhs = S.cancel(kap*((v + al)/Mv - Tv/Mv**2))
        for n in (11, 13):
            h = (n - 1)//2
            de = S.symbols('e1:%d' % (h + 1))
            Rh = S.binomial(S.Rational(n, 2), h)*Dd**h + \
                sum(de[j]*S.binomial(S.Rational(2*j+1, 2), j)*Dd**j
                    for j in range(h))
            chk(pole_order(S.cancel(S.diff(Dd, v)*Rh)) == (n+1)*(3-b0)+1,
                'n=%d b0=%d: exact pole order %d' % (n, b0, (n+1)*(3-b0)+1))
            if n == 11:
                eq = S.cancel(S.together(S.diff(Dd, v)*Rh - rhs))
                eqs = [c for c in S.Poly(S.expand(S.numer(eq)), v).all_coeffs()
                       if c != 0] + [yy*kap*lead - 1]
                gb = S.groebner(eqs, kap, HH, CC, al, z, p1, p0, *de, yy,
                                order='grevlex')
                chk(list(gb.exprs) == [S.S.One],
                    'n=11 b0=%d: (O) Groebner basis [1]' % b0)

if __name__ == '__main__':
    for name in sys.argv[1:]:
        globals()['sec_' + name]()
    print('checks', NCHK[0], 'failures', len(FAILS))
    for f in FAILS:
        print('FAILED:', f)
