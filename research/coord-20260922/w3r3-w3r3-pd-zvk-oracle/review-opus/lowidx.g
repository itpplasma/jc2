S := SimplifiedFpGroup(G);;
Print("simplified: ", Length(GeneratorsOfGroup(S)), " gens\n");
found := false;;
for n in [2..NIDX] do
  for H in LowIndexSubgroupsFpGroup(S, n) do
    if Index(S, H) = n then
      I := Image(FactorCosetAction(S, H));
      if not IsAbelian(I) then Print("index ", n, " subgroup: coset-action image of order ", Size(I), ", nonabelian\n"); found := true; break; fi;
    fi;
  od;
  if found then break; fi;
  Print("index ", n, ": all images abelian\n");
od;
QUIT;
