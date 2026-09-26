# Reviewer QHS check via the Seifert presentation <u,v | u^p = v^q>, meridian m = u^a v^b
# (a q + b p = 1), instead of the braid-closure presentation of qhs_gap.g.
# Branched cover of S^3 along the knot for a transitive action: H_1 of
# Stab / << g m^c g^-1 : c minimal with g m^c g^-1 in Stab >>.
Q := function(name, p, q, a, b, n, e)
  local F, G, u, v, m, H, T, hom, ct, iso, rels, g, c, P;
  F := FreeGroup("u", "v"); G := F / [F.1^p * F.2^-q];
  u := G.1; v := G.2; m := u^a * v^b;
  for H in LowIndexSubgroupsFpGroup(G, n) do
    if Index(G, H) <> n then continue; fi;
    hom := FactorCosetAction(G, H);
    ct := CycleLengths(Image(hom, m), [1..n]);
    if Maximum(ct) <> e or ForAny(ct, t -> t <> 1 and t <> e) then continue; fi;
    if IsAbelian(Image(hom)) then continue; fi;
    iso := IsomorphismFpGroupByGenerators(H, GeneratorsOfGroup(H));
    rels := [];
    for g in RightTransversal(G, H) do
      c := First([1..e], k -> g*m^k*g^-1 in H);
      Add(rels, g*m^c*g^-1);
    od;
    P := Range(iso) / List(rels, r -> Image(iso, r));
    Print("QHS ", name, " n=", n, " e=", e, " type=", Collected(ct), " H1=", AbelianInvariants(P), "\n");
  od;
end;
Q("A2", 2, 3, -1, 1, 3, 2); Q("A4", 2, 5, 1, -2, 5, 3);
Q("E6", 3, 4, 1, -1, 3, 2); Q("E6", 3, 4, 1, -1, 4, 2); Q("E6", 3, 4, 1, -1, 6, 3);
Q("E8", 3, 5, -1, 2, 5, 3); Q("E8", 3, 5, -1, 2, 6, 3);
QUIT;
