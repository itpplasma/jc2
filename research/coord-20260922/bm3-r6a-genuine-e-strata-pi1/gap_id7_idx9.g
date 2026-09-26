F := FreeGroup("x1","x2");
x1:=F.1;; x2:=F.2;;
G := F / [ x1^2*x2^-3*x1, x2*x1^-1*x2^-1*x1^-1*x2*x1 ];
L := LowIndexSubgroupsFpGroup(G, 9);
n9 := Filtered(L, H -> Index(G,H)=9);
Print("num index-9 subgroups: ", Length(n9), "\n");
for H in n9 do
  act := FactorCosetAction(G, H);
  img := Image(act);
  Print("  transitive:", IsTransitive(img, [1..9]), " |img|=", Size(img),
        " nilpotent:", IsNilpotent(img), " solvable:", IsSolvable(img), "\n");
od;
QUIT;
