# probe pi_1(dW_X) and pi_1(dW_Y) of the (4,6) a2=7 survivor: finite quotients / low index
CHI := -1; Read("knots.g"); reps := rec(); Read("surv_C23_7_c6.g");
R := reps.C23_7_7_4; k := knots.C23_7; G := k.G; mu := k.mu; idx := 7; e := 4; g := 5;
WordElt := function(G, w) local x, l; x := One(G); for l in w do x := x * GeneratorsOfGroup(G)[l[1]]^l[2]; od; return x; end;
PermOnCosets := function(T, idx, x) return PermList(List([1..idx], i -> PositionCanonical(T, T[i]*x))); end;
lam := WordElt(G, R.lam); images := R.images[1];
hom := GroupHomomorphismByImagesNC(G, SymmetricGroup(idx), GeneratorsOfGroup(G), images);
H := PreImage(hom, Stabilizer(Image(hom), 1)); T := RightTransversal(G, H);
pmT := PermOnCosets(T, idx, mu); MT := MovedPoints(pmT);
relY := []; relX := [];
for i in [1..idx] do
  if i in MT then Add(relY, T[i]*mu^e*T[i]^-1); Add(relX, T[i]*lam*mu^(2*g*CHI)*T[i]^-1);
  else Add(relY, T[i]*mu*T[i]^-1); Add(relX, T[i]*mu*T[i]^-1); fi;
od;
isoH := IsomorphismFpGroup(H); FH := Range(isoH); FR := FreeGroupOfFpGroup(FH);
QY := FR / Concatenation(RelatorsOfFpGroup(FH), List(relY, r -> UnderlyingElement(Image(isoH, r))));
QX := FR / Concatenation(RelatorsOfFpGroup(FH), List(relX, r -> UnderlyingElement(Image(isoH, r))));
for pair in [["dW_X (cap filling)", QX], ["dW_Y (m_M filling) = S^3_n(K_cap)", QY]] do
  Q := Range(IsomorphismSimplifiedFpGroup(pair[2]));
  Print("== ", pair[1], ": ", Length(GeneratorsOfGroup(Q)), " gens, ", Length(RelatorsOfFpGroup(Q)), " rels, abelian inv ", AbelianInvariants(Q), "\n");
  for grp in [ [ "A5", AlternatingGroup(5) ], [ "PSL(2,7)", PSL(2,7) ], [ "PSL(2,11)", PSL(2,11) ], [ "PSL(2,13)", PSL(2,13) ], ["SL(2,5)", SL(2,5)] ] do
    Print("   epimorphisms onto ", grp[1], ": ", Length(GQuotients(Q, grp[2])), "\n");
  od;
  P := PresentationFpGroup(Q); TzOptions(P).printLevel := 0; TzGoGo(P); TzGoGo(P);
  Q2 := FpGroupPresentation(P); Print("   after TzGoGo: ", Length(GeneratorsOfGroup(Q2)), " gens, ", Length(RelatorsOfFpGroup(Q2)), " rels\n");
  Q := Q2;
  ct := CosetTableFromGensAndRels(FreeGeneratorsOfFpGroup(Q), RelatorsOfFpGroup(Q), [] : max := 30000000, silent := true);
  if ct = fail then Print("   coset enumeration (20M): undecided\n"); else Print("   |group| = ", Length(ct[1]), "\n"); fi;
od;
QUIT;
