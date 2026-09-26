S = singular
S.eval('LIB "primdec.lib";')
S.eval('ring r=0,(x,y),dp; poly f = x^3*y^2-2*x^2*y+2*x-1;')
S.eval('ideal I=f;')
print("primdecGTZ(I) for c=1 (should be 1 component if irreducible):")
print(S.eval('primdecGTZ(I);'))
