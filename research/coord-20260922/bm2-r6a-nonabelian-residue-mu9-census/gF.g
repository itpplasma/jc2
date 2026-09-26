F := FreeGroup(3);;
x1:=F.1;; x2:=F.2;; x3:=F.3;;
rels := [
  x3^-1*x2^-1*x1*x2*x3*x2^-1*x1^-1*x2,
  (x2^-1*x1^-1)^2*x2^-1*(x1*x2)^2*x1,
  x1*x2*x1^-1*x2^-1*x1^-2*x2*x3*x1*x2^2*x3*x2^-2*x1^-1*x3^-1*x2^-1*x1,
  x1^-1*x2*x1*x2^2*x3*x2^-2*x1^-1*x2^-1*x1^2*x2*x1*x3^-1*x1^-1*x2^-1*x1^-1
];;
GCF := F/rels;;
for n in [8,9] do
  L := LowIndexSubgroupsFpGroup(GCF, n);
  Print("GCF index=",n," #classes(incl G): ", Length(L), "\n");
od;
QUIT;
