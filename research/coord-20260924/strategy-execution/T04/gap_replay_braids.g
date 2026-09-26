# Independent Artin action on the saved seven-strand braid words.
# The positive-generator convention is x_i -> x_i*x_{i+1}*x_i^-1,
# x_(i+1) -> x_i; the inverse convention is its algebraic inverse.

Read("research/coord-20260924/strategy-execution/T04/braid_words.g");
F := FreeGroup("m1", "m2", "m3", "m4", "m5", "m6", "m7");;
gens := GeneratorsOfGroup(F);;

ApplyLetter := function(imgs, i)
  local sig, j;
  sig := ShallowCopy(gens);
  if i > 0 then
    sig[i] := gens[i] * gens[i+1] * gens[i]^-1;
    sig[i+1] := gens[i];
  else
    i := -i;
    sig[i] := gens[i+1];
    sig[i+1] := gens[i+1]^-1 * gens[i] * gens[i+1];
  fi;
  return List(imgs, w -> MappedWord(w, gens, sig));
end;

ApplyBraid := function(word)
  local imgs, i;
  imgs := ShallowCopy(gens);
  for i in word do
    imgs := ApplyLetter(imgs, i);
  od;
  return imgs;
end;

rels := [];;
for word in BraidWords do
  imgs := ApplyBraid(word);
  for i in [1..7] do
    Add(rels, imgs[i] * gens[i]^-1);
  od;
od;
G := F / rels;;
FindRoot := function(parent, i)
  while parent[i] <> i do i := parent[i]; od;
  return i;
end;
JoinRoots := function(parent, a, b)
  local ra, rb;
  ra := FindRoot(parent, a); rb := FindRoot(parent, b);
  if ra <> rb then parent[rb] := ra; fi;
end;
parent := [1..7];;
for word in BraidWords do
  perm := [1..7];;
  for letter in word do
    i := AbsInt(letter);;
    tmp := perm[i];; perm[i] := perm[i+1];; perm[i+1] := tmp;;
  od;
  for i in [1..7] do JoinRoots(parent, i, perm[i]); od;
od;
orbits := [];;
for i in [1..7] do
  root := FindRoot(parent, i);;
  pos := fail;;
  for k in [1..Length(orbits)] do
    if FindRoot(parent, orbits[k][1]) = root then pos := k; break; fi;
  od;
  if pos = fail then Add(orbits, [i]); else Add(orbits[pos], i); fi;
od;
Print("braid strand permutation orbits: ", orbits, "\n");
Print("braid events: ", Length(BraidWords), "\n");
Print("Artin fixed-meridian relators: ", Length(rels), "\n");
Print("H1 abelian invariants (free rank convention): ", AbelianInvariants(G), "\n");
QUIT;
