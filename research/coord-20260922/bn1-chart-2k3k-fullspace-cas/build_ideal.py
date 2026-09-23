"""Independent CAS oracle: full solution-space existence test for
A_top=S^2 (deg 2k), B_top=S^3 (deg 3k), J(A,B)=c*x, c!=0.

Method: symbolic sympy construction of the polynomial system (all
coefficients of A-S^2, B-S^3 as unknowns), export as a Singular script
that computes a Groebner basis of the ideal I of equations
(coeffs of J(A,B)-c*x set to 0), then tests solvability with c!=0 via
the Rabinowitsch trick: adjoin t with c*t-1 and ask whether 1 is in the
extended ideal. If NOT in ideal -> c!=0 branch exists (solvable).
If IS in ideal -> every solution has c=0 (shape excluded).
Independent of research/coord-20260922/cas-2k3k-cascade/cascade.py:
different method (direct elimination ideal via Rabinowitsch, not a
layer-by-layer particular-solution cascade) and separate code.
"""
import sympy as sp
import sys, itertools

x, y, c = sp.symbols('x y c')

def shape(name, k):
    if name == 'xk':
        return x**k
    if name == 'yk':
        return y**k
    if name == 'ykm1_ymx':
        return y**(k-1)*(y-x)
    if name == 'y_ymxkm1':
        return y*(y-x)**(k-1)
    if name == 'xykm1':
        return x*y**(k-1)
    if name == 'y3_ymx_km3':
        assert k >= 4
        return y**3*(y-x)**(k-3)
    if name == 'ymxk':
        return (y-x)**k
    raise ValueError(name)

def build_system(name, k):
    S = sp.expand(shape(name, k))
    A_top = sp.expand(S**2)
    B_top = sp.expand(S**3)
    dA, dB = 2*k, 3*k
    a_coeffs = {}
    A_corr = 0
    for d in range(dA):  # degree 0..dA-1
        for i in range(d+1):
            j = d - i
            v = sp.Symbol(f'a_{i}_{j}')
            a_coeffs[(i,j)] = v
            A_corr += v * x**i * y**j
    b_coeffs = {}
    B_corr = 0
    for d in range(dB):
        for i in range(d+1):
            j = d - i
            v = sp.Symbol(f'b_{i}_{j}')
            b_coeffs[(i,j)] = v
            B_corr += v * x**i * y**j
    A = A_top + A_corr
    B = B_top + B_corr
    J = sp.expand(sp.diff(A,x)*sp.diff(B,y) - sp.diff(A,y)*sp.diff(B,x))
    target = sp.expand(J - c*x)
    poly = sp.Poly(target, x, y)
    eqs = list(poly.coeffs())  # each coefficient (in a_*,b_*,c) must vanish
    varlist = list(a_coeffs.values()) + list(b_coeffs.values()) + [c]
    return eqs, varlist, S, A, B

if __name__ == '__main__':
    name, k = sys.argv[1], int(sys.argv[2])
    eqs, varlist, S, A, B = build_system(name, k)
    print(f"# shape={name} k={k} S={S}")
    print(f"# num_equations={len(eqs)} num_vars={len(varlist)}")
