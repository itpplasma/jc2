\\ Engine 2 (PARI/gp): radical via gcd (no factorisation of D), exceptional t-set
\\ from disc_x and lc_x of the radical, plus pointwise distinct-root counts.
x; y; t;
comps = [["mt", -t^2-4/3, t^3/2], ["n1", -1-t^2, -t*(1+t^2)/2], ["n2", -2-2*t^2, -t*(1+t^2)]];
{
for (i = 1, 3,
  nm = comps[i][1]; b = comps[i][2]; e0 = comps[i][3]; c1 = 1 + 3*b/2;
  F = (y^2 - x*(x+1)^2) * ((y-e0)^2 - (x-b)*(x-b+c1)^2);
  D = poldisc(F, y);                       \\ polynomial in x over Q[t]
  g = gcd(D, deriv(D, x));
  Q = D \ g;                               \\ radical in x (up to t-content)
  Q = Q / content(Q);
  k = poldegree(Q, x);
  E = pollead(D, x) * pollead(Q, x) * poldisc(Q, x) * content(D) ;
  E = factor(E)[,1]~;
  print(nm, ": deg_x D=", poldegree(D,x), " k=", k, " E-factors=", E);
  \\ pointwise oracle: distinct roots of D(t0,.) at 25 random rationals
  bad = 0;
  for (j = 1, 25, t0 = (random(2001)-1000)/(random(97)+1);
    D0 = subst(D, t, t0); d0 = poldegree(D0, x);
    kk = d0 - poldegree(gcd(D0, deriv(D0, x)), x);
    if (d0 != 12 || kk != k, bad++; print("  anomaly at t0=", t0)));
  print("  random-rational check: ", 25-bad, "/25 have deg 12 and k=", k);
  \\ at each exceptional root: count drops (work mod the minimal polynomial)
  for (j = 1, #E, p = E[j]; if (poldegree(p, t) == 0, next);
    r = if (poldegree(p,t)==1, -polcoeff(p,0,t)/polcoeff(p,1,t), Mod(t, p));
    D0 = substpol(D, t, t); D0 = subst(D, t, r);
    d0 = poldegree(D0, x);
    if (D0 == 0, print("  E-root ", p, ": D identically 0"); next);
    kk = d0 - poldegree(gcd(D0, deriv(D0, x)), x);
    print("  E-root ", p, ": deg_x=", d0, " distinct=", kk));
);
}
quit;
