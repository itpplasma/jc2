F := FreeGroup("x0","x1","x2");;
x0:=F.1;; x1:=F.2;; x2:=F.3;;
rels := [
  x2^-1*x1^-1*x0*x1*x2*x1^-1*x0^-1*x1,
  (x1*x2)^2*x1^-1*x2^-1*x1^-1*x0*x1*x0^-1*x1^-1*x0^-1,
  x1^-1*x0^-1*x1*x0*x1*x2^-1*x0^-1*x2^-1*x1^-1*x0*x1*x0*x1^-1*x2
];;
G := F / rels;;
Print("abelian invariants: ", AbelianInvariants(G), "\n");
lis := LowIndexSubgroupsFpGroup(G, 5);;
Print("num subgroups index<=5: ", Length(lis), "\n");
Print("index counts: ", List([1..5], k -> Number(lis, H -> Index(G,H)=k)), "\n");
QUIT;
