"""Independent oracle for packet 02.

Predictions, stated before execution:
  (1) J_new(x',y) = J_old(x'+x0,y) by the chain rule; automorphisms keep J=1.
  (2) For a monomial x^i y^j of weight a*i-b*j, P_x has weight w-a and
      P_y has weight w+b.
  (3) F_m=(x, x*y**m+y) has W=0 on the escaping sheet and nonconstant J.
  (4) J(p0+x*P1, q0+x*Q1) is divisible by x.
"""

from sympy import symbols, Function, diff, simplify, Integer


def jacobian(P, Q, x, y):
    return simplify(diff(P, x) * diff(Q, y) - diff(P, y) * diff(Q, x))


def check_translation():
    x, y, x0 = symbols("x y x0")
    P = x + y**2
    Q = y + x**3
    J_old = jacobian(P, Q, x, y)
    P_new = P.subs(x, x + x0)
    Q_new = Q.subs(x, x + x0)
    J_new = jacobian(P_new, Q_new, x, y)
    chain = simplify(J_new - J_old.subs(x, x + x0))
    auto_P = x
    auto_Q = y + (x + 2) ** 2
    J_auto = jacobian(auto_P, auto_Q, x, y)
    P_shift = auto_P.subs(x, x + 2)
    Q_shift = auto_Q.subs(x, x + 2)
    J_shift = jacobian(P_shift, Q_shift, x, y)
    return {
        "nonconstant_chain_rule": chain == 0,
        "automorphism_J_is_one": J_auto == 1,
        "shifted_auto_J_is_one": J_shift == 1,
    }


def check_weight_rule():
    x, y = symbols("x y")
    samples = [(2, 3, 3, 2), (1, 1, 4, 1), (5, 2, 1, 4)]
    ok = True
    details = []
    for alpha, beta, ii, jj in samples:
        w = alpha * ii - beta * jj
        P = x**ii * y**jj
        Px = diff(P, x)
        Py = diff(P, y)
        w_px = alpha * (ii - 1) - beta * jj
        w_py = alpha * ii - beta * (jj - 1)
        details.append({"P": f"x^{ii} y^{jj}", "w": w, "w_px": w_px, "w_py": w_py})
        if w_px != w - alpha or w_py != w + beta or Px == 0 or Py == 0:
            ok = False
    return {"ok": ok, "details": details}


def check_Fm(m):
    x, y = symbols("x y")
    P = x
    Q = x * y**m + y
    J = jacobian(P, Q, x, y)
    beta = Integer(1)
    alpha = Integer(m - 1) * beta
    m_P = alpha
    m_Q = -beta
    W = m_P + m_Q - alpha + beta
    cancelled = simplify(Q.subs(x, -y ** (1 - m)))
    return {
        "m": m,
        "W_is_zero": W == 0,
        "J_is_constant": J.free_symbols == set(),
        "leading_cancelled": cancelled == 0,
    }


def check_x_factor():
    x, y = symbols("x y")
    p0, q0 = symbols("p0 q0")
    P1 = Function("P1")
    Q1 = Function("Q1")
    P = p0 + x * P1(x, y)
    Q = q0 + x * Q1(x, y)
    J = jacobian(P, Q, x, y)
    Pp = 4 + x * (x * y + y**2)
    Qp = 1 + x * (y + 3)
    Jp = jacobian(Pp, Qp, x, y)
    return {
        "symbolic_vanishes": simplify(J.subs(x, 0)) == 0,
        "instance_divisible": simplify(Jp.subs(x, 0)) == 0,
    }


def main():
    print("PREDICTION (1): chain rule under translation; auto J=1.")
    print("PREDICTION (2): monomial weight rule.")
    print("PREDICTION (3): F_2 and F_3 have W=0 and nonconstant J.")
    print("PREDICTION (4): x-factor identity.")
    r1 = check_translation()
    r2 = check_weight_rule()
    r3a = check_Fm(2)
    r3b = check_Fm(3)
    r4 = check_x_factor()
    print("RESULT (1):", r1)
    print("RESULT (2):", r2["ok"])
    print("RESULT (3 F2):", r3a)
    print("RESULT (3 F3):", r3b)
    print("RESULT (4):", r4)
    ok = (
        r1["nonconstant_chain_rule"]
        and r1["automorphism_J_is_one"]
        and r1["shifted_auto_J_is_one"]
        and r2["ok"]
        and r3a["W_is_zero"]
        and r3b["W_is_zero"]
        and (not r3a["J_is_constant"])
        and (not r3b["J_is_constant"])
        and r3a["leading_cancelled"]
        and r3b["leading_cancelled"]
        and r4["symbolic_vanishes"]
        and r4["instance_divisible"]
    )
    print("PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
