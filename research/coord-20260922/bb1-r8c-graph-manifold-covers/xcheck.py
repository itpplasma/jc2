"""Independent cross-check (no GAP): relators, torus types, fibre degrees, and H_1 of the filled
cover by the lifted cellular chain complex (Fox calculus on sheets). Input: witness_perms.txt."""
from sympy.matrices.normalforms import smith_normal_form
from sympy import Matrix, ZZ
G = ["a0","a1","a2","t","b0","b1","b2","u"]; I = {g:i for i,g in enumerate(G)}
def w(s):  # word as list of (gen, +-1); tokens separated by spaces, '-' prefix = inverse
    return [(I[x.lstrip('-')], -1 if x.startswith('-') else 1) for x in s.split()]
def inv(W): return [(g,-e) for g,e in reversed(W)]
def pw(W,k): return W*k if k>=0 else inv(W)*(-k)
RELS = [w("-t a0 t -a1"), w("-t a1 t -a2"), w("-t a2 t -a0"), w("-u b0 u -b1"), w("-u b1 u -b2"),
        w("-u b2 u -b0"), w("-a0 -a1 t -b0 -b1 -b2"), w("a2 a1 a0 -u b1 b0")]
m1, h1 = w("a0"), w("t t t"); m2, h2 = w("b0"), w("u u u")
sig1 = inv(h1) + pw(m1,4); sig2 = inv(h2) + pw(m2,4)
def run(perms, W, j):  # right action, perms 0-based lists
    for g,e in W:
        j = perms[g][j] if e==1 else perms[g].index(j)
    return j
def lift(perms, W, j, n):  # 1-chain of the lift of W from sheet j
    c = [0]*(8*n)
    for g,e in W:
        if e==1: c[8*j+g]+=1; j = perms[g][j]
        else: j = perms[g].index(j); c[8*j+g]-=1
    return c, j
def analyse(perms, n):
    for R in RELS: assert all(run(perms,R,j)==j for j in range(n)), "relator fails"
    cells, info = [], []
    for R in RELS:
        for j in range(n): cells.append(lift(perms,R,j,n)[0])
    for (m,h,s,name) in [(m1,h1,sig1,"K1"),(m2,h2,sig2,"K2")]:
        seen=set()
        for j in range(n):
            if j in seen: continue
            orb={j}; fr=[j]
            while fr:
                x=fr.pop()
                for W in (m,h,inv(m),inv(h)):
                    y=run(perms,W,x)
                    if y not in orb: orb.add(y); fr.append(y)
            seen|=orb
            o=1; x=run(perms,h,j)
            while x!=j: x=run(perms,h,x); o+=1
            if run(perms,m,j)==j: typ,c="R",m
            elif run(perms,s,j)==j: typ,c="M",s
            else: typ,c="X",None
            info.append((name,typ,len(orb),o))
            if c is not None:
                ch,end=lift(perms,c,j,n); assert end==j; cells.append(ch)
    d1 = Matrix(n, 8*n, lambda r,col: (1 if perms[col%8][col//8]==r else 0)-(1 if col//8==r else 0))
    d2 = Matrix(cells).T
    assert (d1*d2).is_zero_matrix
    rk1 = d1.rank(); snf = smith_normal_form(d2, domain=ZZ)
    divs = [abs(snf[i,i]) for i in range(min(snf.shape)) if snf[i,i]!=0]
    free = 8*n - rk1 - len(divs); tors = [d for d in divs if d!=1]
    return info, free, tors
blocks=[]; cur=None
raw=open("witness_perms.txt").read().replace("\\\n","")
buf=[]
for L in raw.split("\n"):
    L=L.strip()
    if buf or L.startswith("["):
        buf.append(L)
        if L.endswith("]"): buf_line=" ".join(buf); buf=[]
        else: continue
    else: buf_line=L
    line=buf_line
    if not line: continue
    if line[0] in "AB": cur=[line,[]]; blocks.append(cur)
    else: cur[1].append([int(x)-1 for x in line.strip("[] ").split(",")])
for tag,P in blocks:
    n=len(P[0]); info,free,tors=analyse(P,n)
    print(tag, "tori(comp,type,size,o):", info, " H1 free rank", free, "torsion", tors)
