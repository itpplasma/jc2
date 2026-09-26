import sympy as sp

x,z,w = sp.symbols('x z w')

def crit_locus_has_point(A,B,label):
    S = z**2 - 1 - 4*x**2*w
    Fx = sp.diff(A,x)+z*sp.diff(B,x)
    Fz = B
    Fw = sp.diff(A,w)+z*sp.diff(B,w)
    Sx,Sz,Sw = sp.diff(S,x), sp.diff(S,z), sp.diff(S,w)
    M1 = sp.expand(Sx*Fz - Sz*Fx)
    M2 = sp.expand(Sx*Fw - Sw*Fx)
    M3 = sp.expand(Sz*Fw - Sw*Fz)
    # eliminate z using resultant of S and M1 wrt z, then S and M3 wrt z
    R1 = sp.resultant(S, M1, z)
    R3 = sp.resultant(S, M3, z)
    R1 = sp.factor(R1); R3 = sp.factor(R3)
    # common (x,w) root: resultant of R1,R3 wrt w
    Rw = sp.resultant(sp.Poly(R1, w), sp.Poly(R3, w))
    Rw = sp.factor(Rw)
    print(f"--- {label} ---")
    print("R1(x,w) factors:", R1)
    print("R3(x,w) factors:", R3)
    print("Elim in x (resultant wrt w):", Rw)
    return Rw

# family2 candidate 0: A=w^2+xw, B=w^2+xw
A = w**2 + x*w
B = w**2 + x*w
crit_locus_has_point(A,B,"fam2-0: A=w^2+xw, B=w^2+xw")

# family1 candidate 0: A=w^2, B=xw  (known critical point (0,0,1))
A2 = w**2
B2 = x*w
crit_locus_has_point(A2,B2,"fam1-0: A=w^2, B=xw")

print("\n=== sympy Groebner cross-check (direct, matching Singular ideal) ===")
def gb_check(A,B,label):
    S = z**2 - 1 - 4*x**2*w
    Fx = sp.diff(A,x)+z*sp.diff(B,x)
    Fz = B
    Fw = sp.diff(A,w)+z*sp.diff(B,w)
    Sx,Sz,Sw = sp.diff(S,x), sp.diff(S,z), sp.diff(S,w)
    M1 = sp.expand(Sx*Fz - Sz*Fx)
    M2 = sp.expand(Sx*Fw - Sw*Fx)
    M3 = sp.expand(Sz*Fw - Sw*Fz)
    G = sp.groebner([S,M1,M2,M3], x,z,w, order='grevlex', domain='QQ')
    is_unit = G.polys == [sp.Poly(1, x,z,w, domain='QQ')]
    print(label, "-> ideal is whole ring (submersion):", is_unit, " GB len:", len(G.polys))
    return is_unit

gb_check(w**2+x*w, w**2+x*w, "fam2-0")
gb_check(w**2, x*w, "fam1-0")
