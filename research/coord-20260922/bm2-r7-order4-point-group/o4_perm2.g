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
for H in lis do
  ind := Index(G,H);;
  if ind > 1 and ind <= 5 then
    hom := FactorCosetAction(G, H);;
    img := Image(hom);;
    imgs := List(gg, g -> Image(hom,g));;
    prod := imgs[1]*imgs[3];;
    cx1 := ForAll(imgs, s -> imgs[2]*s = s*imgs[2]);;
    cprod := ForAll(imgs, s -> prod*s = s*prod);;
    x0eqx2 := imgs[1]=imgs[3];;
    Print("index=",ind," |img|=",Size(img)," x1 central=",cx1," x0*x2 central=",cprod," x0=x2? ",x0eqx2,"\n");
  fi;
od;
QUIT;
