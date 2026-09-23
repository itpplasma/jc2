F:=FreeGroup("x0","x2","x4");; x0:=F.1;; x2:=F.2;; x4:=F.3;;
rels:=[x4*x0^-1*x4^-1*x0^-1*x2^-1*x0*x2*x0*x4*x0*x4^-1*x0^-1,
x4^-1*x0^-1*(x2*x0*x4)^2*x0*(x4^-1*x0^-1)^2*x2^-1,
x2*x4*x0^-1*x4^-1*x0^-1*x2^-1*x0*x4*x0^-1*x4^-1*x2*x0*x4*x0*x4^-1*x0^-1,
(x0*x4)^2*(x0^-1*x4^-1)^2*x0^-1*x2*x0*x4*x2^-1*x4^-1*x0^-1*x2^-1*x0*x4];;
G:=F/rels;;
iso:=IsomorphismSimplifiedFpGroup(G);; S:=Image(iso);;
Print("SH simplified: ",Length(GeneratorsOfGroup(S))," gens rels ",RelatorsOfFpGroup(S),"\n");
for n in [2..7] do Print(n,":",Length(LowIndexSubgroupsFpGroup(S,n))," "); od; Print("\n");
L:=LowIndexSubgroupsFpGroup(S,9);; Print("idx9 classes ",Number(L,H->Index(S,H)=9)," idx8 ",Number(L,H->Index(S,H)=8),"\n");
for H in Filtered(L,H->Index(S,H)=9) do I:=Image(FactorCosetAction(S,H));; Print("img ",Size(I)," abelian ",IsAbelian(I),"\n"); od;
Print("t=",Runtime(),"\n"); QUIT;
