# reviewer count: transitive reps (subgroup classes of index 2..NMAX), C/D closures noncommuting;
# also counts reps in which every meridian is a transposition (datum shape), and max transposition-orbit.
Read(fname);
L := LowIndexSubgroupsFpGroup(G, NMAX);
tot := List([1..NMAX], i -> 0); nc := List([1..NMAX], i -> 0); tr6 := 0; wit := fail;
cC := List(mC, w -> MappedWord(w, GeneratorsOfGroup(F), GeneratorsOfGroup(G)));
cD := List(mD, w -> MappedWord(w, GeneratorsOfGroup(F), GeneratorsOfGroup(G)));
for H in L do
  k := Index(G, H); if k = 1 then continue; fi;
  hom := FactorCosetAction(G, H); im := Image(hom); tot[k] := tot[k] + 1;
  A := NormalClosure(im, Group(List(cC, x -> x^hom))); B := NormalClosure(im, Group(List(cD, x -> x^hom)));
  if not IsSubgroup(Centralizer(im, A), B) then nc[k] := nc[k] + 1;
    if wit = fail then wit := [k, List(GeneratorsOfGroup(G), x -> x^hom)]; fi; fi;
  if k = 6 and ForAll(Concatenation(cC, cD), x -> NrMovedPoints(x^hom) = 2) then tr6 := tr6 + 1; fi;
od;
Print(fname, " per-degree reps ", tot, " total ", Sum(tot), " noncomm ", nc, " total ", Sum(nc), " deg6 all-transposition ", tr6, "\n");
if wit <> fail then Print("WIT ", wit, "\n"); fi;
