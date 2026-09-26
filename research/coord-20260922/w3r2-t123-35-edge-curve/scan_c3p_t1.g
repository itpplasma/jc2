# Label-free C3P + T1 + F1 scan on the (3,5) cusp+A_4+node group
# (torsion note 37 section 4.1, G_rigid_3_5_11_12_full.g), all 13 transitive
# low-index (<=8) actions. Gamma = C(sigma) computed directly by GAP
# Centralizer in the coset-action image group P (no braid-family formula
# assumed, unlike exact_R_general.g, since G is not a known B_k).
# sigma = image of F.1: all three generators are globally conjugate in every
# action (edge-scan-graph-duals/scan_35_out.txt), so the choice of which
# generator plays "sigma" does not matter for C3P/T1 (label-free by design).
F := FreeGroup(3);;
rels := [ (F.3*F.2)^2*F.3*(F.2^-1*F.3^-1)^2*F.2^-1,
  F.3^-1*F.2^-1*F.1^-1*F.2*F.3*F.2*F.3^-1*F.2^-1*F.1*F.2*F.3*F.2^-1,
  F.3^-1*F.2^-1*F.1*F.2*F.3*F.2^-1*F.1*F.2*F.3^-1*F.2^-1*F.1^-1*F.2 ];;
G := F/rels;;
out := OutputTextFile("scan_c3p_t1_out.txt", false);; SetPrintFormattingStatus(out, false);;
subs := LowIndexSubgroupsFpGroup(G, 8);;
nact := 0;; nsurv := 0;; nc3p := 0;;
for H in subs do
  mu := Index(G, H); if mu < 2 then continue; fi;
  act := FactorCosetAction(G, H);
  g := List(GeneratorsOfGroup(G), x -> Image(act, x));
  P := Group(g);
  if not IsTransitive(P, [1..mu]) then continue; fi;
  nact := nact + 1;
  sigma := g[1];
  fix := Filtered([1..mu], s -> s^sigma = s);
  f3 := (Length(fix) > 0);
  b1 := Number(AbelianInvariants(H), x -> x = 0);
  ators := Filtered(AbelianInvariants(H), x -> x <> 0);
  f1 := (Length(ators) = 0);
  if Length(fix) = 0 then
    AppendTo(out, "action ", nact, " mu=", mu, " Fix(sigma)=EMPTY -> F3 fails (no retained sheet), C3P/T1 vacuous",
      " b1(H)=", b1, " F1(torsion-free ab)=", f1, "\n");
    continue;
  fi;
  Gam := Centralizer(P, sigma);
  orbs := Orbits(Gam, fix);
  iso := IsomorphismFpGroup(H); Hfp := Range(iso); Fh := FreeGroupOfFpGroup(Hfp);
  nk := Length(orbs); nsub := Minimum(2^nk - 1, 64); anysurv := false; anyc3p := false;
  for mask in [1..nsub] do
    sel := Filtered([1..nk], i -> QuoInt(mask, 2^(i-1)) mod 2 = 1);
    R := Concatenation(List(sel, i -> orbs[i])); if Length(R) = 0 then continue; fi;
    c3p := (b1 = Length(sel));
    if c3p then anyc3p := true; fi;
    lifts := List(R, i -> PreImagesRepresentative(act, RepresentativeAction(P, 1, i)));
    lifts := List(lifts, x -> x * G.1 * x^-1);
    Q := Fh / Concatenation(RelatorsOfFpGroup(Hfp), List(lifts, l -> UnderlyingElement(Image(iso, l))));
    t1 := (Length(AbelianInvariants(Q)) = 0);
    if c3p and t1 then
      anysurv := true;
      AppendTo(out, "action ", nact, " mu=", mu, " SURVIVOR |R|=", Length(R), " nOrbits(Fix)=", nk,
        " b1(H)=", b1, "\n");
    fi;
  od;
  if anysurv then nsurv := nsurv + 1; fi;
  if anyc3p then nc3p := nc3p + 1; fi;
  AppendTo(out, "action ", nact, " mu=", mu, " |Fix(sigma)|=", Length(fix), " nOrbits(Gamma on Fix)=", nk,
    " b1(H)=", b1, " F1(torsion-free ab)=", f1, " F3(retained sheet exists)=", f3,
    " any_R_passes_C3P=", anyc3p, " any_R_passes_C3P_and_T1=", anysurv, "\n");
od;
Print("total transitive actions: ", nact, "; actions with some R passing exact C3P: ", nc3p,
  "; actions with some R passing C3P and T1: ", nsurv, "\n");
QUIT;
