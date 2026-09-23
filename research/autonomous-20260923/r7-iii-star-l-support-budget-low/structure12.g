Read("research/coord-20260922/bb6-r7-equal-kappa-strata/L_c1.g");
gens:=GeneratorsOfGroup(G);; iso:=IsomorphismSimplifiedFpGroup(G);; Hs:=Range(iso);;
Print("SIMPLIFIED ",Hs," RELS ",RelatorsOfFpGroup(Hs),"\n");
L:=LowIndexSubgroupsFpGroup(Hs,12);; counts:=[0,0,0];;
for U in L do
 mu:=Index(Hs,U); if mu<2 then continue;fi;
 counts[1]:=counts[1]+1;
 hom:=FactorCosetAction(Hs,U);; im:=List(gens,x->Image(hom,Image(iso,x)));;
 a:=im[strandC[1]];; b:=im[strandD[1]];;
 if a=() or b=() then continue;fi;
 counts[2]:=counts[2]+1;
 ok:=true;;
 for l in LOC do
  if l[1]=2 then
   g:=MappedWord(l[2],GeneratorsOfGroup(F),im);; h:=MappedWord(l[3],GeneratorsOfGroup(F),im);;
   if Intersection(MovedPoints(g),MovedPoints(h))<>[] then ok:=false;fi;
  fi;
 od;
 if ok then
  counts[3]:=counts[3]+1;
  H:=Group(im);; NC:=NormalClosure(H,Group(a));; ND:=NormalClosure(H,Group(b));;
  Print("SURVIVOR MU ",mu," SUPPORT ",Length(MovedPoints(a))+Length(MovedPoints(b))," ",im," ORDER ",Size(H)," COMMUTE ",ForAll(GeneratorsOfGroup(NC),g->ForAll(GeneratorsOfGroup(ND),h->g*h=h*g)),"\n");
 fi;
od;
Print("COUNTS ",counts,"\n");QUIT;
