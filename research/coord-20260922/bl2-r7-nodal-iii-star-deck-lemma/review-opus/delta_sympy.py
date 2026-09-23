# Independent recomputation of the collision locus with sympy (not Sage)
from sympy import symbols, Rational as Q, resultant, discriminant, factor_list, expand, Poly, factor, sqf_part
x,y,b,e=symbols('x y b e0')
c1=1+Q(3,2)*b
f1=y**2-x*(x+1)**2
f2=(y-e)**2-(x-b)*(x-b+c1)**2
M=expand(resultant(f1,f2,y))
print("Res_y leading:", factor(Poly(M,x).LC()), "deg", Poly(M,x).degree())
P=expand(x*(x+1)*(x-b)*(x-b+c1)*M)
D=discriminant(P,x)
fl=factor_list(D)
facs=sorted([str(f) for f,m in fl[1]])
print("factors of disc(bad poly):"); [print(" ",s) for s in facs]
auth=[b,b+1,b+2,3*b+2,b**3+4*b**2+4*b+4*e**2,b**3+b**2+4*e**2,b**3+2*b**2+b-e**2,b**3+2*b**2+8*e**2,27*b**3+108*b**2+144*b+64+108*e**2]
import sympy
A=1
for a in auth: A*=a
print("author Delta*e0 radical == radical(disc):", expand(sqf_part(A*e)-sqf_part(D)/Poly(sqf_part(D),b,e).LC()*Poly(sqf_part(A*e),b,e).LC())==0)
def val(bb,ee): return [a.subs({b:bb,e:ee}) for a in auth]
for s in [(Q(1,3),Q(2,5)),(Q(3),Q(7,2)),(Q(-3,2),Q(1,5))]:
    print(s, "all Delta factors nonzero:", all(v!=0 for v in val(*s)))
