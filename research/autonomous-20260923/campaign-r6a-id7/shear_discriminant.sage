# The actual id7 source, normalized by its exact weight action to s=1.
# Compute the parameter-discriminant for the projection x = X + Y/3.
# This calculation is independent of bb8's ambient E-factor construction.
K.<c> = PolynomialRing(QQ)
B.<C,X,Y> = PolynomialRing(QQ)
T.<t> = PolynomialRing(B)
ss=1; mm=B(C); kk=B(54-30*C)
pp=4*(t^2-ss*t+mm)*(t+ss)
qp=(t^2-ss*t+mm)*(6*t^3+6*ss*t^2+(6*ss^2-6*mm)*t+kk)
p=pp.integral(); q=qp.integral()
assert p.degree()==4 and q.degree()==6
P=sum(B(p[i])*t^i for i in range(5))
Q=sum(B(q[i])*t^i for i in range(7))
F=(P-X).resultant(Q-Y)
assert F.degree(X)==6 and F.degree(Y)==4
Fs=B(F(X=X+Y/3,Y=Y))
dy=Fs.degree(Y)
assert dy==6
lead=B(Fs.coefficient({Y:dy}))
print('implicitization degrees',F.degree(X),F.degree(Y),'sheared Y-degree',dy,flush=True)
print('leading coefficient in Y =',lead,flush=True)
D=B(Fs.discriminant(Y))
print('projection discriminant bidegrees',D.degree(X),D.degree(C),flush=True)

# Treat D as a univariate in X over QQ(c). Remove persistent repeated roots;
# then its discriminant is the exact finite parameter locus where the distinct
# projected critical values can collide (supplemented by the leading coefficient).
A.<c0> = PolynomialRing(QQ)
L=FractionField(A)
R.<Z> = PolynomialRing(L)
sub_into_R=B.hom([L(c0),Z,L(0)],R)
Dc=sub_into_R(D)
lc=Dc.leading_coefficient()
sq=Dc//Dc.gcd(Dc.derivative())
disc=sq.discriminant()
print('squarefree X-degree',sq.degree(),flush=True)
print('lc exact factorization =',lc.numerator().factor(),flush=True)
print('disc numerator exact factorization =',disc.numerator().factor(),flush=True)
print('disc denominator exact factorization =',disc.denominator().factor(),flush=True)
