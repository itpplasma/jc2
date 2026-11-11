# Independent review, scope S6: second engine for (I),(II), n = 1, 2, 3, and the power series
# of U for n = 1.  method=maplef4 is Maple's exact F4 (no modular arithmetic); the default
# method=fgb is Monte-Carlo and is not used here.
# Run: maple -q review_s6_maple.mpl
with(Groebner):
for n from 1 to 3 do
  be := add(b[i]*r^i, i = 1 .. n):
  U := add(u[i]*r^i, i = 0 .. 2*n+1):
  V := add(vv[i]*r^i, i = 0 .. 2*n):
  e1 := expand(U*V - (1 - be^2 - r*be^4)):
  e2 := expand(2*r*diff(U, r) - U + 3*r*V + 6*r*be^2 + 1):
  eqs := [coeffs(e1, r), coeffs(e2, r)]:
  vars := [seq(b[i], i = 1 .. n), seq(u[i], i = 0 .. 2*n+1), seq(vv[i], i = 0 .. 2*n)]:
  st := time():
  G := Basis(eqs, tdeg(op(vars)), method=maplef4):
  printf("n=%d (maplef4, exact): %d unknowns, %d equations, Groebner basis = %a, %.1fs\n", n, nops(vars), nops(eqs), G, time() - st):
end do:
# control: constant term of j0 removed -> (U,V,beta) = (1,0,0) is a solution
n := 2:
be := add(b[i]*r^i, i = 1 .. n): U := add(u[i]*r^i, i = 0 .. 2*n+1): V := add(vv[i]*r^i, i = 0 .. 2*n):
e1 := expand(U*V - (0 - be^2 - r*be^4)): e2 := expand(2*r*diff(U, r) - U + 3*r*V + 6*r*be^2 + 1):
G := Basis([coeffs(e1, r), coeffs(e2, r)], tdeg(seq(b[i], i = 1 .. n), seq(u[i], i = 0 .. 2*n+1), seq(vv[i], i = 0 .. 2*n)), method=maplef4):
printf("control (constant term of j0 removed), n=2: basis is the unit ideal: %a\n", evalb(G = [1])):
# n = 1: power series solution of U (U - 1 - 2 r U' - 6 r beta^2) = 3 r (1 - beta^2 - r beta^4), U(0) = 1
N := 6:
Us := 1 + add(c[k]*r^k, k = 1 .. N):
eq := expand(Us*(Us - 1 - 2*r*diff(Us, r) - 6*r*(B*r^2)) - 3*r*(1 - B*r^2 - r*B^2*r^4)):   # B = beta_1^2
for k from 1 to N do
  c[k] := solve(coeff(eq, r, k), c[k]):
  eq := expand(eq):
end do:
printf("n=1 series: u1=%a u2=%a u3=%a\n  u4=%a\n  u5=%a\n  u6=%a\n", c[1], c[2], c[3], factor(c[4]), factor(c[5]), factor(c[6])):
printf("n=1: gcd(numer u4, numer u5, numer u6) = %a\n", gcd(gcd(numer(c[4]), numer(c[5])), numer(c[6]))):
