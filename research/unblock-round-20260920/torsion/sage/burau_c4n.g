SizeScreen([4000, 24]);;
Read(Concatenation("G_", name, ".g"));; k := Length(GeneratorsOfGroup(G)) + 1;; n := k - 1;; F := GF(p);; t := Z(p)^texp;;
mats := [];; for i in [1..n] do M := IdentityMat(n, F); M[i][i] := -t; if i > 1 then M[i][i-1] := t; fi; if i < n then M[i][i+1] := One(F); fi; Add(mats, M); od;
pts := Filtered(Elements(F^n), v -> not IsZero(v));; perms := List(mats, M -> PermList(List(pts, v -> Position(pts, v * M))));;
P := Group(perms);; rho := GroupHomomorphismByImages(G, P, GeneratorsOfGroup(G), perms);;
for orb in Orbits(P, [1..Length(pts)]) do
  fixed := Filtered(orb, s -> s^perms[1] = s);; if Length(fixed) = 0 or Length(fixed) = Length(orb) then continue; fi;
  mu := Length(orb);; H := PreImage(rho, Stabilizer(P, fixed[1]));;
  act := FactorCosetAction(G, H);; pm := Image(act, G.1);; fix := Filtered([1..mu], s -> s^pm = s);;
  lifts := List(fix, i -> PreImagesRepresentative(act, RepresentativeAction(Image(act), 1, i)));; lifts := List(lifts, x -> x * G.1 * x^-1);;
  iso := IsomorphismFpGroup(H);; Hfp := Range(iso);; Fh := FreeGroupOfFpGroup(Hfp);;
  Q := Fh / Concatenation(RelatorsOfFpGroup(Hfp), List(lifts, l -> UnderlyingElement(Image(iso, l))));;
  tab := CosetTableFromGensAndRels(FreeGeneratorsOfFpGroup(Q), RelatorsOfFpGroup(Q), [] : max := 3000000, silent := true);;
  if tab = fail then res := "UNDECIDED (3e6 cosets)"; else res := Concatenation("|H/N_half| = ", String(Length(tab[1]))); fi;
  Print(name, " p=", p, " t=Z(p)^", texp, " mu=", mu, " (H/N_half)^ab=", AbelianInvariants(Q), " ", res, "\n");
od;
QUIT;
