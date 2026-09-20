"""S10 control run 1: R, R_0, disc_x R on the standing controls,
in the given coordinates and after a generic linear source change."""
import sympy as sp
import importlib.util, sys
spec = importlib.util.spec_from_file_location("lib", "P-S10-x-resultant-lib.py")
lib = importlib.util.module_from_spec(spec); spec.loader.exec_module(lib)
x, y, U, V = lib.x, lib.y, lib.U, lib.V

SIG = (1, 2, 3, 7)   # sigma(x,y) = (x+2y, 3x+7y), det = 1

CTRL = [
    ("C1 identity (x,y)                 [Keller, mu=1]", x, y),
    ("C2 shear (x, y+x^3)               [Keller, mu=1]", x, y + x**3),
    ("C3 automorphism (x+y^2, y+(x+y^2)^2) [Keller, mu=1]",
        x + y**2, y + (x + y**2)**2),
    ("C4 (xy, x)                        [non-Keller, contracts y-axis]", x*y, x),
    ("C5 (x, x y^2 + y)  = F_2          [non-Keller quasi-finite]", x, x*y**2 + y),
    ("C6 (x, x y^3 + y)  = F_3          [non-Keller quasi-finite]", x, x*y**3 + y),
    ("C7 (x, y^2)                       [non-Keller, finite/proper]", x, y**2),
    ("C8 (x, y^3 + x y)                 [non-Keller, finite]", x, y**3 + x*y),
]

for name, P, Q in CTRL:
    lib.show(name + '   -- GIVEN COORDINATES', P, Q)
    Ps, Qs = lib.coords_change(P, Q, SIG)
    lib.show(name + '   -- AFTER sigma(x,y)=(x+2y,3x+7y)', Ps, Qs)
