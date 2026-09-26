# Independent check (GAP, not sirocco's simplifier): the shear-2 presentation of G(B) printed by
# pi1_A.sage has a nonabelian finite quotient; search low-index subgroups for a transitive
# permutation image and report its size.
F:=FreeGroup("x0","x1","x2","x3");; x0:=F.1;;x1:=F.2;;x2:=F.3;;x3:=F.4;;
rels:=[x1^-1*x3*x1*x3^-1, x2*x0*x2^-1*x0^-1, x3*x0*x3^-1*x0^-1, x1*x2*x1*x2^-1*x1^-1*x2^-1,
       x0*x1*x0^-1*x1^-1*x0^-1*x1, x3*x2*x3*x2^-1*x3^-1*x2^-1];;
G:=F/rels;;
L:=LowIndexSubgroupsFpGroup(G,6);;
for H in L do
  hom:=FactorCosetAction(G,H);; im:=Image(hom);;
  if not IsAbelian(im) then Print("index ",Index(G,H)," image size ",Size(im)," ",StructureDescription(im),"\n"); fi;
od;
Print("done\n");
QUIT;
