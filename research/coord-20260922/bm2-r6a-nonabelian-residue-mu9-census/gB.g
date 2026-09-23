F := FreeGroup(3);;
x0:=F.1;; x2:=F.2;; x3:=F.3;;
rels := [
  x0^-1*x3*x0*x3^-1,
  x3*x2^-1*x3^-1*x2^-1*x0^-1*x2*x0*x2*x3*x2*x3^-1*x2^-1,
  (x0*x2*x3)^2*x2*(x3^-1*x2^-1)^2*x0^-1*x3^-1*x2^-1,
  x0^-1*x2*x3*x2*x3^-1*x2^-1*x0*x2*x3*x2*x0^-1*x2^-1*x3^-1*x2^-1
];;
GB := F/rels;;
for n in [8,9] do
  L := LowIndexSubgroupsFpGroup(GB, n);
  Print("GB index=",n," #classes(incl G): ", Length(L), "\n");
od;
QUIT;
