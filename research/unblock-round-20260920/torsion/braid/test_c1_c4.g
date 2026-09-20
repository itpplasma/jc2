# Usage: gap -q -b -c 'name := "c34"; mumax := 7;' test_c1_c4.g   (reads G_<name>.g)
Read(Concatenation("G_", name, ".g"));;
Print("group ", name, ": generators ", Length(GeneratorsOfGroup(G)), ", relators ", Length(rels), ", AbelianInvariants ", AbelianInvariants(G), "\n");;
m := G.1;;
subs := LowIndexSubgroupsFpGroup(G, mumax);;
Print("conjugacy classes of subgroups of index <= ", mumax, ": ", Length(subs), "  indices ", List(subs, s -> Index(G, s)), "\n");;
Print("is G abelian (all generators commute)? ", ForAll(Combinations(GeneratorsOfGroup(G), 2), p -> IsOne(Comm(p[1], p[2]))), "\n");;
CycType := function(perm, n) local c; c := List(Cycles(perm, [1..n]), Length); Sort(c); return c; end;;
ncand := 0;; nsurv := 0;;
for H in subs do
  mu := Index(G, H);
  if mu < 2 then continue; fi;
  act := FactorCosetAction(G, H);;
  pm := Image(act, m);;
  ct := CycType(pm, mu);;
  fix := Filtered([1..mu], i -> i^pm = i);;
  if Length(fix) = 0 or Maximum(ct) < 2 then continue; fi;   # (C2) needs a fixed point; generation bound needs a ramified sheet
  ncand := ncand + 1;
  ab := AbelianInvariants(H);;
  b1 := Number(ab, x -> x = 0);; tors := Filtered(ab, x -> x <> 0);;
  # (C3) crude: 1 <= b1 <= #Fix(rho(m)), torsion-free
  c3 := (b1 >= 1 and b1 <= Length(fix) and Length(tors) = 0);;
  # (C4): normal closure in H of the lifts of m at the fixed points must be H
  c4 := "n/a";;
  if c3 then
    lifts := [];;
    for i in fix do
      # transversal element t with 1^rho(t) = i  (coset 1 is H itself)
      t := PreImagesRepresentative(act, RepresentativeAction(Image(act), 1, i));;
      Add(lifts, t * m * t^-1);;
    od;
    iso := IsomorphismFpGroup(H);;
    Hfp := Range(iso);;
    Fh := FreeGroupOfFpGroup(Hfp);;
    newrels := Concatenation(RelatorsOfFpGroup(Hfp), List(lifts, l -> UnderlyingElement(Image(iso, l))));;
    Q := Fh / newrels;;
    abq := AbelianInvariants(Q);;
    if Length(abq) > 0 then c4 := "FAIL (H/N has nontrivial abelianization)";
    else
      sz := fail;;
      # bounded coset enumeration
      tab := CosetTableFromGensAndRels(FreeGeneratorsOfFpGroup(Q), RelatorsOfFpGroup(Q), [] : max := 200000, silent := true);;
      if tab <> fail then sz := Length(tab[1]); fi;
      if sz = 1 then c4 := "PASS (H/N trivial)"; elif sz = fail then c4 := "UNDECIDED (>200000 cosets)"; else c4 := Concatenation("FAIL (|H/N| = ", String(sz), ")"); fi;
    fi;
  fi;
  if c3 and c4 = "PASS (H/N trivial)" then nsurv := nsurv + 1; fi;
  Print("mu=", mu, " cyc(m)=", ct, " #fix=", Length(fix), " H^ab: b1=", b1, " tors=", tors, "  (C3)=", c3, "  (C4)=", c4, "\n");
od;
Print("candidates ", ncand, "  survivors of (C3)+(C4) ", nsurv, "\n");
QUIT;
