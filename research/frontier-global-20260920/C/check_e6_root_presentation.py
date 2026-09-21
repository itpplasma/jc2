def red(word):
    out = []
    for x in word:
        if out and out[-1] == -x:
            out.pop()
        else:
            out.append(x)
    return tuple(out)


def mul(*words):
    return red(sum(words, ()))


def inv(word):
    return tuple(-x for x in reversed(word))


def cyclic(word):
    word = red(word)
    while len(word) >= 2 and word[0] == -word[-1]:
        word = word[1:-1]
    return word


def conjugate(u, v):
    u, v = cyclic(u), cyclic(v)
    if len(u) != len(v):
        return False
    return any(u == v[i:] + v[:i] for i in range(len(v)))


a, b, c, d = [(i,) for i in range(1, 5)]
P = mul(a, b, c)
H = mul(inv(P), a, P)
K = mul(a, b)
q = mul(inv(P), d, P)
rels = {
    'source1': mul(inv(d), H, d, H, inv(d), inv(H)),
    'source2': mul(inv(d), inv(P), b, P, d, inv(P), inv(b), P),
    'source3': mul(inv(d), inv(P), c, P, d, inv(P), inv(c), P),
    'source4': mul(c, P, inv(b), inv(P)),
    'source5': mul(P, a, inv(P), inv(b)),
}
step_count = 0


def prove(name, *chain):
    global step_count
    for u, v in zip(chain, chain[1:]):
        difference = mul(u, inv(v))
        if not difference:
            continue
        witnesses = [key for key, rel in rels.items()
                     if conjugate(difference, rel)
                     or conjugate(difference, inv(rel))]
        assert witnesses, (name, u, v, difference)
        step_count += 1
    rels[name] = mul(chain[0], inv(chain[-1]))


prove('da', mul(inv(d), a, d), mul(inv(d), inv(P), b, P, d),
      mul(inv(P), b, P), a)
prove('db', mul(inv(d), b, d), mul(inv(d), inv(P), c, P, d),
      mul(inv(P), c, P), b)
prove('Hab', mul(H, a, b), mul(inv(P), a, b, P, b),
      mul(inv(P), a, b, c, P), P)
prove('Hconj', H, mul(K, c, inv(K)))
prove('HdH', mul(H, d, H), mul(d, H, d))
prove('dK', mul(d, a, b), mul(a, d, b), mul(a, b, d))
prove('cdc', mul(c, d, c), mul(inv(K), H, K, d, c),
      mul(inv(K), H, d, K, c), mul(inv(K), H, d, H, K),
      mul(inv(K), d, H, d, K), mul(d, inv(K), H, d, K),
      mul(d, inv(K), H, K, d), mul(d, c, d))
prove('qconj', q, mul(inv(c), inv(b), d, b, c),
      mul(inv(c), d, c), mul(d, c, inv(d)))
prove('qcentral', mul(q, a, inv(q)), mul(inv(P), d, b, inv(d), P),
      mul(inv(P), b, P), a)
dc = mul(d, c, inv(d))
prove('cac', mul(c, a, inv(c)), mul(c, inv(d), a, d, inv(c)),
      mul(inv(d), dc, a, inv(dc), d), mul(inv(d), q, a, inv(dc), d),
      mul(inv(d), q, a, inv(q), d), mul(inv(d), a, d), a)
prove('aba', mul(a, b, a), mul(P, a, inv(c)),
      mul(b, P, inv(c)), mul(b, a, b))
prove('bcb', mul(b, c, b), mul(inv(a), P, b),
      mul(inv(a), c, P), mul(c, b, c))
print(f'Universal free-word certificate: {step_count} nontrivial steps PASS.')
print('Every step is a conjugate of an original relator or a previously proved one.')


def comp(u, v):
    return tuple(u[v[i]] for i in range(len(u)))


def val(word, images):
    answer = tuple(range(len(images[0])))
    for letter in word:
        image = images[abs(letter)-1]
        if letter < 0:
            image = tuple(image.index(i) for i in range(len(image)))
        answer = comp(answer, image)
    return answer


# A real negative control: the two local E6 relations alone must not
# accidentally be treated as the B4 Artin relations.
identity = tuple(range(5))
# The local presentation is <U,V | U^3=V^4>, with P=V and a=UV^-1.
# Choose U=(1 2 3), V=(1 2 4 5) in ordinary one-based cycle notation.
U, V = (1, 2, 0, 3, 4), (1, 3, 2, 4, 0)
Vi = tuple(V.index(i) for i in range(5))
aa = comp(U, Vi)
bb = comp(comp(V, aa), Vi)
cc = comp(comp(V, bb), Vi)
control = (aa, bb, cc, identity)
assert val(rels['source4'], control) == val(rels['source5'], control) == identity
assert val(mul(a, c, inv(a), inv(c)), control) != identity
assert val(rels['da'], control) == val(rels['db'], control) == identity
assert val(rels['cdc'], control) != identity
print('Negative control, zero-based image tuples (a,b,c,d):', control)
print('Local E6 plus two commutations hold; cd braid and ac commutation fail.')

# Mutation control for the checker: its initial axioms alone cannot certify
# the desired distant commutator by a single free-conjugacy step.
target = mul(a, c, inv(a), inv(c))
assert not any(conjugate(target, rels[f'source{i}']) or
               conjugate(target, inv(rels[f'source{i}'])) for i in range(1, 6))
print('Mutation control: an unsupported one-step distant-commutation claim rejected.')
