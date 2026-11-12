"""One-pencil torsion controls: exact construction and identities (sympy, exact over QQ).

Family (c >= n >= 2, lambda = 1, K = 2):
  h0 = y^c x^(a0) (x^n - 1),  a0 = c + (c-1) n,   T0 = x (x^n - 1) y,
  J(h0,T0) = -(c-1) n h0.
  Laurent shear alpha: y -> y + x^(-n)   (Jacobian 1 on x != 0):
  h1 = h0 o alpha = (x^n y + 1)^c x^(c-n) (x^n - 1),
  T1 = q(h1) * (T0 o alpha), with q(h)=h+1 if c=n, q(h)=h^N if c>n,
  chosen so that T1 is a polynomial; then J(h1,T1) = q(h1) * (-(c-1) n h1).
  Polynomial frame change beta: x = X - Y^K, y = Y (an automorphism):
  h2(X,Y) = h1(X-Y^K,Y), T2(X,Y) = T1(X-Y^K,Y), J(h2,T2) = same function of h2.
Also the general identity behind T0 (proved in result.md) is checked on random instances.
"""
import json, math, sys, random
import sympy as sp

x, y, X, Y, t = sp.symbols('x y X Y t')


def jac(f, g, u, v):
    return sp.expand(sp.diff(f, u) * sp.diff(g, v) - sp.diff(f, v) * sp.diff(g, u))


def family(c, n, K=2):
    assert c >= n >= 2
    a0 = c + (c - 1) * n
    h0 = sp.expand(y ** c * x ** a0 * (x ** n - 1))
    T0 = sp.expand(x * (x ** n - 1) * y)
    J0 = jac(h0, T0, x, y)
    assert sp.expand(J0 + (c - 1) * n * h0) == 0, 'J(h0,T0)'
    # Laurent shear
    h1 = sp.expand((x ** n * y + 1) ** c * x ** (c - n) * (x ** n - 1))
    assert sp.expand(sp.together(h0.subs(y, y + x ** (-n)) - h1)) == 0
    T0a = sp.together(T0.subs(y, y + x ** (-n)))  # (x^n-1)(x^n y+1)/x^(n-1)
    if c == n:
        q = lambda H: H + 1
        qs = 'h+1'
    else:
        N = -(-(n - 1) // (c - n))  # ceil
        q = lambda H: H ** N
        qs = 'h^%d' % N
    T1 = sp.cancel(q(h1) * T0a)
    num, den = sp.fraction(T1)
    assert den == 1 or sp.Poly(den, x, y).is_ground, 'T1 not polynomial: den=%s' % den
    T1 = sp.expand(num / den)
    J1 = jac(h1, T1, x, y)
    phi = sp.expand(-(c - 1) * n * t * q(t))
    assert sp.expand(J1 - phi.subs(t, h1)) == 0, 'J(h1,T1)'
    # polynomial frame change
    h2 = sp.expand(h1.subs(x, X - Y ** K).subs(y, Y))
    T2 = sp.expand(T1.subs(x, X - Y ** K).subs(y, Y))
    J2 = jac(h2, T2, X, Y)
    assert sp.expand(J2 - phi.subs(t, h2)) == 0, 'J(h2,T2)'
    d0 = sp.Poly(h0, x, y).total_degree()
    d1 = sp.Poly(h1, x, y).total_degree()
    d2 = sp.Poly(h2, X, Y).total_degree()
    g0 = math.gcd(c, n)
    # formulas (proved in result.md, cross-checked by fibre_check.sage)
    genus = 1 - c + (n * (c - 1) + (c - g0)) // 2
    assert (n * (c - 1) + (c - g0)) % 2 == 0
    mu = (c - 1) * n
    r = c + n + g0
    B = c * n + n * (c - 1)
    chi = 2 - 2 * genus - r
    assert chi == mu - B, ('Hurwitz', c, n)
    # W places over x=0: g0 places, local s with x = s^(c/g0)
    eW = (c - 1) * n // g0
    mW_xy = a0 // g0            # pole of y (x regular) in frame (x,y) after shear (c>=n)
    mW_XY = K * a0 // g0        # pole of X = x + y^K
    # E_inf: c places, v(x)=-1, v(y)=n (after shear), e=n  -> (M,a,e)=(1,n,n)
    # E_zeta: n places, x-zeta = s^c, y ~ s^-1, e=c-1; in XY frame both polar (M=K)
    S_pole_XY = c * 1 + n * K
    eta_XY = g0 * (mW_XY - eW)
    assert d2 == mu + eta_XY + S_pole_XY, ('degree identity (1)', d2, mu, eta_XY, S_pole_XY)
    pa = (d2 - 1) * (d2 - 2) // 2
    rec = dict(c=c, n=n, K=K, a0=a0, h0=str(h0), T0=str(T0), h1=str(sp.factor(h1)),
               T1_factored=str(sp.factor(T1)), phi=str(sp.factor(phi)), q=qs,
               d0=d0, d1=d1, d2=d2, genus=genus, r=r, mu=mu, B=B, chi=chi,
               E_inf=dict(count=c, f=1, M=1, a=n, e=n, sharp=(n == n - 1 + 1)),
               E_zeta=dict(count=n, e=c - 1, frame_xy=(1, c, c - 1)),
               W=dict(count=g0, e_W=eW, m_W_xy=mW_xy, m_W_XY=mW_XY,
                      mW_ge_2eW_plus_2_XY=(mW_XY >= 2 * eW + 2)),
               d2_ge_2mu_plus_5=(d2 >= 2 * mu + 5), S_pole_XY=S_pole_XY, eta_XY=eta_XY,
               pa_XY=pa, Delta_inf_XY=pa - genus,
               Theta_XY=2 * (pa - genus) - r,
               Theta_formula=d2 * (d2 - 3) + mu - B)
    assert rec['Theta_XY'] == rec['Theta_formula']
    return rec


def general_identity_check(trials=40, seed=1):
    """J(y^c G, y R Pi) = -y^c G * (c R' Pi + R sum_j (c-a_j) Pi/(x-x_j)) for random data."""
    random.seed(seed)
    ok = 0
    for _ in range(trials):
        c = random.randint(2, 5)
        k = random.randint(1, 4)
        roots = random.sample(range(-6, 7), k)
        a = [random.randint(1, 7) for _ in range(k)]
        rho = random.randint(0, 2)
        R = sum(random.randint(-3, 3) * x ** i for i in range(rho + 1)) + x ** (rho + 1)
        Pi = sp.prod([x - r_ for r_ in roots])
        G = sp.prod([(x - r_) ** a_ for r_, a_ in zip(roots, a)])
        h = y ** c * G
        T = y * R * Pi
        L = sp.expand(c * sp.diff(R, x) * Pi + R * sum((c - a_) * sp.cancel(Pi / (x - r_)) for r_, a_ in zip(roots, a)))
        assert sp.expand(jac(h, T, x, y) + y ** c * G * L) == 0
        ok += 1
    return ok


if __name__ == '__main__':
    out = {'general_identity_random_checks': general_identity_check()}
    rows = []
    for (c, n) in [(2, 2), (3, 2), (3, 3), (4, 2), (4, 3), (4, 4), (5, 3)]:
        rec = family(c, n)
        rows.append(rec)
        print('c=%d n=%d  d(x,y)=%d d(X,Y)=%d  g=%d r=%d mu=%d B=%d chi=%d  E_inf(M,a,e)=(1,%d,%d) x%d  '
              'E_zeta e=%d x%d  W: %d places e_W=%d m_W(XY)=%d  phi=%s' % (
                  c, n, rec['d1'], rec['d2'], rec['genus'], rec['r'], rec['mu'], rec['B'], rec['chi'], n, n, c,
                  c - 1, n, rec['W']['count'], rec['W']['e_W'], rec['W']['m_W_XY'], rec['phi']))
        assert rec['W']['mW_ge_2eW_plus_2_XY'] and rec['d2_ge_2mu_plus_5']
    out['rows'] = rows
    with open('one_pencil_controls.json', 'w') as fh:
        json.dump(out, fh, indent=1)
    print('general identity random checks:', out['general_identity_random_checks'])
    print('ALL EXACT CHECKS PASSED')
