# Local orbifold groups. Target cusp: trefoil group mod a^n. Source fold point:
# T(2,4) link group <x,y | (xy)^2=(yx)^2> mod x^q (Z, coeff 1-1/q), y^k (Sigma, coeff 1-1/k).
F:=FreeGroup("a","b");; a:=F.1;; b:=F.2;;
for n in [2..5] do
  Print("cusp n=",n," order=",Size(F/[a*b*a*(b*a*b)^-1, a^n]),"\n");
od;
F2:=FreeGroup("x","y");; x:=F2.1;; y:=F2.2;;
for qk in [[1,2],[2,2],[2,3],[2,4],[2,5],[3,2],[3,3],[3,4],[3,5]] do
  q:=qk[1];; k:=qk[2];;
  Print("fold q=",q," k=",k," order=",Size(F2/[(x*y)^2*((y*x)^2)^-1, x^q, y^k]),"\n");
od;
QUIT;
