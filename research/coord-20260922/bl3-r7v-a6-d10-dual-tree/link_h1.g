# H_1 of the link of the normal germ (Y,z_w) over a (2,n) cusp of W, n=3 (A_2) and n=9 (A_8):
# the 4-fold branched cover of S^3 along T(2,n) with transitive A_4 monodromy by 3-cycles
# (local datum of Thm PIN (P2)). pi_1(link) = K / <<minimal powers of meridian conjugates in K>>,
# K = preimage of a point stabiliser. Exact (GAP).
LinkH1 := function(n)
  local F, a, b, w1, w2, i, G, S4, ga, gb, res, hom, im, K, T, t, m, l, x, rels, iso, FK, Q;
  F := FreeGroup("a","b"); a := F.1; b := F.2;
  w1 := One(F); w2 := One(F);
  for i in [1..n] do
    if IsOddInt(i) then w1 := w1*a; w2 := w2*b; else w1 := w1*b; w2 := w2*a; fi;
  od;
  G := F/[w1*w2^-1];
  S4 := SymmetricGroup(4); res := [];
  for ga in Filtered(S4, g -> Order(g) = 3) do
    for gb in Filtered(S4, g -> Order(g) = 3) do
      hom := GroupHomomorphismByImages(G, S4, GeneratorsOfGroup(G), [ga, gb]);
      if hom <> fail then
        im := Image(hom);
        if IsTransitive(im, [1..4]) then
          K := PreImage(hom, Stabilizer(im, 1));
          T := RightTransversal(G, K); rels := [];
          for t in T do
            m := t*G.1*t^-1; l := 1;
            while not (m^l in K) do l := l+1; od;
            Add(rels, m^l);
          od;
          iso := IsomorphismFpGroup(K); FK := Range(iso);
          Q := FreeGroupOfFpGroup(FK) / Concatenation(RelatorsOfFpGroup(FK), List(rels, r -> UnderlyingElement(Image(iso, r))));
          Add(res, [Size(im), AbelianInvariants(Q)]);
        fi;
      fi;
    od;
  od;
  return Set(res);
end;
Print("n=3 (A_2 cusp): ", LinkH1(3), "\n");
Print("n=9 (A_8 cusp): ", LinkH1(9), "\n");
Print("n=5 (control, no A_4 rep expected): ", LinkH1(5), "\n");
QUIT;
