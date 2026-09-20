SizeScreen([4000, 24]);;
n := 3;; F := GF(7);; t := Z(7)^2;;
mats := [];; for i in [1..n] do M := IdentityMat(n, F); M[i][i] := -t; if i > 1 then M[i][i-1] := t; fi; if i < n then M[i][i+1] := One(F); fi; Add(mats, M); od;
pts := Filtered(Elements(F^n), v -> not IsZero(v));; perms := List(mats, M -> PermList(List(pts, v -> Position(pts, v * M))));;
a := perms[1];; b := perms[2];; c := perms[3];;
for pair in [ ["node <ac,b>", [a*c, b]], ["cusp1 <ab,c>", [a*b, c]], ["cusp2 <b^-1abc,b>", [b^-1*a*b*c, b]] ] do
  Print(pair[1], ": orbits ", Length(Orbits(Group(pair[2]), [1..Length(pts)])), " (fibre connected iff 1)\n");
od;
QUIT;
