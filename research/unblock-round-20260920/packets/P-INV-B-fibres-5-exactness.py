"""INV-B-fibres-5, part 1: polynomial exactness of Q dP + x dy, explicit primitives,
positive / negative / mutation controls.  sympy only."""
import sympy as sp

x, y = sp.symbols('x y')

def prim(A, B):
    """Explicit polynomial primitive of A dx + B dy when that form is closed.
    F = int_0^x A(t,0) dt + int_0^y B(x,u) du.   Purely formal, stays polynomial."""
    t, u = sp.symbols('t u')
    F = sp.integrate(sp.expand(A.subs({x: t, y: 0})), (t, 0, x)) \
        + sp.integrate(sp.expand(B.subs(y, u)), (u, 0, y))
    return sp.expand(F)

def is_closed(A, B):
    return sp.simplify(sp.diff(A, y) - sp.diff(B, x)) == 0

def check(name, P, Q):
    J = sp.expand(sp.diff(P, x)*sp.diff(Q, y) - sp.diff(P, y)*sp.diff(Q, x))
    A = sp.expand(Q*sp.diff(P, x) + 0)          # coefficient of dx in Q dP + x dy
    B = sp.expand(Q*sp.diff(P, y) + x)          # coefficient of dy
    curl = sp.expand(sp.diff(A, y) - sp.diff(B, x))
    print(f"[{name}]  J(P,Q) = {J}")
    print(f"   d(Q dP + x dy) = ({sp.factor(curl)}) dx^dy      (must be 0 iff J=1)")
    if curl == 0:
        R = prim(A, B)
        ok = (sp.expand(sp.diff(R, x) - A) == 0) and (sp.expand(sp.diff(R, y) - B) == 0)
        print(f"   R = {sp.factor(R)}")
        print(f"   dR == Q dP + x dy verified: {ok}; R polynomial: {sp.Poly(R, x, y).total_degree() >= 0}")
    print()

print("=== positive controls: Keller pairs (automorphisms) ===")
check("identity", x, y)
check("shear N=5", x, y + x**5)
check("triangular twist", x + y**3, y)
N = 7
check("composite aut", x + (y + x**3)**2, y + x**3)

print("=== mutation control: non-Keller, J != 1 ===")
m = 3
check("F_m=(x, x*y^m+y), m=3", x, x*y**m + y)
check("G_N=(xy, y^2)", x*y, y**2)
check("common power (H^3,H^5), H=x+y^2", (x + y**2)**3, (x + y**2)**5)

print("=== negative control for the primitive formula ===")
A, B = y, 0*x          # y dx : not closed (d = -dx^dy ... check)
print("form y dx: closed?", is_closed(A, B))
F = prim(A, B)
print("formula output F =", F, " ; dF - (y dx) =",
      sp.expand(sp.diff(F, x) - A), "dx +", sp.expand(sp.diff(F, y) - B), "dy  (nonzero => formula correctly fails)")

print()
print("=== Q5: X dY - delta*x dy exact for any polynomial map with constant Jacobian ===")
for name, (X, Y) in [("shear", (x, y + x**5)),
                     ("affine", (2*x + 3*y, x + 2*y)),
                     ("composite aut", (x + (y + x**3)**2, y + x**3)),
                     ("Keller-shaped non-aut test (x, y+x^2)", (x, y + x**2))]:
    delta = sp.expand(sp.diff(X, x)*sp.diff(Y, y) - sp.diff(X, y)*sp.diff(Y, x))
    A = sp.expand(X*sp.diff(Y, x) - delta*0)
    B = sp.expand(X*sp.diff(Y, y) - delta*x)
    curl = sp.expand(sp.diff(A, y) - sp.diff(B, x))
    S = prim(A, B) if curl == 0 else None
    okS = None if S is None else (sp.expand(sp.diff(S, x) - A) == 0 and sp.expand(sp.diff(S, y) - B) == 0)
    print(f"[{name}] delta={delta}, closed={curl==0}, S={sp.factor(S) if S is not None else None}, dS ok={okS}")
