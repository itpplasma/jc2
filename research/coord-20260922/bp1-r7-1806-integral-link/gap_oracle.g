# Independent integral oracle: Reidemeister-Schreier, actual meridian fillings,
# then AbelianInvariants. This does not use the Python cellular chain matrix.
LinkH1 := function(pa, pb, n)
  local F, x, y, w1, w2, i, G, pts, hom, im, K, T, t, m, l, rels,
        iso, FK, Q;
  F := FreeGroup("x", "y"); x := F.1; y := F.2;
  w1 := One(F); w2 := One(F);
  for i in [1..n] do
    if IsOddInt(i) then w1 := w1*x; w2 := w2*y;
    else w1 := w1*y; w2 := w2*x; fi;
  od;
  G := F/[w1*w2^-1];
  pts := Union(MovedPoints(pa), MovedPoints(pb));
  hom := GroupHomomorphismByImages(G, SymmetricGroup(pts),
                                    GeneratorsOfGroup(G), [pa, pb]);
  if hom = fail then Error("pair does not define the knot-group action"); fi;
  im := Image(hom);
  K := PreImage(hom, Stabilizer(im, pts[1]));
  T := RightTransversal(G, K); rels := [];
  # One actual a-cycle meridian power for every sheet/cycle occurrence.
  for t in T do
    m := t*G.1*t^-1; l := 1;
    while not (m^l in K) do l := l+1; od;
    Add(rels, m^l);
  od;
  iso := IsomorphismFpGroup(K); FK := Range(iso);
  Q := FreeGroupOfFpGroup(FK) /
       Concatenation(RelatorsOfFpGroup(FK),
         List(rels, r -> UnderlyingElement(Image(iso, r))));
  return AbelianInvariants(Q);
end;;

a := (1,2,3)(4,5);;
count := 0;;
for b in AsList(ConjugacyClass(SymmetricGroup(7), a)) do
  if Length(Union(MovedPoints(a), MovedPoints(b))) <> 7 then continue; fi;
  c := a*b;
  if Order(c) <> 7 or c^3*a <> b*c^3 then continue; fi;
  count := count+1;
  for n in [7,21,35] do
    invs := LinkH1(a, b, n);
    if invs <> [] then Error("nontrivial link H1: ", invs); fi;
  od;
od;
if count <> 36 then Error("unexpected compatible pair count: ", count); fi;
Print("PASS: independent Schreier oracle; 36 compatible [3,2,1,1] pairs; ");
Print("H1=0 at n=7,21,35 for every pair\n");
QUIT;
