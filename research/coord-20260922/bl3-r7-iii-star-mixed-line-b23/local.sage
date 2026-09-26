# Local picture of the mixed member b=-2/3 (c1=0) of the nodal III* normal form
import sys
R.<x,y,e> = QQ[]
b = QQ(-2/3); c1 = 1+3*b/2
assert c1 == 0
f1 = y^2 - x*(x+1)^2
f2 = (y-e)^2 - (x-b)*(x-b+c1)^2
print("f2 =", f2)
# singular points of each at e generic
for nm,f in [("C1",f1),("C2",f2)]:
    I = R.ideal([f, f.derivative(x), f.derivative(y)])
    print(nm, "sing:", [ (P.gens()) for P in I.primary_decomposition()])
# mutual intersections
I = R.ideal([f1,f2]).elimination_ideal([y])
print("x-resultant C1 cap C2:", factor(f1.resultant(f2,y)))
# discriminant of x-projection: bad x at e generic
Dx = factor(f1.resultant(f2,y))
print("disc_y f1:", factor(f1.discriminant(y)), " disc_y f2:", factor(f2.discriminant(y)))
M = f1.resultant(f2,y)
# roots pattern in x: bad polynomial
B = (f1.discriminant(y)*f2.discriminant(y)*M)
Bsq = prod(p for p,_ in factor(B))
S.<X> = QQ['e'][]
print("squarefree bad poly in x (coeffs in e) deg_x:", Bsq.degree(x))
dd = factor(Bsq.polynomial(x).discriminant())
print("disc_x of bad poly (as poly in e):", dd)
# intersection multiplicity at infinity: affine count
print("lc in x of M:", M.polynomial(x).leading_coefficient(), "deg_x M:", M.degree(x))
# check C1: tangency / linear relation
print("f1-f2 =", f1-f2)
