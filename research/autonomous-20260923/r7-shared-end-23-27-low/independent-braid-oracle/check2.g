# As check.g, but simplify first and run LowIndex on the simplified group with the meridian images.
G := 0;; comp := 0;;
Chk2 := function(file, N)
  local iso, S, m1, m2, cnt, both, bad, H, hom, a, b, i, j, P;
  Read(file);
  iso := IsomorphismSimplifiedFpGroup(G); S := Range(iso);
  m1 := List(comp[1], i -> Image(iso, GeneratorsOfGroup(G)[i])); m2 := List(comp[2], i -> Image(iso, GeneratorsOfGroup(G)[i]));
  Print(file, " abinv ", AbelianInvariants(G), " simplified rels ", RelatorsOfFpGroup(S), "\n");
  Print("  C1 meridians ", Set(List(m1, UnderlyingElement)), " C2 meridians ", Set(List(m2, UnderlyingElement)), "\n");
  cnt := List([1..N], i -> 0); both := 0; bad := 0;
  for H in LowIndexSubgroupsFpGroup(S, N) do
    cnt[Index(S, H)] := cnt[Index(S, H)] + 1;
    if Index(S, H) = 1 then continue; fi;
    hom := FactorCosetAction(S, H); a := List(m1, x -> Image(hom, x)); b := List(m2, x -> Image(hom, x));
    if ForAll(a, x -> x = ()) or ForAll(b, x -> x = ()) then continue; fi;
    both := both + 1;
    if not ForAll(a, x -> ForAll(b, y -> x*y = y*x)) then bad := bad + 1; fi;
  od;
  Print("  lowindex ", cnt, " both-nontrivial ", both, " cross-noncommuting ", bad, "\n");
end;
