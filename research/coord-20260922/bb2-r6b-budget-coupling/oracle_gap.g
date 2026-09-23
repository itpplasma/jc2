# Independent oracle: conjugacy classes of index-mu subgroups of the (4,6) end group
# (LowIndexSubgroupsFpGroup), filtered by meridian type e 1^e and residue degree one.
Count := function(a, e)
  local F, x, y, q, t, h, b, m0, l0, l1, rels, G, L, H, act, T, L1, cyc, n, mu;
  mu := 2*e;
  F := FreeGroup("x","y","q","t"); x:=F.1; y:=F.2; q:=F.3; t:=F.4;
  h := q^2; b := q*t;
  m0 := b^2*h^-1;               # v = 1
  l0 := b^-a*h^((1+a)/2);       # u = (1+a)/2, 2u - a v = 1
  rels := [ Comm(h,t), x^2/y^3, x*y^-1/m0, x^2*(x*y^-1)^-6/l0 ];
  G := F/rels;
  L := Filtered(LowIndexSubgroupsFpGroup(G, mu), H -> Index(G,H) = mu);
  n := 0;
  for H in L do
    act := FactorCosetAction(G, H);
    T := Image(act, G.4);
    cyc := CycleLengths(T, [1..mu]);
    if SortedList(cyc) <> Concatenation(ListWithIdenticalEntries(e,1), [e]) then continue; fi;
    L1 := Image(act, G.3^2*G.4^(-2*a));
    # residue degree one: ell_1 preserves the support of the e-cycle of t
    if OnSets(MovedPoints(T), L1) <> Set(MovedPoints(T)) then continue; fi;
    n := n + 1;
  od;
  return n;
end;
for e in [3] do for a in [1,5,7,9] do
  Print("a=", a, " mu=", 2*e, " e=", e, " classes=", Count(a,e), "\n");
od; od;
QUIT;
