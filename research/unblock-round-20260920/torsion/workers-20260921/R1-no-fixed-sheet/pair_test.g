# pair_test.g : two bad unibranch points (k = 2), no-fold curve, N >= 1 nodes.
# Usage: gap -q; Read("pair_test.g");; PairTest("K38_data.g", maxindex, [h1, h2]);
# Model as in nfs_test.g / R1-nofold section 1.  With j0 = the sheet shared by the
# two bad clusters, K_i^(j0) are tube-whiskered images for the straight arms
# (R1-nofold (1.1) with trivial base loop), so H = <K_1^(j0), K_2^(j0)> is one
# admissible same-tube pair.  Tests:
#   GEN   Index(G, H) = 1  => C/284 (4.1) contradiction for EVERY mu (all-degree)
#   per transitive rep of degree mu <= maxindex:
#     phi   = |Fix rho(g_j0)|, cyc = number of nontrivial cycles of the meridian
#     phi_i = |Fix rho(K_i^(j0))|  (path-independent tube count when cyc = 1)
#     LEDGER (k=2, C/284 (4.2)): n_1 + n_2 = d + 1 with n_i = |R ∩ Fix K_i|
#       cyc = 1: d = phi and n_i = phi_i  -> test phi_1 + phi_2 = phi + 1
#       cyc > 1: necessary: some d in [mu/2 .. min(phi, mu-2)] with d+1 <= phi_1+phi_2
#     NODE (L): node meridians have disjoint supports
n := 0;; rels := [];; braid_perm := [];; braid_conj := [];; pieces := [];;
Wd := function(F, tz) return AssocWordByLetterRep(FamilyObj(One(F)), tz); end;
PairTest := function(file, maxindex, hs)
  local F, G, hom, bad, nodes, shared, j0, Ks, H, idx, Lidx, U, mu, rho, images, phi, cyc,
        nodeDisj, pc, gensK, phis, pos, KJ, fixK, dvals, d, ok, row, rows, surv, pieceK;
  Read(file);
  F := FreeGroup(n);
  G := F / List(rels, r -> Wd(F, r));
  hom := GroupHomomorphismByImages(F, G, GeneratorsOfGroup(F), GeneratorsOfGroup(G));
  bad := List(hs, h -> First(pieces, pc -> pc.m = 2 and pc.expsum = 2*h+1));
  nodes := Filtered(pieces, pc -> pc.m = 2 and pc.expsum = 2);
  Print("file=", file, " n=", n, " pieces(m,expsum,S)=", List(pieces, pc -> [pc.m, pc.expsum, pc.S]),
        " AbInv=", AbelianInvariants(G), "\n");
  shared := Intersection(bad[1].S, bad[2].S);
  Print("bad clusters ", List(bad, pc -> pc.S), " shared sheet(s) ", shared, "\n");
  j0 := shared[1];
  pieceK := function(pc, j, rho)
    local pos;
    pos := Position(pc.S, j);
    return Group(List(pc.X, xw -> Image(rho, Image(hom, Wd(F, pc.v[pos])^-1 * Wd(F, xw) * Wd(F, pc.v[pos])))));
  end;
  # GEN test in G itself
  Ks := List(bad, pc -> pieceK(pc, j0, IdentityMapping(G)));
  H := Subgroup(G, Concatenation(List(Ks, K -> GeneratorsOfGroup(K))));
  # (no fp-subgroup membership test here: it would trigger a coset enumeration of an infinite-index K_i)
  idx := fail;
  if maxindex > 0 then
    Print("GEN: coset enumeration for Index(G, <K_1^(j0), K_2^(j0)>) is run separately (gen_test.g)\n");
  fi;
  Lidx := LowIndexSubgroupsFpGroup(G, maxindex);
  Print("subgroup classes of index <= ", maxindex, ": ", Length(Lidx), " by index ",
        Collected(List(Lidx, U -> Index(G, U))), "\n");
  rows := []; surv := [];
  for U in Lidx do
    mu := Index(G, U);
    if mu = 1 then continue; fi;
    rho := FactorCosetAction(G, U);
    images := List([1..n], j -> Image(rho, GeneratorsOfGroup(G)[j]));
    phi := mu - NrMovedPoints(images[j0]);
    cyc := Length(Orbits(Group(images[j0]), MovedPoints(images[j0])));
    nodeDisj := true;
    for pc in nodes do
      gensK := List(pc.X, xw -> Image(rho, Image(hom, Wd(F, xw))));
      if Length(Intersection(MovedPoints(gensK[1]), MovedPoints(gensK[2]))) > 0 then nodeDisj := false; fi;
    od;
    phis := [];
    for pc in bad do
      KJ := pieceK(pc, j0, rho);
      if not images[j0] in KJ then Print("  WARNING: g_j0 not in K^(j0)\n"); fi;
      fixK := Filtered([1..mu], x -> ForAll(GeneratorsOfGroup(KJ), g -> x^g = x));
      Add(phis, Length(fixK));
    od;
    if cyc = 1 then
      ok := (phis[1] + phis[2] = phi + 1) and nodeDisj and phi >= mu/2 and mu - phi >= 2;
      dvals := [phi];
    else
      dvals := Filtered([1..mu-2], d -> 2*d >= mu and d <= phi and d + 1 <= phis[1] + phis[2]);
      ok := nodeDisj and Length(dvals) > 0;
    fi;
    row := rec(mu := mu, size := Size(Image(rho)), merid := CycleStructurePerm(images[j0]), phi := phi, cyc := cyc,
               nodeDisj := nodeDisj, phi1 := phis[1], phi2 := phis[2], dvals := dvals, survives := ok);
    Add(rows, row);
    Print("  mu=", mu, " |rho(G)|=", row.size, " merid=", row.merid, " phi=", phi, " cyc=", cyc,
          " nodeDisj=", nodeDisj, " phi_1=", phis[1], " phi_2=", phis[2], " d-candidates=", dvals,
          " survives=", ok, "\n");
    if ok then Add(surv, row); fi;
  od;
  Print("SURVIVING reps (mu <= ", maxindex, "): ", Length(surv), "\n");
  for row in surv do Print("   ", row, "\n"); od;
  Print("MUTATION drop LEDGER (nodeDisj, phi >= mu/2, e >= 2 only): ",
        Length(Filtered(rows, r -> r.nodeDisj and r.phi >= r.mu/2 and r.mu - r.phi >= 2)), "\n");
  Print("MUTATION drop NODE (ledger only): ",
        Length(Filtered(rows, r -> (r.cyc = 1 and r.phi1 + r.phi2 = r.phi + 1 and r.phi >= r.mu/2 and r.mu - r.phi >= 2)
                                   or (r.cyc > 1 and Length(r.dvals) > 0))), "\n");
  return rec(index := idx, rows := rows, surv := surv);
end;

# FixedPointTest: for each transitive rep of degree <= maxindex, the fixed points of the
# chain-based joint group H = <K_1^(j0), K_2^(j0)>.  A fixed point exhibits H inside a
# proper finite-index subgroup (so Index(G,H) > 1); none up to maxindex is only a
# profinite-density check to that index, not generation.
FixedPointTest := function(file, maxindex, hs)
  local F, G, hom, bad, shared, j0, Lidx, U, mu, rho, Hs, fixH, pieceK, pc, pos, cnt;
  Read(file);
  F := FreeGroup(n);
  G := F / List(rels, r -> Wd(F, r));
  hom := GroupHomomorphismByImages(F, G, GeneratorsOfGroup(F), GeneratorsOfGroup(G));
  bad := List(hs, h -> First(pieces, pc -> pc.m = 2 and pc.expsum = 2*h+1));
  shared := Intersection(bad[1].S, bad[2].S); j0 := shared[1];
  Lidx := LowIndexSubgroupsFpGroup(G, maxindex);
  cnt := 0;
  for U in Lidx do
    mu := Index(G, U);
    if mu = 1 then continue; fi;
    rho := FactorCosetAction(G, U);
    Hs := [];
    for pc in bad do
      pos := Position(pc.S, j0);
      Append(Hs, List(pc.X, xw -> Image(rho, Image(hom, Wd(F, pc.v[pos])^-1 * Wd(F, xw) * Wd(F, pc.v[pos])))));
    od;
    fixH := Filtered([1..mu], x -> ForAll(Hs, g -> x^g = x));
    if Length(fixH) > 0 then cnt := cnt + 1; fi;
    Print("  mu=", mu, " |rho(H)| = ", Size(Group(Hs)), " |rho(G)| = ", Size(Image(rho)), " Fix(H) = ", fixH, "\n");
  od;
  Print("reps of degree <= ", maxindex, " in which H has a fixed point: ", cnt, "\n");
end;
