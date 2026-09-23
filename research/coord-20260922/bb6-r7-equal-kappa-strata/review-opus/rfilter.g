# Reviewer's own Keller filter (different code): K0 both meridians nontrivial,
# K1 disjoint supports of the two local meridians at every MUTUAL node, K3 supp(a)+supp(b) <= mu-1.
RFilt := function(fn, maxmu)
  local L, U, mu, hom, im, a, b, k1, p, u, v, cnt, bydeg, bad, fg;
  Read(fn); fg := FreeGeneratorsOfFpGroup(G);
  L := LowIndexSubgroupsFpGroup(G, maxmu);
  cnt := [0,0,0,0]; bydeg := List([1..maxmu], i->0); bad := 0;
  for U in L do
    mu := Index(G, U); if mu = 1 then continue; fi;
    bydeg[mu] := bydeg[mu] + 1;
    hom := FactorCosetAction(G, U); im := List(GeneratorsOfGroup(G), x->Image(hom, x));
    cnt[1] := cnt[1] + 1;
    for p in MUT do
      u := MappedWord(p[1], fg, im); v := MappedWord(p[2], fg, im);
      if u*v <> v*u then bad := bad + 1; fi;
    od;
    a := im[genC[1]]; b := im[genD[1]];
    if a = () or b = () then continue; fi; cnt[2] := cnt[2] + 1;
    k1 := true;
    for p in MUT do
      u := MappedWord(p[1], fg, im); v := MappedWord(p[2], fg, im);
      if Intersection(MovedPoints(u), MovedPoints(v)) <> [] then k1 := false; fi;
    od;
    if not k1 then continue; fi; cnt[3] := cnt[3] + 1;
    Print("  K1-pass mu=", mu, " a=", CycleStructurePerm(a), " b=", CycleStructurePerm(b),
          " supp sum=", NrMovedPoints(a)+NrMovedPoints(b), " |im|=", Size(Group(im)), "\n");
    if NrMovedPoints(a) + NrMovedPoints(b) > mu - 1 then continue; fi; cnt[4] := cnt[4] + 1;
  od;
  Print(fn, " maxmu ", maxmu, " per-degree ", bydeg{[2..maxmu]}, " sum<=6 ", Sum(bydeg{[2..Minimum(6,maxmu)]}),
        " [all,K0,K1mut,K3] ", cnt, " noncommuting-local-pairs ", bad, "\n");
end;
RFilt("V.g", 8); RFilt("L.g", 8); QUIT;
