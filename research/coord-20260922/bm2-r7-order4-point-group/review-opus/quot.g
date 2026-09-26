F := FreeGroup("x0","x1","x2");; x0:=F.1;; x1:=F.2;; x2:=F.3;;
rels := [x2^-1*x1^-1*x0*x1*x2*x1^-1*x0^-1*x1,
  (x1*x2)^2*x1^-1*x2^-1*x1^-1*x0*x1*x0^-1*x1^-1*x0^-1,
  x1^-1*x0^-1*x1*x0*x1*x2^-1*x0^-1*x2^-1*x1^-1*x0*x1*x0*x1^-1*x2];;
Q1 := F/Concatenation(rels,[x1]);; Q2 := F/Concatenation(rels,[x0,x2]);;
for Q in [Q1,Q2] do S := SimplifiedFpGroup(Q);
  Print("gens=", Length(GeneratorsOfGroup(S)), " rels=", RelatorsOfFpGroup(S), "\n"); od;
QUIT;
