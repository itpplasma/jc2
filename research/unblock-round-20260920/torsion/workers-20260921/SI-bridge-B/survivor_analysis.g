# SI-bridge-B, script 7 (GAP): deep analysis of the S^3-consistent end covers found by
# enum_reps.py + fill_reps.g.  For every class in REPSFILE (record fields name, mu, e,
# g, a2, lam, images) with companion T(2,S) (S := 3 for C23_*, 5 for C25_*) it computes
#   (1) local data, (Lambda1), H1(dW_Y), H1(dW_X), H1(E(K_cap)), n, n+e   (as fill_reps.g);
#   (2) structure of the cover: components of E~_1 (orbits of <y1,y2>, y1=x1x2, y2=x3x4 the
#       companion meridians), preimages of the splice torus T_0 (orbits of <y1,ell_0>,
#       ell_0 := (y1y2)^S y1^(-2S)), components of E~_2 (orbits of <x1,x2,ell_0>),
#       preimages of T_1 (orbits of <mu,lam>), fibre cycle lengths of h_0=(y1y2)^S and of
#       h_C = lam^-1 mu^(2 a2) (target fibres), and the Astra (3.1) check rho(h_C)|M = sigma^B;
#   (3) lattice coordinates on T_M: h_* (primitive lift of h_C) = A m_M - N lambda, from the
#       target lattice <e m_1, -(ell_1 + c m_1)> (reviewed (1.3)/(3.3)); and the classes
#       [lift h_C^N], [lift h_0^nu] in H1(E(K_cap)) = Z<lambda>;
#   (4) the retained-core linking sum  sum_j lk(K_cap,R_j) = sum_j [lift_j ell_1^(f_j)]/[lambda]
#       and the Astra (6.1) identity  e = -c n + sum_j lk(K_cap,R_j)  (c = 2g);
#   (5) pi_1(dW_Y) = pi_1(S^3_n(K_cap)) by coset enumeration (order 120 <=> Poincare sphere),
#       pi_1(dW_X) by simplification + coset enumeration.
# Chirality world: (mus,lams) = (mu_1, ell_1^-1) or its global inverse; both give the same
# n, slopes and group orders (02-result 4.2).  Usage: REPSFILE := "..."; Read("survivor_analysis.g");
CHI := -1;
Read("knots.g");
reps := rec();
Read(REPSFILE);
if not IsBound(CTLIMIT) then CTLIMIT := 5000000; fi;

PermOnCosets := function(T, idx, x)
  return PermList(List([1..idx], i -> PositionCanonical(T, T[i]*x)));
end;
ExpMatrix := function(Q)
  local gens, rels;
  gens := FreeGeneratorsOfFpGroup(Q); rels := RelatorsOfFpGroup(Q);
  return List(rels, r -> List(gens, x -> ExponentSumWord(r, x)));
end;
Functional := function(Q)
  local R, gens, ns;
  gens := FreeGeneratorsOfFpGroup(Q); R := ExpMatrix(Q);
  if Length(R) = 0 then if Length(gens) = 1 then return [1]; fi; return fail; fi;
  ns := NullspaceIntMat(TransposedMat(R));
  if Length(ns) <> 1 then return fail; fi;
  return ns[1];
end;
EvalFunctional := function(Q, phi, w)
  local gens;
  gens := FreeGeneratorsOfFpGroup(Q);
  return Sum([1..Length(gens)], i -> phi[i] * ExponentSumWord(UnderlyingElement(w), gens[i]));
end;
WordElt := function(G, w)
  local x, l;
  x := One(G);
  for l in w do x := x * GeneratorsOfGroup(G)[l[1]]^l[2]; od;
  return x;
end;
GroupOrder := function(Q, lim)
  local ct;
  if Length(FreeGeneratorsOfFpGroup(Q)) = 0 then return 1; fi;
  ct := CosetTableFromGensAndRels(FreeGeneratorsOfFpGroup(Q), RelatorsOfFpGroup(Q), [] : max := lim, silent := true);
  if ct = fail then return "undecided(limit)"; fi;
  return Length(ct[1]);
end;

for key in RecNames(reps) do
  R := reps.(key);
  k := knots.(R.name); G := k.G; mu := k.mu; idx := R.mu; e := R.e; g := R.g; a2 := R.a2;
  if R.name{[1..3]} = "C23" then S := 3; else S := 5; fi;
  lam := WordElt(G, R.lam);
  c := 2*g; B := 2*a2 - c; gB := Gcd(e, B); NN := e / gB; AA := B / gB;
  Print("=== ", key, " : ", Length(R.images), " classes; companion T(2,", S, "), a2=", a2, ", g=", g,
        ", c=2g=", c, ", B=2a2-c=", B, ", N_*=", NN, ", A_*=", AA, " ===\n");
  x1 := G.1; x2 := G.2; x3 := G.3; x4 := G.4;
  y1 := x1*x2; y2 := x3*x4; h0 := (y1*y2)^S; ell0 := h0 * y1^(-2*S);
  hC := lam^-1 * mu^(2*a2);
  ncl := 0;
  for images in R.images do
    ncl := ncl + 1;
    hom := GroupHomomorphismByImagesNC(G, SymmetricGroup(idx), GeneratorsOfGroup(G), images);
    if not ForAll(RelatorsOfFpGroup(G), r -> IsOne(MappedWord(r, FreeGeneratorsOfFpGroup(G), images))) then
      Print("  class ", ncl, ": ERROR relators not satisfied\n"); continue; fi;
    pm := Image(hom, mu); pl := Image(hom, lam);
    M := MovedPoints(pm);
    if Length(M) <> e or Order(pm) <> e or pm*pl <> pl*pm then Print("  class ", ncl, ": ERROR local data\n"); continue; fi;
    if not ForAll(M, i -> i^(pl * pm^(2*g*CHI)) = i) then Print("  class ", ncl, ": ERROR (Lambda1)\n"); continue; fi;
    retained := Difference([1..idx], M);
    H := PreImage(hom, Stabilizer(Image(hom), 1));
    T := RightTransversal(G, H);
    pmT := PermOnCosets(T, idx, mu); plT := PermOnCosets(T, idx, lam);
    MT := MovedPoints(pmT); retT := Difference([1..idx], MT);
    Print("  --- class ", ncl, ": mu=", idx, " e=", e, " d=", idx - e, "\n");
    # (2) structure (in the original numbering of the images)
    py1 := Image(hom, y1); py2 := Image(hom, y2); pe0 := Image(hom, ell0); ph0 := Image(hom, h0); phC := Image(hom, hC);
    px1 := images[1]; px2 := images[2];
    orbE1 := Orbits(Group(py1, py2), [1..idx]);
    orbT0 := Orbits(Group(py1, pe0), [1..idx]);
    orbE2 := Orbits(Group(px1, px2, pe0), [1..idx]);
    orbT1 := Orbits(Group(pm, pl), [1..idx]);
    Print("      E~_1 components (sheets): ", List(orbE1, Length), "  fibre deg nu of h_0 on each: ",
          List(orbE1, o -> Order(RestrictedPerm(ph0, o))), "\n");
    Print("      T_0 preimages (sheets): ", List(orbT0, Length), "  [m_0-cycle lengths on each: ",
          List(orbT0, o -> Collected(List(Cycles(RestrictedPerm(py1, o), o), Length))), "]\n");
    Print("      E~_2 components (sheets): ", List(orbE2, Length), "  fibre deg of h_C on each: ",
          List(orbE2, o -> Order(RestrictedPerm(phC, o))), "  (component of M has ", Length(First(orbE2, o -> M[1] in o)), " sheets)\n");
    Print("      T_1 preimages (sheets): ", List(orbT1, Length), "  retained longitudinal degrees f_j: ",
          List(Filtered(orbT1, o -> not M[1] in o), Length), "\n");
    sigmaB := RestrictedPerm(pm, M)^B;
    Print("      Astra (3.1) rho(h_C)|M = sigma^B : ", RestrictedPerm(phC, M) = sigmaB, "   (order of rho(h_C)|M = ", Order(RestrictedPerm(phC, M)), ", N_* = ", NN, ")\n");
    # (1) fillings
    relY := []; relX := []; relR := [];
    for i in [1..idx] do
      if i in MT then
        Add(relY, T[i] * mu^e * T[i]^-1);
        Add(relX, T[i] * lam * mu^(2*g*CHI) * T[i]^-1);
      else
        Add(relY, T[i] * mu * T[i]^-1); Add(relX, T[i] * mu * T[i]^-1); Add(relR, T[i] * mu * T[i]^-1);
      fi;
    od;
    if not ForAll(Concatenation(relY, relX), r -> r in H) then Print("      ERROR relator not in H\n"); continue; fi;
    isoH := IsomorphismFpGroup(H); FH := Range(isoH); FR := FreeGroupOfFpGroup(FH);
    QY := FR / Concatenation(RelatorsOfFpGroup(FH), List(relY, r -> UnderlyingElement(Image(isoH, r))));
    QX := FR / Concatenation(RelatorsOfFpGroup(FH), List(relX, r -> UnderlyingElement(Image(isoH, r))));
    QR := FR / Concatenation(RelatorsOfFpGroup(FH), List(relR, r -> UnderlyingElement(Image(isoH, r))));
    aiY := AbelianInvariants(QY); aiX := AbelianInvariants(QX); aiR := AbelianInvariants(QR);
    Print("      H1(dW_Y)=", aiY, " H1(dW_X)=", aiX, " H1(E(K_cap))=", aiR, "\n");
    if aiX <> [] or aiR <> [0] then Print("      not S^3-consistent; skip\n"); continue; fi;
    i := MT[1];
    mM := Image(isoH, T[i] * mu^e * T[i]^-1);
    lc := Image(isoH, T[i] * lam * mu^(2*g*CHI) * T[i]^-1);
    phi := Functional(QR);
    nM := EvalFunctional(QR, phi, mM); nL := EvalFunctional(QR, phi, lc);
    n := -CHI * nM / nL;
    Print("      [m_M]=", nM, " [lambda]=", nL, "  n = ", n, "  n+e = ", n + e, "\n");
    # (3) lattice: h_* = A m_M - N lambda and its class; lifted companion fibre class
    oC := CycleLength(PermOnCosets(T, idx, hC), i);
    whC := T[i] * hC^oC * T[i]^-1;
    o0 := CycleLength(PermOnCosets(T, idx, h0), i);
    wh0 := T[i] * h0^o0 * T[i]^-1;
    if whC in H then
      vC := EvalFunctional(QR, phi, Image(isoH, whC)) / nL;
      Print("      lift of h_C^", oC, " at an M-sheet: class ", vC, " [lambda]; Astra (6.3) predicts A_* n - N_* = ", AA*n - NN,
            " (so h_* = A_* ell_K + (A_* n - N_*) lambda = ", AA, " ell_K + (", AA*n - NN, ") lambda)\n");
    fi;
    if wh0 in H then
      v0 := EvalFunctional(QR, phi, Image(isoH, wh0)) / nL;
      Print("      lift of h_0^", o0, " at an M-sheet: class ", v0, " [lambda]\n");
    else
      Print("      h_0^", o0, " is not closed at the M-sheet (companion fibre not peripheral there)\n");
    fi;
    # (4) linking sum over retained tori
    lksum := 0; lks := [];
    for jj in retT do
      fj := Length(Orbit(Group(plT), jj));
      if jj <> Minimum(Orbit(Group(plT), jj)) then continue; fi;
      wl := T[jj] * lam^(-fj) * T[jj]^-1;     # lift of ell_1^(f_j) (reading 1) at the retained sheet jj
      if not wl in H then Print("      ERROR: longitude lift not closed\n"); continue; fi;
      v := EvalFunctional(QR, phi, Image(isoH, wl)) / nL;
      Add(lks, v); lksum := lksum + v;
    od;
    Print("      lk(K_cap,R_j) over retained tori: ", lks, "  sum = ", lksum, ";  Astra (6.1): e + c n = ", e + c*n,
          "  -> identity holds: ", lksum = e + c*n, "\n");
    # (5) fundamental groups
    Print("      |pi_1(dW_Y)| = |pi_1(S^3_n(K_cap))| : ", GroupOrder(QY, CTLIMIT), "\n");
    isoX := IsomorphismSimplifiedFpGroup(QX); QXs := Range(isoX);
    Print("      pi_1(dW_X): simplified to ", Length(GeneratorsOfGroup(QXs)), " gens, ", Length(RelatorsOfFpGroup(QXs)),
          " rels; order: ", GroupOrder(QXs, CTLIMIT), "\n");
    isoS := IsomorphismSimplifiedFpGroup(QR); QS := Range(isoS);
    Print("      pi_1(E(K_cap)) simplified: ", List(RelatorsOfFpGroup(QS), String), "\n");
  od;
od;
QUIT;
