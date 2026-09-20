# Exact T3 test for B_k covers via pi_1(Z_can): knot group P = <x,y | x^(k-1) = y^k>, mu_K = y^-1 x, lambda_K = x^(k-1) mu_K^-((k-1)k).
# Input: pfile defines perms pa.. (images of sigma_1..sigma_(k-1)); we use xperm = (product of all) * pa, yperm = product of all.
SizeScreen([4000,24]);; Read(pfile);;
gens := [pa, pb, pc];; if IsBound(pd) then Add(gens, pd); fi; if IsBound(pe) then Add(gens, pe); fi;
k := Length(gens) + 1;; rs := (k-1)*k;; yp := Product(gens);; xp := yp*pa;; Om := [1..LargestMovedPoint(Group(gens))];;
F := FreeGroup("x","y");; x := F.1;; y := F.2;; P := F / [ x^(k-1) * (y^k)^-1 ];; Xg := P.1;; Yg := P.2;;
Pg := Group(xp, yp);; rho := GroupHomomorphismByImages(P, Pg, [Xg, Yg], [xp, yp]);;
muK := Yg^-1*Xg;; lamK := Xg^(k-1) * muK^(-rs);; muKp := yp^-1*xp;; lamKp := xp^(k-1) * muKp^(-rs);;
mu := Length(Om);; if not IsTransitive(Pg, Om) then Print("knot group image not transitive\n"); fi;
H := PreImage(rho, Stabilizer(Pg, 1));; act := FactorCosetAction(P, H);; Pact := Image(act);;
# peripheral orbits of <muK, lamK> on cosets; check places at infinity is not needed here (assumed one-place: Theorem 6.1)
rels := [];;
for O in Orbits(Group(Image(act, muK), Image(act, lamK)), [1..mu]) do
  t := PreImagesRepresentative(act, RepresentativeAction(Pact, 1, O[1]));
  if O[1]^Image(act, muK) = O[1] then Add(rels, t * muK * t^-1);            # retained: lifted meridian
  else c := Order(RestrictedPerm(Image(act, lamK), O)); Add(rels, t * lamK^c * t^-1); fi;   # missing: lifted longitude
od;
iso := IsomorphismFpGroup(H);; Hfp := Range(iso);; Fh := FreeGroupOfFpGroup(Hfp);;
Q := Fh / Concatenation(RelatorsOfFpGroup(Hfp), List(rels, r -> UnderlyingElement(Image(iso, r))));;
ab := AbelianInvariants(Q);;
if Length(ab) > 0 then res := Concatenation("H_1(Z_can) = ", String(ab), " => not S^3");
else tab := CosetTableFromGensAndRels(FreeGeneratorsOfFpGroup(Q), RelatorsOfFpGroup(Q), [] : max := 2000000, silent := true);
  if tab = fail then res := "H_1 = 0, pi_1 UNDECIDED (2e6 cosets)"; elif Length(tab[1]) = 1 then res := "pi_1(Z_can) = 1 => Z_can = S^3 (T3 HOLDS)"; else res := Concatenation("pi_1(Z_can) finite of order ", String(Length(tab[1])), " => not S^3"); fi; fi;
Print(pfile, ": mu=", mu, " peripheral orbits=", Length(rels), " ", res, "\n");
