# Behavioural oracle: count transitive actions (index 2..N) with both meridians nontrivial, and those where the
# normal closures of the two meridian images fail to commute. Meridians are the first dic word of each component.
CrossTestN := function(G, m1, m2, N)
  local L, H, hom, P, a, b, N1, N2, cnt, both, bad;
  L := LowIndexSubgroupsFpGroup(G, N); cnt := List([1..N], i -> 0); both := 0; bad := 0;
  for H in L do
    cnt[Index(G, H)] := cnt[Index(G, H)] + 1;
    if Index(G, H) = 1 then continue; fi;
    hom := FactorCosetAction(G, H); P := Image(hom);
    a := Image(hom, m1); b := Image(hom, m2);
    if a = () or b = () then continue; fi;
    both := both + 1;
    N1 := NormalClosure(P, Group(a)); N2 := NormalClosure(P, Group(b));
    if not ForAll(GeneratorsOfGroup(N1), u -> ForAll(GeneratorsOfGroup(N2), v -> u*v = v*u)) then bad := bad + 1; fi;
  od;
  return [cnt, both, bad];
end;
