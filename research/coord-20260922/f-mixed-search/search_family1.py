import itertools, json

def mono_str(c,i,j):
    # c*x^i*w^j as Singular monomial string, c integer
    parts=[]
    s = str(c) if c>=0 else "("+str(c)+")"
    parts.append(s)
    if i: parts.append("x^%d"%i if i>1 else "x")
    if j: parts.append("w^%d"%j if j>1 else "w")
    return "*".join(parts)

def poly_str(terms):
    # terms: list of (c,i,j)
    s = "+".join(mono_str(c,i,j) for c,i,j in terms if c!=0)
    return s if s else "0"

def deg_w_at_x0(terms):
    # terms list (c,i,j); restrict to i==0, return degree in w (max j with c!=0), or -1 if all zero
    d=-1
    for c,i,j in terms:
        if i==0 and c!=0:
            d=max(d,j)
    return d

def eval_at_x0(terms):
    # returns dict j->coeff for i==0 part
    d={}
    for c,i,j in terms:
        if i==0 and c!=0:
            d[j]=d.get(j,0)+c
    return d

def combine(dA,dB,sign):
    keys=set(dA)|set(dB)
    d={}
    for k in keys:
        d[k]=dA.get(k,0)+sign*dB.get(k,0)
    return d

def degree_of(d):
    nz=[k for k,v in d.items() if v!=0]
    return max(nz) if nz else -1

candidates=[]
# Family sweep: A has terms among {w^2, w^3, x*w, x*w^2, x^2, x^2*w, x^3}
# B nonconstant, mixes x and w genuinely: terms among {x*w, x*w^2, w^2, w^3, x^2*w}
A_shapes = [
    [(1,0,2)],
    [(1,0,2),(1,1,0)],
    [(1,0,3)],
    [(1,0,2),(1,2,0)],
    [(1,0,2),(1,1,1)],
    [(1,0,3),(1,1,0)],
    [(1,0,2),(1,2,1)],
    [(1,0,2),(1,3,0)],
]
B_shapes = [
    [(1,1,1)],          # x*w
    [(1,1,1),(1,0,2)],  # x*w + w^2
    [(1,1,2)],          # x*w^2
    [(1,1,1),(1,1,0)],  # x*w + x
    [(1,1,2),(1,0,2)],  # x*w^2 + w^2
    [(1,2,1)],          # x^2*w
    [(1,1,1),(2,0,2)],
    [(2,1,1),(1,0,3)],
]

for A in A_shapes:
    for B in B_shapes:
        dA0 = eval_at_x0(A)
        dB0 = eval_at_x0(B)
        dplus = degree_of(combine(dA0,dB0,+1))
        dminus = degree_of(combine(dA0,dB0,-1))
        # B nonconstant: has a term with i>0 or j>0
        Bnonconst = any((i>0 or j>0) and c!=0 for c,i,j in B)
        if Bnonconst and dplus>=2 and dminus>=2:
            candidates.append({"A":A,"B":B,"dplus":dplus,"dminus":dminus})

print(len(candidates))
with open("/tmp/claude-1000/-home-ert-proj-jc2/7b93ecd1-ebe1-4b21-bff3-3e8ae54780d7/scratchpad/fmix/candidates.json","w") as f:
    json.dump(candidates,f)
for c in candidates[:5]:
    print(poly_str(c["A"]), "|", poly_str(c["B"]), c["dplus"], c["dminus"])
