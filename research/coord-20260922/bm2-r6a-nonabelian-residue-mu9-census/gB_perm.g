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
for H in L do
  if Index(GB,H) = 9 then
    hom := FactorCosetAction(GB, H);;
    img := Image(hom);;
    gg := GeneratorsOfGroup(GB);;
    imgs := List(gg, g -> Image(hom,g));;
    Print("|img|=",Size(img)," transitive=",IsTransitive(img,MovedPoints(img)),"\n");
    Print("x0 -> ", ListPerm(imgs[1],9), "\n");
    Print("x2 -> ", ListPerm(imgs[2],9), "\n");
    Print("x3 -> ", ListPerm(imgs[3],9), "\n");
    Print("cyc x0: ", CycleStructurePerm(imgs[1]), " cyc x2: ", CycleStructurePerm(imgs[2]), " cyc x3: ", CycleStructurePerm(imgs[3]), "\n");
    Print("StructureDescription(img)= ", StructureDescription(img), "\n");
  fi;
od;
QUIT;
