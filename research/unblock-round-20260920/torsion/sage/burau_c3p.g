SizeScreen([4000, 24]);;
Read("G_B4.g");; n := 3;; F := GF(7);; t := Z(7)^texp;;
mats := [];; for i in [1..n] do M := IdentityMat(n, F); M[i][i] := -t; if i > 1 then M[i][i-1] := t; fi; if i < n then M[i][i+1] := One(F); fi; Add(mats, M); od;
pts := Filtered(Elements(F^n), v -> not IsZero(v));; perms := List(mats, M -> PermList(List(pts, v -> Position(pts, v * M))));;
a := perms[1];; b := perms[2];; c := perms[3];; u := b*a^2*b;;
fix := Filtered([1..Length(pts)], s -> s^a = s);;
Gam := Group(a, c, u);;
orbs := Orbits(Gam, fix);;
Print("t=Z(7)^", texp, " mu=", Length(pts), " #Fix(a)=", Length(fix), " Gamma-orbits on Fix(a): sizes ", List(orbs, Length), "\n");
# for each orbit O as retained set: retained-only C4 via abelianization of H/N_ret
P := Group(perms);; rho := GroupHomomorphismByImages(G, P, GeneratorsOfGroup(G), perms);;
for O in orbs do
  H := PreImage(rho, Stabilizer(P, O[1]));; act := FactorCosetAction(G, H);; pm := Image(act, G.1);;
  # sheets of the coset action corresponding to O: those cosets Hg with O[1]^rho(g) in O
  fixc := Filtered([1..Length(pts)], s -> s^pm = s);;
  ret := Filtered(fixc, i -> O[1]^Image(rho, PreImagesRepresentative(act, RepresentativeAction(Image(act), 1, i))) in O);;
  lifts := List(ret, i -> PreImagesRepresentative(act, RepresentativeAction(Image(act), 1, i)));; lifts := List(lifts, x -> x*G.1*x^-1);;
  iso := IsomorphismFpGroup(H);; Hfp := Range(iso);; Fh := FreeGroupOfFpGroup(Hfp);;
  Q := Fh / Concatenation(RelatorsOfFpGroup(Hfp), List(lifts, l -> UnderlyingElement(Image(iso, l))));;
  Print("  retained orbit of size ", Length(O), ": #lifts ", Length(ret), " (H/N_ret)^ab = ", AbelianInvariants(Q), "\n");
od;
QUIT;
