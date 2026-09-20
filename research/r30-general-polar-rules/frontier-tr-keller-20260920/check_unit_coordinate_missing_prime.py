"""Independent oracle for Claim A / B0 packets.

Predictions, stated before execution:
  (1) J(p0 + x*P1, q0 + x*Q1) is identically divisible by x.
  (1b) J(P0(x)+(x-x0)R, Q0(x)+(x-x0)S) vanishes at x=x0.
  (2) On F_m, the escaping substitution x = -y**(1-m) cancels the two
      leading terms of Q, and J is nonconstant.
  (3) The triangular automorphism (x, y+x**2) has J=1 and both inverse
      compositions.
"""

from sympy import symbols, Function, diff, simplify, Poly


def check_global_factor():
    x, y = symbols("x y")
    p0, q0 = symbols("p0 q0")
    P1 = Function("P1")
    Q1 = Function("Q1")
    P = p0 + x * P1(x, y)
    Q = q0 + x * Q1(x, y)
    J = simplify(diff(P, x) * diff(Q, y) - diff(P, y) * diff(Q, x))
    J_at_zero = simplify(J.subs(x, 0))
    P1p = 3 * x * y + y**2 + 5
    Q1p = x**2 + 7 * y
    Pp = 2 + x * P1p
    Qp = -1 + x * Q1p
    Jp = simplify(diff(Pp, x) * diff(Qp, y) - diff(Pp, y) * diff(Qp, x))
    divisible = Poly(Jp, x).as_expr().subs(x, 0) == 0
    return {
        "symbolic_vanishes": J_at_zero == 0,
        "instance_divisible": bool(divisible),
    }


def check_shifted_factor():
    x, y, x0 = symbols("x y x0")
    P0 = Function("P0")
    Q0 = Function("Q0")
    R = Function("R")
    S = Function("S")
    P = P0(x) + (x - x0) * R(x, y)
    Q = Q0(x) + (x - x0) * S(x, y)
    J = simplify(diff(P, x) * diff(Q, y) - diff(P, y) * diff(Q, x))
    J_at = simplify(J.subs(x, x0))
    Pp = (3 * x + 1) + (x - 2) * (y**2 + x)
    Qp = x**2 + (x - 2) * (5 * y + 1)
    Jp = simplify(diff(Pp, x) * diff(Qp, y) - diff(Pp, y) * diff(Qp, x))
    return {
        "symbolic_vanishes": J_at == 0,
        "instance_vanishes": simplify(Jp.subs(x, 2)) == 0,
    }


def check_Fm(m=3):
    x, y = symbols("x y")
    P = x
    Q = x * y**m + y
    J = simplify(diff(P, x) * diff(Q, y) - diff(P, y) * diff(Q, x))
    cancelled = simplify(Q.subs(x, -y ** (1 - m)))
    return {
        "J_is_constant": J.free_symbols == set(),
        "leading_cancelled_to_zero": cancelled == 0,
    }


def check_automorphism():
    x, y = symbols("x y")
    P = x
    Q = y + x**2
    J = simplify(diff(P, x) * diff(Q, y) - diff(P, y) * diff(Q, x))
    U, V = symbols("U V")
    g1 = U
    g2 = V - U**2
    forward = (simplify(g1.subs({U: P, V: Q}) - x), simplify(g2.subs({U: P, V: Q}) - y))
    backward = (
        simplify(P.subs({x: g1, y: g2}) - U),
        simplify(Q.subs({x: g1, y: g2}) - V),
    )
    return {
        "J_is_one": J == 1,
        "g1_P_Q_eq_x": forward[0] == 0,
        "g2_P_Q_eq_y": forward[1] == 0,
        "P_g_eq_U": backward[0] == 0,
        "Q_g_eq_V": backward[1] == 0,
    }


def main():
    print("PREDICTION (1): J(p0+x P1, q0+x Q1) vanishes at x=0.")
    print("PREDICTION (1b): J(P0+(x-x0)R, Q0+(x-x0)S) vanishes at x=x0.")
    print("PREDICTION (2): F_m escaping sub cancels Q; J nonconstant.")
    print("PREDICTION (3): (x, y+x^2) is a degree-one Keller automorphism.")
    r1 = check_global_factor()
    r1b = check_shifted_factor()
    r2 = check_Fm(3)
    r2b = check_Fm(2)
    r3 = check_automorphism()
    print("RESULT (1):", r1)
    print("RESULT (1b):", r1b)
    print("RESULT (2 m=3):", r2)
    print("RESULT (2 m=2):", r2b)
    print("RESULT (3):", r3)
    ok = (
        r1["symbolic_vanishes"]
        and r1["instance_divisible"]
        and r1b["symbolic_vanishes"]
        and r1b["instance_vanishes"]
        and (not r2["J_is_constant"])
        and r2["leading_cancelled_to_zero"]
        and (not r2b["J_is_constant"])
        and r2b["leading_cancelled_to_zero"]
        and r3["J_is_one"]
        and r3["g1_P_Q_eq_x"]
        and r3["g2_P_Q_eq_y"]
        and r3["P_g_eq_U"]
        and r3["Q_g_eq_V"]
    )
    print("PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
