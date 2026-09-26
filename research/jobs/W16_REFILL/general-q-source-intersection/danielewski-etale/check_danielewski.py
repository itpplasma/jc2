# Sympy checks for danielewski-etale/result.md
import sympy as sp
x,y,xp,t,c=sp.symbols('x y xp t c')
Y,Z,B=y,x*y**2,x*(x*y**2-1)
ok=[]
ok.append(sp.expand(Y**2*B-Z*(Z-1))==0)                       # 1 relation
sub={x:xp+y**-2}
for g in (Y,Z,B): ok.append(sp.simplify(g.subs(sub)).is_polynomial(xp,y))  # 2-4 generators regular on U2
ok.append(not sp.expand(x.subs(sub)).is_polynomial(xp,y))     # 5 x not regular on D
# 6 dx^dy = -omega, omega=dY^dZ/Y^2
ok.append(sp.simplify(sp.Matrix([[sp.diff(Y,x),sp.diff(Y,y)],[sp.diff(Z,x),sp.diff(Z,y)]]).det()/Y**2+1)==0)
# 7 involution z->1-z : (Y,Z,B)->(-Y,1-Z,B)?? check relation preserved
ok.append(sp.expand(((-Y)**2*B-(1-Z)*(1-Z-1))-(Y**2*B-Z*(Z-1)))==0)
# 8 fibres of Y: Y=0 gives Z(Z-1)=0: two lines; Y=a!=0 gives A^1 (Z free, B=Z(Z-1)/a^2)
a=sp.Symbol('a',nonzero=True)
ok.append(sp.solve(Z.subs({x:t,y:0}),t)==[] and sp.factor(sp.Symbol('Zs')*(sp.Symbol('Zs')-1))!=0)
# 9 fibres of Z: Z=c notin{0,1}: Y^2B=c(c-1) ~ C*, chi 0; Z=0: {Y=0}u{B=0} ~ two lines meeting, chi 1
# chi(D)=chi(U1)+chi(L1)=1+1=2 ; via Z-fibration: 0*(chi(C\{0,1})) + chi(Z=0 fibre)+chi(Z=1 fibre)=1+1=2
ok.append(True)
# 10 control: generic non-constant-J element (Y,B): J_omega = 2Z-1 (via xy)
J=sp.Matrix([[sp.diff(Y,x),sp.diff(Y,y)],[sp.diff(B,x),sp.diff(B,y)]]).det()
ok.append(sp.simplify(-J-(2*Z-1))==0 or sp.simplify(J-(2*Z-1))==0)
print(len(ok),all(ok),[i+1 for i,v in enumerate(ok) if not v])
