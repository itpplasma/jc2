"""Independent, dependency-free checks for the frozen R4 passport/divisor."""

from itertools import product


N = 11
IDENTITY = tuple(range(N))


def cycle(*blocks):
    image = list(IDENTITY)
    for block in blocks:
        for i, letter in enumerate(block):
            image[letter - 1] = block[(i + 1) % len(block)] - 1
    return tuple(image)


def compose(left, right):
    """Right-to-left product: apply right, then left."""
    return tuple(left[right[i]] for i in range(N))


def inverse(p):
    q = [0] * N
    for i, j in enumerate(p):
        q[j] = i
    return tuple(q)


def cycles(p, support=None):
    support = set(range(N)) if support is None else set(support)
    seen = set()
    out = []
    for x in sorted(support):
        if x in seen:
            continue
        row = []
        y = x
        while y not in seen:
            assert y in support
            seen.add(y)
            row.append(y + 1)
            y = p[y]
        if len(row) > 1:
            out.append(tuple(row))
    return out


def orbit(seed, generators):
    seen = {seed}
    stack = [seed]
    while stack:
        x = stack.pop()
        for p in generators:
            y = p[x]
            if y not in seen:
                seen.add(y)
                stack.append(y)
    return seen


def all_cycles_including_fixed(p, support):
    # Independent restriction helper: count cycle orbits by direct iteration.
    support = set(support)
    seen = set()
    count = 0
    for x in support:
        if x in seen:
            continue
        count += 1
        y = x
        while y not in seen:
            assert y in support
            seen.add(y)
            y = p[y]
    return count


def ramification_index(p, support):
    return len(support) - all_cycles_including_fixed(p, support)


a = cycle((1, 2, 3), (4, 5, 6))
b = cycle((2, 7, 5), (3, 4, 8))
tau = [cycle((6, 10)), cycle((9, 10)), cycle((1, 6)), cycle((2, 11))]

assert compose(compose(a, b), a) == compose(compose(b, a), b)
assert sorted(map(len, cycles(a))) == [3, 3]
assert sorted(map(len, cycles(b))) == [3, 3]
assert all(sorted(map(len, cycles(q))) == [2] for q in tau)
assert set(i for i in range(N) if a[i] == i and b[i] == i) == {8, 9, 10}
assert orbit(0, [a, b]) == set(range(8))
assert orbit(0, [a, b, *tau]) == set(range(N))

ab = compose(a, b)
assert cycles(ab) == [(1, 2, 7, 6, 4, 8), (3, 5)]
whole = IDENTITY
for q in [a, b, *tau]:
    whole = compose(whole, q)
assert cycles(whole) == [(1, 10, 9, 4, 8), (2, 11, 7, 6), (3, 5)]
inf = inverse(whole)
assert sorted(map(len, cycles(inf))) == [2, 4, 5]

finite_branch_ramification = sum(
    ramification_index(p, set(range(N))) for p in [a, b, *tau]
)
infinite_branch_ramification = ramification_index(inf, set(range(N)))
assert (finite_branch_ramification, infinite_branch_ramification) == (12, 8)
assert -2 * N + finite_branch_ramification + infinite_branch_ramification == -2

o9 = {0, 1, 3, 5, 6, 7, 8, 9, 10}
o2 = {2, 4}
central_gens = [ab, *tau]
assert orbit(0, central_gens) == o9
assert orbit(2, central_gens) == o2
assert all(set(p[i] for i in o9) == o9 for p in central_gens)
assert all(set(p[i] for i in o2) == o2 for p in central_gens)
assert (ramification_index(ab, o9),
        sum(ramification_index(p, o9) for p in tau),
        ramification_index(inf, o9)) == (5, 4, 7)
assert (ramification_index(ab, o2),
        sum(ramification_index(p, o2) for p in tau),
        ramification_index(inf, o2)) == (1, 0, 1)
assert -2 * 9 + 5 + 4 + 7 == -2
assert -2 * 2 + 1 + 0 + 1 == -2
mutated_tau = [tau[0], tau[1], cycle((1, 3)), tau[3]]
assert orbit(0, [ab, *mutated_tau]) == set(range(N))

# Local divisor reconstruction from ord(v_t)=-(n+1) at 0,1 and
# ord_infinity(v_t)=1-n_infinity; e=3 and e=2 yield zeros of orders 2,1.
def marked_orders(n0, n1, ninf):
    v_t = {
        "0": -(n0 + 1),
        "1": -(n1 + 1),
        "inf": 1 - ninf,
        "E": 2,
        "Ep": 1,
    }
    t = {"0": 1, "1": 0, "inf": -1, "E": 0, "Ep": 0}
    tm1 = {"0": 0, "1": 1, "inf": -1, "E": 0, "Ep": 0}
    w = {p: -t[p] - tm1[p] - v_t[p] for p in v_t}
    aa = {p: tm1[p] + w[p] for p in v_t}
    bb = {p: t[p] + w[p] for p in v_t}
    return aa, bb, w


compositions = []
for n0, n1, ninf in product(range(1, N), repeat=3):
    if n0 + n1 + ninf == N:
        compositions.append((n0, n1, ninf))
        A, B, W = marked_orders(n0, n1, ninf)
        for div in (A, B, W):
            assert sum(div[p] for p in ("0", "1", "inf")) == 12
            assert 4 * div["E"] + 4 * div["Ep"] == -12
            assert (sum(div[p] for p in ("0", "1", "inf"))
                    + 4 * div["E"] + 4 * div["Ep"] == 0)
        assert (W["E"], W["Ep"]) == (-2, -1)
        assert (A["E"], A["Ep"]) == (-2, -1)
        assert (B["E"], B["Ep"]) == (-2, -1)

assert len(compositions) == 45
A, B, W = marked_orders(5, 4, 2)
assert tuple(W[p] for p in ("0", "1", "inf")) == (5, 4, 3)
assert tuple(A[p] for p in ("0", "1", "inf")) == (5, 5, 2)
assert tuple(B[p] for p in ("0", "1", "inf")) == (6, 4, 2)

# Divisor uniqueness at infinity agrees with the displayed G^2 H formula.
for n0, n1, ninf in compositions:
    numerator_degree = n0 + n1
    denominator_degree = 12
    assert denominator_degree - numerator_degree == ninf + 1
    vt_num_degree, vt_den_degree = 12, n0 + n1 + 2
    assert vt_den_degree - vt_num_degree == 1 - ninf

print("PASS: custom right-to-left passport, transitivity, RH, central 9+2 split")
print("PASS: mutated partner transposition destroys the central 9+2 split")
print("PASS: divisor valuations for all 45 positive pole triples summing to 11")
print("PASS: (5,4,2) zeros are W=(5,4,3), A=(5,5,2), B=(6,4,2)")
