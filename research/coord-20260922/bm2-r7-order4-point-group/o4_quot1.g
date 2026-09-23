F := FreeGroup("x0","x1","x2");;
x0:=F.1;; x1:=F.2;; x2:=F.3;;
rels := [
  x2^-1*x1^-1*x0*x1*x2*x1^-1*x0^-1*x1,
  (x1*x2)^2*x1^-1*x2^-1*x1^-1*x0*x1*x0^-1*x1^-1*x0^-1,
  x1^-1*x0^-1*x1*x0*x1*x2^-1*x0^-1*x2^-1*x1^-1*x0*x1*x0*x1^-1*x2
];;
G := F / rels;;
H1 := G / [G.2];;
Print("G/<<x1 (C1 mer)>> abelian invariants: ", AbelianInvariants(H1), "\n");
lisH1 := LowIndexSubgroupsFpGroup(H1, 6);;
Print("G/<<C1>> num subgroups idx<=6: ", Length(lisH1), " profile: ", List([1..6], k->Number(lisH1,H->Index(H1,H)=k)), "\n");
QUIT;
