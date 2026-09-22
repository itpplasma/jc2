# Method A (GAP, Reidemeister-Schreier): H_1 of the branched cover Sigma of
# S^3 along a link, from a transitive permutation representation of the
# link group and one meridian word per link component.
# Sigma = unbranched cover with a disc glued along each lifted meridian cycle.
BranchedH1 := function(K, imgs, deg, mers)
  local hom, G, H, iso, P, rels, m, orb, g, Q;
  hom := GroupHomomorphismByImages(K, SymmetricGroup(deg),
                                   GeneratorsOfGroup(K), imgs);
  if hom = fail then return fail; fi;
  G := Image(hom);
  if not IsTransitive(G, [1..deg]) then return fail; fi;
  H := PreImage(hom, Stabilizer(G, 1));
  iso := IsomorphismFpGroup(H);  P := Range(iso);
  rels := ShallowCopy(RelatorsOfFpGroup(P));
  for m in mers do
    for orb in Cycles(Image(hom, m), [1..deg]) do
      g := PreImagesRepresentative(hom, RepresentativeAction(G, 1, orb[1]));
      Add(rels, UnderlyingElement(Image(iso, g*m^Length(orb)*g^-1)));
    od;
  od;
  Q := FreeGroupOfFpGroup(P) / rels;
  return AbelianInvariants(Q);
end;
F2 := FreeGroup("x","y");;  x := F2.1;;  y := F2.2;;
out := OutputTextFile("full_end_gap.out", false);;
SetPrintFormattingStatus(out, false);;
# ---- controls with classical answers ----
Hopf := F2/[Comm(x,y)];;  Unl := F2;;  Tref := F2/[x^2*y^-3];;
AppendTo(out, "ctrl hopf2 ", BranchedH1(Hopf, [(1,2),(1,2)], 2,
         GeneratorsOfGroup(Hopf)), "\n");
AppendTo(out, "ctrl unlink2 ", BranchedH1(Unl, [(1,2),(1,2)], 2,
         GeneratorsOfGroup(Unl)), "\n");
# trefoil = T(2,3), group B_3: x = s1 s2 s1, y = s1 s2, meridian y^-1 x = s1
for s in [[(1,2),(1,2)], [(1,2),(2,3)]] do
  AppendTo(out, "ctrl trefoil", Length(MovedPoints(Group(s))), " ",
    BranchedH1(Tref, [s[1]*s[2]*s[1], s[1]*s[2]],
               Length(MovedPoints(Group(s))),
               [GeneratorsOfGroup(Tref)[2]^-1*GeneratorsOfGroup(Tref)[1]]), "\n");
od;
# ---- B_4 family, link at infinity T(3,4) ----
FB := FreeGroup("s1","s2","s3");;  a := FB.1;; b := FB.2;; c := FB.3;;
B4 := FB/[a*c*a^-1*c^-1, a*b*a*(b*a*b)^-1, b*c*b*(c*b*c)^-1];;
T34 := F2/[x^3*y^-4];;  merT := GeneratorsOfGroup(T34)[2]^-1*GeneratorsOfGroup(T34)[1];;
maxidx := 10;;
subs := LowIndexSubgroupsFpGroup(B4, maxidx);;
perms := OutputTextFile("full_end_perms.txt", false);;
SetPrintFormattingStatus(perms, false);;
n := 0;;
for U in subs do
  mu := Index(B4, U);
  if mu < 2 then continue; fi;
  hom := FactorCosetAction(B4, U);
  s := List(GeneratorsOfGroup(B4), g -> Image(hom, g));
  if Length(Filtered([1..mu], i -> i^s[1] = i)) = 0 then continue; fi;
  n := n + 1;
  PX := s[1]*s[2]*s[3]*s[1];  PY := s[1]*s[2]*s[3];
  inv := BranchedH1(T34, [PX, PY], mu, [merT]);
  AppendTo(out, "B4 ", n, " mu=", mu, " s1type=",
     SortedList(List(Cycles(s[1], [1..mu]), Length)), " H1=", inv, "\n");
  AppendTo(perms, n, " ", mu, " ", ListPerm(PX, mu), " ", ListPerm(PY, mu), " ",
    ListPerm(s[1], mu), " ", ListPerm(s[2], mu), " ", ListPerm(s[3], mu), "\n");
od;
AppendTo(out, "B4 covers with a fixed sheet, index <= ", maxidx, ": ", n, "\n");
QUIT;
