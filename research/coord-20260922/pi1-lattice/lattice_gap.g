# Method A (GAP Reidemeister-Schreier, no shared code with lattice_test.py):
# for every cover in covers.txt, H_1(Sigma), H_1(Sigma)/<K_O> for each peripheral
# orbit O at infinity (orbits of <m,h>, sorted by least point), H_1(Sigma)/<all K_O>,
# and for each cusp orbit (<s1,s2>-orbit of size >= 2) H_1(L_x) and the multiset of
# H_1(L_x)/<k> over the cusp-peripheral orbits k.  K_O = lift at o of h^f m^a0,
# f = least b > 0 with o^(h^b) in o^<m>, and o^(h^f m^a0) = o.
Quot := function(K, imgs, deg, mer, hw, extra)
  local hom, G, H, iso, P, rels, orb, g, o, f, a0, m, h, pts;
  hom := GroupHomomorphismByImages(K, SymmetricGroup(deg), GeneratorsOfGroup(K), imgs);
  G := Image(hom);  H := PreImage(hom, Stabilizer(G, 1));
  iso := IsomorphismFpGroup(H);  P := Range(iso);
  rels := ShallowCopy(RelatorsOfFpGroup(P));
  m := Image(hom, mer);  h := Image(hom, hw);
  for orb in Cycles(m, [1..deg]) do
    g := PreImagesRepresentative(hom, RepresentativeAction(G, 1, orb[1]));
    Add(rels, UnderlyingElement(Image(iso, g*mer^Length(orb)*g^-1)));
  od;
  for o in extra do
    pts := Orbit(Group(m), o);  f := 1;
    while not (o^(h^f) in pts) do f := f + 1; od;
    a0 := 0; while o^(h^f*m^a0) <> o do a0 := a0 + 1; od;
    g := PreImagesRepresentative(hom, RepresentativeAction(G, 1, o));
    Add(rels, UnderlyingElement(Image(iso, g*hw^f*mer^a0*g^-1)));
  od;
  return AbelianInvariants(FreeGroupOfFpGroup(P)/rels);
end;
F2 := FreeGroup("x","y");;
T34 := F2/[F2.1^3*F2.2^-4];;  Tref := F2/[F2.1^2*F2.2^-3];;
mer34 := T34.2^-1*T34.1;;  h34 := T34.2^4;;  merT := Tref.2^-1*Tref.1;;  hT := Tref.2^3;;
out := OutputTextFile("lattice_gap.out", false);;  SetPrintFormattingStatus(out, false);;
lines := SplitString(StringFile("covers.txt"), "\n");;
for L in lines do
  if L = "" then continue; fi;
  L := ReplacedString(ReplacedString(ReplacedString(L, "[", " "), "]", " "), ",", " ");
  t := Filtered(SplitString(L, " "), w -> w <> "");
  n := Int(t[1]); mu := Int(t[2]);
  v := List(t{[3..2+5*mu]}, Int);
  pr := List([0..4], k -> PermList(v{[k*mu+1..(k+1)*mu]}));
  PX := pr[1]; PY := pr[2]; s1 := pr[3]; s2 := pr[4];
  m := s1;  h := PY^4;
  per := List(Orbits(Group(m, h), [1..mu]), Minimum);  Sort(per);
  H1 := Quot(T34, [PX, PY], mu, mer34, h34, []);
  single := List(per, o -> Quot(T34, [PX, PY], mu, mer34, h34, [o]));
  gm := Quot(T34, [PX, PY], mu, mer34, h34, per);
  AppendTo(out, n, " H1Sigma=", H1, " single=", single, " genmax=", gm, "\n");
  for O in Orbits(Group(s1, s2), [1..mu]) do
    if Length(O) < 2 then continue; fi;
    a := Permutation(s1, O);  b := Permutation(s2, O);  d := Length(O);
    Q := [a*b*a, a*b];
    pc := List(Orbits(Group(a, (a*b)^3), [1..d]), Minimum);
    AppendTo(out, n, " cuspH1 ", Quot(Tref, Q, d, merT, hT, []), " knotquot ",
      SortedList(List(pc, o -> String(Quot(Tref, Q, d, merT, hT, [o])))), "\n");
  od;
od;
QUIT;
