F := FreeGroup(3);;
x1:=F.1;; x2:=F.2;; x3:=F.3;;
rels := [
  x3^-1*x2^-1*x1*x2*x3*x2^-1*x1^-1*x2,
  (x2^-1*x1^-1)^2*x2^-1*(x1*x2)^2*x1,
  x1*x2*x1^-1*x2^-1*x1^-2*x2*x3*x1*x2^2*x3*x2^-2*x1^-1*x3^-1*x2^-1*x1,
  x1^-1*x2*x1*x2^2*x3*x2^-2*x1^-1*x2^-1*x1^2*x2*x1*x3^-1*x1^-1*x2^-1*x1^-1
];;
GCF := F/rels;;
L := LowIndexSubgroupsFpGroup(GCF, 9);;
ct := 0;;
for H in L do
  if Index(GCF,H) = 9 then ct := ct+1; fi;
od;
Print("GCF transitive-degree-9 subgroup classes: ", ct, " (out of ", Length(L), " total up to index 9)\n");
QUIT;
