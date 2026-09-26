print("=== Case 5: u = y^2 - x^3 - x, all fibres irreducible, generic genus 1 ===")
R.<x,y> = QQ[]
u = y^2 - x^3 - x
ux, uy = u.derivative(x), u.derivative(y)
crit = R.ideal(ux,uy)
print("u_x =",ux," u_y =",uy," critical ideal dim:", crit.dimension())

Rc.<X> = QQbar[]
sols = (3*X^2+1).roots(multiplicities=False)
print("critical x-coords (roots of 3x^2+1=0):", sols)
for xv in sols:
    cv = -xv^3 - xv
    print("  critical value c =", cv, " numeric:", CC(cv))

print()
print("Irreducibility for ALL c: u-c=y^2-(x^3+x+c). deg_x=3 odd => never a perfect")
print("square in C[x] => y^2-f(x) irreducible in C[x,y] for EVERY c (standard fact).")
print("Singular spot-checks:")
S = singular
S.eval('LIB "primdec.lib"; ring r=0,(x,y),dp;')
S.eval('poly f0 = y^2-x^3-x; ideal I0=f0;')
print(" c=0 (regular value):        #components =", S.eval('size(primdecGTZ(I0));'))
S.eval('poly f1 = y^2-x^3-x-1; ideal I1=f1;')
print(" c=1 (regular value):        #components =", S.eval('size(primdecGTZ(I1));'))
# critical value numerically ~ +-0.3849
S.eval('ring rc=(0,a),(x,y),dp; minpoly = a^2+1;')
S.eval('poly fcv = y^2-x^3-x-(2*a)/(3*3^(1/2));')  # placeholder, replaced below
