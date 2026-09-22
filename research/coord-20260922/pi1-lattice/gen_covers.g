# Writes covers.txt: one line per transitive B_4-action with a fixed sheet of s1,
#   n mu [X] [Y] [s1] [s2] [s3]      (X = s1 s2 s3 s1, Y = s1 s2 s3; GAP right actions)
# (a) all LowIndexSubgroups of index <= 13 (expected 118, note 19),
# (b) the reduced Burau action over GF(7), t = Z(7)^2, on nonzero vectors (degree 342).
FB := FreeGroup("s1","s2","s3");;  a := FB.1;; b := FB.2;; c := FB.3;;
B4 := FB/[a*c*a^-1*c^-1, a*b*a*(b*a*b)^-1, b*c*b*(c*b*c)^-1];;
out := OutputTextFile("covers.txt", false);;  SetPrintFormattingStatus(out, false);;
n := 0;;
Emit := function(s, mu, tag)
  local PX, PY;
  PX := s[1]*s[2]*s[3]*s[1];  PY := s[1]*s[2]*s[3];
  n := n + 1;
  AppendTo(out, n, " ", mu, " ", ListPerm(PX, mu), " ", ListPerm(PY, mu), " ",
    ListPerm(s[1], mu), " ", ListPerm(s[2], mu), " ", ListPerm(s[3], mu), " ", tag, "\n");
end;;
for U in LowIndexSubgroupsFpGroup(B4, 13) do
  mu := Index(B4, U);
  if mu < 2 then continue; fi;
  hom := FactorCosetAction(B4, U);
  s := List(GeneratorsOfGroup(B4), g -> Image(hom, g));
  if ForAll([1..mu], i -> i^s[1] <> i) then continue; fi;
  Emit(s, mu, "lowindex");
od;
F := GF(7);; t := Z(7)^2;; mats := [];;
for i in [1..3] do M := IdentityMat(3, F); M[i][i] := -t;
  if i > 1 then M[i][i-1] := t; fi; if i < 3 then M[i][i+1] := One(F); fi; Add(mats, M); od;
pts := Filtered(Elements(F^3), v -> not IsZero(v));;
perms := List(mats, M -> PermList(List(pts, v -> Position(pts, v * M))));;
for orb in Orbits(Group(perms), [1..Length(pts)]) do
  fixed := Filtered(orb, x -> x^perms[1] = x);
  if Length(fixed) = 0 or Length(fixed) = Length(orb) then continue; fi;
  loc := List(perms, p -> PermList(List(orb, x -> Position(orb, x^p))));
  Emit(loc, Length(orb), "burau7");
od;
Print("covers written: ", n, "\n");
QUIT;
