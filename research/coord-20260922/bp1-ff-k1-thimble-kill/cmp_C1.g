Read("C1.g"); G1 := G;
F2 := FreeGroup(3); x := GeneratorsOfGroup(F2);
G2 := F2 / [Comm(x[2],x[1]), x[3]^-1*x[2]^-1*x[3]*x[2]*x[3]*x[2]^-1, x[3]*x[1]*x[3]*x[1]^-1*x[3]^-1*x[1]^-1];
F3 := FreeGroup(2); y := GeneratorsOfGroup(F3);
G3 := F3 / [y[1]^-1*y[2]^-1*y[1]*y[2]^2*y[1]*y[2]^-2, y[2]^-1*y[1]*y[2]*y[1]^-1*y[2]^-1*y[1]^-1*y[2]*y[1]];
for H in [G1,G2,G3] do
  Print(List(LowIndexSubgroupsFpGroup(H, 6), s -> [Index(H,s), Size(Image(FactorCosetAction(H,s)))]), "\n");
od;
Print(RelatorsOfFpGroup(G1), "\n");
QUIT;
