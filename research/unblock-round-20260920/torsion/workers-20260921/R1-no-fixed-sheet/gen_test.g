# gen_test.g : coset enumeration for the chain-based joint group H = <K_1^(j0), K_2^(j0)> in G
# Usage: gap -q; Read("gen_test.g");; GenTest("K38n_data.g", [1,4], limit);
n := 0;; rels := [];; braid_perm := [];; braid_conj := [];; pieces := [];;
Wd := function(F, tz) return AssocWordByLetterRep(FamilyObj(One(F)), tz); end;
GenTest := function(file, hs, limit)
  local F, G, hom, bad, shared, j0, Ks, H, pc, pos, idx;
  Read(file);
  F := FreeGroup(n); G := F / List(rels, r -> Wd(F, r));
  hom := GroupHomomorphismByImages(F, G, GeneratorsOfGroup(F), GeneratorsOfGroup(G));
  bad := List(hs, h -> First(pieces, pc -> pc.m = 2 and pc.expsum = 2*h+1));
  shared := Intersection(bad[1].S, bad[2].S); j0 := shared[1];
  Ks := [];
  for pc in bad do
    pos := Position(pc.S, j0);
    Append(Ks, List(pc.X, xw -> Image(hom, Wd(F, pc.v[pos])^-1 * Wd(F, xw) * Wd(F, pc.v[pos]))));
  od;
  H := Subgroup(G, Ks);
  Print("H generators (words in g_1..g_n): ", List(Ks, x -> LetterRepAssocWord(UnderlyingElement(x))), "\n");
  CosetTableDefaultMaxLimit := limit;
  idx := Index(G, H);
  Print("GEN: Index(G, H) = ", idx, "  (coset limit ", limit, ")\n");
  return idx;
end;
