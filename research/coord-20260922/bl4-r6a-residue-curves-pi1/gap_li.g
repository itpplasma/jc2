F := FreeGroup(3);;
x0:=F.1;; x2:=F.2;; x3:=F.3;;
rels := [
  x0^-1*x3*x0*x3^-1,
  x3*x2^-1*x3^-1*x2^-1*x0^-1*x2*x0*x2*x3*x2*x3^-1*x2^-1,
  (x0*x2*x3)^2*x2*(x3^-1*x2^-1)^2*x0^-1*x3^-1*x2^-1,
  x0^-1*x2*x3*x2*x3^-1*x2^-1*x0*x2*x3*x2*x0^-1*x2^-1*x3^-1*x2^-1
];;
G := F/rels;;
for n in [2,3,4,5,6,7] do
  L := LowIndexSubgroupsFpGroup(G, n);
  Print("index=",n," #conj classes subgroups (incl G) count: ", Length(L), "\n");
od;
QUIT;
