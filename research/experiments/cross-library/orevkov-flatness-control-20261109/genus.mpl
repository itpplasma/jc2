with(algcurves):
for A in [[0,5],[2,5],[0,0]] do
 a2:=A[1]: a3:=A[2]:
 uu:=x^2*y-a2*x-a3: tau:=x*uu-1:
 sig:=uu^3-2*x*y*uu+y+2*a2*uu+a3*x*y-a2*a3:
 f:=expand(sig^2*tau^3-3/7):
 printf("alpha=%a irreducible=%a genus=%a deg=%a\n",A,evalb(nops(factors(f)[2])=1),genus(f,x,y),degree(f,{x,y})):
 # punctures: places at infinity
 printf("  factor(sig)=%a\n", factor(sig)):
od:
for A in [[0,5],[2,5]] do
 a2:=A[1]: a3:=A[2]:
 uu:=x^2*y-a2*x-a3: tau:=x*uu-1:
 sig:=uu^3-2*x*y*uu+y+2*a2*uu+a3*x*y-a2*a3:
 f:=expand(sig^2*tau^3-3/7):
 S:=singularities(f,x,y):
 inf:=select(s->s[1][3]=0,S): aff:=remove(s->s[1][3]=0,S):
 printf("alpha=%a  singular points at infinity [point,mult,delta,branches]: %a\n  affine singular points: %a\n",A,inf,nops(aff)):
 # points at infinity of the curve: top form
 printf("  top form: %a\n", factor(add(coeff(coeff(f,x,i),y,30-i)*x^i*y^(30-i),i=0..30))):
od:
