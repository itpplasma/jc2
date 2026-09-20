"""S10 run 6: total degree of disc_x R versus the crude Sylvester bound
   deg disc <= (2N-1)*(nP+nQ) - deg R_0,
and the divisor split  div(disc) = sum_i v_i h_i + Delta_x."""
import sympy as sp, importlib.util
spec = importlib.util.spec_from_file_location("lib", "P-S10-x-resultant-lib.py")
lib = importlib.util.module_from_spec(spec); spec.loader.exec_module(lib)
x, y, U, V = lib.x, lib.y, lib.U, lib.V
SIG = (1, 2, 3, 7)
CASES = [("F_2", x, x*y**2+y), ("F_3", x, x*y**3+y), ("F_4", x, x*y**4+y),
         ("F_5", x, x*y**5+y), ("(x,x^2y^3+y)", x, x**2*y**3+y),
         ("(x,x^2y^3+2xy^2+y)", x, x**2*y**3+2*x*y**2+y),
         ("(x,y^3+xy)", x, y**3+x*y), ("(x,y^2)", x, y**2),
         ("(x,y+x^4y^6)", x, y+x**4*y**6)]
print("%-22s %3s %3s %3s | %6s %6s %6s | %s" %
      ("case", "nP", "nQ", "N", "degR0", "degD", "bound", "factorization of disc_x R"))
for name, P, Q in CASES:
    Ps, Qs = lib.coords_change(P, Q, SIG)
    d = lib.resultant_data(Ps, Qs)
    R0, D, N, nP, nQ = d['R0'], d['D'], d['N'], d['degyP'], d['degyQ']
    dR0 = sp.Poly(R0, U, V).total_degree() if (R0.free_symbols & {U, V}) else 0
    dD = sp.Poly(D, U, V).total_degree() if (D.free_symbols & {U, V}) else 0
    bound = (2*N-1)*(nP+nQ) - dR0
    s = str(sp.factor(D))
    print("%-22s %3d %3d %3d | %6d %6d %6d | %s" %
          (name, nP, nQ, N, dR0, dD, bound, s if len(s) <= 70 else s[:70]+'...'))
