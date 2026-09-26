MAXMU:=8;; NEGMU:=6;;
Read("up.g");
for cv in [1,2] do L := LocRels(cv); Print("cv=",cv," cusp pair ",L.cusp," dnode pair ",L.dnode," tan pair ",
   [Ap(PRE.tan,cv)[2],Ap(PRE.tan,cv)[3]],"\n"); od;
LDTest := function(rels, cusp, dnode, MAXMU, tag) local G, L, c, U, mu, hom, im, ev, p, q, g, h, full;
  G := Fr/rels; L := LowIndexSubgroupsFpGroup(G, MAXMU); c := [0,0,0,0];
  for U in L do mu := Index(G,U); if mu=1 then continue; fi;
    hom := FactorCosetAction(G,U); im := List(GeneratorsOfGroup(G), x->Image(hom,x)); c[1]:=c[1]+1;
    ev := w -> MappedWord(w, GeneratorsOfGroup(Fr), im);
    p := ev(cusp[1]); q := ev(cusp[2]); g := ev(dnode[1]); h := ev(dnode[2]);
    full := Length(Union(MovedPoints(p),MovedPoints(q))) = mu;
    if not full then c[2]:=c[2]+1; fi;
    if Intersection(MovedPoints(g),MovedPoints(h)) = [] then c[3]:=c[3]+1; if not full then c[4]:=c[4]+1; fi; fi;
  od;
  Print(tag," MAXMU ",MAXMU," [all, cusp fixed pt, Dnode disjoint, Dnode disjoint & cusp fixed pt] = ",c,"\n"); end;
L := LocRels(1);
LDTest(L.rels, L.cusp, L.dnode, MAXMU, "UP cv1");
# negative control: drop the tangency relation (index 3); Lemma D should then fail
LDTest(L.rels{[1,2,4,5]}, L.cusp, L.dnode, NEGMU, "UP minus tangency");
QUIT;
