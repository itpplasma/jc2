F := FreeGroup("x0","x1","x2","x3");
x0:=F.1;;x1:=F.2;;x2:=F.3;;x3:=F.4;;
rels := [ x2*x1*x2*x1^-1*x2^-1*x1^-1,
          x3^-1*x1*x3*x1*x3^-1*x1^-1,
          x1*x0*x1*x0^-1*x1^-1*x0^-1,
          x3^-1*x0*x1*x0^-1*x2*x3*x2^-1*x1^-1*x0^-1*x1,
          x3^-1*x2*x3*x0*x1*x0^-1*x2^-1*x1^-1*x0^-1*x1 ];
G := F / rels;
Gs := SimplifiedFpGroup(G);
Print("simplified gens: ", GeneratorsOfGroup(Gs), "\n");
Print("simplified rels: ", RelatorsOfFpGroup(Gs), "\n");
Print("abinv: ", AbelianInvariants(Gs), "\n");
QUIT;
