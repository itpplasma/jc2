# The chart (v,r) of the packet is the image of the standard chart (x,y) under one elementary
# automorphism of Y: gamma = exp(-X^2 d/dz) in the coordinates (X,z) = (x^3 y - x, x^2 y).
import sympy as sp
X,z=sp.symbols('X z')
xf=lambda X,z: X/(z-1); yf=lambda X,z: z*(z-1)**2/X**2      # x, y as functions of (X,z)
gx=xf(X,z-X**2); gy=yf(X,z-X**2)                           # gamma^* x, gamma^* y
s=X**2-z; r=s*(s+1)**2/X**2; v=X/(s+1)
print('gamma^* y = -r :', sp.simplify(gy+r)==0)
print('gamma^* x = -v :', sp.simplify(gx+v)==0)
# gamma preserves A: gamma^*(xy) = r v = X^3 - 2 X z + X + z(z-1)/X, and z(z-1)/X = xy
print('gamma^*(xy) in A :', sp.simplify(gx*gy-(X**3-2*X*z+X+z*(z-1)/X))==0)
