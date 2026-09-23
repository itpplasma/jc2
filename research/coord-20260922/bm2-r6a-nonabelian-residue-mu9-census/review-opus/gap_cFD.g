F:=FreeGroup("x1","x2","x3");; x1:=F.1;; x2:=F.2;; x3:=F.3;;
rels:=[x1*x3^-1*x1^-1*x3^-1*x1*x3, x3^-1*x2^-1*x1*x2*x3*x2^-1*x1^-1*x2,
 (x2^-1*x1^-1)^2*x2^-1*(x1*x2)^2*x1,
 x1*x2^2*x3^-1*x2^-2*x1^-1*x3^-1*x2^-1*x1^2*x2*x1*x2^-1*x1^-2*x2*x3];;
G:=F/rels;;
L:=LowIndexSubgroupsFpGroup(G,9);;
Print("classes by index: ",List([1..9],n->Number(L,H->Index(G,H)=n)),"\n");
for H in Filtered(L,H->Index(G,H)=9) do I:=Image(FactorCosetAction(G,H));; Print("img ",Size(I)," abelian ",IsAbelian(I),"\n"); od;
Print("t=",Runtime(),"\n"); QUIT;
