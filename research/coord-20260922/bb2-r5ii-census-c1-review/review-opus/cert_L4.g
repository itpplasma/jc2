# L4 pi_1 = Z certificate from the reviewer's own x-projection braids (pres_L4_x.g):
# relators used: node [c,a]=1; vertical tangent c=(ab)a(ab)^-1; A6 (ab)^3a=(ba)^3b.
# (ab)^7 is central in <a,b|(ab)^3a=(ba)^3b> by hand: u:=(ab)^3a gives u^2=(ab)^7.
F:=FreeGroup("a","b");; a:=F.1;; b:=F.2;; w:=a*b;;
r6:=(a*b)^3*a*((b*a)^3*b)^-1;; rn:=Comm(a, w*a*w^-1);;
Q:=F/[r6,rn,w^7];; Print("|G0/<<(ab)^7>>| = ",Size(Q),"  abelian? ",IsAbelian(Q),"\n");
Print("G0 abelian invariants: ",AbelianInvariants(F/[r6,rn]),"\n");
QUIT;
