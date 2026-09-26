#!/usr/bin/env python3
"""Exact orbit oracle; no claim to construct an affine-plane Keller source."""
from collections import Counter
from itertools import product
import json


def permutation(labels, function):
    ix = {v: i for i, v in enumerate(labels)}
    p = tuple(ix[function(v)] for v in labels)
    assert sorted(p) == list(range(len(labels)))
    return p


def compose(p, q):
    return tuple(p[i] for i in q)


def inverse(p):
    ans = [0] * len(p)
    for i, j in enumerate(p):
        ans[j] = i
    return tuple(ans)


def orbits(gens):
    remaining = set(range(len(gens[0])))
    result = []
    while remaining:
        found = {min(remaining)}
        frontier = list(found)
        while frontier:
            i = frontier.pop()
            for g in gens:
                if g[i] not in found:
                    found.add(g[i])
                    frontier.append(g[i])
        remaining -= found
        result.append(found)
    return result


def cycles(p, subset):
    seen = set()
    sizes = []
    for i in sorted(subset):
        if i in seen:
            continue
        size = 0
        while i not in seen:
            assert i in subset
            seen.add(i)
            size += 1
            i = p[i]
        sizes.append(size)
    return dict(sorted(Counter(sizes).items()))


def presentation(a, b, g0, gm):
    assert compose(g0, compose(a, inverse(g0))) == a
    assert compose(g0, compose(b, inverse(g0))) == compose(b, inverse(a))
    assert compose(gm, compose(a, inverse(gm))) == compose(a, b)
    assert compose(gm, compose(b, inverse(gm))) == b
    identity = tuple(range(len(a)))
    for g in (g0, gm):
        assert compose(g, compose(g, g)) == identity


def cyclic_permutation(n, groups):
    p = list(range(n))
    for group in groups:
        for i, j in zip(group, group[1:] + group[:1]):
            p[i-1] = j-1
    return p


def product_model(n, A, B):
    labels = list(product(range(3), range(3), range(n)))
    a = permutation(labels, lambda v: ((v[0]+1)%3, v[1], v[2]))
    b = permutation(labels, lambda v: (v[0], (v[1]+1)%3, v[2]))
    g0 = permutation(labels, lambda v: ((v[0]-v[1])%3, v[1], A[v[2]]))
    gm = permutation(labels, lambda v: (v[0], (v[0]+v[1])%3, B[v[2]]))
    return labels, a, b, g0, gm


def report(labels, a, b, g0, gm):
    presentation(a, b, g0, gm)
    return {
        'degree': len(labels),
        'full_orbits': sorted(map(len, orbits([a,b,g0,gm]))),
        'fibre_orbits': dict(Counter(map(len, orbits([a,b])))),
        'nodal_orbits': sorted(map(len, orbits([g0,gm]))),
        'nodal_fixed_points': [sum(i == j for i,j in enumerate(g)) for g in (g0,gm)],
    }


# Calibration independent of the source theorem: two cycles, then one bridge.
assert sorted(map(len, orbits([(1,0,3,2)]))) == [2,2]
assert sorted(map(len, orbits([(1,0,3,2),(0,2,1,3)]))) == [4]
assert list(map(len, orbits([(0,)]))) == [1]

A24 = cyclic_permutation(24, [list(range(i,i+3)) for i in range(1,24,3)])
B24 = cyclic_permutation(24, [[1,23,24]] + [list(range(i,i+3)) for i in range(2,22,3)])
old = product_model(24,A24,B24)
old_result = report(*old)
# Closed-form oracle: translations preserve s and exhaust its nine (x,y) labels.
old_orbits = orbits([old[1],old[2]])
assert {frozenset(old[0][i] for i in o) for o in old_orbits} == {
    frozenset((x,y,s) for x,y in product(range(3),repeat=2)) for s in range(24)
}
assert old_result['full_orbits'] == [216]
assert old_result['nodal_fixed_points'] == [0,0]

A4 = cyclic_permutation(4,[[1,2,3]])
B4 = cyclic_permutation(4,[[1,2,4]])
fixed_control = product_model(4,A4,B4)
fixed_result = report(*fixed_control)
assert fixed_result['fibre_orbits'] == {9:4}
assert fixed_result['nodal_fixed_points'] == [3,3]

# Heisenberg group: (v,z)(w,t)=(v+w,z+t+det(v,w)/2), over F_3.
labels = list(product(range(3),repeat=3))
def multiply(p,q):
    x,y,z = p
    u,v,w = q
    return ((x+u)%3,(y+v)%3,(z+w+2*(x*v-y*u))%3)
a = permutation(labels,lambda q:multiply((1,0,2),q))
b = permutation(labels,lambda q:multiply((0,1,1),q))
g0 = permutation(labels,lambda q:((q[0]-q[1])%3,q[1],q[2]))
gm = permutation(labels,lambda q:(q[0],(q[0]+q[1])%3,q[2]))
positive = report(labels,a,b,g0,gm)
assert positive['fibre_orbits'] == {27:1}
# Independent algebraic witness: [a,b] translates the central coordinate by 1.
commutator = compose(a,compose(b,compose(inverse(a),inverse(b))))
assert commutator == permutation(labels,lambda q:(q[0],q[1],(q[2]+1)%3))
assert positive['nodal_fixed_points'] == [9,9]
assert positive['nodal_orbits'] == [1,1,1,8,8,8]

words = [g0,g0,compose(g0,g0),gm,gm,gm,gm]
p = tuple(range(27))
for w in words:
    p = compose(w,p)
inf = inverse(p)
root_data=[]
for o in orbits([g0,gm]):
    if len(o) == 1:
        continue
    assert all(cycles(w,o) == {1:2,3:2} for w in words)
    assert cycles(inf,o) == {2:1,6:1}
    total = sum(len(o)-sum(cycles(w,o).values()) for w in words+[inf])
    assert total == 34
    root_data.append({'degree':8,'finite_each':{1:2,3:2},'infinity':{2:1,6:1},'genus':1-8+total//2})
assert len(root_data) == 3
print(json.dumps({'old_216':old_result,'fixed_point_36':fixed_result,
 'fibre_transitive_27':positive,'positive_root_orbits':root_data,
 'calibration':'identity, disconnected, and bridge-mutated checks PASS',
 'scope':'Exact permutations only; no polynomial-source realization'},indent=2))

# A nonzero integral character after maximally filling fixed-sheet meridians.
# Edges are (generator index, starting label); use the right action rho(g)^-1.
# Labels are lexicographic (x,y,z). Unlisted edge weights are zero.
weighted_edges = [
 (0,18,-1),(0,19,-1),(0,20,-1),(0,24,1),(0,25,1),(0,26,1),
 (1,6,1),(1,7,1),(1,8,1),(1,11,-1),(1,14,-1),(1,15,1),
 (1,16,1),(1,18,-3),(1,19,-3),(1,20,-2),(1,22,1),(1,24,2),
 (1,25,1),(1,26,1),(2,5,1),(2,12,1),(2,22,1),(2,24,1),
 (2,25,1),(2,26,1),(3,15,1),(3,16,1),(3,17,1),(3,19,-1),
 (3,21,-2),(3,22,-1),(3,23,-1),(3,24,3),(3,25,3),(3,26,2),
]
weights = {(k,v):w for k,v,w in weighted_edges}
gens = [a,b,g0,gm]
back = [inverse(g) for g in gens]
# a,b,g0,gm are numbered 1,2,3,4 in these words.
relators = [[3,1,-3,-1],[3,2,-3,1,-2],
            [4,1,-4,-2,-1],[4,2,-4,-2]]
def integral(start,word,edge_weights):
    v,total = start,0
    for letter in word:
        k=abs(letter)-1
        if letter>0:
            total += edge_weights.get((k,v),0)
            v=back[k][v]
        else:
            v=gens[k][v]
            total -= edge_weights.get((k,v),0)
    return v,total

checks = [integral(v,r,weights)==(v,0) for v in range(27) for r in relators]
assert all(checks) and len(checks)==108
filled=0
for k in (2,3):
    for v in range(27):
        if back[k][v]==v:
            assert weights.get((k,v),0)==0
            filled+=1
assert filled==18
# A connected zero-weight spanning subgraph makes a weight-one edge a
# closed-loop period of one, by adjoining zero-weight paths to the basepoint.
zero_neighbors=[set() for _ in range(27)]
for k in range(4):
    for v in range(27):
        if weights.get((k,v),0)==0:
            w=back[k][v]
            zero_neighbors[v].add(w);zero_neighbors[w].add(v)
seen={0};todo=[0]
while todo:
    v=todo.pop()
    for w in zero_neighbors[v]-seen:
        seen.add(w);todo.append(w)
assert len(seen)==27 and weights[0,24]==1
# Deliberately wrong data must fail the cell-boundary oracle.
mutated=dict(weights);mutated[0,0]=mutated.get((0,0),0)+1
assert any(integral(v,r,mutated)!=(v,0) for v in range(27) for r in relators)
print('FILLING CHARACTER PASS: 108 lifted relators; 18 fixed-meridian fillings; '
      'zero-weight graph connected; period 1; mutation rejected. '
      'Hence the maximal filling group surjects onto Z.')
