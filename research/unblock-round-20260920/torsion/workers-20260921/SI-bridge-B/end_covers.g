# SI-bridge-B, script 3 (GAP): enumerate transitive covers of the link-at-infinity
# exterior E = S^3 \ K_inf of degree mu <= MAXIDX whose meridian acts as one e-cycle
# plus d = mu-e fixed sheets (one missing prime of residue degree one, index e),
# impose the cap-lattice constraint (Lambda)   rho(lam_K) = rho(mu_K)^(-2g)  on the
# e M-sheets (02-result, Lemma Lambda), and compute
#   H_1(dW_Y)   : the mu-fold branched cover (fill all lifted meridians),
#   H_1(dW_X)   : the same with the M-torus filled along the cap slope
#                 lambda = lift of (lam_K mu_K^(2g))^(-1)  (must be 0 for S^3),
#   pi_1(dW_X)  : bounded coset enumeration (trivial => S^3 by Perelman),
#   n           : framing of the trace, n = [m_M]/[lambda] in H_1(E(K_cap)) = Z,
#   K_cap       : simplified presentation of pi_1(E(K_cap)) for Fox calculus.
# Chirality: c = +-1 is calibrated on the trefoil (lam*mu^(6c) central).
# Usage: gap -q -b end_covers.g   (reads knots.g from the current directory)

Read("knots.g");

# ---------- helpers ----------
PermOnCosets := function(T, idx, x)
  return PermList(List([1..idx], i -> PositionCanonical(T, T[i]*x)));
end;

# exponent-sum matrix of relators of an fp group Q; returns [matrix, gens]
ExpMatrix := function(Q)
  local gens, rels;
  gens := FreeGeneratorsOfFpGroup(Q);
  rels := RelatorsOfFpGroup(Q);
  return List(rels, r -> List(gens, x -> ExponentSumWord(r, x)));
end;

# primitive functional Z^m -> Z killing all relators (assumes H_1 = Z + torsion)
Functional := function(Q)
  local R, gens, ns;
  gens := FreeGeneratorsOfFpGroup(Q);
  R := ExpMatrix(Q);
  if Length(R) = 0 then
    if Length(gens) = 1 then return [1]; fi;
    return fail;
  fi;
  ns := NullspaceIntMat(TransposedMat(R));
  if Length(ns) <> 1 then return fail; fi;
  return ns[1];
end;

EvalFunctional := function(Q, phi, w)
  local gens;
  gens := FreeGeneratorsOfFpGroup(Q);
  return Sum([1..Length(gens)], i -> phi[i] * ExponentSumWord(UnderlyingElement(w), gens[i]));
end;

# test commutation of x with all generators in all coset actions of index <= m
CommutesInQuotients := function(G, x, m)
  local L, H, idx, T, px, g, ok;
  ok := true;
  L := LowIndexSubgroupsFpGroup(G, m);
  for H in L do
    idx := Index(G, H);
    T := RightTransversal(G, H);
    px := PermOnCosets(T, idx, x);
    for g in GeneratorsOfGroup(G) do
      if px * PermOnCosets(T, idx, g) <> PermOnCosets(T, idx, g) * px then ok := false; fi;
    od;
  od;
  return ok;
end;

# ---------- 1. peripheral system and chirality calibration on the trefoil ----------
# returns rec(Gs, mus, lams, iso) with the simplified group and the peripheral pair,
# or fail; the longitude is the candidate that abelianizes to 0 and commutes with
# mu in every coset action of index <= 5 of the simplified group
PickLongitude := function(k)
  local G, mu, iso, Gs, mus, cands, cand, ab, good, L, H, idx, T, ok;
  G := k.G; mu := k.mu;
  iso := IsomorphismSimplifiedFpGroup(G);
  Gs := Range(iso); mus := Image(iso, mu);
  ab := MaximalAbelianQuotient(Gs);
  cands := [Image(iso, k.lbp * mu^(-k.w)), Image(iso, k.lbm * mu^(k.w))];
  good := [];
  L := LowIndexSubgroupsFpGroup(Gs, 5);
  for cand in cands do
    if IsOne(Image(ab, cand)) then
      ok := true;
      for H in L do
        idx := Index(Gs, H); T := RightTransversal(Gs, H);
        if PermOnCosets(T, idx, cand) * PermOnCosets(T, idx, mus) <> PermOnCosets(T, idx, mus) * PermOnCosets(T, idx, cand) then ok := false; fi;
      od;
      if ok then Add(good, cand); fi;
    fi;
  od;
  if Length(good) <> 1 then return fail; fi;
  return rec(Gs := Gs, mus := mus, lams := good[1], iso := iso, ncand := Length(good));
end;

Print("=== 1. calibration on TREFOIL ===\n");
k := knots.TREFOIL;
per := PickLongitude(k);
Print("abelian invariants of G: ", AbelianInvariants(per.Gs), "; simplified generators: ", Length(GeneratorsOfGroup(per.Gs)), "\n");
Print("exactly one longitude candidate passes (abelianization 0, commutes with mu in all coset actions of index<=5)\n");
cc := [];
for c in [1, -1] do
  if CommutesInQuotients(per.Gs, per.lams * per.mus^(6*c), 7) then Add(cc, c); fi;
od;
Print("central candidates lam*mu^(6c): c in ", cc, "\n");
CHI := cc[1];
Print("CHIRALITY SIGN c = ", CHI, "\n");

# ---------- 2. the enumeration ----------
# k: knot record; g: genus of K_inf; extra: record with a2 (cabling parameter, 0 for torus knot)
Enumerate := function(k, g, maxidx, a2)
  local G, mu, lam, good, iso, Gs, mus, lams, L, H, idx, T, pm, pl, cyc, e, M, d, i, ok, relY, relX, relR,
        isoH, FH, FR, QY, QX, QR, aiY, aiX, aiR, phi, nM, nL, n, mM, lc, ct, pi1, isoS, QS, nsurv, nlocal,
        h2, ph2, orbR, retained, fj, tag, x, res, nlam;
  good := PickLongitude(k);
  if good = fail then Print("  NO UNIQUE LONGITUDE FOUND for ", k.name, "\n"); return; fi;
  Gs := good.Gs; mus := good.mus; lams := good.lams;
  Print("  simplified presentation: ", Length(GeneratorsOfGroup(Gs)), " generators, ",
        Length(RelatorsOfFpGroup(Gs)), " relators; abelian invariants ", AbelianInvariants(Gs), "\n");
  L := LowIndexSubgroupsFpGroup(Gs, maxidx);
  Print("  conjugacy classes of subgroups of index <= ", maxidx, ": ", Length(L), "\n");
  nlocal := 0; nsurv := 0;
  for H in L do
    idx := Index(Gs, H);
    if idx < 3 then continue; fi;
    T := RightTransversal(Gs, H);
    pm := PermOnCosets(T, idx, mus);
    pl := PermOnCosets(T, idx, lams);
    if pm * pl <> pl * pm then Print("  ERROR: mu and lam do not commute in the action\n"); fi;
    M := MovedPoints(pm);
    e := Length(M);
    if e < 2 then continue; fi;
    # exactly one nontrivial cycle: pm restricted to M must be an e-cycle
    if Order(RestrictedPerm(pm, M)) <> e then continue; fi;
    d := idx - e;
    if d < 1 then continue; fi;
    nlocal := nlocal + 1;
    # (Lambda): rho(lam) = rho(mu)^(-2g c) on M
    ok := true;
    for i in M do
      if i^(pl * pm^(2*g*CHI)) <> i then ok := false; fi;
    od;
    # retained orbits of lam
    retained := Difference([1..idx], M);
    orbR := Orbits(Group(RestrictedPerm(pl, retained)), retained);
    fj := List(orbR, Length);
    tag := Concatenation(k.name, " mu=", String(idx), " e=", String(e), " d=", String(d), " f_j=", String(fj));
    if not ok then
      Print("  ", tag, " : local data OK, (Lambda) FAILS  [rho(lam)|M = rho(mu)^k with k=",
            First([0..e-1], j -> ForAll(M, i -> i^pl = i^(pm^j))), ", need k=", (-2*g*CHI) mod e, "]\n");
      continue;
    fi;
    # relators
    relY := []; relX := []; relR := [];
    for i in [1..idx] do
      if i in M then
        Add(relY, T[i] * mus^e * T[i]^-1);
        Add(relX, T[i] * lams * mus^(2*g*CHI) * T[i]^-1);
      else
        Add(relY, T[i] * mus * T[i]^-1);
        Add(relX, T[i] * mus * T[i]^-1);
        Add(relR, T[i] * mus * T[i]^-1);
      fi;
    od;
    if not ForAll(Concatenation(relY, relX), r -> r in H) then Print("  ERROR: relator not in H\n"); continue; fi;
    isoH := IsomorphismFpGroup(H);
    FH := Range(isoH); FR := FreeGroupOfFpGroup(FH);
    QY := FR / Concatenation(RelatorsOfFpGroup(FH), List(relY, r -> UnderlyingElement(Image(isoH, r))));
    QX := FR / Concatenation(RelatorsOfFpGroup(FH), List(relX, r -> UnderlyingElement(Image(isoH, r))));
    QR := FR / Concatenation(RelatorsOfFpGroup(FH), List(relR, r -> UnderlyingElement(Image(isoH, r))));
    aiY := AbelianInvariants(QY); aiX := AbelianInvariants(QX); aiR := AbelianInvariants(QR);
    Print("  ", tag, " : (Lambda) OK; H1(dW_Y)=", aiY, " H1(dW_X)=", aiX, " H1(E(K_cap))=", aiR);
    if aiX <> [] then Print("  -> NOT S^3 (control (c))\n"); continue; fi;
    # pi_1(dW_X) by bounded coset enumeration
    ct := CosetTableFromGensAndRels(FreeGeneratorsOfFpGroup(QX), RelatorsOfFpGroup(QX), [] : max := 2000000, silent := true);
    if ct = fail then pi1 := "undecided(limit)"; elif Length(ct[1]) = 1 then pi1 := "trivial => S^3"; else pi1 := Concatenation("order ", String(Length(ct[1]))); fi;
    Print("\n      pi_1(dW_X): ", pi1);
    # framing n
    i := M[1];
    mM := Image(isoH, T[i] * mus^e * T[i]^-1);
    lc := Image(isoH, T[i] * lams * mus^(2*g*CHI) * T[i]^-1);
    phi := Functional(QR);
    if phi = fail then Print("\n      H1(E(K_cap)) not Z+torsion: functional fail\n"); continue; fi;
    nM := EvalFunctional(QR, phi, mM); nL := EvalFunctional(QR, phi, lc);
    if AbsInt(nL) <> 1 then Print("\n      WARNING: [lambda] = ", nL, " is not a generator\n"); fi;
    n := -CHI * nM / nL;
    Print("\n      n = -c*[m_M]/[lift(lam mu^(2gc))] = ", n, "   n+e = ", n + e, "   (|H1(dW_Y)| should be |n|)");
    # torus-knot control: class of the lifted Seifert fibre h = lam mu^(rs) (in 'mine' terms lam*mu^(-rs))
    if a2 = 0 and IsBound(HPOW) then
      wh := T[i] * (lams * mus^(-HPOW))^(Order(RestrictedPerm(PermOnCosets(T, idx, lams * mus^(-HPOW)), [i]))) * T[i]^-1;
      if wh in H then
        Print("\n      STRUCT [lift(h^o)]/[lc] = ", EvalFunctional(QR, phi, Image(isoH, wh)) / nL, "  (expected +AB = +6 for (0.1): [h] = -AB [lambda_cap])");
      fi;
    fi;
    # h_2 = lam mu^(m' a2) action on M (o_2 check) for cables
    if a2 > 0 then
      h2 := lams * mus^(2*a2*CHI);
      ph2 := PermOnCosets(T, idx, h2);
      Print("\n      order of rho(h_2)|M = ", Order(RestrictedPerm(ph2, M)), ", rho(h_2) on retained sheets: ", RestrictedPerm(ph2, retained));
    fi;
    # presentation of pi_1(E(K_cap)) for Fox calculus
    isoS := IsomorphismSimplifiedFpGroup(QR);
    QS := Range(isoS);
    phi := Functional(QS);
    Print("\n      ", Concatenation("ALEX|", tag, "|", String(List(FreeGeneratorsOfFpGroup(QS), String)), "|",
          String(phi), "|", String(List(RelatorsOfFpGroup(QS), String))), "\n");
    nsurv := nsurv + 1;
  od;
  Print("  summary ", k.name, ": local-data covers=", nlocal, ", S^3-consistent (H1=0) survivors=", nsurv, "\n");
end;

Print("=== 2. m'=1 control: T(3,4), g=3, expect mu=10, e=6, d=4, n=-5, K_cap=T(2,-3) ===\n");
HPOW := 12;
Enumerate(knots.T34, 3, 10, 0);

Print("=== 3. type (4,6): K_inf = C_{2,a}(T(2,3)), g = (3+a)/2 ===\n");
for a in [1, 3, 5, 7, 9, 11] do
  Print(" -- a_2 = ", a, ", g = ", (3+a)/2, "\n");
  Enumerate(knots.(Concatenation("C23_", String(a))), (3+a)/2, 6, a);
od;

Print("=== 4. type (4,10): K_inf = C_{2,a}(T(2,5)), g = (7+a)/2 ===\n");
for a in [1, 3, 5, 7, 9, 11, 19] do
  Print(" -- a_2 = ", a, ", g = ", (7+a)/2, "\n");
  Enumerate(knots.(Concatenation("C25_", String(a))), (7+a)/2, 6, a);
od;
Print("=== done ===\n");
QUIT;
