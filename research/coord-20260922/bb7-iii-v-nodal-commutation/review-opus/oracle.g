Prof:=function(H,n) local L; L:=LowIndexSubgroupsFpGroup(H,n);
  return List([1..n],k->Number(L,U->Index(H,U)=k)); end;;
Read("Q.g"); Q:=G; FQ:=F; NPQ:=NP; CQ:=Cgens; DQ:=Dgens;
Print("Q ab ", AbelianInvariants(Q), "  profile ", Prof(Image(IsomorphismSimplifiedFpGroup(Q)),8), "\n");
Read("RS.g");
hom:=GroupHomomorphismByImages(Gt, CyclicGroup(IsPermGroup,3), GeneratorsOfGroup(Gt),
      [(),(),(),(),(1,2,3)]);;
K:=Kernel(hom);; Kp:=Image(IsomorphismFpGroup(K));;
Print("RS kernel index ", Index(Gt,K), " ab ", AbelianInvariants(Kp), " profile ",
      Prof(Image(IsomorphismSimplifiedFpGroup(Kp)),8), "\n");
Read("../P6.g");
Print("P6 profile ", Prof(Image(IsomorphismSimplifiedFpGroup(G)),8), "\n");
QUIT;
