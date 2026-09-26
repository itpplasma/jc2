# Independent low-index scan of the (3,5) cusp+A_4+node group
# (research/unblock-round-20260920/torsion/sage/G_rigid_3_5_11_12_full.g, note 37 section 4.1).
# For each transitive permutation image (index <= 8) of the 3 meridian generators F.1,F.2,F.3,
# record mu, cycle types of each generator image, and whether the action is transitive.
# This does NOT assume a generator-to-singular-point correspondence (see README first gap).
F := FreeGroup(3);;
rels := [ (F.3*F.2)^2*F.3*(F.2^-1*F.3^-1)^2*F.2^-1,
  F.3^-1*F.2^-1*F.1^-1*F.2*F.3*F.2*F.3^-1*F.2^-1*F.1*F.2*F.3*F.2^-1,
  F.3^-1*F.2^-1*F.1*F.2*F.3*F.2^-1*F.1*F.2*F.3^-1*F.2^-1*F.1^-1*F.2 ];;
G := F/rels;;
out := OutputTextFile("scan_35_out.txt", false);; SetPrintFormattingStatus(out, false);;
n := 0;;
for U in LowIndexSubgroupsFpGroup(G, 8) do
  mu := Index(G, U);
  if mu < 2 then continue; fi;
  hom := FactorCosetAction(G, U);
  imgs := List(GeneratorsOfGroup(G), g -> Image(hom, g));
  P := Group(imgs);
  trans := IsTransitive(P, [1..mu]);
  if not trans then continue; fi;
  n := n + 1;
  AppendTo(out, n, " mu=", mu,
    " cyc1=", CycleStructurePerm(imgs[1]),
    " cyc2=", CycleStructurePerm(imgs[2]),
    " cyc3=", CycleStructurePerm(imgs[3]), "\n");
od;
Print("transitive actions index<=8: ", n, "\n");
QUIT;
