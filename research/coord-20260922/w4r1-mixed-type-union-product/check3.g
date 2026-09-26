# usage: gap -q -c 'KIND:="u3"; FS:=["cA","nB","cC"]; N:=5;' check3.g
# k-component oracle: simplified presentation of G = pi_1(C^2 \ union), strand images with component labels,
# low-index counts of G vs G_1 x .. x G_k (factor groups computed separately by the same pipeline), and on
# every transitive action of degree <= N: do meridian images of distinct components commute pairwise?
Gs := [];;
for F in FS do Read(Concatenation("G_", F, ".g")); Add(Gs, G); od;
Read(Concatenation("G_", KIND, ".g"));
k := Length(FS);;
Print("H1(G) = ", AbelianInvariants(G), "  H1(G_i) = ", List(Gs, AbelianInvariants), "\n");
iso := IsomorphismSimplifiedFpGroup(G);; S := Range(iso);;
Print("G simplified: ", Length(GeneratorsOfGroup(S)), " gens, rels ", RelatorsOfFpGroup(S), "\n");
Ss := List(Gs, H -> Range(IsomorphismSimplifiedFpGroup(H)));;
for i in [1..k] do Print("G_", i, " simplified: rels ", RelatorsOfFpGroup(Ss[i]), "\n"); od;
im := List(GeneratorsOfGroup(G), g -> Image(iso, g));;
Print("fibre meridians -> ", im, "  components ", comp, "\n");
P := DirectProduct(Ss);; PS := Range(IsomorphismSimplifiedFpGroup(P));;
cnt := function(H) local L; L := LowIndexSubgroupsFpGroup(H, N);
  return List([1..N], i -> Number(L, K -> Index(H, K) = i)); end;;
LG := LowIndexSubgroupsFpGroup(S, N);;
cG := List([1..N], i -> Number(LG, K -> Index(S, K) = i));; cP := cnt(PS);;
Print("low-index classes 1..", N, ": G ", cG, "  prod ", cP, "  equal: ", cG = cP, "\n");
mer := List([1..k], c -> im{Filtered([1..Length(comp)], i -> comp[i] = c)});;
bad := List([1..k], i -> List([1..k], j -> 0));; h := 0;;
for K in LG do
  if Index(S, K) = 1 then continue; fi;
  h := FactorCosetAction(S, K);;
  for i in [1..k] do for j in [i+1..k] do
    if ForAny(mer[i], a -> ForAny(mer[j], b -> Image(h, a) * Image(h, b) <> Image(h, b) * Image(h, a))) then
      bad[i][j] := bad[i][j] + 1; fi;
  od; od;
od;
Print("transitive actions of degree 2..", N, ": ", Length(LG) - 1, "; pairs (i<j) with a noncommuting meridian pair: ", bad, "\n");
QUIT;
