F:=FreeGroup("x","y");; x:=F.1;; y:=F.2;;
G:=F/[x^2*y^-5];;
L:=LowIndexSubgroupsFpGroup(G,10);;
out:=OutputTextFile("torus_actions.txt",false);; SetPrintFormattingStatus(out,false);;
for H in L do
  hom:=FactorCosetAction(G,H);; n:=Index(G,H);;
  px:=ListPerm(Image(hom,G.1),n);; py:=ListPerm(Image(hom,G.2),n);;
  AppendTo(out,n," ",px," ",py,"\n");
od;
CloseStream(out);
Print(Length(L),"\n");
QUIT;
