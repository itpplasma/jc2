"""
Part 3a (CONTROL): graded C x C* pair P0=u^2, Q0=u^3+lam*f/u. Show it
produces no N-datum: it is not even a polynomial pair on X=A^2_(f,u), which
is the s.1 anchor every twig-datum computation above depends on.

Part 3b (Lemma L0 window): for the escaping-shape branch (m1=0,m2=1), P(0,u)
is forced constant (dPmax=0) and Q(0,u) has degree exactly 1 (dQmax=1) for
EVERY h in {7,8,9} (p3=4,q3=6 depend only on m2). R(0,u)=P^3-lambda*Q^2 then
has D=deg_u R(0,u)=2 with no cancellation (3*dP=0 != 2*dQ=2). Check for which
h the K7 Lemma L0 hypothesis 19*D>5*h holds.
"""
import sympy as sp

def control_check():
    f, u, lam = sp.symbols('f u lam')
    P0 = u**2
    Q0 = u**3 + lam*f/u
    # is Q0 a polynomial in f,u?
    Q0_poly = sp.together(Q0)
    is_poly = sp.Poly(Q0, u, f, domain='QQ[lam]') if Q0.is_polynomial(u, f) else None
    print("Q0 =", Q0, " is_polynomial(f,u):", Q0.is_polynomial(f, u))
    # Jacobian (formal, ignoring the pole) to reproduce the cited J=-2*lam
    J = sp.diff(P0, f) * sp.diff(Q0, u) - sp.diff(P0, u) * sp.diff(Q0, f)
    J = sp.simplify(J)
    print("Formal Jacobian P0_f*Q0_u - P0_u*Q0_f =", J, "(matches cited -2*lam)")
    print("CONCLUSION: Q0 has a genuine pole at u=0 (term lam*f/u), so (P0,Q0) is")
    print("not a pair in C[f,u]; the whole (f,u)-affine-chart / twig setup (X=A^2_(f,u),")
    print("monomial v_N=(4,-19), v_E3=(1,-5), NQ(i)) does not apply. No twig, no z/z',")
    print("no in_N P, no N-datum -- the control is void at the s.1 anchor, matching")
    print("bl1/bl2's cited failure line exactly, confirmed here independently.")

def L0_window():
    print("\nLemma L0 window check (branch m1=0,m2=1: dP=0, dQ=1, D=2, no cancellation):")
    for h in range(5, 12):
        D = 2
        holds = 19 * D > 5 * h
        print(f"  h={h}: 19*D={19*D} vs 5*h={5*h}  19D>5h: {holds}")

if __name__ == "__main__":
    control_check()
    L0_window()
