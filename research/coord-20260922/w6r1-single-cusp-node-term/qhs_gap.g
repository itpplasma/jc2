# Extra local filter (not in w5r3 (a)-(h)): X is a rational homology manifold (A), so the link of
# the Z-point x, i.e. the connected d_x-fold cover of S^3 branched along the cusp knot with the
# given monodromy, must be a QHS. H_1 = H / <<lifts g x1^c g^-1>>, H = point stabiliser.
Read("oracle_gap_lib.g");
Link := function(name, p, q, n, e, r)
  local G, x1, H, hom, img, ct, T, iso, rels, g, c, done, orb, Q, F, res;
  G := KnotGroup(p, q); x1 := GeneratorsOfGroup(G)[1];
  for H in LowIndexSubgroupsFpGroup(G, n) do
    if Index(G, H) <> n then continue; fi;
    hom := FactorCosetAction(G, H); img := Image(hom, x1);
    ct := CycleLengths(img, [1..n]);
    if Number(ct, t -> t = e) <> r or ForAny(ct, t -> t <> 1 and t <> e) then continue; fi;
    if IsAbelian(Image(hom)) then continue; fi;
    T := RightTransversal(G, H); iso := IsomorphismFpGroup(H); rels := [];
    for g in T do
      c := First([1..e], k -> (g*x1^k*g^-1) in H);
      Add(rels, UnderlyingElement(Image(iso, g*x1^c*g^-1)));
    od;
    F := FreeGroupOfFpGroup(Range(iso));
    Q := F / Concatenation(RelatorsOfFpGroup(Range(iso)), List(rels, w -> MappedWord(w, FreeGeneratorsOfWholeGroup(Range(iso)), GeneratorsOfGroup(F))));
    Print("LINK ", name, " n=", n, " e=", e, " r=", r, " H1=", AbelianInvariants(Q), "\n");
  od;
end;
Link("A2=T(2,3)", 2, 3, 3, 2, 1); Link("A4=T(2,5)", 2, 5, 5, 3, 1);
Link("E6=T(3,4)", 3, 4, 3, 2, 1); Link("E6=T(3,4)", 3, 4, 4, 2, 1); Link("E6=T(3,4)", 3, 4, 6, 3, 1);
Link("E8=T(3,5)", 3, 5, 5, 3, 1); Link("E8=T(3,5)", 3, 5, 6, 3, 1);
QUIT;
