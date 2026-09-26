prof:=function(fn,n) local L,H; Read(fn); H:=Range(IsomorphismSimplifiedFpGroup(G));
  L:=LowIndexSubgroupsFpGroup(H,n); return List([1..n],k->Number(L,U->Index(H,U)=k)); end;;
Print("P6   ", prof("P6.g",8), "\n");
Print("V_c1 ", prof("../bb6-r7-equal-kappa-strata/V_c1.g",8), "\n");
Print("V_c2 ", prof("../bb6-r7-equal-kappa-strata/V_c2.g",8), "\n");
Read("P6.g"); Print("P6 ab ", AbelianInvariants(G), "\n");
QUIT;
