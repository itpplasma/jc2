# order-4 point (b,e0)=(-4/3,0) of nodal III*; source bm1-r7-iii-star-delta-zvk/o4.g (sirocco eps=0,
# reproduced by two shears in bm2-r7-order4-point-group). Meridians: C1 = x1, C2 = x0, x2.
F := FreeGroup("x0","x1","x2");; x0:=F.1;; x1:=F.2;; x2:=F.3;;
G := F / [ x2^-1*x1^-1*x0*x1*x2*x1^-1*x0^-1*x1,
  (x1*x2)^2*x1^-1*x2^-1*x1^-1*x0*x1*x0^-1*x1^-1*x0^-1,
  x1^-1*x0^-1*x1*x0*x1*x2^-1*x0^-1*x2^-1*x1^-1*x0*x1*x0*x1^-1*x2 ];;
strandC := [2];; strandD := [1,3];; LOC := [];;
