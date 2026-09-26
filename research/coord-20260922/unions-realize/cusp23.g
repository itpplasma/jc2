# (2,3) survivor, zero excess: at a cusp of a component whose meridian has an m-cycle, the local
# orbit is exactly that m-cycle (d_x = m).  Enumerate transitive trefoil-group actions on m points
# with meridian an m-cycle; report unibranch (peripheral <a,(ab)^3> transitive) and H_1 of the link
# of the branched cover (point stabilizer modulo lifts of meridian powers).
f := FreeGroup("a","b");; T := f/[f.1*f.2*f.1*(f.2*f.1*f.2)^-1];; a := T.1;; b := T.2;;
for m in [2,3,6] do
  A := CycleFromList([1..m]);; S := SymmetricGroup(m);;
  Bs := Filtered(AsList(ConjugacyClass(S, A)), x -> A*x*A = x*A*x);;
  for B in Bs do
    hom := GroupHomomorphismByImages(T, S, [a,b], [A,B]);;
    H := PreImage(hom, Stabilizer(Image(hom), 1));;
    iso := IsomorphismFpGroup(H);; Hp := Range(iso);;
    # lifts of meridian at each cycle: conjugates g a^m g^-1 lying in H, g over coset reps
    reps := List(RightTransversal(T, H), g -> g);;
    lifts := Filtered(List(reps, g -> g^-1*a^m*g), w -> w in H);;
    Q := FreeGroupOfFpGroup(Hp) / Concatenation(RelatorsOfFpGroup(Hp), List(lifts, w -> UnderlyingElement(Image(iso, w))));;
    per := Length(Orbits(Group(A, Image(hom, (a*b)^3)), [1..m]));;
    Print("m=", m, " b=", B, " cyclic=", A=B, " peripheral orbits=", per, " H1(L_x)=", AbelianInvariants(Q), "\n");
  od;
od;
QUIT;
