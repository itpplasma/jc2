# Oracle 2 (GAP), written independently of pairs_py.py / links_py.py.
# (1) cusp-pair census: 4-cycles b with |supp a u supp b| in {5,6}, a=(1,2,3,4),
#     satisfying the T(2,n) braid relation (ab)^k a = b (ab)^k for some k>=1.
# (2) H_1 of the link (branched cover of T(2,n)) by Reidemeister-Schreier:
#     K = preimage of a point stabiliser, quotient by meridian powers, AbelianInvariants.
C4 := Filtered(AsList(ConjugacyClass(SymmetricGroup(8), (1,2,3,4))), x -> true);;
a := (1,2,3,4);;
Print("#4-cycles = ", Length(C4), "\n");
reps := [];;
for U in [5,6] do
  bs := Filtered(C4, b -> Size(Union(MovedPoints(a), MovedPoints(b))) = U);;
  tally := [];;
  for b in bs do
    o := Order(a*b);
    ks := Filtered([1..o], k -> (a*b)^k*a = b*(a*b)^k);
    if ks <> [] then
      key := [o, List(ks, k -> (2*k+1) mod (2*o)), Size(Group(a,b))];
      Add(tally, key);
      if not ForAny(reps, r -> r[1] = U and r[2] = o and r[4] = b) then
        Add(reps, [U, o, a, b]);
      fi;
    fi;
  od;
  Print("U=", U, " #b=", Length(bs), " #cusp b=", Length(tally), " keys=", Collected(tally), "\n");
od;
LinkH1 := function(pa, pb, n)
  local F, x, y, w1, w2, i, G, pts, hom, im, K, T, t, m, l, rels, iso, FK, Q;
  F := FreeGroup("x","y"); x := F.1; y := F.2; w1 := One(F); w2 := One(F);
  for i in [1..n] do
    if IsOddInt(i) then w1 := w1*x; w2 := w2*y; else w1 := w1*y; w2 := w2*x; fi;
  od;
  G := F/[w1*w2^-1];
  pts := Union(MovedPoints(pa), MovedPoints(pb));
  hom := GroupHomomorphismByImages(G, SymmetricGroup(pts), GeneratorsOfGroup(G), [pa, pb]);
  if hom = fail then return fail; fi;
  im := Image(hom);
  K := PreImage(hom, Stabilizer(im, pts[1]));
  T := RightTransversal(G, K); rels := [];
  for t in T do m := t*G.1*t^-1; l := 1; while not (m^l in K) do l := l+1; od; Add(rels, m^l); od;
  iso := IsomorphismFpGroup(K); FK := Range(iso);
  Q := FreeGroupOfFpGroup(FK) / Concatenation(RelatorsOfFpGroup(FK),
         List(rels, r -> UnderlyingElement(Image(iso, r))));
  return AbelianInvariants(Q);
end;;
# H_1 for every cusp pair b (not only one representative), several n per class
for U in [5,6] do
  for o in [3,5] do
    sel := Filtered(reps, r -> r[1] = U and r[2] = o);
    if sel = [] then continue; fi;
    for n in Filtered([3,5..35], n -> ForAny([1..o], k -> (2*k+1) mod (2*o) = n mod (2*o)
                       and (sel[1][3]*sel[1][4])^k*sel[1][3] = sel[1][4]*(sel[1][3]*sel[1][4])^k)) do
      res := Set(sel, r -> LinkH1(r[3], r[4], n));
      Print("U=", U, " ord(ab)=", o, " n=", n, " #pairs=", Length(sel), " H1 invariants: ", res, "\n");
    od;
  od;
od;
QUIT;
