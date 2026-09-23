F := FreeGroup("x0","x1","x2");;
x0:=F.1;; x1:=F.2;; x2:=F.3;;
rels := [
  x2*x1^-1*x0*x1*x2^-1*x1^-1*x0^-1*x1,
  x0^-1*x1*x2*x1*(x2^-1*x1^-1)^2*x0*x1*x0*x1^-1,
  x2^-1*x0^-1*x2^-1*x1^-1*x0*x1*x0*x1^-1*x2*x1^-1*x0^-1*x1*x0*x1
];;
G := F / rels;;
Print("abelian invariants: ", AbelianInvariants(G), "\n");
lis := LowIndexSubgroupsFpGroup(G, 5);;
Print("num subgroups index<=5: ", Length(lis), "\n");
Print("index counts: ", List([1..5], k -> Number(lis, H -> Index(G,H)=k)), "\n");
# centrality of C1 meridian x1
Print("x1 central? ", ForAll(GeneratorsOfGroup(G), g -> x1*g=g*x1), "\n");
# also test product of C2 meridians x0*x2 centrality
Print("x0*x2 central? ", ForAll(GeneratorsOfGroup(G), g -> (x0*x2)*g=g*(x0*x2)), "\n");
QUIT;
