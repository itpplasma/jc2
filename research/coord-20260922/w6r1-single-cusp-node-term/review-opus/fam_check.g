# Reviewer check of family F_s in GAP (left-to-right products; author used right-to-left in Python).
# Sheet "0" of the proof is point 1 here; block j = {a,b,b',a'} = 4j-2..4j+1.
Chk := function(s)
  local mu, a, b, bp, ap, U, V, M, L, Mp, Mq, R, Rc, K, H, HT, orbK, n1, d, cyc, E, chiX, nodeorb, j, ok;
  mu := 4*s+1;
  a := j -> 4*j-2; b := j -> 4*j-1; bp := j -> 4*j; ap := j -> 4*j+1;
  U := (); V := (); M := ();
  for j in [1..s] do
    U := U * CycleFromList([a(j), b(j), bp(j)]);
    V := V * CycleFromList([a(j), b(j), bp(j), ap(j)]);
  od;
  M := V^-1 * U;                               # = U o V^-1 in function notation
  ok := M = Product(List([1..s], j -> (a(j), ap(j))));
  ok := ok and U^3 = V^4;                      # relation u^3 = v^4
  L := ();
  for j in [1..s-1] do L := L * (a(j), b(j+1)) * (ap(j), bp(j+1)); od;
  L := L * (a(s), 1) * (ap(s), bp(1));
  Mp := M^(L^-1); Mq := M^L;                   # L M L^-1 and L^-1 M L (GAP x^g = g^-1 x g)
  R := Difference([1..mu], MovedPoints(M)); Rc := MovedPoints(M); d := Length(R);
  ok := ok and IsSubset(R, MovedPoints(Mp)) and IsSubset(R, MovedPoints(Mq)) and Mp*M = M*Mp;
  ok := ok and Number(R, i -> i^Mp = i) = 2*d - mu;
  K := Group(U, V); orbK := Orbits(K, [1..mu]);
  n1 := Number(orbK, o -> Length(o) = 1);
  ok := ok and n1 = 1 and ForAll(orbK, o -> Length(o) = 1 or not IsAbelian(Action(K, o)));
  cyc := Length(Rc)/2;                         # s = number of M-cycles = Z components (lambda = 1)
  ok := ok and ForAll([1..s], j -> (U^3*M^-12) = ());   # longitude trivial
  E := Sum(Filtered(orbK, o -> Length(o) > 1), o -> Length(o) - 2);
  ok := ok and mu - 1 = 2*cyc + E;             # budget (B)
  nodeorb := Length(Orbits(Group(M, Mp), [1..mu]));
  chiX := mu*1 + (1-2-1)*(d + cyc) + Length(orbK) + nodeorb;
  ok := ok and chiX = 1 + cyc;
  ok := ok and 1 = mu + d*(1-2-1) + (2*d-mu) + n1;      # (4.2), N=1
  H := Group(U, V, L);
  ok := ok and IsTransitive(H, [1..mu]) and not IsTransitive(K, [1..mu]);
  ok := ok and L in DerivedSubgroup(H);
  Print("s=", s, " mu=", mu, " d=", d, " ok=", ok, " |H|=mu!:", Size(H) = Factorial(mu),
        " |H|=mu!/2:", Size(H) = Factorial(mu)/2, " blockimg=", StructureDescription(Action(K, orbK[2])), "\n");
end;
for s in [1..7] do Chk(s); od;
QUIT;
