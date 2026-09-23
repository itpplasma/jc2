# Independent oracle for the i=2 cusp germ x(y^2-x^3): Seifert structure of the weighted
# C^*-action (weights 2,3): base = sphere minus 2 points with one cone point of order 2
# (the orbit y=0), fibre h central, c^2 = h^(+-1)  =>  G = < c, d | [c^2, d] = 1 >.
cnt := function(H, N) local L; L := LowIndexSubgroupsFpGroup(H, N);
  return List([1..N], i -> Number(L, K -> Index(H, K) = i)); end;;
F := FreeGroup(2);; f := GeneratorsOfGroup(F);;
G := F / [Comm(f[1]^2, f[2])];;
Print("Seifert model <c,d|[c^2,d]>: H1 ", AbelianInvariants(G), " low index 1..5 ", cnt(G, 5),
  " epis S3xC2 ", Length(GQuotients(G, DirectProduct(SymmetricGroup(3), CyclicGroup(IsPermGroup,2)))), "\n");
QUIT;
