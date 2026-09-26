F := FreeGroup("x0","x1","x2");;
x0:=F.1;; x1:=F.2;; x2:=F.3;;
rels := [
  x2^-1*x1^-1*x0*x1*x2*x1^-1*x0^-1*x1,
  (x1*x2)^2*x1^-1*x2^-1*x1^-1*x0*x1*x0^-1*x1^-1*x0^-1,
  x1^-1*x0^-1*x1*x0*x1*x2^-1*x0^-1*x2^-1*x1^-1*x0*x1*x0*x1^-1*x2
];;
G := F / rels;;
gg := GeneratorsOfGroup(G);;
c1 := gg[2];; a := gg[1];; b := gg[3];;
Print("x1 (C1 mer) central? ", ForAll(gg, g -> c1*g=g*c1), "\n");
Print("x0*x2 (C2 product) central? ", ForAll(gg, g -> (a*b)*g=g*(a*b)), "\n");
# order of G/<<x1>> (should relate to killing C1)
H1 := G / [c1];;
Print("G/<<C1 meridian>> abelian invariants: ", AbelianInvariants(H1), "\n");
lisH1 := LowIndexSubgroupsFpGroup(H1, 6);;
Print("G/<<C1>> num subgroups idx<=6: ", Length(lisH1), " profile: ", List([1..6], k->Number(lisH1,H->Index(H1,H)=k)), "\n");
H2 := G / [a,b];;
Print("G/<<C2 meridians>> abelian invariants: ", AbelianInvariants(H2), "\n");
QUIT;
