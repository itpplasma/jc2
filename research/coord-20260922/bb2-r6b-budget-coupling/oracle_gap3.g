# Independent oracle, 3-generator form: y eliminated by y = m0^-1 x.
Count := function(a, e)
  local F, x, q, t, h, b, m0, l0, rels, G, L, H, act, T, L1, n, mu;
  mu := 2*e;
  F := FreeGroup("x","q","t"); x:=F.1; q:=F.2; t:=F.3;
  h := q^2; b := q*t; m0 := b^2*h^-1; l0 := b^-a*h^((1+a)/2);
  rels := [ Comm(h,t), x^2/(m0^-1*x)^3, x^2*m0^-6/l0 ];
  G := F/rels;
  L := Filtered(LowIndexSubgroupsFpGroup(G, mu), H -> Index(G,H) = mu);
  n := 0;
  for H in L do
    act := FactorCosetAction(G, H);
    T := Image(act, G.3);
    if SortedList(CycleLengths(T, [1..mu])) <>
       Concatenation(ListWithIdenticalEntries(e,1), [e]) then continue; fi;
    L1 := Image(act, G.2^2*G.3^(-2*a));
    if OnSets(Set(MovedPoints(T)), L1) <> Set(MovedPoints(T)) then continue; fi;
    n := n + 1;
  od;
  return n;
end;
