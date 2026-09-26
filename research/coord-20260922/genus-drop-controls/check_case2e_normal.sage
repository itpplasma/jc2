S = singular
S.eval('LIB "normal.lib";')
S.eval('ring r=0,(x,y,z),dp; poly F = x^3*y^2-2*x^2*y*z^2+2*x*z^4-1*z^5;')
S.eval('ideal I=F;')
nor = S.eval('def N = normal(I); setring N; N;')
print(nor)
print("---delta---")
print(S.eval('N[2];'))
