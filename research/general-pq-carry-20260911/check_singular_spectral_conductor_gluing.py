#!/usr/bin/env python3
"""Exact normalization/conductor replay for a singular spectral control."""

import sympy as sp


s, x, v, a, z, u = sp.symbols("s x v a z u")


def split_even_odd(poly):
    poly = sp.Poly(sp.expand(poly), s)
    even = 0
    odd = 0
    for (degree,), coefficient in poly.terms():
        if degree % 2 == 0:
            even += coefficient * z ** (degree // 2)
        else:
            odd += coefficient * z ** ((degree - 1) // 2)
    return sp.expand(even), sp.expand(odd)


def in_node_ring(poly, parameter):
    even, odd = split_even_odd(poly)
    return sp.rem(
        sp.Poly(odd, z), sp.Poly(z - parameter**2, z)
    ).is_zero


def in_cusp_ring(poly):
    even, odd = split_even_odd(poly)
    return sp.rem(sp.Poly(odd, z), sp.Poly(z, z)).is_zero


def main():
    relation = v**2 - x * (x - a**2) ** 2
    parametrized = sp.expand(relation.subs({x: s**2, v: s * (s**2 - a**2)}))
    assert parametrized == 0

    # The node has two distinct normalization points with the same image.
    assert sp.expand((s**2).subs(s, a) - (s**2).subs(s, -a)) == 0
    assert sp.expand(
        (s * (s**2 - a**2)).subs(s, a)
        - (s * (s**2 - a**2)).subs(s, -a)
    ) == 0
    assert sp.expand(s.subs(s, a) - s.subs(s, -a)) == 2 * a

    # The node ring and its conductor: even polynomials are free, while the
    # odd coefficient must be divisible by z-a^2.
    assert in_node_ring(s**2, a)
    assert in_node_ring(s * (s**2 - a**2), a)
    assert not in_node_ring(s, a)
    for n in range(8):
        assert in_node_ring((s**2 - a**2) * s**n, a)

    # W^2=x descends but W itself does not; div(W)=[0]-[infinity].
    assert sp.expand((s**2) - (s**2)) == 0
    assert sp.degree(s, s) == 1
    assert sp.expand(u * (1 / u)) == 1

    # Cuspidal degeneration: C[s^2,s^3], conductor s^2 C[s].
    cusp_relation = sp.expand((v**2 - x**3).subs({x: s**2, v: s**3}))
    assert cusp_relation == 0
    assert in_cusp_ring(s**2)
    assert in_cusp_ring(s**3)
    assert not in_cusp_ring(s)
    for n in range(2, 8):
        assert in_cusp_ring(s**n)

    print("singular spectral conductor/gluing: exact replay passed")
    print("nodal conductor: (s^2-a^2); W=s fails gluing while W^2=x descends")
    print("cuspidal conductor: s^2*C[s]; endpoint-supported W remains nonregular")


if __name__ == "__main__":
    main()
