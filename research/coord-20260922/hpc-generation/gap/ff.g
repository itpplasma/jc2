# ff.g -- frame-free defect scan (FF(C), existential-generation/proof.md s.2) on the ZvK presentation G of TAG.g.
# Globals from TAG.g: F, g, G, EVTS (as words2gap.sage), ETYPE[i] in "node","uni","fold","multi" (engine
# classification: node = sigma_i^2 piece; uni = unibranch singular piece (one cycle, expsum > strands-1); fold =
# smooth unibranch; multi = multibranch non-node, outside the class).  For every transitive action rho (one per
# conjugacy class of subgroups of index 2..maxind, LowIndexSubgroupsFpGroup) with rho(m) != 1:
#   d = |Fix rho(g_1)|, S = sum over "uni" events of |supp rho(K)| - |supp rho(m)|, D = d - S, (*) = node rule.
# Local relations are validated (fold: equal; node: commute; A2: braid relation).  FLAG lines: (*) and D >= 1,
# with the images of all ORIGINAL generators g_1..g_n (for the independent replay in Python).
if not IsBound(FLAGMIN) then FLAGMIN := 1; fi;
GroupInfo := function()
  local iso, G2;
  iso := IsomorphismSimplifiedFpGroup(G); G2 := Range(iso);
  Print("GROUP ngens ", Length(GeneratorsOfGroup(G2)), " nrels ", Length(RelatorsOfFpGroup(G2)),
        " abinv ", AbelianInvariants(G2), "\n");
end;;
ScanFF := function(maxind)
  local iso, G2, gimg, subs, H, hom, mu, perms, img, M, w, d, ok, star, S, i, L, t, D, n, nstar, maxs, maxa, trip,
        nfail, nonab, t0;
  t0 := Runtime();
  iso := IsomorphismSimplifiedFpGroup(G); G2 := Range(iso);
  gimg := List(GeneratorsOfGroup(G), x -> Image(iso, x));
  subs := LowIndexSubgroupsFpGroup(G2, maxind);
  n := 0; nstar := 0; maxs := -infinity; maxa := -infinity; trip := []; nfail := 0; nonab := 0;
  for H in subs do
    mu := Index(G2, H);
    if mu = 1 then continue; fi;
    hom := FactorCosetAction(G2, H);
    perms := List(gimg, x -> Image(hom, x));
    M := perms[1]; w := NrMovedPoints(M); d := mu - w;
    if w = 0 then continue; fi;
    if not IsAbelian(Group(perms)) then nonab := nonab + 1; fi;
    ok := true; star := true; S := 0;
    for i in [1..Length(EVTS)] do
      t := ETYPE[i]; L := List(EVTS[i][3], x -> MappedWord(x, GeneratorsOfGroup(F), perms));
      if t = "fold" then ok := ok and ForAll(L, x -> x = L[1]);
      elif t = "node" then
        ok := ok and L[1]*L[2] = L[2]*L[1];
        star := star and Intersection(Supp([L[1]], mu), Supp([L[2]], mu)) = [];
      elif t = "uni" then
        if EVTS[i][2] = [EVTS[i][2][1], EVTS[i][2][1], EVTS[i][2][1]] then
          ok := ok and L[1]*L[2]*L[1] = L[2]*L[1]*L[2]; fi;
        S := S + Length(Supp(L, mu)) - w;
      fi;
    od;
    if not ok then nfail := nfail + 1; fi;
    n := n + 1; D := d - S;
    if D > maxa then maxa := D; fi;
    if star then
      nstar := nstar + 1; if D > maxs then maxs := D; fi;
      if not [mu, d, S] in trip then Add(trip, [mu, d, S]); fi;
      if D >= FLAGMIN then
        Print("FLAG mu ", mu, " d ", d, " S ", S, " D ", D, " ok ", ok, " perms ", List(perms, p -> ListPerm(p, mu)), "\n");
      fi;
    fi;
  od;
  Print("LEVEL ", maxind, " trans ", n, " nonabelian_images ", nonab, " fail ", nfail, " star ", nstar,
        " maxD_star ", maxs, " maxD_all ", maxa, " ms ", Runtime() - t0, "\n");
  Sort(trip);
  Print("TRIPLES ", trip{[1..Minimum(12, Length(trip))]}, "\n");
end;;
