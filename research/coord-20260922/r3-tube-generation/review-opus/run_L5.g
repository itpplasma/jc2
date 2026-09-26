F:=FreeGroup("g1","g2","g3");; g1:=F.1;; g2:=F.2;; g3:=F.3;;
rels:=[(g1)^-1*g1, (g2)^-1*g2*g3*g2*g3*g2*g3*g2^-1*g3^-1*g2^-1*g3^-1*g2^-1, (g2*g3*g2^-1)^-1*g2*g3*g2*g3*g2*g3*g2*g3^-1*g2^-1*g3^-1*g2^-1*g3^-1*g2^-1, (g1)^-1*g2*g3*g2^-1*g1*g2*g3*g2^-1*g1^-1*g2*g3^-1*g2^-1, (g2)^-1*g2*g3*g2^-1*g1*g2*g3*g2^-1*g1^-1*g2*g3^-1*g2^-1*g1^-1*g2*g1*g2*g3*g2^-1*g1*g2*g3^-1*g2^-1*g1^-1*g2*g3^-1*g2^-1, (g2*g3*g2^-1)^-1*g2*g3*g2^-1*g1*g2*g3*g2^-1*g1*g2*g3^-1*g2^-1*g1^-1*g2*g3^-1*g2^-1, (g1)^-1*g2*g1*g2^-1, (g2)^-1*g2*g1*g2*g1^-1*g2^-1, (g2*g3*g2^-1)^-1*g2*g3*g2^-1];;
G:=F/rels;; Print(AbelianInvariants(G),"\n");
L:=LowIndexSubgroupsFpGroup(G,6);; Print(List([1..6],i->[i,Number(L,U->Index(G,U)=i)]),"\n");
QUIT;
