Read("research/coord-20260922/bb6-r7-equal-kappa-strata/V_c1.g");;
iso:=IsomorphismSimplifiedFpGroup(G);; Hs:=Range(iso);;
Print("GENERATORS ",GeneratorsOfGroup(Hs),"\n");
Print("IMAGES ",List(GeneratorsOfGroup(G),x->Image(iso,x)),"\n");
for l in LOC do
 if l[1]=2 then
  Print("NODE ",List([l[2],l[3]],w->Image(iso,MappedWord(w,GeneratorsOfGroup(F),GeneratorsOfGroup(G)))),"\n");
 fi;
od;QUIT;
