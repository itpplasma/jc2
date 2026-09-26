F := FreeGroup("x0","x1","x2","x3");
x0:=F.1;;x1:=F.2;;x2:=F.3;;x3:=F.4;;
rels := [ x2*x1*x2*x1^-1*x2^-1*x1^-1,
          x3^-1*x1*x3*x1*x3^-1*x1^-1,
          x1*x0*x1*x0^-1*x1^-1*x0^-1,
          x3^-1*x0*x1*x0^-1*x2*x3*x2^-1*x1^-1*x0^-1*x1,
          x3^-1*x2*x3*x0*x1*x0^-1*x2^-1*x1^-1*x0^-1*x1 ];
G := F / rels;
t := Runtime();
L := LowIndexSubgroupsFpGroup(G, 9);
Print("li9 total=", Length(L), " time=", Runtime()-t, "\n");
n9 := Filtered(L, H -> Index(G,H)=9);
Print("num index-9: ", Length(n9), "\n");
for H in n9 do
  act := FactorCosetAction(G, H);
  img := Image(act);
  Print("  transitive:", IsTransitive(img, [1..9]), " |img|=", Size(img),
        " nilpotent:", IsNilpotent(img), " solvable:", IsSolvable(img), "\n");
od;
QUIT;
