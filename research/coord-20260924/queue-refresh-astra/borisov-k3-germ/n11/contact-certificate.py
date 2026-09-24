#!/usr/bin/env python3
"""Exact orbit/contact recurrence for the conditional N=11 obstruction."""
from functools import lru_cache

MUS = (16, 18, 20, 22, 24, 28, 30)


def degree_cost(m, q):
    """Ceiling of the reviewed quartic-jet valuation lower bound divided by 4."""
    L = min(3 * q + m, q + 7 * m, 16 * m)
    return (L + 3) // 4


def legal_atom(s, m, q):
    """Orbit congruences plus the exact unique-initial-term divisibility."""
    if q <= m:
        return False
    if s == 1 and (m % 2 == 0 or q % 4 != m % 4):
        return False
    if s == 2 and (m % 2 == 0 or q % 2 != 1):
        return False
    if q < 3 * m and (3 * q + m) % 4:
        return False
    return True


def orbit_patterns(total_multiplicity):
    """All multisets of full scalar orbits with the specified total multiplicity."""
    atoms = tuple(
        (s, m)
        for s in (1, 2, 4)
        for m in range(1, total_multiplicity // s + 1)
        if s == 4 or m % 2 == 1
    )
    out = []

    def extend(start, left, chosen):
        if left == 0:
            out.append(tuple(chosen))
            return
        for i in range(start, len(atoms)):
            s, m = atoms[i]
            if s * m <= left:
                extend(i, left - s * m, chosen + [(s, m)])

    extend(0, total_multiplicity, [])
    return tuple(out)


def allocation_min(pattern, total_contact):
    """Exact recurrence over the finite range 0 <= contact <= total_contact."""
    @lru_cache(None)
    def solve(i, remaining):
        if i == len(pattern):
            return (0, ()) if remaining == 0 else None
        s, m = pattern[i]
        best = None
        for q in range(m + 1, remaining // s + 1):
            if not legal_atom(s, m, q):
                continue
            tail = solve(i + 1, remaining - s * q)
            if tail is None:
                continue
            candidate = (s * degree_cost(m, q) + tail[0], (q,) + tail[1])
            if best is None or candidate < best:
                best = candidate
        return best

    return solve(0, total_contact)


def label(pattern):
    return ",".join(f"{s}:{m}" for s, m in pattern)


def emit_case(name, multiplicity, contact_shift, expected_min):
    patterns = orbit_patterns(multiplicity)
    print(f"{name}: total multiplicity {multiplicity}; orbit patterns {len(patterns)}")
    print("orbit(s:m) | " + " ".join(map(str, MUS)))
    minima = []
    for pattern in patterns:
        values = []
        for mu in MUS:
            contact = 4 * mu - contact_shift
            result = allocation_min(pattern, contact)
            values.append(None if result is None else result[0])
        assert all(value is not None for value in values), (name, pattern, values)
        minima.append(values)
        print(label(pattern), "|", " ".join(map(str, values)))
    column_minima = [min(row[j] for row in minima) for j in range(len(MUS))]
    assert column_minima == [expected_min] * len(MUS), (name, column_minima)
    print("minimum |", " ".join(map(str, column_minima)))

    if name == "off-aligned D group":
        pattern = ((1, 1), (1, 1), (1, 3))
        witnesses = [allocation_min(pattern, 4 * mu - 7) for mu in MUS]
        assert all(v[0] == 13 for v in witnesses)
    else:
        pattern = ((1, 1), (1, 1), (1, 7))
        witnesses = [allocation_min(pattern, 4 * mu - 3) for mu in MUS]
        assert all(v[0] == 17 for v in witnesses)
    print("minimum-witness q-tuples | " + " ".join(str(v[1]) for v in witnesses))
    print()


def main():
    emit_case("off-aligned D group", 5, 7, 13)
    emit_case("aligned D group", 9, 3, 17)


if __name__ == "__main__":
    main()
