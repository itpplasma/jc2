# branched_lens.g  (bb3-r5ii-f1f2-global, path A: GAP low-index + Reidemeister-Schreier)
# For a torus-knot branch beta = T(p,q) (link of the (p,q) cusp) and a cyclic-quotient
# datum (g,e), list every transitive permutation representation rho of the knot group of
# degree d in [dmin,dmax] whose meridian has cycle type (e, 1^(d-e)), and the abelian
# invariants of the associated branched cover N_rho of S^3 along K_beta.
# A germ of the bb1/bb2 gap over beta needs one with N_rho = L(g,.) (so H_1 = Z_g).
# Knot group from the closed braid (s_1...s_{p-1})^q, Artin action, meridian x_1.

TorusKnotGroup := function(p, q)
  local F, x, L, rep, i, sig, rels, j;
  F := FreeGroup(p); x := GeneratorsOfGroup(F);
  L := ShallowCopy(x);
  for rep in [1..q] do
    for i in [1..p-1] do
      sig := ShallowCopy(x);
      sig[i] := x[i]*x[i+1]*x[i]^-1; sig[i+1] := x[i];
      L := List(L, w -> MappedWord(w, x, sig));
    od;
  od;
  rels := List([1..p], j -> x[j]^-1*L[j]);
  return [F, rels];
end;

# returns list of records (d, ctype-ok, abelian invariants of branched cover)
ScanKnot := function(p, q, g, e, dmin, dmax)
  local FR, F, rels, G, Ge, x1, subs, H, d, act, pi, ct, T, t, k, iso, Q, extra, AI, out, nrep;
  FR := TorusKnotGroup(p, q); F := FR[1]; rels := FR[2];
  G := F / rels;
  if AbelianInvariants(G) <> [0] then Error("not a knot group"); fi;
  Ge := F / Concatenation(rels, [GeneratorsOfGroup(F)[1]^e]);
  x1 := GeneratorsOfGroup(Ge)[1];
  subs := LowIndexSubgroupsFpGroup(Ge, dmax);
  out := []; nrep := 0;
  for H in subs do
    d := Index(Ge, H);
    if d >= dmin then
      act := FactorCosetAction(Ge, H);
      pi := Image(act, x1);
      ct := CycleLengths(pi, [1..d]);
      if SortedList(ct) = Concatenation(List([1..d-e], i -> 1), [e]) then
        nrep := nrep + 1;
        T := RightTransversal(Ge, H);
        iso := IsomorphismFpGroup(H);
        extra := [];
        for t in T do
          k := 1;
          while not (t*x1^k*t^-1 in H) do k := k + 1; od;
          Add(extra, Image(iso, t*x1^k*t^-1));
        od;
        Q := Range(iso);
        Q := FreeGroupOfFpGroup(Q) / Concatenation(RelatorsOfFpGroup(Q),
               List(extra, w -> UnderlyingElement(w)));
        AI := AbelianInvariants(Q);
        Add(out, [d, AI]);
      fi;
    fi;
  od;
  return [Length(subs), nrep, out];
end;

Report := function(p, q, g, e, dmin, dmax)
  local r, hit, z;
  r := ScanKnot(p, q, g, e, dmin, dmax);
  hit := Filtered(r[3], z -> z[2] = AbelianInvariants(CyclicGroup(IsPcGroup, g)));
  Print("beta=T(", p, ",", q, ") g=", g, " e=", e, " d in [", dmin, ",", dmax, "]: ",
        r[1], " subgroups, ", r[2], " reps with meridian (e,1^c), c>=1; ",
        Length(hit), " with H1=Z_g\n");
  Print("   (d,H1) list: ", Collected(List(r[3], z -> [z[1], z[2]])), "\n");
end;

# ---- fast H_1 of the branched cover by Fox calculus on the permutation representation ----
# rows: lifted relator 2-cells and lifted meridian-power 2-cells; columns: lifted edges (j,sheet).
# coker(B) = H_1(N) + Z^(d-1).  Right action s -> s^g, as in FactorCosetAction.
FoxH1 := function(rels, perms, d)
  local n, B, r, s, row, lets, cur, k, j, e, x1, seen, c, i, col, ED, rk, free, tors;
  n := Length(perms); B := [];
  col := function(j, t) return (j-1)*d + t; end;
  for r in rels do
    lets := LetterRepAssocWord(r);
    for s in [1..d] do
      row := ListWithIdenticalEntries(n*d, 0); cur := s;
      for k in lets do
        if k > 0 then row[col(k, cur)] := row[col(k, cur)] + 1; cur := cur^perms[k];
        else cur := cur^(perms[-k]^-1); row[col(-k, cur)] := row[col(-k, cur)] - 1; fi;
      od;
      if cur <> s then Error("relator not a loop"); fi;
      Add(B, row);
    od;
  od;
  x1 := perms[1]; seen := [];
  for s in [1..d] do
    if not s in seen then
      row := ListWithIdenticalEntries(n*d, 0); cur := s;
      repeat row[col(1, cur)] := row[col(1, cur)] + 1; Add(seen, cur); cur := cur^x1; until cur = s;
      Add(B, row);
    fi;
  od;
  ED := ElementaryDivisorsMat(B);
  rk := Number(ED, x -> x <> 0);
  free := n*d - rk - (d-1);
  tors := Filtered(ED, x -> x > 1);
  return Concatenation(ListWithIdenticalEntries(free, 0), tors);
end;

ScanKnotFox := function(p, q, g, e, dmin, dmax)
  local FR, F, rels, Ge, subs, H, d, act, perms, ct, out, nrep;
  FR := TorusKnotGroup(p, q); F := FR[1]; rels := FR[2];
  Ge := F / Concatenation(rels, [GeneratorsOfGroup(F)[1]^e]);
  subs := LowIndexSubgroupsFpGroup(Ge, dmax);
  out := []; nrep := 0;
  for H in subs do
    d := Index(Ge, H);
    if d >= dmin then
      act := FactorCosetAction(Ge, H);
      perms := List(GeneratorsOfGroup(Ge), x -> Image(act, x));
      ct := CycleLengths(perms[1], [1..d]);
      if SortedList(ct) = Concatenation(List([1..d-e], i -> 1), [e]) then
        nrep := nrep + 1;
        Add(out, [d, FoxH1(rels, perms, d)]);
      fi;
    fi;
  od;
  return [Length(subs), nrep, out];
end;

ReportFox := function(p, q, g, e, dmin, dmax)
  local r, hit, z;
  r := ScanKnotFox(p, q, g, e, dmin, dmax);
  hit := Filtered(r[3], z -> z[2] = [g]);
  Print("FOX beta=T(", p, ",", q, ") g=", g, " e=", e, " d in [", dmin, ",", dmax, "]: ",
        r[1], " subgroups, ", r[2], " reps (e,1^c) c>=1; ", Length(hit), " with H1=Z_g",
        "  hits d=", List(hit, z -> z[1]), "\n");
  Print("   (d,H1): ", Collected(List(r[3], z -> [z[1], z[2]])), "\n");
end;

# ---- two-generator torus-knot presentation <m,y | (y m)^p = y^q>, x = y m, meridian m ----
# (x^p = y^q with meridian y^-1 x; valid when q = p+1, i.e. u=v=1 in u*q - v*p = 1).
TorusKnotGroup2 := function(p, q)
  local F, m, y;
  if q <> p+1 then Error("only q=p+1"); fi;
  F := FreeGroup("m", "y"); m := F.1; y := F.2;
  return [F, [(y*m)^p * y^-q]];
end;

ScanFox2 := function(FR, g, e, dmin, dmax)
  local F, rels, Ge, subs, H, d, act, perms, ct, out, nrep;
  F := FR[1]; rels := FR[2];
  if AbelianInvariants(F/rels) <> [0] then Error("not a knot group"); fi;
  Ge := F / Concatenation(rels, [GeneratorsOfGroup(F)[1]^e]);
  subs := LowIndexSubgroupsFpGroup(Ge, dmax);
  out := []; nrep := 0;
  for H in subs do
    d := Index(Ge, H);
    if d >= dmin then
      act := FactorCosetAction(Ge, H);
      perms := List(GeneratorsOfGroup(Ge), x -> Image(act, x));
      ct := CycleLengths(perms[1], [1..d]);
      if SortedList(ct) = Concatenation(List([1..d-e], i -> 1), [e]) then
        nrep := nrep + 1; Add(out, [d, FoxH1(rels, perms, d)]);
      fi;
    fi;
  od;
  return [nrep, Collected(List(out, z -> [z[1], z[2]]))];
end;
