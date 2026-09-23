\\ bn2 oracle (PARI/GP route): affine intersection numbers by resultants after a
\\ random shear u = w + c*f (makes the first curve f-monic up to a constant),
\\ independent of the sympy Groebner standard-monomial count in check.py.
et = 1; ok = 0; tot = 0;
rep(name, b, info) = {tot++; if(b, ok++); print(if(b,"PASS ","FAIL "), name, " ", info);}
g1(T) = T^2;
g2(T) = T^3 + et*T;
gc(x,y) = y^2 - x*(x+et)^2;
kl(lam) = (x,y) -> x^3 - lam*y^2;
\\ I_aff(A,B) in variables (f,u): shear, check constant leading f-coefficients, take deg_w Res_f
Iaff(A, B) =
{
  my(c = 7/13, As = substvec(A, [u], [w + c*f]), Bs = substvec(B, [u], [w + c*f]));
  if(type(pollead(As, f)) != "t_INT" && type(pollead(As, f)) != "t_FRAC", error("lead A"));
  if(type(pollead(Bs, f)) != "t_INT" && type(pollead(Bs, f)) != "t_FRAC", error("lead B"));
  poldegree(polresultant(As, Bs, f), w);
}
\\ ---- A: T = V(fu-1), F|T = gamma(1+u^n); missing place over t=1 with e=n ----
{for(n = 2, 3,
  tt = 1 + u^n;
  P = u^2 + f*u*(g1(tt) - u^2);  Qp = u^3 + et*u + f*u*(g2(tt) - u^3 - et*u);
  rep(Str("A", n, ".f(fu-1)|g(F)"), subst(gc(P,Qp), f, 0) == 0 && substpol(gc(P,Qp), f*u, 1) == 0, "");
  L = [[kl(3/7), 0], [kl(1/(1+et)^2), 1], [(x,y)->y, 0]];
  for(i = 1, 3, k = L[i][1];
    kg = k(g1(t), g2(t)); ob = valuation(kg, t - 1);
    pred = n*poldegree(kg, t) - n*ob;
    Iv = Iaff(f*u - 1, k(P, Qp));
    rep(Str("A", n, ".k", i), Iv == pred && ob == L[i][2], Str("I=", Iv, " pred=", pred))));}
\\ ---- B: h19 truncations ----
aS = serreverse(x + 3/4*x^2 + O(x^6));   \\ a(f) with et*a + (3/4)a^2 = f (kappa = 1)
{for(N = 1, 3,
  aN = sum(i = 1, N, polcoef(aS, i)*f^i);
  PN = u^2 + aN;  QN = u^3 + (et + 3/2*aN)*u;
  gF = gc(PN, QN);  HN = gF / f;
  rep(Str("B", N, ".f|g"), type(HN) == "t_POL", "");
  t0 = 5/11;
  n = Iaff(PN - g1(t0), QN - g2(t0)) - 1;
  rep(Str("B", N, ".n=3N-1"), n == 3*N - 1, Str("n=", n));
  Iv = Iaff(HN, kl(3/7)(PN, QN));
  rep(Str("B", N, ".Iv=6n"), Iv == 6*n, Str("I=", Iv));
  rep(Str("B", N, ".fold on V(H_N)"), Iaff(HN, 3*aN + 2*et) > 0, ""));}
\\ ---- C: model arithmetic (bn1 M_d and M'_d) ----
{for(d = 4, 12,
  rep(Str("C.d=", d),
    (d-1 == 2 + (d-3)) && (d - (1 + (d-3)) == 2) &&
    ((d-1) + 1 - 2 == (d-2)*1) && ((d-1) + 1 - 2 == (d-1) - 1) &&
    (1 + (d-3) + 2 == d) && (1 + 0 + (d-1) == d) && ((d-1) - 1 == d - 1 + (1 - 2)), ""));}
print(if(ok == tot, "ALL PASS ", "SOME FAIL "), ok, "/", tot);
quit;
