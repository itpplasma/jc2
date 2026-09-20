# Scan transitive B_4 actions through finite quotients Q (all nonabelian groups of order <= maxord, GQuotients),
# and all subgroups K of Q: mu = [Q:K]; d = fixed points of the image of sigma_1; keep if mu >= 2, d >= 1, mu <= 1 + 3d (Euler bound EB);
# then test C4 (H/N_half trivial?) with bounded coset enumeration.
SizeScreen([4000, 24]);;
Read("G_B4.g");; nEB := 0;; nC4 := 0;; ntested := 0;;
for ord in [6..maxord] do for kk in [1..NumberSmallGroups(ord)] do
  Q := SmallGroup(ord, kk); if IsAbelian(Q) then continue; fi;
  for f in GQuotients(G, Q) do
    s1 := Image(f, G.1);
    for Kc in ConjugacyClassesSubgroups(Q) do K := Representative(Kc); mu := Index(Q, K); if mu < 2 then continue; fi;
      act := FactorCosetAction(Q, K); pm := Image(act, s1); d := Number([1..mu], s -> s^pm = s);
      if d = 0 or d = mu then continue; fi;
      ntested := ntested + 1;
      if mu > 1 + 3*d then continue; fi;
      nEB := nEB + 1;
      H := PreImage(f, K);
      acth := FactorCosetAction(G, H);; pmh := Image(acth, G.1);; fix := Filtered([1..mu], s -> s^pmh = s);;
      lifts := List(fix, i -> PreImagesRepresentative(acth, RepresentativeAction(Image(acth), 1, i)));; lifts := List(lifts, x -> x*G.1*x^-1);;
      iso := IsomorphismFpGroup(H);; Hfp := Range(iso);; Fh := FreeGroupOfFpGroup(Hfp);;
      R := Fh / Concatenation(RelatorsOfFpGroup(Hfp), List(lifts, l -> UnderlyingElement(Image(iso, l))));;
      ab := AbelianInvariants(R);; res := "FAIL(ab)";;
      if Length(ab) = 0 then tab := CosetTableFromGensAndRels(FreeGeneratorsOfFpGroup(R), RelatorsOfFpGroup(R), [] : max := 200000, silent := true);
        if tab = fail then res := "UNDECIDED"; elif Length(tab[1]) = 1 then res := "PASS"; nC4 := nC4 + 1; else res := Concatenation("FAIL(", String(Length(tab[1])), ")"); fi; fi;
      Print("Q=SmallGroup(", ord, ",", kk, ") ", StructureDescription(Q), " mu=", mu, " d=", d, " H^ab=", AbelianInvariants(H), " C4: ", res, "\n");
    od;
  od;
od; od;
Print("tested actions ", ntested, "; passing EB ", nEB, "; passing EB and C4 ", nC4, "\n");
QUIT;
