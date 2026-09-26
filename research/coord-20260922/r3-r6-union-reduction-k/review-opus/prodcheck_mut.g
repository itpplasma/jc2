# Reviewer's product oracle. T23 factor: a -> [[1,1],[0,1]], b -> [[1,0],[-1,1]] in SL2(Z) together with the
# exponent sum; B_3 -> SL2(Z) x Z is injective (kernel of B_3 -> SL2(Z) is <(ab)^6>, exponent sum 12).
# Z factor: exponent sum. A word is trivial in the product iff trivial in every factor.
MA := [[1,1],[0,1]];; MB := [[1,0],[-1,1]];;
Assert(0, MA*MB*MA = MB*MA*MB and MA*MB <> MB*MA);
Read(Concatenation("R_", KIND, ".g"));
iso := IsomorphismSimplifiedFpGroup(G);; S := Range(iso);; sg := GeneratorsOfGroup(S);;
fs := FreeGeneratorsOfFpGroup(S);;
imgs := List(GeneratorsOfGroup(G), g -> Image(iso, g));;
# factor of each simplified generator: the component of a strand generator mapping onto it
fac := List(sg, s -> comp[PositionProperty(imgs, w -> UnderlyingElement(w) = UnderlyingElement(s))]);;
Print(KIND, ": simplified ", Length(sg), " gens, factors ", fac, ", ", Length(RelatorsOfFpGroup(S)), " rels\n");
ncomp := Maximum(comp);; role := [];;
for c in [1..ncomp] do
  L := Filtered([1..Length(sg)], i -> fac[i] = c);
  if Length(L) = 2 then role[L[1]] := MA; role[L[2]] := MB; elif Length(L) = 1 then role[L[1]] := "Z"; fi;
od;
triv := function(w)   # w in free group on fs
  local c, M, e, i, ok, lt; ok := true;
  lt := LetterRepAssocWord(w);
  for c in [1..ncomp] do
    M := [[1,0],[0,1]]; e := 0;
    for i in lt do
      if fac[AbsInt(i)] = c then
        e := e + SignInt(i);
        if role[AbsInt(i)] <> "Z" then
          if i > 0 then M := M*role[i]; else M := M*role[-i]^-1; fi; fi;
      fi;
    od;
    if e <> 0 or M <> [[1,0],[0,1]] then ok := false; fi;
  od;
  return ok;
end;;
rels := RelatorsOfFpGroup(S);;
Print("relators trivial in product: ", List(rels, triv), "\n");
# product presentation relators (commutators across factors, braid relation within T23 factors)
need := [];;
for i in [1..Length(sg)] do for j in [i+1..Length(sg)] do
  if fac[i] <> fac[j] then Add(need, Comm(fs[i], fs[j])); 
  else Add(need, fs[i]*fs[j]*fs[i]*(fs[j]*fs[i]*fs[j])^-1); fi;
od; od;
cyc := function(u, v) local a, b, n, k; a := LetterRepAssocWord(u); b := LetterRepAssocWord(v); n := Length(a);
  if Length(b) <> n then return false; fi;
  for k in [0..n-1] do
    if Concatenation(a{[k+1..n]}, a{[1..k]}) in [b, -Reversed(b)] then return true; fi; od; return false; end;;
Print("product relators present (cyclic/inverse): ", Number(need, n -> ForAny(rels, r -> cyc(r, n))), " of ", Length(need), "\n");
# second, weaker check independent of verbatim presence: low-index counts of S and of the product
P := FreeGroup(5);; pg := GeneratorsOfGroup(P);;
PR := Concatenation([pg[1]*pg[2]*pg[1]*(pg[2]*pg[1]*pg[2])^-1, pg[4]*pg[5]*pg[4]*(pg[5]*pg[4]*pg[5])^-1],
   List(Filtered(Combinations([1..5],2), c -> not (c in [[1,2],[4,5]])), c -> Comm(pg[c[1]], pg[c[2]])));;
PP := P/PR;;
Print("LI 1..4 G ", List([1..4], n -> Number(LowIndexSubgroupsFpGroup(S, n), K -> Index(S,K) = n)),
      " prod ", List([1..4], n -> Number(LowIndexSubgroupsFpGroup(PP, n), K -> Index(PP,K) = n)), "\n");

# mutation control: flip the sign of one letter (position 3) in each mixed relator; oracle must reject
for r in Filtered(rels, r -> Length(r) > 6) do
  lt := ShallowCopy(LetterRepAssocWord(r)); lt[3] := -lt[3];
  Print("mutant of len ", Length(lt), " trivial? ", triv(AssocWordByLetterRep(FamilyObj(r), lt)), "\n");
od;
Print("sanity: [a,b] trivial? ", MA*MB = MB*MA, "  (ab)^3 = -I: ", (MA*MB)^3 = -[[1,0],[0,1]], "\n");
QUIT;
