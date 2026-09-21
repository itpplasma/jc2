# nofold_test.g : same-tube joint-generation tests for a no-fold curve (see 02-result.md).
n := 0;; rels := [];; braid_perm := [];; braid_conj := [];; pieces := [];;
# Usage: gap -q; Read("nofold_test.g");; NoFoldTest("NAME_data.g", maxindex, j0list);
# Model: G = F_n/<g = g.beta_i>; X_i local free factor; K_i^(j) = v_j^-1 X_i v_j;
# tube-whiskered images at bad piece i: c^-1 K_i^(j') c with c in Pi_{j'->j0} = c0*Gamma,
# Gamma = conjugator cocycle of Stab_M(j0) (= images of normal-tube loops, mod g_j0).
W := fail;
Wd := function(F, tz) return AssocWordByLetterRep(FamilyObj(One(F)), tz); end;
NoFoldTest := function(file, maxindex, j0list)
  local F, G, hom, bad, res, U, Om, rho, m, i, j, om, Wr, gensWr, perm, block, blk, stab, Gam,
        transv, trmap, j0, Ai, pc, jp, Kj, sig, K1, found, tuple, allgen, cnt, ntup, T, k, x,
        Hf, Kimgs, images, transitiveChoice, fullChoice, Lidx, li, report, isNode, rep, pos, u;
  Read(file);
  F := FreeGroup(n);
  G := F / List(rels, r -> Wd(F, r));
  hom := GroupHomomorphismByImages(F, G, GeneratorsOfGroup(F), GeneratorsOfGroup(G));
  isNode := pc -> (pc.m = 2 and pc.expsum = 2);
  bad := Filtered(pieces, pc -> not isNode(pc));
  Print("n=", n, " braids=", Length(braid_perm), " pieces=", Length(pieces), " bad=", Length(bad),
        " node=", Length(pieces) - Length(bad), " AbInv=", AbelianInvariants(G), "\n");
  Print("bad clusters S_i: ", List(bad, pc -> pc.S), "  types (m,expsum): ", List(bad, pc -> [pc.m, pc.expsum]), "\n");
  Lidx := LowIndexSubgroupsFpGroup(G, maxindex);
  Print("low-index subgroups up to ", maxindex, ": ", Length(Lidx), " with indices ",
        Collected(List(Lidx, U -> Index(G, U))), "\n");
  report := [];
  for U in Lidx do
    m := Index(G, U);
    if m = 1 then continue; fi;
    rho := FactorCosetAction(G, U);
    Om := [1..m];
    # images of meridians
    images := List([1..n], j -> Image(rho, GeneratorsOfGroup(G)[j]));
    # wreath-like group on [1..n] x Om : point (j,om) -> (j-1)*m + om
    gensWr := [];
    for i in [1..Length(braid_perm)] do
      perm := [];
      for j in [1..n] do
        u := Image(rho, Image(hom, Wd(F, braid_conj[i][j])));
        for om in Om do
          perm[(j-1)*m + om] := (braid_perm[i][j]-1)*m + om^u;
        od;
      od;
      Add(gensWr, PermList(perm));
    od;
    Wr := Group(gensWr);
    for j0 in j0list do
      block := [(j0-1)*m+1 .. j0*m];
      stab := Stabilizer(Wr, block, OnSets);
      Gam := Group(List(GeneratorsOfGroup(stab), g -> PermList(List(Om, om -> ((j0-1)*m+om)^g - (j0-1)*m))));
      # consistency: Gamma centralizes rho(g_j0)
      if not ForAll(GeneratorsOfGroup(Gam), g -> g*images[j0] = images[j0]*g) then
        Print("  WARNING: Gamma does not centralize g_j0 (index ", m, ")\n"); fi;
      # transversal maps j' -> j0 as permutations of Om
      trmap := [];
      for j in [1..n] do
        blk := [(j-1)*m+1 .. j*m];
        rep := RepresentativeAction(Wr, blk, block, OnSets);
        if rep = fail then trmap[j] := fail; else
          trmap[j] := PermList(List(Om, om -> ((j-1)*m+om)^rep - (j0-1)*m)); fi;
      od;
      # achievable images per bad piece
      Ai := [];
      for pc in bad do
        Kimgs := [];
        for pos in [1..Length(pc.S)] do
          jp := pc.S[pos];
          if trmap[jp] = fail then continue; fi;
          Kj := Group(List(pc.X, xw -> Image(rho, Image(hom, Wd(F, pc.v[pos])^-1 * Wd(F, xw) * Wd(F, pc.v[pos])))));
          if not images[jp] in Kj then Print("  WARNING: g_j' not in K^(j')\n"); fi;
          sig := trmap[jp];
          K1 := Kj^sig;
          if not images[j0] in K1 then Print("  WARNING: g_j0 not in transported K\n"); fi;
          for x in Elements(Gam) do
            T := K1^x;
            if not T in Kimgs then Add(Kimgs, T); fi;
          od;
        od;
        Add(Ai, Kimgs);
      od;
      # search over tuples
      ntup := Product(List(Ai, Length));
      transitiveChoice := false; fullChoice := false; cnt := 0;
      for tuple in Cartesian(Ai) do
        Hf := Subgroup(SymmetricGroup(m), Concatenation(List(tuple, GeneratorsOfGroup)));
        if IsTransitive(Hf, Om) then
          transitiveChoice := true; cnt := cnt + 1;
          if Size(Hf) = Size(Image(rho)) then fullChoice := true; fi;
        fi;
      od;
      Add(report, rec(index := m, j0 := j0, ImageSize := Size(Image(rho)), GammaSize := Size(Gam),
                      nchoices := List(Ai, Length), ntransitive := cnt, transitive := transitiveChoice, full := fullChoice));
      Print("  index ", m, " |rho(G)|=", Size(Image(rho)), " j0=", j0, " |Gamma|=", Size(Gam),
            " choices=", List(Ai, Length), " transitive tuples=", cnt, "/", ntup,
            " EXISTS-transitive=", transitiveChoice, " EXISTS-full=", fullChoice, "\n");
    od;
  od;
  return report;
end;
