Read("presentation.g");
iso := IsomorphismSimplifiedFpGroup(G);
G2 := Image(iso);
mu2 := Image(iso, mu);
lam2 := Image(iso, lam_bb_plus);
Print("G2 gens: ", Length(GeneratorsOfGroup(G2)), " rels: ", Length(RelatorsOfFpGroup(G2)), "\n");
mu := 10;
e := 5;
subs := LowIndexSubgroupsFpGroup(G2, mu);
Print("total low-index subgroups (index<=10): ", Length(subs), "\n");
idx10 := Filtered(subs, H -> Index(G2, H) = mu);
Print("index-exactly-10 subgroups: ", Length(idx10), "\n");
count5cyc := 0;
results := [];
for H in idx10 do
  act := FactorCosetAction(G2, H);
  img := Image(act);
  muimg := Image(act, mu2);
  cyc := CycleStructurePerm(muimg);
  # cyc[i] = number of i+1 cycles; a pure 5-cycle with 5 fixed points has cyc[4]=1 and rest 0 (fixed pts not counted)
  if IsBound(cyc[4]) and cyc[4] = 1 and Length(muimg^0) = mu and
     ForAll([1..3], i -> not IsBound(cyc[i])) and not IsBound(cyc[5]) and not IsBound(cyc[6])
     and not IsBound(cyc[7]) and not IsBound(cyc[8]) and not IsBound(cyc[9]) then
    count5cyc := count5cyc + 1;
    lamimg := Image(act, lam2);
    Add(results, [H, muimg, lamimg]);
  fi;
od;
Print("classes with meridian = pure 5-cycle (fixing 5 pts): ", count5cyc, "\n");
for r in results do
  H := r[1]; muimg := r[2]; lamimg := r[3];
  Print("subgroup index10, mu-cycletype=", CycleStructurePerm(muimg), " lam order=", Order(lamimg), "\n");
od;
