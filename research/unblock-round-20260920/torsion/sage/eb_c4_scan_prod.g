# B4 x B4 (two dual-of-graph (3,4) curves through O): meridians m1 = G.1, m2 = G.4; union Euler bound 12(d1+d2) >= 10 mu - 1; C4 with both retained lifts
SizeScreen([4000,24]);; Read("G_B4xB4.g");; ntest := 0;; nEB := 0;; nPass := 0;;
for ord in [6..maxord] do for kk in [1..NumberSmallGroups(ord)] do
  Q := SmallGroup(ord, kk); if IsAbelian(Q) then continue; fi;
  for f in GQuotients(G, Q) do m1 := Image(f, G.1); m2 := Image(f, G.4);
    for Kc in ConjugacyClassesSubgroups(Q) do K := Representative(Kc); mu := Index(Q, K); if mu < 2 then continue; fi;
      act := FactorCosetAction(Q, K); p1 := Image(act, m1); p2 := Image(act, m2);
      d1 := Number([1..mu], s -> s^p1 = s); d2 := Number([1..mu], s -> s^p2 = s);
      if d1 = 0 or d2 = 0 or (d1 = mu and d2 = mu) then continue; fi; ntest := ntest + 1;
      if 12*(d1 + d2) < 10*mu - 1 then continue; fi; nEB := nEB + 1;
      H := PreImage(f, K); acth := FactorCosetAction(G, H);;
      lifts := [];; for m in [G.1, G.4] do pm := Image(acth, m); for i in Filtered([1..mu], s -> s^pm = s) do t := PreImagesRepresentative(acth, RepresentativeAction(Image(acth), 1, i)); Add(lifts, t*m*t^-1); od; od;
      iso := IsomorphismFpGroup(H);; Hfp := Range(iso);; Fh := FreeGroupOfFpGroup(Hfp);;
      R := Fh / Concatenation(RelatorsOfFpGroup(Hfp), List(lifts, l -> UnderlyingElement(Image(iso, l))));; ab := AbelianInvariants(R);;
      if Length(ab) = 0 then nPass := nPass + 1; Print("EB pass and (H/N)^ab trivial: SmallGroup(", ord, ",", kk, ") mu=", mu, " d=", [d1,d2], " H^ab=", AbelianInvariants(H), "\n"); fi;
    od; od; od; od;
Print("B4xB4 order<=", maxord, ": ", ntest, " actions; EB pass ", nEB, "; EB and trivial (H/N)^ab ", nPass, "\n"); QUIT;
