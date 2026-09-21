"""Check the finite free-word proof for the four certified geometric braids.

No group-fingerprint or heuristic solver is used.  The actual root-motion
certificate is checked unless --algebra-only is explicitly requested.
Author-written code; independent mathematical/code review is still required.
"""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError('Do not disable verification with Python -O')

WORDS = {
 'end_plus': [4, 2],
 'mutual_right': [-1, 4, 3, 3, -4, 1],
 'self_right': [-1, 4, 3, 5, 4, 2, 4, 2, -5, -3, -4, 1],
 'end_minus': [-1,4,3,5,4,-5,2,3,1,2,-1,4,3,5,4,-5,2,3,1,2,-1,4,3,5,4,2,-5,-3,-4,1,-2,-1,-3,-2,5,-4,-5,-3,-4,1,-2,-1,-3,-2,5,-4,-5,-3,-4,1],
}
IDENTITY = {i: (i,) for i in range(1, 7)}
CHECKS = 0


def check(condition: bool, message: str) -> None:
    global CHECKS
    if not condition:
        raise AssertionError(message)
    CHECKS += 1


def red(word):
    stack = []
    for letter in word:
        if stack and stack[-1] == -letter:
            stack.pop()
        else:
            stack.append(letter)
    return tuple(stack)


def inv(word):
    return tuple(-letter for letter in reversed(word))


def product(*words):
    return red(letter for word in words for letter in word)


def subst(word, images):
    return product(*(images[x] if x > 0 else inv(images[-x]) for x in word))


def canonical(word):
    word = red(word)
    while word and word[0] == -word[-1]:
        word = word[1:-1]
    if not word:
        return ()
    return min(w[i:] + w[:i] for w in (word, inv(word)) for i in range(len(w)))


def elementary(letter):
    i = abs(letter)
    if not 1 <= i <= 5:
        raise ValueError('B6 generator index out of range')
    out = IDENTITY.copy()
    if letter > 0:
        out[i], out[i+1] = (i, i+1, -i), (i,)
    else:
        out[i], out[i+1] = (i+1,), (-(i+1), i, i+1)
    return out


def right_action(word):
    """Chronological crossings act on the right: substitute each next map."""
    out = IDENTITY.copy()
    for letter in word:
        step = elementary(letter)
        out = {i: subst(out[i], step) for i in out}
    return out


def inverse_motion(word):
    """Compose inverse elementary maps on the other side: actual inverse."""
    out = IDENTITY.copy()
    for letter in word:
        step = elementary(-letter)
        out = {i: subst(step[i], out) for i in out}
    return out


def commute_reduce(word, pairs):
    """Cancel a ... a^-1 only across letters already proved to commute."""
    word = list(red(word))
    while True:
        changed = False
        for i, letter in enumerate(word):
            for j in range(i+1, len(word)):
                if word[j] == -letter:
                    word = word[:i] + word[i+1:j] + word[j+1:]
                    changed = True
                    break
                if frozenset((abs(letter), abs(word[j]))) not in pairs:
                    break
            if changed:
                break
        if not changed:
            return tuple(word)


def prove_generation(words):
    check(set(words) == set(WORDS), 'all four actual based loops are required')
    check(words == WORDS, 'geometric word data differs from the frozen proof')
    rel = {}
    for name, word in words.items():
        forward, backward = right_action(word), inverse_motion(word)
        check(backward == right_action(inv(word)), 'inverse is not a mirror')
        for i in IDENTITY:
            check(subst(forward[i], backward) == (i,), 'inverse composition')
            check(subst(backward[i], forward) == (i,), 'forward composition')
            rel[name, i] = product(backward[i], (-i,))
    check(canonical(rel['end_plus', 4]) == (-5,4), 'x5=x4')
    check(canonical(rel['end_plus', 2]) == (-3,2), 'x3=x2')
    known = IDENTITY.copy()
    known[5], known[3] = (4,), (2,)
    rel = {key: canonical(subst(value, known)) for key, value in rel.items()}
    check(rel['mutual_right',3] == (-4,-2,4,2), '[x4,x2]=1')
    check(rel['self_right',1] == (-4,-1,4,1), '[x4,x1]=1')
    commutations = {frozenset((4,2)), frozenset((4,1))}
    solutions = {}
    for g in (1,2):
        relation = canonical(commute_reduce(rel['end_minus',g], commutations))
        check(sum(abs(x)==g for x in relation)==1, 'one occurrence for elimination')
        check(set(map(abs,relation)) <= {g,4,6}, 'no hidden generator in solution')
        index = next(i for i,x in enumerate(relation) if abs(x)==g)
        tail = relation[index+1:] + relation[:index]
        solution = inv(tail) if relation[index]>0 else tail
        replacement = IDENTITY.copy()
        replacement[g] = solution
        check(subst(relation,replacement)==(), 'solved relation does not vanish')
        solutions[g] = solution
    images = IDENTITY.copy()
    images[1], images[2], images[3], images[5] = solutions[1], solutions[2], solutions[2], (4,)
    check(set(abs(x) for w in images.values() for x in w)=={4,6}, 'two meridians remain')
    colours = [1,0,0,1,1,0]
    for i,w in images.items():
        exponents = tuple(sum((1 if x>0 else -1) for x in w if abs(x)==g) for g in (4,6))
        check(exponents == ((1,0) if colours[i-1] else (0,1)), 'component homology retained')
    return images


def action_controls():
    check(right_action([])==IDENTITY, 'identity action')
    for i in range(1,6):
        check(right_action([i,-i])==IDENTITY, 'generator inverse')
    for i in range(1,5):
        check(right_action([i,i+1,i])==right_action([i+1,i,i+1]), 'braid relation')
    for i in range(1,6):
        for j in range(i+2,6):
            check(right_action([i,j])==right_action([j,i]), 'distant braid commutation')
    check(right_action([1,2])!=inverse_motion([-1,-2]), 'order convention is material')
    check(commute_reduce((1,2,-1),set())==(1,2,-1), 'unknown commutation cannot cancel')
    check(commute_reduce((1,2,-1),{frozenset((1,2))})==(2,), 'proved commutation cancels')
    bad = {k:list(w) for k,w in WORDS.items()}
    bad['end_plus'][0] *= -1
    try:
        prove_generation(bad)
    except AssertionError:
        pass
    else:
        raise AssertionError('mutated geometric word was accepted')


if __name__ == '__main__':
    if '--algebra-only' not in sys.argv:
        import certify_paths
        data = json.loads(Path(__file__).with_name('root_motion_rational.json').read_text())
        segments = certify_paths.verify(data)
        words = {k:v['word'] for k,v in data['loops'].items()}
        print('Actual root-motion segments checked:', segments)
    else:
        words = WORDS
        print('Algebra-only run: geometric braid production is not executed here.')
    action_controls()
    images = prove_generation(words)
    for i,word in images.items():
        print('x'+str(i), '=', list(word))
    print('PASS:',CHECKS,'exact action/word assertions; remaining positive meridians x4,x6')
    print('code_sha256',hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    print('Scope: author mathematical certificate, pending independent geometry/source review.')
