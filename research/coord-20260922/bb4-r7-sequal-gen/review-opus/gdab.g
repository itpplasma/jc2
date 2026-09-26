F:=FreeGroup("x0","x1","x2","x4");; x0:=F.1;; x1:=F.2;; x2:=F.3;; x4:=F.4;;
G:=F/[x4^-1*x2*x4*x2^-1, x1*x2*x4*x0*x4*x0^-1*x4^-1*x2^-1*x1^-1*x2^-1, x1*x4*x2*x0*x2*x0^-1*x4^-1*x2^-1*x1^-1*x0^-1, x0^-1*x2^-1*x4^-1*x1^-1*x4*x1*x2*x4*x0*x1^-1];;
H:=Image(IsomorphismSimplifiedFpGroup(G));; Print(H, "\n", RelatorsOfFpGroup(H), "\n");
Print("abelian quotient: ", AbelianInvariants(G), "\n");
Print("derived subgroup index-7 LI: ", List(LowIndexSubgroupsFpGroup(G, 7), K->Index(G,K)), "\n");
QUIT;
