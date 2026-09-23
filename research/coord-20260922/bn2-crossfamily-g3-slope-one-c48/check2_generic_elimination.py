import sympy as sp
T,b,a,beta4,c,d,z = sp.symbols('T b a beta4 c d z')

S = T + beta4

# --- Step 1: weight-91 elimination, H = S^17(bS+a), K91 = z*S^26 ---
H = S**17*(b*S+a)
K91 = z*S**26
bracket91 = sp.expand(36*H*sp.diff(K91,T) - 55*sp.diff(H,T)*K91)
coeff_T43 = sp.Poly(bracket91, T).coeff_monomial(T**43)
coeff_T43 = sp.simplify(coeff_T43)
print("coeff of T^43 in weight-91 bracket:", coeff_T43)
print("claimed -54*b*z, difference:", sp.simplify(coeff_T43 - (-54*b*z)))

# also check no lower total degree exceeds 43 requires only that leading coeff nonzero (informational)
deg91 = sp.degree(sp.Poly(bracket91,T))
print("degree of bracket91 in T:", deg91)

# --- Step 2: weight-90 relation with z=0, K = S^26(cS+d) ---
K = S**26*(c*S+d)
bracket90 = sp.expand(2*H*sp.diff(K,T) - 3*sp.diff(H,T)*K)
poly90 = sp.Poly(bracket90, T)
print("\nbracket90 identically zero forces these T-coefficients =0:")
eqs = poly90.all_coeffs()
sol = sp.solve(eqs, [a,d], dict=True)
print("solving for a,d (b,c,beta4 generic nonzero):", sol)
