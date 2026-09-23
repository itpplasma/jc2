from sage.all import *
R.<x,y> = QQ[]

def curves(b,e0,c1val=None):
    if c1val is None:
        c1val = 1+Rational(3)/2*b
    f1 = y^2 - x*(x+1)^2
    f2 = (y-e0)^2 - (x-b)*(x-b+c1val)^2
    return f1,f2

# Checkpoint A: Thm M b=-2/3, e0=1 -> expect Z x B_3
b=-Rational(2)/3; e0=1
f1,f2 = curves(b,e0)
print("=== Checkpoint A: b=-2/3, e0=1 ===")
print(f1,f2)
G = fundamental_group_arrangement([f1,f2],projective=False, puiseux=False)
print(G)
