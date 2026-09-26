F := FreeGroup("x0","x1","x2");;
x0:=F.1;; x1:=F.2;; x2:=F.3;;
rels := [
  x2^-1*x1^-1*x0*x1*x2*x1^-1*x0^-1*x1,
  (x1*x2)^2*x1^-1*x2^-1*x1^-1*x0*x1*x0^-1*x1^-1*x0^-1,
  x1^-1*x0^-1*x1*x0*x1*x2^-1*x0^-1*x2^-1*x1^-1*x0*x1*x0*x1^-1*x2
];;
G := F / rels;;
gg := GeneratorsOfGroup(G);;
lis := LowIndexSubgroupsFpGroup(G, 5);;
found_noncentral := false;;
for H in lis do
  if Index(G,H) > 1 and Index(G,H) <= 5 then
    hom := FactorCosetAction(G, H);;
    img := Image(hom);;
    imgs := List(gg, g -> Image(hom,g));;
    c1img := imgs[2];;
    if not ForAll(imgs, s -> c1img*s = s*c1img) then
      found_noncentral := true;;
      Print("Witness at index ", Index(G,H), ": x1 image ", c1img, " not central in image group of order ", Size(img), "\n");
      break;
    fi;
  fi;
od;
Print("x1 noncentral witness found: ", found_noncentral, "\n");
QUIT;
