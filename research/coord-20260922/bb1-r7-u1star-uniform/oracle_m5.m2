-- Independent oracle (Macaulay2, different normalization): A = x^3+a2 x^2+a1 x, B monic deg 5,
-- simple root of psi moved to u=0:  u + A(B(u)) = u * S(u)^2, S monic deg 7.
R = QQ[a1,a2,b0,b1,b2,b3,b4,s0,s1,s2,s3,s4,s5,s6];
S = R[u];
B = u^5 + b4*u^4 + b3*u^3 + b2*u^2 + b1*u + b0;
A = B^3 + a2*B^2 + a1*B;
Sp = u^7 + s6*u^6 + s5*u^5 + s4*u^4 + s3*u^3 + s2*u^2 + s1*u + s0;
F = u + A - u*Sp^2;
I = ideal flatten entries (coefficients(F, Variables => {u}))_1;
print("numgens", numgens I);
G = gens gb I;
print("GB:", toString G);
print("unit:", toString(1 % I == 0));
