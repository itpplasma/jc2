# Oracle for the node local pairs: multiset over transitive classes (index<=N) of the sorted per-node data
# [ |supp a cap supp b|, sorted(|supp a|,|supp b|) ] at the three mutual nodes, for P6 and bb6's Sage presentations.
Stats:=function(fn,n) local iso,H,L,U,hom,im,res,l,g,h,row;
  Read(fn); iso:=IsomorphismSimplifiedFpGroup(G); H:=Range(iso);
  L:=LowIndexSubgroupsFpGroup(H,n); res:=[];
  for U in L do hom:=FactorCosetAction(H,U);
    im:=List(GeneratorsOfGroup(G),x->Image(hom,Image(iso,x))); row:=[];
    for l in LOC do if l[1]=2 and l[4]<>l[5] then
      g:=MappedWord(l[2],GeneratorsOfGroup(F),im); h:=MappedWord(l[3],GeneratorsOfGroup(F),im);
      Add(row,[Length(Intersection(MovedPoints(g),MovedPoints(h))),
               SortedList([Length(MovedPoints(g)),Length(MovedPoints(h))])]); fi; od;
    Add(res,[Index(H,U),SortedList(row)]); od;
  return Collected(res); end;;
s1:=Stats("P6_wrongpairs.g",7); s2:=Stats("../bb6-r7-equal-kappa-strata/V_c1.g",7);
s3:=Stats("../bb6-r7-equal-kappa-strata/V_c2.g",7);
Print("classes ", Sum(s1,x->x[2]), " distinct rows ", Length(s1), "\n");
Print("P6 = V_c1: ", s1=s2, "   P6 = V_c2: ", s1=s3, "\n");
QUIT;
