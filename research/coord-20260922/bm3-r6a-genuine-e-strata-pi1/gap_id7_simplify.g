F := FreeGroup("x1","x2");
x1:=F.1;; x2:=F.2;;
rels := [ x1^2*x2^-3*x1, x2*x1^-1*x2^-1*x1^-1*x2*x1 ];
G := F / rels;
G := SimplifiedFpGroup(G);
Print("gens: ", GeneratorsOfGroup(G), "\n");
Print("rels: ", RelatorsOfFpGroup(G), "\n");
Print("abinv: ", AbelianInvariants(G), "\n");
QUIT;
