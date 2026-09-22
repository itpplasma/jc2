# SI-bridge-B, script 6 (GAP): for each transitive representation class produced by
# enum_reps.py (all Wirtinger generator images, meridian = one e-cycle + fixed points,
# (Lambda1) already imposed), compute the fillings:
#   H1(dW_Y)  (branched cover, all lifted meridians filled),
#   H1(dW_X)  (M-torus filled along the cap slope = lift of lam*mu^(-2g), c = -1),
#   pi_1(dW_X) by bounded coset enumeration, H1(E(K_cap)), the framing n, and a
#   simplified presentation of pi_1(E(K_cap)) for Fox calculus (ALEX| lines).
# Usage: driver file:  REPSFILE := "reps_X.g"; Read("fill_reps.g");
CHI := -1;
Read("knots.g");
reps := rec();
Read(REPSFILE);   # set REPSFILE := "reps_....g" before Read("fill_reps.g")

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

for key in RecNames(reps) do
  R := reps.(key);
  k := knots.(R.name); G := k.G; mu := k.mu; idx := R.mu; e := R.e; g := R.g;
  lam := WordElt(G, R.lam);
  Print("=== ", key, " : ", Length(R.images), " classes ===\n");
  nsurv := 0; ncl := 0;
  for images in R.images do
    ncl := ncl + 1;
    hom := GroupHomomorphismByImagesNC(G, SymmetricGroup(idx), GeneratorsOfGroup(G), images);
    if not ForAll(RelatorsOfFpGroup(G), r -> IsOne(MappedWord(r, FreeGeneratorsOfFpGroup(G), images))) then
      Print("  class ", ncl, ": ERROR relators not satisfied\n"); continue;
    fi;
    pm := Image(hom, mu); pl := Image(hom, lam);
    M := MovedPoints(pm);
    if Length(M) <> e or Order(pm) <> e or pm * pl <> pl * pm then Print("  class ", ncl, ": ERROR local data\n"); continue; fi;
    if not ForAll(M, i -> i^(pl * pm^(2*g*CHI)) = i) then Print("  class ", ncl, ": ERROR (Lambda1)\n"); continue; fi;
    retained := Difference([1..idx], M);
    fj := List(Orbits(Group(RestrictedPerm(pl, retained)), retained), Length);
    H := PreImage(hom, Stabilizer(Image(hom), 1));
    T := RightTransversal(G, H);
    pmT := PermOnCosets(T, idx, mu); plT := PermOnCosets(T, idx, lam);
    MT := MovedPoints(pmT);
    tag := Concatenation(R.name, " mu=", String(idx), " e=", String(e), " d=", String(idx - e), " f_j=", String(fj), " class=", String(ncl));
    relY := []; relX := []; relR := [];
    for i in [1..idx] do
      if i in MT then
        Add(relY, T[i] * mu^e * T[i]^-1);
        Add(relX, T[i] * lam * mu^(2*g*CHI) * T[i]^-1);
      else
        Add(relY, T[i] * mu * T[i]^-1); Add(relX, T[i] * mu * T[i]^-1); Add(relR, T[i] * mu * T[i]^-1);
      fi;
    od;
    if not ForAll(Concatenation(relY, relX), r -> r in H) then Print("  ", tag, ": ERROR relator not in H\n"); continue; fi;
    isoH := IsomorphismFpGroup(H); FH := Range(isoH); FR := FreeGroupOfFpGroup(FH);
    QY := FR / Concatenation(RelatorsOfFpGroup(FH), List(relY, r -> UnderlyingElement(Image(isoH, r))));
    QX := FR / Concatenation(RelatorsOfFpGroup(FH), List(relX, r -> UnderlyingElement(Image(isoH, r))));
    QR := FR / Concatenation(RelatorsOfFpGroup(FH), List(relR, r -> UnderlyingElement(Image(isoH, r))));
    aiY := AbelianInvariants(QY); aiX := AbelianInvariants(QX); aiR := AbelianInvariants(QR);
    Print("  ", Concatenation(tag, " : H1(dW_Y)=", String(aiY), " H1(dW_X)=", String(aiX), " H1(E(K_cap))=", String(aiR)));
    if aiX <> [] then Print("  -> NOT S^3 (control (c))\n"); continue; fi;
    ct := CosetTableFromGensAndRels(FreeGeneratorsOfFpGroup(QX), RelatorsOfFpGroup(QX), [] : max := 1000000, silent := true);
    if ct = fail then pi1 := "undecided(limit)"; elif Length(ct[1]) = 1 then pi1 := "trivial => S^3"; else pi1 := Concatenation("order ", String(Length(ct[1]))); fi;
    i := MT[1];
    mM := Image(isoH, T[i] * mu^e * T[i]^-1);
    lc := Image(isoH, T[i] * lam * mu^(2*g*CHI) * T[i]^-1);
    phi := Functional(QR);
    if phi = fail then Print("\n      H1(E(K_cap)) not Z+torsion\n"); continue; fi;
    nM := EvalFunctional(QR, phi, mM); nL := EvalFunctional(QR, phi, lc);
    n := -CHI * nM / nL;
    isoS := IsomorphismSimplifiedFpGroup(QR); QS := Range(isoS); phiS := Functional(QS);
    Print("\n      ", Concatenation("pi_1(dW_X): ", pi1, " ; [lambda]=", String(nL), " ; n = ", String(n), " ; n+e = ", String(n + e),
          " ; pi_1(E(K_cap)) simplified: ", String(Length(FreeGeneratorsOfFpGroup(QS))), " gens ", String(Length(RelatorsOfFpGroup(QS))), " rels"));
    # ---- structure analysis (cable case, 4 top arcs x1..x4; companion pairs (1,2),(3,4)) ----
    if Length(GeneratorsOfGroup(G)) >= 4 and IsBound(R.a2) then
      x1 := G.1; x2 := G.2; x3 := G.3; x4 := G.4;
      y1 := x1 * x2; y2 := x3 * x4;                       # companion meridians (mu_V)
      h1 := (y1 * y2)^3;                                  # companion fibre (central in pi_1(E_1)), = h_geom^alpha
      lamV := h1 * y1^-6;                                 # companion longitude (up to sign)
      h2w := lam * mu^(-2 * R.a2);                        # cable-space fibre on T_K in 'mine' terms, = h_2geom^(-alpha)
      py1 := Image(hom, y1); py2 := Image(hom, y2); ph1 := Image(hom, h1); plV := Image(hom, lamV); ph2 := Image(hom, h2w);
      if py1*py2*py1 <> py2*py1*py2 then Print("\n      WARNING companion relation fails in image"); fi;
      orbE1 := Orbits(Group(py1, py2), [1..idx]);
      orbT := Orbits(Group(py1, plV), [1..idx]);
      orbTK := Orbits(Group(pm, pl), [1..idx]);
      o1 := List(orbE1, o -> Order(RestrictedPerm(ph1, o)));
      Print("\n      STRUCT E1-components (sheets): ", List(orbE1, Length), " fibre degrees o_1: ", o1,
            " ; JSJ-torus preimages (sheets): ", List(orbT, Length), " ; T_K preimages (sheets): ", List(orbTK, Length),
            " ; rho(h_2) cycle lengths: ", Collected(List(Cycles(ph2, [1..idx]), Length)));
      # E1-component containing sheet i (an M-sheet) and its fibre degree; chirality eps of the lifted companion
      oi := First(orbE1, o -> i in o); o1i := Order(RestrictedPerm(ph1, oi));
      wh1 := T[i] * h1^o1i * T[i]^-1;
      wh2 := T[i] * h2w^(Order(RestrictedPerm(ph2, [i]))) * T[i]^-1;
      if wh1 in H and wh2 in H then
        vh1 := EvalFunctional(QR, phi, Image(isoH, wh1)); vh2 := EvalFunctional(QR, phi, Image(isoH, wh2));
        Print("\n      STRUCT [lift(h_1^o1)]/[lc] = ", vh1 / nL, " (= 12 eps if the piece is E(T(2,eps 3)) and K_cap a 2-cable of it) ; [lift(h_2^o2)]/[lc] = ", vh2 / nL, " (= -2q o_2 for K_cap = C_{2,q}(.))");
      else
        Print("\n      STRUCT lifted fibres not closed at sheet ", i);
      fi;
    fi;
    Print("\n      ", Concatenation("ALEX|", tag, "|", String(List(FreeGeneratorsOfFpGroup(QS), String)), "|", String(phiS), "|", String(List(RelatorsOfFpGroup(QS), String))), "\n");
    nsurv := nsurv + 1;
  od;
  Print("  summary ", key, ": classes=", ncl, " S^3-consistent(H1=0)=", nsurv, "\n");
od;
QUIT;
