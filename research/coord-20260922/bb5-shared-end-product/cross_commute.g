# For each transitive action of index <= N of G (from pi1_<name>.gap): are both component meridians
# nontrivial, and do the C_1-generator images commute with the C_2-generator images?
CrossTest := function(G, comp, N)
  local L, H, hom, gens, tot, both, noncomm, a, b, ok;
  L := LowIndexSubgroupsFpGroup(G, N);
  tot := 0; both := 0; noncomm := 0;
  for H in L do
    if Index(G, H) < 2 then continue; fi;
    hom := FactorCosetAction(G, H);
    gens := List(GeneratorsOfGroup(G), x -> Image(hom, x));
    tot := tot + 1;
    if ForAll(comp[1], i -> gens[i] = ()) or ForAll(comp[2], i -> gens[i] = ()) then continue; fi;
    both := both + 1;
    ok := ForAll(comp[1], a -> ForAll(comp[2], b -> gens[a]*gens[b] = gens[b]*gens[a]));
    if not ok then noncomm := noncomm + 1; fi;
  od;
  return [tot, both, noncomm];
end;
