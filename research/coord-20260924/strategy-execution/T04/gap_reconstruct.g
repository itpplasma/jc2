# Independent Artin-action reconstruction for the marked product presentation.
# Run with: gap -q gap_reconstruct.g

ArtinRelators := function(gens, first, n, q)
  local imgs, sig, rep, i, j, out;
  imgs := ShallowCopy(gens);
  # Apply the positive Coxeter braid (sigma_first ... sigma_(first+n-2))^q.
  for rep in [1..q] do
    for i in [first..first+n-2] do
      sig := ShallowCopy(gens);
      sig[i] := gens[i] * gens[i+1] * gens[i]^-1;
      sig[i+1] := gens[i];
      for j in [1..Length(gens)] do
        imgs[j] := MappedWord(imgs[j], gens, sig);
      od;
    od;
  od;
  out := [];
  for i in [first..first+n-1] do
    Add(out, imgs[i] * gens[i]^-1);
  od;
  return out;
end;

FA := FreeGroup("a1", "a2", "a3");;
ga := GeneratorsOfGroup(FA);;
ra := ArtinRelators(ga, 1, 3, 4);;
FB := FreeGroup("b0", "b1", "b2", "b3");;
gb := GeneratorsOfGroup(FB);;
rb := ArtinRelators(gb, 1, 4, 5);;

F := FreeGroup("a1", "a2", "a3", "b0", "b1", "b2", "b3");;
g := GeneratorsOfGroup(F);;
raFull := ArtinRelators(g, 1, 3, 4);;
rbFull := ArtinRelators(g, 4, 4, 5);;
cross := [];;
for i in [1..3] do
  for j in [4..7] do
    Add(cross, g[i] * g[j] * g[i]^-1 * g[j]^-1);
  od;
od;

GA := FA / ra;;
GB := FB / rb;;
G := F / Concatenation(raFull, rbFull, cross);;
Print("(3,4) Artin relators: ", Length(ra), "\n");
Print("(4,5) Artin relators: ", Length(rb), "\n");
Print("labelled cross commutators: ", Length(cross), "\n");
Print("H1 of first factor (free rank convention): ", AbelianInvariants(GA), "\n");
Print("H1 of second factor (free rank convention): ", AbelianInvariants(GB), "\n");
Print("H1 of combined presentation (free rank convention): ", AbelianInvariants(G), "\n");
QUIT;
