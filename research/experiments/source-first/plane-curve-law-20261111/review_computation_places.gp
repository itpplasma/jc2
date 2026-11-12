\\ Independent reviewer check (PARI/gp, not Sage/Singular). Family II, fibre h1 = t = 8.
\\ All six places at infinity are parametrised EXPLICITLY through the Fermat model
\\   s^3 - u^3 = t,  s = x u,  u = (x^3-1)^m0 y + 1   (x = s/u, y = (u-1) u^(3m0) / t^m0),
\\ over F_p with p = 1 mod 3 (cube roots of unity and of t = 8 exist), at two primes.
\\ E_k : u = z, s = 2 w^k (1+z^3/8)^(1/3)           (u -> 0, three places)
\\ W_k : u = 1/z, s = w^k (1/z) (1+8 z^3)^(1/3)      (u -> oo, three places)
\\ At each place: on-curve residual of h1 and of h2 (h2 = h1(X-Y^2,Y) expanded as a polynomial),
\\ valuations of x,y,X,Y, index of T (T1 and T2 evaluated as POLYNOMIALS), omega = dx/h1_y and
\\ dX/h2_Y (h2_Y differentiated as a polynomial), the identity dT = -phi(t) omega, the degree
\\ of div(omega) (= 2g-2), sum m_p = d, conductor c_p = (d-3) m_p - ord(omega), and
\\ sum c_p = (d-1)(d-2) - 2g.
x;y;X;Y;z;

Rrec(m0) = { my(r = vector(3*m0+2), N = 3, nx);
  r[2] = 1;
  while(1, nx = (N-3*m0)/(N+1)*r[N-1]; if(nx == 0, break); r[N+2] = nx; N += 3);
  sum(j = 0, 3*m0-2, r[j+1]*x^j); }

\\ evaluate bivariate polynomial Pol(a,b) at series A,B (Horner in b)
ev(Pol, a, b, A, B) = { my(d = poldegree(Pol, b), res = 0);
  forstep(k = d, 0, -1, res = res*B + subst(polcoef(Pol, k, b), a, A)); res; }

run(m0, p) = {
  my(t = 8, D = 3*m0-2, R = Rrec(m0), q3, w3, h1, T1, h2, T2, h1y, h2Y, d1, d2, phit,
     zeta, maxpole, N, tab = List(), sumom = 0, summ1 = 0, summ2 = 0, sumc1 = 0, sumc2 = 0,
     mu = 0, B = 0, nE = 0, nW = 0, ok = 1);
  q3 = x^3 - 1; w3 = q3^m0*y + 1;
  h1 = w3^3*q3; T1 = R*w3^D;
  h2 = subst(subst(h1, x, X - Y^2), y, Y); T2 = subst(subst(T1, x, X - Y^2), y, Y);
  h1y = deriv(h1, y); h2Y = deriv(h2, Y);
  d1 = poldegree(subst(subst(h1, x, z*x), y, z*y), z);
  d2 = poldegree(subst(subst(h2, X, z*X), Y, z*Y), z);
  phit = 3*t^m0;
  zeta = znprimroot(p)^((p-1)/3);   \\ primitive cube root of unity mod p
  maxpole = (3*m0+1)*max(d2, poldegree(subst(subst(T2, X, z*X), Y, z*Y), z));
  N = maxpole + 80;
  for(k = 0, 2,
    for(kind = 0, 1,
      my(s, u, A, Bs, Xs, Ys, Tv, Tv2, Fsu, om1, om2, dT, vx, vy, vX, vY, e, m1, m2, c1, c2, oo, res1, res2);
      if(kind == 0,
        u = z + O(z^N);
        s = 2*zeta^k*(1 + Mod(1,p)/8*z^3 + O(z^N))^(1/3),
        u = 1/z + O(z^N);
        s = zeta^k*(1/z)*(1 + Mod(8,p)*z^3 + O(z^N))^(1/3));
      A = s/u; Bs = (u - 1)*u^(3*m0)/t^m0;
      Xs = A + Bs^2; Ys = Bs;
      res1 = valuation(ev(h1*Mod(1,p), x, y, A, Bs) - t, z);
      res2 = valuation(ev(h2*Mod(1,p), X, Y, Xs, Ys) - t, z);
      Tv = ev(T1*Mod(1,p), x, y, A, Bs);
      Tv2 = ev(T2*Mod(1,p), X, Y, Xs, Ys);
      Fsu = sum(j = 0, D, polcoef(R, j)*s^j*u^(D-j));
      om1 = deriv(A, z)/ev(h1y*Mod(1,p), x, y, A, Bs);
      om2 = deriv(Xs, z)/ev(h2Y*Mod(1,p), X, Y, Xs, Ys);
      dT = deriv(Tv, z);
      vx = valuation(A, z); vy = valuation(Bs, z);
      vX = valuation(Xs, z); vY = valuation(Ys, z);
      if(kind == 0,
        e = valuation(Tv - polcoef(Tv, 0, z), z); nE++; B += e,
        e = -valuation(Tv, z); nW++; mu += e);
      oo = valuation(om1, z);
      m1 = -min(min(vx, vy), 0); m2 = -min(min(vX, vY), 0);
      c1 = (d1-3)*m1 - oo; c2 = (d2-3)*m2 - oo;
      sumom += oo; summ1 += m1; summ2 += m2; sumc1 += c1; sumc2 += c2;
      \\ residual checks: on the curve, same T in both frames, F(s,u) = T, dT = -phi omega, omegas agree
      ok = ok && res1 > 20 && res2 > 20
              && valuation(Tv - Tv2, z) > 20 && valuation(Tv - Fsu, z) > 20
              && valuation(dT + phit*om1, z) > oo + 20 && valuation(om1 - om2, z) > oo + 20;
      listput(tab, [if(kind == 0, "E", "W"), k, vx, vy, vX, vY, e, oo, m1, c1, m2, c2]));
  );
  my(g = sumom/2 + 1);
  print("m0=", m0, " p=", p, "  d_xy=", d1, " d_XY=", d2, "  places: E=", nE, " W=", nW,
        "  g=", g, " (from deg div omega = ", sumom, ")  mu=", mu, " B=", B,
        "  chi=2-2g-r=", 2-2*g-nE-nW, " mu-B=", mu-B);
  print("   sum m_p: xy ", summ1, " XY ", summ2, "   sum c_p: xy ", sumc1, " =? (d-1)(d-2)-2g ",
        (d1-1)*(d1-2)-2*g, " | XY ", sumc2, " =? ", (d2-1)*(d2-2)-2*g,
        "   Delta_inf(XY)=sum c/2=", sumc2/2, "  Theta=2Delta-r=", sumc2-nE-nW,
        " d(d-3)+mu-B=", d2*(d2-3)+mu-B);
  print("   [kind,k, v(x),v(y), v(X),v(Y), index, ord(omega), m_xy, c_xy, m_XY, c_XY]");
  for(i = 1, #tab, print("   ", tab[i]));
  my(ok2 = ok && summ1 == d1 && summ2 == d2 && sumc1 == (d1-1)*(d1-2)-2*g && sumc2 == (d2-1)*(d2-2)-2*g
           && 2-2*g-nE-nW == mu-B);
  \\ Keller conductor rule: c = (d-3)m + 1 - e at E, (d-3)m + 1 + e_W at W
  for(i = 1, #tab, my(r = tab[i]);
    if(r[1] == "E", ok2 = ok2 && r[10] == (d1-3)*r[9]+1-r[7] && r[12] == (d2-3)*r[11]+1-r[7],
                    ok2 = ok2 && r[10] == (d1-3)*r[9]+1+r[7] && r[12] == (d2-3)*r[11]+1+r[7]));
  print("   all residual and ledger checks: ", if(ok2, "PASS", "FAIL"));
  ok2;
}

allok = 1;
{
  my(p1 = 1000003, p2 = 2147483647);
  if(p1 % 3 != 1 || p2 % 3 != 1 || !isprime(p1) || !isprime(p2), error("bad primes"));
  for(m0 = 1, 3, allok = allok && run(m0, p1));
  allok = allok && run(2, p2);
  print(if(allok, "ALL FAMILY-II PLACE CHECKS PASSED", "SOME CHECK FAILED"));
}
quit;
