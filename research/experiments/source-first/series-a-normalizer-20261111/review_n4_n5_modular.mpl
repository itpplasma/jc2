# Reviewer observation beyond the packet: n = 4, 5 with a MODULAR engine only.
# Maple's method=fgb is Monte-Carlo (documented error probability < 10^-18); the exact
# engines tried (Singular std and slimgb, Maple method=maplef4) did not finish n = 4 in 110 s.
# Modular evidence is not a characteristic-zero result; n >= 4 stays open.
# Run: maple -q review_n4_n5_modular.mpl
with(Groebner):
for n from 4 to 5 do
  be := add(b[i]*r^i, i = 1 .. n): U := add(u[i]*r^i, i = 0 .. 2*n+1): V := add(vv[i]*r^i, i = 0 .. 2*n):
  e1 := expand(U*V - (1 - be^2 - r*be^4)): e2 := expand(2*r*diff(U, r) - U + 3*r*V + 6*r*be^2 + 1):
  vars := [seq(b[i], i = 1 .. n), seq(u[i], i = 0 .. 2*n+1), seq(vv[i], i = 0 .. 2*n)]:
  st := time[real]():
  G := Basis([coeffs(e1, r), coeffs(e2, r)], tdeg(op(vars)), method=fgb):
  printf("n=%d (R=%d) method=fgb (Monte-Carlo): %d unknowns, basis = [1]: %a, %.1fs\n", n, 2*n+1, nops(vars), evalb(G=[1]), time[real]() - st):
end do:
