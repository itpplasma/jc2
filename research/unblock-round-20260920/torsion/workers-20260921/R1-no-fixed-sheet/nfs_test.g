# nfs_test.g : no-fixed-sheet test (BP21-02) on the actual complement group.
# Usage: gap -q; Read("nfs_test.g");; NFSTest("A6_data.g", maxindex, h);
# Model (R1-nofold 02-result section 1, blob 41b3549d): G = F_n/<g = g.beta_i>,
# X_i = local free factor of piece i, K_i^(j) = v_j^-1 X_i v_j contains g_j.
# For the bad piece (m=2, expsum=2h+1) and every transitive action rho of
# degree mu (= coset action on G/U, U of index mu) we compute
#   type(rho(g_j))         meridian cycle type; source-faithful requirement
#                          (Astra 04b870fa (5.1), k=1, N>=1): one e-cycle, mu=2e
#   nodeDisjoint           C/126 (L): the two node meridians have disjoint supports
#   foldEqual              consistency: the two fold meridians coincide in rho
#   nY(j') = |Fix rho(K^(j'))|  path-independent tube fixed count when the
#                          missing prime has residue degree one (02-result 2.2)
#   orbK                   orbit sizes of rho(K^(j'))
# Ledger requirement: nY = 1 (C/284 (4.2), k = 1).
n := 0;; rels := [];; braid_perm := [];; braid_conj := [];; pieces := [];;
Wd := function(F, tz) return AssocWordByLetterRep(FamilyObj(One(F)), tz); end;
NFSTest := function(file, maxindex, h)
  local F, G, hom, Lidx, U, mu, rho, images, ct, pc, bad, nodes, folds, ok, KJ, jp, pos, nY,
        orbK, survivors, allrows, nodeDisj, foldEq, gensK, supp, s1, s2, fixK, row, cnt, e, i, w;
  Read(file);
  F := FreeGroup(n);
  G := F / List(rels, r -> Wd(F, r));
  hom := GroupHomomorphismByImages(F, G, GeneratorsOfGroup(F), GeneratorsOfGroup(G));
  bad := Filtered(pieces, pc -> pc.m = 2 and pc.expsum = 2*h+1);
  nodes := Filtered(pieces, pc -> pc.m = 2 and pc.expsum = 2);
  folds := Filtered(pieces, pc -> pc.m = 2 and pc.expsum = 1);
  Print("file=", file, " n=", n, " braids=", Length(braid_perm), " pieces=", Length(pieces),
        " bad(A_", 2*h, ")=", Length(bad), " nodes=", Length(nodes), " folds=", Length(folds),
        " AbInv=", AbelianInvariants(G), "\n");
  Print("bad clusters: ", List(bad, pc -> pc.S), " node clusters: ", List(nodes, pc -> pc.S),
        " fold clusters: ", List(folds, pc -> pc.S), "\n");
  Lidx := LowIndexSubgroupsFpGroup(G, maxindex);
  Print("subgroup classes of index <= ", maxindex, ": ", Length(Lidx), "  by index ",
        Collected(List(Lidx, U -> Index(G, U))), "\n");
  survivors := []; allrows := [];
  for U in Lidx do
    mu := Index(G, U);
    if mu = 1 then continue; fi;
    rho := FactorCosetAction(G, U);
    images := List([1..n], j -> Image(rho, GeneratorsOfGroup(G)[j]));
    ct := CycleStructurePerm(images[1]);   # all meridians conjugate
    supp := mu - NrMovedPoints(images[1]);  # fixed points of the meridian
    # node disjointness (L)
    nodeDisj := true;
    for pc in nodes do
      gensK := List(pc.X, xw -> Image(rho, Image(hom, Wd(F, xw))));
      if Length(Intersection(MovedPoints(gensK[1]), MovedPoints(gensK[2]))) > 0 then nodeDisj := false; fi;
    od;
    foldEq := true;
    for pc in folds do
      gensK := List(pc.X, xw -> Image(rho, Image(hom, Wd(F, xw))));
      if gensK[1] <> gensK[2] then foldEq := false; fi;
    od;
    for pc in bad do
      for pos in [1..Length(pc.S)] do
        jp := pc.S[pos];
        KJ := Group(List(pc.X, xw -> Image(rho, Image(hom, Wd(F, pc.v[pos])^-1 * Wd(F, xw) * Wd(F, pc.v[pos])))));
        if not images[jp] in KJ then Print("  WARNING: g_j' not in K^(j')\n"); fi;
        fixK := Filtered([1..mu], x -> ForAll(GeneratorsOfGroup(KJ), g -> x^g = x));
        nY := Length(fixK);
        orbK := List(Orbits(KJ, [1..mu]), Length); Sort(orbK);
        row := rec(mu := mu, merid := ct, fixMerid := supp, nodeDisj := nodeDisj, foldEq := foldEq,
                   jp := jp, nY := nY, orbK := orbK, size := Size(Image(rho)));
        Add(allrows, row);
        Print("  mu=", mu, " |rho(G)|=", row.size, " merid=", ct, " Fix(merid)=", supp,
              " nodeDisj=", nodeDisj, " foldEq=", foldEq, " j'=", jp, " nY=", nY, " orbK=", orbK, "\n");
        # source-faithful filter for k=1, N>=1: mu = 2e even, meridian a single e-cycle with
        # mu/2 fixed points, node supports disjoint, nY = 1
        e := mu / 2;
        if IsInt(e) and supp = e and NrMovedPoints(images[1]) = e and Length(Orbits(Group(images[1]), MovedPoints(images[1]))) = 1
           and nodeDisj and nY = 1 then Add(survivors, row); fi;
      od;
    od;
  od;
  Print("SURVIVORS (mu=2e, meridian one e-cycle, node-disjoint, nY=1): ", Length(survivors), "\n");
  for row in survivors do Print("   ", row, "\n"); od;
  Print("MUTATION drop nY=1 (nY>=1 only): ",
        Length(Filtered(allrows, r -> IsInt(r.mu/2) and r.fixMerid = r.mu/2 and r.nodeDisj and r.nY >= 1)), "\n");
  Print("MUTATION drop node-disjointness: ",
        Length(Filtered(allrows, r -> IsInt(r.mu/2) and r.fixMerid = r.mu/2 and r.nY = 1)), "\n");
  Print("MUTATION drop meridian type (any transitive rep, nodeDisj, nY=1): ",
        Length(Filtered(allrows, r -> r.nodeDisj and r.nY = 1)), "\n");
  return rec(rows := allrows, survivors := survivors);
end;
