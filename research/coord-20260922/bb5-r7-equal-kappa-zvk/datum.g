# mu=6 E=1 datum probe (w7r1 s.4) on a computed union group G (vars F,G,mC,mD from fname).
# Filter transitive degree-6 reps: every C-meridian and D-meridian image is a transposition,
# C-images generate S_3 (local group at the cusp p0; G_C = B_3 is the p0 local group),
# rho(N_C), rho(N_D) do not commute. For each survivor, T1 with R = all fixed sheets
# (weakest T1 form): H/<< g m g^-1 in H >> must be trivial; report its abelian invariants
# and whether it is trivial.
Read(fname);
gG := GeneratorsOfGroup(G);
cC := List(mC, w -> MappedWord(w, GeneratorsOfGroup(F), gG));
cD := List(mD, w -> MappedWord(w, GeneratorsOfGroup(F), gG));
L := Filtered(LowIndexSubgroupsFpGroup(G, 6), H -> Index(G, H) = 6);
Print("file ", fname, " transitive deg-6 classes: ", Length(L), "\n");
surv := 0; n1 := 0; n2 := 0;
for H in L do
  hom := FactorCosetAction(G, H); im := Image(hom);
  iC := List(cC, x -> x^hom); iD := List(cD, x -> x^hom);
  if not ForAll(Concatenation(iC, iD), p -> CycleStructurePerm(p) = [1]) then continue; fi;
  n1 := n1 + 1;
  if Size(Group(iC)) <> 6 then continue; fi;
  n2 := n2 + 1;
  NC := NormalClosure(im, Group(iC)); ND := NormalClosure(im, Group(iD));
  if ForAll(GeneratorsOfGroup(NC), a -> ForAll(GeneratorsOfGroup(ND), b -> a*b = b*a)) then continue; fi;
  surv := surv + 1;
  # T1: H is the stabilizer of the coset H (point 1 under FactorCosetAction? use H itself).
  T := RightTransversal(G, H);
  rels := [];
  for g in T do for m in Concatenation(cC, cD) do
    c := g * m * g^-1;   # in H iff it fixes the base sheet
    if c in H then Add(rels, c); fi;
  od; od;
  iso := IsomorphismFpGroup(H);
  Hf := Image(iso);
  K := Hf / List(rels, r -> UnderlyingElement(r^iso));
  Ks := SimplifiedFpGroup(K);
  Print(" survivor ", surv, ": |im| ", Size(im), " C ", iC, " D ", iD,
        " fixedC-sheets ", 6 - NrMovedPoints(iC[1]), "; T1 quotient: ngens ",
        Length(GeneratorsOfGroup(Ks)), " abinv ", AbelianInvariants(Ks), "\n");
  if Length(GeneratorsOfGroup(Ks)) > 0 then Print("   rels ", RelatorsOfFpGroup(Ks), "\n"); fi;
od;
Print(" all-transposition reps: ", n1, "; with C-image S_3: ", n2, "; noncommuting survivors: ", surv, "\n");
