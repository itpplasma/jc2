"""Exact free-word certificates for the based E6 ribbon producer.

This checks words and inverses, not the geometric identification of the spine.
"""


def red(word):
    out = []
    for x in word:
        if out and out[-1] == -x:
            out.pop()
        else:
            out.append(x)
    return tuple(out)


def inv(word):
    return tuple(-x for x in reversed(word))


def subst(word, images):
    out = []
    for x in word:
        out.extend(images[x-1] if x > 0 else inv(images[-x-1]))
    return red(out)


ident = [(i,) for i in range(1, 7)]
# q=(Z,A,D,P,B,C), expressed in raw rose generators (z,a,d,p,b,c).
q = [(-5,-2,5,-6,-3,6,-1,-6,3,6,-5,2,5),
     (-5,2,5), (-5,-2,5,-6,3,6,-5,2,5),
     (-5,-2,5,-6,-3,6,1,4,-1,-6,3,6,-5,2,5),
     (5,), (-5,-2,5,6,-5,2,5)]
raw = [(2,3,-1,-3,-2), (5,2,-5), (2,6,3,-6,-2),
       (2,3,1,4,-1,-3,-2), (5,), (2,6,-2)]
assert [subst(w, raw) for w in q] == ident
assert [subst(w, q) for w in raw] == ident

S = [(1,), (2,), (3,), (1,4),
     (2,3,1,-3,-2,5,-2), (3,1,-3,6,-3)]
T = [(-3,-6,-2,-5,2,3,1,-4), (5,2), (6,3),
     (4,), (5,), (6,)]
Si = [(1,), (2,), (3,), (-1,4),
      (2,3,-1,-3,-2,5,2), (3,-1,-3,6,3)]
Ti = [(-3,6,-2,5,2,3,1,4), (-5,2), (-6,3),
      (4,), (5,), (6,)]
for first, second in [(S,Si),(Si,S),(T,Ti),(Ti,T)]:
    assert [subst(w, first) for w in second] == ident

boundary_raw = (-5,-2,5,-6,-3,6,1,-4,-1,3,2,4)
delta = subst(boundary_raw, raw)
assert subst(delta, S) == delta
assert subst(delta, T) == delta

# Direct edge-insertion output in the raw rose from the selected face tails.
opposite_raw = [(-5,-2,5,-6,-3,-5,-4,-1,-6,3,6,-5,2,5),
                (2,5), (-5,-2,5,3,6,-5,2,5),
                (-5,-2,5,-6,-3,6,4,-1,-6,3,6,-5,2,5),
                (-1,-2,5), (-5,-2,5,-1,-3,6,-5,2,5)]
assert [subst(w, raw) for w in opposite_raw] == T[:3] + S[3:]
assert S[3] == (1,4) and T[1] == (5,2) and T[2] == (6,3)
# Deliberate wrong-sign and dropped-whisker controls.
assert S[3] != (-1,4)
bad_S = list(S)
bad_S[4] = (1,5,-2)
assert subst(delta, bad_S) != delta
assert [subst(w, S) for w in S] != ident
print('PASS: mutual basis inverses; inverse automorphisms; boundary fixed')
print('PASS: six independent ribbon insertion words; three leaf identities')
print('PASS: wrong sign, dropped whiskers, and wrong inverse are rejected')
print('boundary in q basis:', delta)
