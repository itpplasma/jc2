# Reviewer oracle: raw ZvK group from oracle_<pos>.g braids, Hurwitz action implemented here
# (images pushed forward letter by letter in time order), no Sage.
F := FreeGroup(6);; x := GeneratorsOfGroup(F);;
sig := function(i, e) local im; im := ShallowCopy(x);
  if e > 0 then im[i] := x[i]*x[i+1]/x[i]; im[i+1] := x[i];
  else im[i] := x[i+1]; im[i+1] := x[i+1]^-1*x[i]*x[i+1]; fi;
  return GroupHomomorphismByImagesNC(F, F, x, im); end;;
Counts := function(G) local L; L := LowIndexSubgroupsFpGroup(G, 5);
  return List([1..5], i -> Number(L, H -> Index(G, H) = i)); end;;
for pos in ["A", "B", "Ccusp", "Dcusp"] do
  Read(Concatenation("oracle_", pos, ".g"));
  rels := [];
  for b in braids do
    ims := ShallowCopy(x);
    for s in b do ims := List(ims, w -> Image(sig(AbsInt(s), SignInt(s)), w)); od;
    Append(rels, List([1..6], j -> ims[j]/x[j]));
  od;
  G := F/Filtered(rels, r -> not IsOne(r));;
  iso := IsomorphismSimplifiedFpGroup(G);; S := Range(iso);;
  Print("== ", pos, " comp ", comp, " H1 ", AbelianInvariants(G), " idx<=5 ", Counts(G), "\n");
  Print("   gens-> ", List(GeneratorsOfGroup(G), g -> Image(iso, g)), "\n   rels ", RelatorsOfFpGroup(S), "\n");
od;
QUIT;
