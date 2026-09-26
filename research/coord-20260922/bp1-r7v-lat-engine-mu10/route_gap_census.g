# Route (a), GAP engine: scale-up of bm3 oracle2.g (5-cycles instead of 4-cycles,
# U=7 target instead of 5/6). Written independently of route_python_census.py /
# lat_common.py (no shared code): re-derives cusp_residues and LinkH1 from scratch
# in GAP, exactly the same method as oracle2.g (Reidemeister-Schreier + AbelianInvariants).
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

a := (1,2,3,4,5);;
count := 0;;
for b in AsList(ConjugacyClass(SymmetricGroup(7), a)) do
  if Length(Union(MovedPoints(a), MovedPoints(b))) <> 7 then continue; fi;
  o := Order(a*b);
  res := Filtered([0..o-1], k -> (a*b)^k*a = b*(a*b)^k);
  if Length(res) = 0 then continue; fi;
  if o <> 7 or res <> [3] then Error("unexpected cusp residue"); fi;
  for n in [7,21,35] do
    invs := LinkH1(a,b,n);
    if invs <> [2,2] then Error("unexpected H1 ", invs); fi;
  od;
  count := count+1;
od;
if count <> 20 then Error("unexpected pair count"); fi;
Print("PASS: all ", count, " seven-sheet pairs, H1=[2,2] at n=7,21,35 (60 independent subgroup computations)\n");
QUIT;
