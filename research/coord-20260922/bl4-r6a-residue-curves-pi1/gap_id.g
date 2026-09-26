F := FreeGroup(3);;
x0:=F.1;; x2:=F.2;; x3:=F.3;;
rels := [
  x0^-1*x3*x0*x3^-1,
  x3*x2^-1*x3^-1*x2^-1*x0^-1*x2*x0*x2*x3*x2*x3^-1*x2^-1,
  (x0*x2*x3)^2*x2*(x3^-1*x2^-1)^2*x0^-1*x3^-1*x2^-1,
  x0^-1*x2*x3*x2*x3^-1*x2^-1*x0*x2*x3*x2*x0^-1*x2^-1*x3^-1*x2^-1
];;
G := F/rels;;
GS := Image(IsomorphismSimplifiedFpGroup(G));;
Print("Simplified: ", RelatorsOfFpGroup(GS), "\n");
Print("Ngens simplified: ", Length(GeneratorsOfGroup(GS)), "\n");
Print("Abelian invariants: ", AbelianInvariants(G), "\n");
# low index subgroup profile
for n in [2,3,4,5,6,7] do
  L := LowIndexSubgroupsFpGroup(G, n);
  Print("index<=", n, " count so far handled\n");
od;
