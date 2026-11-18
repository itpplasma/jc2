"""Check the polynomial comparisons and contact orders at their actual boundary primes."""

from sympy import Poly, Rational, cancel, diff, expand, series, symbols


def jacobian(first, second, x, y):
    return diff(first, x) * diff(second, y) - diff(first, y) * diff(second, x)


def degree_over_parameter(expr, variable, parameter):
    top, bottom = cancel(expr).as_numer_denom()
    domain = f"QQ({parameter})"
    numerator = Poly(top, variable, domain=domain)
    denominator = Poly(bottom, variable, domain=domain)
    assert numerator.gcd(denominator).degree() == 0
    return max(numerator.degree(), denominator.degree())


def sharp_contact(q):
    x, y, hvar, H, tau = symbols("x y h H tau")
    z = x**q * y - 1
    h = x * z
    first = h**2 - x
    second = y * z
    assert expand(jacobian(first, second, x, y).subs(y, 0)) == 1 - 2*x
    chart_x = hvar**2 - H
    chart = {x: chart_x, y: (chart_x + hvar) / chart_x**(q+1)}
    assert cancel(first.subs(chart, simultaneous=True) - H) == 0
    target = second.subs(chart, simultaneous=True)
    assert degree_over_parameter(target, hvar, H) == 2*q + 4
    assert cancel(target.subs(hvar, 1/tau) / tau**(2*q+1)).subs(tau, 0) == 1
    # At t=tau^2 the two conjugates have contact one and three with an independent arc.
    branch = series(tau * (1 + H*tau**2)**Rational(1, 2), tau, 0, 5).removeO()
    arc = tau + symbols("u") * tau**3
    contacts = []
    for conjugate in (branch, -branch):
        difference = Poly(arc - conjugate, tau)
        contacts.append(min(power for (power,) in difference.monoms()))
    assert sorted(contacts) == [1, 3]


def five_sheets():
    x, y, hvar, t = symbols("x y h t")
    h = x * (x**2*y - 1)
    extra = y + x*y**2
    p = h**2 + extra
    q = p**2 + h
    det = jacobian(p, q, x, y)
    assert expand(det.subs(y, 0)) == 1
    assert expand(det.subs(x, 1)) == 1 - y - 5*y**2
    assert cancel(q - p**2 - h) == cancel(p - h**2 - extra) == 0
    y_on_chart = (x + hvar) / x**3
    target = extra.subs(y, y_on_chart)
    assert degree_over_parameter(target, x, hvar) == 5
    assert cancel(target.subs(x, 1/t) / t**2).subs(t, 0) == 1


if __name__ == "__main__":
    for exponent in (2, 3, 7):
        sharp_contact(exponent)
    five_sheets()
    print("Verified ramification, conjugate contacts and the five-sheet comparison.")
