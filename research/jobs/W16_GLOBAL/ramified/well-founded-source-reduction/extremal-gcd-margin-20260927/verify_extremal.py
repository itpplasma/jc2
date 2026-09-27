#!/usr/bin/env python3
"""Exact falsifiers for the W16 extremal two-pole exclusion.

Up to seven local processes run computational checks, NOT independent AI reviews.
The proof supplies the unbounded quantifiers; finite samples do not.
Requires Python >= 3.10 and SymPy. Run from this file's directory.
"""
from __future__ import annotations
import hashlib
import json
import math
import os
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import sympy as s


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def valuation(expr: s.Expr, variable: s.Symbol) -> int:
    terms = s.Add.make_args(s.expand(expr))
    if terms == (s.S.Zero,):
        raise ValueError("Zero has no finite valuation")
    return min(int(term.as_powers_dict().get(variable, 0)) for term in terms)


def sigma(q: int, e: int, support: list[int]) -> tuple[int, int]:
    gcd_now, contact = q, 0
    for exponent in sorted(set(support)):
        gcd_next = math.gcd(gcd_now, exponent)
        contact += (gcd_now - gcd_next) * exponent
        gcd_now = gcd_next
    return gcd_now * (q + e) + contact, gcd_now


def symbolic_identity() -> dict:
    u, v, z, a, b, c, f = s.symbols("u v z a b c f")
    x = v**-2
    y = a*v**-3 + b*v**-1 + c*v + f*v**3 + u*v**3*z
    h = y**2 - a*a*x**3 - 2*a*b*x**2 - (b*b+2*a*c)*x - 2*a*f-2*b*c
    expected = (2*a*u*z + (c*c+2*b*f)*v**2 + 2*b*u*v**2*z
                + 2*c*f*v**4 + 2*c*u*v**4*z + f*f*v**6
                + 2*f*u*v**6*z + u*u*v**6*z*z)
    require(s.expand(h-expected) == 0, "all-parameter H identity")
    require(s.expand(h-expected-2*a*u*z) != 0, "mutation must fail")
    return {"checks": 2, "scope": "one identity before substituting v=u**d; all coefficients symbolic"}


def support_filter() -> dict:
    count = 0
    for d in range(2, 25):
        supports = [[-3*d, m] for m in range(-3*d+1, 3*d+1) if m % d]
        supports += [list(range(-3*d, 3*d+1)), [-3*d, -d+1, d+1, 3*d-1]]
        for support in supports:
            value, g = sigma(2*d, d+1, support)
            require(g < d and value <= 2*g-d <= 0, "nonphase support sign bound")
            count += 1
    for d in range(1, 25):
        value, g = sigma(2*d, d+1, [-3*d, -d, d, 3*d])
        require((value, g) == (d, d), "four-term phase has last-key value one")
        value, g = sigma(2*d, d+2, [-3*d, 3*d+1])
        require((value, g) == (d+1, 1), "one-more-ramification control")
        count += 2
    return {"checks": count, "scope": "finite gcd-tower falsifiers, including composite d; not the sign theorem"}


def normal_form() -> dict:
    u, z = s.symbols("u z")
    count = 0
    for d in range(1, 9):
        x, y = u**(-2*d), u**(-3*d)+u**(3*d+1)*z
        h = 2*u*z + u**(6*d+2)*z*z
        require(s.expand(y*y-x**3-h) == 0, "H specialization")
        for i, j, k in [(0,0,0),(1,0,0),(0,1,0),(0,0,1),(1,0,2*d),(0,1,3*d)]:
            require(valuation(x**i*y**j*h**k, u) == -2*d*i-3*d*j+k, "monomial order")
            count += 1
        # Three tied order-zero terms have different powers of z, not cancelling constants.
        f = 1+x*h**(2*d)+y*h**(3*d)
        require(valuation(f, u) == 0, "tied-term leading coefficient")
        count += 2
    x, y, t, a, b, c, f = s.symbols("x y t a b c f")
    cubic = a*a*x**3+2*a*b*x**2+(b*b+2*a*c)*x+2*a*f+2*b*c
    for d in range(1, 9):
        v, w = x*t**(2*d), y*t**(3*d)
        rhs = (a*a*v**3+2*a*b*t**(2*d)*v*v+(b*b+2*a*c)*t**(4*d)*v
               +(2*a*f+2*b*c)*t**(6*d)+t**(6*d+1))
        require(s.expand(w*w-rhs-t**(6*d)*(y*y-cubic-t)) == 0, "presentation identity")
        count += 1
    return {"checks": count, "scope": "full finite Laurent expansions and exact generator relation"}


def jacobian_factor() -> dict:
    x, y = s.symbols("x y")
    h, a, b = [s.Function(name)(x,y) for name in ["H","U","V"]]
    def jac(p: s.Expr, q: s.Expr) -> s.Expr:
        return s.diff(p,x)*s.diff(q,y)-s.diff(p,y)*s.diff(q,x)
    rhs = h*(a*jac(h,b)+b*jac(a,h)+h*jac(a,b))
    require(s.expand(jac(h*a,h*b)-rhs) == 0, "universal product identity")
    require(jac(x,y) == 1, "positive source control")
    require(s.expand(jac(h*a,h*b)-rhs-h) != 0, "mutated identity")
    return {"checks": 3, "scope": "symbolic full derivatives, no degree bound on U or V"}


def next_layer_control() -> dict:
    u, z, x, t = s.symbols("u z x t")
    count = 0
    for d in range(1, 9):
        y = u**(-3*d)+u**(3*d+1)+u**(3*d+2)*z
        h = 2*u+2*u*u*z+u**(6*d+2)*(1+u*z)**2
        require(s.expand(y*y-u**(-6*d)-h) == 0, "next-layer H")
        k = s.expand(u**(-2*d)*h**(2*d)-2**(2*d))
        require(valuation(h,u) == 1 and valuation(k,u) == 1, "next-layer orders")
        lead = s.expand(k).coeff(u,1)
        require(lead == 2*d*2**(2*d)*z, "next-layer transcendental slope")
        # The quotient calculation is exact, not a local jet condition.
        remainder = (x*(x*t**(2*d)-2**(2*d))**(2*d)).subs(t,0)
        require(s.expand(remainder-2**(4*d*d)*x) == 0, "nonconstant reduction modulo H")
        if d == 1:
            require(valuation(u**(-2*d)*k**(2*d),u) == 0, "full regular F control")
            count += 1
        count += 4
    return {"checks": count, "scope": "exact non-Keller controls defeat automatic extension to e=d+2"}


def arithmetic_bounds() -> dict:
    count, excluded = 0, 0
    for e in range(2, 61):
        survivors = 0
        for d in range(1,e):
            for a in range(2, (2*e-1)//d+1):
                for b in range(a+1, (3*e-1)//d+1):
                    ell = a*b-a-b
                    if math.gcd(a,b) != 1 or d*ell >= e:
                        continue
                    if e == d+1:
                        require((a,b) == (2,3), "only extremal pole ratio")
                        excluded += 1
                        continue
                    q, r = d*a, d*b
                    require(e >= 3 and d <= e-2, "new gcd margin")
                    require(q <= 2*e-4 and r <= 3*e-6, "new pole bounds")
                    require(q+e+r <= 6*e-10, "new beta-degree bound")
                    survivors += 1
                    count += 1
        require(e != 2 or survivors == 0, "no e=2 two-pole terminal")
    return {"checks": count+excluded, "excluded_controls": excluded,
            "scope": "bounded arithmetic corroboration only; inequalities proved in the note"}


def finite_local_controls() -> dict:
    u, c, a, t = s.symbols("u c a t")
    count = 0
    for g in range(1,9):
        r, beta = 2*g-1, s.Rational(2*g-1,2)
        aa = c**(2*g)+u*c
        bb = sum(s.binomial(beta,k)*u**k*c**((g-k)*r) for k in range(g+1))
        j = s.expand(s.diff(aa,u)*s.diff(bb,c)-s.diff(aa,c)*s.diff(bb,u))
        require(s.expand(j+g*s.binomial(beta,g)*u**g) == 0, "sharp finite-map Jacobian")
        pg = sum(s.binomial(beta,k)*t**(g-k)*(a-t)**k for k in range(g+1))
        require(s.expand(pg.subs({a:aa,t:c**(2*g)}, simultaneous=True)-bb*c**g) == 0,
                "finite-map monic identity")
        lead = s.expand(pg).coeff(t,g)
        require(lead != 0 and s.binomial(beta,g) != 0, "two integrality leading constants")
        for polynomial in [aa,bb]:
            for (i,j), coefficient in s.Poly(polynomial,u,c).terms():
                require((i-(g+1)*j) % g == 0, "quotient invariance")
        # With w=1/u and c=w**(q+e)*y+beta_chart(w), c has w-order >=1.
        require(all((g-k)*r-k >= g for k in range(g)), "all other source-end terms regular")
        require(s.Poly(bb,u,c).coeff_monomial(u**g) != 0, "unavoidable retained pole")
        count += 6
    return {"checks": count, "scope": "finite local maps are not actual W16 sources; retained pole verified"}


GROUPS = [symbolic_identity, support_filter, normal_form, jacobian_factor,
          next_layer_control, arithmetic_bounds, finite_local_controls]


def run_group(index: int) -> tuple[str, dict]:
    return GROUPS[index].__name__, GROUPS[index]()


def main() -> None:
    workers = min(7, os.cpu_count() or 1)
    with ProcessPoolExecutor(max_workers=workers) as pool:
        results = dict(pool.map(run_group, range(len(GROUPS))))
    script = Path(__file__).read_bytes()
    result = {"status": "PASS", "review_status": "AUTHOR_ONLY_NOT_INDEPENDENT_REVIEW",
              "processes": workers, "groups": results,
              "sympy_version": s.__version__,
              "script_sha256": hashlib.sha256(script).hexdigest(),
              "script_git_blob": hashlib.sha1(b"blob "+str(len(script)).encode()+b"\0"+script).hexdigest(),
              "interpretation": "Exact identities and hostile finite controls, not JC2 closure or a degree cutoff."}
    Path(__file__).with_name("extremal_checks.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2))


if __name__ == "__main__":
    main()
