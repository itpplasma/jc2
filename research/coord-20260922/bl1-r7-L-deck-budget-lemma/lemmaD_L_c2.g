FN:="../bb6-r7-equal-kappa-strata/L_c2.g";; MAXMU:=9;;
# Independent-presentation check of Lemma D on bb6's Sage ZvK presentation (generic projection, LOC local pairs):
# transitive rho, (*) at the node of D (LOC type 2, labels 1,1) => local cusp group (LOC type 3) has no fixed point.
Read(FN);
iso := IsomorphismSimplifiedFpGroup(G);; Hs := Range(iso);;
L := LowIndexSubgroupsFpGroup(Hs, MAXMU);; c := [0,0,0,0];
dn := Filtered(LOC, l -> l[1]=2 and l[4]=1 and l[5]=1);; cu := Filtered(LOC, l -> l[1]=3);;
Print("D-node entries ", Length(dn), " cusp entries ", Length(cu), "\n");
for U in L do mu := Index(Hs,U); if mu=1 then continue; fi;
  hom := FactorCosetAction(Hs,U); im := List(GeneratorsOfGroup(G), x->Image(hom,Image(iso,x))); c[1]:=c[1]+1;
  ev := w -> MappedWord(w, GeneratorsOfGroup(F), im);
  g := ev(dn[1][2]); h := ev(dn[1][3]); p := ev(cu[1][2]); q := ev(cu[1][3]);
  full := Length(Union(MovedPoints(p),MovedPoints(q))) = mu;
  if not full then c[2]:=c[2]+1; fi;
  if Intersection(MovedPoints(g),MovedPoints(h)) = [] then c[3]:=c[3]+1; if not full then c[4]:=c[4]+1; fi; fi;
od;
Print(FN," MAXMU ",MAXMU," [all, cusp-group has fixed pt, Dnode(*), Dnode(*)&fixed pt] = ",c,"\n");
QUIT;
