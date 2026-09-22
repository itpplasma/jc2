# usage: gap -q -c 'KIND:="a4n"; F1:="a4"; F2:="n25"; N:=6;' check_P.g
# Oracle for (P_w) on one union: G = pi_1 of the union (ZvK presentation G_KIND.g), G1, G2 the separately
# computed component groups. Compares H1, Tietze-simplified presentations, low-index counts of G with those of
# G1 x G2, and on EVERY transitive action of G of degree <= N checks that the images of the Gamma_1 meridians
# commute with the images of the Gamma_2 meridians (the product prediction; Lemma C input).
Read(Concatenation("G_", F1, ".g")); G1 := G;;
Read(Concatenation("G_", F2, ".g")); G2 := G;;
Read(Concatenation("G_", KIND, ".g"));
Print("H1(G) = ", AbelianInvariants(G), "  H1(G1) = ", AbelianInvariants(G1), "  H1(G2) = ", AbelianInvariants(G2), "\n");
iso := IsomorphismSimplifiedFpGroup(G);; S := Range(iso);;
S1 := Range(IsomorphismSimplifiedFpGroup(G1));; S2 := Range(IsomorphismSimplifiedFpGroup(G2));;
Print("G simplified: ", Length(GeneratorsOfGroup(S)), " gens, rels ", RelatorsOfFpGroup(S), "\n");
Print("G1 simplified: rels ", RelatorsOfFpGroup(S1), "\nG2 simplified: rels ", RelatorsOfFpGroup(S2), "\n");
im := List(GeneratorsOfGroup(G), g -> Image(iso, g));;
Print("fibre meridians -> ", im, "  components ", comp, "\n");
P := DirectProduct(S1, S2);; PS := Range(IsomorphismSimplifiedFpGroup(P));;
cnt := function(H) local L; L := LowIndexSubgroupsFpGroup(H, N);
  return List([1..N], i -> Number(L, K -> Index(H, K) = i)); end;;
LG := LowIndexSubgroupsFpGroup(S, N);;
cG := List([1..N], i -> Number(LG, K -> Index(S, K) = i));; cP := cnt(PS);;
Print("low-index classes 1..", N, ": G ", cG, "  G1xG2 ", cP, "  equal: ", cG = cP, "\n");
m1 := im{Filtered([1..Length(comp)], i -> comp[i] = 1)};; m2 := im{Filtered([1..Length(comp)], i -> comp[i] = 2)};;
bad := 0;; cen := 0;; h := 0;; I := 0;;
for K in LG do
  if Index(S, K) = 1 then continue; fi;
  h := FactorCosetAction(S, K);; I := Image(h);;
  if ForAny(m1, a -> ForAny(m2, b -> Image(h, a) * Image(h, b) <> Image(h, b) * Image(h, a))) then bad := bad + 1; fi;
  if ForAll(m2, b -> ForAll(GeneratorsOfGroup(I), g -> g * Image(h, b) = Image(h, b) * g)) then cen := cen + 1; fi;
od;
Print("transitive actions of degree 2..", N, ": ", Length(LG) - 1, "; with [m1,m2] <> 1: ", bad,
      "; with every Gamma_2 meridian central in the image: ", cen, "\n");
QUIT;
