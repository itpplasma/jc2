# Reviewer: second engine (Maple) for the load-bearing identities.
with(LinearAlgebra):
h:=1+x*y: A:=h^3*z+y^2*h*(4+3*x*y): B:=y+3*x*h^2*z+3*x*y^2*(4+3*x*y): C:=2*x-3*x^2*y-x^3*z:
J:=expand(Determinant(VectorCalculus[Jacobian]([A,B,C],[x,y,z]))):
printf("J = %a\n", J);
t:=y+1/x:
printf("g(t) = %a ; g'(t)-2/x = %a\n", normal(C*t^3-2*t^2+B*t-2*A), normal(3*C*t^2-4*t+B-2/x));
gp:=3*c*tau^2-4*tau+b: X:=2/gp: Y:=tau-gp/2: Z:=normal((2-3*X*Y-c/X)/X^2):
printf("Z polynomial in b,c,tau: %a\n", type(Z,polynom(rational,[b,c,tau])));
s:={x=X,y=Y,z=Z}:
printf("Phi o Psi - id = %a\n", map(normal,[subs(s,B)-b, subs(s,C)-c, subs(s,t)-tau, subs(s,A)-(c*tau^3-2*tau^2+b*tau)/2]));
r:={b=B,c=C,tau=t}:
printf("Psi o Phi - id = %a\n", map(normal,[subs(r,X)-x, subs(r,Y)-y, subs(r,Z)-z]));
# ramification formula, d=4, generic coefficients
g0:=add(u[i]*T^i,i=0..4): g1:=add(v[i]*T^i,i=0..4): g2:=add(w[i]*T^i,i=0..4):
W:=(f,g)->f*diff(g,T)-diff(f,T)*g:
printf("d=4: g1^2 dP/dT + W(g1,g0)+Q W(g1,g2) = %a\n", normal(diff(-(g0+g2*Q)/g1,T)*g1^2+W(g1,g0)+Q*W(g1,g2)));
# count of S_inf.S_D for the plane section (9,-7,-12,1): distinct roots of the direction Wronskian
gs:=expand(subs(a=(1+7*b+12*c)/9, c*T^3-2*T^2+b*T-2*a)):
G1:=diff(gs,b): G2:=diff(gs,c):
printf("section (9,-7,-12,1): affine Wronskian %a (degree 3 < 4, so one more zero at infinity)\n", factor(W(G1,G2)));
quit:
