F := FreeGroup(3);;
x1:=F.1;; x2:=F.2;; x3:=F.3;;
rels := [
  x3^-1*x2^-1*x1*x2*x3*x2^-1*x1^-1*x2,
  (x2^-1*x1^-1)^2*x2^-1*(x1*x2)^2*x1,
  x1*x2*x1^-1*x2^-1*x1^-2*x2*x3*x1*x2^2*x3*x2^-2*x1^-1*x3^-1*x2^-1*x1,
  x1^-1*x2*x1*x2^2*x3*x2^-2*x1^-1*x2^-1*x1^2*x2*x1*x3^-1*x1^-1*x2^-1*x1^-1
];;
G := F/rels;;
for n in [2,3,4,5,6,7] do
  L := LowIndexSubgroupsFpGroup(G, n);
  Print("cF index=",n," count(incl G): ", Length(L), "\n");
od;
QUIT;
