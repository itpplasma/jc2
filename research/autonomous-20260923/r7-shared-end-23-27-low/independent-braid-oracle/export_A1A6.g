Read("research/autonomous-20260923/r7-shared-end-23-27-low/independent-braid-oracle/pres_A1A6.g");;
iso:=IsomorphismSimplifiedFpGroup(G);; S:=Range(iso);;
Print("RELS=",List(RelatorsOfFpGroup(S),LetterRepAssocWord),"\n");
Print("MERIDIANS=",List(comp,c->List(c,i->LetterRepAssocWord(UnderlyingElement(Image(iso,GeneratorsOfGroup(G)[i]))))),"\n");
QUIT;
