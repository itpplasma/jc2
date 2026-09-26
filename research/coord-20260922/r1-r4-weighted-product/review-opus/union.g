# G (union) vs G1 x G2 (components), all from the reviewer's own ZvK presentations; N = low-index bound
Read(Concatenation("R_", C1, ".g")); G1 := G;; Read(Concatenation("R_", C2, ".g")); G2 := G;;
Read(Concatenation("R_", NAME, ".g"));
iso := IsomorphismSimplifiedFpGroup(G);; S := Range(iso);;
S1 := Range(IsomorphismSimplifiedFpGroup(G1));; S2 := Range(IsomorphismSimplifiedFpGroup(G2));;
Print(NAME, " rels ", RelatorsOfFpGroup(S), "\n G1 ", RelatorsOfFpGroup(S1), "\n G2 ", RelatorsOfFpGroup(S2), "\n");
Print(" strand imgs ", List(GeneratorsOfGroup(G), g -> Image(iso, g)), " comp ", comp, "\n");
P := Range(IsomorphismSimplifiedFpGroup(DirectProduct(S1, S2)));;
cnt := function(H) local L; L := LowIndexSubgroupsFpGroup(H, N);
  return List([1..N], i -> Number(L, K -> Index(H, K) = i)); end;;
a := cnt(S);; b := cnt(P);; Print(" LI ", a, " G1xG2 ", b, " equal ", a = b, "\n");
QUIT;
