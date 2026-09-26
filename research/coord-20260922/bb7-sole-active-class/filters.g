# bb7: transitive reps of pi_1(C^2 \ W) for the bb6 cusps, with filters.
# W1 = (2,3) cusp: <a,b | aba=bab>;  W2 = (2,5) cusp: <a,b | ababa=babab>.
# a is a generic meridian of W. Filters (sole branch curve W):
#  HS : 2 <= #supp(a) <= mu/2   (F2 Thm 1 / HS with a single branch curve)
#  F1 : image not nilpotent
# Method A: LowIndexSubgroupsFpGroup (one transitive rep per conjugacy class of subgroups).
F := FreeGroup("a","b");; a := F.1;; b := F.2;;
groups := [ ["W1 (2,3) cusp", F/[a*b*a*(b*a*b)^-1]],
            ["W2 (2,5) cusp", F/[a*b*a*b*a*(b*a*b*a*b)^-1]] ];;
MAXMU := 8;;
for g in groups do
  G := g[2];
  L := LowIndexSubgroupsFpGroup(G, MAXMU);
  for mu in [2..MAXMU] do
    n:=0; nHS:=0; nF1:=0; nboth:=0; ex:=fail;
    for H in Filtered(L, H -> Index(G,H)=mu) do
      hom := FactorCosetAction(G, H);
      pa := Image(hom, G.1); img := Image(hom);
      n := n+1;
      s := NrMovedPoints(pa);
      okHS := s >= 2 and 2*s <= mu;
      okF1 := not IsNilpotentGroup(img);
      if okHS then nHS:=nHS+1; fi;
      if okF1 then nF1:=nF1+1; fi;
      if okHS and okF1 then nboth:=nboth+1; if ex=fail then ex:=[pa, Image(hom,G.2), StructureDescription(img)]; fi; fi;
    od;
    Print(g[1], " mu=", mu, " transitive=", n, " HS=", nHS, " F1=", nF1, " HS&F1=", nboth);
    if ex<>fail then Print("  e.g. a=", ex[1], " b=", ex[2], " G=", ex[3]); fi;
    Print("\n");
  od;
od;
QUIT;
