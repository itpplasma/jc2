# pi_1 of the k=5 cusp link (A_5 local monodromy, T(2,n)), n=5,15: size / simplified presentation.
Pi1 := function(n)
  local F, a, b, w1, w2, i, G, hom, im, K, T, t, m, l, rels, iso, FK, Q, P;
  F := FreeGroup("a","b"); a := F.1; b := F.2; w1 := One(F); w2 := One(F);
  for i in [1..n] do
    if IsOddInt(i) then w1 := w1*a; w2 := w2*b; else w1 := w1*b; w2 := w2*a; fi;
  od;
  G := F/[w1*w2^-1];
  hom := GroupHomomorphismByImages(G, SymmetricGroup(5), GeneratorsOfGroup(G), [(1,2,3),(3,4,5)]);
  if hom = fail then hom := GroupHomomorphismByImages(G, SymmetricGroup(5), GeneratorsOfGroup(G), [(1,2,3),(3,5,4)]); fi;
  if hom = fail then return "no rep with b in {(3,4,5),(3,5,4)}"; fi;
  im := Image(hom); K := PreImage(hom, Stabilizer(im, 1));
  T := RightTransversal(G, K); rels := [];
  for t in T do m := t*G.1*t^-1; l := 1; while not (m^l in K) do l := l+1; od; Add(rels, m^l); od;
  iso := IsomorphismFpGroup(K); FK := Range(iso);
  Q := FreeGroupOfFpGroup(FK) / Concatenation(RelatorsOfFpGroup(FK), List(rels, r -> UnderlyingElement(Image(iso, r))));
  P := Range(IsomorphismSimplifiedFpGroup(Q));
  return [Size(im), Length(GeneratorsOfGroup(P)), List(RelatorsOfFpGroup(P), Length),
          AbelianInvariants(P), Size(P)];
end;
Print("n=5: ", Pi1(5), "\n");
QUIT;
