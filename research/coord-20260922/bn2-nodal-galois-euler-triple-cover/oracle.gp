\\ bn2 independent oracle (PARI/GP): specialization Galois groups, factorizations, closed-form a(f).
\\ Run: timeout 120 gp -q oracle.gp

T;f;u;
et = 7/3; kp = -5/2; npass = 0; ntot = 0;
ok(name, c) = ntot++; if(c, npass++; print("PASS ", name), print("FAIL ", name));
Phi(P, Q) = 'T^3 - (2*et + 3*P)*'T + 2*Q;
cusp(X, Y) = (X + 2*et/3)^3 - Y^2;


\\ O1 formal pair: a(f) by the closed form 2/3(-et+sqrt(et^2+3 kp f)), not by recursion
N = 8; aser = 2/3*(-et + sqrt(et^2 + 3*kp*f + O(f^(N+1))));
ok("O1 et a+3/4 a^2 = kp f", et*aser + 3/4*aser^2 - kp*f == O(f^(N+1)));
P0 = u^2 + aser; Q0 = u^3 + (et + 3/2*aser)*u;
ok("O2 formal pair: T=u is a root of Phi_F0 mod f^N", subst(Phi(P0, Q0), 'T, u) == O(f^(N+1)));
\\ remaining quadratic mod f and its discriminant
q0 = 'T^2 + u*'T - (2*u^2 + 2*et);
ok("O3 Phi_F0 mod f = (T-u)*q0", substpol(Phi(u^2, u^3 + et*u), 'T, 'T) == ('T - u)*q0);
ok("O4 disc q0 = 9u^2+8eta, not a square", poldisc(q0, 'T) == 9*u^2 + 8*et && !issquare(9*u^2 + 8*et));
\\ O5 truncation k=2: exact polynomial pair, factor over Q[T,f,u]
a2 = truncate(aser); a2 = polcoef(a2, 1, f)*f + polcoef(a2, 2, f)*f^2;
P2 = u^2 + a2; Q2 = u^3 + (et + 3/2*a2)*u;
fa = factor(Phi(P2, Q2));
ok("O5 truncation k=2: Phi = linear*quadratic", #fa~ == 2 && vecsort([poldegree(fa[i,1], 'T) | i <- [1..2]]) == [1, 2]);
fd = factor(cusp(P2, Q2));
ok("O6 truncation k=2: D has a square factor (fold 2eta+3a_2)", vecmax(fd[,2]) >= 2);
\\ O7-O9 control automorphism (same map as check.py): D squarefree, specialization S3
p1 = f + 2/3*u^2 - u^3/5; Bq = u + 3/7*p1^2 - p1; FA = [p1 + Bq/2, Bq];
JA = deriv(FA[1], f)*deriv(FA[2], u) - deriv(FA[1], u)*deriv(FA[2], f);
ok("O7 control J = 1", JA == 1);
fD = factor(cusp(FA[1], FA[2]));
ok("O8 control D squarefree", vecmax(fD[,2]) == 1 && !issquare(cusp(FA[1], FA[2])));
setrand(20260923); gs = [];
for(i = 1, 6, fv = random(97) - 48; uv = random(89) - 44; \
  c = subst(subst(Phi(FA[1], FA[2]), f, fv), u, uv); \
  if(polisirreducible(c), gs = concat(gs, polgalois(c)[1])));
ok(Str("O9 control specializations: Galois orders ", gs), #gs > 0 && vecmax(gs) == 6);
\\ O10 Euler identity for M_d as a polynomial identity in d,k
chiRH = 3 - ('d - 2*'k) - 'd;
chiInt = 3*'d*('k-1) + 3*('d-2)*(-'k) + 3 + 2*'d*(-'k) + 'd + 2*('d-2)*'k;
ok("O10 M_d chi(X) two ways agree", chiRH == chiInt);
print("SUMMARY ", npass, "/", ntot, " PASS");
quit;
