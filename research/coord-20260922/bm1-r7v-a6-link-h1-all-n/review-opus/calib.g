# Calibration of the same pipeline on known manifolds: orbifold order e, index N.
# e=2,N=2: double branched cover of T(2,n) = L(n,1), pi_1 = Z/n.
# e=2,N=3 with image S_3: dihedral 3-fold cover of T(2,n), 3|n: S^3 (trivial pi_1).
# e=3,N=3 with image Z/3: cyclic 3-fold cover = Brieskorn Sigma(2,3,n).
Cal := function(n, e, N)
  local F, a, b, k, P, mu, L, H, hom, im, fix, g, iso, Q, FQ, rels, Q2, out, p, orbs;
  k := (n-1)/2; F := FreeGroup("a","b"); a := F.1; b := F.2;
  P := F/[ (a*b)^k*a*((b*(a*b)^k))^-1, a^e ]; mu := P.1;
  L := Filtered(LowIndexSubgroupsFpGroup(P, N), H -> Index(P, H) = N);
  out := [];
  for H in L do
    hom := FactorCosetAction(P, H); im := Image(hom);
    iso := IsomorphismFpGroup(H); Q := Range(iso); FQ := FreeGroupOfFpGroup(Q);
    rels := ShallowCopy(RelatorsOfFpGroup(Q));
    for p in Filtered([1..N], p -> p^Image(hom, mu) = p) do
      g := PreImagesRepresentative(hom, RepresentativeAction(im, 1, p));
      Add(rels, UnderlyingElement(Image(iso, g*mu*g^-1)));
    od;
    Q2 := FQ / rels;
    Add(out, [StructureDescription(im), AbelianInvariants(Q2)]);
  od;
  return out;
end;
for n in [3,5,9,15] do
  Print("n=", n, " e2N2 ", Cal(n,2,2), "  e2N3 ", Cal(n,2,3), "  e3N3 ", Cal(n,3,3), "\n");
od;
QUIT;
