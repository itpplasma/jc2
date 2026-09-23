F := FreeGroup("x0","x1","x2");;
x0:=F.1;; x1:=F.2;; x2:=F.3;;
rels := [
  x2^-1*x1^-1*x0*x1*x2*x1^-1*x0^-1*x1,
  (x1*x2)^2*x1^-1*x2^-1*x1^-1*x0*x1*x0^-1*x1^-1*x0^-1,
  x1^-1*x0^-1*x1*x0*x1*x2^-1*x0^-1*x2^-1*x1^-1*x0*x1*x0*x1^-1*x2
];;
G := F / rels;;
H2 := G / [G.1,G.3];;
Print("G/<<x0,x2 (C2 mers)>> abelian invariants: ", AbelianInvariants(H2), "\n");
S2 := Image(IsomorphismSimplifiedFpGroup(H2));;
Print("simplified: ", RelatorsOfFpGroup(S2), " ngens=", Length(GeneratorsOfGroup(S2)), "\n");
lisH2 := LowIndexSubgroupsFpGroup(H2, 6);;
Print("G/<<C2>> num subgroups idx<=6: ", Length(lisH2), " profile: ", List([1..6], k->Number(lisH2,H->Index(H2,H)=k)), "\n");
QUIT;
