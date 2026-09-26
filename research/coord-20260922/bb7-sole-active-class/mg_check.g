# bb7 oracle for Lemma MG: brute force over r-tuples (r=2,3) of conjugates of sigma in S_mu
# (first entry fixed = sigma, WLOG by conjugation). For every tuple generating a TRANSITIVE group,
# test r*ind(sigma) >= mu-1 (ind = mu - #orbits incl. fixed pts). Also list cycle types with a
# transitive tuple and 2 <= s <= mu/2 (the HS/collision window).
MU := [0,7,6];; tuples := 0;;
for r in [2,3] do
 for mu in [2..MU[r]] do
  S := SymmetricGroup(mu);
  for cc in ConjugacyClasses(S) do
    sig := Representative(cc);
    s := NrMovedPoints(sig);
    if s = 0 or s = mu then continue; fi;       # need a fixed sheet (retained point)
    ind := mu - Length(Orbits(Group(sig), [1..mu]));
    L := AsList(cc); viol := 0; trans := 0;
    if r = 2 then tuples := List(L, b -> [sig,b]);
    else tuples := Concatenation(List(L, b -> List(L, c -> [sig,b,c]))); fi;
    for t in tuples do
      if Length(OrbitsDomain(Group(t), [1..mu])) = 1 then
        trans := trans + 1;
        if r*ind < mu-1 then viol := viol + 1; fi;
      fi;
    od;
    if viol > 0 then Print("VIOLATION r=",r," mu=",mu," ",CycleLengths(sig,[1..mu]),"\n"); fi;
    if trans > 0 and 2*s <= mu then
      Print("window r=",r," mu=",mu," type=",Collected(CycleLengths(sig,[1..mu]))," transitive tuples=",trans,"\n");
    fi;
  od;
 od;
od;
Print("done\n");
QUIT;
