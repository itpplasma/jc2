F := FreeGroup(3);;
x0:=F.1;; x2:=F.2;; x3:=F.3;;
rels := [
  x0^-1*x3*x0*x3^-1,
  x3*x2^-1*x3^-1*x2^-1*x0^-1*x2*x0*x2*x3*x2*x3^-1*x2^-1,
  (x0*x2*x3)^2*x2*(x3^-1*x2^-1)^2*x0^-1*x3^-1*x2^-1,
  x0^-1*x2*x3*x2*x3^-1*x2^-1*x0*x2*x3*x2*x0^-1*x2^-1*x3^-1*x2^-1
];;
GB := F/rels;;
L := LowIndexSubgroupsFpGroup(GB, 9);;
ct := 0;;
for H in L do
  if Index(GB,H) = 9 then ct := ct+1; fi;
od;
Print("GB transitive-degree-9 subgroup classes: ", ct, " (out of ", Length(L), " total up to index 9)\n");
QUIT;
