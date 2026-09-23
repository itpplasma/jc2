Read("research/coord-20260922/bb6-r7-equal-kappa-strata/V_c1.g");;
iso:=IsomorphismSimplifiedFpGroup(G);; H:=Range(iso);;
a:=H.1;;c:=H.2;;b:=H.3;;d:=H.4;;
node:=Filtered(LOC,l->l[1]=2);;
pairs:=List(node,l->List([l[2],l[3]],w->Image(iso,MappedWord(w,GeneratorsOfGroup(F),GeneratorsOfGroup(G)))));;
k1:=a*d*c;; k2:=(a*d*c*b)^2*a;; k3:=a*d*c*b*a*d;;
expected:=[[k1*b/k1,k1*(c^-1*a*d*a^-1*c)/k1],[k2*d/k2,k2*b/k2],[k3*a/k3,k3*c/k3]];;
for i in [1..3] do
 for j in [1..2] do
  Print("WORD ",i," ",j," ",LetterRepAssocWord(UnderlyingElement(pairs[i][j]/expected[i][j])),"\n");
 od;
od;
# Independently construct a finite negative control by evaluating the ORIGINAL
# words, rather than checking that the simplified presentation has our relators.
aa:=(1,2);;bb:=(2,3);;cc:=(3,4);;dd:=(1,4);;
im:=[aa*dd/aa,aa,cc,bb,aa,dd];;
if not ForAll(RelatorsOfFpGroup(G),w->MappedWord(w,GeneratorsOfGroup(F),im)=()) then Error("control relator fail");fi;
supports:=List(node,l->Intersection(MovedPoints(MappedWord(l[2],GeneratorsOfGroup(F),im)),MovedPoints(MappedWord(l[3],GeneratorsOfGroup(F),im))));;
Print("S4 mutation control original relators PASS; node overlaps ",supports,"\n");
if supports[1]=[] or supports[2]<>[] or supports[3]<>[] then Error("mutation test fail");fi;
# Positive premise-control: one component inactive, S3 action transitive.
im:=[(),(1,2),(),(2,3),(1,2),()];;
if not ForAll(RelatorsOfFpGroup(G),w->MappedWord(w,GeneratorsOfGroup(F),im)=()) then Error("positive relator fail");fi;
if not ForAll(node,l->Intersection(MovedPoints(MappedWord(l[2],GeneratorsOfGroup(F),im)),MovedPoints(MappedWord(l[3],GeneratorsOfGroup(F),im)))=[]) then Error("positive support fail");fi;
Print("Inactive-component transitive S3 positive control PASS\n");QUIT;
