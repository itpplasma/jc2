# Reviewer oracle 2: per class, node data and strong Lemma NC test, on Q (own pairs) and on bb6 V_c1/V_c2 (bb6 LOC pairs).
CT:=function(g,n) return Collected(CycleLengths(g,[1..n])); end;;
Run:=function(Gg,Fg,pairs,cg,dg,n) local iso,H,L,U,hom,im,mp,row,star,k0,res,nstar,nc,p,a,b,Ci,Di;
  iso:=IsomorphismSimplifiedFpGroup(Gg); H:=Range(iso); L:=LowIndexSubgroupsFpGroup(H,n);
  res:=[]; nstar:=0; nc:=0;
  for U in L do if Index(H,U)=1 then continue; fi;
    hom:=FactorCosetAction(H,U);
    im:=List(GeneratorsOfGroup(Fg),x->Image(hom,Image(iso,ElementOfFpGroup(FamilyObj(One(Gg)),x))));
    mp:=w->MappedWord(w,GeneratorsOfGroup(Fg),im);
    row:=[]; star:=true;
    for p in pairs do a:=mp(p[1]); b:=mp(p[2]);
      if Intersection(MovedPoints(a),MovedPoints(b))<>[] then star:=false; fi;
      Add(row,[Length(Intersection(MovedPoints(a),MovedPoints(b))),CT(a,Index(H,U)),CT(b,Index(H,U))]); od;
    Ci:=ForAll(cg,x->IsOne(mp(x))); Di:=ForAll(dg,x->IsOne(mp(x)));
    if star then nstar:=nstar+1; if not (Ci or Di) then nc:=nc+1; fi; fi;
    Add(res,[Index(H,U),SortedList(row)]); od;
  return [Collected(res),Length(res),nstar,nc]; end;;
Read("Q.g"); rQ:=Run(G,F,NP,Cgens,Dgens,7);
Print("Q: classes ",rQ[2]," (*)-at-3-nodes ",rQ[3]," of which both sides nontrivial ",rQ[4],"\n");
for fn in ["../../bb6-r7-equal-kappa-strata/V_c1.g","../../bb6-r7-equal-kappa-strata/V_c2.g"] do
  Read(fn); pr:=List(Filtered(LOC,l->l[1]=2 and l[4]<>l[5]),function(l) if l[4]=0 then return [l[2],l[3]]; else return [l[3],l[2]]; fi; end);
  r:=Run(G,F,pr,List(strandC,i->F.(i)),List(strandD,i->F.(i)),7);
  Print(fn{[29..Length(fn)]},": mutual nodes ",Length(pr)," classes ",r[2]," (*) ",r[3],
        " both-nontrivial ",r[4],"  node-data multiset = Q: ",r[1]=rQ[1],"\n"); if fn[Length(fn)-2]='1' then rV1:=r; fi; od;
Read("Q.g"); NPw:=[[NP[1][1],NP[2][2]],[NP[2][1],NP[3][2]],[NP[3][1],NP[1][2]]];;
rW:=Run(G,F,NPw,Cgens,Dgens,7); Print("Q wrong pairing: multiset = Q: ",rW[1]=rQ[1]," (*) ",rW[3],"\n");
Print("Q minus V_c1: ",Filtered(rQ[1],x->not x in rV1[1]),"\n");
Print("V_c1 minus Q: ",Filtered(rV1[1],x->not x in rQ[1]),"\n");
QUIT;
