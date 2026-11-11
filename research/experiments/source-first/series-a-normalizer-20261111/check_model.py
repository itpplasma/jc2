# Exact checks of the V_3 model for series A (position alpha=(0,1)).
import sympy as sp
x,y,r,v=sp.symbols('x y r v')
z=x**2*y; X=x**3*y-x
rho=sp.expand(x**12*y**4 - 4*x**10*y**3 - 3*x**8*y**3 + 6*x**8*y**2 + 8*x**6*y**2 - 4*x**6*y + 3*x**4*y**2 - 7*x**4*y + x**4 - 4*x**2*y + 2*x**2 - y)
s=X**2-z
# rho+1 = s(s+1)^2/X^2
print('rho+1 identity:', sp.simplify(rho+1 - s*(s+1)**2/X**2)==0)
# coordinates (r,v): r=rho+1, v=X/(s+1); inverse X=v+r v^3, z=X^2-r v^2
Xrv=v+r*v**3; zrv=sp.expand(Xrv**2-r*v**2)
xr=Xrv/(zrv-1); yr=sp.simplify(zrv*(zrv-1)**2/Xrv**2)
print('y polynomial in r,v:', sp.factor(yr))
print('xy polynomial:', sp.factor(sp.simplify(xr*yr)))
J=sp.simplify(sp.diff(xr,r)*sp.diff(yr,v)-sp.diff(xr,v)*sp.diff(yr,r))
print('dx^dy / dr^dv =', sp.factor(J))
# check r,v as functions of x,y invert
rxy=sp.simplify(s*(s+1)**2/X**2); vxy=sp.simplify(X/(s+1))
print('r(x,y)-1-rho:', sp.simplify(rxy-1-rho))
print('roundtrip X:', sp.simplify((vxy+rxy*vxy**3)-X)==0)
print('J_xy(r,v) * j0:', sp.simplify((sp.diff(rxy,x)*sp.diff(vxy,y)-sp.diff(rxy,y)*sp.diff(vxy,x))*((rxy*vxy**4+vxy**2-1))))
