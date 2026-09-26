F := FreeGroup("x0","x1","x2");;
x0:=F.1;; x1:=F.2;; x2:=F.3;;
rels := [
  x2^-1*x1^-1*x0*x1*x2*x1^-1*x0^-1*x1,
  (x1*x2)^2*x1^-1*x2^-1*x1^-1*x0*x1*x0^-1*x1^-1*x0^-1,
  x1^-1*x0^-1*x1*x0*x1*x2^-1*x0^-1*x2^-1*x1^-1*x0*x1*x0*x1^-1*x2
];;
G := F / rels;;
gg := GeneratorsOfGroup(G);;
lis := LowIndexSubgroupsFpGroup(G, 6);;
Print("total subgroups idx<=6: ", Length(lis), "\n");
count := 0;;
for H in lis do
  ind := Index(G,H);;
  if ind >= 4 and ind <= 6 then
    hom := FactorCosetAction(G, H);;
    img := Image(hom);;
    if IsTransitive(img, MovedPoints(img)) then
      count := count+1;;
      imgs := List(gg, g -> Image(hom,g));;
      Print("deg=",ind," |img|=",Size(img)," x1cyc=",CycleStructurePerm(imgs[2])," x0cyc=",CycleStructurePerm(imgs[1])," x2cyc=",CycleStructurePerm(imgs[3]),"\n");
    fi;
  fi;
od;
Print("transitive reps deg 4..6: ", count, "\n");
QUIT;
