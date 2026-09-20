SizeScreen([4000, 24]);;
Read("G_B4.g");; nEB := 0;; nK := 0;; nboth := 0;;
for ord in [6..maxord] do for kk in [1..NumberSmallGroups(ord)] do
  Q := SmallGroup(ord, kk); if IsAbelian(Q) then continue; fi;
  for f in GQuotients(G, Q) do a := Image(f, G.1); b := Image(f, G.2); c := Image(f, G.3);
    for Kc in ConjugacyClassesSubgroups(Q) do K := Representative(Kc); mu := Index(Q, K); if mu < 2 then continue; fi;
      act := FactorCosetAction(Q, K); pa := Image(act, a); pb := Image(act, b); pc := Image(act, c);
      d := Number([1..mu], s -> s^pa = s); if d = 0 or d = mu then continue; fi;
      eb := (mu <= 1 + 3*d); if eb then nEB := nEB + 1; fi;
      kal := ForAll([[pa*pc, pb], [pa*pb, pc], [pb^-1*pa*pb*pc, pb]], g -> IsTransitive(Group(g), [1..mu]));
      if kal then nK := nK + 1; fi;
      if eb and kal then nboth := nboth + 1; Print("EB+Kaliman pass: SmallGroup(", ord, ",", kk, ") mu=", mu, " d=", d, "\n"); fi;
    od; od; od; od;
Print("order<=", maxord, ": pass EB ", nEB, "; pass Kaliman ", nK, "; pass both ", nboth, "\n");
QUIT;
