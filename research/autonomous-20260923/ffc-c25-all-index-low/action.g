Read("research/coord-20260922/existential-generation/d_C25.g");;
iso:=IsomorphismSimplifiedFpGroup(G);; GG:=Range(iso);;
ss:=LowIndexSubgroupsFpGroup(GG,6);;
for H in ss do
 if Index(GG,H)=6 then
  h:=FactorCosetAction(GG,H);;
  Print(List(GeneratorsOfGroup(G),x->Image(h,Image(iso,x))),"\n");
 fi;
od;
