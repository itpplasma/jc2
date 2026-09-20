# Exact retained-set tests for B_4 covers: Gamma = C(sigma_1) = <s1, s3, s2 s1^2 s2> (note 20). R = union of Gamma-orbits on Fix(s1).
# For every nonempty union R (up to 2^orbits, capped): exact C3 (b1(H) = #orbits in R), retained-only C4 (abelianization), T2 with d=|R| and local counts on R.
SizeScreen([4000,24]);; Read("G_B4.g");;
subs := LowIndexSubgroupsFpGroup(G, mumax);; nfix := 0;; nsurv := 0;;
for H in subs do mu := Index(G, H); if mu < 2 then continue; fi;
  act := FactorCosetAction(G, H); pa := Image(act, G.1); pb := Image(act, G.2); pc := Image(act, G.3);
  fix := Filtered([1..mu], s -> s^pa = s); if Length(fix) = 0 then continue; fi; nfix := nfix + 1;
  Gam := Group(pa, pc, pb*pa^2*pb); orbs := Orbits(Gam, fix); b1 := Number(AbelianInvariants(H), x -> x = 0);
  fx := function(gens, S) return Number(S, s -> ForAll(gens, g -> s^g = s)); end;
  iso := IsomorphismFpGroup(H); Hfp := Range(iso); Fh := FreeGroupOfFpGroup(Hfp);
  nsub := Minimum(2^Length(orbs) - 1, 64); found := false;
  for mask in [1..nsub] do
    R := Concatenation(List(Filtered([1..Length(orbs)], i -> IsBound(orbs[i]) and (QuoInt(mask, 2^(i-1)) mod 2 = 1)), i -> orbs[i]));
    if Length(R) = 0 then continue; fi;
    norb := Number([1..Length(orbs)], i -> QuoInt(mask, 2^(i-1)) mod 2 = 1);
    c3 := (b1 = norb);
    d := Length(R); t2 := (mu = 1 + 3*d - fx([pa,pc], R) - fx([pa,pb], R) - fx([pc, pb^-1*pa*pb], R));
    lifts := List(R, i -> PreImagesRepresentative(act, RepresentativeAction(Image(act), 1, i))); lifts := List(lifts, x -> x*G.1*x^-1);
    Q := Fh / Concatenation(RelatorsOfFpGroup(Hfp), List(lifts, l -> UnderlyingElement(Image(iso, l)))); c4ab := Length(AbelianInvariants(Q)) = 0;
    if c3 and t2 and c4ab then found := true; Print("SURVIVOR mu=", mu, " |R|=", d, " orbits=", norb, "\n"); fi;
  od;
  if found then nsurv := nsurv + 1; fi;
  Print("mu=", mu, " #fix=", Length(fix), " Gamma-orbits on Fix=", List(orbs, Length), " b1(H)=", b1, " candidates R tested=", nsub, "\n");
od; Print("B4 index<=", mumax, ": ", nfix, " covers; covers with an R passing exact C3 + T2 + C4(ab): ", nsurv, "\n");
