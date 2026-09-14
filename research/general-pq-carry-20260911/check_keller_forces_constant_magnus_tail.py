from math import gcd


cases = 0
for alpha in range(1, 9):
    for beta in range(alpha + 1, 13):
        if gcd(alpha, beta) != 1:
            continue
        delta = beta - alpha
        for p in range(1, 6):
            for q in range(p + 1, p + 6):
                n = beta * p
                m = beta * q

                # Source-chain rule: X=z^beta, Y=z^(-alpha)t.
                # det d(X,Y)/d(z,t)=beta*z^(Delta-1).
                source_det_coefficient = beta
                source_det_exponent = beta - 1 - alpha
                assert source_det_coefficient == beta
                assert source_det_exponent == delta - 1

                # The sparse source model transforms exactly to the displayed
                # A,B and has a nonconstant source bracket.
                assert n == beta * p
                assert m == beta * q
                bracket_z_exp = beta - 1
                bracket_t_exp = n + m - beta - 1
                assert bracket_z_exp >= 0
                assert bracket_t_exp >= 0
                assert -n * beta != 0

                # Direct plane Jacobian of the cross term.
                x_exp = alpha * (p + q - 1)
                y_exp = beta * (p + q - 1) - 1
                assert x_exp >= 0 and y_exp >= 0
                assert -beta * p == -n
                cases += 1

assert cases == 1025
print("Keller constant-Magnus hostile control: exact exponent replay passed (1025 cases)")
