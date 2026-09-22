# Checkpoint 0 (Method A, GAP). Topological falsifier for the pi_1 route.
# For a plane curve S with complement group G (Zariski-van Kampen presentation
# from Sage/sirocco, see cp0_groups.sage) enumerate all transitive
# rho: G -> S_mu (as index-mu subgroups up to conjugacy) and test
#  K1: every component meridian fixes a sheet (a retained sheet can exist);
#  T1: H / << lifted meridians at ALL fixed sheets >> is trivial, where
#      H = rho^-1(Stab(1)).  Filling all fixed sheets is the maximal retained
#      set, so failure here is failure for every retained set R.
# Output: cp0_gap.out, one line per rho.
FilledQuotient := function(G, hom, mers, mu)
  local P, H, iso, rels, m, i, g, Im;
  Im := Image(hom);
  H := PreImage(hom, Stabilizer(Im, 1));
  iso := IsomorphismFpGroup(H);  P := Range(iso);
  rels := ShallowCopy(RelatorsOfFpGroup(P));
  for m in mers do
    for i in Filtered([1..mu], j -> j^Image(hom, m) = j) do
      g := PreImagesRepresentative(hom, RepresentativeAction(Im, 1, i));
      Add(rels, UnderlyingElement(Image(iso, g*m*g^-1)));
    od;
  od;
  return FreeGroupOfFpGroup(P) / rels;
end;
Run := function(name, G, comps, mumax, out)
  local U, mu, hom, s, types, K1, Q, ab, sz, all;
  for U in LowIndexSubgroupsFpGroup(G, mumax) do
    mu := Index(G, U);
    if mu < 2 then continue; fi;
    hom := FactorCosetAction(G, U);
    types := List(comps, c -> List(c, m ->
       SortedList(List(Cycles(Image(hom, m), [1..mu]), Length))));
    K1 := ForAll(comps, c -> ForAll(c, m ->
       ForAny([1..mu], i -> i^Image(hom, m) = i)));
    if K1 then
      all := Concatenation(comps);
      Q := FilledQuotient(G, hom, all, mu);
      ab := AbelianInvariants(Q);
      if ab = [] then sz := Size(Q); else sz := "infinite-or-nontrivial"; fi;
    else ab := "-"; sz := "-"; fi;
    AppendTo(out, name, " mu=", mu, " types=", types, " K1=", K1,
             " H1(filled)=", ab, " size(filled pi1)=", sz, "\n");
  od;
end;
out := OutputTextFile("cp0_gap.out", false);; SetPrintFormattingStatus(out, false);;
# cusp y^2 = x^3: G = B_3, both generators meridians of the one component
F := FreeGroup("x0","x1");;
Gc := F/[F.2*F.1*F.2*F.1^-1*F.2^-1*F.1^-1];;
g := GeneratorsOfGroup(Gc);;
Run("cusp", Gc, [[g[1], g[2]]], 8, out);
# pair {y^2 = x^3} u {x^2 = y^3}; component 0 meridians x0, x3; component 1: x1, x2
F4 := FreeGroup("x0","x1","x2","x3");; a := GeneratorsOfGroup(F4);;
rel := [a[3]^-1*a[1]*a[3]*a[1]^-1, a[4]^-1*a[2]*a[4]*a[2]^-1,
        a[2]*a[1]*a[2]^-1*a[1]^-1, a[4]*a[3]*a[4]^-1*a[3]^-1,
        a[1]^-1*a[4]^-1*a[1]^-1*a[4]*a[1]*a[4],
        a[2]^-1*a[3]*a[2]*a[3]*a[2]^-1*a[3]^-1];;
Gp := F4/rel;;  h := GeneratorsOfGroup(Gp);;
AppendTo(out, "pair abelianization ", AbelianInvariants(Gp), "\n");
Run("pair", Gp, [[h[1], h[4]], [h[2], h[3]]], 7, out);
QUIT;
