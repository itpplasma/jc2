SizeScreen([4000, 24]);; Read("G_B4.g");; np := 0;;
for ord in [6..maxord] do for kk in [1..NumberSmallGroups(ord)] do
  Q := SmallGroup(ord, kk); if IsAbelian(Q) then continue; fi;
  for f in GQuotients(G, Q) do a := Image(f, G.1); b := Image(f, G.2); c := Image(f, G.3);
    for Kc in ConjugacyClassesSubgroups(Q) do K := Representative(Kc); mu := Index(Q, K); if mu < 2 then continue; fi;
      act := FactorCosetAction(Q, K); pa := Image(act, a); pb := Image(act, b); pc := Image(act, c);
      d := Number([1..mu], s -> s^pa = s); if d = 0 or d = mu then continue; fi;
      fx := function(gens) return Number([1..mu], s -> ForAll(gens, g -> s^g = s)); end;
      if mu <> 1 + 3*d - fx([pa,pc]) - fx([pa,pb]) - fx([pc, pb^-1*pa*pb]) then continue; fi;
      if not ForAll([[pa*pc, pb], [pa*pb, pc], [pb^-1*pa*pb*pc, pb]], g -> IsTransitive(Group(g), [1..mu])) then continue; fi;
      H := PreImage(f, K); acth := FactorCosetAction(G, H);; pmh := Image(acth, G.1);; fix := Filtered([1..mu], s -> s^pmh = s);;
      lifts := List(fix, i -> PreImagesRepresentative(acth, RepresentativeAction(Image(acth), 1, i)));; lifts := List(lifts, x -> x*G.1*x^-1);;
      iso := IsomorphismFpGroup(H);; Hfp := Range(iso);; Fh := FreeGroupOfFpGroup(Hfp);;
      R := Fh / Concatenation(RelatorsOfFpGroup(Hfp), List(lifts, l -> UnderlyingElement(Image(iso, l))));; ab := AbelianInvariants(R);;
      np := np + 1; Print("Euler+Kaliman pass: SmallGroup(", ord, ",", kk, ") mu=", mu, " d=", d, " H^ab=", AbelianInvariants(H), " (H/N_half)^ab=", ab, "\n");
    od; od; od; od;
Print("order<=", maxord, ": actions passing exact Euler and Kaliman: ", np, "\n"); QUIT;
