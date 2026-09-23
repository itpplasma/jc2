F:=FreeGroup("x0","x2","x4");; x0:=F.1;; x2:=F.2;; x4:=F.3;;
rels:=[x4*x0^-1*x4^-1*x0^-1*x2^-1*x0*x2*x0*x4*x0*x4^-1*x0^-1,
x4^-1*x0^-1*(x2*x0*x4)^2*x0*(x4^-1*x0^-1)^2*x2^-1,
x2*x4*x0^-1*x4^-1*x0^-1*x2^-1*x0*x4*x0^-1*x4^-1*x2*x0*x4*x0*x4^-1*x0^-1,
(x0*x4)^2*(x0^-1*x4^-1)^2*x0^-1*x2*x0*x4*x2^-1*x4^-1*x0^-1*x2^-1*x0*x4];;
G:=F/rels;;
L:=LowIndexSubgroupsFpGroup(G,9);;
for n in [1..9] do Print("index ",n,": classes ",Number(L,H->Index(G,H)=n),"\n"); od;
for H in Filtered(L,H->Index(G,H)=9) do
  hom:=FactorCosetAction(G,H);; I:=Image(hom);;
  Print("img size ",Size(I)," abelian ",IsAbelian(I)," gen cycle types ",List(GeneratorsOfGroup(G),g->CycleStructurePerm(Image(hom,g))),"\n");
od; Print("t=",Runtime(),"\n"); QUIT;
