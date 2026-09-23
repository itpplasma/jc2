# Negative control: P_L with the tangent relation R_T replaced by wrong conjugates; profile must differ from L_c2.
FL := FreeGroup("a0","a1","b0","b1");; a0:=FL.1;; a1:=FL.2;; b0:=FL.3;; b1:=FL.4;;
CM := function(p,q) return p*q*p^-1*q^-1; end;
Prof := function(H, n) local L, c, U; L := LowIndexSubgroupsFpGroup(H, n); c := List([1..n], i->0);
  for U in L do c[Index(H,U)] := c[Index(H,U)]+1; od; return c; end;
base := [ a0*a1*a0*(a1*a0*a1)^-1, CM(b0,b1), CM(a1,b0), CM(a0,b1) ];
for rt in [ b0*b1^-1, a0*b0*a0^-1*(a1^-1*b1*a1)^-1, a0^-1*b0*a0*(a1*b1*a1^-1)^-1, a0^-1*b0*a0*(a0^-1*b1*a0)^-1 ] do
  Print("R_T variant ", rt, " prof(7)=", Prof(FL/Concatenation(base,[rt]),7), "\n"); od;
Print("R_T true  prof(7)=", Prof(FL/Concatenation(base,[a0^-1*b0*a0*(a1^-1*b1*a1)^-1]),7), "\n");
QUIT;
