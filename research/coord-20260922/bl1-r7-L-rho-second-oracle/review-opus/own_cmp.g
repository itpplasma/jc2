Read("own.g");
cnt:=function(H,n) local L; L:=LowIndexSubgroupsFpGroup(H,n); return List([1..n],k->Number(L,U->Index(H,U)=k)); end;;
FB:=FreeGroup("a","b");; B3:=FB/[FB.1*FB.2*FB.1*FB.2^-1*FB.1^-1*FB.2^-1];;
Print("B3 ", cnt(B3,5), "\n");
Print("own C ", cnt(G_C,5), " ", RelatorsOfFpGroup(Range(IsomorphismSimplifiedFpGroup(G_C))), "\n");
for nm in ["L1","Lm1"] do
  H0:=EvalString(Concatenation("G_",nm)); lab:=EvalString(Concatenation("lab_",nm)); iso:=IsomorphismSimplifiedFpGroup(H0); H:=Range(iso); Print(nm," simplified ",RelatorsOfFpGroup(H),"\n");
  Print(nm, " ab ", AbelianInvariants(H), " counts<=5 ", cnt(H,5), "\n");
  # search for noncentral D meridian: transitive reps up to index 6
  L:=LowIndexSubgroupsFpGroup(H,5); nc:=0;
  for U in L do
    hom:=FactorCosetAction(H,U); im:=List(GeneratorsOfGroup(H0),g->Image(hom,Image(iso,g)));
    d:=im[Position(lab,1)];
    if ForAny(im, x->x*d<>d*x) then nc:=nc+1; fi;
  od;
  Print(nm, " classes<=5 ", Length(L), " with noncentral D-meridian image ", nc, "\n");
od;
QUIT;
