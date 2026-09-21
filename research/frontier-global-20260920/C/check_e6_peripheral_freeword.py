# Eight-step Artin-relator certificate for EVE^-1 = b c^2 b.
def red(w):
    s=[]
    for x in w:
        if s and s[-1]==-x: s.pop()
        else: s.append(x)
    return tuple(s)

def inv(w): return tuple(-x for x in w[::-1])

relations=[]
for i in range(1,5):
    for j in range(i+1,5):
        relations.append((i,j,i,-j,-i,-j) if j==i+1 else (i,j,-i,-j))

def cyclic(w):
    w=red(w)
    while len(w)>1 and w[0]==-w[-1]: w=w[1:-1]
    return w

def is_artin_step(u,v):
    w=cyclic(u+inv(v))
    for rel in relations:
        for orientation in (rel,inv(rel)):
            if len(w)==len(orientation) and any(
                    w==orientation[k:]+orientation[:k] for k in range(len(w))):
                return True
    return not w

chain=[
 (-2,-3,4,3,2,4,3,3,4,-2,-3,-4,-3,-2),
 (-2,-3,4,3,2,4,3,3,-2,4,-3,-4,-3,-2),
 (-2,-3,4,3,2,4,3,3,-2,-3,-4,-2),
 (-2,-3,4,3,2,4,3,-2,-3,2,-4,-2),
 (-2,-3,4,3,2,4,3,-2,-3,-4),
 (-2,-3,4,3,2,4,-2,-3,2,-4),
 (-2,-3,4,3,4,-3,2,-4),
 (-2,4,2,-4),
 ()
]
E=(-2,-3,4,3,2); V=(4,3,3,4); U=(2,3,3,2)
assert chain[0]==red(E+V+inv(E)+inv(U))
assert all(is_artin_step(u,v) for u,v in zip(chain,chain[1:]))
assert not is_artin_step(chain[0],())
print('Independent free-group certificate: 8 Artin-relator steps PASS.')
print('Mutation control: skipping to the empty word is rejected.')
