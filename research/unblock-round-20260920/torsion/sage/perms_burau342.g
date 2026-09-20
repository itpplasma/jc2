n := 3;; F := GF(7);; t := Z(7)^2;; mats := [];;
for i in [1..n] do M := IdentityMat(n, F); M[i][i] := -t; if i > 1 then M[i][i-1] := t; fi; if i < n then M[i][i+1] := One(F); fi; Add(mats, M); od;
pts := Filtered(Elements(F^n), v -> not IsZero(v));; perms := List(mats, M -> PermList(List(pts, v -> Position(pts, v * M))));;
pa := perms[1];; pb := perms[2];; pc := perms[3];;
