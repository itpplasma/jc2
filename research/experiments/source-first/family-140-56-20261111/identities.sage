# Symbolic checks of the identities used in result.md, sections 2-3.
R.<x,y,c0,c1>=PolynomialRing(QQ)
z=x^2*y; X=x^3*y-x
Jxy=lambda f,g: f.derivative(x)*g.derivative(y)-f.derivative(y)*g.derivative(x)
print('Lemma 1: J_{x,y}(X,z) = x^2 (z-1):', Jxy(X,z)==x^2*(z-1))
# chart delta_c: z' = z + c(X) X^2, x' = X/(z'-1), y' = z'(z'-1)^2/X^2, c = c0 + c1 X
c=c0+c1*X; zp=z+c*X^2
F=R.fraction_field()
xp=F(X)/(zp-1); yp=F(zp)*(zp-1)^2/F(X)^2
gens=[yp, xp*yp, xp^2*yp, xp^3*yp-xp]
print('Lemma 3(a): y\', x\'y\', x\'^2y\', x\'^3y\'-x\' are polynomials in (x,y):', all(gg.denominator()==1 for gg in gens))
inv=[y, x*y, x^2*y, x^3*y-x]
# inverse: delta_c^{-1}: z = z' - c(X) X^2 with X = x'(z'-1) the same function
Rp.<u,v,d0,d1>=PolynomialRing(QQ); zq=u^2*v; Xq=u^3*v-u; cq=d0+d1*Xq; zz=zq-cq*Xq^2
Fp=Rp.fraction_field(); xb=Fp(Xq)/(zz-1); yb=Fp(zz)*(zz-1)^2/Fp(Xq)^2
print('Lemma 3(a): y, xy, x^2y, x^3y-x are polynomials in (x\',y\'):', all(gg.denominator()==1 for gg in [yb,xb*yb,xb^2*yb,xb^3*yb-xb]))
jc=1-(c0+c1*X)*x^2*(z-1)
Jp=xp.derivative(x)*yp.derivative(y)-xp.derivative(y)*yp.derivative(x)
jcp=(1-(c0+c1*(xp^3*yp-xp))*xp^2*(xp^2*yp-1))
print('Lemma 3(b): J_{x,y}(x\',y\') * j_c(x\',y\') = 1:', (Jp*jcp)==1)
