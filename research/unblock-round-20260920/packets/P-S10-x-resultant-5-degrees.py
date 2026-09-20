"""S10 run 5: bidegrees.  Claims tested:
  deg_U R = deg_y Q,  deg_V R = deg_y P, both with x-free leading coefficient;
  hence deg_U R_0 <= deg_y Q - 1 and deg_V R_0 <= deg_y P - 1 whenever N>=1.
Also records total degrees of R, R_0 and disc_x R."""
import sympy as sp, importlib.util
spec = importlib.util.spec_from_file_location("lib", "P-S10-x-resultant-lib.py")
lib = importlib.util.module_from_spec(spec); spec.loader.exec_module(lib)
x, y, U, V = lib.x, lib.y, lib.U, lib.V
SIG = (1, 2, 3, 7)

CASES = [
 ("identity",             x, y),
 ("shear (x,y+x^3)",      x, y+x**3),
 ("aut (x+y^2,...)",      x+y**2, y+(x+y**2)**2),
 ("F_2",                  x, x*y**2+y),
 ("F_3",                  x, x*y**3+y),
 ("F_5",                  x, x*y**5+y),
 ("(x, x^2y^3+y)",        x, x**2*y**3+y),
 ("(x, x^3y^2+y)",        x, x**3*y**2+y),
 ("(x, x^2y^3+2xy^2+y)",  x, x**2*y**3+2*x*y**2+y),
 ("(x, y^3+xy)",          x, y**3+x*y),
 ("(x, y^2)",             x, y**2),
 ("(xy, x)",              x*y, x),
 ("Briancon-like (x,y+x^4y^6)", x, y+x**4*y**6),
]
hdr = "%-26s %3s %3s | %3s %3s %3s | %5s %5s %5s | %s"
print(hdr % ('case (after sigma)','nP','nQ','N','dU R','dV R','dUR0','dVR0','degR0','lead U^nQ, V^nP x-free?'))
for name, P, Q in CASES:
    Ps, Qs = lib.coords_change(P, Q, SIG)
    d = lib.resultant_data(Ps, Qs)
    R, R0, N = d['R'], d['R0'], d['N']
    nP, nQ = d['degyP'], d['degyQ']
    RU = sp.Poly(R, U); RV = sp.Poly(R, V)
    cU = sp.expand(RU.nth(RU.degree())); cV = sp.expand(RV.nth(RV.degree()))
    ok = (sp.degree(cU, x) <= 0) and (sp.degree(cV, x) <= 0)
    dUR0 = sp.degree(R0, U) if R0 != 0 else -1
    dVR0 = sp.degree(R0, V) if R0 != 0 else -1
    tot = sp.Poly(R0, U, V).total_degree() if R0.free_symbols & {U, V} else 0
    print(hdr % (name, nP, nQ, N, sp.degree(R, U), sp.degree(R, V),
                 dUR0, dVR0, tot, str(ok)))
print()
print("bound check  deg_U R_0 <= nQ-1 and deg_V R_0 <= nP-1 (for N>=1):")
for name, P, Q in CASES:
    Ps, Qs = lib.coords_change(P, Q, SIG)
    d = lib.resultant_data(Ps, Qs)
    R0, nP, nQ = d['R0'], d['degyP'], d['degyQ']
    dU = sp.degree(R0, U) if (R0.free_symbols & {U}) else 0
    dV = sp.degree(R0, V) if (R0.free_symbols & {V}) else 0
    print("  %-26s dU=%s <= %s : %s   dV=%s <= %s : %s" %
          (name, dU, nQ-1, dU <= nQ-1, dV, nP-1, dV <= nP-1))
