\\ Independent reviewer check (PARI/gp). Family I, fibre C_t: y'^c x^a0 (x^n-1) = t, a0 = c+(c-1)n,
\\ y = y' - x^(-m) (shear), X = x + y^2, Y = y; T1 = q(h1) (T0 o alpha), T0 = x(x^n-1)y'.
\\ h1 and T1 are rebuilt as POLYNOMIALS from the stated formulas and evaluated on explicit local
\\ parametrisations of ALL places at infinity, over F_p with p = 1 mod 840 (all needed roots of
\\ unity and roots of t = 2^c, -t exist):
\\   E_inf (c places): z = 1/x, y' = tau z^(n+1) (1-z^n)^(-1/c), tau^c = t
\\   E_zeta (n places): v = 1/y', x = zeta (1 + t v^c x^(-a0))^(1/n)  (fixed point)
\\   W (g0 = gcd(c,n) places): x = w^(c/g0), y' = rho w^(-a0/g0) (1-x^n)^(-1/c), rho^c = -t
\\ The frame X = x+y^2 has Jacobian 1, so omega and T are frame independent; in that frame only
\\ v(X), v(Y), m_p and d = deg h2 (h2 expanded as a polynomial) are recomputed.
\\ Also the submersion control h = x + x^k y, T = (1 + x^(k-1) y)^(k-1) on h = t.
\\ Usage: printf 'CASE=[c,n,m];\n\\r review_computation_family1.gp\n' | gp -q   (m = 0: submersion, c = k)
x;y;X;Y;z;

ev(Pol, a, b, A, B) = { my(d = poldegree(Pol, b), res = 0);
  forstep(k = d, 0, -1, res = res*B + subst(polcoef(Pol, k, b), a, A)); res; }
tdeg(Pol, a, b) = poldegree(subst(subst(Pol, a, z*a), b, z*b), z);

pInf(tau, n, c, N) = my(zz = z + O(z^N)); [1/zz, tau*zz^(n+1)*(1 - zz^n)^(-1/c)];
pZeta(zeta, tt, a0, n, c, N) = {
  my(xs = zeta + O(z^N), vv = z + O(z^N));
  for(it = 1, N\c + 3, xs = zeta*(1 + tt*vv^c*xs^(-a0))^(1/n));
  [xs, 1/vv]; }
pZero(rho, a0, g0, n, c, N) = my(w = z + O(z^N), xs = w^(c/g0)); [xs, rho*w^(-a0/g0)*(1 - xs^n)^(-1/c)];
pS0(tt, k, N) = my(zz = z + O(z^N)); [zz, (tt - zz)/zz^k];
pSinf(tt, k, N) = my(zz = z + O(z^N)); [1/zz, (tt - 1/zz)*zz^k];

\\ places: list of [label, closure N -> [x series, y series]]
analyse(c, n, m, p, h1, T1, phit, tt, places) = {
  my(h2 = subst(subst(h1, x, X - Y^2), y, Y), h1y = deriv(h1, y), d1, d2, rows = List(),
     sumom = 0, s1 = 0, s2 = 0, c1s = 0, c2s = 0, mu = 0, B = 0, ok = 1, r = #places,
     dx = max(poldegree(h1, x), poldegree(T1, x)), dy = max(poldegree(h1, y), poldegree(T1, y)));
  d1 = tdeg(h1, x, y); d2 = tdeg(h2, X, Y);
  for(i = 1, r,
    my(pl = places[i], A, Bs, Xs, Ys, Tv, om1, e, oo, m1, m2, vxz, kind, N, xy);
    xy = pl[2](40); A = xy[1]; Bs = if(m > 0, xy[2] - xy[1]^(-m), xy[2]);
    N = max(0, -valuation(A, z))*dx + max(0, -valuation(Bs, z))*dy
        + max(0, valuation(A, z))*dy + max(0, valuation(Bs, z))*dx + 80;
    xy = pl[2](N); A = xy[1]; Bs = if(m > 0, xy[2] - xy[1]^(-m), xy[2]);  \\ shear y = y' - x^(-m)
    Xs = A + Bs^2; Ys = Bs;
    ok = ok && valuation(ev(h1*Mod(1,p), x, y, A, Bs) - tt, z) > 15;
    Tv = ev(T1*Mod(1,p), x, y, A, Bs);
    om1 = deriv(A, z)/ev(h1y*Mod(1,p), x, y, A, Bs);
    oo = valuation(om1, z);
    ok = ok && valuation(deriv(Tv, z) + phit*om1, z) > oo + 15;
    if(valuation(Tv, z) >= 0, e = valuation(Tv - polcoef(Tv, 0, z), z); B += e; kind = "E",
                              e = -valuation(Tv, z); mu += e; kind = "W");
    m1 = -min(min(valuation(A, z), valuation(Bs, z)), 0);
    m2 = -min(min(valuation(Xs, z), valuation(Ys, z)), 0);
    vxz = if(pl[1] == "zeta", valuation(A - polcoef(A, 0, z), z), "-");
    sumom += oo; s1 += m1; s2 += m2;
    c1s += (d1-3)*m1 - oo; c2s += (d2-3)*m2 - oo;
    listput(rows, [kind, pl[1], valuation(A, z), vxz, valuation(Bs, z), valuation(Xs, z), valuation(Ys, z), e, oo, m1, m2]));
  my(g = sumom/2 + 1);
  ok = ok && s1 == d1 && s2 == d2 && c1s == (d1-1)*(d1-2) - 2*g && c2s == (d2-1)*(d2-2) - 2*g
          && 2 - 2*g - r == mu - B;
  print("(c,n,m)=(", c, ",", n, ",", m, ") p=", p, "  d_xy=", d1, " d_XY=", d2, " g=", g, " r=", r,
        " mu=", mu, " B=", B, " Delta_inf: xy ", c1s/2, " XY ", c2s/2, "  checks: ", if(ok, "PASS", "FAIL"));
  print("   [kind, place, v(x), v(x-zeta), v(y), v(X), v(Y), index, ord(omega), m_xy, m_XY]  x multiplicity");
  my(keys = List(), cnt = List());
  for(i = 1, #rows, my(key = Str(rows[i]), j = 0);
    for(l = 1, #keys, if(keys[l] == key, j = l));
    if(j, cnt[j]++, listput(keys, key); listput(cnt, 1)));
  for(l = 1, #keys, print("   ", keys[l], "  x", cnt[l]));
  ok;
}

famI(c, n, m, p) = {
  my(a0 = c + (c-1)*n, g0 = gcd(c, n), tt = 2^c, e1, h1, base, qh, T1, phit, places = List(),
     eps = znprimroot(p)^((p-1)/c), zn = znprimroot(p)^((p-1)/n), eta);
  e1 = a0 - c*m;
  h1 = (x^m*y + 1)^c*x^e1*(x^n - 1);
  base = (x^n - 1)*(x^m*y + 1);
  if(c == n && n == m, qh = h1 + 1; phit = -(c-1)*n*tt*(tt+1),
     my(Nq = if(m > 1, ceil((m-1)/e1), 0)); qh = h1^Nq; phit = -(c-1)*n*tt^(Nq+1));
  T1 = qh*base/x^(m-1);
  if(type(T1) != "t_POL", error("T1 not polynomial"));
  for(k = 0, c-1, my(tau = 2*eps^k);
    listput(places, ["inf", N -> pInf(tau, n, c, N)]));
  for(k = 0, n-1, my(zeta = zn^k);
    listput(places, ["zeta", N -> pZeta(zeta, tt, a0, n, c, N)]));
  eta = znprimroot(p)^((p-1)/(2*c));  \\ eta^c = -1
  for(k = 0, g0-1, my(rho = 2*eta*eps^k);
    listput(places, ["zero", N -> pZero(rho, a0, g0, n, c, N)]));
  analyse(c, n, m, p, h1, T1, phit, tt, places);
}

subm(k, p) = {
  my(h = x + x^k*y, T = (1 + x^(k-1)*y)^(k-1), tt = 3, phit = (k-1)*3^(k-1), places = List());
  \\ the curve x + x^k y = t is C^*_x with y = (t - x)/x^k: places x -> 0 and x -> oo
  listput(places, ["x->0", N -> pS0(tt, k, N)]);
  listput(places, ["x->oo", N -> pSinf(tt, k, N)]);
  analyse(k, 0, 0, p, h, T, phit, tt, places);
}

{
  my(p = 1000003, ok);
  while(p % 840 != 1 || !isprime(p), p++);
  if(CASE[3] == 0, ok = subm(CASE[1], p), ok = famI(CASE[1], CASE[2], CASE[3], p));
  if(#CASE > 3,   \\ second prime
    p = p + 1; while(p % 840 != 1 || !isprime(p), p++);
    ok = ok && famI(CASE[1], CASE[2], CASE[3], p));
  print(if(ok, "CASE PASSED", "CASE FAILED"));
}
quit;
