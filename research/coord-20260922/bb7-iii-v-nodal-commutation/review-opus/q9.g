# Reviewer replay of the mu<=9 checkpoint on Q (own pairs, own code): classes, K0, (*) at 3 nodes with K0.
Read("Q.g"); iso:=IsomorphismSimplifiedFpGroup(G);; H:=Range(iso);; L:=LowIndexSubgroupsFpGroup(H,9);;
n:=0;; k0:=0;; st:=0;;
for U in L do if Index(H,U)=1 then continue; fi; n:=n+1;
  hom:=FactorCosetAction(H,U);; im:=List(GeneratorsOfGroup(F),x->Image(hom,Image(iso,ElementOfFpGroup(FamilyObj(One(G)),x))));;
  mp:=w->MappedWord(w,GeneratorsOfGroup(F),im);;
  if not IsOne(im[1]) and not IsOne(im[3]) then k0:=k0+1;
    if ForAll(NP,p->Intersection(MovedPoints(mp(p[1])),MovedPoints(mp(p[2])))=[]) then st:=st+1; fi; fi; od;
Print("Q mu<=9: classes ",n," K0 ",k0," K0+(*) ",st,"\n"); QUIT;
