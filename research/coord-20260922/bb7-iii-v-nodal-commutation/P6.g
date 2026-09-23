# Hand presentation of pi_1(C^2 - (C u D)), C={y^2=x^3}, D=C+(0,d) (stratum (V)),
# via the Z/3 cover (x,y)->(X,y)=(x^3,y) of the complement of L={X=0}, P1={X=y^2}, P2={X=(y-d)^2}
# (Reidemeister-Schreier, see proof.md s.2).  a_i = C-meridians, b_i = D-meridians, i mod 3.
F:=FreeGroup("a0","a1","a2","b0","b1","b2");;
a0:=F.1;; a1:=F.2;; a2:=F.3;; b0:=F.4;; b1:=F.5;; b2:=F.6;;
Comm2:=function(u,v) return u*v*u^-1*v^-1; end;;
G:=F/[ a2^-1*a1*a0*a1^-1, a0^-1*a2*a1*a2^-1, a1^-1*a0*a2*a0^-1,
       b2^-1*b1*b0*b1^-1, b0^-1*b2*b1*b2^-1, b1^-1*b0*b2*b0^-1,
       Comm2(a0,b1), Comm2(a1,b2), Comm2(a2,b0) ];;
strandC:=[1];; strandD:=[4];;
# LOC: type 2 = mutual node pair (C-local, D-local); type 3 = cusp pair (braid relation).
LOC:=[[2,a0,b1,0,1],[2,a1,b2,0,1],[2,a2,b0,0,1],[3,a0,a1,0,0],[3,b0,b1,1,1]];;
