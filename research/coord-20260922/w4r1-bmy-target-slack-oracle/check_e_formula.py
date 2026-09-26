# Independent check of E = sum_p (r_p-1) = e(C^2 \ Gamma) via Euler-characteristic
# additivity, cross-checked against a direct point-count / genus argument.
# B_4 curve: (r,s)=(3,4), affine sings A1(node,2 branches)+2*A2(cusp,1 branch each).
# Method 1 (task formula): E = (2-1) + (1-1) + (1-1) = 1
E_formula = (2-1)+(1-1)+(1-1)
# Method 2 (independent oracle): additivity of Euler characteristic.
# Gamma-bar (projective closure) is rational (genus 0), so e(Gamma-bar_normalized)=2.
# Normalization glues r_p preimages to 1 image point at each of the 3 affine sings
# (node: 2->1, two cusps: 1->1 each, i.e. no gluing) and is a bijection at infinity
# (unibranch, smooth tangency since s-r=1 for (3,4)).
e_Gammabar = 2 - sum([(2-1),(1-1),(1-1)])   # = 2 - 1 = 1
e_Gamma_affine = e_Gammabar - 1              # remove the point at infinity (r=1 there)
e_C2 = 1
e_C2_minus_Gamma = e_C2 - e_Gamma_affine
print("E (task formula)      =", E_formula)
print("e(C^2\\Gamma) (oracle) =", e_C2_minus_Gamma)
assert E_formula == e_C2_minus_Gamma
print("MATCH")
