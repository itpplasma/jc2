# EXACT logged relators from bl4-r6a-residue-curves-pi1/logs_cF.txt, default(y-proj),
# sample (s,m,k)=(1/2,-3,-33/4) on id-12 c=-12 orbit. Reconciles the gF.g/gap_cF.g
# mismatch noted by the bm2 review (they used a different, unlogged relator set).
F := FreeGroup(3);;
x1:=F.1;; x2:=F.2;; x3:=F.3;;
rels := [
  x1*x3^-1*x1^-1*x3^-1*x1*x3,
  x3^-1*x2^-1*x1*x2*x3*x2^-1*x1^-1*x2,
  (x2^-1*x1^-1)^2*x2^-1*(x1*x2)^2*x1,
  x1*x2^2*x3^-1*x2^-2*x1^-1*x3^-1*x2^-1*x1^2*x2*x1*x2^-1*x1^-2*x2*x3
];;
G := F/rels;;
L := LowIndexSubgroupsFpGroup(G,9);;
Print("classes by index: ",List([1..9],n->Number(L,H->Index(G,H)=n)),"\n");
for H in Filtered(L,H->Index(G,H)=9) do
  I := Image(FactorCosetAction(G,H));;
  Print("img size ",Size(I)," abelian ",IsAbelian(I)," normal ",IsNormal(G,H),"\n");
od;
Print("abinv G: ", AbelianInvariants(G), "\n");
Print("t=",Runtime(),"\n"); QUIT;
