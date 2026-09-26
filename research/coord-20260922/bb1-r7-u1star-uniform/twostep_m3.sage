# Exact solution set of the m=3 two-step system over QQ: primary decomposition + root-pattern check.
m = 3; N = 4
R = PolynomialRing(QQ, ['a1','a0','b0','b1','al','s0','s1','s2','s3'], order='lex')
a1,a0,b0,b1,al,s0,s1,s2,s3 = R.gens()
Ru.<u> = PolynomialRing(R)
B = u^3 + b1*u + b0; A = lambda X: X^3 + a1*X + a0
S = u^4 + s3*u^3 + s2*u^2 + s1*u + s0
I = R.ideal((u + A(B) - (u - al)*S^2).coefficients())
print("dim", I.dimension(), "vdim", I.vector_space_dimension())
for P in I.minimal_associated_primes():
    print("PRIME:", P.gens())
print("radical vdim", I.radical().vector_space_dimension())
