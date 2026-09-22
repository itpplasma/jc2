#!/usr/bin/env python3
"""Line passports for the mu=6 profile ((2,1),(1,1)): the C_1 meridian is a
transposition, the C_2 meridian is the identity.  For a line meeting C_1 in N
transverse points the two-writings product is a product of N transpositions
whose cycle count b must satisfy the generic-line count 2g + b = N - 4
(Riemann-Hurwitz for the degree-6 map Q|_{P=a} with one e=2 and one e=1
nonproper place over each C_1 point, none over C_2 points).

We tabulate, for each N, the achievable (b, g) with transitive generation,
and the tangent-line deficit: a line simply tangent to C_1 has at most N-2
transposition factors, hence at least 8-N cycles, while Theorem E forces
the same cycle type (b parts).  A bitangent line has at most N-4 factors.
Exhaustive over S_6, up to simultaneous conjugation by canonical relabelling.
"""
import itertools, json, hashlib

MU = 6
TRANS = [(i, j) for i in range(MU) for j in range(i + 1, MU)]


def perm_of_transposition(t):
    p = list(range(MU)); p[t[0]], p[t[1]] = t[1], t[0]
    return tuple(p)


def compose(p, q):
    return tuple(p[q[i]] for i in range(MU))


def cycles(p):
    seen, c = set(), 0
    for i in range(MU):
        if i in seen: continue
        c += 1; j = i
        while j not in seen:
            seen.add(j); j = p[j]
    return c


def connected(ts):
    adj = {i: set() for i in range(MU)}
    for a, b in ts:
        adj[a].add(b); adj[b].add(a)
    seen, todo = {0}, [0]
    while todo:
        x = todo.pop()
        for y in adj[x]:
            if y not in seen:
                seen.add(y); todo.append(y)
    return len(seen) == MU


def product_cycles(ts):
    p = tuple(range(MU))
    for t in ts:
        p = compose(perm_of_transposition(t), p)
    return cycles(p)


def table(N):
    """(b, transitive) histogram over all N-tuples of transpositions."""
    hist = {}
    for ts in itertools.product(TRANS, repeat=N):
        b = product_cycles(ts); tr = connected(ts)
        hist[(b, tr)] = hist.get((b, tr), 0) + 1
    return hist


if __name__ == "__main__":
    out = {}
    for N in range(2, 7):
        h = table(N)
        rows = sorted((b, tr, c) for (b, tr), c in h.items())
        # generic-line count: b = N - 4 - 2g, g >= 0, b >= 1
        allowed = [(b, (N - 4 - b) // 2) for b in range(1, MU + 1) if (N - 4 - b) >= 0 and (N - 4 - b) % 2 == 0]
        realizable = [(b, g) for (b, g) in allowed if h.get((b, True), 0) > 0]
        # tangent-line deficit: a simple tangency leaves N-2 factors -> at least 8-N cycles
        tangent_ok = [(b, g) for (b, g) in realizable if b >= 8 - N]
        # bitangent: N-4 factors -> at least 10-N cycles
        bitangent_ok = [(b, g) for (b, g) in realizable if b >= 10 - N]
        out[str(N)] = {"histogram_(b,transitive,count)": rows, "generic_count_allowed_(b,g)": allowed,
                  "realizable_transitive": realizable, "survive_simple_tangent_line": tangent_ok,
                  "survive_bitangent_line": bitangent_ok}
        print(f"N={N}: allowed(b,g)={allowed} realizable={realizable} tangent-survivors={tangent_ok} bitangent-survivors={bitangent_ok}")
    # explicit N=6 passport with b=2: (01)(12)(23)(34)(45)(01)? verify one
    ex = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (0, 5)]
    out["example_N6"] = {"tuple": ex, "b": product_cycles(ex), "transitive": connected(ex)}
    print("example N=6 tuple", ex, "b =", product_cycles(ex), "transitive", connected(ex))
    payload = json.dumps(out, sort_keys=True, default=str)
    print("sha256", hashlib.sha256(payload.encode()).hexdigest())
