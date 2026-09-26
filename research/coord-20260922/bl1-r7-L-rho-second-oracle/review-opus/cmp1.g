F2:=FreeGroup("x0","x1","x3");; y0:=F2.1;; y1:=F2.2;; y3:=F2.3;;
GA:=F2/[y1^-1*y0*y1*y0^-1, y3^-1*y1*y3*y1^-1, y3^-1*y0*y3*y0*y3^-1*y0^-1];;
cnt:=function(H,n) local L; L:=LowIndexSubgroupsFpGroup(H,n); return List([1..n],k->Number(L,U->Index(H,U)=k)); end;;
Print("author G: ", cnt(GA,5), "\n");
Read("/home/ert/proj/jc2/research/coord-20260922/bb6-r7-equal-kappa-strata/L_c1.g");
iso:=IsomorphismSimplifiedFpGroup(G);; Hs:=Range(iso);;
Print("L_c1 simplified: ", RelatorsOfFpGroup(Hs), "\n");
Print("bb6 L_c1: ", cnt(Hs,5), "\n");
QUIT;
