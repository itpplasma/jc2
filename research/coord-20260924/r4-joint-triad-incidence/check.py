"""Exact residue-rank oracle on all marked trees with <=3 components."""
from itertools import product
import json

marks = ((1, 0), (0, 1), (-1, -1))
assert tuple(map(sum, zip(*marks))) == (0, 0)


def rank(vectors):
    if not any(x or y for x, y in vectors):
        return 0
    return 2 if any(x*v-y*u for x, y in vectors for u, v in vectors) else 1


def residue_ranks(count, edges, placement):
    # Opposite-side residues come from cutting the actual component tree.
    result = []
    for component in range(count):
        vectors = [marks[i] for i in range(3) if placement[i] == component]
        for left, right in edges:
            if component not in (left, right):
                continue
            opposite = right if left == component else left
            seen, pending = {component}, [opposite]
            side = set()
            while pending:
                node = pending.pop()
                if node in seen:
                    continue
                seen.add(node)
                side.add(node)
                pending.extend(v if u == node else u for u, v in edges
                               if node in (u, v))
            selected = [marks[i] for i in range(3) if placement[i] in side]
            vectors.append(tuple(map(sum, zip(*selected))))
        assert tuple(map(sum, zip(*vectors))) == (0, 0)
        result.append(rank(vectors))
    return result


records = []
for count, edges in [(1, []), (2, [(0, 1)]), (3, [(0, 1), (1, 2)])]:
    outcomes = set()
    for placement in product(range(count), repeat=3):
        if set(placement) != set(range(count)):
            continue
        ranks = residue_ranks(count, edges, placement)
        outcomes.add((ranks.count(1), all(r == 1 for r in ranks)))
    assert len(outcomes) == 1
    contracted, omitted = outcomes.pop()
    records.append(dict(kind={1: 'irreducible', 2: 'double', 3: 'chain'}[count],
                        contracted=contracted, omitted=omitted))

# At the triple point each component's one marked residue is balanced
# by its unique intersection-branch residue. Check the complete tuple.
triple_ranks = [rank([v, (-v[0], -v[1])]) for v in marks]
assert triple_ranks == [1, 1, 1]
records.append(dict(kind='triple', contracted=3, omitted=True))
assert [(r['contracted'], r['omitted']) for r in records] == [
    (0, False), (1, False), (2, False), (3, True)]

# Enumerate multisets of exceptional fibre types directly from their
# independently computed contributions (contracted minus omitted).
passports = []
for a, b, s in product(range(5), repeat=3):
    counts = (a, b, s)
    n = sum(k*r['contracted'] for k, r in zip(counts, records[1:]))
    omissions = sum(k*r['omitted'] for k, r in zip(counts, records[1:]))
    if n-omissions == 4:
        passports.append(dict(a=a, b=b, s=s, n=n))
assert len(passports) == 6
assert max(p['s'] for p in passports) == 2
assert max(p['n'] for p in passports) == 6
print(json.dumps(dict(fibre_types=records, passports=passports), indent=2))
