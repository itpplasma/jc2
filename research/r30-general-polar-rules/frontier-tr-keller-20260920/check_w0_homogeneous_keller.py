"""Independent oracle for packet 03 (W=0 homogeneous Keller).

Predictions, stated before execution:
  (1) Euler identities for (a x, b y).
  (2) J(a x, b y)=a*b and J(a y, b x)=-a*b.
  (3) Type-1 brace; factors 1+alpha0*q+beta0*p never zero off (0,0).
  (4) F_m has nonconstant J; (x,y) has J=1.
  (5) Monomial pair J = (ad-bc) x^{a+c-1} y^{b+d-1}.
"""

from sympy import symbols, diff, simplify, Poly


def jacobian(P, Q, x, y):
    return simplify(diff(P, x) * diff(Q, y) - diff(P, y) * diff(Q, x))


def check_euler_linear():
    x, y, a, b, alpha, beta = symbols("x y a b alpha beta")
    P = a * x
    Q = b * y
    m = alpha
    n = -beta
    left1 = simplify(m * P * diff(Q, x) - n * Q * diff(P, x))
    left2 = simplify(m * P * diff(Q, y) - n * Q * diff(P, y))
    return {
        "id1": simplify(left1 - beta * a * b * y) == 0,
        "id2": simplify(left2 - alpha * a * b * x) == 0,
        "J_is_ab": simplify(jacobian(P, Q, x, y) - a * b) == 0,
    }


def check_swap_linear():
    x, y, a, b = symbols("x y a b")
    return {"J_swap": simplify(jacobian(a * y, b * x, x, y) + a * b) == 0}


def check_type1_formula():
    x, y, t = symbols("x y t")
    u = x * y
    psi = Poly("2 + 3*t + 5*t**2", t).as_expr().subs(t, u)
    rho = Poly("7 + 11*t", t).as_expr().subs(t, u)
    J = jacobian(x * psi, y * rho, x, y)
    psi_t = diff(Poly("2 + 3*t + 5*t**2", t).as_expr(), t).subs(t, u)
    rho_t = diff(Poly("7 + 11*t", t).as_expr(), t).subs(t, u)
    brace = simplify(psi * rho + u * (psi * rho_t + rho * psi_t))
    ok_formula = simplify(J - brace) == 0
    factors_ok = True
    for p in range(0, 4):
        for q in range(0, 4):
            fac = 1 + q + p
            if (p, q) != (0, 0) and fac == 0:
                factors_ok = False
            if (p, q) == (0, 0) and fac != 1:
                factors_ok = False
    factors23 = all((1 + 2 * q + 3 * p) != 0 for p in range(0, 6) for q in range(0, 6))
    return {
        "formula_matches_J": ok_formula,
        "factors_11_never_zero": factors_ok,
        "factors_23_never_zero": factors23,
        "J_not_constant": J.free_symbols != set(),
    }


def check_type1_u_x2y():
    x, y = symbols("x y")
    u = x**2 * y
    psi = 4 + u
    rho = 3
    J = jacobian(x * psi, y * rho, x, y)
    brace = simplify(psi * rho + u * (0 + 2 * rho * 1))
    return {"formula_u_x2y": simplify(J - brace) == 0}


def check_Fm_and_auto():
    x, y = symbols("x y")
    r = {}
    for m in (2, 3, 5):
        J = jacobian(x, x * y**m + y, x, y)
        r[f"F_{m}_nonconst"] = J.free_symbols != set()
    r["auto_J_one"] = jacobian(x, y + x**2, x, y) == 1
    r["id_J_one"] = jacobian(x, y, x, y) == 1
    return r


def check_monomial_jacobian():
    x, y = symbols("x y")
    J = jacobian(x**3 * y, x * y**2, x, y)
    expected = (3 * 2 - 1 * 1) * x ** (3 + 1 - 1) * y ** (1 + 2 - 1)
    return {
        "monomial_formula": simplify(J - expected) == 0,
        "xy_pair": jacobian(x, y, x, y) == 1,
        "yx_pair": jacobian(y, x, x, y) == -1,
    }


def check_type2_not_constant():
    x, y = symbols("x y")
    u = x * y
    J = jacobian(x * y * (1 + u), u, x, y)
    return {"type2_J_zero_or_nonconst": (J == 0) or (J.free_symbols != set())}


def main():
    r1 = check_euler_linear()
    r2 = check_swap_linear()
    r3 = check_type1_formula()
    r3b = check_type1_u_x2y()
    r4 = check_Fm_and_auto()
    r5 = check_monomial_jacobian()
    r6 = check_type2_not_constant()
    print("RESULT (1):", r1)
    print("RESULT (2):", r2)
    print("RESULT (3):", r3, r3b)
    print("RESULT (4):", r4)
    print("RESULT (5):", r5)
    print("RESULT (6):", r6)
    ok = (
        r1["id1"] and r1["id2"] and r1["J_is_ab"] and r2["J_swap"]
        and r3["formula_matches_J"] and r3["factors_11_never_zero"]
        and r3["factors_23_never_zero"] and r3["J_not_constant"]
        and r3b["formula_u_x2y"]
        and r4["F_2_nonconst"] and r4["F_3_nonconst"] and r4["F_5_nonconst"]
        and r4["auto_J_one"] and r4["id_J_one"]
        and r5["monomial_formula"] and r5["xy_pair"] and r5["yx_pair"]
        and r6["type2_J_zero_or_nonconst"]
    )
    print("PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
