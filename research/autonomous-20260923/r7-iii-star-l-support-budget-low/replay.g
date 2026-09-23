Read("research/coord-20260922/bb6-r7-equal-kappa-strata/L_c1.g");;
Check:=function(im)
 local l,g,h,H;
 if not ForAll(RelatorsOfFpGroup(G),w->MappedWord(w,GeneratorsOfGroup(F),im)=()) then Error("relator");fi;
 H:=Group(im);
 Print("Order ",Size(H)," transitive ",IsTransitive(H,MovedPoints(H))," support ",List([im[3],im[1]],x->Length(MovedPoints(x))),"\n");
 for l in LOC do
  g:=MappedWord(l[2],GeneratorsOfGroup(F),im);h:=MappedWord(l[3],GeneratorsOfGroup(F),im);
  if l[1]=2 then
   if Intersection(MovedPoints(g),MovedPoints(h))<>[] then Error("node");fi;
   Print("Node pair ",g," / ",h,"\n");
  fi;
 od;
 return H;
end;
H9:=Check([(3,4),(1,9),(2,3)(4,5,7,6),(1,2)(5,8,6,9),(2,3)(4,5,7,6),(2,5)]);;
H6:=Check([(3,4),(1,6),(2,3)(4,5),(1,2)(5,6),(2,3)(4,5),(2,5)]);;
Print("Positive-control centre order ",Size(Centre(H6)),"; quotient is S4: ",IsomorphismGroups(H6/Centre(H6),SymmetricGroup(4))<>fail,"\n");QUIT;
