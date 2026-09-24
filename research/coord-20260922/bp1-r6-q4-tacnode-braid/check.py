#!/usr/bin/env python3
"""Exact control for one connector-conjugated tacnode relation; no geometry."""
from itertools import product

ID = tuple(range(1, 10))
def mul(p, q):
    return tuple(p[j-1] for j in q)
def inv(p):
    return tuple(p.index(j)+1 for j in ID)
def perm(*pairs):
    p = list(ID)
    for i, j in pairs:
        p[i-1], p[j-1] = p[j-1], p[i-1]
    return tuple(p)
def conj(p, q):
    return mul(mul(p, q), inv(p))
def hurwitz(t, letter):
    t = list(t)
    i = abs(letter)-1
    a, b = t[i:i+2]
    t[i:i+2] = (conj(a,b), a) if letter > 0 else (b, conj(inv(b),a))
    return tuple(t)
def act(t, word):
    for l in word:
        t = hurwitz(t,l)
    return t
def reverse(word):
    return tuple(-l for l in word[::-1])
def orbit(t, seed):
    seen, todo = {seed}, [seed]
    while todo:
        i = todo.pop()
        for g in t:
            j = g[i-1]
            if j not in seen:
                seen.add(j); todo.append(j)
    return seen

a = perm((1,2),(3,4))
b = perm((5,6),(7,8))
c = perm((1,3),(5,9))
d = perm((2,7),(4,6))
t = (a,b,c,d)
assert mul(a,b) == mul(b,a)
assert orbit(t,1) == set(ID)
assert act(t,(1,)*4) == t
assert sorted(len(orbit((a,b),i)) for i in ID) == [1]+[2]*8
# Independent direct edge connectivity oracle, without permutation composition.
edges = ((1,2),(3,4),(5,6),(7,8),(1,3),(5,9),(2,7),(4,6))
vertices = {1}
for _ in range(9):
    for u,v in edges:
        if u in vertices or v in vertices:
            vertices.update((u,v))
assert vertices == set(ID)
# All four meridians are conjugate INSIDE the generated subgroup.
seen, todo = {a}, [a]
while todo:
    g = todo.pop()
    for h in t:
        k = conj(h,g)
        if k not in seen:
            seen.add(k); todo.append(k)
assert all(g in seen for g in t)
# Finite sanity checks of the universally proved transport, not its proof.
n = 0
for length in range(4):
    for word in product((1,2,3,-1,-2,-3), repeat=length):
        base = act(t, reverse(word))
        assert act(base, word+(1,)*4+reverse(word)) == base
        assert orbit(base,1) == set(ID)
        assert all(mul(g,g)==ID and sum(u!=v for u,v in zip(g,ID))==4 for g in base)
        n += 1
# Mutation violates the A3 relation: product of these involutions has order 3.
bad = (perm((1,2),(4,5)),perm((2,3),(5,6)),c,d)
assert act(bad,(1,)*4) != bad
# Existing fixed-sheet phenomenon remains an independent negative control.
assert orbit((a,b),9) == {9}
print('PASS transitive tuple; tacnode orbit partition 2+2+2+2+1')
print('PASS internal conjugacy; conjugacy orbit size',len(seen))
print('PASS transported sanity cases',n)
print('PASS wrong-contact mutation rejected; local-only transitivity rejected')
