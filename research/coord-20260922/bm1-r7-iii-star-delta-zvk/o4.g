F := FreeGroup("x0","x1","x2");;
x0:=F.1;; x1:=F.2;; x2:=F.3;;
rels := [
  x2^-1*x1^-1*x0*x1*x2*x1^-1*x0^-1*x1,
  (x1*x2)^2*x1^-1*x2^-1*x1^-1*x0*x1*x0^-1*x1^-1*x0^-1,
  x1^-1*x0^-1*x1*x0*x1*x2^-1*x0^-1*x2^-1*x1^-1*x0*x1*x0*x1^-1*x2
];;
G := F / rels;;
Print("G := ", G, "\n");
Print("abelian invariants: ", AbelianInvariants(G), "\n");
# meridians: component 0 = x1 (C1), component 1 = {x0,x2} (C2)
c1 := G.2;;  # C1 meridian (x1)
Print("Is x1 (C1 meridian) central? ", ForAll(GeneratorsOfGroup(G), g -> c1*g = g*c1), "\n");
lis := LowIndexSubgroupsFpGroup(G, 7);;
Print("num subgroups index<=7: ", Length(lis), "\n");
Print("indices: ", List(lis, H -> Index(G,H)), "\n");
# try to identify small quotients / structure
Print("Order via low-index (trivial subgroup search) - trying perm rep to degree 7 (regular-ish)\n");
