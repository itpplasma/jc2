# Reduced Burau representation of B_k over GF(p) at t = a generator; permutation action on projective points.
# For each orbit with a sigma_1-fixed point and a non-fixed point: H = stabilizer, record pi(H), b_1(X_H).
SizeScreen([4000, 24]);;
Read(Concatenation("G_", name, ".g"));; k := Length(GeneratorsOfGroup(G)) + 1;;
Sk := SymmetricGroup(k);; pi := GroupHomomorphismByImages(G, Sk, GeneratorsOfGroup(G), List([1..k-1], i -> (i, i+1)));;
F := GF(p);; n := k - 1;;
for t in Filtered(Elements(F), x -> not IsZero(x) and not IsOne(x)) do
  mats := [];;
  for i in [1..n] do
    M := IdentityMat(n, F);
    M[i][i] := -t;
    if i > 1 then M[i][i-1] := t; fi;
    if i < n then M[i][i+1] := One(F); fi;
    Add(mats, M);
  od;
  # verify braid relations
  ok := ForAll([1..n-1], i -> mats[i]*mats[i+1]*mats[i] = mats[i+1]*mats[i]*mats[i+1]) and ForAll(Combinations([1..n], 2), c -> c[2]-c[1] < 2 or mats[c[1]]*mats[c[2]] = mats[c[2]]*mats[c[1]]);
  if not ok then Print("t=", t, ": not a representation with this convention\n"); continue; fi;
  pts := Filtered(Elements(F^n), v -> not IsZero(v));;
  perms := List(mats, M -> PermList(List(pts, v -> Position(pts, v * M))));;
  P := Group(perms);;
  rho := GroupHomomorphismByImages(G, P, GeneratorsOfGroup(G), perms);;
  for orb in Orbits(P, [1..Length(pts)]) do
    fixed := Filtered(orb, s -> s^perms[1] = s);;
    if Length(fixed) = 0 or Length(fixed) = Length(orb) then continue; fi;
    mu := Length(orb);;
    H := PreImage(rho, Stabilizer(P, fixed[1]));;
    piH := Image(pi, H);;
    act := FactorCosetAction(G, H);; pm := Image(act, G.1);; fix := Filtered([1..mu], s -> s^pm = s);;
    lifts := List(fix, i -> PreImagesRepresentative(act, RepresentativeAction(Image(act), 1, i)));; lifts := List(lifts, x -> x * G.1 * x^-1);;
    iso := IsomorphismFpGroup(H);; Hfp := Range(iso);; Fh := FreeGroupOfFpGroup(Hfp);;
    Q := Fh / Concatenation(RelatorsOfFpGroup(Hfp), List(lifts, l -> UnderlyingElement(Image(iso, l))));;
    abq := AbelianInvariants(Q);;
    Print(name, " p=", p, " t=", t, " mu=", mu, " cyc(s1)=", CycleStructurePerm(pm), " #fix=", Length(fix), " |pi(H)|=", Size(piH), " pi(H)=S_k:", Size(piH) = Factorial(k), " H^ab=", AbelianInvariants(H), " (H/N_half)^ab=", abq, " b1(X_H)=", Number(abq, x -> x = 0), "\n");
  od;
od;
QUIT;
