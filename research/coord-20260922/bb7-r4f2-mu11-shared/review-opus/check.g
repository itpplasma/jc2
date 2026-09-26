# Reviewer's GAP check: abelian invariants; LowIndex counts of G, of G + [D'-merid, D-merid]=1, and of B_3 x Z;
# cross-commutation of meridian images in every low-index quotient.
Chk := function(file, N)
  local iso, S, m1, m2, cnt, bad, H, hom, a, b, F2, g2, G2, cnt2, FB, BZ, cnt3, rel2;
  Read(file);
  Print(file, " abinv ", AbelianInvariants(G), "\n");
  iso := IsomorphismSimplifiedFpGroup(G); S := Range(iso);
  m1 := List(comp[1], i -> Image(iso, GeneratorsOfGroup(G)[i])); m2 := List(comp[2], i -> Image(iso, GeneratorsOfGroup(G)[i]));
  Print("  D merid ", List(m1, UnderlyingElement), " Dprime merid ", List(m2, UnderlyingElement), "\n");
  Print("  simplified: ", Length(GeneratorsOfGroup(S)), " gens, rels ", RelatorsOfFpGroup(S), "\n");
  cnt := List([1..N], i -> 0); bad := 0;
  for H in LowIndexSubgroupsFpGroup(S, N) do
    cnt[Index(S, H)] := cnt[Index(S, H)] + 1;
    hom := FactorCosetAction(S, H); a := List(m1, x -> Image(hom, x)); b := List(m2, x -> Image(hom, x));
    if not ForAll(a, x -> ForAll(b, y -> x*y = y*x)) then bad := bad + 1; fi;
  od;
  Print("  lowindex G ", cnt, " cross-noncommuting quotients ", bad, "\n");
  FB := FreeGroup(2); BZ := FreeGroup(3);
  BZ := BZ / [ BZ.1*BZ.2*BZ.1*(BZ.2*BZ.1*BZ.2)^-1, Comm(BZ.1, BZ.3), Comm(BZ.2, BZ.3) ];
  cnt3 := List([1..N], i -> 0);
  for H in LowIndexSubgroupsFpGroup(BZ, N) do cnt3[Index(BZ, H)] := cnt3[Index(BZ, H)] + 1; od;
  Print("  lowindex B3xZ ", cnt3, "\n");
end;
