# cyclic_test.g : is the ZvK complement group of NAME_data.g infinite cyclic?
# Usage: gap -q; Read("cyclic_test.g");; CyclicTest("A6_data.g", maxindex);
# Exact Tietze simplification (IsomorphismSimplifiedFpGroup is an isomorphism);
# the low-index profile is an independent finite cross-check (Z has exactly one
# subgroup class per index).  A control curve with a nonabelian group must FAIL.
n := 0;; rels := [];; braid_perm := [];; braid_conj := [];; pieces := [];;
Wd := function(F, tz) return AssocWordByLetterRep(FamilyObj(One(F)), tz); end;
CyclicTest := function(file, maxindex)
  local F, G, iso, H, prof, isZ, L;
  Read(file);
  F := FreeGroup(n);
  G := F / List(rels, r -> Wd(F, r));
  Print("file=", file, " n=", n, " braids=", Length(braid_perm), " pieces(m,expsum,S)=",
        List(pieces, pc -> [pc.m, pc.expsum, pc.S]), "\n");
  iso := IsomorphismSimplifiedFpGroup(G);
  H := Range(iso);
  isZ := Length(GeneratorsOfGroup(H)) = 1 and Length(RelatorsOfFpGroup(H)) = 0;
  Print("  simplified presentation: gens=", Length(GeneratorsOfGroup(H)), " relators=", RelatorsOfFpGroup(H), "\n");
  Print("  meridian images: ", List(GeneratorsOfGroup(G), g -> Image(iso, g)), "\n");
  L := LowIndexSubgroupsFpGroup(G, maxindex);
  prof := Collected(List(L, U -> Index(G, U)));
  Print("  low-index profile <= ", maxindex, ": ", prof, "\n");
  Print("  INFINITE CYCLIC: ", isZ, "   AbelianInvariants=", AbelianInvariants(G), "\n");
  return isZ;
end;
