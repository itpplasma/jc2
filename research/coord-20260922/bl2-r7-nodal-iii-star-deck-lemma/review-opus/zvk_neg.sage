# Negative control for the oracle: cuspidal cubic (pi_1 = B_3); nodal cubic alone (pi_1 = Z)
from sage.schemes.curves.zariski_vankampen import fundamental_group
R.<x,y> = QQ[]
print("cusp y^2=x^3:", fundamental_group(y^2 - x^3, projective=False))
print("nodal C1 alone:", fundamental_group(y^2 - x*(x+1)^2, projective=False))
print("C1 u (V)-type cusp translate? skip")
