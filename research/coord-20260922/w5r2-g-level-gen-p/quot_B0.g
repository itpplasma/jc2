# Second projection (shear 0) presentation of G(B) from pi1_B.log: low-index nonabelian images.
F:=FreeGroup("x0","x1","x2","x3");; x0:=F.1;;x1:=F.2;;x2:=F.3;;x3:=F.4;;
rels:=[x3*x1^-1*x3^-1*x1, x2*x3*x2^-1*x3^-1*x2^-1*x3, x2^-1*x0*x2*x0*x2^-1*x0^-1,
 x2*x1*x2*x1^-1*x2^-1*x1^-1, x2^-1*x1^-1*x2*x0*x2^-1*x1*x2*x0^-1,
 x3^-1*x2^-1*x1^-1*x0*x3^-1*x1*x2*x1^-1*x3*x0^-1*x1*x2];;
G:=F/rels;;
for H in LowIndexSubgroupsFpGroup(G,6) do
  im:=Image(FactorCosetAction(G,H));;
  if not IsAbelian(im) then Print("index ",Index(G,H)," image ",StructureDescription(im),"\n"); fi;
od; Print("done\n"); QUIT;
