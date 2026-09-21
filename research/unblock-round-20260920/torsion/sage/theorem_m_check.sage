# Note 36, Theorem M: for a fixed-p stratum defined by jet conditions of order <= K_a at points xi_a (cross-point conditions allowed),
# D := sum_a (K_a + 1). If s >= r + D then I = h * Poly_{<= s-1-D}, h = prod (xi - xi_a)^(K_a+1), lies in L_0 and interpolates C^r at the
# roots of p - u_0, so the exact criterion (note 34) holds: universal group Z. Check: the bound versus the known outcomes.
cases = [  # (name, r, s, D, known)
 ("cuspidal cubic (2,3), one cusp", 2, 3, 2, "B_3"), ("graph dual (3,4), 2 cusps", 3, 4, 4, "B_4"), ("graph dual (r,r+1)", 5, 6, 8, "B_6"),
 ("E6+cusp (4,5)", 4, 5, 5, "B_5"), ("(t^3,t^5): (3,5)-branch at 0, K=4 (q',q'',q'''' vanish)", 3, 5, 5, "T(3,5)"),
 ("maximal cusps (3,5): 2 cusps", 3, 5, 4, "Z"), ("maximal cusps (3,7)", 3, 7, 4, "Z (Nori, and M)"), ("E6 (4,5)", 4, 5, 3, "Z"),
 ("E6 (5,7)", 5, 7, 3, "Z"), ("A4 (3,5), K=3", 3, 5, 4, "Z"), ("tacnode (3,5) two points K=1", 3, 5, 4, "Z"), ("triple point (4,5): 3 points K=0", 4, 5, 3, "Z"),
 ("D5 (3,4): cusp at 1 (K=1) + node through it (point -2, K=0)", 3, 4, 3, "Z"), ("one cusp (3,4)", 3, 4, 2, "Z"), ("one cusp (4,5)", 4, 5, 2, "Z"),
 ("E6 (4,9)", 4, 9, 3, "Z (M applies)"), ("two E6 (5,11): D=6", 5, 11, 6, "M applies: Z"), ("two E6 (5,10)", 5, 10, 6, "not covered"),
]
for name, r, s, D, known in cases:
    print(f"{name:62s} r={r} s={s} D={D}: M applies (s >= r+D) = {s >= r + D}; known: {known}")
# consistency: no known nonabelian case has s >= r + D
print("nonabelian cases with s >= r+D:", [n for n, r, s, D, k in cases if s >= r + D and not k.startswith("Z") and "M" not in k])
