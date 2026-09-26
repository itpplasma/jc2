Read("PL.g");
Prof := function(H, n) local L, c, U; L := LowIndexSubgroupsFpGroup(H, n); c := List([1..n], i->0);
  for U in L do c[Index(H,U)] := c[Index(H,U)]+1; od; return c; end;
Print("H1(P_L)=",AbelianInvariants(PL)," prof(P_L,9)=",Prof(PL,9),"\n");
Read("../bb6-r7-equal-kappa-strata/L_c2.g");
Print("L_c2 prof(9)=",Prof(Image(IsomorphismSimplifiedFpGroup(G)),9),"\n");
QUIT;
