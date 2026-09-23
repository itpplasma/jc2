Read("presentation.g");
mu := 10;; e := 5;;
t0 := Runtime();
subs := LowIndexSubgroupsFpGroup(G, mu);
Print("LowIndex time ms: ", Runtime()-t0, "\n");
Print("total low-index subgroups (index<=10): ", Length(subs), "\n");
idx10 := Filtered(subs, H -> Index(G, H) = mu);
Print("index-exactly-10 subgroups: ", Length(idx10), "\n");
count5cyc := 0;
results := [];
for H in idx10 do
  act := FactorCosetAction(G, H);
  img := Image(act);
  muimg := Image(act, mu);
  cs := CycleStructurePerm(muimg);
  if Length(cs) >= 4 and IsBound(cs[4]) and cs[4] = 1 and
     ForAll([1..Length(cs)], i -> (i=4) or (not IsBound(cs[i]))) then
    count5cyc := count5cyc + 1;
    lamimg := Image(act, lam_bb_plus);
    Add(results, [H, muimg, lamimg]);
  fi;
od;
Print("classes with meridian = pure 5-cycle (5 fixed pts): ", count5cyc, "\n");
for r in results do
  muimg := r[2]; lamimg := r[3];
  Print("mu-cyc=", CycleStructurePerm(muimg), " lam-cyc=", CycleStructurePerm(lamimg),
        " lam-order=", Order(lamimg), "\n");
od;
